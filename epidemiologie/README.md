# Surveillance du SARS-CoV-2 dans les eaux usées à Montréal

**Site « Montreal North » · Audit du calendrier historique**

Le fichier contient **435 valeurs numériques réparties sur 189 des 191 semaines calendaires** qui recoupent la période du 29 octobre 2020 au 22 juin 2024. Le nom désigne le site du fichier. Les limites de son bassin de collecte restent à confirmer avant toute interprétation par arrondissement.

## D’où viennent les nombres ?

1. Dans le CSV historique de l’Agence de la santé publique du Canada, sélectionner `Location = Montreal North`, `measureid = covN2`, `fractionid = solid` et `pruid = 24`. Utiliser `viral_load`, distinct du champ déjà lissé `seven_day_rolling_avg`. La charge virale ne donne pas un nombre de cas.
2. Rattacher chaque date au lundi de sa semaine. Le premier lundi est le 26 octobre 2020 et le dernier le 17 juin 2024. Il y a 1 330 jours entre ces deux lundis, donc **1 330 / 7 + 1 = 191 semaines**, bornes incluses. Les deux semaines aux extrémités ne sont que partiellement couvertes. Cette convention décrit l’archive et ne présume aucune fréquence de prélèvement.
3. Compter les semaines avec au moins une mesure numérique finie. Les 435 dates sont distinctes. Aucune valeur n’est nulle ou non numérique dans cette sélection.

| Semaine du lundi au dimanche | Lignes publiées |
|---|---:|
| 4 au 10 décembre 2023 | 0 |
| 18 au 24 décembre 2023 | 0 |

La couverture atteint **189 / 191 = 98,95 %**. Une absence de ligne ne prouve ni une absence de prélèvement ni une charge virale nulle. Les lacunes restent visibles dans le [calendrier des 191 semaines](audit_hebdomadaire.csv).

![Nombre de mesures par semaine, croix orange aux deux dates manquantes](couverture.png)

## Reproduire le résultat

Le fichier de référence est celui de l’archive locale `Audit_Montreal_Nord.zip` du 20 décembre 2026. Elle cite la [fiche du jeu de données](https://open.canada.ca/data/en/dataset/557423f9-8d0e-4904-8b5e-3d5ebe2a842e) et le [CSV historique](https://health-infobase.canada.ca/src/data/covidLive/wastewater/covid19-wastewater.csv). Le fichier brut reste hors du dépôt.

Depuis le dossier `epidemiologie`, placer le CSV dans `data/raw/covid19-wastewater.csv`. Le script vérifie l’empreinte SHA-256 de la copie auditée avant de compter les semaines.

```text
d4949724586794e712045984dc8f3d76022e5bcd68aebd0c7f4ba730d1c886a2
```

```sh
python3 verifier.py
python3 graphique.py
```

Le premier script utilise Python standard. Le second requiert Matplotlib. Les deux ont été exécutés. Une [version R de l’audit](audit.R) est aussi disponible, sans validation d’exécution à ce stade.

## Prochaine étape · Prévision à une semaine

Définir la mesure hebdomadaire en tenant compte du nombre variable de valeurs par semaine. Vérifier les unités, la comparabilité temporelle et les éventuelles révisions avant de modéliser.

La moyenne des trois dernières semaines prédit-elle mieux la valeur suivante que la dernière valeur seule ?

Sur 191 semaines, il existe 189 positions possibles pour une fenêtre de trois semaines. **184 fenêtres** seulement sont complètes. Les deux lacunes invalident cinq fenêtres distinctes, car l’une contient les deux lacunes. Ce nombre de fenêtres est distinct du nombre de semaines renseignées.

Pour chaque prévision, utiliser seulement les observations disponibles à la date considérée. Comparer les erreurs absolues moyennes sur les mêmes semaines de test, avec une cible observée et trois semaines précédentes renseignées. Aucun modèle n’a encore été évalué.
