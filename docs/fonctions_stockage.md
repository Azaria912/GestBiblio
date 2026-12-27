# Fonctions et stockage de GestBiblio

#  1. Les fonctions de stockage.py
- `chemin_fichier(nom_fichier)` : donne le chemin du fichier dans le dossier `data`.
- `charger(nom_fichier)` : lit un fichier JSON et renvoie une liste. Si le fichier est absent ou vide, elle renvoie une liste vide.
- `sauvegarder(nom_fichier, donnees)` : écrit la liste dans le fichier JSON. Elle crée le dossier `data` s'il n'existe pas.
- `prochain_id(donnees)` : renvoie le plus grand identifiant + 1, ou 1 si la liste est vide.

# 2. Les formats JSON

Chaque fichier contient une liste. Les dates sont au format AAAA-MM-JJ.

# livres.json

- `id` : le numéro unique du livre
- `titre` et `auteur` : des textes obligatoires
- `annee` :l'année de parution, un nombre entier
- `disponible` : donne `true` si le livre est libre et `false` s'il est emprunté

# membres.json

- `id` :le numéro unique du membre
- `nom`, `prenom` et `email` : des textes obligatoires
- `date_inscription` :la  date d'inscription du membre

# emprunts.json

- `id` : le numéro unique de l'emprunt
- `id_livre` :le numéro du livre emprunté
- `id_membre` :le numéro du membre qui emprunte
- `date_emprunt` :le jour de l'emprunt
- `date_retour_prevue` : donc 14 jours après l'emprunt
- `date_retour` :le  jour du retour, ou `null` si le livre n'est pas rendu