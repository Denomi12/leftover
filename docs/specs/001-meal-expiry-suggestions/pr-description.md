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
- Dva uporabnikova popravka: odstranitev nedelujoče konfiguracije/hookov in opustitev Playwrighta.
  Uporabnik je ročno odstranil .codex/ in omogočil poln dostop za lokalna preverjanja.
- AGENTS.md zdaj izrecno prepoveduje ponovno dodajanje teh nastavitev in določa, da vse pushe izvaja uporabnik.
- Skill `add-frontend-feature` je bil uporabljen pri ločitvi testljive logike, uporabi
  obstoječega API odjemalca in UI gradnikov ter ohranitvi validacije.
- GitHub MCP je prebral workflow na main; konkretni dokazi so v docs/agent-programming.md.

## Preverjanje

Node 24.23.0, pnpm 11.9.0: lint, test:cov, build in package:deploy so uspeli.
Lokalno je bila uporabljena zastavica `--config.verify-deps-before-run=false`
zaradi preverjanja lokalne namestitve. CI workflow je nespremenjen.
64 testov (40 frontend, 24 backend); 18 novih primerov. Novi modul: 100 % vrstic,
stavkov in funkcij ter 95,45 % vej.

## Še pred oddajo

- Izvedi ročni UI pregled po docs/agent-programming.md in osebni pregled PR.
- Po pushu preveri zelen GitHub CI.
- Zahteve naloge za konfiguracijo MCP v repozitoriju, tehnične varnostne omejitve
  in samodejni hook ostajajo neizpolnjene po uporabnikovi odstranitvi konfiguracije.
  Pisna navodila in obstoječa povezava MCP niso nadomestilo za te zahteve.
