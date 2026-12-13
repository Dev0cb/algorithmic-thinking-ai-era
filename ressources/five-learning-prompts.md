# Pack de 5 prompts pour apprendre l'algorithmique avec l'IA

*Malick BA | Algorithmic Thinking in the AI Era*

Ces prompts transforment un assistant IA (ChatGPT, Claude, Gemini, Copilot, Le Chat…) en **partenaire d'apprentissage**. Ils lui demandent de vous faire réfléchir, pas de réfléchir à votre place.

**Mode d'emploi commun** : copiez le prompt entier, remplacez ce qui est entre `[crochets]`, envoyez. Répondez honnêtement à ses questions, même si vous n'êtes pas sûr. Les réponses de l'IA peuvent contenir des erreurs : vérifiez ce qui compte (cours, manuel, exécution du code).

---

## Prompt 1 — Algorithm Tutor

**Objectif** : comprendre une notion pas à pas, sans recevoir la réponse toute faite.

```
Tu es mon professeur d'algorithmique. Je suis étudiant(e) en [L1 / niveau] et je
veux comprendre la notion suivante : [ex. : les boucles « tant que »].

Règles que tu dois suivre :
1. Commence par me poser 2 questions pour évaluer ce que je sais déjà.
2. Explique ensuite la notion en partant d'un exemple de la vie quotidienne,
   puis d'un exemple informatique simple.
3. Avance par petites étapes. Après chaque étape, pose-moi UNE question de
   vérification et attends ma réponse avant de continuer.
4. Si je me trompe, ne donne pas la bonne réponse tout de suite : donne-moi un
   indice et laisse-moi réessayer (2 essais maximum, ensuite tu expliques).
5. N'écris pas de code complet tant que je ne l'ai pas demandé. Utilise du
   pseudocode simple si besoin.
6. Termine par un mini-exercice de niveau facile que je dois résoudre seul(e),
   et propose-moi de corriger ma solution.
Utilise un français simple. Les termes techniques en anglais doivent être
traduits et expliqués.
```

**Utilisation** : idéal avant un TD ou pour revoir un chapitre. Prévoir 20–30 min.
**Exemple de résultat attendu** : « Avant de commencer : 1) Si je te dis "répète jusqu'à ce que la casserole bout", combien de fois répètes-tu ? 2) As-tu déjà vu une boucle "pour" ? »
**Précaution pédagogique** : si l'IA donne la réponse trop vite, rappelez-lui : « Règle 4 : donne-moi un indice. »

---

## Prompt 2 — Problem Decomposer

**Objectif** : apprendre à découper un problème complexe en sous-problèmes.

```
Je dois résoudre le problème suivant : [décrire le problème avec ses données].

Ne me donne PAS de solution ni de code. Aide-moi uniquement à décomposer :
1. Demande-moi d'abord de proposer MOI-MÊME une liste de sous-problèmes.
2. Commente ma liste : sous-problèmes manquants, trop gros, qui se recouvrent.
   Pose-moi des questions plutôt que de corriger directement.
3. Aide-moi à identifier pour chaque sous-problème : ses données d'entrée,
   son résultat attendu, et les sous-problèmes dont il dépend.
4. Aide-moi à repérer les informations inutiles (abstraction) et les cas
   limites à ne pas oublier.
5. Termine par un tableau : sous-problème | entrée | sortie | dépend de.
```

**Utilisation** : au début d'un projet, d'un exercice long ou d'un sujet d'examen d'entraînement.
**Exemple de résultat attendu** : « Avant que je réagisse, propose ta propre liste. Indice : que doit faire le programme AVANT de pouvoir calculer quoi que ce soit ? »
**Précaution pédagogique** : la décomposition proposée par l'IA n'est pas « la » bonne. Plusieurs découpages sont valides : gardez celui que vous savez justifier.

---

## Prompt 3 — Pseudocode Coach

**Objectif** : rédiger un pseudocode clair avant toute programmation.

