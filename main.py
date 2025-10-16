from controllers.menu_controller import MenuController
import os
import sys

# Ajout du dossier courant pour les imports (utile sur Windows)
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


def initialiser_application():
    """Initialise l'application, les contrôleurs et lance le menu principal."""
    print("\n========================================")
    print("     CENTRE ÉCHECS – TOURNOI SUISSE     ")
    print("========================================")
    print("Programme hors ligne – version console")
    print("Respect du modèle MVC et des spécifications techniques.\n")

    menu_principal = MenuController()
    menu_principal.demarrer()


def main():
    try:
        initialiser_application()
    except KeyboardInterrupt:
        print("\n\nArrêt du programme par l'utilisateur. À bientôt !")
    except Exception as e:
        print(f"\n❌ Une erreur inattendue est survenue : {e}")


if __name__ == "__main__":
    main()
