"""Controleur du module Membres : menu et liaison vue / modele."""
import vue
import vue_membres
import membres
import emprunts
 
 
def menu():
    """Boucle de menu du module Membres."""
    while True:
        vue.afficher_titre("Gestion des membres")
        vue.afficher_ligne("1. Inscrire un membre")
        vue.afficher_ligne("2. Modifier un membre")
        vue.afficher_ligne("3. Desinscrire un membre")
        vue.afficher_ligne("4. Lister les membres")
        vue.afficher_ligne("0. Retour au menu principal")
        choix = vue.demander_texte("Votre choix : ")
        try:
            if choix == "1":
                nom = vue.demander_texte("Nom : ")
                prenom = vue.demander_texte("Prenom : ")
                email = vue.demander_texte("Email : ")
                vue_membres.afficher_membre(membres.inscrire_membre(nom, prenom, email))
            elif choix == "2":
                identifiant = vue.demander_entier("Identifiant du membre : ")
                if membres.trouver_membre(identifiant) is None:
                    raise ValueError(f"Membre introuvable : {identifiant}.")
                nom = vue.demander_texte("Nouveau nom (Entree pour conserver) : ")
                prenom = vue.demander_texte("Nouveau prenom (Entree pour conserver) : ")
                email = vue.demander_texte("Nouvel email (Entree pour conserver) : ")
                champs = {}
                if nom:
                    champs["nom"] = nom
                if prenom:
                    champs["prenom"] = prenom
                if email:
                    champs["email"] = email
                vue_membres.afficher_membre(membres.modifier_membre(identifiant, **champs))
            elif choix == "3":
                identifiant = vue.demander_entier("Identifiant du membre : ")
                if any(
                    emprunt["id_membre"] == identifiant
                    for emprunt in emprunts.lister_emprunts_en_cours()
                ):
                    raise ValueError("Le membre a un emprunt en cours.")
                if membres.desinscrire_membre(identifiant):
                    vue.afficher_message("Membre desinscrit.")
            elif choix == "4":
                vue_membres.afficher_liste(membres.lister_membres())
            elif choix == "0":
                return
            else:
                vue.afficher_erreur("Choix invalide.")
        except ValueError as erreur:
            vue.afficher_erreur(str(erreur))
        vue.pause()