# L'orchestre

Deux lignes, qui ne se mélangent pas :
- **Ligne S, histoires en Shorts** : une histoire complète découpée en parties de 30 à 60 s, 9:16. Il y en a déjà 100 (6 parties chacune), plus celles de l'onglet `Search Stories`. Le nombre de parties est libre : ce qu'il faut pour que l'histoire soit finie.
- **Ligne L, vidéos longues** : une histoire complète en une seule vidéo, 16:9, 3 à 8 minutes. Une autre histoire, pas un collage des Shorts.

L'**agent père** est le chef d'orchestre (agent 0) : il donne le travail, vérifie la pièce et appelle le suivant. Les autres ne se parlent pas : chacun laisse sa pièce dans la feuille privée ou dans ce dépôt, et un script la vérifie.

## Trois règles
1. **Un agent possède une sortie.** Personne d'autre ne l'écrit. Il ne juge jamais la sienne.
2. **Une seule vérité par chose.** Une histoire : son état dans la feuille privée. Une vidéo : son état dans `statut.json`, qui ne change que par `scripts/relais.py`.
3. **On commence par `python3 scripts/relais.py --agent N`, on finit par `relais.py passer ID ETAT --agent N`.** Le script dit à qui le tour, et refuse si ce n'est pas le bon agent, si la pièce manque, ou si l'avis porte sur une ancienne version.

