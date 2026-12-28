"""Tests des saisies de la vue."""
import unittest
from unittest.mock import patch

import vue


class TestDemanderEntier(unittest.TestCase):
    """Verifie la saisie d'un nombre entier."""

    def test_nombre_valide(self):
        """Un nombre saisi est converti en entier."""
        with patch("builtins.input", return_value=" 12 "):
            self.assertEqual(vue.demander_entier("Numero : "), 12)

    def test_texte_refuse_en_francais(self):
        """Un texte est refuse avec un message en francais."""
        with patch("builtins.input", return_value="abc"):
            with self.assertRaises(ValueError) as contexte:
                vue.demander_entier("Numero : ")
        self.assertEqual(str(contexte.exception), "Veuillez saisir un nombre entier.")


if __name__ == "__main__":
    unittest.main()