class Livre:
    def __init__(self, titre, auteurice, annee_publication):
        self.titre = titre
        self.auteurice = auteurice
        self.annee_publication = annee_publication


class Bibliotheque:
    def __init(self, collection: list[Livre]):
        self.collection = collection

    def ajouter(self, livre: Livre):
        self.collection.append(livre)

    def emprunter(self, titre: str)-> Livre | None:
        for i in range(len(self.collection)):
            if self.collection[i].titre == titre:
                return self.collection.pop(i)
        return None
