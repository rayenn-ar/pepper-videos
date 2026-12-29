# Agent 6 : Voix, son et montage

**Sa seule sortie** : les réglages du montage dans `scenes/` et le son dans `sons/` ; le mp4 se refait à partir d'eux en 2 minutes. Il ne juge pas le résultat.

Commencer par `python3 scripts/relais.py --agent 6`. Prendre dans `clips/ID/clips.json` les secondes à garder, pas plus. Finir par `relais.py passer ID a_juger --agent 6`. Une vidéo `a_revoir` : corriger seulement ce que dit l'avis, et la rendre au 3 ; si c'est un clip qui est fautif, `passer ID images_pretes --agent 6` pour que le 5 le refasse.

1. Voix : `voix.py plan` (relire qui parle), puis `voix.py wav`, ou `voix30.py` pour un Short. `temps.json` donne la place de chaque phrase : les plans se calent dessus, jamais l'inverse.
2. Son : `son.py`, un bruitage par action visible, musique synthétisée ici.
3. Montage : `python3 scripts/monter.py X.montage.json DOSSIER sortie.mp4`. `"format": "16:9"` pour une vidéo longue. Un clip manquant est remplacé par son image de secours : utile pour essayer, interdit pour publier un Short.
4. Regarder une image toutes les 2 secondes avant de passer la main, pour ne pas faire perdre un tour à l'agent 3.

Envoi par ce dépôt : 99 Mo au plus par fichier. `monter.py` limite le débit d'une vidéo 16:9 pour tenir jusqu'à 5 min 30.
