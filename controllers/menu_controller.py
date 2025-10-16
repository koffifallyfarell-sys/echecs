from views.menu_view import afficher_menu_principal
from controllers.joueur_controller import JoueurController
from controllers.tournoi_controller import TournoiController
from controllers.sauvegarde_controller import SauvegardeController


class MenuController:
    def __init__(self):
        self.joueur_controller = JoueurController()
        self.tournoi_controller = TournoiController(self.joueur_controller)
        self.sauvegarde_controller = SauvegardeController(
            self.joueur_controller, self.tournoi_controller)

    def demarrer(self):
        while True:
            choix = afficher_menu_principal()
            if choix == "1":
                self.tournoi_controller.gestion_tournoi()
            elif choix == "2":
                self.joueur_controller.gestion_joueurs()
            elif choix == "3":
                self.tournoi_controller.gestion_rounds()
            elif choix == "4":
                self.tournoi_controller.afficher_rapports()
            elif choix == "5":
                self.sauvegarde_controller.menu_sauvegarde()
            elif choix == "6":
                print("Merci d’avoir utilisé le gestionnaire de tournoi d’échecs !")
                break
            else:
                print("Choix invalide.")
