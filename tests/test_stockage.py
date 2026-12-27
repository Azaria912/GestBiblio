"""Tests du module stockage (ecrits par Anicet, responsable commun Franck)."""
import os
import tempfile
import unittest

import stockage


class TestStockage(unittest.TestCase):
    """Verifie la lecture, l'ecriture JSON et le calcul du prochain identifiant."""

    def setUp(self):
        """Isole les tests dans un dossier temporaire."""
        self.temporaire = tempfile.TemporaryDirectory()
        self.dossier_original = stockage.DOSSIER_DATA
        stockage.DOSSIER_DATA = self.temporaire.name

    def tearDown(self):
        """Restaure le dossier de donnees reel et nettoie le temporaire."""
        stockage.DOSSIER_DATA = self.dossier_original
        self.temporaire.cleanup()

    def test_charger_fichier_absent(self):
        """Un fichier absent est traite comme une liste vide."""
        self.assertEqual(stockage.charger("absent.json"), [])

    def test_charger_fichier_vide(self):
        """Un fichier vide est traite comme une liste vide."""
        with open(stockage.chemin_fichier("vide.json"), "w", encoding="utf-8") as fichier:
            fichier.write("   ")
        self.assertEqual(stockage.charger("vide.json"), [])

    def test_sauvegarder_et_charger(self):
        """Les donnees sont ecrites en UTF-8 et relues a l'identique."""
        donnees = [{"id": 1, "titre": "Les Miserables", "auteur": "Hugo"}]
        stockage.sauvegarder("livres.json", donnees)
        self.assertEqual(stockage.charger("livres.json"), donnees)
        with open(stockage.chemin_fichier("livres.json"), "r", encoding="utf-8") as fichier:
            contenu = fichier.read()
        self.assertIn("Les Miserables", contenu)
        self.assertIn("\n  ", contenu)

    def test_charger_json_invalide(self):
        """Un contenu JSON invalide leve une ValueError en francais."""
        with open(stockage.chemin_fichier("mauvais.json"), "w", encoding="utf-8") as fichier:
            fichier.write("{pas du json")
        with self.assertRaises(ValueError):
            stockage.charger("mauvais.json")

    def test_prochain_id(self):
        """Le prochain identifiant vaut le plus grand id + 1."""
        self.assertEqual(stockage.prochain_id([]), 1)
        self.assertEqual(stockage.prochain_id([{"id": 2}, {"id": 7}, {"id": 4}]), 8)


if __name__ == "__main__":
    unittest.main()