"""Point d'entree de l'application GestBiblio."""


def afficher_menu():
    """Affiche les entrees du menu principal."""
    print("\n GestBiblio :  Menu principal ")
    print("  1. Livres")
    print("  2. Membres")
    print("  3. Emprunts")
    print("  4. Statistiques")
    print("  0. Quitter")


def menu_principal():
    """Repete le menu jusqu'a ce que l'utilisateur choisisse 0."""
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            return
        if choix in ("1", "2", "3", "4"):
            print("Option indisponible pour le moment.")
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu_principal()