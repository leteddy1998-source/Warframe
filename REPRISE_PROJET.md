# Warframe Market Assistant • V15.1.0
La version 15.1.0 part de la 15.0.0. Conserver cette dernière à part. Le fichier Warframe_Market_Assistant_v15_1.pyw est autonome au même titre que la version précédente. Les scripts de test sont facultatifs. Sous Windows, utiliser Python avec Tkinter. Les données locales restent dans les mêmes emplacements. Sauvegarder le dossier WarframeMarketAssistant de LOCALAPPDATA avant tout essai sur un profil existant. Un ancien raccourci peut encore pointer vers une ancienne version.
Sous Windows, ouvrir Fonctions pour activer Vision et consulter les prix des fissures. Les MP restent un choix distinct. Téléchargements regroupe les installations facultatives. Continuer ferme sans nouvelle activation. Retrouver cet écran dans Paramètres → Démarrage et téléchargements. La case de visibilité vaut pour tous les profils du compte Windows. Les données publiques et installations déjà autorisées conservent leur fonctionnement.

## Repères pour l’utilisateur
- Espace regroupe Atlas, Ma session (anciennement Origin) et Messages.
- Marché regroupe Acheter, Vendre et Rivens dévoilés. Suivi rassemble Stock, Mes annonces, Mes enchères et Profits.
- Arsenal et Builds sont dans les onglets Atlas. Le filtre Tous donne accès aux favoris et aux éléments récents. Les neuf catégories s'ouvrent en cliquant sur leur carte.
- Dans Vision, utiliser Aller à pour changer de page. Depuis Acheter ou Vendre, Choisir dans le stock conserve le contexte et l'objet sélectionné.
- Paramètres se trouve en bas à gauche. Il regroupe son, visuels, traduction, raccourci Bureau, état des modules, diagnostic réseau, aide clavier et accès au site. La création automatique du raccourci au démarrage a été retirée. Pour actualiser un raccourci géré par WMA, lancer le nouveau fichier puis utiliser Créer un raccourci Bureau.
- Ctrl+B masque ou affiche le menu. Ctrl+K ouvre la recherche Atlas, Ctrl+Maj+V ouvre Vision et F1 affiche l’aide.

## Reprise technique
Les clés internes et les identifiants des icônes restent stables. Voir V14_SECTIONS, v14_sidebar, v14_settings, App.show, AtlasHub.home_view, lumen_strip, Vision12.open, Origin13.open et App.follow_ui. Les méthodes de stockage et de transaction sont conservées. Le lancement de base reste autonome.
Depuis le dossier extrait, exécuter python test_hors_ligne.py puis python test_integration_locale.py (Node, Pillow et Tesseract). python labo.py contrôle le pont HTTP avec Node et des événements fictifs. Le port local 48954 doit être libre. Sous Windows TEST_WINDOWS.cmd ajoute les essais CUDA et Vulkan si les modèles LumenAI sont déjà installés. Le workflow Windows manuel de la version précédente est inclus.
Les tests de navigation reproduisent les interactions avec des composants simulés. Le rendu Tk, les panneaux natifs WebView2 et l’accélération matérielle restent à vérifier sous Windows. Tester en priorité le menu à 100 % et 150 % de mise à l'échelle, les neuf onglets Atlas, le passage de la fenêtre compacte à la grande fenêtre, la sélection d'une annonce et la présence des commandes en français. Overwolf reste en simulation. Aucun compte réel utilisé pour les essais.

## Nouveautés de la V15
Extraire le ZIP avant de lancer Warframe_Market_Assistant_v15_1.pyw avec Python 64 bits et Tkinter. Conserver la V14.0.1 séparément. Le menu de démarrage garde ses choix précédents. S’il est masqué, ouvrir Paramètres → Démarrage et téléchargements.

### Prix et fissures
Dans Fonctions, activer Vision. La lecture des MP reste indépendante. Les offres publiques sont partagées pendant 60 secondes par plateforme et référence entre Atlas, les estimations de stock, les reliques et Vision. Les estimations de Vision sont conservées 15 minutes. Actualiser les prix force une demande. L’affichage progresse par objet reconnu. Une erreur isolée laisse passer le suivant. Une limitation du service peut arrêter la série. Les prix sont indicatifs. Aucun achat ou choix de récompense automatique.

### OCR facultatif
Dans Maintenance au démarrage, installer puis activer Vision ONNX. Python et pip téléchargent RapidOCR 1.4.4 et ses dépendances depuis PyPI. L’installation est locale au compte Windows et à la version de Python. Aucun modèle n’est joint à l’archive. Si souhaité, installer puis activer DirectML séparément. Le moteur de reconnaissance des textes utilisé est indiqué dans Paramètres → État des modules après lecture. La reconnaissance ONNX conserve les lignes présentant un score d’au moins 0,86. Les résultats restent à vérifier, surtout pour les accents et noms proches. Avec les MP actifs, Windows identifie la scène avant le passage ONNX. Les captures ne sont pas envoyées au moteur distant. Les objets identifiés servent aux consultations Market.

### Diagnostic
Le contrôle léger s’exécute après ouverture sous Windows. Voir État des modules. Dans Paramètres → Maintenance et mises à jour, le contrôle approfondi lit les modèles sélectionnés en entier et peut prendre plusieurs minutes. La réparation concerne le chargeur WebView2 et les modèles IA. Le runtime Microsoft reste disponible dans Téléchargements. Aucune base personnelle n’est réparée automatiquement. Utiliser Diagnostic réseau pour tester la connexion.

### Publication et mises à jour
Aucun serveur ni clé d’éditeur ne sont préconfigurés. Utiliser uniquement des correctifs provenant d’un éditeur connu dont la clé publique est vérifiée indépendamment. La première clé acceptée est enregistrée dans editeur15.pub. Le gestionnaire accepte un fichier .wma ou un lien HTTPS direct sans redirection. Il vérifie la signature Ed25519, le fichier source exact, la version cible, son empreinte et la syntaxe Python avant remplacement. Un fichier .pyw.bak et son empreinte sont conservés à côté du programme. Redémarrer après installation. Si le programme ne démarre plus, conserver une copie du fichier défaillant et restaurer le .pyw.bak sous le nom du .pyw. Les mises à jour ne migrent pas les bases.

Le script editeur.py est destiné à la publication uniquement. Il nécessite cryptography 41 ou ultérieur et une clé privée Ed25519 PEM chiffrée, jamais fournie avec le programme. Il réutilise les lignes identiques du fichier précédent. Voir son aide en le lançant sans argument.

### Reproduire les tests
En complément, exécuter python test_v15.py avec cryptography 41 ou ultérieur et Pillow. Pour l’essai réel sur images synthétiques, définir WMA_OCR_TEST sur le chemin absolu du dossier contenant rapidocr_onnxruntime et onnxruntime. Sous Linux, fontconfig et DejaVu Sans sont utilisés. Les rapports joints concernent des données fictives hors jeu. Le test DirectML simule une panne du GPU.
