# Pepper avec des modèles libres et gratuits

Le carnet : https://colab.research.google.com/github/rayenn-ar/pepper-videos/blob/main/colab/Pepper_modeles_libres.ipynb

| Étape | Modèle | Licence | Temps mesuré le 29/12/2026 (carte T4 gratuite) |
|---|---|---|---|
| Images | FLUX.2 klein 4B | Apache 2.0 | 20 à 25 s par image |
| Mouvement | Wan 2.2 I2V 14B, début + fin | Apache 2.0 | 6,7 min pour 3 s, 4,4 min pour 2 s |
| Fluidité (16 vers 32 images/s) | RIFE 4.26 | MIT | compris |
| 1080x1920 | Real-ESRGAN general x4v3 | BSD | 30 s par clip de 3 s |

Première fois dans une session : environ 5 min de téléchargement en plus.

## Écrire un plan
Un fichier JSON, modèle : `colab/essais/trois_plans.json`.
- `images` : `nom`, `texte`, `references` (une adresse, ou le nom d'une image déjà faite), `graine`. Le même `texte` avec la même `graine` redonne la même image. `"refaire": true` pour en refaire une.
- `clips` : `nom`, `debut`, `fin` (facultative), `secondes`, `texte`.
- La description de Pepper et le style s'ajoutent tout seuls : ne pas les réécrire.

## Ce qui marche
- Partir de `modele_a` (Pepper de face, fini de film), puis l'emmener dans chaque décor.
- Image de fin = image de début + « Same picture, same place, same camera, same light. Only the kitten changed: … ». Le décor ne bouge pas d'un pixel et l'oreille reste pliée.
- Toujours donner l'image de fin, avec l'expression voulue. Sans elle, Pepper a couru très bien mais avec un air fâché.
- Un clip = une seule émotion, une seule action. « Il écoute, ses yeux bougent, il cligne, puis il sourit, la lumière danse » a donné des yeux qui brillent et une oreille qui se dresse au milieu.
- Le modèle rapide (4 pas) n'écoute pas la liste des choses interdites : tout dire de façon positive (« big round wide open eyes », « both ears keep their shape »).
- Un sourire : bouche fermée, le plus sûr. Bouche ouverte : préciser « only a small pink tongue visible, no teeth ». Sinon il a des crocs.
- Éviter Pepper de dos : la queue sort mal.
- Regarder toutes les images avant de lancer les clips : une image coûte 20 s, un clip 7 min.

## Écrire le mouvement (guide Wan 2.2 et nos essais)
Texte d'un clip = **un geste + un mouvement de caméra + ce qui reste fixe**. Ne pas redécrire Pepper ni le décor : l'image les donne.
- Geste : départ, chemin, arrivée, vitesse (« slowly », « snappy »), poids (« bouncy, weighty »). Un seul par clip.
- Caméra, un seul verbe : `slow dolly-in`, `pull back`, `pan`, `tilt`, `orbit`, `static`.
- Fixe : « the lighthouse stays still », « his face stays visible ».
- Le texte ne contredit jamais l'image de début ni celle de fin.
- Vie du décor en petit : lanterne, brume, herbe, écharpe.
- Deux clips qui se suivent sans coupe : la dernière image du premier est la première du second.

## Monter
- Varier : plan large, moyen, gros plan. Jamais deux fois le même cadrage de suite.
- Couper **pendant** le geste, pas après. Coupe franche d'abord ; fondu seulement pour un changement de temps ou de lieu.
- Garder le sens de la marche d'un plan à l'autre.
- Bruitage sur le geste, pas à côté ; musique plus basse sous la voix.
- Le plan complet s'écrit et se vérifie avant de lancer la carte, puis le script l'exécute sans Claude.

## Limites
- La carte gratuite n'est pas garantie et sa limite n'est pas publiée. Refus = `python3 scripts/outil_du_jour.py --panne wan22-colab`, et on passe à l'outil suivant. Jamais un deuxième compte.
- Quand il saute, son oreille pliée se soulève un instant, puis retombe (plan 1 de l'essai).
- **La session efface tout quand elle se ferme, et la carte gratuite peut être coupée sans prévenir** (30/12/2026, 00:53 : 57 images et 12 clips perdus, rien n'avait été téléchargé). Règle : `files.download` après chaque lot de 30 images et après chaque clip, jamais à la fin. Images de tous les Shorts d'abord : `monter` marche sans clip.
- Dépôt public : n'y mettre le plan d'une histoire que lorsqu'on la fabrique.
