# Agent 4 : Images de départ

**À lire d’abord : `agents/METHODE-SKILLS.md` (01/01/2027).**

> **Reçoit** : une vidéo `a_faire`
> **Rend** : `refs/ID/` : une image par plan et `plan.json`
> **Ensuite** : l'agent 5
> **S'arrête** : deux Shorts d'avance prêts
> **Avant de commencer** : son paragraphe dans `croissance/BRIEF.md` (agent 12)

**Sa seule sortie** : `refs/ID/` : une image par plan, et `plan.json` pour l'agent 5. Il n'anime rien et ne monte rien.

Commencer par `python3 scripts/relais.py --agent 4`, finir par `relais.py passer ID images_pretes --agent 4`. Modèle : `refs/001-1/plan.json`. Pour chaque plan : `n`, `image`, `image_fin` s'il y en a une, `duree`, `mouvement` (`clip` = l'IA anime ; `nous` = image avec travelling ou petit script), `prompt`.

- Reçoit une histoire « À faire » et sa liste de plans (`plan.txt`). Rend une image par plan, faite par notre moteur 3D (`moteur/`), donc gratuite et sans quota.
- Short : 1080x1920. Vidéo longue : la même scène avec `W=1920,H=1080` ; les cadrages sont à refaire, pas à étirer. Essayé le 29/12/2026 : 8 images en moins de 2 minutes.
- Dans une session neuve, installer le moteur d'abord : `bash scripts/preparer.sh /home/claude/pepper` puis `cp scenes/*.html /home/claude/pepper/` (20 secondes, essayé le 29/12/2026). Une image d'essai : `cd /home/claude/pepper && node cap.cjs "001-3.html?w=540" 8123 1` écrit `s_1.jpg`.
- Lire `moteur/LISEZMOI.md` : ce qui existe déjà, et les gestes prêts.
- Laisser vide la bande du sous-titre (de 66 à 76 % de la hauteur) et les 15 % du bas.
- Une fonction `draw(n)` par vidéo, `n` = numéro du plan. Les dessins, objets et accessoires d'un plan ne traversent ni un mur ni une fenêtre : regarder chaque image en grand.
- Le visage de Pepper se voit au moins un plan sur trois. L'oreille pliée est à droite de l'image quand il est de face, à gauche quand il est de dos ; de dos, le cadrer assez près et assez droit pour qu'on voie la pointe retomber.
- Regarder chaque image en grand avant de la rendre : le 29/12/2026, un disque pâle sur la tête de Pepper est passé jusqu'à la vidéo finie (défaut du flou dans `moteur/film.js`, corrigé).
- Un personnage qui n'est pas encore sculpté (voir l'onglet `Monde`) se sculpte d'abord, dans `sculpt.py`, avant la première image.
- Dépôt public : n'y pousser les images d'une histoire que lorsqu'on la fabrique.

## Écrire les prompts
- 9 à 12 plans pour 30 s, 2 à 4 s chacun, calés sur les phrases de la voix ; 5 ou 6 en `clip`, les autres en `nous`. Une émotion par plan. Un prompt décrit une seule action, simple et lente. Ne rien demander « après deux secondes » : l'IA le fait tout de suite.
- Un objet qui doit sortir d'un endroit précis, une porte qui doit rester fermée, un détail qui compte pour l'histoire : `mouvement: nous`, avec une image de début et une image de fin.
- Gros plan : pas de forte lumière sur le visage, pas d'yeux baissés, pas de clignement demandé.

## Personnages (Rayen, 30/12/2026)
**Pepper n'est pas obligatoire.** L'histoire choisit ses personnages, pas l'inverse. Pour chaque nouvelle histoire, se demander d'abord : qui la raconte le mieux ? Un vieux pêcheur, une gazelle, un robot, une petite fille : tout est permis si c'est notre dessin. Fiche avant la première image : allure, couleurs, un détail unique, caractère, voix. Garder Pepper seulement s'il sert l'histoire, ou dans les 100 histoires écrites pour lui. Jamais un personnage connu d'un studio.
Dans le plan Colab : `"pepper": false` pour toute image sans lui, sinon sa description se mélange au nouveau personnage.

## Leçons de l'essai 3 (02/01/2027)
- **Un objet qui revient (porte, maison) garde le même dessin dans tous les plans** : joindre son image à chaque demande Gemini.
- Taille vraie : la porte est plus haute que le loup. Un loup plus grand que la porte frappe le toit.
- Ce que le personnage touche se voit en entier, et rien ne sort du cadre (queue, mains).
