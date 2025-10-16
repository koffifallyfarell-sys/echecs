class Joueur:
    def __init__(self, nom, prenom, date_naissance, sexe, classement):
        self.nom = nom
        self.prenom = prenom
        self.date_naissance = date_naissance
        self.sexe = sexe
        self.classement = classement
        self.points = 0.0

    def serialize_joueur(self):
        """Convertit l'objet Joueur en dictionnaire pour TinyDB."""
        return {
            "nom": self.nom,
            "prenom": self.prenom,
            "date_naissance": self.date_naissance,
            "sexe": self.sexe,
            "classement": self.classement,
            "points": self.points
        }
