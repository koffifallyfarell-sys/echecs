class Tournoi:
    def __init__(self, nom, lieu, date, nombre_tours=4, controle_temps="blitz", description=""):
        self.nom = nom
        self.lieu = lieu
        self.date = date
        self.nombre_tours = nombre_tours
        self.controle_temps = controle_temps
        self.description = description
        self.joueurs = []  # Liste de joueurs (objets Joueur)
        self.rounds = []   # Liste des tours ou résultats
        self.matchs = []   # liste des matchs par round

    def ajouter_joueur(self, joueur):
        """Ajoute un joueur au tournoi s'il n'est pas déjà inscrit."""
        if joueur not in self.joueurs:
            self.joueurs.append(joueur)
        else:
            print(f"{joueur.prenom} {joueur.nom} est déjà inscrit à ce tournoi.")

    def serialize_tournoi(self):
        """Convertit l'objet Tournoi en dictionnaire pour TinyDB."""
        return {
            "nom": self.nom,
            "lieu": self.lieu,
            "date": self.date,
            "nombre_tours": self.nombre_tours,
            "controle_temps": self.controle_temps,
            "description": self.description,
            # On stocke seulement le nom complet des joueurs pour TinyDB
            "joueurs": [f"{j.prenom} {j.nom}" for j in self.joueurs],
            "rounds": self.rounds
        }
