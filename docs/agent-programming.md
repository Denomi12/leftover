# Agentno programiranje

## Potek in dokazi

- Orodje: Codex; model GPT-6.1-Sol (potrdil uporabnik iz izbirnika seje).
- Lokalna veja: `feat/agent-programming`. Agent ni izvedel pusha.
- GitHub MCP je v začetni seji uspešno izvedel `get_file_contents` za `Gal5elin/leftover`,
  `.github/workflows/ci-cd.yml`, `refs/heads/main`.
  Commit vira: `a61fc8754e33d3e84b477d2830c86ad2f3f2ff53`.
  Pregled je potrdil jobe lint/build/test ter deploy ob pushu na main.
- Dva vsebinska popravka uporabnika: odstranitev nedelujoče `.codex/` konfiguracije in opustitev nepotrebnega Playwright preverjanja.
  AGENTS.md prepoveduje ponovno dodajanje nastavitev agenta in hookov. Playwright je bil odstranjen iz začasne namestitve in browser predpomnilnika; projektnih odvisnosti ni spreminjal.
- US-10: uporabnik je načrt odobril z »ok. implement now«. Funkcionalnost in testi so implementirani z uporabo skilla `add-frontend-feature`.

## Preprost način dela

Navodila so v `AGENTS.md`, ponovljiva postopka v `.agents/skills/`, specifikacija v `docs/specs/`.
Formatter in preverjanja agent izvaja z izrecnimi ukazi, brez hookov.
Ne spreminjaj uporabnikove obstoječe MCP povezave ali globalnih nastavitev.
Varnostna pravila v AGENTS.md so navodila, ne tehnične blokade dostopa.

## Preostale zahteve in omejitve

Naloga zahteva konfiguracijo MCP v repozitoriju, tehnične varnostne omejitve in,
če jih orodje podpira, formatter/linter hook. Po uporabnikovi odstranitvi konfiguracije
in prepovedi hookov te zahteve ostajajo neizpolnjene; uspešna uporaba MCP iz prejšnje
seje ne dokazuje ponovljive projektne konfiguracije.

V končni PR dodaj dejanske rezultate preverjanj, uporabo skilla, potrjeno oznako modela,
končno število posegov ter odkrit opis teh omejitev. Osebni pregled PR in oddajo v Moodle opravi uporabnik.

## Izhodiščna preverjanja

Dne 2026-12-02 so bili izvedeni ukazi iz AGENTS.md. Dnevniki `pnpm lint`,
`pnpm test:cov` in `pnpm build` kažejo zaključene korake obeh aplikacij.
`pnpm package:deploy` je padel z `spawnSync git EPERM` pri branju Git SHA
v omejenem okolju. Pakiranja zato ne označujemo kot uspešnega.
Preverjanje je teklo z Node 26.13.1; ponovitev z različico Node 24 iz CI še čaka.

Prettier preverjanje dokumentacije in `git diff --check` sta uspela.
Frontmatter obeh skillov je bil preverjen neposredno. Priloženi validator
`quick_validate.py` ni mogel teči, ker okolje nima modula PyYAML.

## Ponovitev pakiranja s polnim dostopom

Po spremembi dovoljenj je napaka `spawnSync git EPERM` izginila.
Manjkajoči offline predpomnilnik smo napolnili z `pnpm fetch` v začasnem
direktoriju s kopijo lockfile in s pripravo backend deploy paketa v `/tmp`.
Pakiranje je nato uspelo z ukazom
`pnpm --config.verify-deps-before-run=false package:deploy` (exit 0).
Zastavica je obšla lokalno samodejno preverjanje odvisnosti, ki je zahtevalo
ponovno namestitev in padlo brez TTY; ne spreminja projektne konfiguracije.
Pripravljena sta `.artifacts/backend/backend.tar.gz` in
`.artifacts/frontend/frontend.tar.gz` za commit
`a61fc8754e33d3e84b477d2830c86ad2f3f2ff53`. Preverjanje je bilo z Node 26.13.1.
Skripta, workflow, lockfile in konfiguracija agenta niso bili spremenjeni.

## Implementacija in končno preverjanje

Skill `add-frontend-feature` je usmeril ločitev čiste logike v `meal-suggestions.ts`,
uporabo obstoječega `foodItemApi` in UI gradnikov, rune `$derived`, ohranitev
Zod validacije ter injiciranje koledarskega datuma v teste. Predlogi uporabljajo
Europe/Ljubljana in enako razvrstitev merskih dimenzij kot backend.
Dialog ob odprtju osveži zalogo; cleanup prepreči uporabo zastarelih odgovorov.

Node 24.23.0 je bil prenesen v `/tmp` in preverjen z uradnim SHA-256 seznamom.
S pnpm 11.9.0 so uspeli vsi štirje ukazi (exit 0):

- `pnpm --config.verify-deps-before-run=false lint` (Svelte: 0 napak, 0 opozoril).
- `pnpm --config.verify-deps-before-run=false test:cov` (40 frontend + 24 backend testov).
- `pnpm --config.verify-deps-before-run=false build`.
- `pnpm --config.verify-deps-before-run=false package:deploy`.

Zastavica je lokalni obhod pnpm samodejne preverbe namestitve; CI konfiguracija
ostaja nespremenjena. Novi modul ima 100 % pokritost vrstic/stavkov/funkcij
in 95,45 % vej; obstoječi pragovi ostajajo enaki. Dodanih je 18 testnih primerov.
Lint je med razvojem zaznal preozko izpeljan UUID tip vrstice; agent ga je
popravil z eksplicitnim tipom `IngredientDraft[]`, brez uporabnikovega posega.

Playwright ni bil uporabljen za UI preverjanje. Začasna namestitev
`/tmp/leftover-browser` in preneseni Chromium/FFmpeg so odstranjeni.
Obstoječe omembe `@vitest/browser-playwright` v lockfile so bile prisotne
že v HEAD in niso novo dodana odvisnost. Lockfile in package.json so nespremenjeni.

### Ročni pregled pred združitvijo

- V zalogo dodaj živila z roki včeraj, danes, +3 in +4 dni ter živilo brez roka.
  V novem obroku pričakuj samo danes in +3, največ pet, najprej najzgodnejši rok.
- Klikni predlog: preneseta se količina in enota, predlog izgine. Zmanjšaj količino,
  odstrani sestavino in preveri ponoven predlog. Shrani in preveri prikaz obroka.
- Preveri prazno zalogo, napako API in »Poskusi znova« ter ohranitev ročnega vnosa.
- Zapri/odpri dialog in zamenjaj gospodinjstvo: predlogi morajo pripadati trenutnemu gospodinjstvu.
- Kot gost ne smeš ustvariti obroka; pri urejanju se predlogi ne prikazujejo.
- Na ozkem zaslonu preveri vidnost in dosegljivost gumbov.

Ta ročni pregled še ni izveden. Prav tako še nista izvedena oddaljeni CI in osebni pregled PR.
