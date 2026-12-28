"""Statistiques de la bibliotheque (modele, lecture seule)."""
import emprunts
import livres
import stockage

try:
    import membres
except ImportError:  # membres.py n'est pas encore fusionne sur develop
    membres = None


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


def _trouver_membre(id_membre):
    """Renvoie le membre correspondant a l'identifiant, ou None."""
    if membres is not None:
        return membres.trouver_membre(id_membre)
    for membre in stockage.charger("membres.json"):
        if membre.get("id") == id_membre:
            return membre
    return None


def membres_plus_actifs(n=5):
    """Renvoie les n membres les plus actifs sous forme de couples (membre, nombre).

    Tous les emprunts de l'historique sont comptes, rendus ou non. Le classement
    est trie par nombre d'emprunts decroissant puis par identifiant croissant.
    Les emprunts qui designent un membre supprime sont ignores.
    """
    n = _verifier_limite(n)
    classement = []
    for id_membre, nombre in _compter_emprunts("id_membre").items():
        membre = _trouver_membre(id_membre)
        if membre is not None:
            classement.append((membre, nombre))
    classement.sort(key=lambda couple: (-couple[1], couple[0]["id"]))
    return classement[:n]


def taux_occupation():
    """Renvoie la part des livres non disponibles, entre 0 et 1.

    Le taux vaut 0.0 s'il n'y a aucun livre. Les livres sont lus via
    livres.lister_livres(), sans modification des donnees.
    """
    tous_les_livres = livres.lister_livres()
    if not tous_les_livres:
        return 0.0
    non_disponibles = sum(
        1 for livre in tous_les_livres if not livre.get("disponible", False)
    )
    return non_disponibles / len(tous_les_livres)
