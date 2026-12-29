# L'orchestre

Deux lignes, qui ne se mélangent pas :
- **Ligne S, histoires en Shorts** : une histoire complète découpée en parties de 30 s, 9:16. Il y en a déjà 100 (6 parties chacune), plus celles de l'onglet `Search Stories`. Le nombre de parties est libre : ce qu'il faut pour que l'histoire soit finie.
- **Ligne L, vidéos longues** : une histoire complète en une seule vidéo, 16:9, 3 à 8 minutes. Une autre histoire, pas un collage des Shorts.

L'orchestrateur est Claude, dans la conversation avec Rayen. Les agents ne se parlent pas : ils lisent et écrivent dans la feuille privée ou dans ce dépôt, pour que tout reste entre deux conversations.

## La règle contre les doublons
Un agent possède **une sortie**. Personne d'autre ne l'écrit. Il ne juge jamais sa propre sortie. Avant d'ajouter un agent ou une tâche, chercher qui possède déjà cette sortie.

## Les 11 rôles
| N° | Rôle | Lignes | Reçoit | Sa sortie, à lui seul | Il ne fait jamais |
| --- | --- | --- | --- | --- | --- |
| 1 | Chercheur d'outils | S L | `outils/journal.md` | `outils/outils.json` | un clip pour la chaîne |
| 2 | Éclaireur | S L | le web, vidIQ | feuille, onglet `Veille` | écrire une histoire, télécharger une vidéo |
| 11 | Auteur et gardien du monde | S L | `Veille`, `Monde` | feuille, onglets `Search Stories`, `Histoires longues` et `Monde` | dire que son histoire est bonne |
| 3 | Responsable qualité | S L | histoires « À juger », vidéos finies, `Chiffres` | colonne `Avis qualité` et état après jugement, `qualite/` | corriger |
| 10 | Conformité | S L | `outils.json`, sources des contes | `conformite/registre.md` | juger le goût |
| 4 | Images de départ | S L | l'histoire « À faire » | `refs/` | animer |
| 5 | Clips | S L | `refs/`, `outils/PROTOCOLE.md` | `clips/`, `outils/usage.json`, `outils/journal.md` | choisir l'outil à la main |
| 6 | Voix, son et montage | S L | texte, `refs/`, `clips/` | le mp4 et `scenes/` | juger le résultat |
| 7 | Emballage | S L | le mp4 jugé bon | `emballage/` : titre, description, vignette | publier |
| 8 | Publication | S L | mp4 + emballage + avis | YouTube en privé, `statut.json` | rendre public sans le « ey » de Rayen |
| 9 | Performance | S L | Windsor | feuille, onglet `Chiffres` | en tirer une règle (c'est le 3) |

## Le chemin d'une histoire
2 `Veille` → 11 écrit, état « À juger » → 3 juge → « À faire » (ou « À revoir », retour au 11) → 4 images → 5 clips → 6 montage → 3 juge la vidéo → 7 emballage → 8 envoi en privé → **« ey » de Rayen** → public → 9 chiffres → 3 leçons → 11 et 2.
À côté : 1 fournit les outils au 5, 10 peut bloquer un outil, une source ou un envoi à tout moment.

## Les numéros
001 à 100 : les cent premières histoires en Shorts. À partir de 101 : celles de l'onglet `Search Stories`, dans l'ordre. L-001 et suivantes : les vidéos longues. Une partie s'écrit 001-2, un chapitre ne se publie pas seul.

## Les rendez-vous (heure de Tunis)
Onze rôles, mais peu de tâches : une tâche peut jouer deux rôles à la suite, jamais fabriquer et juger.

| Quand | Tâche | Rôles |
| --- | --- | --- |
| Tous les jours, 08:40 | Histoires | 2 puis 11, programme de la semaine ci-dessous |
| Tous les jours, 09:17 | Qualité | 3. Le samedi en plus : les leçons, à partir des chiffres du vendredi |
| Tous les jours, 20:36 | Outils | 1. Le jeudi : 10, conformité |
| Vendredi, 19:11 | Chiffres | 9 |
| Avec Rayen, après 10:00 | Fabrication | 4, 5, 6, 7, 8. Le 5 a besoin de son Chrome (Google Flow, Hugging Face) ; les autres non |

Programme de 08:40 : lundi, mercredi, samedi = une série en Shorts étudiée en entier (`Veille`). Mardi, jeudi = une histoire longue écrite. Vendredi = corriger tout ce qui est « À revoir ». Dimanche = les deux dossiers refaits et envoyés, bilan.

## La semaine de publication
Une vidéo par jour au plus (limite gratuite de Windsor) : jours 1 à 6 = les parties d'une histoire S, dans l'ordre. Jour 7 = une vidéo L. Une histoire de plus de 6 parties prend le jour 7, et la vidéo L attend.

## Règles pour tous
- Rien ne devient public sans le « ey » de Rayen pour cette vidéo précise.
- On ne télécharge, ne découpe et ne republie jamais la vidéo d'une autre chaîne, même avec un site ou un lien. On l'étudie, on note, on écrit la nôtre. Raisons et sources : `conformite/registre.md`.
- Dépôt public : aucun mot de passe, aucune clé, aucun texte ni titre d'histoire à venir. Une histoire se nomme par son identifiant.
- Un fait non vérifié est écrit « non confirmé ».
- Ce qui a été appris va dans la fiche de l'agent concerné, seulement si c'est vrai et utile.
