# Projet Python - V2

Projet de programmation Python en M1 Informatique a Lyon 2.
Cette version regroupe les TD3 a TD7.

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

Une assistance par IA a ete utilisee pour le developpement du TD7, les tests, la documentation et les explications des TD4 et TD5.

## TD6 et TD7

- TD6 : Ines (recherche, concordancier, nettoyage et statistiques).
- TD7 : Sarah (moteur de recherche).
- Construction du vocabulaire et des matrices TF et TF-IDF.
- Recherche par mots-cles et classement des documents.
- Tests et validation du moteur de recherche.

## Tests

python -m unittest test_search_engine
