"""Regles de gestion des livres (modele)."""
from datetime import date

import stockage

FICHIER_LIVRES = "livres.json"
ANNEE_MIN = 1450


def _verifier_texte(valeur, nom):
    """Verifie qu'un champ texte obligatoire n'est pas vide."""
    if valeur is None or not str(valeur).strip():
        raise ValueError(f"Le champ {nom} est obligatoire.")
    return str(valeur).strip()


def _verifier_annee(annee):
    """Convertit et verifie l'annee de parution (texte ou entier)."""
    if annee is None or not str(annee).strip():
        raise ValueError("L'annee est obligatoire.")
    try:
        valeur = int(str(annee).strip())
    except ValueError as erreur:
        raise ValueError("L'annee doit etre un entier valide.") from erreur
    annee_max = date.today().year + 1
    if valeur < ANNEE_MIN or valeur > annee_max:
        raise ValueError(f"L'annee doit etre comprise entre {ANNEE_MIN} et {annee_max}.")
    return valeur


def _verifier_disponibilite(valeur):
    """Convertit la disponibilite en booleen."""
    if isinstance(valeur, bool):
        return valeur
    if isinstance(valeur, str) and valeur.strip().lower() in ("true", "oui", "1"):
        return True
    if isinstance(valeur, str) and valeur.strip().lower() in ("false", "non", "0"):
        return False
    raise ValueError("La disponibilite doit etre vrai ou faux.")


def ajouter_livre(titre, auteur, annee):
    """Ajoute un livre valide, le sauvegarde et le renvoie."""
    titre = _verifier_texte(titre, "titre")
    auteur = _verifier_texte(auteur, "auteur")
    annee = _verifier_annee(annee)
    livres = stockage.charger(FICHIER_LIVRES)
    for livre in livres:
        if (livre["titre"].casefold() == titre.casefold()
                and livre["auteur"].casefold() == auteur.casefold()):
            raise ValueError("Ce livre existe deja (meme titre et meme auteur).")
    livre = {
        "id": stockage.prochain_id(livres),
        "titre": titre,
        "auteur": auteur,
        "annee": annee,
        "disponible": True,
    }
    livres.append(livre)
    stockage.sauvegarder(FICHIER_LIVRES, livres)
    return livre


def trouver_livre(id_livre):
    """Renvoie le livre correspondant a l'identifiant, ou None."""
    for livre in stockage.charger(FICHIER_LIVRES):
        if livre["id"] == id_livre:
            return livre
    return None


def modifier_livre(id_livre, **champs):
    """Modifie les champs autorises d'un livre existant et le sauvegarde."""
    livres = stockage.charger(FICHIER_LIVRES)
    livre = next((element for element in livres if element["id"] == id_livre), None)
    if livre is None:
        raise ValueError(f"Livre introuvable : {id_livre}.")
    autorises = {"titre", "auteur", "annee", "disponible"}
    inconnus = set(champs) - autorises
    if inconnus:
        raise ValueError(f"Champ(s) non autorise(s) : {', '.join(sorted(inconnus))}.")
    if not champs:
        raise ValueError("Aucune modification indiquee.")
    for cle, valeur in champs.items():
        if cle in ("titre", "auteur"):
            livre[cle] = _verifier_texte(valeur, cle)
        elif cle == "annee":
            livre[cle] = _verifier_annee(valeur)
        elif cle == "disponible":
            livre[cle] = _verifier_disponibilite(valeur)
    for autre in livres:
        if (autre["id"] != id_livre
                and autre["titre"].casefold() == livre["titre"].casefold()
                and autre["auteur"].casefold() == livre["auteur"].casefold()):
            raise ValueError("Un autre livre porte deja ce titre et cet auteur.")
    stockage.sauvegarder(FICHIER_LIVRES, livres)
    return livre

def supprimer_livre(id_livre):
    """Supprime un livre existant et renvoie True.

    Un livre indisponible (emprunte) ne peut pas etre supprime.
    """
    livres = stockage.charger(FICHIER_LIVRES)
    livre = next((element for element in livres if element["id"] == id_livre), None)
    if livre is None:
        raise ValueError(f"Livre introuvable : {id_livre}.")
    if not livre.get("disponible", False):
        raise ValueError(
            f"Le livre {id_livre} est emprunte et ne peut pas etre supprime."
        )
    livres.remove(livre)
    stockage.sauvegarder(FICHIER_LIVRES, livres)
    return True


def rechercher_livres(terme):
    """Recherche un terme dans le titre ou l'auteur, sans tenir compte de la casse."""
    if terme is None or not str(terme).strip():
        raise ValueError("Le terme de recherche est obligatoire.")
    cle = str(terme).strip().casefold()
    return [
        livre for livre in stockage.charger(FICHIER_LIVRES)
        if cle in livre["titre"].casefold() or cle in livre["auteur"].casefold()
    ]

def lister_livres():
    """Renvoie tous les livres enregistres."""
    return stockage.charger(FICHIER_LIVRES)

def lister_livres_disponibles():
    """Retourne uniquement les livres disponibles."""
    livres = lister_livres()

    return [
        livre for livre in livres
        if livre.get("disponible", False)
    ]