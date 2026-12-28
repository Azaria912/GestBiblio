"""Tests du module Statistiques."""
import tempfile
import unittest

import stats
import stockage


class TestStats(unittest.TestCase):
    """Verifie les statistiques de la bibliotheque."""

    def setUp(self):
        """Utilise un dossier temporaire a la place de data/."""
        self.temporaire = tempfile.TemporaryDirectory()
        self.dossier_original = stockage.DOSSIER_DATA
        stockage.DOSSIER_DATA = self.temporaire.name

    def tearDown(self):
        """Remet le vrai dossier de donnees."""
        stockage.DOSSIER_DATA = self.dossier_original
        self.temporaire.cleanup()

    def creer_donnees(self):
        """Cree 4 livres, 2 membres et 4 emprunts, dont un en cours."""
        livres = [
            {"id": 1, "titre": "Livre A", "auteur": "Auteur A", "annee": 2001, "disponible": True},
            {"id": 2, "titre": "Livre B", "auteur": "Auteur B", "annee": 2002, "disponible": False},
            {"id": 3, "titre": "Livre C", "auteur": "Auteur C", "annee": 2003, "disponible": True},
            {"id": 4, "titre": "Livre D", "auteur": "Auteur D", "annee": 2004, "disponible": True},
        ]
        membres = [
            {"id": 1, "nom": "Nom1", "prenom": "Prenom1", "email": "un@example.com",
             "date_inscription": "2026-01-01"},
            {"id": 2, "nom": "Nom2", "prenom": "Prenom2", "email": "deux@example.com",
             "date_inscription": "2026-01-01"},
        ]
        # Chaque ligne : id du livre, id du membre, date de retour.
        lignes = [(2, 1, "2026-02-05"), (1, 1, "2026-02-05"), (3, 2, "2026-02-05"), (2, 1, None)]
        emprunts = [
            {"id": numero, "id_livre": id_livre, "id_membre": id_membre,
             "date_emprunt": "2026-02-01", "date_retour_prevue": "2026-02-15",
             "date_retour": date_retour}
            for numero, (id_livre, id_membre, date_retour) in enumerate(lignes, start=1)
        ]
        stockage.sauvegarder("livres.json", livres)
        stockage.sauvegarder("membres.json", membres)
        stockage.sauvegarder("emprunts.json", emprunts)

    def test_taux_sans_livre(self):
        """Sans livre, le taux vaut 0.0."""
        self.assertEqual(stats.taux_occupation(), 0.0)

    def test_taux_un_livre_sur_quatre(self):
        """Un livre emprunte sur quatre donne 0.25."""
        self.creer_donnees()
        self.assertAlmostEqual(stats.taux_occupation(), 0.25)

    def test_classements_sans_emprunt(self):
        """Sans emprunt, les deux classements sont vides."""
        self.assertEqual(stats.livres_plus_empruntes(), [])
        self.assertEqual(stats.membres_plus_actifs(), [])

    def test_livres_plus_empruntes(self):
        """Le livre 2 est premier, avec deux emprunts."""
        self.creer_donnees()
        livre, nombre = stats.livres_plus_empruntes()[0]
        self.assertEqual(livre["id"], 2)
        self.assertEqual(nombre, 2)

    def test_membres_plus_actifs(self):
        """Le membre 1 est premier, avec trois emprunts."""
        self.creer_donnees()
        membre, nombre = stats.membres_plus_actifs()[0]
        self.assertEqual(membre["id"], 1)
        self.assertEqual(nombre, 3)

    def test_nombre_limite(self):
        """Le parametre n limite la taille du classement."""
        self.creer_donnees()
        self.assertEqual(len(stats.livres_plus_empruntes(n=1)), 1)

    def test_egalite_par_identifiant(self):
        """A egalite d'emprunts, le plus petit id passe en premier."""
        self.creer_donnees()
        classement = stats.livres_plus_empruntes()
        identifiants = [livre["id"] for livre, nombre in classement]
        self.assertEqual(identifiants, [2, 1, 3])


if __name__ == "__main__":
    unittest.main()