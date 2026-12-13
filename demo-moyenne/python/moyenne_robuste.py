"""
Séquence 1 — Démo « The Shock »
Version RÉFLÉCHIE : on a d'abord écrit la SPÉCIFICATION, puis le code.

Spécification (décisions explicites, discutables, mais écrites) :
  R1. Une note valide est un nombre entre NOTE_MIN et NOTE_MAX (bornes incluses).
  R2. Un texte numérique est accepté : "12" -> 12, "12,5" -> 12.5 (virgule française).
  R3. Une valeur manquante (None ou "") est rejetée et signalée, pas remplacée par 0.
  R4. Un booléen (True/False) n'est pas une note : rejeté.
  R5. Chaque relevé est un couple (identifiant_etudiant, note).
      Si un même identifiant apparaît plusieurs fois, on garde le PREMIER relevé
      et on signale les suivants comme « doublon ».
  R6. Les notes rejetées ne sont jamais ignorées en silence : elles sont listées
      avec leur motif.
  R7. S'il ne reste aucune note valide, on lève une erreur explicite
      (on ne retourne pas 0, qui serait une fausse moyenne).

Exécution :  python moyenne_robuste.py
"""

NOTE_MIN = 0
NOTE_MAX = 20


def convertir_note(valeur):
    """Convertit une valeur brute en nombre.

    Retourne (note, None) si la conversion réussit,
    ou (None, motif) si la valeur n'est pas une note exploitable.
    """
    if valeur is None:
        return None, "valeur manquante"
    if isinstance(valeur, bool):
        return None, "booléen, pas une note"
    if isinstance(valeur, (int, float)):
        note = float(valeur)
    elif isinstance(valeur, str):
        texte = valeur.strip().replace(",", ".")
        if texte == "":
            return None, "valeur manquante"
        try:
            note = float(texte)
        except ValueError:
            return None, f"texte non numérique ({valeur!r})"
    else:
        return None, f"type non pris en charge ({type(valeur).__name__})"

    if note != note:  # vrai uniquement pour NaN
        return None, "valeur NaN"
    if note < NOTE_MIN or note > NOTE_MAX:
        return None, f"hors de l'intervalle [{NOTE_MIN}, {NOTE_MAX}]"
    return note, None


def calculer_moyenne(releves):
    """Calcule la moyenne à partir d'une liste de couples (id_etudiant, note).

    Retourne un dictionnaire :
      - "moyenne"  : moyenne des notes valides (arrondie à 2 décimales)
      - "valides"  : nombre de notes retenues
      - "rejets"   : liste de (id_etudiant, valeur, motif)
    Lève ValueError si aucune note n'est valide.
    """
    deja_vus = set()
    notes_valides = []
    rejets = []

    for id_etudiant, valeur in releves:
        if id_etudiant in deja_vus:
            rejets.append((id_etudiant, valeur, "doublon"))
            continue
        deja_vus.add(id_etudiant)

        note, motif = convertir_note(valeur)
        if motif is not None:
            rejets.append((id_etudiant, valeur, motif))
        else:
            notes_valides.append(note)

    if len(notes_valides) == 0:
        raise ValueError("Aucune note valide : impossible de calculer une moyenne.")

    moyenne = sum(notes_valides) / len(notes_valides)
    return {"moyenne": round(moyenne, 2), "valides": len(notes_valides), "rejets": rejets}


if __name__ == "__main__":
    classe = [
        ("E01", 12), ("E02", 18), ("E03", "14,5"), ("E04", -5),
        ("E05", 25), ("E06", None), ("E07", "douze"), ("E02", 18), ("E08", 11),
    ]
    rapport = calculer_moyenne(classe)
    print(f"Moyenne : {rapport['moyenne']}  (sur {rapport['valides']} notes valides)")
    print("Rejets :")
    for id_etudiant, valeur, motif in rapport["rejets"]:
        print(f"  - {id_etudiant}: {valeur!r} -> {motif}")
