"""Tests du module Emprunts (ecrits par Aimee, responsable du module : Carlos)."""
from datetime import date, timedelta
import tempfile
import unittest

import emprunts
import livres
import stockage


class BaseTestEmprunts(unittest.TestCase):
    """Isole les tests dans un dossier temporaire avec deux livres et deux membres."""

    def setUp(self):
        """Cree les donnees de base dans un dossier temporaire."""
        self.temporaire = tempfile.TemporaryDirectory()
        self.dossier_original = stockage.DOSSIER_DATA
        stockage.DOSSIER_DATA = self.temporaire.name
        livres.ajouter_livre("Le Petit Prince", "Saint-Exupery", 1943)
        livres.ajouter_livre("Voyage au centre de la Terre", "Verne", 1864)
        stockage.sauvegarder("membres.json", [
            {
                "id": 1,
                "nom": "Dupont",
                "prenom": "Alice",
                "email": "alice.dupont@example.com",
                "date_inscription": "2026-01-01",
            },
            {
                "id": 2,
                "nom": "Martin",
                "prenom": "Bob",
                "email": "bob.martin@example.com",
                "date_inscription": "2026-01-02",
            },
        ])

    def tearDown(self):
        """Restaure le dossier de donnees reel et nettoie le temporaire."""
        stockage.DOSSIER_DATA = self.dossier_original
        self.temporaire.cleanup()


class TestEmprunterLivre(BaseTestEmprunts):
    """Verifie l'emprunt d'un livre et ses controles."""

    def test_emprunt_valide(self):
        """Un emprunt valide est enregistre et le livre devient indisponible."""
        emprunt = emprunts.emprunter_livre(1, 1, "2026-01-10")
        self.assertEqual(emprunt, {
            "id": 1,
            "id_livre": 1,
            "id_membre": 1,
            "date_emprunt": "2026-01-10",
            "date_retour_prevue": "2026-01-24",
            "date_retour": None,
        })
        self.assertFalse(livres.trouver_livre(1)["disponible"])
        self.assertEqual(emprunts.lister_emprunts(), [emprunt])

    def test_date_par_defaut(self):
        """Sans date, l'emprunt part du jour et la retour prevue est a +14 jours."""
        emprunt = emprunts.emprunter_livre(1, 1)
        self.assertEqual(emprunt["date_emprunt"], date.today().isoformat())
        attendu = date.today() + timedelta(days=14)
        self.assertEqual(emprunt["date_retour_prevue"], attendu.isoformat())

    def test_livre_deja_emprunte_refuse(self):
        """Un livre indisponible ne peut pas etre emprunte une seconde fois."""
        emprunts.emprunter_livre(1, 1, "2026-01-10")
        with self.assertRaises(ValueError):
            emprunts.emprunter_livre(1, 2, "2026-01-11")
        self.assertEqual(len(emprunts.lister_emprunts()), 1)
        self.assertFalse(livres.trouver_livre(1)["disponible"])

    def test_identifiants_inconnus_ou_invalides(self):
        """Un livre ou un membre inconnu ou invalide est refuse."""
        cas = [(99, 1), (1, 99), ("abc", 1), (1, None), (True, 1)]
        for id_livre, id_membre in cas:
            with self.subTest(id_livre=id_livre, id_membre=id_membre):
                with self.assertRaises(ValueError):
                    emprunts.emprunter_livre(id_livre, id_membre, "2026-01-10")
        self.assertTrue(livres.trouver_livre(1)["disponible"])
        self.assertEqual(emprunts.lister_emprunts(), [])

    def test_date_invalide(self):
        """Une date mal formee ou inexistante est refusee."""
        for valeur in ("10/01/2026", "2026-02-30", ""):
            with self.subTest(date=valeur):
                with self.assertRaises(ValueError):
                    emprunts.emprunter_livre(1, 1, valeur)
        self.assertTrue(livres.trouver_livre(1)["disponible"])
        self.assertEqual(emprunts.lister_emprunts(), [])


class TestRendreLivre(BaseTestEmprunts):
    """Verifie le retour d'un livre et ses controles."""

    def test_retour_valide(self):
        """Le retour enregistre la date et rend le livre disponible."""
        emprunt = emprunts.emprunter_livre(1, 1, "2026-01-10")
        rendu = emprunts.rendre_livre(1, "2026-01-20")
        self.assertEqual(rendu["id"], emprunt["id"])
        self.assertEqual(rendu["date_retour"], "2026-01-20")
        self.assertTrue(livres.trouver_livre(1)["disponible"])
        self.assertEqual(emprunts.lister_emprunts()[0]["date_retour"], "2026-01-20")

    def test_retour_sans_date_utilise_aujourd_hui(self):
        """Sans date, le retour est enregistre a la date du jour."""
        emprunts.emprunter_livre(1, 1, (date.today() - timedelta(days=2)).isoformat())
        rendu = emprunts.rendre_livre(1)
        self.assertEqual(rendu["date_retour"], date.today().isoformat())

    def test_retour_livre_non_emprunte_refuse(self):
        """Rendre un livre non emprunte, ou deja rendu, leve une ValueError."""
        with self.assertRaises(ValueError):
            emprunts.rendre_livre(2, "2026-01-20")
        emprunts.emprunter_livre(1, 1, "2026-01-10")
        emprunts.rendre_livre(1, "2026-01-20")
        with self.assertRaises(ValueError):
            emprunts.rendre_livre(1, "2026-01-21")

    def test_retour_livre_inconnu_refuse(self):
        """Rendre un livre inexistant leve une ValueError."""
        with self.assertRaises(ValueError):
            emprunts.rendre_livre(99, "2026-01-20")

    def test_retour_avant_emprunt_refuse(self):
        """Une date de retour anterieure a l'emprunt est refusee sans modifier l'emprunt."""
        emprunts.emprunter_livre(1, 1, "2026-01-10")
        with self.assertRaises(ValueError):
            emprunts.rendre_livre(1, "2026-01-09")
        self.assertIsNone(emprunts.lister_emprunts()[0]["date_retour"])
        self.assertFalse(livres.trouver_livre(1)["disponible"])

    def test_retour_date_invalide(self):
        """Une date de retour mal formee est refusee."""
        emprunts.emprunter_livre(1, 1, "2026-01-10")
        with self.assertRaises(ValueError):
            emprunts.rendre_livre(1, "20-01-2026")
        self.assertIsNone(emprunts.lister_emprunts()[0]["date_retour"])
        self.assertFalse(livres.trouver_livre(1)["disponible"])


