"""
Atelier 2 — Répartition équitable d'étudiants en groupes de TD.
Solution algorithmique de référence (glouton expliqué) + vérificateur.

CONTRAINTES DURES (obligatoires) :
  H1. Chaque étudiant est affecté à exactement un groupe.
  H2. L'option du groupe = l'option de l'étudiant.
  H3. Le créneau du groupe est compatible avec la disponibilité de l'étudiant.
  H4. Aucun groupe ne dépasse sa capacité.

CRITÈRES D'ÉQUITÉ (objectifs, mesurés après coup) :
  S1. Dans une même option, les effectifs des groupes diffèrent d'au plus 1.
  S2. Le niveau moyen de chaque groupe reste proche du niveau moyen de l'option
      (écart <= 0,5).
  S3. Chaque groupe contient au moins un étudiant de niveau 3 (avancé),
      si l'option en compte assez.

IMPORTANT : l'algorithme ci-dessous garantit H1–H4 quand le problème est
faisable (voir verifier_faisabilite). Il NE garantit PAS S1–S3 : c'est une
heuristique. Le vérificateur mesure S1–S3 pour chaque solution, y compris
celles proposées par une IA.

Exécution : python repartition.py
"""
from donnees import ETUDIANTS, GROUPES, ETUDIANTS_IMPOSSIBLE

OPTIONS_VALIDES = {"INFO", "MATH"}
NIVEAUX_VALIDES = {1, 2, 3}
DISPOS_VALIDES = {"matin", "apres-midi", "les deux"}


def compatible(disponibilite, creneau):
    """Vrai si un étudiant avec cette disponibilité peut aller sur ce créneau."""
    return disponibilite == "les deux" or disponibilite == creneau


# ---------------------------------------------------------------- 1. Validation
def valider_donnees(etudiants, groupes):
    """Retourne la liste des erreurs de données (liste vide = données propres)."""
    erreurs = []
    ids = set()
    for id_e, prenom, option, niveau, dispo in etudiants:
        if id_e in ids:
            erreurs.append(f"{id_e} : identifiant en double")
        ids.add(id_e)
        if option not in OPTIONS_VALIDES:
            erreurs.append(f"{id_e} : option inconnue {option!r}")
        if niveau not in NIVEAUX_VALIDES:
            erreurs.append(f"{id_e} : niveau invalide {niveau!r}")
        if dispo not in DISPOS_VALIDES:
            erreurs.append(f"{id_e} : disponibilité invalide {dispo!r}")
    ids_groupes = set()
    for id_g, option, creneau, capacite in groupes:
        if id_g in ids_groupes:
            erreurs.append(f"{id_g} : groupe en double")
        ids_groupes.add(id_g)
        if not isinstance(capacite, int) or capacite <= 0:
            erreurs.append(f"{id_g} : capacité invalide {capacite!r}")
        if creneau not in ("matin", "apres-midi"):
            erreurs.append(f"{id_g} : créneau invalide {creneau!r}")
    return erreurs


# ---------------------------------------------------------------- 2. Faisabilité
def verifier_faisabilite(etudiants, groupes):
    """Retourne la liste des impossibilités (liste vide = problème faisable).

    Pour chaque option, avec A = étudiants « matin » seulement,
    B = « après-midi » seulement, C = « les deux », et cap_m / cap_a les capacités
    totales des groupes du matin / de l'après-midi, une affectation respectant
    H1–H4 existe si et seulement si :  A <= cap_m,  B <= cap_a,  A+B+C <= cap_m+cap_a.
    """
    problemes = []
    for option in sorted({e[2] for e in etudiants}):
        membres = [e for e in etudiants if e[2] == option]
        a = sum(1 for e in membres if e[4] == "matin")
        b = sum(1 for e in membres if e[4] == "apres-midi")
        cap_m = sum(g[3] for g in groupes if g[1] == option and g[2] == "matin")
        cap_a = sum(g[3] for g in groupes if g[1] == option and g[2] == "apres-midi")
        if a > cap_m:
            problemes.append(f"{option} : {a} étudiants dispo le matin seulement, "
                             f"capacité du matin = {cap_m}")
        if b > cap_a:
            problemes.append(f"{option} : {b} étudiants dispo l'après-midi seulement, "
                             f"capacité de l'après-midi = {cap_a}")
        if len(membres) > cap_m + cap_a:
            problemes.append(f"{option} : {len(membres)} étudiants pour "
                             f"{cap_m + cap_a} places")
    return problemes


