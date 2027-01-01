# Warframe Market Assistant • 15.5.0

[Télécharger le ZIP complet](https://github.com/leteddy1998-source/Warframe/archive/refs/heads/main.zip)

Sous Windows avec Python 3.12 et Tkinter, extraire tout le ZIP dans un nouveau dossier accessible en écriture et double-cliquer sur **Warframe.pyw**. Ce seul fichier à ouvrir assemble la version locale au premier démarrage. Ne pas télécharger le lanceur GitHub isolément.

## Contrôle obligatoire
Internet est nécessaire à chaque démarrage. WMA vérifie le catalogue signé, le numéro de version et l’empreinte du programme. Une version conforme s’ouvre directement. Une mise à jour disponible est téléchargée, vérifiée et installée. WMA se relance et contrôle le résultat avant ouverture. Si la vérification échoue, réessayer ou quitter. La vérification utilise cryptography via pip si nécessaire.

## Espace disque au démarrage
Dans Téléchargements et Maintenance, cocher des composants pour simuler le volume à télécharger et l’espace restant. Les boutons d’installation restent indépendants. Les modules communs sont dédupliqués. Voir [les hypothèses](DEMARRAGE.md).

Projet indépendant. Le rendu Windows et les superpositions en jeu restent à vérifier.
SHA-256 du programme assemblé en 15.5.0

16e94655827b71addf158a8c30ec40c8bb3151fe05d06a9c4b2090ef44a8056b

## Nouveautés 15.4
Avant ouverture de la fenêtre principale, WMA teste le stockage et initialise ou contrôle la base de l’historique. Une erreur bloque l’ouverture. Python avec Tkinter doit être installé au préalable.

La ligne Lumen affiche les fichiers locaux, la taille du pack et les téléchargements restants. Les installations détectées disparaissent des propositions. Les composants facultatifs restent accessibles via les réglages. Pour une réparation manuelle, ouvrir Maintenance.

## Nouveautés 15.5
Lumen démarre son moteur de réponse à la demande. La première réponse peut prendre plus de temps. La traduction utilise au maximum deux fils de calcul. Vision limite le parallélisme du moteur local. Les itinéraires sont calculés à la demande et les index de recherche identiques sont conservés. Le diagnostic indique la charge CPU récente du processus principal, hors moteurs externes. Les performances en jeu restent à mesurer sur Windows.
