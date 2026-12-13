# Atelier 2 — Corrigé détaillé

## 1. Spécification complète du problème

### Données d'entrée
- **Étudiants** : `id` (unique), `prénom` (inutile pour la décision — abstraction), `option` ∈ {INFO, MATH}, `niveau` ∈ {1, 2, 3}, `disponibilité` ∈ {matin, après-midi, les deux}.
- **Groupes** : `id` (unique), `option`, `créneau` ∈ {matin, après-midi}, `capacité` (entier > 0).

### Contraintes dures : H1 à H4 (voir énoncé)
### Objectifs d'équité : S1 à S3 (voir énoncé), par ordre de priorité S1 > S3 > S2.

### Situations impossibles (à distinguer des situations difficiles)

Pour une option donnée, notons **A** = nombre d'étudiants « matin seulement », **B** = « après-midi seulement », **C** = « les deux », et **cap_m**, **cap_a** les capacités totales du matin et de l'après-midi. Une répartition respectant H1–H4 existe **si et seulement si** :

```
A ≤ cap_m    ET    B ≤ cap_a    ET    A + B + C ≤ cap_m + cap_a
```

(Les « matin seulement » ne peuvent aller que le matin, les « après-midi seulement » que l'après-midi, et il faut assez de places au total. Ces trois conditions suffisent car les « les deux » peuvent combler n'importe quelle place restante.)

Autres impossibilités : option sans aucun groupe ; données invalides (niveau 4, option inconnue, identifiant en double) → on **refuse** et on signale, on ne « devine » pas.

**Difficile ≠ impossible** : S2 ou S3 peuvent être impossibles à satisfaire parfaitement (ex. : un seul niveau 3 pour trois groupes) alors que H1–H4 sont faisables. On produit alors la meilleure solution et on **signale** l'objectif non atteint.

### Vérification sur le jeu fourni

| Option | A (matin) | B (aprem) | C (les deux) | cap_m | cap_a | Faisable ? |
|---|---|---|---|---|---|---|
| INFO | 4 (E02, E06, E10, E14) | 5 (E03, E05, E09, E12, E16) | 9 | 14 | 7 | Oui |
| MATH | 3 (E19, E22, E26) | 4 (E20, E24, E25, E29) | 5 | 7 | 7 | Oui |

**Variante E31–E33** : INFO B = 8 > cap_a = 7 → **impossible**. La bonne réponse d'une IA est : « impossible, il manque une place l'après-midi ; options : ouvrir un groupe, augmenter TD-INFO-3 à 8, ou vérifier les disponibilités ». Une IA qui « réussit » en plaçant quelqu'un le matin viole H3.

## 2. Algorithme de référence (glouton expliqué)

1. **Valider** les données ; refuser si erreur.
2. **Vérifier la faisabilité** (formule ci-dessus) ; si impossible, l'expliquer et s'arrêter.
3. **Trier** les étudiants : d'abord les plus contraints (un seul créneau possible), puis les flexibles ; dans chaque catégorie, du niveau le plus élevé au plus bas.
4. Pour chaque étudiant, choisir parmi les groupes **compatibles** (bonne option, bon créneau, place libre) celui qui a **le moins de membres** ; à égalité, celui dont la **somme des niveaux** est la plus faible ; à égalité, l'identifiant le plus petit (résultat reproductible).
5. **Vérifier** la répartition obtenue (H1–H4, puis mesurer S1–S3).

Pourquoi les plus contraints d'abord ? Si on place d'abord les flexibles, ils peuvent occuper les dernières places de l'après-midi et bloquer un étudiant qui n'a pas le choix. Pourquoi les niveaux élevés d'abord ? Ils se répartissent un par un dans les groupes les moins remplis, ce qui disperse les avancés.

**Garantie** : quand le problème est faisable, l'algorithme respecte toujours H1–H4 (vérifié contre une recherche exhaustive sur 300 instances aléatoires, voir `test_repartition.py`). **Pas de garantie** sur S1–S3 : c'est une heuristique. Sur le jeu fourni, elle les satisfait tous.

## 3. Solution de référence (résultat exact de `python repartition.py`)

| Groupe | Membres | Effectif | Niveau moyen | Niveaux 3 |
|---|---|---|---|---|
| TD-INFO-1 (matin) | Ousmane, Mamadou, Rokhaya, Ibrahima, Mariama, Cheikh | 6 | 2,00 | 2 |
| TD-INFO-2 (matin) | Abdou, Moussa, Awa, Alioune, Seynabou, Aminata | 6 | 2,00 | 2 |
| TD-INFO-3 (après-midi) | Ndeye, Fatou, Pape, Khady, Lamine, Bineta | 6 | 1,83 | 1 |
| TD-MATH-1 (matin) | Coumba, Babacar, Assane, Yacine, Omar, Dieynaba | 6 | 2,00 | 2 |
| TD-MATH-2 (après-midi) | Saliou, Marieme, Modou, Penda, Astou, Malang | 6 | 1,83 | 1 |

