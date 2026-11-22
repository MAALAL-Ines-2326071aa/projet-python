# Classe mère : un document du corpus
class Document:
    # Type par défaut (attribut de classe)
    type = "document"

    # Constructeur : range les 5 informations du document
    def __init__(self, titre, auteur, date, url, texte):
        self.titre = titre
        self.auteur = auteur
        self.date = date
        self.url = url
        self.texte = texte

    # Affiche toutes les informations du document
    def afficher(self):
        print("Titre :", self.titre)
        print("Auteur :", self.auteur)
        print("Date :", self.date)
        print("URL :", self.url)
        print("Texte :", self.texte)

    # Renvoie le type du document
    def getType(self):
        return self.type

    # Affichage simple : le titre
    def __str__(self):
        return self.titre


# Classe fille : un document venant de Hacker News
class HackerNewsDocument(Document):
    type = "hackernews"

    # Constructeur : celui de Document + le nombre de commentaires
    def __init__(self, titre, auteur, date, url, texte, nb_commentaires):
        super().__init__(titre, auteur, date, url, texte)
        self.nb_commentaires = nb_commentaires

    # Renvoie le nombre de commentaires
    def getNbCommentaires(self):
        return self.nb_commentaires

    # Modifie le nombre de commentaires
    def setNbCommentaires(self, nb_commentaires):
        self.nb_commentaires = nb_commentaires

    # Renvoie le type du document
    def getType(self):
        return self.type

    # Affichage : titre + nombre de commentaires
    def __str__(self):
        return self.titre + " - " + str(self.nb_commentaires) + " commentaires"


# Classe fille : un document venant d'Arxiv
class ArxivDocument(Document):
    type = "arxiv"

    # Constructeur : celui de Document + la liste des co-auteurs
    def __init__(self, titre, auteur, date, url, texte, coauteurs):
        super().__init__(titre, auteur, date, url, texte)
        self.coauteurs = coauteurs

    # Renvoie la liste des co-auteurs
    def getcoauteurs(self):
        return self.coauteurs

    # Modifie la liste des co-auteurs
    def setcoauteurs(self, coauteurs):
        self.coauteurs = coauteurs

    # Renvoie le type du document
    def getType(self):
        return self.type

    # Affichage : titre + co-auteurs séparés par des virgules
    def __str__(self):
        coaut = ""
        for i in range(len(self.coauteurs)):
            coaut = coaut + self.coauteurs[i]
            if i < len(self.coauteurs) - 1:
                coaut = coaut + ","
        return self.titre + " - " + coaut


# Usine à documents (patron factory)
class DocumentGenerator:
    # Crée le bon type de document selon type_doc
    @staticmethod
    def factory(type_doc, titre, auteur, date, url, texte, **kwargs):
        if type_doc == "hackernews":
            return HackerNewsDocument(titre, auteur, date, url, texte, kwargs["nb_commentaires"])
        elif type_doc == "arxiv":
            return ArxivDocument(titre, auteur, date, url, texte, kwargs["coauteurs"])
        else:
            raise ValueError("Type de document inconnu")
