# Navodila za agente

## Projekt in kontekst

- Leftover: pnpm workspace; SvelteKit/Svelte 5 frontend, NestJS backend, PostgreSQL/TypeORM.
- Pred spremembo preberi README.md in ustrezno zgodbo v docs/05-uporabniske-zgodbe.md.
- Za podatkovni model preberi docs/03-podatkovni-model.md; za arhitekturo docs/04-arhitektura-in-tehnoloski-sklad.md.
- Pred arhitekturnimi odločitvami preberi ustrezne docs/adr/*.md; uporabi obstoječo ADR predlogo.
- Za uporabniški vmesnik preglej docs/06-wireframes.md in docs/wireframes/.
- Aktivna specifikacija, načrt in naloge: docs/specs/001-meal-expiry-suggestions/.
- Pred implementacijo nove zgodbe naj uporabnik pregleda tehnični načrt; status pregleda zapiši v plan.md.

## Struktura

- frontend/src/routes/: poti in nalaganje podatkov; frontend/src/lib/features/: funkcionalnosti.
- frontend/src/lib/shared/: skupni API odjemalec, UI gradniki in pomožne funkcije.
- backend/src/modules/: controller, service, repository, DTO in mapper po funkcionalnostih.
- backend/src/utils/: skupne vloge, tipi, guardi in dekoratorji.
- backend/libs/db/: entitete, podatkovni vir in migracije.
- scripts/: priprava in preverjanje namestitve; .github/workflows/: obstoječi CI/CD.
- .agents/skills/: ponovljiva postopka add-api-endpoint in add-frontend-feature.
- docs/agent-programming.md: potek dela, dokazi in preostale zahteve naloge.

## Ukazi (iz korena, Node.js 24 in pnpm 11.9.0)

- Namestitev: `pnpm install --frozen-lockfile`.
- Celoten Docker razvoj: `pnpm docker:up` (okolje pripravi uporabnik po README).
- Samo baza: `pnpm db:up`; obe aplikaciji: `pnpm dev`.
- Frontend: `pnpm --filter frontend dev`; backend: `pnpm --filter backend dev`.
- Frontend lint + Svelte/TypeScript: `pnpm --filter frontend lint`.
- Backend lint: `pnpm --filter backend lint`.
- Frontend testi: `pnpm --filter frontend test`; backend testi: `pnpm --filter backend test`.
- Pred oddajo VEDNO sam zaženi `pnpm lint`, `pnpm test:cov`, `pnpm build` in `pnpm package:deploy`.
- Formatiraj le spremenjene datoteke: `pnpm exec prettier --write <poti>`.
- Za preverjanje formata uporabi `pnpm exec prettier --check <poti>`.
- Zapiši dejanske rezultate; če ukaza ne moreš izvesti, navedi razlog, ne trdi, da je uspel.
- Ne nižaj pragov pokritosti (90 % vrstic/stavkov/funkcij, 85 % vej) za odpravo padca.

## Konvencije

- TypeScript; 2 presledka, enojni narekovaji, podpičja; uporabi obstoječi Prettier.
- Datoteke in direktoriji: kebab-case; razredi/tipi PascalCase; funkcije/spremenljivke camelCase.
- Testi: *.spec.ts ob modulu; Vitest. Preverjaj vedenje in robne primere.
- Svelte 5: $props, $state, $derived; obstoječi UI gradniki in slovenska besedila.
- Med frontend funkcionalnostmi uvažaj prek njihovega index.ts; ohrani obstoječe .js končnice uvozov.
- Backend: controller za HTTP, service za pravila, repository za bazo; DTO validacija in Swagger.
- Vse podatke omeji na trenutno gospodinjstvo; ohrani JWT, HouseholdGuard in pravice gostov.
- Za datume ne uporabljaj razlike v milisekundah za štetje koledarskih dni; upoštevaj časovni pas domene.

## Varnost in oddaja

- Delaj na ločeni veji, oddaja prek PR v main. Uporabnik izvaja VSE pushe.
- Ne izvajaj git push (tudi prek MCP), force-push, merge ali produkcijske namestitve.
- Ko je potreben push, ustavi delo in podaj uporabniku točen ukaz; nadaljuj po njegovi potrditvi.
- Brez izrecne potrditve ne spreminjaj backend/libs/db/migrations/, .github/workflows/,
  .env*, Dockerfile datotek, docker-compose.yml ali Railway/deploy konfiguracije.
- Ne ustvarjaj .codex/, hookov ali nastavitev agenta in ne spreminjaj globalne konfiguracije. Uporabnik je odstranil nedelujočo konfiguracijo in zahteva preprost pristop.
- Ne beri ali izpisuj .env, zasebnih ključev, .aws/ ali drugih poverilnic. Uporabi dokumentirano obliko .env.example.
- MCP uporablja uporabnikovo obstoječo povezavo; poverilnic ne zapisuj v repozitorij ali dnevnik.
- Ne izvajaj rm -rf, git reset --hard ali drugih ukazov, ki odstranijo uporabnikovo delo.
- To so navodila za agenta, ne tehnično uveljavljene omejitve; veljajo tudi omejitve gostiteljskega okolja.
- Prettier zaženi izrecno po urejanju; samodejnih hookov ne dodajaj.

- Za to nalogo ne nameščaj ali uporabljaj Playwrighta; uporabnik želi obstoječe teste in ročni UI pregled.
