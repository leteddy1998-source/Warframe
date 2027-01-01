# Réception des versions au lancement

Cette V15.1 doit être installée une fois. Le canal est inactif à la livraison. L'application utilise une adresse HTTPS et une clé publique vérifiée indépendamment. Aucun identifiant GitHub ne doit être enregistré dans l'application.

## Publication à configurer une fois
Le modèle publication.yml.example est désactivé. L’hébergement GitHub Pages peut rendre les correctifs publics et permettre de reconstituer le code. Obtenir l'accord du propriétaire avant toute diffusion. Utiliser un dépôt dédié sans site existant. Protéger la branche main et l’environnement github-pages, réserver les modifications à l’éditeur et protéger les fichiers de publication. Conserver les secrets hors du dépôt et du chat.

Dans ce dépôt, placer assembler.py, publier.py et editeur.py à la racine. Conserver dans versions/ les .pyw validés après la V15.1 (la V15.1 est assemblée depuis ses neuf parties), chacun avec un nom unique et ses octets exacts. Définir *.pyw -text dans .gitattributes avant ajout. Configurer Pages avec GitHub Actions. L’éditeur doit disposer d’une clé Ed25519 PEM chiffrée et conserver une copie hors ligne. Configurer les secrets d’environnement WMA_SIGNING_KEY (PEM) et WMA_SIGNING_PASSWORD (phrase secrète). Fournir uniquement la clé publique hexadécimale aux utilisateurs. Après validation, copier le modèle dans .github/workflows/publication.yml et lancer la première publication. Les ajouts ultérieurs dans versions/ sur main déclenchent la préparation et la diffusion des correctifs. Ce modèle n’a pas été exécuté sur GitHub.

Alternative sur hébergement HTTPS direct, lancer python publier.py cle.pem nouvelle.pyw diffusion anciennes1.pyw anciennes2.pyw puis publier les .wma avant canal.bin. Ne jamais publier la clé privée.

## Dans WMA
Paramètres → Maintenance et mises à jour → Mises à jour → Configurer la recherche au lancement. Saisir une fois l’URL du dossier de diffusion et la clé publique de confiance. La source est enregistrée après vérification. La recherche est indépendante de la visibilité de l’accueil. Accepter l’installation puis fermer et relancer l’application. Un refus reporte la proposition au prochain démarrage. En cas d’erreur réseau la recherche automatique reste silencieuse. Utiliser Rechercher maintenant pour le diagnostic.
