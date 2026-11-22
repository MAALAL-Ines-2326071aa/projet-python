import pandas as pd
from Author import Author
from Document import Document

# Décorateur Singleton : une seule instance de la classe
def singleton(cls):
    instances = [None]
    def wrapper(*args, **kwargs):
        if instances[0] is None:
            instances[0] = cls(*args, **kwargs)
        return instances[0]
    return wrapper

# Le corpus : tous les documents et tous les auteurs
@singleton
class Corpus:
    # Constructeur : nom, dictionnaires vides, compteurs à 0
    def __init__(self, nom):
        self.nom = nom
        self.authors = {}
        self.id2doc = {}
        self.ndoc = 0
        self.naut = 0

    # Ajoute un document et crée son auteur si besoin
    def add(self, doc):
        id_doc = self.ndoc
        self.id2doc[id_doc] = doc
        if doc.auteur not in self.authors:
            self.authors[doc.auteur] = Author(doc.auteur)
            self.naut += 1
        self.authors[doc.auteur].add(id_doc, doc)
        self.ndoc += 1

    # Affiche les n premiers documents triés par titre
    def afficher_tri_titre(self, n):
        docs = list(self.id2doc.values())
        tries = sorted(docs, key=lambda d: d.titre)
        for doc in tries[:n]:
            print(doc)

    # Affiche les n premiers documents triés par date
    def afficher_tri_date(self, n):
        docs = list(self.id2doc.values())
        tries = sorted(docs, key=lambda d: d.date)
        for doc in tries[:n]:
            print(doc)

    # Enregistre le corpus dans un fichier TSV
    def save(self, fichier):
        titres, auteurs, dates, urls, textes = [], [], [], [], []
        for doc in self.id2doc.values():
            titres.append(doc.titre)
            auteurs.append(doc.auteur)
            dates.append(doc.date)
            urls.append(doc.url)
            textes.append(doc.texte)
        df = pd.DataFrame({"titre": titres, "auteur": auteurs, "date": dates,
                           "url": urls, "texte": textes})
        df.to_csv(fichier, sep="\t", index=False)

    # Charge un corpus depuis un fichier TSV
    def load(self, fichier):
        df = pd.read_csv(fichier, sep="\t")
        for i in range(len(df)):
            doc = Document(df.loc[i, "titre"], df.loc[i, "auteur"], df.loc[i, "date"],
                           df.loc[i, "url"], df.loc[i, "texte"])
            self.add(doc)

    # Affichage développeur : nom, nb de documents, nb d'auteurs
    def __repr__(self):
        return "Corpus " + self.nom + " : " + str(self.ndoc) + " documents, " + str(self.naut) + " auteurs"
