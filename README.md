# Warframe Market Assistant • 19.0.7

**Préchargement SQL en 19.0.7**

Dès l’accueil, WMA prépare en arrière-plan les fiches locales et l’index partagé par Atlas et Lumen. Si tu ouvres Atlas pendant le chargement, la recherche utilise le travail en cours. Les illustrations supplémentaires attendent l’ouverture d’Atlas. Le mode de secours désactive ce préchargement.

**Achats et solde net en 19.0.6**

Dans Profits, clique sur « Enregistrer un achat ». Saisis le nom, la quantité et le total payé en PL pour tout le lot. Un achat consomme un échange, quelle que soit la quantité. Coche « Échange déjà décompté » pour une ligne supplémentaire du même échange ou si tu as déjà ajusté ton compteur. Un achat clôturé dans Mes annonces avec son montant confirmé apparaît automatiquement. Ne le ressaisis pas.

Profits et Accueil calculent les ventes moins les achats enregistrés par jour UTC. Les anciens achats sans coût connu ne sont pas reconstitués. Supprimer une saisie manuelle erronée restitue son échange si elle en avait décompté un. Supprimer un achat Market ou réinitialiser tout l’historique conserve les échanges réellement utilisés. Ces saisies ne modifient pas le stock.

**Captures de fissures et de stock en 19.0.5**

Colle une image avec Ctrl + V. Dans Fissures, la première lecture est provisoire pendant la vérification. Les cours en mémoire restent valables 15 minutes. Les autres prix dépendent du marché. Après 15 secondes sans réponse de la lecture, tu peux réessayer ou choisir Plus → Saisir les noms. Dans Stock, une lecture interrompue conserve tes quantités. Les deux vues disposent d’une reprise Windows par PNG pour les erreurs 34 et 36.

**Téléchargement automatique du modèle léger en 19.0.4**

Si Lumen est déjà installé et actif, le démarrage de WMA télécharge le 2B manquant en arrière-plan (1,28 Go), vérifie son intégrité et l’active pour le texte. Le bouton Lumen affiche la progression. Après une interruption, le téléchargement reprend au prochain lancement. Si tu désactives le 2B dans les options, ton choix est conservé. Le mode Atlas seul et le démarrage de secours ne lancent aucun téléchargement automatique du 2B. Une première installation de Lumen nécessite encore de valider le pack. Le 9B reste installé pour les images. Les réponses du 2B peuvent être moins précises.

Pendant les 90 secondes suivant la détection de Warframe au premier plan, en mode Éco ou sous 6 Gio de RAM libre, Lumen privilégie les réponses locales quand elles suffisent et évite les moteurs auxiliaires pour les autres questions. Aucune lecture des pixels du jeu.

**Mémoire et recherche en 19.0.2**

Lumen libère son index de suggestions quand tu effaces la recherche. Les questions écrites utilisent le moteur sans module image. La recherche sémantique libère ses moteurs auxiliaires après chaque étape. Le délai de veille passe à 20 secondes en jeu et à 45 ou 90 secondes en mode normal, avec une vérification périodique. Une nouvelle question après libération peut nécessiter un rechargement.

**Nouveautés de la 19.0.1**

Lumen accepte les mots dans le désordre. Tab complète la suggestion. Les résultats du marché affichent la disponibilité après comparaison avec les annonces et la moyenne des prix si elle est en mémoire depuis moins de cinq minutes.

Dans un lot de captures, les nouvelles lectures ont priorité sur les images déjà importées. Une quantité restaurée depuis la corbeille reste à confirmer après synchronisation et redémarrage.

**Lumen Nexus** · Ctrl + L ouvre une barre de recherche unique. Essaie « Collection », « Mes Rivens », « Diagnostic OCR » ou « Exporter mon stock ». [Lire le guide V19](GUIDE_V19.md)

**Achat de Rivens** — Dans Rivens dévoilés, la colonne Note indique la performance de D à S++ au rang annoncé. Sélectionne une offre pour voir la raison d’une note absente. La comparaison utilise les annonces à prix fixe chargées pour cette arme, avant filtrage local. Les données de l’annonce évaluée et tes propres offres sont exclues des références. La lettre reste privée quand tu copies le message au vendeur.

**Performance Riven · 19.0.7** — Dans Fissures et outils → Rivens, indique l’arme et vérifie le rang commun (8 par défaut). Colle les valeurs signées à raison d’un effet par ligne, par exemple « +120 % Chance critique ». La mention « Rang 5 » sur sa propre ligne remplace le rang commun pour cette colonne. Compare les bonus ou estime les prix pour voir les lettres côte à côte. Dans l’assistant de vente, la note apparaît dans l’aperçu et avant confirmation. Les offres personnelles sont exclues. Une lecture ambiguë ou des données insuffisantes peuvent empêcher la notation.

Valeur des pièces et des sets, graphiques des prix, notation des Rivens et lecture complémentaire des captures.

[Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip)

Sous Windows avec Python 3.12 et Tkinter, extraire tout le ZIP dans un nouveau dossier accessible en écriture et double-cliquer sur **Warframe.pyw**. Ce seul fichier à ouvrir assemble la version locale au premier démarrage. Ne pas télécharger le lanceur GitHub isolément.

[Guide V19 • Lumen Nexus](GUIDE_V19.md)

**Nouveautés** • Ctrl + K ouvre la recherche globale, Ctrl + M réduit la fenêtre. Retrouve les cartes dans Mon stock → Plus, le panier dans Messages et les tendances dans Profits. Les opérations du panier clôturent de vraies annonces après confirmation. Les tests de cette version ont utilisé un Market simulé. Le rendu Windows reste à valider.

## Utiliser la version 19.0.7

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
SHA-256 du programme assemblé en 19.0.7

2a57b83e12bcf24d41a16ac0b4f49af8c08d4b8bb4b70e884bab243a1f089c75

