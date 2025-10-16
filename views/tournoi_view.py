def afficher_menu_tournoi():
    print("\n=== TOURNOI ===")
    print("1. Créer un tournoi")
    print("2. Ajouter des joueurs au tournoi")
    print("3. Afficher les informations du tournoi")
    print("4. Lancer le prochain round")
    print("5. Retour")
    return input("Choisissez une option : ")


def demander_infos_tournoi():
    print("\n--- Création d’un tournoi ---")
    nom = input("Nom du tournoi : ")
    lieu = input("Lieu : ")
    date = input("Date (YYYY-MM-DD) : ")
    nb_tours = input("Nombre de tours (défaut 4) : ") or "4"
    controle = input("Contrôle du temps (bullet/blitz/rapide) : ") or "blitz"
    description = input("Description : ")
    return nom, lieu, date, int(nb_tours), controle, description


def afficher_infos_tournoi(tournoi):
    print(f"\n--- {tournoi.nom} ---")
    print(f"Lieu : {tournoi.lieu}")
    print(f"Date : {tournoi.date}")
    print(f"Nombre de tours : {tournoi.nombre_tours}")
    print(f"Contrôle du temps : {tournoi.controle_temps}")
    print(f"Description : {tournoi.description}")
    print(f"Joueurs inscrits : {len(tournoi.joueurs)}")
