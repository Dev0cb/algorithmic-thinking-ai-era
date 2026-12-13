# Fiche récapitulative des deux ateliers

*Malick BA | Algorithmic Thinking in the AI Era*

| | Atelier 1 — Dakar Dem Dikk Challenge | Atelier 2 — Naive Prompt vs Algorithmic Thinking |
|---|---|---|
| **Durée** | 25 min | 35 min |
| **Problème** | Règles d'une borne de paiement de bus (cas fictif) | Répartir 30 étudiants en 5 groupes de TD |
| **Outil** | Le chat, aucun code | Un assistant IA gratuit, ou papier |
| **Compétence clé** | Formaliser : du français vers un algorithme | Spécifier et vérifier une solution |
| **Piège révélé** | L'ordre des règles ; `>` vs `>=` ; données invalides | « Équilibré » ne veut rien dire tant qu'on ne l'a pas défini ; l'IA peut affirmer avoir vérifié |
| **Cas limite phare** | Solde exactement égal au prix ; carte qui expire aujourd'hui | 8 étudiants « après-midi » pour 7 places → impossible |
| **Ce qu'on garde** | Les refus d'abord, le débit en dernier | Faisabilité → affectation → vérification |
| **Lien avec l'IA** | Une IA prendrait ces décisions à votre place, sans le dire | Le prompt structuré aide ; seul le test garantit |
| **Code de référence** | `borne.py` + 20 tests | `repartition.py` + 19 tests |

**Ce que les deux ateliers ont en commun** : la partie difficile n'était jamais le code. C'était de savoir **exactement** ce qu'on voulait, et de **prouver** qu'on l'avait obtenu.
