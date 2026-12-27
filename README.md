# GestBiblio

Application de gestion de bibliotheque (Python, MVC, JSON).

## Equipe

Anicet, Armand, Carlos, Aimee, Franck

## Tests

Les tests utilisent `unittest` et isolent leurs donnees dans un dossier
temporaire : ils n'ecrivent jamais dans `data/`.

Depuis la racine du projet, lancer :

    python -m unittest discover tests

Le dossier `tests/` contient un fichier `test_<module>.py` par module du modele
(par exemple `tests/test_stockage.py`).

## Trello

https://trello.com/b/eNt4zMNi/gestbiblio
