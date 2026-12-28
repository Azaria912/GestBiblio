"""Regles de gestion des membres (modele)."""
from datetime import date
import stockage
 
FICHIER_MEMBRES = "membres.json"
 
 
def _verifier_texte(valeur, nom):
    """Verifie qu'un champ texte obligatoire n'est pas vide."""
    if valeur is None or not str(valeur).strip():
        raise ValueError(f"Le champ {nom} est obligatoire.")
    return " ".join(str(valeur).split())
 
 
def _verifier_email(email):
    """Verifie un format minimal d'adresse email."""
    email = _verifier_texte(email, "email")
    partie_locale, separateur, domaine = email.partition("@")
    if (
        not partie_locale
        or not separateur
        or email.count("@") != 1
        or ".." in email
        or any(caractere.isspace() for caractere in email)
        or "." not in domaine
        or domaine.startswith(".")
        or domaine.endswith(".")
    ):
        raise ValueError("L'adresse email n'est pas valide.")
    return email
 
 
def inscrire_membre(nom, prenom, email):
    """Inscrit un membre valide, le sauvegarde et le renvoie."""
    nom = _verifier_texte(nom, "nom")
    prenom = _verifier_texte(prenom, "prenom")
    email = _verifier_email(email)
    membres = stockage.charger(FICHIER_MEMBRES)
    if any(membre["email"].casefold() == email.casefold() for membre in membres):
        raise ValueError("Un membre utilise deja cet email.")
    membre = {
        "id": stockage.prochain_id(membres),
        "nom": nom,
        "prenom": prenom,
        "email": email,
        "date_inscription": date.today().isoformat(),
    }
    membres.append(membre)
    stockage.sauvegarder(FICHIER_MEMBRES, membres)
    return membre
 
 
def trouver_membre(id_membre):
    """Renvoie le membre correspondant a l'identifiant, ou None."""
    for membre in stockage.charger(FICHIER_MEMBRES):
        if membre["id"] == id_membre:
            return membre
    return None
 
 
def modifier_membre(id_membre, **champs):
    """Modifie les champs autorises d'un membre existant et sauvegarde."""
    membres = stockage.charger(FICHIER_MEMBRES)
    membre = next((element for element in membres if element["id"] == id_membre), None)
    if membre is None:
        raise ValueError(f"Membre introuvable : {id_membre}.")
    autorises = {"nom", "prenom", "email"}
    inconnus = set(champs) - autorises
    if inconnus:
        raise ValueError(f"Champ(s) non autorise(s) : {', '.join(sorted(inconnus))}.")
    if not champs:
        raise ValueError("Aucune modification indiquee.")
    for cle, valeur in champs.items():
        if cle == "email":
            membre[cle] = _verifier_email(valeur)
        else:
            membre[cle] = _verifier_texte(valeur, cle)
    if any(
        autre["id"] != id_membre and autre["email"].casefold() == membre["email"].casefold()
        for autre in membres
    ):
        raise ValueError("Un autre membre utilise deja cet email.")
    stockage.sauvegarder(FICHIER_MEMBRES, membres)
    return membre
 
 
def desinscrire_membre(id_membre):
    """Desinscrit un membre existant et renvoie True."""
    membres = stockage.charger(FICHIER_MEMBRES)
    membre = next((element for element in membres if element["id"] == id_membre), None)
    if membre is None:
        raise ValueError(f"Membre introuvable : {id_membre}.")
    membres.remove(membre)
    stockage.sauvegarder(FICHIER_MEMBRES, membres)
    return True
 
 
def lister_membres():
    """Renvoie tous les membres enregistres."""
    return stockage.charger(FICHIER_MEMBRES)