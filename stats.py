"""Statistiques de la bibliotheque (modele, lecture seule)."""
import emprunts
import livres


def _verifier_limite(n):
    """Verifie que la limite n est un entier positif (0 renvoie une liste vide)."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("Le nombre de resultats doit etre un entier.")
    if n < 0:
        raise ValueError("Le nombre de resultats ne peut pas etre negatif.")
    return n


def _compter_emprunts(cle):
    """Compte les emprunts de l'historique par valeur d'une cle (id_livre, id_membre)."""
    compteur = {}
    for emprunt in emprunts.lister_emprunts():
        identifiant = emprunt.get(cle)
        if identifiant is not None:
            compteur[identifiant] = compteur.get(identifiant, 0) + 1
    return compteur


def livres_plus_empruntes(n=5):
    """Renvoie les n livres les plus empruntes sous forme de couples (livre, nombre).

    Tous les emprunts de l'historique sont comptes, rendus ou non. Le classement
    est trie par nombre d'emprunts decroissant puis par identifiant croissant.
    Les emprunts qui designent un livre supprime sont ignores.
    """
    n = _verifier_limite(n)
    classement = []
    for id_livre, nombre in _compter_emprunts("id_livre").items():
        livre = livres.trouver_livre(id_livre)
        if livre is not None:
            classement.append((livre, nombre))
    classement.sort(key=lambda couple: (-couple[1], couple[0]["id"]))
    return classement[:n]
