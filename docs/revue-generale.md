# Revue générale du code - GestBiblio

- **Date** : 27/12/2026
- **Autrice** : Aimée Damba (carte J4-01, qualité du jalon 4)
- **Relecteur** : Anicet
- **Périmètre** : branche `develop` au commit `1e0e177` (fusion de la PR #12), avant fusion des PR en attente.
- **Méthode** : lecture de tous les fichiers versionnés (`main.py`, `stockage.py`, `livres.py`, `emprunts.py`, contrôleurs, vues, tests et docs), exécution de `python -m unittest discover tests`, vérification des conventions de `docs/conventions.md` et contrôle des dépendances entre modules.

## 1. Synthèse

Le socle est sain : `stockage.py`, `livres.py` et `emprunts.py` respectent les formats JSON et les règles métier, les erreurs sont des `ValueError` rédigées en français, et les tests isolent bien les données dans un dossier temporaire.

La livraison complète dépend toutefois de travaux encore ouverts : `membres.py` et `stats.py` ne sont pas encore sur `develop`, le menu principal n'appelle aucun module, et la documentation d'utilisation reste à compléter.

Résultat de la commande unique de tests sur ce périmètre : **14 tests, OK** (`tests/test_stockage.py` et `tests/test_livres.py`).

## 2. Points conformes

| Sujet | Constat |
| --- | --- |
| Stockage | `stockage.charger()` gère fichier absent, vide et JSON invalide (`ValueError` en français) ; `sauvegarder()` écrit en UTF-8 avec `indent=2` et `ensure_ascii=False` ; `prochain_id()` suit la règle du plus grand id + 1. |
| Livres | Validation des champs et de l'année, doublons titre/auteur refusés, `modifier_livre()` limite les champs autorisés, `lister_livres_disponibles()` filtre sur `disponible`. |
| Emprunts | `emprunter_livre()` vérifie livre, membre, disponibilité et absence d'emprunt actif, puis calcule la date de retour prévue à +14 jours. `rendre_livre()` refuse une date antérieure à l'emprunt. Les listes en cours, en retard et `detailler_emprunts()` sont cohérentes, avec un retard borné à 0. |
| MVC | Pour le module Livres, le modèle n'affiche rien, la vue ne touche pas aux données et le contrôleur ne contient pas de règle métier. |
| Tests | Les tests remplacent `stockage.DOSSIER_DATA` par un dossier temporaire et le restaurent dans `tearDown()`. La commande unique est documentée dans le README. |
| Conventions | Noms en `snake_case`, docstrings présentes, messages d'erreur en français, `.gitignore` couvre `__pycache__/`, `.venv/`, `.idea/` et `.vscode/`. |

## 3. Écarts et risques

| Priorité | Constat | Emplacement | Suite proposée |
| --- | --- | --- | --- |
| Bloquant | Les choix 1 à 4 du menu affichent « Module pas encore disponible. » ; aucun contrôleur n'est appelé. | `main.py` | Carte J3-09 (Aimée) : appeler `controleur_livres.menu()`, puis les contrôleurs Membres, Emprunts et Statistiques. |
| Bloquant | Les contrôleurs et vues des modules Membres, Emprunts et Statistiques n'existent pas encore. | racine du dépôt | Carte J3-09 : ajouter `controleur_membres.py`, `vue_membres.py`, `controleur_emprunts.py`, `vue_emprunts.py`, `controleur_stats.py`, `vue_stats.py`. |
| Bloquant | `membres.py` n'est pas fusionné sur `develop` (branche `feat/membres-inscription`). `emprunts.py` utilise un repli `try/except ImportError` pour trouver un membre. | `emprunts.py` | Cartes J2-05 à J2-07 : ouvrir, relire et fusionner la PR Membres. Supprimer ensuite le repli dans `emprunts.py` et `stats.py`. |
| Bloquant | `stats.py` n'est pas encore fusionné sur `develop`. | PR #19 à #21 | Fusionner les PR #19, #20 puis #21 après relecture de Franck. |
| Important | Les tests du module Statistiques ne sont pas encore écrits. | `tests/test_stats.py` | Carte J3-08 (Franck) : classements, égalités, absence de données et taux. |
| Important | `main` est restée à l'état initial (`a5e8062`) et ne contient ni les modules ni les tests. | branche `main` | Fusionner `develop` vers `main` après les PR en cours, puis publier la release v1.0.0 (J4-06). |
| Moyen | `vue.demander_entier()` laisse remonter le message anglais de `int()` pour une saisie non numérique. | `vue.py` | Corriger dans J3-09 (ou J4-02) avec un message français, par exemple « Veuillez saisir un nombre entier valide. ». |
| Moyen | Le README ne présente ni prérequis, ni installation, ni utilisation, ni architecture détaillée. | `README.md` | Carte J4-04 (Anicet) en cours. |
| Faible | Quelques fonctions ne sont pas séparées par deux lignes vides (`prochain_id()` dans `stockage.py`, `rechercher_livres()` et `lister_livres()` dans `livres.py`). | `stockage.py`, `livres.py` | Corriger le formatage lors d'une PR de finition (PEP 8). |
| Faible | Le texte des conventions cite les types de branches `feature`, `fix`, `docs`, `test`, alors que les exemples et les branches réelles utilisent `feat/`. | `docs/conventions.md` | Harmoniser la documentation (sans urgence fonctionnelle). |

## 4. Dépendances entre modules

- `stockage.py` ne dépend d'aucun autre module.
- `livres.py` dépend uniquement de `stockage`.
- `emprunts.py` dépend de `stockage`, `livres` et, quand elle sera fusionnée, de `membres`.
- `stats.py` (PR #19 à #21) dépend de `emprunts`, `livres` et `membres`, avec un repli temporaire sur `stockage` pour les membres.
- Les contrôleurs dépendent du modèle de leur module et des vues ; `main.py` doit dépendre uniquement des contrôleurs.
- Aucun cycle de dépendance n'a été relevé.

## 5. Conclusion

Le code existant est lisible et cohérent avec les conventions. La priorité est de fusionner les briques Membres, Statistiques et tests, puis de réaliser l'intégration complète du menu (J3-09) et de mettre à jour cette revue après intégration. Les points « Bloquant » et « Important » doivent être levés avant la fusion de `develop` vers `main` et la release v1.0.0.

## 6. Vérification anticipée des branches en attente

En prévisualisation locale, les branches `feat/membres-inscription`, `test/membres`, `test/emprunts` et `feat/stats-taux-occupation` ont été fusionnées ensemble pour tester l'intégration avant leur fusion sur `develop`.

- **Bonne nouvelle** : sur 51 tests exécutés, 49 passent ; les 2 échecs correspondent au même cas limite d'inscription.
- **Bug détecté dans `membres.py`** : `_verifier_email()` accepte `"@example.com"` car il vérifie seulement la présence de `@` et d'un point après le dernier `@`, sans contrôler que la partie locale est non vide. Le test `test_inscrire_email_invalide_refuse` de `tests/test_membres.py` le refuse à juste titre.
- **Correction proposée (J2-05 / J2-08, à reporter dans J4-02)** : exiger une partie locale non vide, un seul `@` et un domaine non vide contenant un point, par exemple :
  `partie_locale, separateur, domaine = email.partition("@")` puis refuser si `not partie_locale` ou `email.count("@") != 1` ou `"." not in domaine` ou `domaine.startswith(".")` ou `domaine.endswith(".")`.
- Une fois ce correctif appliqué dans `feat/membres-inscription`, les tests de `test/membres` et l'intégration pourront être validés.
