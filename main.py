"""Point d'entree de l'application GestBiblio (architecture MVC)."""
import vue
import controleur_livres
import controleur_membres
import controleur_emprunts
import controleur_stats


def menu_principal():
    """Affiche le menu principal et delegue aux controles des quatre modules."""
    modules = {
        "1": ("Livres", controleur_livres.menu),
        "2": ("Membres", controleur_membres.menu),
        "3": ("Emprunts", controleur_emprunts.menu),
        "4": ("Statistiques", controleur_stats.menu),
    }
    while True:
        vue.afficher_titre("GestBiblio - Menu principal")
        for cle, (nom, _) in modules.items():
            vue.afficher_ligne(f"{cle}. {nom}")
        vue.afficher_ligne("0. Quitter")
        choix = vue.demander_texte("Votre choix : ")
        if choix == "0":
            vue.afficher_message("Au revoir !")
            return
        if choix in modules:
            modules[choix][1]()
        else:
            vue.afficher_erreur("Choix invalide.")


if __name__ == "__main__":
    menu_principal()