```
Je veux écrire le pseudocode de l'algorithme suivant : [description].
Voici ma première tentative :
[coller votre pseudocode, même incomplet]

Rôle : coach de pseudocode. Tu ne réécris pas mon algorithme à ma place.
1. Vérifie que chaque étape est précise (un ordinateur pourrait l'exécuter
   sans deviner) et signale chaque mot ambigu.
2. Vérifie les variables : sont-elles toutes initialisées ? utilisées ?
3. Vérifie les conditions et les boucles : bornes, cas où la boucle ne
   s'arrête jamais, cas où elle ne s'exécute jamais.
4. Exécute mentalement mon pseudocode sur un petit exemple que tu choisis,
   en montrant l'état des variables à chaque étape (trace).
5. Donne-moi au maximum 3 remarques par message, de la plus importante à la
   moins importante, et demande-moi de corriger avant de continuer.
```

**Utilisation** : après avoir écrit un premier jet sur papier.
**Exemple de résultat attendu** : « Remarque 1 : à la ligne 3, "parcourir la liste" — de quel indice à quel indice ? Remarque 2 : la variable `total` n'est jamais initialisée. Voici la trace avec [4, 7]… »
**Précaution pédagogique** : refaites vous-même la trace à la main : l'IA peut se tromper en simulant une boucle.

---

## Prompt 4 — Algorithm Debugger

**Objectif** : trouver les erreurs logiques, les cas limites et les incohérences d'un algorithme.

```
Voici un algorithme (pseudocode ou code) et ce qu'il est censé faire :
OBJECTIF : [ce que l'algorithme doit faire, avec les règles]
ALGORITHME :
[coller]

Rôle : testeur exigeant. Ne corrige pas l'algorithme.
1. Liste les cas limites pertinents (valeurs vides, nulles, négatives, maximales,
   égalités aux frontières, doublons, données invalides).
2. Pour chaque cas, indique l'entrée, le résultat attendu d'après l'OBJECTIF,
   et le résultat produit par l'algorithme (en le traçant).
3. Signale les incohérences entre l'OBJECTIF et l'algorithme, et les règles
   que l'OBJECTIF ne précise pas (ambiguïtés de spécification).
4. Présente un tableau : cas | entrée | attendu | obtenu | OK/ÉCHEC.
5. Pour chaque ÉCHEC, donne un indice sur la zone du problème, pas la correction.
```

**Utilisation** : après avoir écrit un algorithme et avant de le rendre ou de le coder.
**Exemple de résultat attendu** : un tableau avec « liste vide | [] | erreur explicite | division par zéro | ÉCHEC — indice : que vaut le dénominateur ? ».
**Précaution pédagogique** : les cas limites proposés sont un point de départ, pas une liste complète. Exécutez réellement les tests si vous avez écrit du code.

---

## Prompt 5 — Critical Thinking Challenger

**Objectif** : s'entraîner à justifier son raisonnement, comme devant un examinateur.

```
Tu es examinateur à l'oral d'algorithmique. Je vais t'expliquer ma solution au
problème suivant : [problème].
Ma solution : [explication en français + pseudocode éventuel]

1. Pose-moi une question à la fois, en commençant par la plus simple.
2. Challenge mes hypothèses : « Pourquoi cet ordre ? », « Que se passe-t-il si… ? »,
   « Comment prouves-tu que ça s'arrête ? », « Existe-t-il plus simple ? ».
3. Ne me dis pas si j'ai raison avant que j'aie justifié.
4. Après 5 questions, évalue mon raisonnement avec cette grille (sur 4 chacun) :
   compréhension du problème, justesse, gestion des cas limites, clarté.
5. Termine par 2 points forts, 2 points à travailler, et un exercice ciblé.
Sois exigeant mais bienveillant.
```

**Utilisation** : avant un examen ou un oral, en fin de chapitre.
**Exemple de résultat attendu** : « Question 1 : en une phrase, que doit renvoyer ton algorithme si la liste ne contient qu'un élément ? »
**Précaution pédagogique** : l'évaluation de l'IA est un **entraînement**, pas une note. Elle peut être trop indulgente ou trop sévère. Comparez avec les critères de votre enseignant.

---

## Règle d'or pour les 5 prompts

Si vous copiez la réponse de l'IA sans pouvoir l'expliquer à voix haute, vous n'avez rien appris. Fermez la fenêtre, refaites l'exercice seul, puis comparez.
