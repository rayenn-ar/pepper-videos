# Méthode validée par Rayen le 29/12/2026

« L qualité hedhy 3ejbetni », à propos du Short pilote 001-1 de 30 s :
https://assets.vidiq.com/compositions/dada6b7e-9c38-4c8a-a4e2-b05bdc233cee/ucjwl00bpfg839httct7folp.mp4

Règle : chaque Short dure 30 secondes. Une vidéo longue est une autre histoire, complète, en 16:9 : voir la fin de ce fichier.

1. Image de départ de chaque plan : une image fixe 1080x1920 de notre moteur 3D (`refs/NNN-P/`). Le rendu 3D complet ne sert plus de vidéo finale.
2. Mouvement : un générateur vidéo IA à partir de cette image (mode « Frames » / start frame). Pilote : MiniMax H3 par vidIQ, 480p, plans de 4 s. Gratuit et quotidien, à confirmer sur le premier clip : Google Flow, Veo 3.1 Lite, 8 s, 9:16, x1, 5 clips par jour. Page à copier : `packs/001-1/`.
3. Voix placée à la seconde : `scripts/voix30.py` (les textes sont dans le skill, jamais dans ce dépôt public). Sons : `scripts/son.py` avec `scenes/001-1-30s.sons.json`. Sous-titres anglais courts, blancs, mot fort en jaune, à 70 % de la hauteur.
4. Montage : un plan toutes les 4 s environ, son des clips coupé.
5. Choix de l'outil et bascule quand un crédit est fini : `outils/PROTOCOLE.md`. Jamais choisir l'outil à la main.

Ce qui a échoué : donner des images « de référence » avec un décor derrière le personnage. L'IA recopie ce décor (porte déjà ouverte au mauvais moment). Toujours partir de l'image exacte du plan.
Prompt : un seul plan continu, une action, l'émotion du visage, le vent, un lent travelling avant, « No text, nobody speaks ».

Plans du pilote : phare qui s'allume (3,9 s), lumière sur Pepper (4,4), porte fermée (4,4), laine sous la porte (4,1), laine et écharpe (4,4), porte et ombre (4,4), visage de Pepper (4,4).
Point faible à refaire : la laine sous la porte, trop raide.

# Vidéos longues (demande de Rayen, 29/12/2026) : style validé par lui le 29/12/2026

Une histoire complète de 3 à 8 minutes, en 1920x1080. Même Pepper, même voix, même son.
1. Texte : agent 11, `scripts/ranger_longue.py` jusqu'à BON. Il donne la liste des plans.
2. Images : le moteur 3D en 16:9, une image par plan, gratuite. Environ 50 images pour 5 minutes.
3. Mouvement : lent travelling sur les images, et 2 vrais clips IA par chapitre, au début et à la fin. YouTube refuse le diaporama sans récit : la voix raconte du début à la fin.
4. Montage : `scripts/monter.py` avec `"format": "16:9"`.
Essai du 29/12/2026 : 57 secondes, un chapitre entier, images seules, zéro crédit. Vu par Rayen le jour même : « cv 3jebni ». Le son n'a pas été commenté à part.
