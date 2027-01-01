# Warframe Market Assistant • V15.1

Application Windows indépendante pour consulter les prix, suivre son stock et comparer les récompenses de fissures. Les fonctions de capture et les modules complémentaires sont facultatifs.

## Installation

1. [Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip) et extraire tous les fichiers dans un nouveau dossier.
2. Avec Python 3.12 et Tkinter installés, lancer PREPARER_WINDOWS.cmd une fois. La commande python assembler.py donne le même résultat.
3. Ouvrir Warframe_Market_Assistant_v15_1.pyw. Conserver la version précédente et sauvegarder ses données avant la première utilisation.

Le programme est réparti en neuf parties. Le script contrôle leur assemblage par SHA-256 avant écriture. Il ne remplace jamais une application modifiée.

## Mises à jour

La recherche au lancement demande un canal signé. La diffusion automatique reste à configurer. Voir [DEMARRAGE.md](DEMARRAGE.md). Les fichiers de signature privés ne doivent jamais être publiés. Le modèle publication.yml.example est inactif.

## Vérification

Après assemblage, exécuter python test_hors_ligne.py puis python test_v15.py avec les dépendances décrites dans [REPRISE_PROJET.md](REPRISE_PROJET.md). Les essais Overwolf utilisent une simulation. Le rendu en jeu et le GPU demandent un contrôle sous Windows.
