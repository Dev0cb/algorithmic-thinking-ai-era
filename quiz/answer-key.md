# Corrigés des quiz

## Quiz d'ouverture

| Q | Réponse | Explication | Objectif mesuré |
|---|---|---|---|
| 1 | **C** | Des tests réussis montrent que le programme marche *sur ces cas*. Ils ne prouvent pas l'absence d'erreur sur les autres (idée classique formulée par Dijkstra). La démo de la moyenne le montre : le cas normal passe, six autres échouent. | O7, O9 |
| 2 | **B** | Un algorithme est une suite d'étapes précises et ordonnées, qui traite aussi les cas particuliers. A est vague, D délègue sans décrire, C confond algorithme et code (un algorithme peut s'écrire en français). | O1, O5 |
| 3 | **C** | La qualité de la réponse dépend surtout de la qualité de la spécification : règles, cas limites, critères de vérification. Le langage aide, mais ne dit rien du problème. | O8 |


## Quiz intermédiaire (fin de séquence 2)

| Q | Réponse | Explication | Objectif |
|---|---|---|---|
| 1 | **A** — Décomposition | Un gros problème est découpé en sous-problèmes indépendants, chacun confié à quelqu'un. | O2 |
| 2 | **C** — Abstraction | On ne garde que l'information qui change le résultat (arrêts, temps) ; la couleur du bus n'influence pas le temps de trajet. | O3 |
| 3 | **B** | Un algorithme exige des étapes non ambiguës. « Un moment » et « du sel » laissent l'exécutant deviner. Même problème que « solde suffisant » dans l'atelier 1. | O5 |

*Distracteurs à commenter* : Q1-B (on peut voir un motif « une liste par personne », mais l'action principale est le découpage) ; Q3-A (une recette précise *est* un algorithme, c'est l'analogie classique).

## Évaluation finale

| Q | Réponse | Explication | Objectif |
|---|---|---|---|
| 1 | **B** | « Au moins 8 » signifie `>= 8`. Avec exactement 8 caractères, `> 8` renvoie faux. Seul un test **à la frontière** révèle l'erreur ; A et C donnent le bon résultat. | O6, O9 |
| 2 | **B** | Les règles sont exécutées dans l'ordre écrit : débit d'abord, refus ensuite. Leçon de l'atelier 1 : tous les refus avant le débit. | O5, O6 |
| 3 | **C** | Il expose données, contraintes, objectifs, faisabilité, format et vérification. B ajoute un rôle mais aucune information sur le problème. Rappel : même C ne **garantit** pas une solution correcte. | O8 |
| 4 | **C** | Une affirmation de vérification par l'IA n'est pas une vérification. Le modèle peut produire une affirmation fausse avec assurance. On vérifie soi-même, en priorité les contraintes les plus risquées. D est excessif : l'IA reste utile. | O7, O9, O10 |
| 5 | **C** | Le comportement face au vide est une **règle à décider**. Retourner 0 ou 10 produit un faux chiffre silencieux ; planter n'informe pas l'utilisateur. Le choix doit être écrit dans la spécification. | O6, O8 |

## Barème indicatif

Évaluation finale : 1 point par question. 5/5 : maîtrise ; 3–4 : bonne compréhension, revoir les cas limites ; 0–2 : revoir le document de révision et le plan de 7 jours.

## Correspondance objectifs ↔ évaluation (couverture des 10 objectifs)

| Objectif | Activité | Évaluation |
|---|---|---|
| O1 Expliquer la pensée algorithmique | Séq. 2 | Ouverture Q2 |
| O2 Décomposer | Séq. 2, atelier 1, atelier 2 (B1) | Intermédiaire Q1 ; grille atelier 2 |
| O3 Abstraire | Séq. 2, atelier 1, atelier 2 (B2) | Intermédiaire Q2 |
| O4 Reconnaître des motifs | Séq. 2, pseudocode atelier 1 (clauses de garde) | Grille atelier 1 (critère « motif ») ; mini-quiz oral séq. 2 |
| O5 Formaliser | Atelier 1 | Intermédiaire Q3 ; Finale Q2 |
| O6 Conditions, répétitions, cas limites | Démo, atelier 1, casse-tête | Finale Q1, Q2, Q5 |
| O7 Comprendre pourquoi le code IA peut être faux | Démo, atelier 2 (A) | Ouverture Q1 ; Finale Q4 |
| O8 Construire un prompt structuré | Atelier 2 (B) | Ouverture Q3 ; Finale Q3, Q5 |
| O9 Tester | Démo, ateliers 1 et 2 | Finale Q1, Q4 |
| O10 IA partenaire d'apprentissage | Séq. 6, pack de prompts | Finale Q4 ; grille atelier 2 (critère « réflexion ») |
