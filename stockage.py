"""Lecture et ecriture des fichiers JSON de la bibliotheque (modele)."""
import json
import os

DOSSIER_DATA = "data"


def chemin_fichier(nom_fichier):
    """Renvoie le chemin complet d'un fichier de donnees."""
    return os.path.join(DOSSIER_DATA, nom_fichier)


def charger(nom_fichier):
    """Charge une liste depuis un fichier JSON; renvoie [] si absent ou vide."""
    chemin = chemin_fichier(nom_fichier)
    if not os.path.exists(chemin):
        return []
    with open(chemin, "r", encoding="utf-8") as fichier:
        contenu = fichier.read().strip()
    if not contenu:
        return []
    try:
        donnees = json.loads(contenu)
    except json.JSONDecodeError as erreur:
        raise ValueError(f"Fichier JSON invalide : {nom_fichier} ({erreur}).") from erreur
    if not isinstance(donnees, list):
        raise ValueError(f"Le fichier {nom_fichier} doit contenir une liste.")
    return donnees


def sauvegarder(nom_fichier, donnees):
    """Enregistre une liste au format JSON UTF-8, indent=2, ensure_ascii=False."""
    os.makedirs(DOSSIER_DATA, exist_ok=True)
    with open(chemin_fichier(nom_fichier), "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=2)

def prochain_id(donnees):
    """Renvoie le plus grand identifiant existant + 1 (1 si la liste est vide)."""
    if not donnees:
        return 1
    return max(int(element["id"]) for element in donnees) + 1

