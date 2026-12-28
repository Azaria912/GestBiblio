"""Controleur du module Statistiques : menu et liaison vue / modele."""
import vue
import vue_stats
import stats


def menu():
    """Boucle de menu du module Statistiques."""
    while True:
        vue.afficher_titre("Statistiques")
        vue.afficher_ligne("1. Livres les plus empruntes")
        vue.afficher_ligne("2. Membres les plus actifs")
        vue.afficher_ligne("3. Taux d'occupation")
        vue.afficher_ligne("0. Retour au menu principal")
        choix = vue.demander_texte("Votre choix : ")
        try:
            if choix == "1":
                vue_stats.afficher_classement(
                    stats.livres_plus_empruntes(), "Livres les plus empruntes")
            elif choix == "2":
                vue_stats.afficher_classement(
                    stats.membres_plus_actifs(), "Membres les plus actifs")
            elif choix == "3":
                vue_stats.afficher_taux(stats.taux_occupation())
            elif choix == "0":
                return
            else:
                vue.afficher_erreur("Choix invalide.")
        except ValueError as erreur:
            vue.afficher_erreur(str(erreur))
        vue.pause()