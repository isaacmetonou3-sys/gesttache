import json

fichier = "Taches.json"

class Tache :
    def __init__(self, Tache):
        self.Tache = Tache

    def __str__(self):
        return self.Tache