# Fonctions et stockage de GestBiblio

## 1. Les fonctions de stockage.py
- `chemin_fichier(nom_fichier)` : donne le chemin du fichier dans le dossier `data`.
- `charger(nom_fichier)` : lit un fichier JSON et renvoie une liste. Si le fichier est absent ou vide, elle renvoie une liste vide.
- `sauvegarder(nom_fichier, donnees)` : écrit la liste dans le fichier JSON. Elle crée le dossier `data` s'il n'existe pas.
- `prochain_id(donnees)` : renvoie le plus grand identifiant + 1, ou 1 si la liste est vide.