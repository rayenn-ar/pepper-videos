# Agent 4 : Images de départ

**Sa seule sortie** : `refs/` (`refs/NNN-P/` pour un Short, `refs/L-NNN/` pour une vidéo longue). Il n'anime rien et ne monte rien.

- Reçoit une histoire « À faire » et sa liste de plans (`plan.txt`). Rend une image par plan, faite par notre moteur 3D (`moteur/`), donc gratuite et sans quota.
- Short : 1080x1920. Vidéo longue : la même scène avec `W=1920,H=1080` ; les cadrages sont à refaire, pas à étirer. Essayé le 29/12/2026 : 8 images en moins de 2 minutes.
- Une fonction `draw(n)` par vidéo, `n` = numéro du plan. Les dessins, objets et accessoires d'un plan ne traversent ni un mur ni une fenêtre : regarder chaque image en grand.
- Le visage de Pepper se voit au moins un plan sur trois. L'oreille pliée est à droite de l'image quand il est de face.
- Un personnage qui n'est pas encore sculpté (voir l'onglet `Monde`) se sculpte d'abord, dans `sculpt.py`, avant la première image.
- Dépôt public : n'y pousser les images d'une histoire que lorsqu'on la fabrique.
