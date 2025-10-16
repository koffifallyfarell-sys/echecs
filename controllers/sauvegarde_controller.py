import json
from database import joueurs_table, tournois_table


class SauvegardeController:
    def __init__(self, joueurs_table=None, tournois_table=None):
        self.joueurs_table = joueurs_table
        self.tournois_table = tournois_table

    def menu_sauvegarde(self):
        while True:
            print("\n=== SAUVEGARDE ===")
            print("1. Sauvegarder (export JSON)")
            print("2. Charger (import JSON)")
            print("3. Retour")
            choix = input("Choisissez : ")
            if choix == "1":
                self.sauvegarder()
            elif choix == "2":
                self.charger()
            elif choix == "3":
                break
            else:
                print("❌ Choix invalide.")

    def sauvegarder(self, fichier="data/sauvegarde.json"):
        """Export des données TinyDB vers un fichier JSON."""
        data = {
            "joueurs": joueurs_table.all(),
            "tournois": tournois_table.all()
        }
        with open(fichier, "w") as f:
            json.dump(data, f, indent=4)
        print(f"✅ Données exportées vers {fichier}.")

    def charger(self, fichier="data/sauvegarde.json"):
        """Import des données depuis un fichier JSON vers TinyDB."""
        try:
            with open(fichier, "r") as f:
                data = json.load(f)
            # Réinitialiser les tables TinyDB pour éviter doublons
            joueurs_table.truncate()
            tournois_table.truncate()
            # Réinsérer les joueurs et tournois
            for j in data.get("joueurs", []):
                joueurs_table.insert(j)
            for t in data.get("tournois", []):
                tournois_table.insert(t)
            print(f"✅ Données importées depuis {fichier}.")
        except FileNotFoundError:
            print(f"❌ Aucun fichier de sauvegarde trouvé : {fichier}")
