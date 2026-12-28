"""Tests du controleur du module Livres."""
import contextlib
import io
import tempfile
import unittest
from unittest.mock import patch

import controleur_livres
import livres
import stockage


class BaseTestControleurLivres(unittest.TestCase):
    """Isole les tests dans un dossier temporaire."""

    def setUp(self):
        """Remplace le dossier de donnees par un dossier temporaire."""
        self.temporaire = tempfile.TemporaryDirectory()
        self.dossier_original = stockage.DOSSIER_DATA
        stockage.DOSSIER_DATA = self.temporaire.name

    def tearDown(self):
        """Restaure le dossier de donnees reel et nettoie le temporaire."""
        stockage.DOSSIER_DATA = self.dossier_original
        self.temporaire.cleanup()


class TestModificationLivre(BaseTestControleurLivres):
    """Verifie le menu de modification des livres."""

    def test_modifier_livre_inconnu_sans_demander_les_champs(self):
        """Un identifiant inconnu est refuse avant de demander les nouveaux champs."""
        sortie = io.StringIO()
        with patch.object(
            controleur_livres.vue, "demander_entier", return_value=99
        ), patch.object(
            controleur_livres.vue, "demander_texte", side_effect=["2", "0"]
        ) as demander_texte, patch.object(controleur_livres.vue, "pause"):
            with contextlib.redirect_stdout(sortie):
                controleur_livres.menu()
        self.assertEqual(demander_texte.call_count, 2)
        self.assertIn("Livre introuvable : 99.", sortie.getvalue())

    def test_modifier_livre_existant(self):
        """Un livre existant est modifie normalement."""
        livres.ajouter_livre("Titre initial", "Auteur", 2000)
        sortie = io.StringIO()
        with patch.object(
            controleur_livres.vue, "demander_entier", return_value=1
        ), patch.object(
            controleur_livres.vue,
            "demander_texte",
            side_effect=["2", "Titre modifie", "", "", "0"],
        ), patch.object(controleur_livres.vue, "pause"):
            with contextlib.redirect_stdout(sortie):
                controleur_livres.menu()
        self.assertEqual(livres.trouver_livre(1)["titre"], "Titre modifie")
        self.assertNotIn("Livre introuvable", sortie.getvalue())


if __name__ == "__main__":
    unittest.main()
