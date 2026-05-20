"""
utils.py - Validation des entrées utilisateur et gestion JSON
"""

import json
import os

FICHIER_JSON = "livres.json"


def saisir_entier(message, min_val=None, max_val=None):
    """
    Demande un entier à l'utilisateur avec validation.
    Paramètres : message (str), min_val (int), max_val (int)
    Retourne : int
    """
    while True:
        try:
            valeur = int(input(message))
            if min_val is not None and valeur < min_val:
                print(f"  ⚠ Veuillez entrer un nombre >= {min_val}.")
                continue
            if max_val is not None and valeur > max_val:
                print(f"  ⚠ Veuillez entrer un nombre <= {max_val}.")
                continue
            return valeur
        except ValueError:
            print("  ⚠ Entrée invalide. Veuillez entrer un nombre entier.")


def saisir_chaine(message, non_vide=True):
    """
    Demande une chaîne de caractères à l'utilisateur.
    Paramètres : message (str), non_vide (bool)
    Retourne : str
    """
    while True:
        valeur = input(message).strip()
        if non_vide and not valeur:
            print("  ⚠ Ce champ ne peut pas être vide.")
        else:
            return valeur


def saisir_statut():
    """
    Demande le statut de lecture (lu / non lu).
    Retourne : str ('lu' ou 'non lu')
    """
    while True:
        statut = input("  Statut (lu / non lu) : ").strip().lower()
        if statut in ("lu", "non lu"):
            return statut
        print("  ⚠ Veuillez entrer 'lu' ou 'non lu'.")


def sauvegarder(livres):
    """
    Sauvegarde la liste des livres dans un fichier JSON.
    Paramètres : livres (list)
    Retourne : None
    """
    with open(FICHIER_JSON, "w", encoding="utf-8") as f:
        json.dump(livres, f, ensure_ascii=False, indent=4)
    print(f"  ✅ Données sauvegardées dans '{FICHIER_JSON}'.")


def charger():
    """
    Charge la liste des livres depuis le fichier JSON.
    Retourne : list (vide si fichier inexistant)
    """
    if not os.path.exists(FICHIER_JSON):
        return []
    with open(FICHIER_JSON, "r", encoding="utf-8") as f:
        return json.load(f)