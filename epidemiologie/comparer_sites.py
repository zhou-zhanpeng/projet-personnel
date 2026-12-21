"""Appariement sur les dates exactes, sans lissage. Python 3.9+."""
import csv
from datetime import date, timedelta
from math import isfinite
from pathlib import Path
from hashlib import sha256
from itertools import groupby
from collections import Counter

source = Path(__file__).resolve().parent / "data/raw/covid19-wastewater.csv"
if sha256(source.read_bytes()).hexdigest() != "d4949724586794e712045984dc8f3d76022e5bcd68aebd0c7f4ba730d1c886a2":
    raise ValueError("Vérifier la version de l’archive avant la comparaison.")
sites = {"Montreal North": {}, "Montreal South": {}}
with source.open(encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        if r["Location"] not in sites or (r["measureid"],r["fractionid"],r["pruid"]) != ("covN2","solid","24"):
            continue
        series = sites[r["Location"]]
        d = date.fromisoformat(r["Date"])
        if d in series:
            raise ValueError(f"Date en double : {d}")
        v = float(r["viral_load"])
        if not isfinite(v):
            raise ValueError(f"Valeur non finie : {d}")
        series[d] = v

def mondays(dates):
    return {d-timedelta(days=d.weekday()) for d in dates}

n, s = sites.values()
common = sorted(n.keys() & s.keys())
both = sorted(mondays(n) & mondays(s))
print("Dates Nord, Sud, communes :",len(n),len(s),len(common))
print("Bornes :",common[0],common[-1])
print("Intervalles en jours et effectifs :",Counter((b-a).days for a,b in zip(common,common[1:])))
print("Semaines avec les deux sites :",len(both))
print("Semaines avec au moins une paire de même date :",len(mondays(common)))
runs = [list(g) for _,g in groupby(enumerate(sorted(mondays(common))),lambda p:p[1]-timedelta(weeks=p[0]))]
longest = max(runs,key=len)
print("Plus longue suite de semaines appariées :",len(longest),longest[0][1],longest[-1][1]+timedelta(days=6))
