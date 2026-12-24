# GestBiblio
#Application de gestion de bibliothèque développée en Python dans le cadre d'un projet collaboratif utilisant Git et GitHub.


. Présentation générale
GestBiblio est une application développée en Python pour faciliter la gestion quotidienne d'une bibliothèque.
Elle a pour objectif de regrouper, dans un même outil, les principales opérations liées à la gestion des livres, des membres et des emprunts. Elle doit permettre de retrouver rapidement les informations, de suivre les mouvements des livres et de mieux organiser les activités de la bibliothèque.
L'application fonctionnera en ligne de commande et utilisera des fichiers JSON pour conserver les données.
2. Objectifs du projet
Le projet poursuit quatre objectifs principaux :
Simplifier la gestion des livres : enregistrer les ouvrages, mettre à jour leurs informations, les rechercher et suivre leur disponibilité.
Assurer le suivi des membres : enregistrer les adhérents, gérer leurs informations et suivre leur inscription à la bibliothèque.
Maîtriser les emprunts : enregistrer les emprunts et les retours, connaître les livres actuellement empruntés et repérer les retards.
Faciliter le suivi de l'activité : produire des statistiques permettant de mieux connaître l'utilisation des ressources de la bibliothèque.
3. Fonctionnalités prévues
L'application sera organisée autour de quatre domaines complémentaires :
Gestion des livres
Ajouter un livre.
Modifier ou supprimer ses informations.
Afficher la liste des livres.
Rechercher un ouvrage.
Consulter sa disponibilité.
Gestion des membres
Inscrire un nouveau membre.
Modifier ses informations.
Désinscrire un membre.
Afficher la liste des membres.
Gestion des emprunts
Enregistrer un emprunt.
Enregistrer le retour d'un livre.
Consulter les emprunts en cours.
Identifier les emprunts en retard.
Gestion des statistiques
Identifier les livres les plus empruntés.
Repérer les membres les plus actifs.
Calculer le taux d'occupation des livres.
4. Organisation technique
Le code sera réparti en plusieurs modules afin de séparer les différentes responsabilités et de faciliter la compréhension, les tests et la maintenance de l'application.
livres.py : gestion des ouvrages.
membres.py : gestion des adhérents.
emprunts.py : suivi des emprunts et des retours.
stats.py : calcul et affichage des statistiques.
stockage.py : lecture et enregistrement des données.
main.py : point d'entrée et menu principal de l'application.
Les données seront conservées au format JSON afin de permettre leur enregistrement et leur réutilisation lors des prochaines exécutions.
5. Technologies et outils
Python : développement de l'application.
JSON : conservation des données.
Git : suivi des modifications du code.
GitHub : hébergement du projet et collaboration entre les membres.
Trello : répartition, organisation et suivi des tâches.
6. Organisation du travail en équipe
Le projet est réalisé collectivement. Chaque membre contribue au développement selon les responsabilités qui lui sont confiées.
Pour assurer un travail cohérent, l'équipe s'appuie sur des règles communes :
Définir ensemble les conventions de programmation avant le développement des modules.
Répartir les tâches et suivre leur avancement sur Trello.
Utiliser des branches distinctes pour développer les fonctionnalités.
Enregistrer les modifications à l'aide de commits clairs.
Proposer les modifications par des Pull Requests.
Faire examiner le code par un autre membre avant son intégration dans main.
Tester les fonctionnalités et vérifier leur compatibilité avec les autres modules.
Cette organisation vise à limiter les erreurs, faciliter l'intégration du code et garantir une contribution effective de chaque membre.
7. État d'avancement
GestBiblio est actuellement en cours de développement. Les différents modules et fonctionnalités seront réalisés progressivement, testés, puis intégrés au projet commun.
Objectif final : obtenir une application simple à utiliser, fiable dans son fonctionnement et organisée de manière à faciliter son évolution.
