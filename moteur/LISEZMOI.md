# moteur/ : ce que notre moteur sait faire

À lire par l'agent 11 avant d'écrire et par l'agent 4 avant de dessiner. Tout le reste est à construire : une histoire en demande au plus un nouveau.

- **Lieux** : la colline la nuit (herbe, chemin de pierres, barrière, rochers, lanternes, mer et village au loin), le phare dehors (porte qui s'ouvre, lampe, faisceau), le phare dedans (escalier en colimaçon, murs de pierre, fenêtre avec la lune, corde, rampe), une ombre sur un mur ou dans une porte.
- **Personnages sculptés** : Pepper, Olive, Zuzu.
- **Objets** : lanterne, bougie et sa fumée, traces de pattes mouillées, morceau de laine (`scenes/001-1-laine.html`), coffre vert, enveloppes, lettre (`scenes/001-3.html`).
- **Lumière et temps** : la nuit, la lune, une lumière chaude. Pas de jour, pas de pluie, pas de neige.
- **À sculpter** : Grandma Plum, Flint, Biscuit, Moss, et tout personnage nouveau.

## Pour dessiner plus vite
- Essais avec `?w=540` : 1 à 4 secondes par image. 1080 seulement à la fin, 720 pour une vidéo.
- Faire tenir un objet : la fonction `vise` de `scenes/001-3.html` pose une patte à un point précis.
- Bouche triste : `bouche` dans `scenes/001-3.html`.
- Oreille pliée qui frémit : `oreille` dans `scenes/001-1-bouts.html`.
- Un objet qui revient d'une partie à l'autre se copie depuis la scène où il est né ; le noter ci-dessus.
- La maison de Pepper, telle que dessinée en 001-3 : murs blancs, toit rouge, une cheminée, une fenêtre jaune, un chemin. Elle doit revenir pareille.

## Film complet (30/12/2026)
- `film.py ID` : lit la ligne de temps de l'histoire (`lignes.py`, privé), calcule les images à 24 par seconde sur 2 processus, reprend où il s'est arrêté.
- `colle.py ID` : joint les morceaux plan par plan, sans inventer d'image.
- `capt.cjs`, `post24.py` : une liste de secondes en entrée, un mp4 en sortie.
- La vie dans chaque plan : respiration, balancement, gestes quand la bouche parle, vent sur l'écharpe, lumière qui tourne.
