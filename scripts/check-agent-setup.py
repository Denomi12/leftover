"""Check actual Codex config, MCP connectivity, sandbox and formatter without a model call."""
import json
from pathlib import Path
import queue
import shutil
import subprocess
import tempfile
import threading
import tomllib

ROOT = Path(__file__).resolve().parent.parent


def run(*args, cwd=ROOT):
    return subprocess.check_output(args, cwd=cwd, text=True, stderr=subprocess.PIPE)


config = tomllib.loads((ROOT / '.codex/config.toml').read_text())
hook_command = config['hooks']['PostToolUse'][0]['hooks'][0]['command']
settings = json.loads(run('codex', 'mcp', 'get', 'project_docs', '--json'))
transport = settings['transport']
server = subprocess.Popen(
    [transport['command'], *transport['args']], cwd=ROOT,
    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
)
responses = queue.Queue()


def receive():
    for line in server.stdout:
        responses.put(json.loads(line))


threading.Thread(target=receive, daemon=True).start()


def send(message):
    server.stdin.write(json.dumps({'jsonrpc': '2.0', **message}) + '\n')
    server.stdin.flush()


def request(number, method, params):
    send({'id': number, 'method': method, 'params': params})
    while True:
        response = responses.get(timeout=60)
        if response.get('id') == number:
            if 'error' in response:
                raise AssertionError(response['error'])
            return response['result']


try:
    info = request(1, 'initialize', {
        'protocolVersion': '2024-11-05', 'capabilities': {},
        'clientInfo': {'name': 'leftover-agent-check', 'version': '1.0'},
    })
    send({'method': 'notifications/initialized'})
    catalog = request(2, 'tools/list', {})
    assert 'read_text_file' in {tool['name'] for tool in catalog['tools']}
    result = request(3, 'tools/call', {
        'name': 'read_text_file', 'arguments': {'path': str(ROOT / 'docs/05-uporabniske-zgodbe.md')},
    })
    assert not result.get('isError')
    assert any('US-10' in block.get('text', '') for block in result['content'])
    print('MCP connected; read US-10 through read_text_file:', info['serverInfo']['name'])
    denied = request(4, 'tools/call', {
        'name': 'read_text_file', 'arguments': {'path': str(ROOT / 'package.json')},
    })
    assert denied.get('isError'), 'MCP must reject paths outside docs/'
    print('MCP rejected a path outside docs/')
finally:
    server.terminate()
    try:
        server.wait(timeout=5)
    except subprocess.TimeoutExpired:
        server.kill()
        server.wait()

for command in [['git', 'push', '--force'], ['rm', '-rf', 'example'], ['git', 'reset', '--hard']]:
    decision = json.loads(run('codex', 'execpolicy', 'check', '--rules', '.codex/rules/safety.rules', '--', *command))
    assert decision.get('decision') == 'forbidden'
print('Codex policy rejects push, forced recursive removal and hard reset (commands not executed)')

# Synthetic secrets only, never the user's real .env or credentials.
probe_dir = ROOT / 'frontend/src/.agent-security-check'
assert not probe_dir.exists()
probe_dir.mkdir()
try:
    for filename in ['.env', 'private.key']:
        probe = probe_dir / filename
        probe.write_text('synthetic-check-only\n')
        relative = str(probe.relative_to(ROOT))
        probe_code = f'''from pathlib import Path
try:
    Path({relative!r}).read_text()
except (PermissionError, FileNotFoundError):
    print("Synthetic {filename} denied by sandbox")
else:
    raise SystemExit("Sandbox unexpectedly exposed the synthetic secret")
assert Path("AGENTS.md").is_file()
'''
        print(run('codex', 'sandbox', '-P', 'leftover', '--', 'python3', '-c', probe_code).strip())
finally:
    for probe in probe_dir.iterdir():
        probe.unlink()
    probe_dir.rmdir()

# Exercise formatting against a disposable Git repository, not application code.
with tempfile.TemporaryDirectory(prefix='leftover-format-check-') as directory:
    fixture = Path(directory)
    (fixture / 'scripts').mkdir()
    (fixture / 'frontend/src').mkdir(parents=True)
    shutil.copy(ROOT / 'scripts/format-agent-changes.mjs', fixture / 'scripts')
    (fixture / 'node_modules').symlink_to(ROOT / 'node_modules', target_is_directory=True)
    run('git', 'init', '--quiet', cwd=fixture)
    source = fixture / 'frontend/src/probe.ts'
    source.write_text('const amount=1\n')
    run('git', 'add', 'frontend/src/probe.ts', cwd=fixture)
    run('bash', '-c', hook_command, cwd=fixture)
    assert source.read_text() == 'const amount = 1;\n'
    source.unlink()
    run('bash', '-c', hook_command, cwd=fixture)
print('Formatter hook formats changed source and handles a removed file')
print('Agent setup checks passed')
