# Atelier 1 — Dakar Dem Dikk Challenge
### Penser comme un ordinateur avant d'écrire du code

*Malick BA | Algorithmic Thinking in the AI Era*

> **Cas pédagogique fictif.** Ce scénario s'inspire du contexte des bus de Dakar. Les tarifs, délais et règles utilisés dans cet atelier sont **inventés** pour l'exercice. Ils ne représentent ni les tarifs ni le règlement officiels de Dakar Dem Dikk.

---

## La situation

Une société de transport veut installer à l'entrée de ses bus une **borne de paiement**. Le passager pose sa carte de transport rechargeable sur la borne. La borne doit décider, seule et en moins d'une seconde : **le passager peut-il monter, et combien faut-il retirer de sa carte ?**

La borne ne réfléchit pas. Elle applique **exactement** les règles qu'on lui donne, ni plus, ni moins. Si une situation n'est pas prévue par les règles, elle ne sait pas quoi faire.

**Votre mission : écrire les règles de la borne.**

## Ce que la borne connaît

| Information | Exemple |
|---|---|
| Le solde de la carte | 1 000 FCFA |
| Le prix du trajet | 300 FCFA *(tarif fictif)* |
| La date d'expiration de la carte | 30/06/2027 |
| La date du jour | 15/12/2026 |

## Étape 1 — En français, sans code (5 min)

Écrivez dans le chat, en **phrases simples**, les règles que doit suivre la borne.

- Pas de Python. Pas de pseudo-code. Pas de symboles.
- Une règle = une phrase.
- Exemple de format : « Si …, alors la borne … »

## Étape 2 — L'ordinateur littéral (observation)

L'animateur va jouer la borne. Il appliquera **mot pour mot** vos règles, même quand le résultat est absurde. Observez ce qui se passe.

## Étape 3 — Les situations imprévues (8 min)

Des « cartes situation » vont apparaître. Pour chacune, demandez-vous :
1. Mes règles disent-elles quoi faire ?
2. Si oui, le résultat est-il raisonnable ?
3. Sinon, **quelle règle manque** ?

## Étape 4 — Du français vers l'algorithme (observation guidée)

Ensemble, on transforme les phrases en :
- **variables** (les informations qui changent),
- **conditions** (les questions que la borne se pose),
- **opérations** (ce qu'elle calcule),
- **cas limites** (les valeurs aux frontières),
- **tests** (les preuves que ça marche).

## Votre fiche de travail

**Mes règles (version 1) :**

1. ______________________________________________
2. ______________________________________________
3. ______________________________________________
4. ______________________________________________

**Règles ajoutées après les situations imprévues :**

5. ______________________________________________
6. ______________________________________________
7. ______________________________________________

**Ordre des vérifications (numérotez) :** ☐ solde ☐ expiration ☐ carte lisible ☐ carte bloquée ☐ données valides ☐ double passage

**Trois tests que je propose :**

| Situation | Données | Ce que la borne doit faire |
|---|---|---|
| | | |
| | | |
| | | |

## Pour aller plus loin (après le webinaire)

- Réécrivez vos règles en pseudocode.
- Si vous connaissez Python : écrivez la fonction `valider_passage(solde, prix, date_expiration, date_du_jour)` et testez-la avec vos trois cas.
- Demandez ensuite à une IA de **trouver une situation que vos règles ne gèrent pas** (voir le prompt « Algorithm Debugger » du pack).
