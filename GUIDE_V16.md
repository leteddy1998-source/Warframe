# Warframe Market Assistant · V16

## Prise en main

Au lancement, **Accueil** regroupe les recettes confirmées du jour et des sept derniers jours, les échanges restants et trois indicateurs de valeur. Les cartes ouvrent la page correspondante. **Alt + Accueil** revient au tableau de bord, **Alt + Gauche** revient à la page précédente et **Ctrl + K** ouvre la recherche Atlas.

- **Stock estimé** utilise les quantités relevées et les prix moyens des vendeurs comparables. Une quantité ancienne peut ne plus refléter l’inventaire réel.
- **Stock libre estimé** déduit les réservations et les protections. Les lignes à vérifier ne sont pas valorisées.
- **Ventes à prix fixe** additionne les prix demandés et tient compte des lots. Les ventes masquées sont incluses. Une étoile indique une synchronisation incomplète.
- Ces valeurs se recoupent. Ne les additionne pas. La ligne sous les cartes indique la couverture des prix. Un tiret indique une valeur indisponible.

Pour obtenir les échanges restants, renseigne le palier dans **Profits**. Les recettes proviennent des ventes enregistrées dans l’application. Les captures n’ajoutent aucun gain.

## Captures et corrections

1. Dans **Stock**, colle une capture avec **Ctrl + V**, ou utilise **Plus → Importer des captures** pour sélectionner plusieurs images du même inventaire. Garde le haut et le bas des cases visibles.
2. Chaque objet est compté une seule fois dans le lot. Un chiffre explicite prime sur une case sans chiffre. Une case reconnue sans chiffre vaut un exemplaire. Des chiffres incompatibles déclenchent une vérification.
3. Vérifie les alertes dans **À vérifier**. Un clic droit sur la ligne permet de confirmer sa quantité ou de corriger son nom. Utilise le nom du catalogue. Un relevé JSON actif garde la priorité.
4. Si Pillow est disponible, la confirmation peut mémoriser une empreinte visuelle locale de la case. Une comparaison ambiguë ne suffit pas pour autoriser une vente. Le module ONNX facultatif permet une lecture complémentaire des coins de cases lorsque la grille est identifiable.
5. Pour changer l’affichage du tableau, ouvre **Plus → Colonnes visibles**.

Dans **Fissures et outils**, colle la capture des récompenses. Des lectures différentes sont rapprochées par emplacement. Si deux lectures indépendantes désignent le même objet à cet emplacement, celui-ci peut départager un troisième résultat. Recadre les cartes si le texte reste illisible. Le classement ne signifie pas que le butin a été obtenu.

## Lumen

Exemples à saisir dans le champ du tableau de bord ou dans Atlas.

- « Que vendre pour obtenir 500 PL ? » prépare une liste à partir des prix connus des objets disponibles sans annonce. **Préparer ces ventes** ouvre la sélection à vérifier. Les prix de publication sont arrondis, le total final peut donc varier.
- « Quelles annonces sont trop chères ? » affiche les écarts de prix et les annonces anciennes.
- « Combien vaut mon stock ? » renvoie aux indicateurs de l’accueil.
- « Quelles reliques ouvrir ? » affiche les reliques libres reconnues. Double-clique pour comparer les raffinements. Pour les tables déjà consultées et encore en cache, la part des récompenses absentes du relevé est calculée au niveau intact. Une absence peut simplement correspondre à un inventaire incomplet.

Ces réponses utilisent les données locales. La génération de texte et l’accélération graphique sont facultatives. La synchronisation et la lecture de nouveaux prix nécessitent Internet.

## Suivi et ventes

- Le tableau de bord signale les écarts à partir de 15 % avec au moins trois offres classiques de la même variante, les variations d’au moins 20 % entre relevés comparables et les annonces sans modification depuis 14 jours.
- Une demande est signalée à partir de trois offres d’achat actives quand une quantité est libre. Les prix sont ceux des annonces, sans garantie de vente.
- Les relevés de cours locaux couvrent jusqu’à huit jours à compter du début de la collecte. La liste s’enrichit progressivement sur Accueil et Stock.
- **Optimiser mes annonces** ouvre la comparaison existante. Contrôle les lignes avant toute validation. La V16 ne change pas la stratégie de tarification.
- Une annonce réserve une quantité. Après un échange réel, marque l’annonce comme vendue pour déduire le stock. Une suppression seule ne vaut pas confirmation de vente.

## Sauvegardes et récupération

- **Stock → Plus → Historique et annulation** permet d’annuler la dernière capture ou correction du profil. Le journal conserve 50 entrées. L’annulation est bloquée si une vente comptabilisée dans le stock est intervenue entre-temps.
- **Paramètres → Sauvegarder et ouvrir le dossier** conserve une copie locale des bases de stock et de transactions. Garde ces fichiers privés.
- **Paramètres → Restaurer le stock sauvegardé** charge les quantités du profil dans la liste à vérifier. Confirme les quantités une par une avant de les proposer à nouveau. L’historique des ventes et les annonces du compte restent inchangés. La restauration remplace le journal des captures après une sauvegarde de précaution.
- **Exporter la version précédente** permet de conserver une copie du programme antérieur si sa sauvegarde est disponible et intacte. La vérification obligatoire de mise à jour reste active.
- La première ouverture de la V16 crée une sauvegarde des bases existantes. Les mises à jour suivantes effectuées par la V16 sauvegardent aussi les données avant le remplacement du programme.

## Ressources

**Paramètres → Économie de ressources** espace les actualisations et réduit les délais de veille des moteurs locaux. La lecture OCR se déclenche sur les captures fournies. Après une période d’inactivité, le processus OCR peut être arrêté et relancé à la prochaine demande. Le premier traitement suivant peut prendre plus de temps.

## Validation

Les tests hors ligne couvrent notamment les montants, la sélection des ventes, les doublons, les corrections, les changements de profil, la restauration, les contrôles de version et la navigation simulée. La validation graphique et les mesures de consommation sur Windows avec le jeu ouvert restent à effectuer. Aucun test ne nécessite de publier une vraie annonce.
