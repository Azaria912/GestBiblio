"""Le point d'entree de l'application GestBiblio."""


def afficher_menu():
    """Affiche les entrees du menu principal."""
    print("\n GestBiblio - Menu principal ")
    print("  1. Livres")
    print("  2. Membres")
    print("  3. Emprunts")
    print("  4. Statistiques")
    print("  0. Quitter")


if __name__ == "__main__":
    afficher_menu()