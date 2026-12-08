# Trénink vlastního LLM – MiniGPT

## Cíl
Cílem bylo natrénovat malý jazykový model podle školního návodu a následně zkusit zlepšit jeho výsledky změnou nastavení. Model používá dekodérový Transformer a předpovídá další token v textu. Nejde o univerzálního chatbota.

## Data a postup
Trénovací text je `data/bila_velryba.txt`. Posledních přibližně 10 % textu je vyhrazeno pro validaci. Použit je BPE tokenizer se slovníkem 3000 tokenů a seed 42. Trénování probíhá na CPU pomocí Pythonu a PyTorch.

- Základ: 4 vrstvy, 4 attention hlavy, šířka 128, kontext 64, 10 epoch.
- V1: stejná architektura, 25 epoch. Zkoumá vliv delšího trénování.
- V2: 6 vrstev, 6 hlav, šířka 192, kontext 128, plán 25 epoch a časový limit 30 minut. Výsledek je započítán pouze v případě dokončeného měření.

## Výsledky
V původním běhu bylo naměřeno BPC 2,320 (4,2 minuty). V1 dosáhla BPC 2,202 (7,7 minuty), tedy přibližně o 5,09 % méně. Počet parametrů obou modelů byl přibližně 1,19 milionu. Nižší BPC znamená lepší předpověď na validačním textu. Výsledek neznamená, že model umí spolehlivě odpovídat na otázky nebo že je lepší na jiných datech.

Aktuální výsledky všech dokončených běhů jsou v [tabulce a závěru](VYSLEDKY.md) a v [grafu BPC](graf_bpc.svg). Při generování textu nižší teplota zpravidla vede k předvídatelnějšímu výstupu, vyšší teplota k rozmanitějšímu, ale méně souvislému textu.

## Spuštění
1. Rozbalit projekt, mít nainstalovaný Python 3.11–3.14.
2. Spustit `START.bat`. Při prvním spuštění se nainstalují závislosti a následně se spustí trénink podle `nastaveni.toml`.
3. Pro jiný experiment změnit nastavení nebo zkopírovat uložené nastavení z příslušné složky ve `vystup/`.
4. Pomocí `generuj.bat` lze generovat text s uloženým modelem.
5. Pomocí `VYSLEDKY.bat` se z naměřeného CSV vygeneruje tabulka, graf a závěr bez dalšího tréninku.

## Soubory
- `src/` – zdrojové kódy modelu, tokenizeru, tréninku a generování.
- `nastaveni.toml` – aktuální konfigurace.
- `vystup/vysledky.csv` – naměřené výsledky.
- `vystup/<pokus>/` – uložená konfigurace, tokenizer, průběh a nejlepší checkpoint `model.pt` daného pokusu.
- `VYSLEDKY.md`, `graf_bpc.svg` – automatické porovnání dokončených běhů.

## Zdroje
Školní balíček LLM-trenink a jeho návod. ChatGPT – pomoc s opravou spouštění, volbou konfigurace a zpracováním výsledků.
