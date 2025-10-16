from models.tournoi import Tournoi
from views.tournoi_view import (
    afficher_menu_tournoi,
    demander_infos_tournoi,
    afficher_infos_tournoi
)
from database import tournois_table
from tinydb import Query


TournoiQuery = Query()


class TournoiController:
    def __init__(self, joueur_controller):
        self.tournois = []
        self.joueur_controller = joueur_controller
        self.historique_matchs = set()
        # Charger les tournois existants depuis TinyDB
        for data in tournois_table.all():
            t = Tournoi(
                data["nom"],
                data["lieu"],
                data["date"],
                data.get("nombre_tours", 4),
                data.get("controle_temps", "blitz"),
                data.get("description", "")
            )
            self.tournois.append(t)

    def gestion_tournoi(self):
        while True:
            choix = afficher_menu_tournoi()
            if choix == "1":
                infos = demander_infos_tournoi()
                tournoi = Tournoi(*infos)
                self.tournois.append(tournoi)
                tournois_table.insert(tournoi.serialize_tournoi())
                print("✅ Tournoi créé.")
            elif choix == "2":
                self.ajouter_joueurs_tournoi()
            elif choix == "3":
                self.afficher_infos_tournoi()
            elif choix == "4":
                self.lancer_round()
            elif choix == "5":
                break
            else:
                print("Choix invalide.")

    def ajouter_joueurs_tournoi(self):
        if not self.tournois:
            print("Aucun tournoi créé.")
            return
        tournoi = self.tournois[-1]
        print("Sélection des joueurs disponibles :")
        for i, j in enumerate(self.joueur_controller.joueurs):
            print(f"{i+1}. {j.prenom} {j.nom}")
        indices = input(
            "Entrez les numéros des joueurs (séparés par des virgules) : ").split(",")
        for idx in indices:
            try:
                joueur = self.joueur_controller.joueurs[int(idx)-1]
                tournoi.ajouter_joueur(joueur)
            except (IndexError, ValueError):
                print(f"Numéro invalide : {idx}")
        # Mise à jour TinyDB avec Query()
        dernier_tournoi = tournois_table.all()[-1]
        tournois_table.update(
            {'joueurs': [f"{j.prenom} {j.nom}" for j in tournoi.joueurs]},
            doc_ids=[dernier_tournoi.doc_id]
        )
        print("✅ Joueurs ajoutés au tournoi.")

    def afficher_infos_tournoi(self):
        for t in self.tournois:
            afficher_infos_tournoi(t)

    def lancer_round(self):
        if not self.tournois:
            print("❌ Aucun tournoi disponible pour lancer un round.")
            return

        tournoi = self.tournois[-1]

        if len(tournoi.joueurs) < 2:
            print("❌ Pas assez de joueurs pour lancer un round (minimum 2).")
            return

        # Déterminer le numéro du round
        round_num = len(tournoi.matchs) + 1
        print(f"\n=== Lancement du Round {round_num} pour {tournoi.nom} ===")

        # Créer les paires de joueurs
        paires = []
        joueurs_disponibles = tournoi.joueurs.copy()

        while len(joueurs_disponibles) > 1:
            j1 = joueurs_disponibles.pop(0)
            # Chercher un adversaire que j1 n’a pas encore affronté
            for j2 in joueurs_disponibles:
                if (j1, j2) not in self.historique_matchs and (j2, j1) not in self.historique_matchs:
                    paires.append((j1, j2))
                    joueurs_disponibles.remove(j2)
                    self.historique_matchs.add((j1, j2))
                    break
            else:
                # Si tous les joueurs ont déjà affronté j1, on prend le premier disponible
                j2 = joueurs_disponibles.pop(0)
                paires.append((j1, j2))
                self.historique_matchs.add((j1, j2))

        # Si nombre de joueurs impair, un joueur reste libre
        if joueurs_disponibles:
            j_free = joueurs_disponibles.pop()
            print(f"🟡 Joueur libre ce round : {j_free.prenom} {j_free.nom}")

        # Afficher les matchs du round
        print("\nMatchs du round :")
        for i, (j1, j2) in enumerate(paires, 1):
            print(f"{i}. {j1.prenom} {j1.nom} vs {j2.prenom} {j2.nom}")
            tournoi.matchs.append({"joueur1": f"{j1.prenom} {j1.nom}",
                                   "joueur2": f"{j2.prenom} {j2.nom}",
                                   "round": round_num,
                                   "resultat": None})

        # Mettre à jour TinyDB
        dernier_tournoi = tournois_table.all()[-1]
        tournois_table.update(
            {"matchs": tournoi.matchs},
            doc_ids=[dernier_tournoi.doc_id]
        )

        print(f"\n✅ Round {round_num} lancé et enregistré pour {tournoi.nom}.")
