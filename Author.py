# Un auteur et les documents qu'il a écrits
class Author:
    # Constructeur : nom, compteur à 0, production vide
    def __init__(self, name):
        self.name = name
        self.ndoc = 0
        self.production = {}

    # Ajoute un document à la production de l'auteur
    def add(self, id_doc, doc):
        self.production[id_doc] = doc
        self.ndoc += 1

    # Affichage : nom + nombre de documents
    def __str__(self):
        return "Auteur : " + self.name + " (" + str(self.ndoc) + " documents)"
