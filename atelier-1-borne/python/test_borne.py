"""Tests de la borne fictive.  Exécution : python -m unittest -v test_borne"""
import unittest
from datetime import date

from borne import valider_passage, DELAI_ANTI_DOUBLE

JOUR = date(2026, 12, 15)
VALIDE_JUSQUA = date(2027, 6, 30)


def passage(**kw):
    kw.setdefault("date_expiration", VALIDE_JUSQUA)
    kw.setdefault("date_du_jour", JOUR)
    return valider_passage(**kw)


class TestCasNormaux(unittest.TestCase):
    def test_paiement_normal(self):
        self.assertEqual(passage(solde=1000, prix=300), (True, 700, "Bon voyage"))

    def test_solde_exactement_egal_au_prix(self):
        self.assertEqual(passage(solde=300, prix=300), (True, 0, "Bon voyage"))

    def test_deux_trajets_successifs(self):
        _, s1, _ = passage(solde=1000, prix=300)
        _, s2, _ = passage(solde=s1, prix=300, secondes_depuis_derniere_validation=3600)
        self.assertEqual(s2, 400)


class TestSolde(unittest.TestCase):
    def test_solde_insuffisant_rien_n_est_debite(self):
        accepte, nouveau, message = passage(solde=250, prix=300)
        self.assertFalse(accepte)
        self.assertEqual(nouveau, 250)
        self.assertIn("50 FCFA", message)

    def test_solde_nul(self):
        accepte, nouveau, _ = passage(solde=0, prix=300)
        self.assertFalse(accepte)
        self.assertEqual(nouveau, 0)

    def test_solde_nul_message_affiche_le_manque(self):
        self.assertEqual(passage(solde=0, prix=300)[2], "Solde insuffisant (il manque 300 FCFA)")


class TestExpiration(unittest.TestCase):
    def test_expiree_hier(self):
        r = passage(solde=1000, prix=300, date_expiration=date(2026, 12, 14))
        self.assertEqual(r, (False, 1000, "Carte expirée"))

    def test_expire_aujourd_hui_reste_valable(self):
        r = passage(solde=1000, prix=300, date_expiration=JOUR)
        self.assertEqual(r, (True, 700, "Bon voyage"))


class TestSituationsExceptionnelles(unittest.TestCase):
    def test_carte_bloquee(self):
        self.assertEqual(passage(solde=1000, prix=300, carte_bloquee=True),
                         (False, 1000, "Carte bloquée"))

    def test_carte_illisible(self):
        self.assertEqual(passage(solde=1000, prix=300, carte_lue=False),
                         (False, None, "Carte illisible, réessayez"))

    def test_double_badge_pas_de_double_debit(self):
        r = passage(solde=700, prix=300, secondes_depuis_derniere_validation=5)
        self.assertEqual(r, (True, 700, "Déjà validé"))

    def test_badge_apres_le_delai_debite_normalement(self):
        r = passage(solde=700, prix=300,
                    secondes_depuis_derniere_validation=DELAI_ANTI_DOUBLE)
        self.assertEqual(r, (True, 400, "Bon voyage"))

    def test_bloquee_prioritaire_sur_double_badge(self):
        r = passage(solde=700, prix=300, carte_bloquee=True,
                    secondes_depuis_derniere_validation=5)
        self.assertFalse(r[0])


class TestEntreesInvalides(unittest.TestCase):
    def test_solde_negatif(self):
        self.assertFalse(passage(solde=-50, prix=300)[0])

    def test_solde_texte(self):
        self.assertFalse(passage(solde="1000", prix=300)[0])

    def test_solde_decimal(self):
        self.assertFalse(passage(solde=1000.5, prix=300)[0])

    def test_solde_booleen(self):
        self.assertFalse(passage(solde=True, prix=300)[0])

    def test_prix_nul(self):
        self.assertIn("tarif", passage(solde=1000, prix=0)[2])

    def test_prix_negatif(self):
        self.assertFalse(passage(solde=1000, prix=-300)[0])

    def test_date_absente(self):
        self.assertIn("date", passage(solde=1000, prix=300, date_expiration=None)[2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
