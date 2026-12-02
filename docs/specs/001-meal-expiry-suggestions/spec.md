# US-10: Predlog porabe živil pred iztekom roka

Status: implementirano po uporabnikovi potrditvi načrta 2026-12-02; ročni UI pregled še čaka.
Vir: [US-10](../../05-uporabniske-zgodbe.md#us-10).

Kot član gospodinjstva želim pri sestavljanju novega obroka videti živila,
ki jim bo kmalu potekel rok, da jih pravočasno porabim.

## Sprejemni kriteriji

1. Obrazec za nov obrok prikaže »Predlagamo, da porabite« z največ petimi živili iz trenutnega gospodinjstva.
2. Predlagana so živila s pozitivno količino in rokom danes ali v naslednjih treh koledarskih dneh, vključno s tretjim dnem. Potekla živila in živila brez roka niso vključena.
3. Predlogi so urejeni od najbližjega roka uporabe.
4. Klik prenese ime, celotno količino posameznega zapisa zaloge in enoto v sestavine. Uporabnik lahko količino zmanjša.
5. Živilo, ki je že dodano med sestavine, izgine iz predlogov. Po odstranitvi sestavine je lahko znova predlagano.
6. Če ustreznih predlogov ni, razdelek ni prikazan.
7. Nalaganje predlogov ali njegova napaka ne prepreči ročnega vnosa in shranjevanja obroka.
8. Izbira predloga ne spreminja zaloge. Shranjevanje in pravice gostov uporabljajo obstoječe preverjanje.

## Predlagane odločitve za pregled

- »Danes« pomeni datum v Europe/Ljubljana, skladno z backendom; datum obroka ne premakne okna predlogov.
- Za isto normalizirano ime in združljivo enoto (g/kg, ml/l, kos, porcija) ponudimo najprej zapis z najzgodnejšim rokom. Klik prenese količino tega zapisa, ne vsote vseh zapisov.
- Ročno vnesena sestavina z istim imenom in združljivo enoto prav tako skrije predlog; velikost črk in okoliški presledki se ne upoštevajo.
- Klik izpolni povsem prazno začetno vrstico ali doda novo. Delno vnesene vrstice se ohranijo.
- Velja obstoječa omejitev 50 sestavin. Predlogi so namenjeni novemu obroku; urejanje ohrani trenutni vmesnik.

## Izven obsega

Rezervacije živil, nove končne točke, spremembe baze in migracij, samodejna poraba zaloge.
