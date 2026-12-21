"""Après verifier.py, exécuter avec matplotlib installé."""
import csv
from pathlib import Path
from datetime import date, timedelta
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

base = Path(__file__).resolve().parent
with (base / 'audit_hebdomadaire.csv').open() as f:
    series = [(date.fromisoformat(r['lundi']), int(r['valeurs_numeriques'])) for r in csv.DictReader(f)]
fig, ax = plt.subplots(figsize=(11, 2.9))
x,y = zip(*series)
ax.bar(x, y, width=5, color='#12655d', align='edge')
for d, v in series:
    if not v:
        ax.scatter(d + timedelta(days=3), 0, marker='x', s=45, color='#c34724', zorder=5, clip_on=False)
ax.set_xlim(x[0],x[-1]+timedelta(days=7))
ax.set_yticks(range(max(y)+1))
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1,7]))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax.spines[['top','right']].set_visible(False)
ax.set_title('Site « Montreal North »  |  Nombre de valeurs publiées par semaine',loc='left',pad=14)
ax.set_xlabel('Croix orange : semaines sans ligne dans le fichier de l’ASPC (lundi au dimanche)', labelpad=10)
fig.tight_layout()
fig.savefig(base/'couverture.png',dpi=125)
