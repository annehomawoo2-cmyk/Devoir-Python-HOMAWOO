"""
main.py 
"""

from affichage      import afficher_menu, afficher_tous_les_livres, afficher_resultats
from gestion_livres import (
    ajouter_livre,
    supprimer_livre,
    rechercher_livres,
    modifier_statut,
    afficher_statistiques,
)
from utils import charger, sauvegarder, saisir_entier


def main():
    """
    Point d'entrée principal. Charge les données, lance la boucle
    du menu (choix 1 à 7) et sauvegarde avant de quitter.
    """
    # Chargement des données au démarrage
    livres = charger()
    print(f"  ✅ {len(livres)} livre(s) chargé(s)." if livres else "  ℹ Nouvelle bibliothèque créée.")

    # Construction de l'ensemble des titres pour détecter les doublons
    titres_existants = {l["titre"].lower() for l in livres}

    # ── Boucle principale ──
    while True:
        afficher_menu()
        choix = saisir_entier("  Votre choix (1-7) : ", min_val=1, max_val=7)

        if choix == 1:
            ajouter_livre(livres, titres_existants)

        elif choix == 2:
            afficher_tous_les_livres(livres)

        elif choix == 3:
            resultats = rechercher_livres(livres)
            afficher_resultats(resultats)

        elif choix == 4:
            modifier_statut(livres)

        elif choix == 5:
            supprimer_livre(livres, titres_existants)

        elif choix == 6:
            afficher_statistiques(livres)

        elif choix == 7:
            sauvegarder(livres)
            print("  👋 Au revoir !")
            break


if __name__ == "__main__":
    main()