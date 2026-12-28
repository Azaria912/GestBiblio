"""Affichage des membres (vue, sans regle de gestion)."""
import vue
 
 
def afficher_liste(membres, titre="Liste des membres"):
    """Affiche une liste de membres."""
    vue.afficher_titre(titre)
    if not membres:
        vue.afficher_ligne("Aucun membre.")
        return
    for membre in membres:
        vue.afficher_ligne(
            f"#{membre['id']} | {membre['prenom']} {membre['nom']} | "
            f"{membre['email']} | inscrit le {membre['date_inscription']}"
        )
 
 
def afficher_membre(membre):
    """Affiche un membre unique."""
    afficher_liste([membre], "Membre")