# Projet Python - V1

Projet de programmation Python en M1 Informatique a Lyon 2.
Cette version regroupe les TD3, TD4 et TD5.

Binome : Ines Maalal - Sarah Ghouar

## Repartition
- TD3 : Sarah (td3.py)
- TD4 : Ines (Document, Author, Corpus)
- TD5 : Sarah (HackerNewsDocument, ArxivDocument), Ines (type, Singleton, Factory)

## Description

Le programme recupere des documents depuis Hacker News et arXiv sur le theme de la piraterie. Il permet de les stocker dans un corpus, de les afficher et de les trier.

## Fichiers

- td3.py : recuperation des donnees
- Document.py : classes des documents et Factory
- Author.py : gestion des auteurs
- Corpus.py : gestion du corpus et Singleton
- main.py : programme principal
- docs.tsv : donnees utilisees
- requirements.txt : bibliotheques necessaires

## Installation

Python 3.10 est demande pour le projet.

```bash
pip install -r requirements.txt
```

## Execution

```bash
python main.py
```

Le programme charge les donnees, affiche les documents, les trie par titre et par date, puis permet de consulter les statistiques d'un auteur.

## TD5

- HackerNewsDocument : document avec un nombre de commentaires
- ArxivDocument : document avec une liste de coauteurs
- Factory : creation des documents selon leur origine
- Singleton : une seule instance du corpus

## Remarque

Le nombre de commentaires est actuellement fixe a 0 dans main.py.

Le Singleton et la Factory reprennent les exemples du cours.

Aide utilisee : ChatGPT pour la relecture et la documentation du projet. Claude a ete utilise pendant les TD4 et TD5 pour expliquer certaines fonctions vues en cours et expliquer des erreurs.
