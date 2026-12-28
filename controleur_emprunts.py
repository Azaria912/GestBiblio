"""Controleur du module Emprunts : menu et liaison vue / modele."""
import vue
import vue_emprunts
import emprunts


def menu():
    """Boucle de menu du module Emprunts."""
    while True:
        vue.afficher_titre("Gestion des emprunts")
        vue.afficher_ligne("1. Emprunter un livre")
        vue.afficher_ligne("2. Rendre un livre")
        vue.afficher_ligne("3. Lister les emprunts en cours")
        vue.afficher_ligne("4. Lister les emprunts en retard")
        vue.afficher_ligne("5. Historique complet")
        vue.afficher_ligne("0. Retour au menu principal")
        choix = vue.demander_texte("Votre choix : ")
        try:
            if choix == "1":
                id_livre = vue.demander_entier("Identifiant du livre : ")
                id_membre = vue.demander_entier("Identifiant du membre : ")
                vue_emprunts.afficher_emprunt(
                    emprunts.detailler_emprunts([
                        emprunts.emprunter_livre(id_livre, id_membre)
                    ])[0]
                )
            elif choix == "2":
                id_livre = vue.demander_entier("Identifiant du livre rendu : ")
                vue_emprunts.afficher_emprunt(
                    emprunts.detailler_emprunts([emprunts.rendre_livre(id_livre)])[0]
                )
            elif choix == "3":
                vue_emprunts.afficher_liste(
                    emprunts.detailler_emprunts(emprunts.lister_emprunts_en_cours()),
                    "Emprunts en cours")
            elif choix == "4":
                vue_emprunts.afficher_liste(
                    emprunts.detailler_emprunts(emprunts.lister_emprunts_en_retard()),
                    "Emprunts en retard")
            elif choix == "5":
                vue_emprunts.afficher_liste(
                    emprunts.detailler_emprunts(emprunts.lister_emprunts()),
                    "Historique des emprunts")
            elif choix == "0":
                return
            else:
                vue.afficher_erreur("Choix invalide.")
        except ValueError as erreur:
            vue.afficher_erreur(str(erreur))
        vue.pause()