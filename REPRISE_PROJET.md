# Maintenance du canal officiel

Le client lit canal/canal.bin via raw.githubusercontent.com sur main. Le fichier est un index signé Ed25519. Les correctifs portent le nom de leur empreinte SHA-256 suivi de .wma. Le fichier versions/15.2.0/initial.wma doit rester disponible pour le premier lancement du ZIP. Ne pas modifier les neuf parties V15.1.

Préparer la version suivante en actualisant VERSION151, les libellés de version et NOTES152. Garder la clé publique OFFICIAL152. Tester avant publication et signer avec la clé correspondante hors du dépôt. Publier avec publier.py pour chaque version source prise en charge en conservant les octets exacts. Mettre les correctifs et l’index en ligne ensemble. Les nouveaux commits non signés ne constituent pas une mise à jour. Ne jamais déposer une clé privée dans GitHub ou le chat.

Après le premier lancement, python test_hors_ligne.py et python test_v15.py vérifient le programme assemblé. Les tests de signature demandent cryptography et les tests OCR nécessitent les modules correspondants. Les tests d’interface simulent les widgets.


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

