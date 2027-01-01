# Maintenance du canal officiel

Le client lit canal/canal.bin via raw.githubusercontent.com sur main. Le fichier est un index signé Ed25519. Les correctifs portent le nom de leur empreinte SHA-256 suivi de .wma. Le fichier versions/15.2.0/initial.wma doit rester disponible pour le premier lancement du ZIP. Ne pas modifier les neuf parties V15.1.

Préparer la version suivante en actualisant VERSION151, les libellés de version et NOTES152. Garder la clé publique OFFICIAL152. Tester avant publication et signer avec la clé correspondante hors du dépôt. Publier avec publier.py pour chaque version source prise en charge en conservant les octets exacts. Mettre les correctifs et l’index en ligne ensemble. Les nouveaux commits non signés ne constituent pas une mise à jour. Ne jamais déposer une clé privée dans GitHub ou le chat.

Après le premier lancement, python test_hors_ligne.py et python test_v15.py vérifient le programme assemblé. Les tests de signature demandent cryptography et les tests OCR nécessitent les modules correspondants. Les tests d’interface simulent les widgets.