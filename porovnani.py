"""Vytvoří tabulku a SVG graf ze skutečných naměřených výsledků."""
import csv
from pathlib import Path
from html import escape

root = Path(__file__).resolve().parent
path = root / 'vystup' / 'vysledky.csv'
if not path.exists():
    raise SystemExit('Chybí vystup/vysledky.csv. Nejdříve dokonči trénink.')
with path.open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f, delimiter=';'))
rows = [r for r in rows if r.get('val_bpc')]
if not rows:
    raise SystemExit('CSV neobsahuje žádné výsledky.')

def bpc(r):
    return float(r['val_bpc'].replace(',', '.'))

def fmt(n):
    return f'{n:.3f}'.replace('.', ',')

best = min(rows, key=bpc)
base = next((r for r in reversed(rows) if r['pokus'] == 'zaklad'), None)
lines = ['# Naměřené výsledky', '', 'Nižší validační BPC je lepší. Tabulka obsahuje všechny zaznamenané běhy.', '',
         '| Pokus | Vrstvy | Hlavy | Šířka | Kontext | Epochy | Parametry | Minuty | BPC |',
         '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:
    lines.append('| ' + ' | '.join(r[k] for k in ('pokus','vrstvy','hlavy','sirka','kontext','epochy','parametry','minut','val_bpc')) + ' |')
lines += ['', '## Závěr', '', f"Nejnižší naměřené BPC má pokus **{best['pokus']}**: **{fmt(bpc(best))}**.",
          f"Uložený model: `vystup/{best['slozka']}/model.pt`."]
if base and bpc(base) > 0:
    diff = (bpc(base)-bpc(best))/bpc(base)*100
    lines.append(f'Oproti poslednímu základnímu běhu je BPC nižší o {diff:.2f} %.')
lines += ['', 'Porovnání platí pro použitou validační sadu. Změny více parametrů současně neumožňují určit vliv každého zvlášť.']
(root/'VYSLEDKY.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
width, height = 840, 120+52*len(rows)
limit = max(bpc(r) for r in rows)*1.12
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
       '<rect width="100%" height="100%" fill="white"/>', '<g font-family="Arial,sans-serif" fill="#172437">',
       '<text x="24" y="32" font-size="22" font-weight="bold">Porovnání validačního BPC</text>',
       '<text x="24" y="55" font-size="14">Nižší hodnota je lepší · osa začíná na nule</text>']
for i,r in enumerate(rows):
    y=80+i*52
    w=480*bpc(r)/limit
    label=escape(f"{i+1}. {r['pokus']}")
    color='#16805c' if r is best else '#64748b'
    svg += [f'<text x="24" y="{y+20}" font-size="14">{label}</text>',
            f'<rect x="250" y="{y}" width="{w:.1f}" height="28" rx="3" fill="{color}"/>',
            f'<text x="{260+w:.1f}" y="{y+20}" font-size="14">{fmt(bpc(r))}</text>']
svg += ['</g></svg>']
(root/'graf_bpc.svg').write_text('\n'.join(svg), encoding='utf-8')
print('Hotovo: VYSLEDKY.md a graf_bpc.svg')
