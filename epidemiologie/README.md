# Surveillance de la circulation virale à Montréal

**Étude pilote · Montréal-Nord**  
**État du projet** — Vérification des données à entreprendre.

## Question de départ

À Montréal-Nord, la moyenne des trois dernières semaines permet-elle de mieux prévoir la valeur de la semaine suivante que la dernière observation seule ?

## 1. Définir ce qu’on mesure

Avant le premier graphique, consigner la source, le virus suivi, l’indicateur, son unité, la définition d’une semaine et les dates de début et de fin. Vérifier ce que la zone géographique représente et quelle population est couverte.

## 2. Reconstituer le calendrier

Le décompte préliminaire indique 189 semaines renseignées sur 191 attendues. Il reste à le reproduire à partir des données sources.

- [ ] Construire un calendrier avec une ligne par semaine attendue.
- [ ] Vérifier les doublons et distinguer une semaine absente, une mesure manquante et un zéro observé.
- [ ] Repérer les dates des lacunes et vérifier si elles sont consécutives.
- [ ] Tracer la série brute en laissant les lacunes visibles.

**Premier livrable** — Un graphique hebdomadaire accompagné d’un tableau indiquant les semaines manquantes et leur statut.

## 3. Comparer deux prévisions

À la fin de la semaine *t*, former deux prévisions pour *t + 1*.

| Méthode | Prévision |
|---|---|
| Dernière valeur | Valeur observée en semaine *t* |
| Moyenne mobile | Moyenne des valeurs en *t − 2*, *t − 1* et *t* |

Utiliser trois semaines calendaires consécutives. Si une valeur manque, laisser la moyenne indisponible. Comparer les erreurs absolues moyennes sur les mêmes semaines de test, en conservant l’ordre chronologique. Indiquer combien de semaines ont été retenues.

## Données et confidentialité

Conserver les fichiers de travail locaux dans `data/raw/`. Documenter les conditions de réutilisation avant tout partage. Aucun jeu de données n’est inclus à ce stade.
