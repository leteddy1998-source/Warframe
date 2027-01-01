# Warframe Market Assistant • 15.9.10

[Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip)

Sous Windows avec Python 3.12 et Tkinter, extraire tout le ZIP dans un nouveau dossier accessible en écriture et double-cliquer sur **Warframe.pyw**. Ce seul fichier à ouvrir assemble la version locale au premier démarrage. Ne pas télécharger le lanceur GitHub isolément.

## Utiliser la version 15.9.10

- **Mes annonces** — Le total potentiel regroupe toutes les ventes à prix fixe, visibles ou masquées, indépendamment de la recherche. Les achats et enchères sont exclus.
- **Stock enregistré** — Après synchronisation des annonces, les anciens relevés restent utilisables. Vérifie la quantité en jeu avant de publier.
- **Vente confirmée** — Marquer vendu retire la quantité échangée du stock identifié. Une suppression d’annonce seule ne retire aucune unité. Pour un set, la composition doit être connue. Une vente externe déclarée nécessite un nom exact et une variante sans ambiguïté.
- **Prix moyen** — Moyenne des prix de vente affichés pour la variante standard, hors annonces du compte connecté. Priorité aux vendeurs connectés, puis tous statuts si aucun vendeur actif. Le prix proposé est arrondi au platine.
- **Vente groupée** — Depuis Mon stock, vérifie les objets sans annonce sur toutes les pages. Clique sur une ligne pour la décocher ou sur le prix et la quantité pour les modifier. Les lignes sans prix doivent être renseignées ou décochées. Après confirmation, les annonces sont publiées une par une. En cas d’arrêt, vérifie les annonces déjà créées.
- **Stock** — Appuie sur Ctrl+V ou clique sur Coller pour lire une capture d’inventaire. Les captures de stock et de fissures sont relues localement. Une case reconnue sans chiffre compte pour un exemplaire. Un chiffre explicite est prioritaire. Les quantités contradictoires restent à saisir. Les objets déjà vus ne sont pas additionnés. La vue Stock inclut aussi les annonces de vente sans capture. Les quantités annoncées ne sont jamais ajoutées aux quantités possédées. Les quantités apparaissent après comparaison avec les annonces du compte Market connecté. Toutes les unités libres, y compris le dernier exemplaire, sont disponibles sauf protection manuelle. Sélectionne un objet et clique sur Mettre en vente ou double-clique sur la ligne. Vérifie la quantité et le prix avant de confirmer. Une annonce existante pour cette variante est proposée en modification. Utilise Actions pour corriger une lecture. Les quantités à relire nécessitent une capture récente. Les ventes masquées et les pièces de sets sont incluses.
- **Fissures** — Colle une capture du choix de récompenses pour comparer les prix connus ou les ducats. Les récompenses proposées ne sont pas ajoutées au stock.
- **Plus** — Ouvre une image enregistrée ou accède aux commandes secondaires. Aucune capture automatique de l’écran.

## Contrôle obligatoire
Internet est nécessaire à chaque démarrage. WMA vérifie le catalogue signé, le numéro de version et l’empreinte du programme. Une version conforme s’ouvre directement. Une mise à jour disponible est téléchargée, vérifiée et installée. WMA se relance et contrôle le résultat avant ouverture. Si la vérification échoue, réessayer ou quitter. La vérification utilise cryptography via pip si nécessaire.

## Espace disque au démarrage
Dans Téléchargements et Maintenance, cocher les composants à installer pour estimer le volume à télécharger et l’espace restant. Les boutons d’installation restent indépendants. Les modules communs sont dédupliqués. Voir [les hypothèses](DEMARRAGE.md).

Projet indépendant. Le rendu Windows et les superpositions en jeu restent à vérifier.
SHA-256 du programme assemblé en 15.9.10

54aa65c1bb1a724a29a70fb2c55089d3224a1fe48d479872ab6dfb4acdebf1f6

## Nouveautés 15.4
Avant ouverture de la fenêtre principale, WMA teste le stockage et initialise ou contrôle la base de l’historique. Une erreur bloque l’ouverture. Python avec Tkinter doit être installé au préalable.

La ligne Lumen affiche les fichiers locaux, la taille du pack et les téléchargements restants. Les installations détectées disparaissent des propositions. Les composants facultatifs restent accessibles via les réglages. Pour une réparation manuelle, ouvrir Maintenance.

## Nouveautés 15.5
Lumen démarre son moteur de réponse à la demande. La première réponse peut prendre plus de temps. La traduction utilise au maximum deux fils de calcul. Vision limite le parallélisme du moteur local. Les itinéraires sont calculés à la demande et les index de recherche identiques sont conservés. Le diagnostic indique la charge CPU récente du processus principal, hors moteurs externes. Les performances en jeu restent à mesurer sur Windows.

## Nouveautés 15.6
Maintenance indique la charge CPU récente de WMA et des processus enfants associés sous Windows, ou du processus principal seul en cas de repli. La fenêtre affiche les moyennes sur les cinq dernières minutes hors réponses IA, après 30 secondes par catégorie. Rouvrir le diagnostic pour actualiser. La lecture Vision ralentit si la charge augmente. Le préchargement des images réduit sa file en arrière-plan. Les objectifs de 5 % au repos et 10 % en jeu restent à vérifier sur la machine cible.


## WMA 15.7

## WMA 15.7.1

## WMA 15.7.2
Vision utilise RapidOCR 3 pour Python 3.13 et 3.14. Les dépendances de DirectML sont complétées et les erreurs pip sont détaillées. La résolution des paquets a été testée pour Windows x64. La reconnaissance et le GPU restent à vérifier sur la machine cible.

## WMA 15.7.3
Sous Python 3.15 Windows AMD64, l’installation de Vision télécharge Python 3.14.11 embarqué depuis python.org et vérifie son empreinte SHA-256. Seul Vision utilise cette copie privée. Dans Maintenance, coche Vision ONNX et DirectML puis clique sur Installer et continuer. Active les modules après installation. Résolution des dépendances testée pour Windows x64, exécution Windows à confirmer.

## WMA 15.8.0

