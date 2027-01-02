# WMA 17.0.1 • Lumen Evolution

## Changements de la 17.0.1

- Les estimations de Rivens et les propositions de vente utilisent une médiane pondérée des offres comparables. Chaque vendeur compte une fois. Le prix reste à saisir si moins de trois vendeurs identifiés sont retenus, si les effets correspondent trop peu ou si les prix sont trop dispersés. Ces montants proviennent des annonces et ne garantissent pas une vente.
- Atlas s’ouvre sur une barre unique. Saisis « Mon stock », « Mes annonces », « Fissures » ou un nom d’objet puis appuie sur Entrée. Wiki FR se trouve sous Fissures et outils. Le menu Marché affiche Acheteur et Vendeur.
- Le compteur local tient compte des ventes confirmées depuis minuit UTC. Un panier validé ensemble compte pour un échange. Pour les échanges réalisés hors de WMA, utilise Profits → Ajuster.

## Démarrage

Avec une installation déjà reliée au canal officiel, ferme WMA et rouvre-le normalement, avec Internet. L’écran de progression précède le lancement. Le numéro 17.0.1 apparaît dans le menu. Pour une première installation, extrais le ZIP entier, garde les sous-dossiers et ouvre Warframe.pyw. Conserve une sauvegarde de tes données avant de changer de version.

| Raccourci | Fonction |
| --- | --- |
| Ctrl + V | Utiliser l’image du presse-papiers dans la page active |
| Ctrl + K | Rechercher une page, un objet, une annonce, une fiche ou un message |
| Ctrl + Maj + K | Ouvrir la recherche Atlas |
| Ctrl + M | Afficher ou quitter la mini-fenêtre dans la même application |
| Ctrl + B | Afficher ou masquer le menu latéral |
| Ctrl + Maj + V | Ouvrir les outils de fissures |

## 1 • Lire ses captures

Dans Paramètres → Modules, active OCR ONNX pour ajouter une seconde lecture à Windows OCR. DirectML reste facultatif. Vérifie que le module de reconnaissance de texte de ta langue est installé dans Windows. Le traitement ne se déclenche que sur demande. Les images restent locales. Les fonctions de découpage et de netteté requièrent Pillow dans l’interpréteur de WMA.

- Depuis Accueil, colle une image. Si la destination est incertaine, choisis Stock, Fissure, Relique ou Riven. Depuis Mon stock ou les onglets spécialisés, le contexte indique la destination. Les champs texte conservent leur collage habituel.
- Pour une série, choisis Mon stock → Plus → Importer des captures. Les images sont traitées successivement. Préserve le nom complet et la zone du nombre au-dessus de chaque objet. Évite les grilles coupées et les images recompressées. Limites de 40 Mo par fichier et de 24 mégapixels pour le presse-papiers.
- Une case reconnue sans chiffre peut valoir 1. Un nombre explicite prime. Une lecture contradictoire demande une confirmation. Des images qui se chevauchent ne s’additionnent pas. La réutilisation d’une image récente qui augmenterait le stock déclenche une vérification.
- Exemple Lex Prime. Une culasse sans nombre et un schéma marqué 2 donnent une culasse et deux schémas. Avec un schéma déjà en vente, il reste un schéma disponible. Une offre d’achat ne réserve aucune unité.
- Le compte rendu de l’import indique les moteurs ayant fourni du texte. Deux lectures peuvent commettre la même erreur. Contrôle les montants avant publication.

Dans Plus → Cartes et catégories, filtre par état, puis clique sur une image pour vérifier sa quantité. Les cartes utilisent les dernières découpes disponibles en mémoire, une miniature du cache ou les initiales. Le filtre Dernière lecture concerne le lancement actuel. Les noms et les quantités confirmées restent enregistrés par profil. Pour corriger un nom, utilise le clic droit sur la ligne dans le tableau. La mémoire des icônes peut suggérer une correspondance. Elle ne suffit pas à autoriser une vente.

## 2 • Vérifier la disponibilité

Connecte ton compte et actualise tes ventes. Une fois la comparaison effectuée, les réservations, y compris les ventes masquées et les pièces de sets, sont déduites. Aucun exemplaire de précaution n’est retenu. Les protections manuelles sont respectées. Une variante incertaine ou un stock illisible doit être vérifié avant de vendre.

Le filtre Oubliés retient les objets disponibles suivis depuis au moins 30 jours sans annonce observée par cette version. Il sera donc vide au début. WMA ne peut pas retrouver une annonce créée puis retirée entre deux synchronisations. Le clic droit ouvre aussi l’historique de l’objet. Pour annuler un import, utilise Plus → Historique et annulation. Une vente postérieure peut empêcher un retour arrière.

