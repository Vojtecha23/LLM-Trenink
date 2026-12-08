# Naměřené výsledky

Nižší validační BPC je lepší. Tabulka obsahuje všechny zaznamenané běhy.

| Pokus | Vrstvy | Hlavy | Šířka | Kontext | Epochy | Parametry | Minuty | BPC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| zaklad | 4 | 4 | 128 | 64 | 10,0 | 1185536 | 3,3 | 2,320 |
| zaklad | 4 | 4 | 128 | 64 | 10,0 | 1185536 | 4,2 | 2,320 |
| vlastni_v1 | 4 | 4 | 128 | 64 | 25,0 | 1185536 | 7,7 | 2,202 |
| vlastni_v2 | 6 | 6 | 192 | 128 | 25,0 | 3270144 | 17,9 | 2,251 |

## Závěr

Nejnižší naměřené BPC má pokus **vlastni_v1**: **2,202**.
Uložený model: `vystup/2026-12-08_113521_vlastni_v1/model.pt`.
Oproti poslednímu základnímu běhu je BPC nižší o 5.09 %.

Porovnání platí pro použitou validační sadu. Změny více parametrů současně neumožňují určit vliv každého zvlášť.
