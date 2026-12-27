"""Affichage des livres (vue, sans regle de gestion)."""
import vue


def afficher_liste(livres, titre="Liste des livres"):
    """Affiche une liste de livres avec leur disponibilite."""
    vue.afficher_titre(titre)
    if not livres:
        vue.afficher_ligne("Aucun livre.")
        return
    for livre in livres:
        etat = "disponible" if livre["disponible"] else "emprunte"
        vue.afficher_ligne(
            f"#{livre['id']} | {livre['titre']} | {livre['auteur']} | "
            f"{livre['annee']} | {etat}"
        )


def afficher_livre(livre):
    """Affiche un livre unique."""
    afficher_liste([livre], "Livre")