# Gestionnaire de Tournois d'Échecs (Offline)

Ce projet est une application console en Python pour gérer des tournois d'échecs selon le système suisse, entièrement hors ligne, avec une architecture **Modèle-Vue-Contrôleur (MVC)**. Il permet la gestion des tournois, des joueurs, des matchs et des rapports de manière simple et maintenable.

---

## Table des matières

- [Prérequis](#prérequis)
- [Installation et environnement virtuel](#installation-et-environnement-virtuel)
- [Architecture MVC](#architecture-mvc)
- [Exécution du programme](#exécution-du-programme)
- [Gestion des tournois et joueurs](#gestion-des-tournois-et-joueurs)
- [Système suisse et génération des paires](#système-suisse-et-génération-des-paires)
- [Rapports](#rapports)
- [Analyse du code avec Flake8](#analyse-du-code-avec-flake8)
- [Sauvegarde et chargement des données](#sauvegarde-et-chargement-des-données)

---

## Prérequis

- Python 3.8 ou supérieur
- `pip` pour installer les dépendances

---

## Installation et environnement virtuel


1. Créer un environnement virtuel :

python -m venv venv


2. Activer l'environnement virtuel :

Windows :

venv\Scripts\activate


---

## Architecture MVC

Le projet suit le modèle MVC pour assurer un code propre et maintenable :

Models : Contient la logique métier et les classes (Tournoi, Joueur, Match, Round)

Views : Gestion de l'affichage et des menus pour l'utilisateur

Controllers : Coordonne les interactions entre les modèles et les vues

Exemple de structure de projet :

project/
│
├── controllers/
├── models/
├── views/
├── main.py
├── requirements.txt
└── README.md

---

##Exécution du programme

Une fois l'environnement virtuel activé et les dépendances installées :

python main.py


## Gestion des tournois et joueurs

1. Tournoi

Chaque tournoi contient :

Nom, lieu, date

Nombre de tours (par défaut 4)

Liste des rounds et des joueurs

Contrôle du temps (bullet, blitz, rapide)

Description

---

2. Joueur

Chaque joueur contient :

Nom et prénom

Date de naissance

Sexe

Classement (chiffre positif)

---

3. Round et Match

Chaque round contient une liste de matchs, nom, date et heures de début et fin

Chaque match : paire de joueurs + score (1/0 ou 0.5 pour match nul)

Les scores sont saisis manuellement après chaque round


## Système suisse et génération des paires

Règles de génération des paires :

Premier tour : trier les joueurs par classement, diviser en moitié haute/basse et jumeler (1-5, 2-6, etc.)

Tours suivants : trier par points, puis par classement en cas d’égalité

Jumeler les joueurs 1-2, 3-4, etc. en évitant les répétitions

Répéter jusqu’à la fin du tournoi

Couleurs : le tirage au sort définit qui joue en blanc ou noir

## Rapports

L’application peut générer les rapports suivants :

Liste de tous les joueurs :

Par ordre alphabétique

Par classement

Liste des joueurs d’un tournoi :

Par ordre alphabétique

Par classement

Liste de tous les tournois

Liste des rounds d’un tournoi

Liste de tous les matchs d’un tournoi


##  Analyse du code avec Flake8

1. Installer Flake8 et flake8-html :

pip install flake8 flake8-html


2. Vérifier le code :

flake8 . --max-line-length=119


3. Générer un rapport HTML :

flake8 . --max-line-length=119 --format=html --htmldir=flake8_rapport


Le rapport sera créé dans le dossier flake8_rapport et ne doit afficher aucune erreur.


##  Sauvegarde et chargement des données

Le programme permet de sauvegarder et de charger l’état des tournois et des joueurs pour continuer ultérieurement. Les données sont stockées localement (JSON ou Pickle selon l’implémentation).
