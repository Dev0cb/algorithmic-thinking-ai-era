# Atelier 1 — Corrigé détaillé

> Cas fictif. Prix (300 FCFA) et délai anti-double passage (60 s) inventés.

## 1. Données retenues (abstraction)

| Retenu | Pourquoi |
|---|---|
| `solde` (entier, FCFA) | Décide si le paiement est possible |
| `prix` (entier > 0, FCFA) | Montant à débiter |
| `date_expiration`, `date_du_jour` | Validité de la carte |
| `carte_lue` (vrai/faux) | La lecture peut échouer |
| `carte_bloquee` (vrai/faux) | Perte / vol |
| `secondes_depuis_derniere_validation` (ou aucune) | Éviter le double débit |

**Ignoré volontairement** : nom du passager, numéro de ligne, couleur de la carte, heure de pointe — ces détails ne changent pas la décision.

## 2. Règles finales (en français)

- **R0.** Si la carte n'a pas pu être lue, afficher « Carte illisible, réessayez ». Ne rien débiter.
- **R1.** Si le solde n'est pas un entier positif ou nul, ou si le prix n'est pas un entier strictement positif, ou si une date manque : « Erreur technique ». Ne rien débiter.
- **R2.** Si la carte est bloquée : refuser, « Carte bloquée ».
- **R3.** Si la date du jour est **après** la date d'expiration : refuser, « Carte expirée ». *Choix de conception : la carte est valable le jour même de son expiration.*
- **R4.** Si la même carte a été validée il y a moins de 60 secondes : accepter **sans débit**, « Déjà validé ».
- **R5.** Si le solde est **strictement inférieur** au prix : refuser, « Solde insuffisant (il manque X FCFA) ».
- **R6.** Sinon : retirer le prix du solde, afficher « Bon voyage » et le nouveau solde.

**Principe d'ordre** : on vérifie tout ce qui peut faire refuser **avant** de toucher à l'argent. Le débit est la dernière action.

**Hors périmètre** (doit être écrit comme tel) : paiement en espèces, recharge, remboursement, tarifs réduits.

## 3. Pourquoi cet ordre ?

| Si on inverse… | Conséquence |
|---|---|
| R5/R6 avant R3 | Une carte expirée est débitée puis refusée |
| R4 après R5 | Un passager avec 0 FCFA qui re-badge par erreur juste après avoir payé est refusé alors qu'il a payé |
| R2 après R6 | Une carte volée peut être utilisée jusqu'à épuisement |
| R0 après R1 | On évalue un solde qu'on n'a pas pu lire |

## 4. Jeu de tests de référence

Date du jour : 15/12/2026. Expiration par défaut : 30/06/2027. Prix : 300.

| # | Situation | Entrées | Accepté ? | Solde après | Message |
|---|---|---|---|---|---|
| T1 | Normal | solde 1000 | Oui | 700 | Bon voyage |
| T2 | Frontière solde | solde 300 | Oui | 0 | Bon voyage |
| T3 | Insuffisant | solde 250 | Non | 250 | Solde insuffisant (il manque 50 FCFA) |
| T4 | Solde nul | solde 0 | Non | 0 | Solde insuffisant (il manque 300 FCFA) |
| T5 | Expirée hier | exp. 14/12/2026 | Non | 1000 | Carte expirée |
| T6 | Frontière date | exp. 15/12/2026 | Oui | 700 | Bon voyage |
| T7 | Bloquée | bloquée | Non | 1000 | Carte bloquée |
| T8 | Double badge | 5 s, solde 700 | Oui | 700 | Déjà validé |
| T9 | Frontière délai | 60 s, solde 700 | Oui | 400 | Bon voyage |
| T10 | Illisible | carte_lue = faux | Non | inconnu | Carte illisible, réessayez |
| T11 | Solde négatif | solde −50 | Non | inconnu | Erreur technique : solde invalide |
| T12 | Prix nul | prix 0 | Non | inconnu | Erreur technique : tarif invalide |

Tous ces cas (et 8 autres) sont automatisés dans `python/test_borne.py` — **20 tests, tous réussis** (`python -m unittest -v test_borne`).

## 5. Limites de la solution

- Le délai de 60 s suppose une horloge fiable sur la borne.
- La gestion de la coupure de courant (atomicité) n'est pas codée : elle relève du système (base de données, transactions), pas de cette fonction.
- La fonction ne **met pas à jour** la carte elle-même : elle retourne le nouveau solde ; l'enregistrement est une autre responsabilité (décomposition).

## 6. Explications pédagogiques

- Les participants écrivent presque toujours les règles **dans l'ordre où ils y pensent**, pas dans l'ordre où elles doivent s'exécuter. C'est la découverte principale de l'atelier.
- Les mots « suffisant », « expiré », « valide » semblent clairs en français mais cachent des choix (`>` ou `>=`, jour inclus ou exclu). Formaliser, c'est trancher ces choix **et les écrire**.
- Une IA à qui l'on demande « écris le code d'une borne de paiement » prendra ces décisions à votre place, sans vous le dire. Vous ne pourrez les contester que si vous savez qu'elles existent.
