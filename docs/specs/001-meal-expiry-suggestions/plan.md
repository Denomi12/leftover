# Tehnični načrt: US-10

Status pregleda: **odobreno**. Uporabnik je 2026-12-02 potrdil izvedbo z »ok. implement now«.

## Implementacija

1. Uporabi projektni skill `.agents/skills/add-frontend-feature/SKILL.md`.
2. Dodaj čisto logiko v `frontend/src/lib/features/planned-meal/lib/meal-suggestions.ts`:
   filtriranje okna danes–danes + 3 dni, izločanje izbranih sestavin, razvrščanje po roku in največ pet predlogov.
   Današnji datum podaj kot argument za ponovljive teste. Uporabi koledarske datume in Europe/Ljubljana.
3. V obstoječem `planned-meal-dialog.svelte` ob odprtju novega obroka pridobi zalogo prek `foodItemApi.list(householdId)`.
   Ob ponovnem odprtju pridobi sveže podatke; ob zaprtju ali spremembi gospodinjstva prezri zastarele odgovore.
   Loči nalaganje, napako z možnostjo ponovitve in prazen seznam. Ohrani ročni vnos.
4. Pred sestavinami prikaži razdelek z imenom, količino, enoto in rokom. Uporabi obstoječe gumbe in oblikovanje.
   Izbor prenesi v obstoječi seznam sestavin. Ohrani delno izpolnjene vrstice in omejitev 50 sestavin.
5. Predloge izpelji iz zaloge in trenutnih sestavin, da dodajanje in odstranjevanje takoj posodobita seznam.
   Ne spreminjaj obstoječega API payload formata, backend storitev ali baze.

Obstoječi `expiringFoodItems` vključuje tudi potekla živila, zato ga za ta seznam ne uporabimo neposredno.
Ujemanje imena in dimenzije enote naj sledi backend `planned-meal/utils/stock.ts`.

## Preverjanje

- Vitest: danes, +3, +4, včeraj, brez roka, ničelna količina, prehod meseca in leta.
- Vitest: največ pet, vrstni red, več zapisov istega živila, različna velikost črk, združljive in nezdružljive enote.
- Vitest: izločanje izbranega živila in ponovna ponudba po odstranitvi, prenos količine/enote in omejitev sestavin.
- Nov modul vključi v frontend pokritost; obstoječih pragov ne znižuj.
- Ročno preveri klik, spremembo količine, shranjevanje, prazen seznam, napako, zapiranje/odpiranje in menjavo gospodinjstva.
- Zaženi `pnpm lint`, `pnpm test:cov`, `pnpm build` in `pnpm package:deploy`.

## Oddaja

Veja: `feat/agent-programming`. Brez sprememb CI/CD, migracij in okoljske konfiguracije.
Dokumentiraj dejansko uporabo skilla, popravke agenta in rezultate preverjanj.
Pred pushom se ustavi: uporabnik izvede push. Nato sledi PR, zelen CI in uporabnikov ročni pregled.
