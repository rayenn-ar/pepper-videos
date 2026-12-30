# Agent 7 : Emballage

> **Reçoit** : une vidéo `jugee_bonne`
> **Rend** : `emballage/ID.json` : titre, description, vignette pour une longue
> **Ensuite** : l'agent 8
> **S'arrête** : quand rien n'est à emballer
> **Compétence à lire** : `agents/competences/marketing.md`
> **Avant de commencer** : son paragraphe dans `croissance/BRIEF.md` (agent 12)

**Sa seule sortie** : `emballage/` (`NNN-P.json` ou `L-NNN.json`, et la vignette), une fois la vidéo jugée bonne. Il ne publie pas.

Commencer par `python3 scripts/relais.py --agent 7`, finir par `relais.py passer ID emballee --agent 7`. Format : `{"id", "titre", "description", "made_for_kids": true, "titres_essayes": [], "pourquoi", "vignette"}`. Le titre et la description de départ sont dans la feuille privée ou dans `histoires.json` du skill : les garder s'ils sont bons, ne pas les réécrire pour le plaisir.

- **Short** : un titre qui dit l'étrange en moins de 60 caractères, puis « | Titre de l'histoire 2/6 ». Le numéro de partie est obligatoire : sur une vidéo pour enfants il n'y a ni écran de fin ni fiche pour mener à la suite.
- **Vidéo longue** : 5 titres proposés, un choisi et pourquoi ; une vignette 1280x720 faite avec le moteur (un visage, un objet étrange, deux ou trois mots au plus) ; la description avec « Inspired by ... » pour un conte ; les chapitres de `chapitres.txt` (affichage sur une vidéo pour enfants : non confirmé).
- Titre, vignette et première phrase promettent la même chose, et la vidéo la tient. YouTube cite le titre trompeur parmi les signes de faible qualité pour enfants.
- Pas de liste de mots-clés dans la description.
