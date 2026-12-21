"""Python 3.9+ ; bibliothèque standard. Fichier source conservé localement."""
from pathlib import Path
import csv
from datetime import date, timedelta
from math import isfinite
from collections import Counter
from hashlib import sha256

base = Path(__file__).resolve().parent
source = base / 'data/raw/covid19-wastewater.csv'
expected = 'd4949724586794e712045984dc8f3d76022e5bcd68aebd0c7f4ba730d1c886a2'
if sha256(source.read_bytes()).hexdigest() != expected:
    raise ValueError("Version différente du CSV. Vérifier la provenance avant de recalculer.")

days, rows, valid = Counter(), Counter(), Counter()
zeros = 0
with source.open(encoding='utf-8-sig', newline='') as f:
    for r in csv.DictReader(f):
        if (r['Location'], r['measureid'], r['fractionid'], r['pruid']) != ('Montreal North', 'covN2', 'solid', '24'):
            continue
        d = date.fromisoformat(r['Date'])
        week = d - timedelta(days=d.weekday())
        days[d] += 1
        rows[week] += 1
        try:
            value = float(r['viral_load'])
        except (ValueError, TypeError):
            continue
        if isfinite(value):
            valid[week] += 1
            zeros += int(value == 0)

if not rows:
    raise ValueError('Sélection vide')
n = (max(rows) - min(rows)).days // 7 + 1
weeks = [min(rows) + timedelta(weeks=i) for i in range(n)]
with (base / 'audit_hebdomadaire.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['lundi', 'lignes', 'valeurs_numeriques'])
    writer.writerows((w, rows[w], valid[w]) for w in weeks)
print(min(days), max(days), 'lignes', sum(rows.values()), 'valeurs', sum(valid.values()))
print('dates répétées', sum(v-1 for v in days.values()), 'zéros', zeros)
print(len(valid), '/', n, f'({len(valid)/n:.2%})')
for w in weeks:
    if not valid[w]:
        print(w, w + timedelta(days=6), 'sans ligne' if not rows[w] else 'sans valeur finie')
print('fenêtres complètes de trois semaines', sum(all(valid[w] for w in weeks[i:i+3]) for i in range(n-2)))
