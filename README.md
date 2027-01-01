# Warframe Market Assistant • 15.9.2

[Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip)

Sous Windows avec Python 3.12 et Tkinter, extraire tout le ZIP dans un nouveau dossier accessible en écriture et double-cliquer sur **Warframe.pyw**. Ce seul fichier à ouvrir assemble la version locale au premier démarrage. Ne pas télécharger le lanceur GitHub isolément.

## Utiliser la version 15.9.2

La capture automatique de l’écran est supprimée. Les outils sont dans la fenêtre principale.

- **Stock** — Ouvre une image ou colle une capture avec le bouton Coller. Chaque nouvelle quantité remplace la lecture précédente pour le même objet. Les objets absents de la capture restent enregistrés. Confirme les lignes marquées d’un point d’interrogation. Un nom seul ne donne aucune quantité disponible.
- **Actualiser les ventes** — Connecte ton compte Market pour lire tes annonces personnelles. Les ventes masquées et les composants des sets réservent des unités. Utilise les filtres En vente, Pas en vente et Reste à vendre. Les exemplaires protégés et l’option Garder 1 réduisent le disponible.
- **Fissures et outils** — Ouvre ou colle une capture des récompenses. Compare les ventes suggérées, les offres d’achat ou les ducats. Les récompenses proposées ne sont pas ajoutées au stock. L’onglet AlecaFrame permet de lier le relevé des reliques.

Les anciennes notes ci-dessous décrivent des versions antérieures.

## Contrôle obligatoire
Internet est nécessaire à chaque démarrage. WMA vérifie le catalogue signé, le numéro de version et l’empreinte du programme. Une version conforme s’ouvre directement. Une mise à jour disponible est téléchargée, vérifiée et installée. WMA se relance et contrôle le résultat avant ouverture. Si la vérification échoue, réessayer ou quitter. La vérification utilise cryptography via pip si nécessaire.

## Espace disque au démarrage
Dans Téléchargements et Maintenance, cocher les composants à installer pour estimer le volume à télécharger et l’espace restant. Les boutons d’installation restent indépendants. Les modules communs sont dédupliqués. Voir [les hypothèses](DEMARRAGE.md).

Projet indépendant. Le rendu Windows et les superpositions en jeu restent à vérifier.
SHA-256 du programme assemblé en 15.9.2

bad8f993cb08da53474f914424c4ec2cbe263d88033c46d14647fb703f96aeed

## Nouveautés 15.4
Avant ouverture de la fenêtre principale, WMA teste le stockage et initialise ou contrôle la base de l’historique. Une erreur bloque l’ouverture. Python avec Tkinter doit être installé au préalable.

La ligne Lumen affiche les fichiers locaux, la taille du pack et les téléchargements restants. Les installations détectées disparaissent des propositions. Les composants facultatifs restent accessibles via les réglages. Pour une réparation manuelle, ouvrir Maintenance.

## Nouveautés 15.5
Lumen démarre son moteur de réponse à la demande. La première réponse peut prendre plus de temps. La traduction utilise au maximum deux fils de calcul. Vision limite le parallélisme du moteur local. Les itinéraires sont calculés à la demande et les index de recherche identiques sont conservés. Le diagnostic indique la charge CPU récente du processus principal, hors moteurs externes. Les performances en jeu restent à mesurer sur Windows.

## Nouveautés 15.6
Maintenance indique la charge CPU récente de WMA et des processus enfants associés sous Windows, ou du processus principal seul en cas de repli. La fenêtre affiche les moyennes sur les cinq dernières minutes hors réponses IA, après 30 secondes par catégorie. Rouvrir le diagnostic pour actualiser. La lecture Vision ralentit si la charge augmente. Le préchargement des images réduit sa file en arrière-plan. Les objectifs de 5 % au repos et 10 % en jeu restent à vérifier sur la machine cible.


## WMA 15.7
Coche les composants puis clique sur Installer et continuer. Confirme les demandes des installateurs. Les étapes non détectées restent sélectionnées. AlecaFrame inclut Overwolf. La configuration du connecteur privé demande un accès développeur distinct. Pour WebView2, termine sur la page Microsoft puis relance la vérification. Pour Lumen, Ctrl + H donne accès aux conversations. Les suggestions sont limitées à trois propositions distinctes.

## WMA 15.7.1
Les téléchargements Overwolf et AlecaFrame compressés en gzip sont décompressés avant le contrôle de signature Windows. Sélectionne AlecaFrame avec Overwolf pour installer les deux ensemble.

## WMA 15.7.2
Vision utilise RapidOCR 3 pour Python 3.13 et 3.14. Les dépendances de DirectML sont complétées et les erreurs pip sont détaillées. La résolution des paquets a été testée pour Windows x64. La reconnaissance et le GPU restent à vérifier sur la machine cible.

## WMA 15.7.3
Sous Python 3.15 Windows AMD64, l’installation de Vision télécharge Python 3.14.11 embarqué depuis python.org et vérifie son empreinte SHA-256. Seul Vision utilise cette copie privée. Dans Maintenance, coche Vision ONNX et DirectML puis clique sur Installer et continuer. Active les modules après installation. Résolution des dépendances testée pour Windows x64, exécution Windows à confirmer.

## WMA 15.8.0
Choisis Paramètres → Modules pour gérer les fonctions de WMA. La recherche et les filtres aident à retrouver les modules actifs, désactivés et à configurer. Suspendre AlecaFrame conserve le jeton du profil. Le connecteur privé reste soumis aux autorisations Overwolf. Les traductions locales et Internet se règlent séparément. Les tâches en cours peuvent se terminer. Les contrôles essentiels au lancement restent obligatoires.

## WMA 15.8.1
Dans Fusion, colle le jeton public AlecaFrame avec droit Relics ou un lien officiel contenant token ou publicToken. WMA valide le nouveau lien avant de remplacer la liaison précédente. Le signal du connecteur privé Lumen Journal est distinct de la présence du client Overwolf et de la synchronisation AlecaFrame.

## WMA 15.9.0

Le connecteur privé Overwolf est retiré. AlecaFrame conserve son client Overwolf. Dans Vision → Fusion, relier un lien public avec accès Relics. WMA lit les reliques toutes les dix minutes en arrière-plan sur le profil actif. Actualiser permet une lecture immédiate. La date indique la dernière lecture réussie du serveur. Les pièces Prime et les choix de fissures utilisent toujours les fonctions locales de Vision.

## WMA 15.9.1

Une entrée manquante dans la réponse AlecaFrame déclenche un avertissement. Les entrées valides restent visibles et un relevé complet déjà enregistré est conservé. Pour Vision, afficher chaque page de l’inventaire en jeu quelques secondes. Les lectures avec un point d’interrogation doivent être confirmées dans Stock avant utilisation pour la vente.
