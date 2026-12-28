"""Affichage des emprunts (vue, sans regle de gestion)."""
import vue


def afficher_liste(emprunts, titre="Liste des emprunts"):
    """Affiche une liste d'emprunts deja detaillee."""
    vue.afficher_titre(titre)
    if not emprunts:
        vue.afficher_ligne("Aucun emprunt.")
        return
    for emprunt in emprunts:
        etat = "en cours" if emprunt["date_retour"] is None else "rendu"
        vue.afficher_ligne(
            f"#{emprunt['id']} | {emprunt['titre_livre']} | {emprunt['nom_membre']} | "
            f"emprunte le {emprunt['date_emprunt']} | prevu le {emprunt['date_retour_prevue']} | "
            f"{etat} | retard : {emprunt['jours_de_retard']} j"
        )


def afficher_emprunt(emprunt):
    """Affiche un emprunt unique."""
    afficher_liste([emprunt], "Emprunt")