## 3 • Choisir une récompense

Dans Fissures, colle le choix de fin de mission. Compare les propositions vendeur, les offres d’achat, la moyenne disponible, les ducats et ton stock connu. Un tiret indique une valeur absente. La moyenne des offres ne garantit aucun prix de transaction. Le bouton Butin obtenu enregistre ton choix dans le journal. Seule une lecture de stock ou une correction confirme la quantité réellement possédée. Butins → Historique distingue les propositions relevées et les choix confirmés.

Pour une relique, relis le nom et le raffinement suggéré avant de comparer les niveaux. Pour un Riven, sélectionne la colonne et vérifie les signes, les pourcentages et le rang. Les lectures divergentes restent des propositions.

## 4 • Regrouper les échanges

Dans Messages, sélectionne un joueur et ouvre Panier. Les demandes reconnues parmi les 50 derniers messages du joueur peuvent renseigner la colonne MP. Les autres ventes standard éligibles restent accessibles. Aucun article n’est coché par défaut.

1. Double-clique sur chaque ligne concernée, dans la limite de six lignes.
2. Ajuste la quantité et le total réellement reçu pour chaque ligne. Les lots doivent être entiers.
3. Vérifie le nom, les quantités, les montants et le total. La confirmation est réservée à un échange déjà effectué dans le jeu.
4. WMA demande au Market de clôturer chaque ligne dans l’ordre et relit le résultat. La clôture est réelle. Une erreur peut interrompre le traitement après une réussite partielle. Vérifie Mes annonces, Profits et le stock avant toute autre action. Ne répète pas le panier entier.

Le panier refuse notamment les lignes protégées, les compositions inconnues et les variantes non prises en charge. Si des pièces sont communes à deux lignes, le contrôle porte sur leur somme. Les clôtures confirmées mettent à jour le stock et les profits. Les lignes réussies du même panier comptent pour un échange dans le suivi quotidien.

Les messages restent regroupés par joueur. Les demandes standard reconnues sont reformulées en français. La traduction libre dépend du moteur de traduction disponible. Répondre → Copier propose des modèles FR, EN, ES et DE. Le texte est copié, jamais envoyé automatiquement. Échanges permet une recherche par date, objet ou joueur renseigné. Les ventes antérieures sans joueur restent dans Profits.

## 5 • Explorer et personnaliser

- Dans Profits → Tendances, compare les gains du jour en cours, les 7 et les 30 derniers jours avec les périodes précédentes. Le délai moyen utilise les dates de création et de vente quand elles sont toutes deux connues. Il ne couvre pas les annonces qui ne sont pas encore vendues.
- Dans la recherche globale, ouvre Ressources ou Maîtrise. Si Atlas se charge, attends la fin de l’indexation locale. Les sources et utilisations dépendent des fiches disponibles. Marque ta progression manuellement. Choisis Comparer sur une fiche puis complète les emplacements A et B dans Atlas.
- Depuis Accueil, essaie « Combien vaut mon stock ? », « Quels objets sont disponibles à plus de 20 PL ? », « Quelles annonces sont incohérentes ? », « Combien ai-je gagné ? » ou « Retrouve ma dernière capture ». Les résultats dépendent des cours récents, des annonces synchronisées et des lectures locales.
- Paramètres → Affichage et mémoire permet de choisir la taille du texte et de mémoriser les pages visitées pour les retrouver en premier dans la recherche. Cette mémorisation est facultative. Effacer la mémoire retire ces préférences et les modèles de réponse. Les données de stock, les ventes, les corrections d’icônes et la maîtrise restent distinctes.
- Dans Mon stock → Plus, choisis les colonnes visibles ou replace une colonne après Objet. La mini-fenêtre réutilise la fenêtre principale et affiche le stock, les choix de fissure ou les derniers messages disponibles. Déplace-la sur un second écran si besoin.
- La barre d’état indique la charge CPU mesurée et la mémoire du processus principal. La cadence d’actualisation de l’accueil ralentit pendant le jeu. Aucun niveau de consommation n’est garanti.

## Validation

Les essais locaux utilisent des comptes fictifs, des captures synthétiques et un faux Market. Le banc Lex Prime utilise ONNX réel et simule la réponse Windows. Les tests de fenêtres emploient des composants simulés. Le rendu Windows, les résultats sur captures réelles, DirectML et les opérations sur un compte réel restent à contrôler. Aucune annonce réelle n’a été créée ou clôturée pendant ces tests.
