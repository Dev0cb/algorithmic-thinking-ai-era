"""Tests de l'atelier 2.  Exécution : python -m unittest -v test_repartition"""
import itertools
import random
import unittest

from donnees import ETUDIANTS, GROUPES, ETUDIANTS_IMPOSSIBLE
from repartition import (repartir, verifier_repartition, verifier_faisabilite,
                         valider_donnees, compatible)


class TestJeuOfficiel(unittest.TestCase):
    def setUp(self):
        self.aff = repartir(ETUDIANTS, GROUPES)
        self.rapport = verifier_repartition(ETUDIANTS, GROUPES, self.aff)

    def test_aucune_contrainte_dure_violee(self):
        self.assertEqual(self.rapport["dures"], [])

    def test_tous_les_etudiants_places(self):
        self.assertEqual(sum(len(m) for m in self.aff.values()), 30)

    def test_tailles_equilibrees(self):
        for ind in self.rapport["equite"].values():
            self.assertTrue(ind["S1_ecart_tailles_ok"])

    def test_niveaux_equilibres(self):
        for ind in self.rapport["equite"].values():
            self.assertTrue(ind["S2_niveaux_ok"])

    def test_un_avance_par_groupe(self):
        for ind in self.rapport["equite"].values():
            self.assertTrue(ind["S3_avance_partout_ok"])

    def test_resultat_deterministe(self):
        self.assertEqual(self.aff, repartir(ETUDIANTS, GROUPES))


class TestCasImpossiblesEtInvalides(unittest.TestCase):
    def test_trop_d_etudiants_apres_midi(self):
        with self.assertRaises(ValueError) as ctx:
            repartir(ETUDIANTS_IMPOSSIBLE, GROUPES)
        self.assertIn("impossible", str(ctx.exception))

    def test_trop_d_etudiants_au_total(self):
        groupes = [("G1", "INFO", "matin", 1)]
        etudiants = [("A", "a", "INFO", 1, "les deux"), ("B", "b", "INFO", 2, "les deux")]
        self.assertTrue(verifier_faisabilite(etudiants, groupes))

    def test_option_sans_groupe(self):
        groupes = [("G1", "INFO", "matin", 5)]
        etudiants = [("A", "a", "MATH", 1, "les deux")]
        with self.assertRaises(ValueError):
            repartir(etudiants, groupes)

    def test_identifiant_en_double(self):
        etudiants = [("A", "a", "INFO", 1, "matin"), ("A", "b", "INFO", 2, "matin")]
        self.assertTrue(valider_donnees(etudiants, [("G", "INFO", "matin", 5)]))

    def test_niveau_invalide(self):
        etudiants = [("A", "a", "INFO", 4, "matin")]
        with self.assertRaises(ValueError):
            repartir(etudiants, [("G", "INFO", "matin", 5)])

    def test_liste_vide(self):
        self.assertEqual(repartir([], GROUPES), {g[0]: [] for g in GROUPES})


class TestVerificateurDetecteLesErreurs(unittest.TestCase):
    """Le vérificateur doit attraper les erreurs typiques d'une réponse d'IA."""

    def setUp(self):
        self.aff = {k: list(v) for k, v in repartir(ETUDIANTS, GROUPES).items()}

    def test_etudiant_oublie(self):
        self.aff["TD-INFO-1"].pop()
        self.assertTrue(any(v.startswith("H1") for v in
                            verifier_repartition(ETUDIANTS, GROUPES, self.aff)["dures"]))

    def test_etudiant_en_double(self):
        self.aff["TD-INFO-2"].append(self.aff["TD-INFO-1"][0])
        self.assertTrue(verifier_repartition(ETUDIANTS, GROUPES, self.aff)["dures"])

    def test_mauvais_creneau(self):
        # E03 (Fatou) n'est disponible que l'après-midi
        for membres in self.aff.values():
            if "E03" in membres:
                membres.remove("E03")
        self.aff["TD-INFO-1"].append("E03")
        dures = verifier_repartition(ETUDIANTS, GROUPES, self.aff)["dures"]
        self.assertTrue(any(v.startswith("H3") for v in dures))

    def test_mauvaise_option(self):
        for membres in self.aff.values():
            if "E19" in membres:
                membres.remove("E19")
        self.aff["TD-INFO-1"].append("E19")
        dures = verifier_repartition(ETUDIANTS, GROUPES, self.aff)["dures"]
        self.assertTrue(any(v.startswith("H2") for v in dures))

    def test_etudiant_invente(self):
        self.aff["TD-INFO-1"].append("E99")
        self.assertTrue(verifier_repartition(ETUDIANTS, GROUPES, self.aff)["dures"])


class TestProprietesSurInstancesAleatoires(unittest.TestCase):
    """Sur 300 petites instances aléatoires, on compare avec une recherche
    exhaustive : faisable <=> l'algorithme trouve une solution valide."""

    def existe_solution(self, etudiants, groupes):
        for choix in itertools.product(range(len(groupes)), repeat=len(etudiants)):
            aff = {g[0]: [] for g in groupes}
            for e, i in zip(etudiants, choix):
                aff[groupes[i][0]].append(e[0])
            if not verifier_repartition(etudiants, groupes, aff)["dures"]:
                return True
        return False

    def test_aleatoire(self):
        rng = random.Random(2026)
        for _ in range(300):
            groupes = [(f"G{i}", rng.choice(["INFO", "MATH"]),
                        rng.choice(["matin", "apres-midi"]), rng.randint(1, 3))
                       for i in range(rng.randint(1, 3))]
            etudiants = [(f"E{i}", "x", rng.choice(["INFO", "MATH"]), rng.randint(1, 3),
                          rng.choice(["matin", "apres-midi", "les deux"]))
                         for i in range(rng.randint(0, 6))]
            faisable = not verifier_faisabilite(etudiants, groupes)
            self.assertEqual(faisable, self.existe_solution(etudiants, groupes))
            if faisable:
                aff = repartir(etudiants, groupes)
                self.assertEqual(verifier_repartition(etudiants, groupes, aff)["dures"], [])


class TestCompatible(unittest.TestCase):
    def test_table(self):
        self.assertTrue(compatible("les deux", "matin"))
        self.assertTrue(compatible("matin", "matin"))
        self.assertFalse(compatible("matin", "apres-midi"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