class TestListerEtDetailler(BaseTestEmprunts):
    """Verifie l'historique, les emprunts en cours, les retards et les details."""

    def test_lister_emprunts_et_en_cours(self):
        """L'historique contient tout, les emprunts en cours excluent les retours."""
        premier = emprunts.emprunter_livre(1, 1, "2026-01-01")
        second = emprunts.emprunter_livre(2, 2, "2026-01-05")
        emprunts.rendre_livre(1, "2026-01-10")
        self.assertEqual(
            [e["id"] for e in emprunts.lister_emprunts()],
            [premier["id"], second["id"]],
        )
        en_cours = emprunts.lister_emprunts_en_cours()
        self.assertEqual([e["id"] for e in en_cours], [second["id"]])

    def test_lister_emprunts_en_retard(self):
        """Seuls les emprunts en cours dont la date prevue est depassee sont en retard."""
        premier = emprunts.emprunter_livre(1, 1, "2026-01-01")
        second = emprunts.emprunter_livre(2, 2, "2026-01-10")
        self.assertEqual(emprunts.lister_emprunts_en_retard("2026-01-15"), [])
        retards = emprunts.lister_emprunts_en_retard("2026-01-16")
        self.assertEqual([e["id"] for e in retards], [premier["id"]])
        retards = emprunts.lister_emprunts_en_retard("2026-01-25")
        self.assertEqual([e["id"] for e in retards], [premier["id"], second["id"]])
        emprunts.rendre_livre(1, "2026-01-20")
        retards = emprunts.lister_emprunts_en_retard("2026-01-25")
        self.assertEqual([e["id"] for e in retards], [second["id"]])

    def test_lister_emprunts_en_retard_date_invalide(self):
        """Une date de reference invalide leve une ValueError."""
        with self.assertRaises(ValueError):
            emprunts.lister_emprunts_en_retard("2026-13-01")

    def test_detailler_emprunts(self):
        """Les details ajoutent titre, nom complet et jours de retard sans muter la liste."""
        aujourd_hui = date.today()
        emprunts.emprunter_livre(
            1, 1, (aujourd_hui - timedelta(days=20)).isoformat()
        )
        emprunts.emprunter_livre(
            2, 2, (aujourd_hui - timedelta(days=20)).isoformat()
        )
        emprunts.rendre_livre(1, (aujourd_hui - timedelta(days=3)).isoformat())
        originaux = emprunts.lister_emprunts()
        details = emprunts.detailler_emprunts(originaux)
        self.assertNotIn("titre_livre", originaux[0])
        self.assertEqual(details[0]["titre_livre"], "Le Petit Prince")
        self.assertEqual(details[0]["nom_membre"], "Alice Dupont")
        self.assertEqual(details[0]["jours_de_retard"], 3)
        self.assertEqual(details[1]["titre_livre"], "Voyage au centre de la Terre")
        self.assertEqual(details[1]["nom_membre"], "Bob Martin")
        self.assertEqual(details[1]["jours_de_retard"], 6)

    def test_detailler_references_inconnues(self):
        """Un livre ou un membre supprime est signale sans faire echouer le detail."""
        stockage.sauvegarder("emprunts.json", [{
            "id": 1,
            "id_livre": 99,
            "id_membre": 99,
            "date_emprunt": "2026-01-01",
            "date_retour_prevue": "2026-01-15",
            "date_retour": "2026-01-20",
        }])
        detail = emprunts.detailler_emprunts(emprunts.lister_emprunts())[0]
        self.assertEqual(detail["titre_livre"], "Livre inconnu")
        self.assertEqual(detail["nom_membre"], "Membre inconnu")
        self.assertEqual(detail["jours_de_retard"], 5)

    def test_detailler_retard_plancher_zero(self):
        """Un emprunt non echu ou rendu a l'heure n'a aucun jour de retard."""
        aujourd_hui = date.today()
        emprunts.emprunter_livre(1, 1, (aujourd_hui - timedelta(days=5)).isoformat())
        emprunts.emprunter_livre(2, 2, (aujourd_hui - timedelta(days=20)).isoformat())
        emprunts.rendre_livre(2, (aujourd_hui - timedelta(days=6)).isoformat())
        originaux = emprunts.lister_emprunts()
        details = emprunts.detailler_emprunts(originaux)
        self.assertEqual(details[0]["jours_de_retard"], 0)
        self.assertEqual(details[1]["jours_de_retard"], 0)
        self.assertNotIn("titre_livre", originaux[0])
        self.assertNotIn("titre_livre", originaux[1])
    def test_absence_de_donnees(self):
        """Sans aucun emprunt, toutes les listes sont vides."""
        self.assertEqual(emprunts.lister_emprunts(), [])
        self.assertEqual(emprunts.lister_emprunts_en_cours(), [])
        self.assertEqual(emprunts.lister_emprunts_en_retard("2026-01-20"), [])
        self.assertEqual(emprunts.detailler_emprunts([]), [])


if __name__ == "__main__":
    unittest.main()
