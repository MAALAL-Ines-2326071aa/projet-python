import pandas as pd
from Document import DocumentGenerator
from Corpus import Corpus, supprimer_balises
from SearchEngine import SearchEngine

df = pd.read_csv("docs.tsv", sep="\t")

corpus = Corpus("Mon corpus")
for i in range(len(df)):
    titre = df.loc[i, "titre"]
    date = df.loc[i, "date"]
    url = df.loc[i, "url"]
    texte = df.loc[i, "txt"]
    auteur = df.loc[i, "auteur"].split(", ")[0]

    origine = df.loc[i, "origine"]
    coauteurs = df.loc[i, "auteur"].split(", ")[1:]
    doc = DocumentGenerator.factory(origine, titre, auteur, date, url, texte,
                                    nb_commentaires=0, coauteurs=coauteurs)
    corpus.add(doc)

print(repr(corpus))

# TD5 3.2 : liste des articles avec leur source
for doc in corpus.id2doc.values():
    print(doc.getType(), ":", doc)

# 3.2 : affichages triés
corpus.afficher_tri_titre(5)
corpus.afficher_tri_date(5)

# 2.4 : statistiques d'un auteur
nom = input("Nom de l'auteur : ")
if nom in corpus.authors:
    a = corpus.authors[nom]
    total = 0
    for doc in a.production.values():
        total = total + len(doc.texte)
    print("Nombre de documents :", a.ndoc)
    print("Taille moyenne :", total / a.ndoc, "caractères")
else:
    print("Auteur inconnu")

# 3.4 : sauvegarde
corpus.save("corpus.csv")

# TD6 1.1 : recherche d'un mot-clé
print(corpus.search("piracy"))

# TD6 1.2 : concordancier
print(corpus.concorde("piracy", 20))

# TD6 2.1 : test de supprimer_balises sur un texte avec un lien
print(supprimer_balises('Voir <a href="https://exemple.com" rel="nofollow">ce site</a> pour <i>plus</i>'))

# TD6 partie 2 : statistiques
corpus.stats(10)

# TD5 4.1 : test du Singleton
corpus2 = Corpus("Autre corpus")
print(corpus is corpus2)
print(repr(corpus2))
# TD7 : moteur de recherche
moteur = SearchEngine(corpus)
print("\nMoteur de recherche")
mots_cles = input("Entrez les mots-cles : ")
try:
    n = int(input("Nombre de resultats : "))
    print(moteur.search(mots_cles, n).to_string(index=False))
except ValueError:
    print("Le nombre de resultats doit etre un entier.")
