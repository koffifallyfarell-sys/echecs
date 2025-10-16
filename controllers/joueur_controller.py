from models.joueur import Joueur
from views.joueur_view import (
    afficher_menu_joueur,
    demander_infos_joueur,
    afficher_liste_joueurs
)
from database import joueurs_table
from tinydb import Query

JoueurQuery = Query()


class JoueurController:
    def __init__(self):
        self.joueurs = []
        # Charger les joueurs depuis TinyDB
        for data in joueurs_table.all():
            j = Joueur(
                data["nom"],
                data["prenom"],
                data["date_naissance"],
                data["sexe"],
                data["classement"]
            )
            j.points = data.get("points", 0.0)
            self.joueurs.append(j)

    def gestion_joueurs(self):
        while True:
            choix = afficher_menu_joueur()
            if choix == "1":
                infos = demander_infos_joueur()
                joueur = Joueur(*infos)
                self.joueurs.append(joueur)
                joueurs_table.insert(joueur.serialize_joueur())
                print("✅ Joueur ajouté avec succès.")
            elif choix == "2":
                joueurs_tries = sorted(
                    self.joueurs, key=lambda j: (j.nom, j.prenom))
                afficher_liste_joueurs(joueurs_tries)
            elif choix == "3":
                joueurs_tries = sorted(
                    self.joueurs, key=lambda j: j.classement)
                afficher_liste_joueurs(joueurs_tries)
            elif choix == "4":
                self.modifier_classement()
            elif choix == "5":
                break
            else:
                print("Choix invalide.")

    def modifier_classement(self):
        afficher_liste_joueurs(self.joueurs)
        nom = input("Nom du joueur à modifier : ")
        for j in self.joueurs:
            if j.nom.lower() == nom.lower():
                j.classement = int(input("Nouveau classement : "))
                print("✅ Classement mis à jour.")
                # Mise à jour TinyDB avec Query()
                joueurs_table.update(
                    {'classement': j.classement},
                    JoueurQuery.nom == j.nom
                )
                return
        print("Joueur non trouvé.")
