# Atelier 2 — Pseudocode de référence

```
ALGORITHME RépartirEnTD(etudiants, groupes)

    // Étape 1 — Valider
    erreurs ← ValiderDonnées(etudiants, groupes)
    SI erreurs n'est pas vide ALORS
        SIGNALER erreurs ; ARRÊTER
    FIN SI

    // Étape 2 — Faisabilité, option par option
    POUR CHAQUE option
        A ← nombre d'étudiants de l'option disponibles "matin" seulement
        B ← nombre d'étudiants de l'option disponibles "après-midi" seulement
        N ← nombre total d'étudiants de l'option
        cap_m ← somme des capacités des groupes de l'option le matin
        cap_a ← somme des capacités des groupes de l'option l'après-midi
        SI A > cap_m OU B > cap_a OU N > cap_m + cap_a ALORS
            SIGNALER "impossible pour " + option ; ARRÊTER
        FIN SI
    FIN POUR

    // Étape 3 — Ordre de traitement
    trier etudiants par : (flexible ? 1 : 0) croissant, niveau décroissant, id croissant

    // Étape 4 — Affectation gloutonne
    POUR CHAQUE groupe g : membres[g] ← liste vide ; somme_niveaux[g] ← 0
    POUR CHAQUE etudiant e dans l'ordre trié
        candidats ← groupes g tels que
                    g.option = e.option
                    ET (e.dispo = "les deux" OU e.dispo = g.creneau)
                    ET taille(membres[g]) < g.capacite
        choisir g dans candidats minimisant (taille(membres[g]), somme_niveaux[g], g.id)
        ajouter e à membres[g] ; somme_niveaux[g] ← somme_niveaux[g] + e.niveau
    FIN POUR

    // Étape 5 — Vérifier (même fonction pour notre solution ET celle d'une IA)
    RETOURNER membres, Vérifier(etudiants, groupes, membres)

FIN ALGORITHME


ALGORITHME Vérifier(etudiants, groupes, membres)
    violations ← liste vide
    POUR CHAQUE etudiant e : SI e n'apparaît pas exactement 1 fois ALORS ajouter "H1"
    POUR CHAQUE groupe g
        SI taille(membres[g]) > g.capacite ALORS ajouter "H4"
        POUR CHAQUE e dans membres[g]
            SI e.option ≠ g.option ALORS ajouter "H2"
            SI e.dispo ≠ "les deux" ET e.dispo ≠ g.creneau ALORS ajouter "H3"
    POUR CHAQUE option : calculer écart des effectifs (S1), niveaux moyens (S2), niveaux 3 (S3)
    RETOURNER violations, indicateurs
FIN ALGORITHME
```

Implémentation : `python/repartition.py` · Données : `python/donnees.py` · Tests : `python/test_repartition.py` (19 tests, dont une comparaison avec la recherche exhaustive sur 300 instances).
