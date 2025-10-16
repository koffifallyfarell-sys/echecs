from datetime import datetime


class Round:
    def __init__(self, nom):
        self.nom = nom
        self.date_heure_debut = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.date_heure_fin = None
        self.matchs = []

    def clore_round(self):
        """Clôture le round en enregistrant la date et l'heure de fin."""
        self.date_heure_fin = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
