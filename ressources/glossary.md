# Glossaire français / anglais

*Malick BA | Algorithmic Thinking in the AI Era*

| Français | English | Définition simple | Exemple du webinaire |
|---|---|---|---|
| Pensée algorithmique | Algorithmic thinking | Capacité à formuler la solution d'un problème comme une suite d'étapes précises, ordonnées et vérifiables | Les règles de la borne |
| Pensée computationnelle | Computational thinking | Manière de formuler des problèmes et leurs solutions pour qu'un humain ou une machine puisse les exécuter (Wing, 2006) | Les 4 piliers |
| Algorithme | Algorithm | Suite finie d'instructions précises qui résout une classe de problèmes | `ValiderPassage` |
| Décomposition | Decomposition | Découper un problème en sous-problèmes plus simples | Lecture / validité / solde / paiement |
| Reconnaissance de motifs | Pattern recognition | Repérer des répétitions et des structures communes | « SI refus ALORS arrêter » répété 5 fois |
| Abstraction | Abstraction | Garder l'essentiel, ignorer ce qui ne change pas la solution | Le prénom ne sert pas à répartir |
| Spécification | Specification | Description précise de ce qu'un programme doit faire, y compris les règles et les cas particuliers | Règles R1–R7 de la moyenne |
| Contrainte dure | Hard constraint | Règle qui ne peut jamais être violée | H1–H4 |
| Contrainte souple / objectif | Soft constraint / objective | Ce qu'on cherche à optimiser, sans obligation absolue | S1–S3 (équité) |
| Variable | Variable | Nom qui désigne une valeur qui peut changer | `solde` |
| Condition | Condition | Question dont la réponse est vrai ou faux | `solde < prix` |
| Boucle | Loop | Répétition d'instructions | Pour chaque étudiant… |
| Cas limite | Edge case | Valeur à la frontière ou situation extrême | Solde = prix ; liste vide |
| Cas nominal | Happy path | Situation normale, sans surprise | Solde 1 000, carte valide |
| Clause de garde | Guard clause | Test en début d'algorithme qui arrête tout si une condition de refus est vraie | « Si carte illisible, arrêter » |
| Test unitaire | Unit test | Petit programme qui vérifie automatiquement un comportement précis | `test_solde_exactement_egal_au_prix` |
| Trace | Trace / dry run | Exécution à la main d'un algorithme en notant les valeurs des variables | Escargot jour par jour |
| Correction (d'un algorithme) | Correctness | Propriété d'un algorithme qui donne le bon résultat pour toutes les entrées valides | — |
| Erreur silencieuse | Silent failure | Résultat faux sans message d'erreur | Moyenne avec −5 |
| Erreur « à un près » | Off-by-one error | Erreur d'une unité sur une borne ou un compteur | `>` au lieu de `>=` ; escargot : 10 au lieu de 8 |
| Faisabilité | Feasibility | Existence d'au moins une solution qui respecte toutes les contraintes dures | 8 étudiants pour 7 places |
| Heuristique | Heuristic | Méthode qui donne en général une bonne solution, sans garantie d'optimalité | Répartition gloutonne |
| Algorithme glouton | Greedy algorithm | Algorithme qui fait à chaque étape le meilleur choix local | Le groupe le moins rempli |
| Pseudocode | Pseudocode | Description d'un algorithme en langage proche du français, indépendante d'un langage de programmation | `SI … ALORS …` |
| Grand modèle de langage | Large Language Model (LLM) | Modèle d'IA entraîné sur de grandes quantités de texte, qui génère du texte (et du code) en prédisant la suite la plus probable | ChatGPT, Claude, Gemini… |
| Hallucination | Hallucination | Contenu généré par un modèle, présenté avec assurance, mais faux ou non fondé | « J'ai vérifié toutes les contraintes » alors que non |
| Prompt | Prompt | Instruction ou question envoyée à un modèle d'IA | « Répartis ces étudiants… » |
| Prompt structuré | Structured prompt | Prompt organisé : contexte, données, contraintes, format, vérification | Squelette de l'atelier 2 |
| Atomicité | Atomicity | Propriété d'une opération qui se fait entièrement ou pas du tout | Débit + validation pendant une coupure |
| Entrée invalide | Invalid input | Donnée qui ne respecte pas le format ou les valeurs attendues | Solde −50 ; note « douze » |
