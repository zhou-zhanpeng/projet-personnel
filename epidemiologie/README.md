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

## Étude méthodologique proposée · Dépendance entre deux sites

**Question.** Une fois prise en compte l’histoire de chaque site, une valeur exceptionnellement élevée au Nord coïncide-t-elle avec une valeur exceptionnellement élevée au Sud ? L’indépendance est plus générale que cette seule coïncidence.

Référence de travail : Ghoudi, Nasri et Rémillard, [On Testing for Independence Between Generalized Error Models of Several Time Series](https://doi.org/10.1111/jtsa.70065). [Texte intégral](https://arxiv.org/pdf/2410.24003), sections 2, 4.5 et 6. Les auteurs étudient des données financières et de criminalité. Le transfert aux eaux usées est une proposition de ce projet.

### 1. Vérifier les calendriers

Exécuter `python3 comparer_sites.py` dans ce dossier avec le même CSV. Le script utilise les valeurs de `viral_load` sans moyenne mobile ni interpolation. Les filtres sont identiques à ceux de l’audit, en ajoutant le site « Montreal South ».

| Indicateur | Résultat |
|---|---:|
| Dates avec mesure au Nord | 435 |
| Dates avec mesure au Sud | 354 |
| Dates communes aux deux sites | 353 |
| Semaines contenant au moins une date commune | 175 |
| Plus longue suite de semaines avec une date commune | 147 |

Entre deux dates communes successives, les écarts vont de 1 à 86 jours. Une ligne de décalage ne correspond donc pas à un délai fixe. La séquence du lundi 8 février 2021 au dimanche 3 décembre 2023 constitue une fenêtre candidate pour l’apprentissage. Une possibilité consiste à conserver la première date commune de chaque semaine. Cela perd des informations et les jours de prélèvement varient. Tester la sensibilité à la dernière date commune et vérifier les protocoles de mesure avant de choisir.

### 2. Comprendre les erreurs généralisées

Pour un modèle continu, calculer le percentile de chaque observation dans la distribution prédite à partir du passé du site. Une valeur de 0,95 indique une observation au 95e percentile prévu. Vérifier auparavant la nature des valeurs répétées et les éventuels seuils de détection. La section 4.5 prévoit une transformation randomisée pour les lois avec des masses ponctuelles.

### 3. Tester une hypothèse

Vérifier pour chaque série la calibration des percentiles et leur indépendance temporelle. Si les modèles conviennent, étudier les rangs des erreurs généralisées avec les tests de l’article. Commencer au décalage zéro. Définir les décalages supplémentaires avant les tests et tenir compte des comparaisons multiples.

Aucun test de dépendance ni modèle prédictif n’a encore été estimé. Une dépendance résiduelle ne démontre ni transmission entre sites ni amélioration des prévisions. Pour examiner cette dernière, comparer hors échantillon un modèle utilisant le passé du Nord à un modèle ajoutant le passé du Sud, en respectant les dates de disponibilité des mesures.
