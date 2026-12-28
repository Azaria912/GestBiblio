"""Tests du module membres (ecrits par Carlos, responsable Armand)."""
import os
import tempfile
import unittest
from datetime import date

import membres
import stockage


class BaseTestMembres(unittest.TestCase):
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


class TestInscriptionMembres(BaseTestMembres):
    """Verifie l'inscription des membres et la validation des donnees."""

    def test_inscrire_membre_valide(self):
        """Un membre valide est enregistre avec un id et la date du jour."""
        membre = membres.inscrire_membre(
            "Dupont", "Alice", "alice.dupont@example.com"
        )
        attendu = {
            "id": 1,
            "nom": "Dupont",
            "prenom": "Alice",
            "email": "alice.dupont@example.com",
            "date_inscription": date.today().isoformat(),
        }
        self.assertEqual(membre, attendu)
        self.assertEqual(stockage.charger("membres.json"), [membre])
        self.assertEqual(membres.trouver_membre(1), attendu)

    def test_ids_incrementes(self):
        """Chaque nouveau membre recoit l'identifiant suivant."""
        premier = membres.inscrire_membre(
            "Dupont", "Alice", "alice@example.com"
        )
        second = membres.inscrire_membre(
            "Martin", "Bob", "bob@example.com"
        )
        self.assertEqual(premier["id"], 1)
        self.assertEqual(second["id"], 2)

    def test_inscrire_email_deja_utilise_refuse(self):
        """Un email deja enregistre est refuse."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        with self.assertRaises(ValueError):
            membres.inscrire_membre("Martin", "Bob", "alice@example.com")
        self.assertEqual(len(membres.lister_membres()), 1)

    def test_inscrire_champs_vides_refuses(self):
        """Les champs obligatoires vides ou absents levent une ValueError."""
        cas_invalides = [
            ("", "Alice", "alice@example.com"),
            ("   ", "Alice", "alice@example.com"),
            (None, "Alice", "alice@example.com"),
            ("Dupont", "", "alice@example.com"),
            ("Dupont", "   ", "alice@example.com"),
            ("Dupont", None, "alice@example.com"),
            ("Dupont", "Alice", ""),
            ("Dupont", "Alice", "   "),
            ("Dupont", "Alice", None),
        ]
        for nom, prenom, email in cas_invalides:
            with self.subTest(nom=nom, prenom=prenom, email=email):
                with self.assertRaises(ValueError):
                    membres.inscrire_membre(nom, prenom, email)
        self.assertEqual(membres.lister_membres(), [])

    def test_inscrire_email_invalide_refuse(self):
        """Un email sans format valide est refuse."""
        emails_invalides = (
            "pas-un-email",
            "alice@",
            "@example.com",
            "alice@example",
        )
        for email in emails_invalides:
            with self.subTest(email=email):
                with self.assertRaises(ValueError):
                    membres.inscrire_membre("Dupont", "Alice", email)
        self.assertEqual(membres.lister_membres(), [])


class TestConsultationMembres(BaseTestMembres):
    """Verifie la liste et la recherche des membres."""

    def test_lister_membres_vide(self):
        """Sans fichier de donnees, la liste des membres est vide."""
        self.assertEqual(membres.lister_membres(), [])

    def test_lister_membres(self):
        """La liste contient tous les membres enregistres."""
        premier = membres.inscrire_membre(
            "Dupont", "Alice", "alice@example.com"
        )
        second = membres.inscrire_membre(
            "Martin", "Bob", "bob@example.com"
        )
        self.assertEqual(membres.lister_membres(), [premier, second])

    def test_trouver_membre(self):
        """La recherche renvoie le membre correspondant ou None."""
        membre = membres.inscrire_membre(
            "Dupont", "Alice", "alice@example.com"
        )
        self.assertEqual(membres.trouver_membre(1), membre)
        self.assertIsNone(membres.trouver_membre(99))


class TestModificationMembres(BaseTestMembres):
    """Verifie la modification controlee des membres."""

    def test_modifier_membre(self):
        """Les champs modifies sont enregistres et renvoyes."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        modifie = membres.modifier_membre(1, nom="Martin", prenom="Bob")
        self.assertEqual(modifie["nom"], "Martin")
        self.assertEqual(modifie["prenom"], "Bob")
        self.assertEqual(modifie["email"], "alice@example.com")
        self.assertEqual(modifie["id"], 1)
        self.assertEqual(membres.trouver_membre(1), modifie)

    def test_modifier_email(self):
        """L'email d'un membre peut etre modifie."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        modifie = membres.modifier_membre(1, email="alice.martin@example.com")
        self.assertEqual(modifie["email"], "alice.martin@example.com")
        self.assertEqual(
            stockage.charger("membres.json")[0]["email"],
            "alice.martin@example.com",
        )

    def test_modifier_id_inconnu_refuse(self):
        """La modification d'un membre inexistant leve une ValueError."""
        with self.assertRaises(ValueError):
            membres.modifier_membre(99, nom="Martin")

    def test_modifier_sans_champ_refusee(self):
        """Une modification sans aucun champ leve une ValueError."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        with self.assertRaises(ValueError):
            membres.modifier_membre(1)

    def test_modifier_champ_inconnu_refuse(self):
        """Un champ non autorise leve une ValueError."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        with self.assertRaises(ValueError):
            membres.modifier_membre(1, couleur="bleu")

    def test_modifier_champ_invalide_refuse(self):
        """Une valeur invalide leve une ValueError sans rien modifier."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        cas = (
            {"nom": ""},
            {"prenom": "   "},
            {"email": "pas-un-email"},
        )
        for champs in cas:
            with self.subTest(champs=champs):
                with self.assertRaises(ValueError):
                    membres.modifier_membre(1, **champs)
        membre = membres.trouver_membre(1)
        self.assertEqual(membre["nom"], "Dupont")
        self.assertEqual(membre["prenom"], "Alice")
        self.assertEqual(membre["email"], "alice@example.com")

    def test_modifier_email_deja_utilise_refuse(self):
        """Prendre l'email d'un autre membre leve une ValueError."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        membres.inscrire_membre("Martin", "Bob", "bob@example.com")
        with self.assertRaises(ValueError):
            membres.modifier_membre(2, email="alice@example.com")
        self.assertEqual(membres.trouver_membre(2)["email"], "bob@example.com")


