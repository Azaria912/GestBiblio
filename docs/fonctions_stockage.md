# Fonctions et stockage de GestBiblio

##  1. Les fonctions de stockage.py
- `chemin_fichier(nom_fichier)` : donne le chemin du fichier dans le dossier `data`.
- `charger(nom_fichier)` : lit un fichier JSON et renvoie une liste. Si le fichier est absent ou vide, elle renvoie une liste vide.
- `sauvegarder(nom_fichier, donnees)` : écrit la liste dans le fichier JSON. Elle crée le dossier `data` s'il n'existe pas.
- `prochain_id(donnees)` : renvoie le plus grand identifiant + 1, ou 1 si la liste est vide.

## 2. Les formats JSON

Chaque fichier contient une liste. Les dates sont au format AAAA-MM-JJ.

### livres.json

- `id` : le numéro unique du livre
- `titre` et `auteur` : des textes obligatoires
- `annee` :l'année de parution, un nombre entier
- `disponible` : donne `true` si le livre est libre et `false` s'il est emprunté

### membres.json

- `id` :le numéro unique du membre
- `nom`, `prenom` et `email` : des textes obligatoires
- `date_inscription` :la  date d'inscription du membre

### emprunts.json

- `id` : le numéro unique de l'emprunt
- `id_livre` :le numéro du livre emprunté
- `id_membre` :le numéro du membre qui emprunte
- `date_emprunt` :le jour de l'emprunt
- `date_retour_prevue` : donc 14 jours après l'emprunt
- `date_retour` :le  jour du retour, ou `null` si le livre n'est pas rendu

## 3. Les erreurs

Quand une règle n'est pas respectée, le programme lève une `ValueError` avec un message en français. Le menu affiche ce message et continue, sans s'arrêter.

### Dans stockage.py

- le contenu du fichier JSON est invalide
- le fichier ne contient pas une liste

### Dans livres.py

- le titre, l'auteur ou l'année est vide
- l'année n'est pas un nombre entier, ou elle est hors limites (avant 1450 ou trop loin dans le futur)
- un livre avec le même titre et le même auteur existe déjà
- le livre demandé n'existe pas

- la disponibilité n'est ni vrai ni faux
- on modifie un champ qui n'existe pas, ou aucun champ
- le terme de recherche est vide

### Dans membres.py

- un champ obligatoire est vide
- l'e-mail est déjà utilisé par un autre membre
- le membre demandé n'existe pas

### Dans emprunts.py

- l'identifiant du livre ou du membre est invalide ou inconnu
- le livre est déjà emprunté
- on rend un livre qui n'est pas emprunté
- la date n'est pas au format AAAA-MM-JJ
- la date de retour est avant la date d'emprunt

## 4. Le taux d'occupation

Le taux d'occupation est la part des livres actuellement empruntés :

`nombre de livres non disponibles / nombre total de livres`

Le résultat est compris entre 0 et 1. Il vaut 0.0 s'il n'y a aucun livre.

Exemple : 1 livre emprunté sur 4 donne 0.25, soit 25 %.