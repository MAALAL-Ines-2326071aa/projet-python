import pandas as pd
from Author import Author
from Document import Document
import re

# TD6 : motifs préparés une seule fois avec re.compile (vidéo du 26 novembre)
motif_balises = re.compile(r"<[^>]+>")
motif_chiffres = re.compile(r"\d")
motif_ponctuation = re.compile(r"[.,;:!?'\"()\-’“”/$%&+\[\]={}–>]")

# Décorateur Singleton : une seule instance de la classe
def singleton(cls):
    instances = [None]
    def wrapper(*args, **kwargs):
        if instances[0] is None:
            instances[0] = cls(*args, **kwargs)
        return instances[0]
    return wrapper

# TD6 2.1 : remplace toutes les balises HTML par des espaces
def supprimer_balises(texte):
    return motif_balises.sub(" ", texte)

# TD6 2.2 : chaîne de traitements pour nettoyer un texte
def nettoyer_texte(texte):
    texte = supprimer_balises(texte)
    texte = texte.lower()
    texte = texte.replace("\n", " ")
    texte = motif_chiffres.sub(" ", texte)
    texte = motif_ponctuation.sub(" ", texte)
    return texte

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
        self.texte_complet = ""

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

    # TD6 1.1 : renvoie les passages qui contiennent le mot-clé
    def search(self, mot):
        # on construit la grande chaîne une seule fois, au premier appel
        if self.texte_complet == "":
            for doc in self.id2doc.values():
                self.texte_complet = self.texte_complet + str(doc.texte) + " "
        passages = re.findall(r".{0,30}" + mot + r".{0,30}", self.texte_complet)
        return passages

    # TD6 1.2 : concordancier (contexte gauche, motif, contexte droit)
    def concorde(self, mot, taille):
        # même construction que dans search
        if self.texte_complet == "":
            for doc in self.id2doc.values():
                self.texte_complet = self.texte_complet + str(doc.texte) + " "
        passages = re.findall(r".{0," + str(taille) + "}" + mot + r".{0," + str(taille) + "}", self.texte_complet)
        gauches, motifs, droites = [], [], []
        for passage in passages:
            morceaux = passage.split(mot)
            gauches.append("..." + morceaux[0])
            motifs.append(mot)
            droites.append(morceaux[1] + "...")
        df = pd.DataFrame({"contexte gauche": gauches, "motif trouvé": motifs,
                           "contexte droit": droites})
        return df

    # TD6 2.3 : construit le vocabulaire du corpus (mot -> numéro)
    def construire_vocabulaire(self):
        mots = set()
        for doc in self.id2doc.values():
            texte = nettoyer_texte(str(doc.texte))
            mots.update(texte.split())
        vocab = {}
        i = 0
        for mot in mots:
            vocab[mot] = i
            i = i + 1
        return vocab

    # TD6 2.4 et 2.5 : occurrences et nombre de documents de chaque mot, en un seul parcours
    def construire_freq(self):
        compteur = {}
        nb_docs = {}
        for doc in self.id2doc.values():
            texte = nettoyer_texte(str(doc.texte))
            # 2.4 : chaque apparition du mot compte
            for mot in texte.split():
                if mot not in compteur:
                    compteur[mot] = 1
                else:
                    compteur[mot] = compteur[mot] + 1
            # 2.5 : le set enlève les doublons, donc 1 seule fois par document
            for mot in set(texte.split()):
                if mot not in nb_docs:
                    nb_docs[mot] = 1
                else:
                    nb_docs[mot] = nb_docs[mot] + 1
        mots, occurrences, documents = [], [], []
        for mot in compteur:
            mots.append(mot)
            occurrences.append(compteur[mot])
            documents.append(nb_docs[mot])
        freq = pd.DataFrame({"mot": mots, "occurrences": occurrences, "documents": documents})
        return freq

    # TD6 partie 2 : affiche le nombre de mots différents et les n plus fréquents
    def stats(self, n):
        freq = self.construire_freq()
        print("Nombre de mots différents :", len(freq))
        print("Les", n, "mots les plus fréquents :")
        print(freq.sort_values("occurrences", ascending=False).head(n))

    # Affichage développeur : nom, nb de documents, nb d'auteurs
    def __repr__(self):
        return "Corpus " + self.nom + " : " + str(self.ndoc) + " documents, " + str(self.naut) + " auteurs"