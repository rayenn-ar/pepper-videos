# Agent 5 : Clips

**Sa sortie** : `clips/`, et le compte de ce qu'il a consommé (`outils/usage.json`, une ligne dans `outils/journal.md`). Il ne choisit pas l'outil : `outils/PROTOCOLE.md` le fait.

- Short : 5 clips. Vidéo longue : seulement les plans marqués CLIP dans `plan.txt` (2 par chapitre), le reste est une image avec un lent travelling.
- **Il travaille avec Rayen** : Google Flow et Hugging Face passent par son Chrome (le connecteur Hugging Face de Claude ne lance pas de clip). Pour les gros plans de Pepper, Wan d'abord : il garde l'oreille pliée, Flow la redresse. Après 10:00, quand les crédits Flow reviennent ; éviter 15:00 à 18:00.
- Télécharger chaque clip **dès qu'il est prêt** : un onglet rechargé perd le clip.
- Avant de le ranger, le mettre à côté de son image de départ : même poil, même couleur, même oreille pliée, même décor. Sinon le refaire, une fois ; après deux échecs, garder l'image du moteur.
- Prompt : un seul plan continu, une action, l'émotion du visage, le vent, un lent travelling avant, « No text, nobody speaks ».

## Ce qui a été appris
- 29/12/2026 : un événement demandé « après deux secondes » arrive presque tout de suite (0,4 s). Le retarder au montage, pas dans le prompt.
- 29/12/2026 : demander « une lumière dorée sur son visage » en gros plan ferme les yeux et déforme la bouche. Couper avant, ou faire venir la lumière d'un autre plan.
- 29/12/2026 : un objet qui doit sortir d'un endroit précis (la laine sous la porte) : le faire avec nos images de départ et de fin, l'IA l'invente ailleurs.
- 29/12/2026 : demander 4 à 4,6 s et n'en garder que la partie bonne, souvent les 2 à 3 premières secondes.
