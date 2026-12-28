"""Point d'entree de GestBiblio (Jalon 2 : Livres et Membres)."""
import vue
import controleur_livres
import controleur_membres
 
 
def menu_principal():
    """Affiche le menu principal et lance le module choisi."""
    modules = {
        "1": ("Livres", controleur_livres.menu),
        "2": ("Membres", controleur_membres.menu),
    }
    while True:
        vue.afficher_titre("GestBiblio - Menu principal")
        for cle, (nom, _) in modules.items():
            vue.afficher_ligne(f"{cle}. {nom}")
        vue.afficher_ligne("3. Emprunts (Jalon 3)")
        vue.afficher_ligne("4. Statistiques (Jalon 3)")
        vue.afficher_ligne("0. Quitter")
        choix = vue.demander_texte("Votre choix : ")
        if choix == "0":
            vue.afficher_message("Au revoir !")
            return
        if choix in modules:
            modules[choix][1]()
        elif choix in ("3", "4"):
            vue.afficher_message("Module prevu au Jalon 3.")
        else:
            vue.afficher_erreur("Choix invalide.")
 
 
if __name__ == "__main__":
    menu_principal()
