---
name: add-frontend-feature
description: Dodaj ali razširi stran, dialog ali uporabniški tok v SvelteKit frontendu Leftover po obstoječih feature konvencijah, s testi poslovne logike.
---

# Dodaj frontend funkcionalnost

Preberi AGENTS.md, uporabniško zgodbo, ustrezni wireframe in pregledan načrt v docs/specs/.
Preglej obstoječi frontend/src/lib/features/<funkcionalnost>/ in pripadajočo src/routes/ pot.

- Strani sestavljajo komponente; ponovljivo vedenje sodi v features/<ime>/lib/.
- API klice vodi prek obstoječih api/*.api.ts in shared/lib/api.ts, da ohraniš avtentikacijo.
- Med funkcionalnostmi uporabi index.ts; znotraj funkcionalnosti obstoječe relativne .js uvoze.
- Uporabi Svelte 5 rune in shared/ui gradnike; besedila, števila in dostopne oznake naj sledijo slovenskim vzorcem.
- Ohrani omejitve gostov ter ločitev gospodinjstev. Ob spremembi gospodinjstva ne prikazuj podatkov prejšnjega.
- Obrazec naj uporablja obstoječo Zod validacijo; ob osvežitvi podatkov ohrani že vnesene vrednosti.
- Uporabi obstoječe depends/invalidate ključe za osveževanje; ne dodajaj skrivnosti v frontend.
- Poslovno logiko izloči v čiste funkcije z injiciranim datumom, kadar je odvisna od časa.
- Vitest *.spec.ts naj preveri sprejemne kriterije in robne primere.
- Pri datumih preveri meje dni in koledarski prehod; pri predlogih preveri prazne podatke, izbrane postavke in omejitev števila.
- Test čiste funkcije ne dokazuje delovanja dialoga: izvedi tudi ročne korake za UI, kadar je okolje na voljo.

Po spremembah zaženi preverjanja iz AGENTS.md. V docs/agent-programming.md zapiši,
katere konkretne odločitve je usmeril ta skill; uporabe ne označi kot izvedene vnaprej.
