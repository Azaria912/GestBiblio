"""Affichage des membres (vue, sans regle de gestion)."""
import vue
 
 
def _ligne_membre(membre):
    """Formate la ligne d'affichage d'un membre."""
    return (
        f"#{membre['id']} | {membre['prenom']} {membre['nom']} | "
        f"{membre['email']} | inscrit le {membre['date_inscription']}"
    )


def afficher_liste(membres, titre="Liste des membres"):
    """Affiche une liste de membres et le total."""
    vue.afficher_titre(titre)
    if not membres:
        vue.afficher_ligne("Aucun membre.")
        return
    for membre in membres:
        vue.afficher_ligne(_ligne_membre(membre))
    vue.afficher_ligne(f"Total : {len(membres)} membre(s).")


def afficher_membre(membre):
    """Affiche un membre unique."""
    vue.afficher_titre("Membre")
    vue.afficher_ligne(_ligne_membre(membre))