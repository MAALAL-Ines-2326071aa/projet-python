
import json
import urllib.request
import urllib.parse
import html
import xmltodict
import pandas as pd


theme = "piracy"


# Partie 1 - Hacker News

docs = []
titles = []
authors = []
dates = []
urls = []

parametres = {
    "query": theme,
    "tags": "story",
    "hitsPerPage": 50
}

url = "https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode(parametres)

with urllib.request.urlopen(url) as reponse:
    donnees = json.load(reponse)

articles = donnees["hits"]

for i in articles:
    titles.append(i.get("title") or "")
    authors.append(i.get("author") or "")
    dates.append(i.get("created_at") or "")
    urls.append(i.get("url") or "")

    if i.get("story_text"):
        docs.append(html.unescape(i["story_text"].replace("<p>", " ")).strip())
    else:
        docs.append(html.unescape((i.get("title") or "").replace("<p>", " ")).strip())


# Partie 2 - arXiv

docs2 = []
titles2 = []
authors2 = []
dates2 = []
urls2 = []

parametresArxiv = {
    "search_query": "all:" + theme,
    "start": 0,
    "max_results": 50
}

url2 = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(parametresArxiv)

with urllib.request.urlopen(url2) as reponse:
    data2 = xmltodict.parse(reponse)

articles2 = data2["feed"].get("entry", [])

if isinstance(articles2, dict):
    articles2 = [articles2]

for i in articles2:
    titles2.append(i.get("title") or "")

    noms = []
    auteurs_article = i.get("author", [])

    if isinstance(auteurs_article, list):
        for a in auteurs_article:
            noms.append(a["name"])
    elif isinstance(auteurs_article, dict):
        noms.append(auteurs_article["name"])

    authors2.append(", ".join(noms))
    dates2.append(i.get("published") or "")

    liens = i.get("link", [])
    adresse = ""

    if isinstance(liens, dict):
        liens = [liens]

    for lien in liens:
        if lien.get("@rel") == "alternate":
            adresse = lien.get("@href", "")
            break

    if adresse == "" and len(liens) > 0:
        adresse = liens[0].get("@href", "")

    urls2.append(adresse)

    if i.get("summary"):
        docs2.append(html.unescape(i["summary"].replace("<p>", " ")).strip())
    else:
        docs2.append(html.unescape((i.get("title") or "").replace("<p>", " ")).strip())


# Partie 3 - DataFrame

documents = docs + docs2
titres = titles + titles2
auteurs = authors + authors2
dates_documents = dates + dates2
urls_documents = urls + urls2

hack = ["hackernews"] * len(docs)
arx = ["arxiv"] * len(docs2)
origine = hack + arx

df = pd.DataFrame()

df["titre"] = titres
df["auteur"] = auteurs
df["date"] = dates_documents
df["url"] = urls_documents
df["txt"] = documents
df["origine"] = origine

id = []
i = 0

while i < len(documents):
    id.append(i)
    i = i + 1

df["id"] = id


# Partie 4 - Manipulation des textes

nb_mots = []
nb_phrase = []

for i in df["txt"]:
    nb_mots.append(len(i.split()))

    phrases = i.split(".")
    phrases = [p for p in phrases if p.strip() != ""]
    nb_phrase.append(len(phrases))

df["nb_mots"] = nb_mots
df["nb_phrase"] = nb_phrase

print("Nombre de documents :", len(df))
print("Moyenne des mots :", df["nb_mots"].mean())
print("Moyenne des phrases :", df["nb_phrase"].mean())

print("\nMoyenne des mots par origine :")
print(df.groupby("origine")["nb_mots"].mean())

print("\nMoyenne des phrases par origine :")
print(df.groupby("origine")["nb_phrase"].mean())


# Partie 5 - Filtrage

df = df[df["txt"].str.len() >= 20].copy()
df = df.reset_index(drop=True)
df["id"] = range(len(df))

print("\nDocuments apres filtrage :", len(df))


# Partie 6 - Corpus

corpus = " ".join(df["txt"])

print("Nombre de caracteres du corpus :", len(corpus))


# Partie 7 - Enregistrement

df.to_csv("docs.csv", index=False)
df.to_csv("docs.tsv", sep="\t", index=False)

df_verification = pd.read_csv("docs.tsv", sep="\t")

print("\nDocuments enregistres :", len(df_verification))

print("\nDocuments par origine :")
print(df["origine"].value_counts())

print("\nValeurs manquantes :")
print(df.isnull().sum())

print("\nApercu du DataFrame :")
print(df.head())
