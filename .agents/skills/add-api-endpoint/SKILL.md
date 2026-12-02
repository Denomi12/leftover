---
name: add-api-endpoint
description: Dodaj ali razširi NestJS REST končno točko v Leftover z obstoječimi DTO, gospodinjskimi pravicami, Swaggerjem in Vitest testi.
---

# Dodaj API končno točko

Preberi AGENTS.md, ustrezno uporabniško zgodbo in pregledan načrt v docs/specs/.
Kot vzorec preglej backend/src/modules/food-item/ in modul, ki ga spreminjaš.

- HTTP pot in dekoratorje umesti v controller, poslovna pravila v service, poizvedbe v repository.
- Ohrani JwtAuthGuard, HouseholdGuard in CurrentHouseholdMember. Household ID vzemi iz preverjenega članstva.
- Mutacije omeji z HouseholdRoles; gost ne sme spreminjati podatkov.
- Tudi poizvedba po ID zapisa mora vključiti householdId; preveri primer drugega gospodinjstva.
- Request DTO uporablja class-validator; response DTO in controller dokumentiraj s Swaggerjem.
- Ohrani ločene request/response DTO, mapperje, barrel izvoze in .js končnice uvozov.
- Entiteto in migracijo predlagaj le, če je potrebna; za migracije pridobi izrecno potrditev.
- V *.spec.ts preveri uspeh, neveljavne podatke, manjkajoč zapis in dovoljenja na ravni, kjer se izvajajo.
- Test service metode sam po sebi ne dokazuje izvajanja HTTP guardov; to omejitev jasno navedi.

Zaženi lint, teste s pokritostjo, build in package:deploy iz AGENTS.md.
V tasks.md označi le dejansko zaključene naloge in zapiši rezultate preverjanj.
