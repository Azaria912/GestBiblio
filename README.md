# GestBiblio

Application de gestion de bibliothèque (Python, MVC, JSON).

## Fonctionnalités prévues

- Livres : ajouter, modifier, supprimer, lister, rechercher
- Membres : inscrire, modifier, désinscrire, lister
- Emprunts : emprunter (14 jours), rendre, suivre les retards
- Statistiques : livres les plus empruntés, membres les plus actifs, taux d'occupation

## Installation

Il faut Python 3 et Git.

```bash
git clone https://github.com/Azaria912/GestBiblio.git
cd GestBiblio
```

## Utilisation

```bash
python main.py
```

## Tests

Les tests utilisent `unittest` et isolent leurs données dans un dossier temporaire : ils n'écrivent jamais dans `data/`. Depuis la racine du projet :

```bash
python -m unittest discover tests
```

Le dossier `tests/` contient un fichier `test_<module>.py` par module de modèle (par exemple `tests/test_stockage.py`).

## Documentation

- `docs/charte.md`
- `docs/conventions.md`
- `docs/fonctions_stockage.md`

## Équipe

Anicet (Livres), Armand (Membres), Carlos (Emprunts), Aimée (Statistiques), Franck (Stockage et commun).

## Trello

https://trello.com/b/eNt4zMNi/gestbiblio