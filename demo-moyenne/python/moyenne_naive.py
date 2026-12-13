"""
Séquence 1 — Démo « The Shock »
Version NAÏVE : le type de code qu'un assistant IA produit typiquement
pour le prompt « Écris un programme Python qui calcule la moyenne des notes ».

Ce code est volontairement simple. Il est CORRECT pour des données propres,
mais il ne connaît aucune règle du problème (note entre 0 et 20, liste vide,
données manquantes, doublons...).

Exécution :  python moyenne_naive.py
"""


def calculer_moyenne(notes):
    """Retourne la moyenne arithmétique d'une liste de notes."""
    return sum(notes) / len(notes)


if __name__ == "__main__":
    # Liste des jeux de données utilisés pendant la démonstration
    cas = [
        ("Cas normal", [12, 15, 9, 17, 11]),
        ("Note négative", [12, -5, 14]),
        ("Note > 20", [12, 25, 14]),
        ("Liste vide", []),
        ("Texte au lieu d'un nombre", ["12", 14, 15]),
        ("Valeur manquante", [12, None, 15]),
        ("Doublon (E02 saisi 2 fois)", [12, 18, 18, 10]),
    ]
    for nom, notes in cas:
        try:
            resultat = calculer_moyenne(notes)
            print(f"{nom:<30} {str(notes):<22} -> {resultat:.2f}")
        except Exception as erreur:  # on affiche l'erreur au lieu de planter
            print(f"{nom:<30} {str(notes):<22} -> ERREUR {type(erreur).__name__}: {erreur}")
