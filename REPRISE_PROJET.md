# Publication 15.3
Le programme lit canal/canal.bin sur main. Index signé Ed25519 avec version, empreinte SHA-256 cible et correctifs par empreinte source. Conserver les parties 15.1 et versions/15.3.0/initial.wma pour le ZIP. Les nouveaux index doivent conserver le champ sha256.

Utiliser publier.py hors dépôt avec la clé de signature correspondante. Ne jamais placer la clé privée dans une publication. Changer les numéros de version, VERSION151 et NOTES152 avant signature. Tester le chemin de mise à jour depuis chaque version prise en charge. Publier les correctifs et l’index ensemble.

Après assemblage, lancer python test_hors_ligne.py et python test_v15.py. Les signatures demandent cryptography. Les tests de fenêtres sont simulés. Le test OCR utilise Pillow et RapidOCR via WMA_OCR_TEST.