# Atelier 1 — Pseudocode de référence

Notation : `←` affectation · `SI … ALORS … FIN SI` · `RETOURNER` arrête l'algorithme.

```
CONSTANTE DELAI_ANTI_DOUBLE ← 60        (secondes, valeur fictive)

ALGORITHME ValiderPassage(solde, prix, date_expiration, date_du_jour,
                          carte_lue, carte_bloquee, secondes_depuis_derniere)

    // 1. Peut-on lire la carte ?
    SI carte_lue = FAUX ALORS
        RETOURNER (refusé, solde inconnu, "Carte illisible, réessayez")
    FIN SI

    // 2. Les données sont-elles plausibles ?
    SI solde n'est pas un entier OU solde < 0 ALORS
        RETOURNER (refusé, solde inconnu, "Erreur technique : solde invalide")
    FIN SI
    SI prix n'est pas un entier OU prix ≤ 0 ALORS
        RETOURNER (refusé, solde inconnu, "Erreur technique : tarif invalide")
    FIN SI
    SI une des deux dates est absente ALORS
        RETOURNER (refusé, solde inconnu, "Erreur technique : date invalide")
    FIN SI

    // 3. La carte est-elle autorisée ?
    SI carte_bloquee = VRAI ALORS
        RETOURNER (refusé, solde, "Carte bloquée")
    FIN SI
    SI date_du_jour > date_expiration ALORS
        RETOURNER (refusé, solde, "Carte expirée")
    FIN SI

    // 4. Est-ce un double passage accidentel ?
    SI secondes_depuis_derniere existe ET 0 ≤ secondes_depuis_derniere < DELAI_ANTI_DOUBLE ALORS
        RETOURNER (accepté, solde, "Déjà validé")
    FIN SI

    // 5. L'argent suffit-il ?
    SI solde < prix ALORS
        manque ← prix - solde
        RETOURNER (refusé, solde, "Solde insuffisant (il manque " + manque + " FCFA)")
    FIN SI

    // 6. Paiement (toujours en dernier)
    nouveau_solde ← solde - prix
    RETOURNER (accepté, nouveau_solde, "Bon voyage")

FIN ALGORITHME
```

## Correspondance avec les 4 piliers

- **Décomposition** : 6 blocs indépendants (lecture, plausibilité, autorisation, double passage, solde, paiement).
- **Motifs** : chaque bloc a la même forme « SI condition de refus ALORS RETOURNER ». C'est le motif de la *clause de garde*.
- **Abstraction** : seules 7 informations sont utilisées.
- **Algorithme** : ordre précis, chaque étape vérifiable par un test.

Implémentation Python : `python/borne.py` · Tests : `python/test_borne.py`.
