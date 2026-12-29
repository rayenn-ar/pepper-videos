# L'orchestre

Deux lignes, qui ne se mélangent pas :
- **Ligne S, histoires en Shorts** : une histoire complète découpée en parties de 30 s, 9:16. Il y en a déjà 100 (6 parties chacune), plus celles de l'onglet `Search Stories`. Le nombre de parties est libre : ce qu'il faut pour que l'histoire soit finie.
- **Ligne L, vidéos longues** : une histoire complète en une seule vidéo, 16:9, 3 à 8 minutes. Une autre histoire, pas un collage des Shorts.

L'orchestrateur est Claude, dans la conversation avec Rayen. Les agents ne se parlent pas : chacun laisse une pièce au suivant, dans la feuille privée ou dans ce dépôt, et un script vérifie la pièce.

## Trois règles
1. **Un agent possède une sortie.** Personne d'autre ne l'écrit. Il ne juge jamais la sienne.
2. **Une seule vérité par chose.** Une histoire : son état dans la feuille privée. Une vidéo : son état dans `statut.json`, qui ne change que par `scripts/relais.py`.
3. **On commence par `python3 scripts/relais.py --agent N`, on finit par `relais.py passer ID ETAT --agent N`.** Le script dit à qui le tour, et refuse si ce n'est pas le bon agent, si la pièce manque, ou si l'avis porte sur une ancienne version.

## Les 11 rôles
| N° | Rôle | Reçoit | Sa sortie, à lui seul | Il ne fait jamais |
| --- | --- | --- | --- | --- |
| 1 | Chercheur d'outils | `outils/journal.md` | `outils/outils.json` | un clip pour la chaîne |
| 2 | Éclaireur | le web, vidIQ | feuille, onglet `Veille` | écrire une histoire, télécharger une vidéo |
| 11 | Auteur et gardien du monde | `Veille`, `Monde` | feuille, onglets `Search Stories`, `Histoires longues` et `Monde` | dire que son histoire est bonne |
| 3 | Responsable qualité | histoires « À juger », vidéos `a_juger`, `Chiffres` | colonne `Avis qualité`, `qualite/` | corriger |
| 10 | Conformité | `outils.json`, sources des contes | `conformite/registre.md` | juger le goût |
| 4 | Images de départ | une vidéo `a_faire` | `refs/ID/` et `plan.json` | animer |
| 5 | Clips | `refs/ID/plan.json` | `clips/ID/` et `clips.json`, `outils/usage.json` | choisir l'outil à la main |
| 6 | Voix, son et montage | `clips/ID/clips.json`, le texte | `scenes/`, `sons/` | juger le résultat |
| 7 | Emballage | une vidéo `jugee_bonne` | `emballage/ID.json` et la vignette | publier |
| 8 | Publication | une vidéo `emballee` | YouTube en privé, puis public après le « ey » | rendre public sans le « ey » de Rayen |
| 9 | Performance | Windsor | feuille, onglet `Chiffres` | en tirer une règle (c'est le 3) |

## Le relais, étape par étape
**L'histoire, dans la feuille.** 2 écrit une ligne dans `Veille` → 11 écrit l'histoire, « À juger » → 3 : « À faire », « À revoir » (retour au 11) ou « Refusé ». Pour une histoire longue acceptée, le 3 la fait entrer en fabrication : `relais.py nouveau L-NNN`.

**La vidéo, dans `statut.json`.**
| État | À qui le tour | La pièce qu'il laisse | Le script vérifie |
| --- | --- | --- | --- |
| `a_faire` | 4 Images | `refs/ID/plan.json` et une image par plan | chaque image existe, chaque plan a son prompt |
| `images_pretes` | 5 Clips, **avec le Chrome de Rayen** | `clips/ID/clips.json` : fichier et secondes à garder | chaque plan a son clip |
| `clips_prets` | 6 Montage | `scenes/ID…montage.json`, son compris | tous les fichiers là, 30 s exactement |
| `a_juger` | 3 Qualité | une ligne dans `qualite/avis.json` avec la version | l'avis porte sur cette version, sans BLOQUANT |
| `a_revoir` | 6 ; il rend au 5 un clip fautif, au 4 une image de départ fautive | la correction | l'avis dit quoi corriger ; retour à `a_juger` |
| `jugee_bonne` | 7 Emballage | `emballage/ID.json` | titre, numéro de partie, description |
| `emballee` | 8 Publication | la vidéo sur YouTube, en privé | la partie d'avant est partie, une par jour |
| `privee` | **Rayen regarde, écoute, dit « ey »**, puis 8 | public | le « ey » est noté pour cette vidéo |
| `publiee` | 9, puis 3 | `Chiffres`, puis une leçon pour 11 et 2 | |

À côté : 1 fournit les outils au 5 ; 10 peut bloquer un outil, une source ou un envoi à tout moment.

## Les rendez-vous (heure de Tunis)
| Quand | Tâche | Rôles |
| --- | --- | --- |
| Tous les jours, 08:40 | Histoires | 2 puis 11, programme ci-dessous |
| Tous les jours, 09:17 | Qualité | 3 : histoires, puis vidéos. Le samedi en plus : les leçons |
| Tous les jours, 09:52 | Atelier | 6, 7, 8, puis 4 : tout ce qui ne demande pas Rayen. **Éteinte jusqu'à son accord** |
| Après 10:00, avec Rayen | Clips | 5 : il ouvre Chrome et dit « clips », environ 15 minutes |
| Tous les jours, 20:36 | Outils | 1. Le jeudi : 10, conformité |
| Vendredi, 19:11 | Chiffres | 9 |

L'ordre du matin compte : l'histoire est écrite, puis jugée, puis l'atelier prend ce qui vient d'être accepté.

Programme de 08:40 : lundi, mercredi, samedi = une série en Shorts étudiée en entier (`Veille`). Mardi, jeudi = une histoire longue écrite. Vendredi = corriger tout ce qui est « À revoir ». Dimanche = les deux dossiers refaits et envoyés, bilan.

## Ce que Rayen fait, et rien d'autre
1. Ouvrir Chrome et dire « clips » : 15 minutes par jour.
2. Regarder et écouter la vidéo envoyée en privé, et dire « ey » ou ce qui ne va pas.

## Les numéros et l'ordre
001 à 100 : les cent premières histoires en Shorts, dans l'ordre. À partir de 101 : l'onglet `Search Stories`. L-001 et suivantes : les longues. Une partie s'écrit 001-2.
Garder deux Shorts d'avance avec leurs images prêtes, pas plus. Si Rayen n'a pas ouvert Chrome de la journée, l'atelier ne fabrique pas de clip à sa place : il lui rappelle ce qui attend. Jours 1 à 6 : les parties d'une histoire. Jour 7 : une vidéo longue si elle est prête, sinon la partie suivante.

## Règles pour tous
- Rien ne devient public sans le « ey » de Rayen pour cette vidéo précise.
- On ne télécharge, ne découpe et ne republie jamais la vidéo d'une autre chaîne, même avec un site ou un lien. On l'étudie, on note, on écrit la nôtre. Raisons et sources : `conformite/registre.md`.
- Dépôt public : aucun mot de passe, aucune clé, aucun texte ni titre d'histoire à venir. Une histoire se nomme par son identifiant.
- Un fait non vérifié est écrit « non confirmé ».
- Ce qui a été appris va dans la fiche de l'agent concerné, seulement si c'est vrai et utile.