class TestDesinscriptionMembres(BaseTestMembres):
    """Verifie la desinscription controlee des membres."""

    def test_desinscrire_membre(self):
        """Un membre existant est supprime et la fonction renvoie True."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        second = membres.inscrire_membre("Martin", "Bob", "bob@example.com")
        self.assertTrue(membres.desinscrire_membre(1))
        self.assertIsNone(membres.trouver_membre(1))
        self.assertEqual(membres.lister_membres(), [second])
        self.assertEqual(stockage.charger("membres.json"), [second])

    def test_desinscrire_id_inconnu_refuse(self):
        """La desinscription d'un membre inexistant leve une ValueError."""
        with self.assertRaises(ValueError):
            membres.desinscrire_membre(99)

    def test_desinscrire_deux_fois_refuse(self):
        """Un membre deja supprime ne peut pas etre supprime a nouveau."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        self.assertTrue(membres.desinscrire_membre(1))
        with self.assertRaises(ValueError):
            membres.desinscrire_membre(1)


class TestPersistanceMembres(BaseTestMembres):
    """Verifie l'ecriture des membres dans le fichier JSON."""

    def test_fichier_json_utf8_et_indente(self):
        """Le fichier membres.json est ecrit en UTF-8 avec une indentation."""
        membres.inscrire_membre(
            "Lefèvre", "Noémie", "noemie.lefevre@example.com"
        )
        chemin = stockage.chemin_fichier("membres.json")
        self.assertTrue(os.path.exists(chemin))
        with open(chemin, "r", encoding="utf-8") as fichier:
            contenu = fichier.read()
        self.assertIn("Lefèvre", contenu)
        self.assertIn("Noémie", contenu)
        self.assertNotIn("\\u00e9", contenu)
        self.assertIn("\n  ", contenu)
        self.assertEqual(len(stockage.charger("membres.json")), 1)

    def test_donnees_conservees_entre_les_appels(self):
        """Le membre enregistre reste lisible apres un rechargement."""
        membres.inscrire_membre("Dupont", "Alice", "alice@example.com")
        self.assertEqual(len(membres.lister_membres()), 1)
        self.assertEqual(
            membres.lister_membres()[0]["email"], "alice@example.com"
        )


if __name__ == "__main__":
    unittest.main()
