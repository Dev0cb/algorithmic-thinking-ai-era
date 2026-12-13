# Document de révision

*Malick BA | Algorithmic Thinking in the AI Era*

## 1. L'idée centrale

L'IA rend la génération de code plus accessible. Mais une solution informatique ne se résume pas à du code qui s'exécute. Il faut **comprendre le problème, identifier les contraintes, construire une logique, anticiper les situations imprévues, vérifier les résultats et assumer la responsabilité de la solution.**

> *In the AI era, your greatest advantage is not how fast you can generate code. It is how well you can think.*

## 2. Ce qu'a montré la démo de la moyenne

| Cas | Version naïve | Leçon |
|---|---|---|
| Note −5 ou 25 | Moyenne fausse, aucun message | Les erreurs silencieuses sont les plus dangereuses |
| Liste vide | Division par zéro | Toujours tester le vide |
| Texte, valeur manquante | Plantage | Valider les entrées |
| Doublon | Moyenne biaisée | Certaines règles sont des **décisions métier** : l'IA ne peut pas les deviner |

L'IA n'a pas « eu tort » : elle a répondu à une question incomplète.

## 3. Les 4 piliers (cadre pédagogique du webinaire)

Ce découpage en 4 piliers est très utilisé dans l'enseignement (par exemple par BBC Bitesize). Ce n'est **pas** une classification officielle et exhaustive de l'informatique : d'autres auteurs ajoutent l'évaluation, la représentation des données ou la généralisation.

| Pilier | En une phrase | Question à se poser |
|---|---|---|
| Décomposition | Découper en sous-problèmes | « Quelles sont les étapes indépendantes ? » |
| Reconnaissance de motifs | Repérer ce qui se répète | « Ai-je déjà résolu quelque chose de semblable ? » |
| Abstraction | Garder l'essentiel | « Cette information change-t-elle la décision ? » |
| Conception d'algorithmes | Écrire des étapes précises, ordonnées, vérifiables | « Un ordinateur pourrait-il l'exécuter sans deviner ? » |

## 4. Atelier 1 — La borne : les 4 leçons

1. **L'ordre compte** : tous les refus avant le débit.
2. **Les mots cachent des choix** : « suffisant » = `>=` ; « expiré » = après la date, pas le jour même (choix écrit).
3. **Valider les données** : un solde négatif n'est pas un « solde insuffisant », c'est une erreur technique.
4. **Dire ce qui est hors périmètre** : la borne ne prend pas d'espèces.

## 5. Atelier 2 — La répartition : les 4 leçons

1. Séparer **contraintes dures** (jamais violées) et **objectifs** (à optimiser).
2. **Vérifier la faisabilité** avant de chercher une solution : 8 étudiants pour 7 places, c'est impossible, quel que soit l'algorithme ou l'IA.
3. Placer d'abord **les plus contraints**.
4. **La vérification** sert pour toutes les solutions : la vôtre, celle d'un camarade, celle d'une IA. Un prompt structuré améliore la spécification, il ne garantit pas le résultat.

## 6. Méthode en 6 étapes pour tout exercice

1. **Reformuler** le problème en une phrase.
2. **Lister** entrées, sorties, règles.
3. **Décomposer** en sous-problèmes.
4. **Écrire** le pseudocode.
5. **Tester à la main** : un cas normal, un cas vide, une frontière, une entrée invalide.
6. **Coder** (ou demander à l'IA), puis **revérifier** avec les mêmes tests.

## 7. Les 3 règles du L1 Survival Kit

1. **Think before you code** — comprendre avant de chercher une solution.
2. **Test before you trust** — aucune solution n'est correcte tant qu'elle n'a pas passé des tests pertinents.
3. **Use AI to learn, not to escape thinking** — demander à l'IA d'expliquer, questionner, challenger.

## 8. Auto-test

1. Pourquoi un programme qui passe 5 tests n'est-il pas forcément correct ?
2. Donnez 3 cas limites pour une fonction qui cherche le maximum d'une liste.
3. Dans la borne, que se passe-t-il si on débite avant de vérifier l'expiration ?
4. Quelle condition rend la répartition en TD impossible ?
5. Citez deux informations qu'un prompt structuré doit contenir.

*Réponses : 1) les tests montrent la présence d'erreurs, pas leur absence (idée formulée par Dijkstra) ; 2) liste vide, un seul élément, tous égaux / négatifs ; 3) une carte expirée est débitée puis refusée ; 4) plus d'étudiants à créneau unique que de places sur ce créneau, ou plus d'étudiants que de places ; 5) au choix : données, contraintes obligatoires, objectifs, format de sortie, demande de vérification.*
