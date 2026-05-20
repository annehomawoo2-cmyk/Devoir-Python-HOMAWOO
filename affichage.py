"""
affichage.py - Affichage formaté (tableau) et menu principal
"""


def afficher_tous_les_livres(livres):
    """
    Affiche tous les livres sous forme de tableau formaté.
    Paramètres : livres (list)
    Retourne : None
    """
    print("\n── Liste de tous les livres ──")
    if not livres:
        print("  ℹ La bibliothèque est vide.")
        return

    # En-tête du tableau
    print(f"\n  {'#':<4} {'Titre':<35} {'Auteur':<25} {'Année':<6} {'Genre':<15} {'Statut'}")
    print("  " + "-" * 95)

    for i, livre in enumerate(livres, start=1):
        print(
            f"  {i:<4} "
            f"{livre['titre']:<35} "
            f"{livre['auteur']:<25} "
            f"{livre['annee']:<6} "
            f"{livre['genre']:<15} "
            f"{livre['statut']}"
        )
    print()


def afficher_resultats(resultats):
    """
    Affiche une liste de livres (résultats de recherche).
    Paramètres : resultats (list)
    Retourne : None
    """
    if not resultats:
        print("  ℹ Aucun livre trouvé.")
        return

    print(f"\n  {len(resultats)} résultat(s) trouvé(s) :")
    print(f"  {'Titre':<35} {'Auteur':<25} {'Année':<6} {'Genre':<15} {'Statut'}")
    print("  " + "-" * 90)

    for livre in resultats:
        print(
            f"  {livre['titre']:<35} "
            f"{livre['auteur']:<25} "
            f"{livre['annee']:<6} "
            f"{livre['genre']:<15} "
            f"{livre['statut']}"
        )
    print()


def afficher_menu():
    """
    Affiche le menu principal interactif.
    Retourne : None
    """
    print("\n" + "=" * 45)
    print("       📚  MA BIBLIOTHÈQUE PERSONNELLE")
    print("=" * 45)
    print("  1. Ajouter un livre")
    print("  2. Afficher tous les livres")
    print("  3. Rechercher un livre")
    print("  4. Modifier le statut de lecture")
    print("  5. Supprimer un livre")
    print("  6. Voir les statistiques")
    print("  7. Sauvegarder et quitter")
    print("=" * 45)