# WMA 19.0.7 • Lumen Nexus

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

## Lumen Nexus

Clique sur **Lumen** ou utilise **Ctrl + L**. La barre reste seule tant que tu ne tapes rien. Les suggestions locales apparaissent après une courte pause. Utilise ↑ ou ↓ puis Entrée pour choisir une proposition, ou valide directement ton texte. Échap revient à la barre vide. La recherche d’un nom ou d’une question ouvre la vue Atlas correspondante. Les requêtes qui demandent des données en ligne ne partent pas pendant la frappe.

| Demande | Résultat |
| --- | --- |
| Que me manque-t-il pour fabriquer Wisp Prime ? | Composants identifiés et quantités manquantes |
| Mes Prime sans annonce | Cartes filtrées après synchronisation |
| Valeur de mon stock | Prix récents et estimation des unités libres |
| Comparer mes relevés | Différences et évolution par objet |
| Exporter mon stock | Classeur Excel ou CSV |
| Corbeille du stock | Retraits manuels récupérables |
| Mes Rivens | Fiches sauvegardées dans ce profil |
| Reliques à suivre | Liste de souhaits et probabilités |
| Analyser une capture | Diagnostic en lecture seule |
| Historique Lumen | Conversations mémorisées |
| Diagnostic | Mesures locales et erreurs de fluidité |
| Apparence | Choix de la couleur, raccourci et réinitialisation des colonnes |
| Paramètres Lumen | Options du moteur local |

### Captures et stock

- Utilise Ctrl + V sur la barre vide pour le parcours habituel de reconnaissance. Depuis Mon stock, colle directement une grille. Le dépôt de fichiers image est proposé si TkDND est disponible, avec une limite de 40 fichiers. Sur la barre, le dépôt importe des images de stock. Pour les fissures, colle la capture dans Fissures.
- Dans **Mon stock → Plus → Diagnostic des captures**, ouvre ou colle une grille. Sélectionne une ligne pour repérer les zones de texte trouvées sur l’image. Ce test indique la durée, les quantités et les désaccords. Un passage répété du même moteur ne compte pas comme un second moteur. Le diagnostic ne touche pas aux quantités enregistrées.
- La collection utilise les pièces possédées. Une quantité inconnue reste à vérifier. Les étoiles servent à placer les sets suivis en tête. Charge jusqu’à dix compositions à la fois. Une pièce réservée reste possédée, mais ne redevient pas disponible à la vente.
- Un relevé automatique conserve l’état précédent lors des imports de captures, avec remplacement du relevé automatique du jour. Mémorise manuellement un état pour le retrouver séparément. Le comparateur propose les 30 derniers relevés et un graphique par objet modifié. Une ligne absente ne prouve pas une vente.
- Dans la corbeille, un objet retiré manuellement depuis cette version peut retrouver une quantité à confirmer. Cette action ne recrée aucune annonce. Pour les autres corrections, utilise le journal ou les sauvegardes.
- L’export enregistre les données du profil sélectionné. Les cellules vides représentent les données inconnues. Le CSV utilise un point-virgule et l’encodage UTF-8.

### Rivens et reliques

- Le filtre **Notes** agit sur les résultats locaux. Un clic droit sur une offre permet de mémoriser une fiche. Aucune identité de vendeur n’est copiée dans cette fiche.
- Clique sur le détail d’une estimation pour voir les lettres par effet et la projection au rang 8 lorsqu’elle est calculable. Les pourcentages situent l’effet parmi les valeurs proposées par les vendeurs. Ils ne mesurent pas la perfection théorique. S++ demande au moins vingt vendeurs par effet et une position favorable d’au moins 99 % pour chacun. Les multiplicateurs de faction restent hors notation.
- Les indications de synergie sont limitées à quelques combinaisons. Les dispositions s’affichent lorsque les fiches indexées dans Atlas les fournissent. Les fiches sauvegardées ne constituent pas une synchronisation avec les Rivens en jeu.
- **Reliques à suivre** permet de chercher une pièce, de conserver une liste et de consulter les missions. Les tables intégrées peuvent être actualisées. Les probabilités ne prouvent pas qu’une relique est encore distribuée.

### Réglages et dépannage

Ouvre **Paramètres → Affichage et mémoire** pour choisir une couleur et la touche de Lumen. Ces options s’appliquent après redémarrage. Alt + ← et Alt + → permettent de revenir en arrière et d’avancer dans les vues mémorisées. Les largeurs ajustées sont enregistrées localement.

Sous Windows, maintiens Maj à la fin de la vérification obligatoire de mise à jour, jusqu’à l’apparition du titre Dépannage. Cette session suspend le lancement automatique de Lumen IA, de la connexion enregistrée et de certains traitements de traduction. La mise à jour et les contrôles essentiels restent obligatoires.

### Périmètre de la 19.0.7

