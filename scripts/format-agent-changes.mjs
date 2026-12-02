import { execFileSync } from 'node:child_process';
import { existsSync, realpathSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

// Read only Git paths; never execute hook event text as shell commands.
const root = fileURLToPath(new URL('../', import.meta.url));
const git = (...args) => execFileSync('git', args, { cwd: root, encoding: 'utf8' });
const paths = new Set(
  [
    git('diff', '--name-only', '-z', '--diff-filter=ACMR'),
    git('diff', '--cached', '--name-only', '-z', '--diff-filter=ACMR'),
    git('ls-files', '--others', '--exclude-standard', '-z'),
  ]
    .join('')
    .split('\0')
    .filter(Boolean),
);
const files = [...paths].filter(
  (path) =>
    /^(frontend|backend)\/(src|libs)\/.*\.(ts|js|svelte|css)$/.test(path) &&
    existsSync(`${root}${path}`) &&
    realpathSync(`${root}${path}`).startsWith(root),
);
if (files.length > 0) {
  // Use the installed formatter directly: hooks must not install dependencies.
  execFileSync(
    process.execPath,
    ['node_modules/prettier/bin/prettier.cjs', '--write', '--', ...files],
    {
      cwd: root,
      stdio: ['ignore', 'ignore', 'inherit'],
      timeout: 15000,
    },
  );
}
