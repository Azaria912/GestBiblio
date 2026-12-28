# Conventions techniques - GestBiblio

## 1. Organisation du projet
- Architecture : separation par responsabilites (modele/stockage, vues/menu, logique metier par module).
- Point d'entree : `main.py`.
- Donnees : dossier `data/` (fichiers JSON).
- Tests : dossier `tests/`, executes avec `python -m unittest discover tests`.
- Documentation : dossier `docs/`.

## 2. Conventions Python
- Style : PEP 8.
- Nommage : `snake_case` pour fonctions, variables, modules et fichiers.
- Encodage des fichiers source : UTF-8.
- Docstrings : presentes sur les modules, classes et fonctions (messages en francais).
- Messages utilisateur/erreurs : en francais, clairs.

## 3. Format JSON (reference)
- Encodage : UTF-8.
- Structure : chaque fichier contient une **liste** d'objets JSON.
- Ecriture : `json.dump(..., ensure_ascii=False, indent=2)`.
- Lecture : fichier absent ou vide => `[]` ; JSON invalide => `ValueError` explicite en francais.
- Identifiants : champ `id` entier, unique par collection ; prochain id = `max(id) + 1` (ou `1` si liste vide).

### Fichiers de donnees
- `data/livres.json`
- `data/membres.json`
- `data/emprunts.json`

### Exemples de schemas

`livres.json`
```json
[
  {
    "id": 1,
    "titre": "Les Miserables",
    "auteur": "Victor Hugo",
    "annee": 1862,
    "disponible": true
  }
]
```

`membres.json`
```json
[
  {
    "id": 1,
    "nom": "Dupont",
    "prenom": "Alice",
    "email": "alice.dupont@example.com",
    "date_inscription": "2026-03-15"
  }
]
```

`emprunts.json`
```json
[
  {
    "id": 1,
    "id_livre": 1,
    "id_membre": 1,
    "date_emprunt": "2026-04-01",
    "date_retour_prevue": "2026-04-15",
    "date_retour": null
  }
]
```

## 4. Git / collaboration
- Branches principales : `main` (stable), `develop` (integration).
- Une branche par carte : `<type>/<sujet-court>` (ex. `feat/stockage-json`, `docs/conventions-json`).
- Commits : `<type>: <description>` (ex. `feat: stockage JSON`, `docs: valider les conventions`).
- Pull Request vers `develop`, revue par le relecteur assigne sur Trello.
- Ne jamais committer de secrets ni de fichiers temporaires (`__pycache__/`, `.venv/`, `.idea/`, `.vscode/`).

## 5. Definition de validation (J1-04)
- Conventions lues et validees par l'equipe.
- Format JSON (structure, encodage, indentation, regles d'id) confirme.
- Commentaire "Conventions validees" ajoute sur la carte Trello J1-04.
