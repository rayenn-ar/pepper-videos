# L'orchestre

L'orchestrateur est Claude, dans la conversation avec Rayen. Il lit ce fichier, donne le travail aux agents, vérifie ce qu'ils rendent et parle à Rayen. Les agents ne se parlent pas entre eux : ils lisent et écrivent des fichiers dans ce dépôt, pour que tout reste entre deux conversations.

## Lancer un agent
1. Lui donner sa fiche (`agents/NN-nom.md`), la mission du jour et les fichiers à lire.
2. Il travaille seul et écrit son résultat dans son dossier.
3. L'orchestrateur vérifie le résultat avant de s'en servir, surtout les points que l'agent signale comme fragiles.
4. Ce qui a été appris est ajouté à la fiche de l'agent : c'est comme cela que l'équipe s'améliore.

## Règles pour tous
- Rien ne devient public sans le « ey » de Rayen pour cette vidéo précise.
- Aucun mot de passe, aucune clé, aucun texte d'histoire à venir dans ce dépôt : il est public.
- Celui qui fabrique ne contrôle pas son propre travail.
- Un fait non vérifié est écrit « non confirmé ».

## Les agents
| N° | Agent | Fiche | Écrit dans | État |
| --- | --- | --- | --- | --- |
| 1 | Chercheur d'outils vidéo | `01-chercheur-outils.md` | `outils/` | actif, tous les jours à 20:36 |
| 2 | Search Stories | `02-search-stories.md` | feuille privée, onglet `Search Stories` | actif, tous les jours à 08:40 |
| 3 | Responsable qualité | `03-qualite.md` | `qualite/` | à programmer |
| 8 | Fabrication et publication | `08-publication.md` | `clips/`, `statut.json` | éteint, à ne pas allumer tout de suite |

Rayen a son propre programme de 11 agents. Les 8 autres places seront remplies avec lui, à partir de ce programme.

## Qui juge quoi
L'agent 3 est le seul à donner un verdict : sur une histoire avant qu'elle soit fabriquée, sur une vidéo avant qu'elle parte, et sur ce que les chiffres ont confirmé. Les agents 1 et 2 proposent ; ils ne se valident pas eux-mêmes.