# ---------------------------------------------------------------- 3. Affectation
def repartir(etudiants, groupes):
    """Affecte les étudiants aux groupes.

    Retourne un dictionnaire {id_groupe: [id_etudiant, ...]}.
    Lève ValueError si les données sont invalides ou le problème impossible.

    Idée : 1) on place d'abord les étudiants les PLUS CONTRAINTS (un seul créneau
    possible), puis les flexibles ; 2) à l'intérieur de chaque catégorie, on
    traite les niveaux du plus élevé au plus bas ; 3) chaque étudiant va dans le
    groupe compatible le moins rempli (à égalité : celui dont la somme des
    niveaux est la plus faible, puis l'ordre alphabétique de l'identifiant).
    """
    erreurs = valider_donnees(etudiants, groupes)
    if erreurs:
        raise ValueError("Données invalides : " + " ; ".join(erreurs))
    problemes = verifier_faisabilite(etudiants, groupes)
    if problemes:
        raise ValueError("Problème impossible : " + " ; ".join(problemes))

    affectation = {g[0]: [] for g in groupes}
    somme_niveaux = {g[0]: 0 for g in groupes}

    def priorite(etudiant):
        flexible = 1 if etudiant[4] == "les deux" else 0
        return (flexible, -etudiant[3], etudiant[0])

    for id_e, prenom, option, niveau, dispo in sorted(etudiants, key=priorite):
        candidats = [g for g in groupes
                     if g[1] == option
                     and compatible(dispo, g[2])
                     and len(affectation[g[0]]) < g[3]]
        # Grâce à la vérification de faisabilité, candidats n'est jamais vide.
        meilleur = min(candidats,
                       key=lambda g: (len(affectation[g[0]]), somme_niveaux[g[0]], g[0]))
        affectation[meilleur[0]].append(id_e)
        somme_niveaux[meilleur[0]] += niveau
    return affectation


# ---------------------------------------------------------------- 4. Vérification
def verifier_repartition(etudiants, groupes, affectation):
    """Vérifie une répartition (la nôtre OU celle d'une IA).

    Retourne {"dures": [violations], "equite": {indicateurs}}.
    """
    par_id = {e[0]: e for e in etudiants}
    groupe_par_id = {g[0]: g for g in groupes}
    violations = []

    # H1 : chaque étudiant exactement une fois, aucun inconnu
    vus = {}
    for id_g, membres in affectation.items():
        if id_g not in groupe_par_id:
            violations.append(f"Groupe inconnu : {id_g}")
            continue
        for id_e in membres:
            vus[id_e] = vus.get(id_e, 0) + 1
    for id_e in par_id:
        if vus.get(id_e, 0) != 1:
            violations.append(f"H1 : {id_e} affecté {vus.get(id_e, 0)} fois")
    for id_e in vus:
        if id_e not in par_id:
            violations.append(f"H1 : étudiant inconnu {id_e}")

    for id_g, membres in affectation.items():
        if id_g not in groupe_par_id:
            continue
        _, option_g, creneau, capacite = groupe_par_id[id_g]
        if len(membres) > capacite:                                     # H4
            violations.append(f"H4 : {id_g} a {len(membres)} membres pour {capacite} places")
        for id_e in membres:
            if id_e not in par_id:
                continue
            _, _, option_e, _, dispo = par_id[id_e]
            if option_e != option_g:                                     # H2
                violations.append(f"H2 : {id_e} ({option_e}) dans {id_g}")
            if not compatible(dispo, creneau):                           # H3
                violations.append(f"H3 : {id_e} ({dispo}) dans {id_g} ({creneau})")

    # Indicateurs d'équité S1–S3
    equite = {}
    for option in sorted({g[1] for g in groupes}):
        ids_g = [g[0] for g in groupes if g[1] == option]
        membres_option = [par_id[i] for i in par_id if par_id[i][2] == option]
        if not membres_option:
            continue
        moyenne_option = sum(e[3] for e in membres_option) / len(membres_option)
        tailles = {g: len(affectation.get(g, [])) for g in ids_g}
        niveaux = {}
        avances = {}
        for g in ids_g:
            lv = [par_id[i][3] for i in affectation.get(g, []) if i in par_id]
            niveaux[g] = round(sum(lv) / len(lv), 2) if lv else None
            avances[g] = sum(1 for n in lv if n == 3)
        nb_avances = sum(1 for e in membres_option if e[3] == 3)
        equite[option] = {
            "tailles": tailles,
            "S1_ecart_tailles_ok": max(tailles.values()) - min(tailles.values()) <= 1,
            "niveau_moyen_option": round(moyenne_option, 2),
            "niveau_moyen_groupes": niveaux,
            "S2_niveaux_ok": all(v is not None and abs(v - moyenne_option) <= 0.5
                                 for v in niveaux.values()),
            "avances_par_groupe": avances,
            "S3_avance_partout_ok": (nb_avances < len(ids_g)
                                     or all(n >= 1 for n in avances.values())),
        }
    return {"dures": violations, "equite": equite}


# ---------------------------------------------------------------- Démonstration
if __name__ == "__main__":
    resultat = repartir(ETUDIANTS, GROUPES)
    noms = {e[0]: f"{e[1]}(niv{e[3]},{e[4]})" for e in ETUDIANTS}
    for id_g, membres in resultat.items():
        print(f"{id_g} [{len(membres)}] : " + ", ".join(noms[i] for i in membres))

    rapport = verifier_repartition(ETUDIANTS, GROUPES, resultat)
    print("\nContraintes dures violées :", rapport["dures"] or "aucune")
    for option, ind in rapport["equite"].items():
        print(f"\n{option} : {ind}")

    print("\n--- Variante impossible ---")
    try:
        repartir(ETUDIANTS_IMPOSSIBLE, GROUPES)
    except ValueError as erreur:
        print(erreur)
