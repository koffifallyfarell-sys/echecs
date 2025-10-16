def afficher_menu_joueur():
    print("\n=== GESTION DES JOUEURS ===")
    print("1. Ajouter un joueur")
    print("2. Lister tous les joueurs (A-Z)")
    print("3. Lister tous les joueurs (par classement)")
    print("4. Modifier le classement d’un joueur")
    print("5. Retour")
    return input("Choisissez une option : ")


def demander_infos_joueur():
    print("\n--- Ajouter un nouveau joueur ---")
    nom = input("Nom de famille : ")
    prenom = input("Prénom : ")
    date_naissance = input("Date de naissance (YYYY-MM-DD) : ")
    sexe = input("Sexe (H/F) : ")
    classement = int(input("Classement initial : "))
    return nom, prenom, date_naissance, sexe, classement


def afficher_liste_joueurs(joueurs):
    print("\n--- Liste des joueurs ---")
    for j in joueurs:
        print(f"{j.nom} {j.prenom} - Classement : {j.classement} - Points : {j.points}")
