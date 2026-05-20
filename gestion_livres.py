"""
gestion_livres.py - Fonctions de gestion de la bibliothèque
(ajout, suppression, modification, recherche, statistiques)
"""

from utils import saisir_chaine, saisir_entier, saisir_statut


# ─────────────────────────────────────────────
# 1. AJOUTER UN LIVRE
# ─────────────────────────────────────────────

def ajouter_livre(livres, titres_existants):
    """
    Ajoute un nouveau livre à la liste après vérification des doublons.
    Paramètres : livres (list), titres_existants (set)
    Retourne : None
    """
    print("\n── Ajouter un livre ──")
    titre = saisir_chaine("  Titre   : ")

    # Vérification doublon via l'ensemble des titres
    if titre.lower() in titres_existants:
        print(f"  ⚠ Un livre intitulé '{titre}' existe déjà.")
        return

    auteur = saisir_chaine("  Auteur  : ")
    annee  = saisir_entier("  Année   : ", min_val=0, max_val=2100)
    genre  = saisir_chaine("  Genre   : ")
    statut = saisir_statut()

    livre = {
        "titre" : titre,
        "auteur": auteur,
        "annee" : annee,
        "genre" : genre,
        "statut": statut,
    }

    livres.append(livre)
    titres_existants.add(titre.lower())
    print(f"  ✅ '{titre}' ajouté avec succès.")


# ─────────────────────────────────────────────
# 2. SUPPRIMER UN LIVRE
# ─────────────────────────────────────────────

def supprimer_livre(livres, titres_existants):
    """
    Supprime un livre de la liste par son titre.
    Paramètres : livres (list), titres_existants (set)
    Retourne : None
    """
    print("\n── Supprimer un livre ──")
    if not livres:
        print("  ℹ La bibliothèque est vide.")
        return

    titre = saisir_chaine("  Titre du livre à supprimer : ")

    for i, livre in enumerate(livres):
        if livre["titre"].lower() == titre.lower():
            livres.pop(i)
            titres_existants.discard(titre.lower())
            print(f"  ✅ '{titre}' supprimé.")
            return

    print(f"  ⚠ Aucun livre trouvé avec le titre '{titre}'.")


# ─────────────────────────────────────────────
# 3. RECHERCHER DES LIVRES
# ─────────────────────────────────────────────

def rechercher_livres(livres):
    """
    Recherche des livres par titre (partiel), auteur ou genre.
    Paramètres : livres (list)
    Retourne : list (résultats)
    """
    print("\n── Rechercher un livre ──")
    print("  1. Par titre (partiel)")
    print("  2. Par auteur")
    print("  3. Par genre")
    choix = saisir_entier("  Votre choix : ", min_val=1, max_val=3)

    if choix == 1:
        mot_cle = saisir_chaine("  Titre (partiel) : ").lower()
        resultats = [l for l in livres if mot_cle in l["titre"].lower()]
    elif choix == 2:
        auteur = saisir_chaine("  Auteur : ").lower()
        resultats = [l for l in livres if auteur in l["auteur"].lower()]
    else:
        genre = saisir_chaine("  Genre : ").lower()
        resultats = [l for l in livres if genre in l["genre"].lower()]

    return resultats


# ─────────────────────────────────────────────
# 4. MODIFIER LE STATUT DE LECTURE
# ─────────────────────────────────────────────

def modifier_statut(livres):
    """
    Bascule le statut lu ↔ non lu d'un livre identifié par son titre.
    Paramètres : livres (list)
    Retourne : None
    """
    print("\n── Modifier le statut de lecture ──")
    if not livres:
        print("  ℹ La bibliothèque est vide.")
        return

    titre = saisir_chaine("  Titre du livre : ")

    for livre in livres:
        if livre["titre"].lower() == titre.lower():
            ancien = livre["statut"]
            livre["statut"] = "non lu" if ancien == "lu" else "lu"
            print(f"  ✅ Statut de '{livre['titre']}' : {ancien} → {livre['statut']}")
            return

    print(f"  ⚠ Aucun livre trouvé avec le titre '{titre}'.")


# ─────────────────────────────────────────────
# 5. STATISTIQUES
# ─────────────────────────────────────────────

def afficher_statistiques(livres):
    """
    Affiche les statistiques de la bibliothèque :
    total, lus, non lus, genres uniques, livre le plus ancien/récent.
    Paramètres : livres (list)
    Retourne : None
    """
    print("\n── Statistiques ──")
    total = len(livres)
    print(f"  Nombre total de livres : {total}")

    if total == 0:
        print("  (Bibliothèque vide)")
        return

    lus    = sum(1 for l in livres if l["statut"] == "lu")
    non_lus = total - lus
    print(f"  Livres lus     : {lus}")
    print(f"  Livres non lus : {non_lus}")

    # Genres uniques avec un set
    genres = {l["genre"] for l in livres}
    print(f"  Genres présents : {', '.join(sorted(genres))}")

    # Livre le plus ancien et le plus récent (tuples pour comparer)
    tuples_annees = [(l["annee"], l["titre"]) for l in livres]
    plus_ancien  = min(tuples_annees)
    plus_recent  = max(tuples_annees)
    print(f"  Livre le plus ancien : '{plus_ancien[1]}' ({plus_ancien[0]})")
    print(f"  Livre le plus récent : '{plus_recent[1]}' ({plus_recent[0]})")