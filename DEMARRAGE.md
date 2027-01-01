# Estimation du stockage

Les volumes réseau de référence sont ceux de paquets Windows x64, Python 3.12. Les budgets ne constituent pas une mesure de la taille définitive. Les composants tiers peuvent télécharger d’autres fichiers et utiliser un autre disque.

| Composant | Référence réseau | Budget sur disque |
|---|---:|---:|
| Français local | 106 Mo | 240 Mo |
| Vision ONNX | 104 Mo | 310 Mo |
| DirectML seul | 25 Mo | 85 Mo |
| Overwolf | 228 Mo pour le pack complet 0.319.0.7 | 1 Go |
| AlecaFrame en plus | 3 Mo pour l’installateur, suite variable | 250 Mo |
| WebView2 | 295 Mo pour le pack x64 | 1 Go |

Qwen utilise le manifeste des modèles, l’option CUDA et les fichiers déjà présents. Le calcul concerne le disque des données WMA, hors fichiers temporaires et caches. Les mesures locales peuvent inclure des données partagées.

Le pack Lumen avec recherche locale représente environ 7,94 Go, ou 8,74 Go avec CUDA, avant les dépendances facultatives, l’extraction et les caches. L’estimation utilise les modèles du profil actif, les archives portables, les fichiers partiels et l’espace libre du disque des données. Les fichiers déjà présents ne sont pas déduits une seconde fois de l’espace libre. L’identification rapide utilise les emplacements et tailles de fichiers connus. Le contrôle complet des empreintes est disponible en maintenance.