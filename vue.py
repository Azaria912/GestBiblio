"""Outils communs d'affichage et de saisie (vue, sans regle de gestion)."""


def afficher_titre(titre):
    """Affiche un titre de section."""
    print(f"\n=== {titre} ===")


def afficher_message(message):
    """Affiche un message a l'utilisateur."""
    print(message)


def afficher_erreur(message):
    """Affiche un message d'erreur a l'utilisateur."""
    print(f"Erreur : {message}")


def afficher_ligne(message):
    """Affiche une ligne de resultat."""
    print(f"  {message}")


def demander_texte(invite):
    """Lit une chaine saisie par l'utilisateur."""
    return input(invite).strip()


def demander_entier(invite):
    """Lit un entier saisi par l'utilisateur (sans regle metier)."""
    saisie = input(invite).strip()
    try:
        return int(saisie)
    except ValueError as erreur:
        raise ValueError("Veuillez saisir un nombre entier.") from erreur


def pause():
    """Attend une validation avant de revenir au menu."""
    input("\nAppuyez sur Entree pour continuer...")