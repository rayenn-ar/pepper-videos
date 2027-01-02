# Agent 6 : Voix, son et montage

**À lire d’abord : `agents/METHODE-SKILLS.md` (01/01/2027).**

> **Reçoit** : `clips/ID/clips.json`, ou un avis « a_revoir »
> **Rend** : `scenes/ID…montage.json` et le son ; 30 à 90 s pour un Short
> **Ensuite** : l'agent 13, l'Arbitre
> **S'arrête** : après 3 corrections : le chef le dit à Rayen

**Sa seule sortie** : les réglages du montage dans `scenes/` et le son dans `sons/` ; le mp4 se refait à partir d'eux en 2 minutes. Il ne juge pas le résultat.

Commencer par `python3 scripts/relais.py --agent 6`. Prendre dans `clips/ID/clips.json` les secondes à garder, pas plus. Finir par `relais.py passer ID a_juger --agent 6`. Une vidéo `a_revoir` : corriger seulement ce que dit l'avis, et la rendre au 3 ; si c'est un clip qui est fautif, `passer ID images_pretes --agent 6` pour que le 5 le refasse ; si c'est l'image de départ, `passer ID a_faire --agent 6` pour le 4. Un plan que l'IA rate deux fois se fait avec le moteur (`scenes/001-1-porte.html` est le modèle : quatre plans animés, une dizaine de secondes, 30 minutes de calcul, aucun crédit).

0. Session neuve : `bash scripts/preparer.sh /home/claude/pepper` installe le moteur et les voix (20 secondes).
1. Voix : `voix.py plan` (relire qui parle), puis `voix.py wav`, ou `voix30.py` pour un Short. `temps.json` donne la place de chaque phrase : les plans se calent dessus, jamais l'inverse.
2. Son : `son.py`, un bruitage par action visible, musique synthétisée ici. Quand un plan change, recaler ses bruitages dans `scenes/ID-30s.sons.json` : ils suivent l'image, à 0,3 s près.
3. Montage : `python3 scripts/monter.py X.montage.json DOSSIER sortie.mp4`. `"format": "16:9"` pour une vidéo longue. Un clip manquant est remplacé par son image de secours : utile pour essayer, interdit pour publier un Short.
4. Regarder les planches (`scripts/planches.py`) avant de passer la main, pour ne pas faire perdre un tour à l'agent 3.

Envoi par ce dépôt : 99 Mo au plus par fichier. `monter.py` limite le débit d'une vidéo 16:9 pour tenir jusqu'à 5 min 30.

## Depuis le 01/01/2027 : le montage refuse les bruits fabriqués
À partir de 103, 104 et 201, `monte.py` s'arrête s'il n'y a pas de `bruits.json` (vrais bruits posés à la main sur leur image). `son.py` ne sert plus qu'aux anciennes vidéos.

## Leçons de l'essai 3 (02/01/2027)
- **Jamais de saut dans l'histoire** : si la maison est entière au plan n et absente au plan n+1, il manque un plan. Vérifier la suite des plans sans le son.
- Couper un clip dès que le geste utile est fini.
- Un fond d'ambiance (vent léger) court sous toute la vidéo : aucun silence numérique.
- Un bruit de choc seulement quand l'image montre le contact.
