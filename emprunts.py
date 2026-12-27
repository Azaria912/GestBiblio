"""Regles de gestion des emprunts (modele)."""
import re
from datetime import date as Date
from datetime import datetime, timedelta

import livres
import stockage

try:
    import membres
except ImportError:  # membres.py n'est pas encore fusionne sur develop
    membres = None

FICHIER_EMPRUNTS = "emprunts.json"
FICHIER_MEMBRES = "membres.json"
DUREE_EMPRUNT = 14
FORMAT_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _en_date(valeur):
    """Convertit une date (objet date ou texte AAAA-MM-JJ) en date."""
    if isinstance(valeur, datetime):
        return valeur.date()
    if isinstance(valeur, Date):
        return valeur
    if not isinstance(valeur, str) or not FORMAT_DATE.match(valeur.strip()):
        raise ValueError("La date doit etre au format AAAA-MM-JJ.")
    try:
        return Date.fromisoformat(valeur.strip())
    except ValueError as erreur:
        raise ValueError(f"Date invalide : {valeur}.") from erreur


def _date_reference(date):
    """Renvoie la date fournie, ou la date du jour si elle est absente."""
    if date is None:
        return Date.today()
    return _en_date(date)


def _verifier_id(valeur, nom):
    """Convertit un identifiant en entier, ou leve une ValueError."""
    if isinstance(valeur, bool):
        raise ValueError(f"Identifiant de {nom} invalide : {valeur}.")
    try:
        return int(valeur)
    except (TypeError, ValueError) as erreur:
        raise ValueError(f"Identifiant de {nom} invalide : {valeur}.") from erreur


def _trouver_membre(id_membre):
    """Renvoie le membre correspondant a l'identifiant, ou None."""
    if membres is not None:
        return membres.trouver_membre(id_membre)
    for membre in stockage.charger(FICHIER_MEMBRES):
        if membre.get("id") == id_membre:
            return membre
    return None


def emprunter_livre(id_livre, id_membre, date=None):
    """Enregistre un emprunt valide, rend le livre indisponible et renvoie l'emprunt."""
    id_livre = _verifier_id(id_livre, "livre")
    id_membre = _verifier_id(id_membre, "membre")
    jour = _date_reference(date)
    livre = livres.trouver_livre(id_livre)
    if livre is None:
        raise ValueError(f"Livre introuvable : {id_livre}.")
    if _trouver_membre(id_membre) is None:
        raise ValueError(f"Membre introuvable : {id_membre}.")
    if not livre["disponible"]:
        raise ValueError(f"Le livre {id_livre} est deja emprunte.")
    emprunts = stockage.charger(FICHIER_EMPRUNTS)
    if any(e["id_livre"] == id_livre and e.get("date_retour") is None for e in emprunts):
        raise ValueError(f"Le livre {id_livre} a deja un emprunt en cours.")
    emprunt = {
        "id": stockage.prochain_id(emprunts),
        "id_livre": id_livre,
        "id_membre": id_membre,
        "date_emprunt": jour.isoformat(),
        "date_retour_prevue": (jour + timedelta(days=DUREE_EMPRUNT)).isoformat(),
        "date_retour": None,
    }
    emprunts.append(emprunt)
    stockage.sauvegarder(FICHIER_EMPRUNTS, emprunts)
    livres.modifier_livre(id_livre, disponible=False)
    return emprunt
