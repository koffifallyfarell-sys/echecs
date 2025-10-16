def afficher_menu_round():
    print("\n=== ROUNDS ===")
    print("1. Afficher les rounds")
    print("2. Saisir les résultats d’un round")
    print("3. Retour")
    return input("Choisissez une option : ")


def afficher_rounds(rounds):
    print("\n--- Liste des rounds ---")
    for r in rounds:
        print(
            f"{r.nom} - Début : {r.date_heure_debut} - Fin : {r.date_heure_fin or 'En cours'}")


def saisir_resultats(round_actuel):
    print(f"\n--- Saisie des résultats pour {round_actuel.nom} ---")
    for i, match in enumerate(round_actuel.matchs, start=1):
        j1, score1 = match.resultats[0]
        j2, score2 = match.resultats[1]
        print(f"\nMatch {i} : {j1.prenom} {j1.nom} vs {j2.prenom} {j2.nom}")
        score1 = float(input(f"Score de {j1.prenom} (1/0/0.5) : "))
        score2 = float(input(f"Score de {j2.prenom} (1/0/0.5) : "))
        match.enregistrer_resultat(score1, score2)
