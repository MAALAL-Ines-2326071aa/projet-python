import pandas as pd
import numpy as np
from scipy.sparse import csr_matrix
from tqdm.auto import tqdm
from Corpus import nettoyer_texte


class SearchEngine:
    def __init__(self, corpus):
        self.corpus = corpus
        self.docs = list(corpus.id2doc.values())
        self.vocab = self.construire_vocabulaire()
        self.mat_TF = self.construire_TF()
        self.calculer_occurrences()
        self.mat_TFxIDF = self.construire_TFIDF()

    # 1.1 : vocabulaire trie
    def construire_vocabulaire(self):
        vocab = {}
        for i, mot in enumerate(sorted(self.corpus.construire_vocabulaire())):
            vocab[mot] = {"id": i, "occurrences": 0, "documents": 0}
        return vocab

    # 1.2 : matrice TF
    def construire_TF(self):
        lignes, colonnes, valeurs = [], [], []
        for i, doc in enumerate(tqdm(self.docs, desc="Construction TF")):
            for mot in nettoyer_texte(str(doc.texte)).split():
                lignes.append(i)
                colonnes.append(self.vocab[mot]["id"])
                valeurs.append(1)
        return csr_matrix((valeurs, (lignes, colonnes)),
                          shape=(len(self.docs), len(self.vocab)))

    # 1.3 : occurrences et nombre de documents
    def calculer_occurrences(self):
        occurrences = np.asarray(self.mat_TF.sum(axis=0)).ravel()
        documents = self.mat_TF.getnnz(axis=0)
        for mot in self.vocab:
            j = self.vocab[mot]["id"]
            self.vocab[mot]["occurrences"] = int(occurrences[j])
            self.vocab[mot]["documents"] = int(documents[j])

    # 1.4 : matrice TF-IDF
    def construire_TFIDF(self):
        idf = np.zeros(len(self.vocab))
        for mot in self.vocab:
            info = self.vocab[mot]
            idf[info["id"]] = np.log(len(self.docs) / info["documents"])
        return self.mat_TF.multiply(idf).tocsr()

    # Parties 2 et 3 : recherche par produit scalaire
    def search(self, mots_cles, n):
        requete = np.zeros(len(self.vocab))
        for mot in nettoyer_texte(mots_cles).split():
            if mot in self.vocab:
                requete[self.vocab[mot]["id"]] += 1
        scores = self.mat_TFxIDF.dot(requete)
        resultats = []
        for i, doc in enumerate(self.docs):
            if scores[i] > 0:
                resultats.append({"titre": doc.titre, "auteur": doc.auteur,
                                  "url": doc.url, "score": scores[i]})
        df = pd.DataFrame(resultats, columns=["titre", "auteur", "url", "score"])
        return df.sort_values("score", ascending=False).head(max(0, n))
