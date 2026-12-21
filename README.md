# Projet Python - V3(en cours)

Projet de programmation Python en M1 Informatique a Lyon 2.
Cette version regroupe les TD3 a TD8 (V3 en cours).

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

Une assistance legere  par IA a ete utilisee pour le developpement du TD7, les tests, la documentation et les explications des TD4 et TD5.

## TD6 et TD7

- TD6 : Ines (recherche, concordancier, nettoyage et statistiques).
- TD7 : Sarah (moteur de recherche).
- Construction du vocabulaire et des matrices TF et TF-IDF.
- Recherche par mots-cles et classement des documents.
- Tests et validation du moteur de recherche.

## Tests

python -m unittest test_search_engine


## TD8 - Interface Jupyter

- TD8.ipynb : chargement des discours US, recherche et interface.
- discours_US.csv : donnees du TD8 (separateur tabulation).
- docs.tsv : corpus Piracy, utilisable avec la meme interface.
- Le moteur TF-IDF affiche maintenant sa progression avec tqdm.
- Le comptage des occurrences et la concatenation du corpus ont ete optimises pour les discours longs.

Dans le dossier du projet :

```bash
python -m pip install -r requirements.txt
python -m jupyterlab
```

Ouvrir TD8.ipynb. Redemarrer le noyau puis executer toutes les cellules.
Le notebook utilise par defaut les discours US. Pour utiliser le corpus
Piracy, changer la variable jeu de donnees : `jeu = "piracy"` dans la
premiere cellule de code, puis redemarrer le noyau et tout executer.
Le redemarrage est necessaire car Corpus est un Singleton.

Saisir une requete, choisir le nombre de resultats et eventuellement un
auteur, puis cliquer sur Rechercher.


### Verification

Le test unitaire du TD7 reste valide. Les cellules du TD8 et le bouton de
recherche ont ete testes avec les deux corpus : 32 942 phrases pour les
discours US et 100 articles pour Piracy. Le rendu graphique dans le
navigateur reste a verifier sur le poste de travail avec Python 3.10.
