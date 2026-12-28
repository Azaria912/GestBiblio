"""Controleur du module Livres : menu et liaison vue / modele."""
import vue
import vue_livres
import livres


def menu():
    """Boucle de menu du module Livres."""
    while True:
        vue.afficher_titre("Gestion des livres")
        vue.afficher_ligne("1. Ajouter un livre")
        vue.afficher_ligne("2. Modifier un livre")
        vue.afficher_ligne("3. Supprimer un livre")
        vue.afficher_ligne("4. Lister les livres")
        vue.afficher_ligne("5. Rechercher un livre")
        vue.afficher_ligne("6. Lister les livres disponibles")
        vue.afficher_ligne("0. Retour au menu principal")
        choix = vue.demander_texte("Votre choix : ")
        try:
            if choix == "1":
                titre = vue.demander_texte("Titre : ")
                auteur = vue.demander_texte("Auteur : ")
                annee = vue.demander_texte("Annee : ")
                vue_livres.afficher_livre(livres.ajouter_livre(titre, auteur, annee))
            elif choix == "2":
                identifiant = vue.demander_entier("Identifiant du livre : ")
                if livres.trouver_livre(identifiant) is None:
                    raise ValueError(f"Livre introuvable : {identifiant}.")
                titre = vue.demander_texte("Nouveau titre (Entree pour conserver) : ")
                auteur = vue.demander_texte("Nouvel auteur (Entree pour conserver) : ")
                annee = vue.demander_texte("Nouvelle annee (Entree pour conserver) : ")
                champs = {}
                if titre:
                    champs["titre"] = titre
                if auteur:
                    champs["auteur"] = auteur
                if annee:
                    champs["annee"] = annee
                vue_livres.afficher_livre(livres.modifier_livre(identifiant, **champs))
            elif choix == "3":
                identifiant = vue.demander_entier("Identifiant du livre : ")
                if livres.supprimer_livre(identifiant):
                    vue.afficher_message("Livre supprime.")
            elif choix == "4":
                vue_livres.afficher_liste(livres.lister_livres())
            elif choix == "5":
                terme = vue.demander_texte("Titre ou auteur recherche : ")
                resultats = livres.rechercher_livres(terme)
                vue_livres.afficher_liste(resultats, "Resultats de la recherche")
            elif choix == "6":
                disponibles = livres.lister_livres_disponibles()
                vue_livres.afficher_liste(disponibles, "Livres disponibles")
            elif choix == "0":
                return
            else:
                vue.afficher_erreur("Choix invalide.")
        except ValueError as erreur:
            vue.afficher_erreur(str(erreur))
        vue.pause()