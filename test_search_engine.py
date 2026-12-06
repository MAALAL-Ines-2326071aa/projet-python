import unittest
import numpy as np
from Corpus import Corpus
from Document import Document
from SearchEngine import SearchEngine


class TestSearchEngine(unittest.TestCase):
    def test_recherche(self):
        corpus = Corpus("Test")
        corpus.add(Document("A", "Auteur", "2026", "", "piracy piracy internet"))
        corpus.add(Document("B", "Auteur", "2026", "", "internet software"))
        moteur = SearchEngine(corpus)
        self.assertEqual(list(moteur.vocab), ["internet", "piracy", "software"])
        self.assertEqual(moteur.mat_TF.shape, (2, 3))
        np.testing.assert_array_equal(moteur.mat_TF.toarray(), [[1, 2, 0], [1, 0, 1]])
        self.assertEqual(moteur.vocab["piracy"]["occurrences"], 2)
        self.assertEqual(moteur.vocab["internet"]["documents"], 2)
        self.assertAlmostEqual(moteur.mat_TFxIDF[0, 1], 2 * np.log(2))
        self.assertEqual(moteur.search("PIRACY", 1).iloc[0]["titre"], "A")
        self.assertTrue(moteur.search("inconnu", 5).empty)
        self.assertTrue(moteur.search("", 5).empty)
        self.assertTrue(moteur.search("piracy", 0).empty)


if __name__ == "__main__":
    unittest.main()
