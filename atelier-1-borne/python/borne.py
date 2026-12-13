"""
Atelier 1 — Borne de paiement de transport (CAS PÉDAGOGIQUE FICTIF)

Inspiré du contexte des bus de Dakar. Les tarifs, règles et délais ci-dessous
sont INVENTÉS pour l'exercice : ils ne représentent PAS les tarifs ni le
règlement officiels de Dakar Dem Dikk.

Règles de référence (version finale construite pendant l'atelier) :
  R0. Si la carte n'a pas pu être lue -> refus « Carte illisible, réessayez ».
  R1. Les données doivent être valides : solde = entier >= 0, prix = entier > 0,
      dates présentes. Sinon -> refus « Erreur technique » (aucun débit).
  R2. Si la carte est bloquée (perte, vol) -> refus « Carte bloquée ».
  R3. Si la date du jour est APRÈS la date d'expiration -> refus « Carte expirée ».
      (La carte reste valable le jour même de son expiration.)
  R4. Si la même carte a été validée il y a moins de DELAI_ANTI_DOUBLE secondes
      -> accepté SANS nouveau débit : « Déjà validé ».
  R5. Si solde < prix -> refus « Solde insuffisant » (on affiche le manque).
  R6. Sinon -> débit : nouveau_solde = solde - prix ; « Bon voyage ».
  L'ordre des vérifications compte : on ne débite jamais avant d'avoir tout vérifié.

Montants en FCFA, nombres entiers.
Exécution : python borne.py
"""
from datetime import date

DELAI_ANTI_DOUBLE = 60  # secondes (valeur fictive)


def valider_passage(solde, prix, date_expiration, date_du_jour,
                    carte_lue=True, carte_bloquee=False,
                    secondes_depuis_derniere_validation=None):
    """Applique les règles R0 à R6.

    Retourne un tuple (accepte, nouveau_solde, message).
    En cas de refus, nouveau_solde est égal au solde initial (rien n'est débité),
    sauf si la carte n'a pas pu être lue ou si les données sont invalides
    (nouveau_solde vaut alors None : on ne sait pas quel est le solde).
    """
    # R0 — lecture de la carte
    if not carte_lue:
        return False, None, "Carte illisible, réessayez"

    # R1 — validité des données
    if not est_entier(solde) or solde < 0:
        return False, None, "Erreur technique : solde invalide"
    if not est_entier(prix) or prix <= 0:
        return False, None, "Erreur technique : tarif invalide"
    if not isinstance(date_expiration, date) or not isinstance(date_du_jour, date):
        return False, None, "Erreur technique : date invalide"

    # R2 — carte bloquée
    if carte_bloquee:
        return False, solde, "Carte bloquée"

    # R3 — expiration
    if date_du_jour > date_expiration:
        return False, solde, "Carte expirée"

    # R4 — double validation accidentelle
    if (secondes_depuis_derniere_validation is not None
            and 0 <= secondes_depuis_derniere_validation < DELAI_ANTI_DOUBLE):
        return True, solde, "Déjà validé"

    # R5 — solde insuffisant
    if solde < prix:
        manque = prix - solde
        return False, solde, f"Solde insuffisant (il manque {manque} FCFA)"

    # R6 — paiement
    return True, solde - prix, "Bon voyage"


def est_entier(valeur):
    """Vrai si valeur est un entier Python (les booléens sont exclus)."""
    return isinstance(valeur, int) and not isinstance(valeur, bool)


if __name__ == "__main__":
    aujourd_hui = date(2026, 12, 15)
    exemples = [
        ("Cas normal", dict(solde=1000, prix=300)),
        ("Solde exactement égal", dict(solde=300, prix=300)),
        ("Solde insuffisant", dict(solde=250, prix=300)),
        ("Carte expirée hier", dict(solde=1000, prix=300, date_expiration=date(2026, 12, 14))),
        ("Expire aujourd'hui", dict(solde=1000, prix=300, date_expiration=aujourd_hui)),
        ("Carte bloquée", dict(solde=1000, prix=300, carte_bloquee=True)),
        ("Double badge (5 s)", dict(solde=700, prix=300, secondes_depuis_derniere_validation=5)),
        ("Carte illisible", dict(solde=1000, prix=300, carte_lue=False)),
        ("Solde négatif (bug)", dict(solde=-50, prix=300)),
        ("Tarif à 0 (config)", dict(solde=1000, prix=0)),
    ]
    for nom, params in exemples:
        params.setdefault("date_expiration", date(2027, 6, 30))
        params.setdefault("date_du_jour", aujourd_hui)
        accepte, nouveau, message = valider_passage(**params)
        statut = "ACCEPTÉ" if accepte else "REFUSÉ "
        print(f"{nom:<24} {statut}  solde après = {nouveau!s:<5}  « {message} »")
