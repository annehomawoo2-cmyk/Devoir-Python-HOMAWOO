# 📚 Gestionnaire de Bibliothèque Personnelle

Ce projet est une application en ligne de commande (CLI) écrite en **Python** permettant de gérer une collection personnelle de livres. Elle a été conçue dans le cadre d'un devoir d'informatique.

L'application offre une interface interactive simple et robuste avec sauvegarde automatique des données au format JSON.

---

## 🚀 Fonctionnalités

Le projet implémente les fonctionnalités suivantes :

1. **Ajout de livres** : Enregistrement d'un livre avec son titre, son auteur, son année de publication, son genre et son statut de lecture (lu/non lu).
   - *Gestion des doublons* : Détection automatique des livres déjà existants (insensible à la casse).
   - *Validation des entrées* : Contrôle des types de données (ex. l'année doit être un entier valide, les champs textuels ne peuvent pas être vides).
2. **Affichage de la collection** : Présentation claire de tous les livres sous forme de tableau aligné dynamiquement.
3. **Recherche de livres** : Recherche rapide par :
   - Titre (recherche partielle, insensible à la casse).
   - Auteur.
   - Genre.
4. **Modification du statut de lecture** : Passage simple du statut de `lu` à `non lu` (et vice-versa) pour un livre donné.
5. **Suppression de livres** : Retrait d'un livre de la collection par son titre.
6. **Statistiques détaillées** :
   - Nombre total de livres.
   - Nombre de livres lus et non lus.
   - Liste des genres littéraires uniques présents.
   - Identification du livre le plus ancien et du livre le plus récent.
7. **Persistance des données** : Sauvegarde automatique dans un fichier local `livres.json` lors de la fermeture, et chargement automatique à l'ouverture de l'application.

---

## 📁 Structure du Projet

Le code est structuré de manière modulaire afin de séparer les responsabilités :

* **[main.py](file:///c:/Users/HP/Desktop/Devoir_Python_HOMAWOO/main.py)** : Point d'entrée principal. Il initialise l'application, gère la boucle principale du menu interactif et assure la sauvegarde lors de la sortie.
* **[gestion_livres.py](file:///c:/Users/HP/Desktop/Devoir_Python_HOMAWOO/gestion_livres.py)** : Contient la logique métier (fonctions d'ajout, suppression, modification, recherche et calcul des statistiques).
* **[affichage.py](file:///c:/Users/HP/Desktop/Devoir_Python_HOMAWOO/affichage.py)** : Gère le formatage visuel de l'interface (menu principal, tableaux de résultats de recherche et liste globale).
* **[utils.py](file:///c:/Users/HP/Desktop/Devoir_Python_HOMAWOO/utils.py)** : Regroupe les fonctions utilitaires pour la lecture/écriture du fichier JSON et la validation rigoureuse des saisies clavier (`input`).

---

## 🛠️ Installation et Utilisation

### Prérequis
- **Python 3.6** ou version supérieure installé sur votre machine.

### Lancement du projet
1. Ouvrez un terminal dans le répertoire du projet.
2. Lancez l'application avec la commande suivante :
   ```bash
   python main.py
   ```

### Fichier de données
Les données de votre bibliothèque sont stockées localement dans le fichier `livres.json` à la racine du projet. Ce fichier est créé automatiquement lors de la première sauvegarde.

---

## 🎓 Informations Devoir (À compléter)

* **Étudiant** : *Votre Nom & Prénom*
* **Classe / Groupe** : *Votre promotion*
* **Enseignant** : *Nom de l'enseignant*
* **Date** : Mai 2026

---

## 📝 Licence
Ce projet a été réalisé à des fins académiques.
