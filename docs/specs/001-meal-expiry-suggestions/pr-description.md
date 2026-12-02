# Predlog naslova PR

Priprava projekta za agentno programiranje in predlogi porabe živil (US-10)

# Opis

Obrazec za nov obrok prikaže največ pet živil iz trenutnega gospodinjstva,
ki jim rok poteče danes ali v naslednjih treh dneh. Klik prenese količino in enoto
v sestavine; količina ostane spremenljiva in izbrano živilo izgine iz predlogov.
Potekla živila so izključena. Nalaganje predlogov ne blokira ročnega vnosa.

Dodani so AGENTS.md, dva projektna skilla, specifikacija/načrt/naloge in razdelek
README »Agentno programiranje«. Načrt je uporabnik potrdil pred implementacijo.

## Orodje in posegi

- Orodje: Codex; model GPT-6.1-Sol (potrdil uporabnik iz izbirnika seje).
- Trije uporabnikovi popravki/usmeritve: odstranitev prve nedelujoče konfiguracije, opustitev Playwrighta in zahteva po končni minimalni konfiguraciji, ki izpolni nalogo.
  Uporabnik je ročno odstranil .codex/ in omogočil poln dostop za lokalna preverjanja.
- AGENTS.md zahteva majhno preverjeno konfiguracijo, prepoveduje Playwright za to nalogo in določa, da vse pushe izvaja uporabnik.
- Skill `add-frontend-feature` je bil uporabljen pri ločitvi testljive logike, uporabi
  obstoječega API odjemalca in UI gradnikov ter ohranitvi validacije.
- GitHub MCP je prebral workflow na main. Konfigurirani docs MCP je dejansko prebral US-10 in zavrnil dostop zunaj docs/. Dokazi so v docs/agent-programming.md.
- Dodana je minimalna Codex konfiguracija: omejen sandbox, pravila nevarnih ukazov in en Prettier hook.

## Preverjanje

Node 24.23.0, pnpm 11.9.0: lint, test:cov, build in package:deploy so uspeli.
Lokalno je bila uporabljena zastavica `--config.verify-deps-before-run=false`
zaradi preverjanja lokalne namestitve. CI workflow je nespremenjen.
64 testov (40 frontend, 24 backend); 18 novih primerov. Novi modul: 100 % vrstic,
stavkov in funkcij ter 95,45 % vej.

`python3 scripts/check-agent-setup.py` preverja dejanski MCP protokol, dostop zunaj docs/,
sintetične skrivnosti v sandboxu, pravila za nevarne ukaze in formatter v začasnem repozitoriju.

## Še pred oddajo

- Izvedi ročni UI pregled po docs/agent-programming.md in osebni pregled PR.
- Po pushu preveri zelen GitHub CI.
- V lokalnem Codex CLI preglej in zaupaj formatter hooku prek `/hooks`; globalnih nastavitev agent ni spreminjal.
