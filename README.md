# Warframe Market Assistant • 15.2.0

[Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip)

Sous Windows avec Python 3.12 et Tkinter, extraire tout le ZIP dans un nouveau dossier accessible en écriture et double-cliquer sur **Warframe.pyw**. Ce seul fichier à ouvrir assemble la version locale au premier démarrage, contrôle son empreinte et prend automatiquement le relais. Ne pas télécharger le lanceur GitHub isolément. Garder la version précédente et sauvegarder les données personnelles avant le premier essai.

## Nouveautés
- Aucun fichier de commandes à lancer.
- Recherche des mises à jour au démarrage sur le canal GitHub de ce dépôt.
- Téléchargement, vérification des signatures, sauvegarde et redémarrage automatiques.
- Progression en octets et pourcentage quand la taille est connue.
- Récapitulatif à la première ouverture de chaque version. Pour le revoir, choisir Paramètres → Maintenance et mises à jour → Mises à jour → Nouveautés de cette version.
- Démarrage local en cas de problème réseau. Pour suspendre les mises à jour, utiliser le même onglet.

Le contrôle des signatures nécessite cryptography. Le programme peut l’installer localement via pip depuis PyPI lorsqu’un correctif est annoncé. Les fonctions de capture restent facultatives. Projet indépendant. Le rendu Windows et les superpositions en jeu restent à vérifier.

Empreinte SHA-256 du programme assemblé en 15.2.0 avant toute mise à jour ultérieure

`34433a5b93757a3a7c02ceb64a242f34638dd26ac7748e79505b84a10e6e1915`
