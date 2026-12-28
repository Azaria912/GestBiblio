"""Affichage des statistiques (vue, sans regle de gestion)."""
import vue


def afficher_classement(elements, titre):
    """Affiche un classement de couples (objet, nombre)."""
    vue.afficher_titre(titre)
    if not elements:
        vue.afficher_ligne("Aucune donnee.")
        return
    for rang, (objet, nombre) in enumerate(elements, start=1):
        libelle = objet.get("titre") or f"{objet.get('prenom', '')} {objet.get('nom', '')}".strip()
        vue.afficher_ligne(f"{rang}. {libelle} : {nombre} emprunt(s)")


def afficher_taux(taux):
    """Affiche un taux compris entre 0 et 1 en pourcentage."""
    vue.afficher_titre("Taux d'occupation")
    vue.afficher_ligne(f"{taux:.0%} des livres sont actuellement empruntes")