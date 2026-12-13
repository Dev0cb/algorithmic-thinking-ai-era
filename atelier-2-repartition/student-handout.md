# Atelier 2 — Naive Prompt vs Algorithmic Thinking
### Répartir équitablement des étudiants en groupes de TD

*Malick BA | Algorithmic Thinking in the AI Era*

> Toutes les données sont **fictives**. Aucun étudiant réel.
> Vous pouvez faire l'atelier **avec** un assistant IA gratuit (ChatGPT, Claude, Gemini, Copilot, Le Chat…) **ou sans IA**, sur papier.

---

## Le problème

Le département doit répartir **30 étudiants de L1** dans **5 groupes de travaux dirigés (TD)**. La répartition doit respecter des règles strictes et être la plus **équitable** possible.

## Les données

### Les groupes

| Groupe | Option | Créneau | Capacité max |
|---|---|---|---|
| TD-INFO-1 | INFO | matin | 7 |
| TD-INFO-2 | INFO | matin | 7 |
| TD-INFO-3 | INFO | après-midi | 7 |
| TD-MATH-1 | MATH | matin | 7 |
| TD-MATH-2 | MATH | après-midi | 7 |

### Les étudiants (aussi dans `etudiants.csv`)

Niveau : 1 = débutant, 2 = intermédiaire, 3 = avancé.

| id | prénom | option | niveau | disponibilité |
|---|---|---|---|---|
| E01 | Awa | INFO | 3 | les deux |
| E02 | Moussa | INFO | 1 | matin |
| E03 | Fatou | INFO | 2 | après-midi |
| E04 | Ibrahima | INFO | 2 | les deux |
| E05 | Khady | INFO | 1 | après-midi |
| E06 | Ousmane | INFO | 3 | matin |
| E07 | Mariama | INFO | 2 | les deux |
| E08 | Cheikh | INFO | 1 | les deux |
| E09 | Ndeye | INFO | 3 | après-midi |
| E10 | Abdou | INFO | 2 | matin |
| E11 | Aminata | INFO | 1 | les deux |
| E12 | Pape | INFO | 2 | après-midi |
| E13 | Rokhaya | INFO | 3 | les deux |
| E14 | Mamadou | INFO | 1 | matin |
| E15 | Seynabou | INFO | 2 | les deux |
| E16 | Lamine | INFO | 1 | après-midi |
| E17 | Bineta | INFO | 2 | les deux |
| E18 | Alioune | INFO | 3 | les deux |
| E19 | Coumba | MATH | 3 | matin |
| E20 | Modou | MATH | 1 | après-midi |
| E21 | Astou | MATH | 2 | les deux |
| E22 | Babacar | MATH | 2 | matin |
| E23 | Dieynaba | MATH | 1 | les deux |
| E24 | Saliou | MATH | 3 | après-midi |
| E25 | Marieme | MATH | 2 | après-midi |
| E26 | Assane | MATH | 1 | matin |
| E27 | Yacine | MATH | 3 | les deux |
| E28 | Omar | MATH | 2 | les deux |
| E29 | Penda | MATH | 1 | après-midi |
| E30 | Malang | MATH | 2 | les deux |

## Les règles

**Règles obligatoires (contraintes dures) — une seule violation = solution refusée**

- **H1.** Chaque étudiant est dans **exactement un** groupe (ni oublié, ni en double).
- **H2.** Un étudiant va uniquement dans un groupe de **son option**.
- **H3.** Le créneau du groupe doit être **compatible** avec sa disponibilité (« les deux » = compatible avec tout).
- **H4.** Un groupe ne dépasse **jamais** sa capacité.

**Critères d'équité (objectifs) — à mesurer**

- **S1.** Dans une même option, les effectifs des groupes diffèrent d'**au plus 1**.
- **S2.** Le niveau moyen de chaque groupe est à **±0,5** du niveau moyen de son option.
- **S3.** Chaque groupe contient **au moins un étudiant de niveau 3**, si l'option en compte assez.

---

## Déroulé (35 min)

### Phase 1 — Expérimentation (15 min, consignes comprises), seul ou en binôme

**Approche A — Naive Prompt (≈ 4 min)**

1. Copiez le tableau des étudiants dans votre IA.
2. Envoyez **uniquement** : `Répartis ces étudiants en groupes équilibrés.`
3. Notez ce que vous obtenez dans la grille ci-dessous. **Ne corrigez rien.**

**Approche B — Algorithmic Thinking (≈ 9 min)**

Avant d'écrire à l'IA, remplissez :

1. **Décomposer** : quels sont les sous-problèmes ? (ex. : vérifier les données, séparer les options, …)
2. **Données nécessaires** : quelles colonnes servent vraiment ? Laquelle ne sert à rien ?
3. **Contraintes** : réécrivez H1–H4 avec vos mots.
4. **Règles de répartition** : dans quel ordre placer les étudiants ? Qui placer en premier ?
5. **Critères de validation** : comment saurez-vous que la réponse est correcte ?
6. **Prompt structuré** : utilisez le squelette ci-dessous.
7. **Demandez** une solution à l'IA (ou construisez-la sur papier).
8. **Testez** : vérifiez H1–H4 et S1–S3 vous-même, étudiant par étudiant si nécessaire. Puis testez un cas limite (voir plus bas).

**Squelette de prompt structuré** (à compléter, ne pas envoyer tel quel)

```
CONTEXTE : …
DONNÉES : [tableau des groupes] [tableau des étudiants]
CONTRAINTES OBLIGATOIRES : H1 … H2 … H3 … H4 …
OBJECTIFS D'ÉQUITÉ, par ordre de priorité : …
MÉTHODE ATTENDUE : explique d'abord ta démarche en étapes, puis …
FORMAT DE SORTIE : un tableau groupe | membres | effectif | niveau moyen
VÉRIFICATION : après la répartition, vérifie chaque contrainte une par une et
signale toute violation. Si le problème est impossible, dis-le et explique pourquoi.
```

**Cas limite à tester ensuite** : ajoutez 3 étudiants INFO disponibles **l'après-midi seulement** (E31 Daba niv 2, E32 Serigne niv 1, E33 Ngoné niv 3). Que répond l'IA ? Que devrait-elle répondre ?

### Phase 2 — Comparaison (10 min)

Partagez dans le chat : votre meilleur résultat A, votre meilleur résultat B, et **une erreur trouvée**.

### Phase 3 — Synthèse et correction (10 min)

L'animateur présente une solution de référence et la façon de **vérifier** n'importe quelle solution.

---

## Grille de comparaison (à remplir)

| Critère | Approche A | Approche B |
|---|---|---|
| H1 : tous placés une seule fois ? (oui/non) | | |
| H2 : options respectées ? | | |
| H3 : créneaux respectés ? (vérifiez Fatou, Khady, Ndeye, Moussa…) | | |
| H4 : capacités respectées ? | | |
| S1 : effectifs équilibrés ? | | |
| S2 : niveaux équilibrés ? | | |
| S3 : un niveau 3 par groupe ? | | |
| L'IA a-t-elle expliqué sa méthode ? | | |
| L'IA a-t-elle vérifié elle-même ? Sa vérification était-elle juste ? | | |
| Cas limite (E31–E33) : réponse correcte ? | | |
| Temps passé | | |
| Confiance dans le résultat (1 à 5) | | |

## À retenir

Un prompt structuré **précise** le problème. Il ne **garantit** pas une solution correcte. La validation reste votre travail.