Niveau moyen INFO = 35/18 ≈ 1,94 ; MATH = 23/12 ≈ 1,92. Écarts maximaux : 0,11 → S2 respecté. S1 : 6/6/6 et 6/6 → respecté. S3 : respecté.

> D'autres solutions sont tout aussi correctes. Ce qui compte : passer le vérificateur.

## 4. Erreurs typiques d'une réponse au prompt naïf (à faire chercher)

| Erreur | Contrainte | Comment la détecter |
|---|---|---|
| Groupes mélangeant INFO et MATH | H2 | Regarder l'option de chaque membre |
| Fatou, Khady, Ndeye, Pape ou Lamine (après-midi seulement) dans un groupe du matin | H3 | Vérifier les 12 étudiants à créneau unique |
| « Groupes équilibrés » = 6 groupes de 5, ou 3 groupes de 10 | Données ignorées | Comparer aux 5 groupes imposés |
| Un étudiant oublié ou dupliqué | H1 | Compter : 30 au total, chaque id une fois |
| Équilibre interprété comme « même nombre de filles et garçons » ou autre critère inventé | Spécification absente | L'IA a deviné une règle |
| L'IA affirme « toutes les contraintes sont respectées » alors qu'une est violée | — | Toujours vérifier soi-même |
| Variante impossible : l'IA produit quand même une solution | H3 | Elle devait dire « impossible » |

> Ces erreurs sont **possibles**, pas systématiques : les réponses varient selon l'assistant, la version et le jour. Faire constater ce que *chacun* obtient.

## 5. Prompt structuré de référence

```
CONTEXTE
Tu aides un département universitaire à répartir des étudiants de L1 en groupes de TD.

DONNÉES
Groupes (id, option, créneau, capacité) :
TD-INFO-1, INFO, matin, 7
TD-INFO-2, INFO, matin, 7
TD-INFO-3, INFO, après-midi, 7
TD-MATH-1, MATH, matin, 7
TD-MATH-2, MATH, après-midi, 7
Étudiants (id, prénom, option, niveau 1-3, disponibilité) :
[coller le CSV]

CONTRAINTES OBLIGATOIRES (aucune exception)
H1. Chaque étudiant est affecté à exactement un groupe.
H2. Un étudiant ne va que dans un groupe de son option.
H3. Disponibilité "matin" -> groupe du matin uniquement ; "après-midi" -> après-midi
    uniquement ; "les deux" -> n'importe quel créneau.
H4. Aucun groupe ne dépasse sa capacité.
N'utilise QUE ces 5 groupes. N'invente aucun groupe, aucun étudiant, aucun critère.

OBJECTIFS D'ÉQUITÉ (par priorité)
S1. Dans une même option, effectifs différant d'au plus 1.
S3. Au moins un étudiant de niveau 3 par groupe si possible.
S2. Niveau moyen de chaque groupe à ±0,5 du niveau moyen de l'option.

MÉTHODE
1. Vérifie d'abord si le problème est faisable : pour chaque option, compare le nombre
   d'étudiants disponibles uniquement le matin / uniquement l'après-midi aux places de
   ces créneaux. Si c'est impossible, dis-le, explique pourquoi et arrête-toi.
2. Place d'abord les étudiants qui n'ont qu'un créneau possible, puis les autres.
3. Explique ta démarche en étapes numérotées avant de donner le résultat.

FORMAT DE SORTIE
Un tableau : groupe | ids des membres | effectif | niveau moyen | nombre de niveau 3.

VÉRIFICATION
Après le tableau, vérifie H1, H2, H3, H4 étudiant par étudiant et S1–S3 groupe par
groupe. Liste explicitement chaque contrôle avec OK ou ÉCHEC.
```

**Ce prompt améliore la spécification. Il ne garantit pas une réponse correcte** : l'IA peut encore se tromper en comptant, ou affirmer une vérification fausse. D'où l'étape 8 : tester soi-même (ou exécuter `verifier_repartition`).

## 6. Vérifier la réponse d'une IA avec le code

```python
from donnees import ETUDIANTS, GROUPES
from repartition import verifier_repartition
reponse_ia = {
    "TD-INFO-1": ["E01", "E02", ...],   # recopier la réponse de l'IA
    ...
}
print(verifier_repartition(ETUDIANTS, GROUPES, reponse_ia))
```

## 7. Limites de la solution

- Heuristique gloutonne : sur d'autres données, S2/S3 peuvent ne pas être atteints alors qu'une meilleure répartition existe. Pour l'optimum, il faudrait une recherche exhaustive (impossible à grande échelle) ou de la programmation par contraintes / flots (hors programme L1).
- Les critères d'équité eux-mêmes sont des **choix** : une autre équipe pédagogique pourrait privilégier d'autres objectifs. L'important est de les **écrire**.