Cette version livre une partie des 123 idées proposées. Les limites théoriques par arme, la reconnaissance garantie sur tous les formats d’écran, la disponibilité exacte des reliques, la personnalisation de tous les raccourcis et les objectifs CPU chiffrés restent à établir. Les contrôles automatisés emploient des offres fictives et des images synthétiques. Le rendu Windows, les pilotes GPU, les raccourcis natifs et les échanges réels ne sont pas certifiés.


## Fonctions conservées

**Achat de Rivens** — Dans Rivens dévoilés, la colonne Note indique la performance de D à S++ au rang annoncé. Sélectionne une offre pour voir la raison d’une note absente. La comparaison utilise les annonces à prix fixe chargées pour cette arme, avant filtrage local. Les données de l’annonce évaluée et tes propres offres sont exclues des références. La lettre reste privée quand tu copies le message au vendeur.

**Performance Riven · 19.0.7** — Dans Fissures et outils → Rivens, indique l’arme et vérifie le rang commun (8 par défaut). Colle les valeurs signées à raison d’un effet par ligne, par exemple « +120 % Chance critique ». La mention « Rang 5 » sur sa propre ligne remplace le rang commun pour cette colonne. Compare les bonus ou estime les prix pour voir les lettres côte à côte. Dans l’assistant de vente, la note apparaît dans l’aperçu et avant confirmation. Les offres personnelles sont exclues. Une lecture ambiguë ou des données insuffisantes peuvent empêcher la notation.

## Prise en main de la V19

Dans **Atlas**, essaie « montre-moi mes Prime qui ne sont pas en vente », « combien vaut mon stock » ou « mes sets complets ». Certaines fautes courantes dans les noms de rubriques sont reconnues.

Dans **Mon stock → Plus → Valeur et sets**, synchronise les annonces puis choisis **Charger les cours**. Chaque passage traite jusqu’à 8 compositions et 40 cours. Le tableau exclut les unités réservées ou incertaines. Il indique la couverture des prix de moins de cinq minutes. Les sets complets apparaissent séparément, sans ajouter deux fois leurs composants. Les compositions doivent être connues et les pièces identifiées. Une quantité inconnue ne vaut pas zéro.

- Sélectionne une ligne pour voir les moyennes vendeurs locales, un relevé par jour pendant 31 jours au maximum. Un écart de 25 % entre les deux derniers relevés déclenche un signal. Les jours sans observation restent absents.
- **Scénarios** compare prix minimal, prix d’alignement, médiane et moyenne. Ces montants restent théoriques. Dans Mes annonces, vérifie l’effet cumulé des changements de prix des ventes classiques avant confirmation.
- Dans les cartes, clique sur l’image pour vérifier le compte et fais un clic droit pour retrouver les mouvements. Les illustrations manquantes sont chargées en arrière-plan quand le mode économie le permet.

### Captures et fissures

La lecture reste manuelle. Windows et ONNX peuvent être complétés par Tesseract déjà installé dans Program Files/Tesseract-OCR. En cas de conflit, un troisième relevé peut départager les valeurs. Vérifie les lectures ambiguës. Aucune image n’est envoyée au marché. Le classement respecte le critère choisi et conserve les égalités. Bronze, argent et or sont des indications fondées sur les ducats. Pour connaître les sets qu’une récompense peut compléter, charge d’abord les compositions depuis le stock.

### Rivens

Sélectionne un Riven dans Rivens dévoilés puis clique sur le détail de l’estimation. Les trois repères reprennent les quartiles et la médiane pondérés des offres retenues. Il faut trois vendeurs identifiés au minimum et des prix suffisamment cohérents.

La note D à S++ compare chaque effet à celui de cinq vendeurs au minimum sur la même arme, au même rang et avec le même nombre de bonus et malus. Un malus de faible amplitude est favorisé. Les effets multiplicatifs non pris en charge ou les données manquantes empêchent la notation. « God Roll potentiel » signale des valeurs exceptionnelles avec une forte comparabilité. Vérifie la synergie avec ton build.

Les consultations détaillées alimentent un historique local par profil et par heure. La rotation compare les offres encore visibles à un relevé vieux de 1 à 7 jours. Une annonce absente peut avoir été retirée. Ce calcul ne permet pas de confirmer une vente. Pour comparer une relance, colle successivement chaque côté dans sa colonne.

### Ressources et récupération

Le réglage Économie de ressources existant limite aussi le cache d’images et la fréquence de certaines tâches. En cas d’échec de l’initialisation, WMA peut proposer de restaurer le fichier précédent si sa sauvegarde est disponible. La vérification de mise à jour reste obligatoire au lancement suivant. Garde une copie de tes données.

## Démarrage

Avec une installation déjà reliée au canal officiel, ferme WMA et rouvre-le normalement, avec Internet. L’écran de progression précède le lancement. Le numéro 19.0.7 apparaît dans le menu. Pour une première installation, extrais le ZIP entier, garde les sous-dossiers et ouvre Warframe.pyw. Conserve une sauvegarde de tes données avant de changer de version.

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
