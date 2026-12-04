# Application Python de gestion des tâches

## Présentation

Cette application en console permet de gérer une liste de tâches quotidiennes. Elle est développée en Python et utilise une liste de dictionnaires pour stocker les tâches pendant l'exécution du programme.

Les tâches ne sont pas sauvegardées après la fermeture de l'application.

## Fonctionnalités

1. **Ajouter une tâche** : ajouter une nouvelle tâche avec un titre.
2. **Afficher les tâches** : afficher toutes les tâches avec leur numéro et leur statut.
3. **Rechercher une tâche** : rechercher une tâche à partir d'un mot-clé.
4. **Modifier une tâche** : changer le titre d'une tâche existante.
5. **Supprimer une tâche** : supprimer une tâche après confirmation.
6. **Terminer une tâche** : marquer une tâche comme terminée.
7. **Afficher le statut** : distinguer les tâches « À faire » et « Terminée ».

## Structure du projet

- `main.py` : code source principal de l'application.
- `README.md` : documentation du projet.
- `.gitignore` : fichiers et dossiers ignorés par Git.

## Installation et exécution

### Prérequis
- Python installé.
- Git pour la gestion des versions.
- Visual Studio Code (recommandé).

### Lancement

1. Ouvrir le dossier du projet dans Visual Studio Code.
2. Ouvrir le terminal.
3. Exécuter la commande :

```bash
python main.py
```

## Gestion du projet avec Git et GitHub

Le projet utilise Git pour suivre les modifications et GitHub pour publier le code.

- Dépôt distant : [Gestion-Taches-Python](https://github.com/wadiii3/Gestion-Taches-Python)
- Branche principale : `main`
- Branche des fonctionnalités de la partie 2 : `partie2-fonctionnalites`

## Étapes réalisées

### Partie 1
- Création du programme et du menu principal.
- Ajout, affichage et recherche des tâches.
- Publication du projet sur GitHub.

### Partie 2
- Ajout de la modification des tâches.
- Ajout de la suppression avec confirmation.
- Ajout de la fonctionnalité permettant de terminer une tâche.
- Affichage du statut des tâches.
- Création d'une branche dédiée.
- Commit et publication des modifications.
- Création d'une Pull Request.

## Limites du projet

Les tâches sont stockées uniquement en mémoire. Elles disparaissent lorsque le programme est fermé. L'application ne possède pas encore de base de données ni d'interface graphique.