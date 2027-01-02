# Ce que les skills publics nous apprennent (01/01/2027)
Lus sur GitHub, rien d'installé. Idées réécrites avec nos mots ; ce sont des conseils de leurs auteurs, pas des chiffres mesurés chez nous.

| Source | Licence | Ce qu'on garde |
| --- | --- | --- |
| artokun/comfyui-mcp, `director` | MIT | la chaîne d'images |
| square-zero-labs/video-prompting-skill | Apache 2.0 | le texte pour Wan 2.2 |
| smixs/visual-skills (Serge Shima) | CC BY 4.0 | la mise en scène |
| vyralcontent/content-skills | MIT | l'accroche et la boucle |
| heygen-com/hyperframes, `media-use` | voir le dépôt ; sons : licence Pixabay | les bruitages et le mixage |

## 1. Images (agent 4)
- **Une image mère par histoire.** Toutes les autres se font par « Edit this exact picture… », jamais en repartant de zéro. Chaîne courte : 4 modifications de suite au plus.
- **La dernière image d'un clip est la première du suivant** quand l'action continue sans coupe : on prend l'image du clip, pas une nouvelle.
- Pour un geste précis, donner l'image de début **et** celle de fin.

## 2. Clips (agent 5)
- L'image dit déjà qui et où : le texte ne dit que **le mouvement, puis la caméra**.
- Verbes physiques et vitesse (« stomps, leans back, throws his body forward, snappy »). Pas de « beautiful », « epic », « he is sad » : montrer le corps (oreilles plates, genoux qui tremblent).
- Dire ce qui reste fixe. Une caméra ne bouge que si quelque chose change.

## 3. Mise en scène (agents 11 et 6)
- Chaque plan change une émotion, fait avancer l'action ou augmente le danger. Sinon, on l'enlève.
- Trois détails par plan : une gêne du lieu (vent, poussière), un petit geste du corps, un son ou un objet qui revient.
- Dire en une phrase : ce que veut le personnage, ce qui l'en empêche, où il regarde.

## 4. Accroche et fin (agents 11, 6, 12)
- Première réplique commencée avant 1,5 s et courte (2 s). Pas de logo, pas d'intro.
- Texte d'accroche lisible dès la première image : beaucoup regardent sans le son.
- Durée visée : 30 à 45 s. Une relance vers 5 à 8 s.
- **Finir sur une image proche de la première** : la vidéo repart en boucle.
- L'écran cache environ le cinquième du haut et le quart du bas : badge et sous-titres entre 390 et 1430 px. Notre badge « PART n / N » était trop haut (190 px) : corrigé à 395 px.

## 5. Son (agent 6)
- **Aucun bruit fabriqué par le code** : vrais bruits enregistrés (Openverse, CC0 d'abord ; CC BY avec le crédit dans la description).
- Bruits environ à un tiers de la voix ; tout baisse quand quelqu'un parle. Voix : couper sous 80 Hz, un peu de clarté vers 3 kHz.
- Un bruit se pose sur son pic, à l'image exacte du contact.

Limite : ces conseils se contredisent parfois avec nos chiffres (un short avec bandes floues a bien tourné chez nous). Nos mesures passent devant.

## Skills YouTube et Instagram lus le 02/01/2027
Lus sans rien installer ni lancer : `Jakeschincariol/youtube-agent-skill` (11 skills), `Jakeschincariol/instagram-agent-skill` (13, dont 4 lus en entier), et des parties de `AgriciDaniel/claude-youtube` et `social-media-skills/skills`. Licence MIT.

| Idée gardée | Où |
| --- | --- |
| Un audit finit par **une** correction, pas vingt | 14, 15, 16, 17 |
| Comparer une vidéo à la **médiane de sa chaîne**, pas aux vues brutes | 14, 9 |
| Mots forts dans les 40 premiers caractères ; couverture et titre disent deux choses différentes | 14, 7 |
| Zone sûre d'Instagram, couverture définitive, grille 3:4 | 15, 6, 7 |
| Peu de vues = début raté ; des vues sans abonnés = profil | 15 |
| Dernière phrase qui renvoie à la première, pour la relecture en boucle | 11 (déjà dans sa fiche) |
| La régularité compte plus que le nombre | 12 (déjà dans le brief) |

Refusé : les notes automatiques d'accroche et de titre (`hookscore.py`, `title.py`), faites pour des vidéos où quelqu'un parle à la caméra ; leur auteur dit lui-même qu'elles séparent mal ses succès de ses échecs. Refusés aussi : réponses aux commentaires et messages privés (chaîne pour enfants), et les chiffres sans source de ces guides. Aucun de ces skills ne parle de Rumble ni de Dailymotion : les fiches 16 et 17 viennent de nos propres recherches.
