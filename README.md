# Warframe Market Assistant • 17.0.1

## Changements de la 17.0.1

- Les estimations de Rivens et les propositions de vente utilisent une médiane pondérée des offres comparables. Chaque vendeur compte une fois. Le prix reste à saisir si moins de trois vendeurs identifiés sont retenus, si les effets correspondent trop peu ou si les prix sont trop dispersés. Ces montants proviennent des annonces et ne garantissent pas une vente.
- Atlas s’ouvre sur une barre unique. Saisis « Mon stock », « Mes annonces », « Fissures » ou un nom d’objet puis appuie sur Entrée. Wiki FR se trouve sous Fissures et outils. Le menu Marché affiche Acheteur et Vendeur.
- Le compteur local tient compte des ventes confirmées depuis minuit UTC. Un panier validé ensemble compte pour un échange. Pour les échanges réalisés hors de WMA, utilise Profits → Ajuster.

[Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip)

Sous Windows avec Python 3.12 et Tkinter, extraire tout le ZIP dans un nouveau dossier accessible en écriture et double-cliquer sur **Warframe.pyw**. Ce seul fichier à ouvrir assemble la version locale au premier démarrage. Ne pas télécharger le lanceur GitHub isolément.

[Guide V17 • Lumen Evolution](GUIDE_V17.md)

**Nouveautés** • Ctrl + K ouvre la recherche globale, Ctrl + M réduit la fenêtre. Retrouve les cartes dans Mon stock → Plus, le panier dans Messages et les tendances dans Profits. Les opérations du panier clôturent de vraies annonces après confirmation. Les tests de cette version ont utilisé un Market simulé. Le rendu Windows reste à valider.

## Utiliser la version 17.0.1

- **Accueil** — Retrouve les gains confirmés, le stock valorisé, les prix manquants et les alertes sur tes annonces. Demande à Lumen « Que vendre pour obtenir 500 PL ? » pour préparer une sélection sans la publier.
- **Captures** — Importe plusieurs images, vérifie les lignes en conflit et utilise le clic droit pour corriger un objet. L’historique permet d’annuler une importation.
- **Paramètres** — Active le mode économie ou ouvre les outils de sauvegarde et de restauration.

- **Mes annonces** — Le total potentiel regroupe toutes les ventes à prix fixe, visibles ou masquées, indépendamment de la recherche. Les achats et enchères sont exclus.
- **Stock enregistré** — Après synchronisation des annonces, les anciens relevés restent utilisables. Vérifie la quantité en jeu avant de publier.
- **Vente confirmée** — Marquer vendu retire la quantité échangée du stock identifié. Une suppression d’annonce seule ne retire aucune unité. Pour un set, la composition doit être connue. Une vente externe déclarée nécessite un nom exact et une variante sans ambiguïté.
- **Prix moyen** — Moyenne des prix de vente affichés pour la variante standard, hors annonces du compte connecté. Priorité aux vendeurs connectés, puis tous statuts si aucun vendeur actif. Le prix proposé est arrondi au platine.
- **Vente groupée** — Depuis Mon stock, vérifie les objets sans annonce sur toutes les pages. Clique sur une ligne pour la décocher ou sur le prix et la quantité pour les modifier. Les lignes sans prix doivent être renseignées ou décochées. Après confirmation, les annonces sont publiées une par une. En cas d’arrêt, vérifie les annonces déjà créées.
- **Stock** — Appuie sur Ctrl+V ou clique sur Coller pour lire une capture d’inventaire. Les captures de stock et de fissures sont relues localement. Une case reconnue sans chiffre compte pour un exemplaire. Un chiffre explicite est prioritaire. Les quantités contradictoires restent à saisir. Les objets déjà vus ne sont pas additionnés. La vue Stock inclut aussi les annonces de vente sans capture. Les quantités annoncées ne sont jamais ajoutées aux quantités possédées. Les quantités apparaissent après comparaison avec les annonces du compte Market connecté. Toutes les unités libres, y compris le dernier exemplaire, sont disponibles sauf protection manuelle. Sélectionne un objet et clique sur Mettre en vente ou double-clique sur la ligne. Vérifie la quantité et le prix avant de confirmer. Une annonce existante pour cette variante est proposée en modification. Utilise Actions pour corriger une lecture. Les relevés anciens restent accessibles après synchronisation. Les ventes masquées et les pièces de sets sont incluses.
- **Fissures** — Colle une capture du choix de récompenses pour comparer les prix connus ou les ducats. Les récompenses proposées ne sont pas ajoutées au stock.
- **Plus** — Ouvre une ou plusieurs images enregistrées ou accède aux commandes secondaires. Aucune capture automatique de l’écran.

## Contrôle obligatoire
Internet est nécessaire à chaque démarrage. WMA vérifie le catalogue signé, le numéro de version et l’empreinte du programme. Une version conforme s’ouvre directement. Une mise à jour disponible est téléchargée, vérifiée et installée. WMA se relance et contrôle le résultat avant ouverture. Si la vérification échoue, réessayer ou quitter. La vérification utilise cryptography via pip si nécessaire.

## Espace disque au démarrage
Dans Téléchargements et Maintenance, cocher les composants à installer pour estimer le volume à télécharger et l’espace restant. Les boutons d’installation restent indépendants. Les modules communs sont dédupliqués. Voir [les hypothèses](DEMARRAGE.md).

Projet indépendant. Le rendu Windows et les superpositions en jeu restent à vérifier.
SHA-256 du programme assemblé en 17.0.1

0166517c6d27c5c12efe069113c4a93e9b6810c52c633508a039c6b25134db36

