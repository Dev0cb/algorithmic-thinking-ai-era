"""Tests de la démo « moyenne ».  Exécution : python -m unittest -v test_moyenne"""
import unittest

import moyenne_naive
import moyenne_robuste as mr


class TestVersionNaive(unittest.TestCase):
    """Ces tests DOCUMENTENT les défauts de la version naïve (ils passent car ils
    vérifient que le défaut existe bien)."""

    def test_cas_normal_correct(self):
        self.assertAlmostEqual(moyenne_naive.calculer_moyenne([12, 15, 9, 17, 11]), 12.8)

    def test_note_negative_acceptee_en_silence(self):
        self.assertAlmostEqual(moyenne_naive.calculer_moyenne([12, -5, 14]), 7.0)

    def test_note_superieure_a_20_acceptee_en_silence(self):
        self.assertAlmostEqual(moyenne_naive.calculer_moyenne([12, 25, 14]), 17.0)

    def test_liste_vide_plante(self):
        with self.assertRaises(ZeroDivisionError):
            moyenne_naive.calculer_moyenne([])

    def test_texte_plante(self):
        with self.assertRaises(TypeError):
            moyenne_naive.calculer_moyenne(["12", 14, 15])

    def test_valeur_manquante_plante(self):
        with self.assertRaises(TypeError):
            moyenne_naive.calculer_moyenne([12, None, 15])

    def test_doublon_biaise_la_moyenne(self):
        # vraie moyenne de 3 étudiants (12, 18, 10) = 13.33 ; avec doublon = 14.5
        self.assertAlmostEqual(moyenne_naive.calculer_moyenne([12, 18, 18, 10]), 14.5)


class TestVersionRobuste(unittest.TestCase):

    def test_cas_normal(self):
        r = mr.calculer_moyenne([("E1", 12), ("E2", 15), ("E3", 9), ("E4", 17), ("E5", 11)])
        self.assertEqual(r["moyenne"], 12.8)
        self.assertEqual(r["rejets"], [])

    def test_bornes_incluses(self):
        r = mr.calculer_moyenne([("E1", 0), ("E2", 20)])
        self.assertEqual(r["moyenne"], 10.0)
        self.assertEqual(r["valides"], 2)

    def test_note_negative_rejetee(self):
        r = mr.calculer_moyenne([("E1", 12), ("E2", -5), ("E3", 14)])
        self.assertEqual(r["moyenne"], 13.0)
        self.assertEqual(r["rejets"][0][0], "E2")

    def test_note_trop_grande_rejetee(self):
        r = mr.calculer_moyenne([("E1", 12), ("E2", 25)])
        self.assertEqual(r["moyenne"], 12.0)
        self.assertIn("intervalle", r["rejets"][0][2])

    def test_liste_vide_erreur_explicite(self):
        with self.assertRaises(ValueError):
            mr.calculer_moyenne([])

    def test_aucune_note_valide_erreur_explicite(self):
        with self.assertRaises(ValueError):
            mr.calculer_moyenne([("E1", -1), ("E2", None)])

    def test_texte_numerique_avec_virgule(self):
        r = mr.calculer_moyenne([("E1", "12,5"), ("E2", "13.5")])
        self.assertEqual(r["moyenne"], 13.0)

    def test_texte_non_numerique_rejete(self):
        r = mr.calculer_moyenne([("E1", "douze"), ("E2", 10)])
        self.assertEqual(r["moyenne"], 10.0)
        self.assertIn("non numérique", r["rejets"][0][2])

    def test_valeur_manquante_rejetee(self):
        r = mr.calculer_moyenne([("E1", None), ("E2", ""), ("E3", 16)])
        self.assertEqual(r["moyenne"], 16.0)
        self.assertEqual(len(r["rejets"]), 2)

    def test_booleen_rejete(self):
        r = mr.calculer_moyenne([("E1", True), ("E2", 10)])
        self.assertEqual(r["valides"], 1)

    def test_doublon_garde_le_premier(self):
        r = mr.calculer_moyenne([("E1", 12), ("E2", 18), ("E2", 18), ("E3", 10)])
        self.assertEqual(r["moyenne"], 13.33)
        self.assertEqual(r["rejets"], [("E2", 18, "doublon")])

    def test_nan_rejete(self):
        r = mr.calculer_moyenne([("E1", float("nan")), ("E2", 8)])
        self.assertEqual(r["moyenne"], 8.0)

    def test_jeu_de_demo(self):
        classe = [("E01", 12), ("E02", 18), ("E03", "14,5"), ("E04", -5), ("E05", 25),
                  ("E06", None), ("E07", "douze"), ("E02", 18), ("E08", 11)]
        r = mr.calculer_moyenne(classe)
        # notes retenues : 12, 18, 14.5, 11 -> 55.5 / 4 = 13.875 -> 13.88
        self.assertEqual(r["valides"], 4)
        self.assertEqual(r["moyenne"], 13.88)
        self.assertEqual(len(r["rejets"]), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
