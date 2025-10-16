def afficher_menu_rapport():
    print("\n=== RAPPORTS ===")
    print("1. Tous les joueurs (A-Z)")
    print("2. Tous les joueurs (par classement)")
    print("3. Tous les tournois")
    print("4. Tous les rounds d’un tournoi")
    print("5. Tous les matchs d’un tournoi")
    print("6. Retour")
    return input("Choisissez une option : ")


def afficher_tournois(tournois):
    print("\n--- Liste des tournois ---")
    for t in tournois:
        print(f"{t.nom} - {t.lieu} ({t.date})")


def afficher_matchs(tournoi):
    print(f"\n--- Matchs du tournoi {tournoi.nom} ---")
    for r in tournoi.rounds:
        print(f"\n{r.nom} ({r.date_heure_debut} - {r.date_heure_fin or 'En cours'})")
        for match in r.matchs:
            j1, s1 = match.resultats[0]
            j2, s2 = match.resultats[1]
            print(f"  {j1.prenom} {j1.nom} ({s1}) vs {j2.prenom} {j2.nom} ({s2})")
