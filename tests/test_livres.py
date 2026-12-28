"""Tests du module Livres (ecrits par Armand, responsable du module : Anicet)."""
import tempfile
import unittest
import stockage
import livres
 
 
class TestLivres(unittest.TestCase):
    """Verifie ajout, modification, suppression, recherche et erreurs."""
 
    def setUp(self):
        """Isole les tests dans un dossier temporaire."""
        self.temporaire = tempfile.TemporaryDirectory()
        self.dossier_original = stockage.DOSSIER_DATA
        stockage.DOSSIER_DATA = self.temporaire.name
 
    def tearDown(self):
        """Restaure le dossier de donnees reel."""
        stockage.DOSSIER_DATA = self.dossier_original
        self.temporaire.cleanup()
 
    def test_ajouter_livre_et_annee_texte(self):
        """Un livre valide est ajoute et l'annee texte est convertie en entier."""
        livre = livres.ajouter_livre("Le Petit Prince", "Saint-Exupery", "1943")
        self.assertEqual(livre["id"], 1)
        self.assertEqual(livre["annee"], 1943)
        self.assertTrue(livre["disponible"])
        self.assertEqual(livres.lister_livres(), [livre])
 
    def test_ajouter_champs_vides_refuses(self):
        """Les champs obligatoires vides levent une ValueError."""
        with self.assertRaises(ValueError):
            livres.ajouter_livre("", "Auteur", 2000)
        with self.assertRaises(ValueError):
            livres.ajouter_livre("Titre", "  ", 2000)
        with self.assertRaises(ValueError):
            livres.ajouter_livre("Titre", "Auteur", "")
 
    def test_ajouter_annee_invalide(self):
        """Une annee non numerique ou hors bornes est refusee."""
        with self.assertRaises(ValueError):
            livres.ajouter_livre("Titre", "Auteur", "abc")
        with self.assertRaises(ValueError):
            livres.ajouter_livre("Titre", "Auteur", 1000)
 
    def test_doublon_refuse(self):
        """Le meme couple titre/auteur ne peut pas etre ajoute deux fois."""
        livres.ajouter_livre("Titre", "Auteur", 2000)
        with self.assertRaises(ValueError):
            livres.ajouter_livre("titre", "auteur", 2001)
 
    def test_modifier_livre_et_persistance(self):
        """La modification est enregistree dans le fichier JSON."""
        livre = livres.ajouter_livre("Titre initial", "Auteur", 2000)
        modifie = livres.modifier_livre(livre["id"], titre="Titre modifie", disponible="false")
        self.assertEqual(modifie["titre"], "Titre modifie")
        self.assertFalse(modifie["disponible"])
        self.assertEqual(livres.trouver_livre(1)["titre"], "Titre modifie")
 
    def test_modifier_id_inconnu(self):
        """Modifier un livre inexistant leve une ValueError."""
        with self.assertRaises(ValueError):
            livres.modifier_livre(99, titre="Autre")
 
    def test_supprimer_livre(self):
        """La suppression retire le livre et une seconde suppression echoue."""
        livre = livres.ajouter_livre("Titre", "Auteur", 2000)
        self.assertTrue(livres.supprimer_livre(livre["id"]))
        self.assertEqual(livres.lister_livres(), [])
        with self.assertRaises(ValueError):
            livres.supprimer_livre(livre["id"])
  
    def test_supprimer_livre_emprunte_refuse(self):
        """Un livre indisponible (emprunte) ne peut pas etre supprime."""
        livre = livres.ajouter_livre("Titre", "Auteur", 2000)
        livres.modifier_livre(livre["id"], disponible=False)
        with self.assertRaises(ValueError):
            livres.supprimer_livre(livre["id"])
        self.assertIsNotNone(livres.trouver_livre(livre["id"]))
        self.assertFalse(livres.trouver_livre(livre["id"])["disponible"])
 
    def test_rechercher_par_titre_et_auteur(self):
        """La recherche ignore la casse et couvre titre et auteur."""
        livres.ajouter_livre("Le Petit Prince", "Saint-Exupery", 1943)
        livres.ajouter_livre("Voyage au centre de la Terre", "Verne", 1864)
        self.assertEqual(len(livres.rechercher_livres("petit")), 1)
        self.assertEqual(len(livres.rechercher_livres("VERNE")), 1)
        self.assertEqual(livres.rechercher_livres("introuvable"), [])
        with self.assertRaises(ValueError):
            livres.rechercher_livres("")
 
    def test_lister_livres_disponibles(self):
        """Seuls les livres disponibles sont renvoyes."""
        premier = livres.ajouter_livre("Livre A", "Auteur A", 2001)
        livres.ajouter_livre("Livre B", "Auteur B", 2002)
        livres.modifier_livre(premier["id"], disponible=False)
        disponibles = livres.lister_livres_disponibles()
        self.assertEqual([livre["titre"] for livre in disponibles], ["Livre B"])
 
 
if __name__ == "__main__":
    unittest.main()