## Le chef et les rôles
| N° | Rôle | Reçoit | Sa sortie, à lui seul | Il ne fait jamais |
| --- | --- | --- | --- | --- |
| 0 | **Chef d'orchestre** | l'état de tout | `orchestre/`, un message à Rayen | fabriquer, juger |
| 1 | Chercheur d'outils | `outils/journal.md` | `outils/outils.json` | un clip pour la chaîne |
| 2 | Éclaireur et analyste | YouTube, TikTok, Instagram, Facebook, contes anciens | feuille, onglet `Veille` (l'analyse et la recette), et le dossier `4 - Idees trouvees` | écrire une histoire, télécharger une vidéo |
| 11 | Auteur et gardien du monde | `Veille`, `Monde` | feuille, onglets `Search Stories`, `Histoires longues` et `Monde` | dire que son histoire est bonne |
| 3 | Responsable qualité | histoires « À juger », `Chiffres` | colonne `Avis qualité`, `qualite/lecons.md` | corriger |
| 13 | **Arbitre** | vidéos `a_juger` | `qualite/avis.json` et le verdict noté sur 100 | corriger, juger un texte |
| 10 | Conformité | `outils.json`, sources des contes | `conformite/registre.md` | juger le goût |
| 4 | Images de départ | une vidéo `a_faire` | `refs/ID/` et `plan.json` | animer |
| 5 | Clips | `refs/ID/plan.json` | `clips/ID/` et `clips.json`, `outils/usage.json` | choisir l'outil à la main |
| 6 | Voix, son et montage | `clips/ID/clips.json`, le texte | `scenes/`, `sons/` | juger le résultat |
| 7 | Emballage | une vidéo `jugee_bonne` | `emballage/ID.json` et la vignette | publier |
| 8 | Publication, **régisseur des chaînes** | une vidéo `emballee` | la même partie donnée aux 14 à 17, `sorties.json` complet | laisser une chaîne en retard sans le dire |
| 14 | Chaîne YouTube | la partie et sa date | la vidéo sur YouTube, son relevé | changer l'ordre ou l'heure |
| 15 | Compte Instagram | la partie et sa date | le reel, son relevé | supprimer une publication |
| 16 | Chaîne Rumble | la partie et sa date, le Chrome de Rayen | la vidéo sur Rumble, son relevé | donner l'exclusivité |
| 17 | Chaîne Dailymotion | la partie et sa date, puis l'histoire entière | la vidéo sur Dailymotion, son relevé | publier une version non vue par Rayen |
| 18 | TikTok, en sommeil | rien | rien | se réveiller sans Rayen |
| 19 | Facebook, en sommeil | rien | rien | se réveiller sans Rayen |
| 12 | Marketing et croissance | `Chiffres`, `Veille`, `qualite/lecons.md`, le marché | `croissance/` : le brief, l'étude du jour | écrire une règle (c'est le 3), publier |
| 9 | Performance | Windsor | feuille, onglet `Chiffres` | en tirer une règle (c'est le 3) |

## Le relais, étape par étape
**L'histoire, dans la feuille.** 2 regarde la vidéo et écrit sa recette dans `Veille` → 11 en fait une histoire de Pepper, « À juger » → 3 : « À faire », « À revoir » (retour au 11) ou « Refusé ». Pour une histoire longue acceptée, le 3 la fait entrer en fabrication : `relais.py nouveau L-NNN`.

**La vidéo, dans `statut.json`.**
| État | À qui le tour | La pièce qu'il laisse | Le script vérifie |
| --- | --- | --- | --- |
| `a_faire` | 4 Images | `refs/ID/plan.json` et une image par plan | chaque image existe, chaque plan a son prompt |
| `images_pretes` | 5 Clips, **avec le Chrome de Rayen** | `clips/ID/clips.json` : fichier et secondes à garder | chaque plan a son clip |
| `clips_prets` | 6 Montage | `scenes/ID…montage.json`, son compris | tous les fichiers là, 30 à 90 s |
| `a_juger` | 13 Arbitre | une ligne dans `qualite/avis.json` avec la version | l'avis porte sur cette version, sans BLOQUANT |
| `a_revoir` | 6 ; il rend au 5 un clip fautif, au 4 une image de départ fautive | la correction | l'avis dit quoi corriger ; retour à `a_juger` |
| `jugee_bonne` | 7 Emballage | `emballage/ID.json` | titre, numéro de partie, description |
| `emballee` | 8 Publication, qui la donne aux 14 à 17 | la vidéo programmée sur chaque chaîne active | la partie d'avant est partie, une par jour |
| `privee` | **Rayen regarde, écoute, dit « ey »**, puis 8 | public | le « ey » est noté pour cette vidéo |
| `publiee` | 9, puis 3 | `Chiffres`, puis une leçon pour 11 et 2 | |

**La boucle du marketing.** 12 étudie et écrit `croissance/BRIEF.md` → 2, 11, 4, 7 et 8 le suivent → 9 mesure → 12 compare et propose un test → 3 tranche et écrit la leçon → 12 met le brief à jour.

À côté : 1 fournit les outils au 5 ; 10 peut bloquer un outil, une source ou un envoi à tout moment.

## Quand : un seul départ, puis chacun appelle le suivant
Le **chef d'orchestre** (agent 0, `agents/00-chef.md`) lance les agents l'un après l'autre, sans horaire entre eux : dès qu'une pièce est rendue, le suivant part. Ceux qui ne s'attendent pas jouent en même temps.

- Un seul départ par jour : la tâche « Pepper : chef d'orchestre », à 10:12. À 10:00 les crédits de Google Flow reviennent.
- Ou quand Rayen dit « ebda » : le chef repart de là où l'orchestre s'est arrêté.
- Quand Rayen dit « clips » : le 5 avec son Chrome, et le chef enchaîne aussitôt 6, 13 et 7.

## Ce que Rayen fait, et rien d'autre
1. Ouvrir Chrome et dire « clips » : 15 minutes par jour.
2. Regarder et écouter la vidéo envoyée en privé, et dire « ey » ou ce qui ne va pas.

## Les numéros et l'ordre
001 à 100 : les cent premières histoires en Shorts, dans l'ordre. À partir de 101 : l'onglet `Search Stories`. L-001 et suivantes : les longues. Une partie s'écrit 001-2.
Garder deux Shorts d'avance avec leurs images prêtes, pas plus. Si Rayen n'a pas ouvert Chrome, le chef ne fabrique pas de clip à sa place : il lui rappelle ce qui attend. Jours 1 à 6 : les parties d'une histoire. Jour 7 : une vidéo longue si elle est prête, sinon la partie suivante.

## Règles pour tous
- Rien ne devient public sans l'accord de Rayen. Depuis le 30/12/2026, 15:12, il l'a donné d'avance pour chaque vidéo **finie et acceptée par l'Arbitre (80/100)**, sur YouTube et Instagram ; le 02/01/2027, sur toutes les chaînes. Il peut dire non à tout moment. Une vidéo avec la nouvelle animation (à partir de 201) lui est montrée d'abord.
- On ne télécharge, ne découpe et ne republie jamais la vidéo d'une autre chaîne, même avec un site ou un lien. On l'étudie, on note, on écrit la nôtre. Raisons et sources : `conformite/registre.md`.
- Dépôt public : aucun mot de passe, aucune clé, aucun texte ni titre d'histoire à venir. Une histoire se nomme par son identifiant.
- Un fait non vérifié est écrit « non confirmé ».
- Ce qui a été appris va dans la fiche de l'agent concerné, seulement si c'est vrai et utile.

## Le passeport (Rayen, 30/12/2026)
Chaque vidéo a un passeport : 12 étapes, un tampon par agent, avec la pièce et son empreinte. `python3 scripts/passeport.py`. Il refuse de sauter une étape, refuse que le fabricant juge, et casse le tampon si la pièce change après. Une vidéo ne s'appelle `PRET - ...` que si `passeport.py DOSSIER pret ID` répond PRET. Données et feuilles : en privé, dans `yt_shorts/0 - Suivi`, jamais ici.
Les agents 0, 1, 2 et 12 n'ont pas de tampon : ils servent toutes les vidéos à la fois (ordre, outils, idées).
