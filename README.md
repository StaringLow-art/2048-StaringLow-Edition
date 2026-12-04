# 2048 - StaringLow Edition
![logo](sources/media/images/full_size_logo.png)

## Description du projet
Projet de développement concernant la recréation du jeu 2048, réalisé dans le cadre de ma formation au Centre Professionnel du Nord vaudois à Sainte-Croix, remastered avec mes connaissances d'aujourd'hui.

## Niveau de connaissance avant projet

| Type | Connaissances |
|---|---|
| `Python` | Légère |
| Notion de `développement` | Légère |

## Outil nécessaire
| Outil | Description |
|---|---|
| `Python` | `Python 3.x` (Tkinter est inclus de base). Pas nécessaire avec la version `.exe`. |
| Logiciel de `code` | `VS Code`, `PyCharm` ou `Autre`. |

## Lancer le jeu

### Option 1 : Version `.exe` (Windows, sans Python)

| Étape | Action |
|---|---|
| 1. Télécharger | Récupérer `2048-StaringLow-Edition.exe` dans la dernière [Release](https://github.com/StaringLow-art/2048-StaringLow-Edition/releases/latest). |
| 2. Lancer | Double-cliquer sur le fichier. Le meilleur score est sauvegardé dans `best_score.txt`, à côté du `.exe`. |

⚠️ Windows peut afficher un avertissement SmartScreen : cliquer sur `Informations complémentaires` puis `Exécuter quand même`.

### Option 2 : Avec Python

| Étape | Commande / Action |
|---|---|
| 1. Récupérer le projet | `git clone https://github.com/StaringLow-art/2048-StaringLow-Edition.git` |
| 2. Aller dans le dossier | `cd 2048-StaringLow-Edition` |
| 3. Lancer le jeu | `python main.py` |

## Comment jouer

| Touche | Action |
|---|---|
| `←` ou `A` | Déplacer les tuiles vers la gauche |
| `→` ou `D` | Déplacer les tuiles vers la droite |
| `↑` ou `W` | Déplacer les tuiles vers le haut |
| `↓` ou `S` | Déplacer les tuiles vers le bas |
| `Restart` | Recommencer une nouvelle partie |

Le but est de fusionner les tuiles identiques jusqu'à atteindre **2048**. Une fois gagné, le bouton `Continue` permet de continuer la partie. Le meilleur score est sauvegardé automatiquement à la fin de chaque partie.

## Contenu du dossier

| Élément | Rôle |
|---|---|
| `sources/` | Dossier contenant les sources liées au code (media/images/ et media/icons/). |
| `LICENSE` | Licence MIT du projet (conditions de réutilisation du code). |
| `.gitignore` | Contient tous les éléments à ne pas inclure dans le repository GitHub. |
| `main.py` | Contient le code complet du jeu. |
| `README.md` | Ce que vous lisez actuellement. |

## Avancement du projet
✅ Version **1.0.0** : version finie et stable du jeu.

## Améliorations futures

| Tâche | Statut |
|---|---|
| Animation lors du déplacement et de la fusion des tuiles | ⬜ À faire |
| Bouton « Annuler le dernier coup » | ⬜ À faire |
| Raccourci clavier `R` pour Restart | ⬜ À faire |
