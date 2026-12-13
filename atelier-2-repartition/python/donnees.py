"""
Atelier 2 — Jeu de données FICTIF (aucun étudiant réel).

Étudiant : (id, prénom, option, niveau, disponibilité)
  option         : "INFO" ou "MATH"
  niveau         : 1 = débutant, 2 = intermédiaire, 3 = avancé
  disponibilité  : "matin", "apres-midi" ou "les deux"
Groupe : (id, option, créneau, capacité)
"""

ETUDIANTS = [
    # --- Option INFO (18 étudiants) ---
    ("E01", "Awa", "INFO", 3, "les deux"),
    ("E02", "Moussa", "INFO", 1, "matin"),
    ("E03", "Fatou", "INFO", 2, "apres-midi"),
    ("E04", "Ibrahima", "INFO", 2, "les deux"),
    ("E05", "Khady", "INFO", 1, "apres-midi"),
    ("E06", "Ousmane", "INFO", 3, "matin"),
    ("E07", "Mariama", "INFO", 2, "les deux"),
    ("E08", "Cheikh", "INFO", 1, "les deux"),
    ("E09", "Ndeye", "INFO", 3, "apres-midi"),
    ("E10", "Abdou", "INFO", 2, "matin"),
    ("E11", "Aminata", "INFO", 1, "les deux"),
    ("E12", "Pape", "INFO", 2, "apres-midi"),
    ("E13", "Rokhaya", "INFO", 3, "les deux"),
    ("E14", "Mamadou", "INFO", 1, "matin"),
    ("E15", "Seynabou", "INFO", 2, "les deux"),
    ("E16", "Lamine", "INFO", 1, "apres-midi"),
    ("E17", "Bineta", "INFO", 2, "les deux"),
    ("E18", "Alioune", "INFO", 3, "les deux"),
    # --- Option MATH (12 étudiants) ---
    ("E19", "Coumba", "MATH", 3, "matin"),
    ("E20", "Modou", "MATH", 1, "apres-midi"),
    ("E21", "Astou", "MATH", 2, "les deux"),
    ("E22", "Babacar", "MATH", 2, "matin"),
    ("E23", "Dieynaba", "MATH", 1, "les deux"),
    ("E24", "Saliou", "MATH", 3, "apres-midi"),
    ("E25", "Marieme", "MATH", 2, "apres-midi"),
    ("E26", "Assane", "MATH", 1, "matin"),
    ("E27", "Yacine", "MATH", 3, "les deux"),
    ("E28", "Omar", "MATH", 2, "les deux"),
    ("E29", "Penda", "MATH", 1, "apres-midi"),
    ("E30", "Malang", "MATH", 2, "les deux"),
]

GROUPES = [
    ("TD-INFO-1", "INFO", "matin", 7),
    ("TD-INFO-2", "INFO", "matin", 7),
    ("TD-INFO-3", "INFO", "apres-midi", 7),
    ("TD-MATH-1", "MATH", "matin", 7),
    ("TD-MATH-2", "MATH", "apres-midi", 7),
]

# Variante IMPOSSIBLE : 3 étudiants INFO supplémentaires disponibles l'après-midi
# seulement -> 8 étudiants INFO « après-midi » pour un seul groupe de capacité 7.
ETUDIANTS_IMPOSSIBLE = ETUDIANTS + [
    ("E31", "Daba", "INFO", 2, "apres-midi"),
    ("E32", "Serigne", "INFO", 1, "apres-midi"),
    ("E33", "Ngoné", "INFO", 3, "apres-midi"),
]
