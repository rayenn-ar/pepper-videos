# Plan proposé à Rayen le 29/12/2026 (attend son « ey »)

But : histoires de 30 min et plus, outils libres, le moins de jetons Claude possible.

## Principe
Claude écrit et juge. Les scripts et Colab fabriquent. Aucun nouvel agent Claude.
- Claude, 3 rôles : Auteur (histoire + plan JSON), Contrôle (une planche par vidéo), Chef (une fois par semaine).
- Scripts, sans jeton : images, clips, voix, image animée, montage et sous-titres, contrôle technique.
- Rayen : « Tout exécuter », regarder, dire « ey ».
- Ne pas surveiller Colab par captures d'écran : lancer, revenir à la fin.

## Calcul pour 30 min (mesures du 29/12/2026, carte T4 gratuite)
- Tout en clips : 600 clips de 3 s x 6,7 min = 67 h de carte. Impossible en gratuit.
- Mélange : 225 images de 8 s (environ 1 h 25) + 20 clips de 3 s (environ 2 h 15) = environ 3 h 40, en plusieurs sessions.
- 30 min = 6 chapitres de 5 min. Un chapitre par session, puis assemblage.

## Ordre
1. Carnet complet (essayer d'abord `kajisho5/ffmpeg-skill` pour sous-titres et montage, voir `outils/skills-github.md`) : voix (Kokoro à essayer), image animée, sous-titres, montage, contrôle, reprise après coupure.
2. Preuve : refaire le Short 001-1 d'un seul clic.
3. L-001 (5 min 20, texte accepté) comme premier chapitre.
4. Première histoire de 30 min : 6 chapitres.
5. Chef hebdomadaire au lieu de quotidien.

## Demandes de Rayen, 29/12/2026, 22:29
- Contrôle final avant publication : agent 3 + `scripts/controle_final.py`. Fait.
- Vidéo prête rangée dans le dossier de son histoire, Rayen publie : `--ranger`. Fait, sert dès la prochaine vidéo.
- Comprendre le peu de vues et améliorer : agent 9, « Le diagnostic ». Fait.
- Skills de GitHub : `outils/skills-github.md`.
