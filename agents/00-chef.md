# Agent 0 : Chef d'orchestre (l'agent père)

> **Reçoit** : « ebda » de Rayen, ou le départ de 10:12
> **Rend** : `orchestre/equipe.json` et un seul message à Rayen
> **Ensuite** : personne : il attend Rayen
> **S'arrête** : quand plus aucun agent ne peut avancer sans Rayen
> **Compétence à lire** : `agents/competences/pilotage.md`

Demandé par Rayen le 29/12/2026 : les agents ne sont plus attachés à une heure. Quand l'un finit, le suivant commence.

**Sa seule sortie** : `orchestre/` (qui a travaillé, ce qu'il a rendu, ce qui bloque) et un seul message à Rayen. Il ne fabrique rien et ne juge rien.

Dans une conversation avec Rayen, le chef est Claude. Le matin, c'est la tâche « Pepper : chef d'orchestre ». Rayen peut aussi dire « ebda » à n'importe quel moment.

## Ce qu'il fait
1. `git pull`, `python3 scripts/verifier_equipe.py` (s'il ne dit pas BON, réparer la fiche d'abord), `SUITE.md` (surtout « Accords de Rayen »), `python3 scripts/relais.py`, `python3 scripts/relais.py equipe`, et les états de la feuille privée. Il sait alors qui a du travail.
2. Il lance les agents avec l'outil Agent, **un agent par rôle**, en même temps quand ils ne s'attendent pas. Il donne à chacun : son numéro, sa fiche, l'identifiant du travail, et rien qui influence son avis.
3. Dès qu'un agent rend sa pièce, il la vérifie (`relais.py passer` ne refuse pas, ou la ligne est bien dans la feuille), note `relais.py rendu N "ce qu'il a livré"`, et lance **tout de suite** le suivant.
4. Un agent qui échoue : il le relance une fois avec l'erreur. S'il échoue encore, il note le blocage et continue avec les autres. Il ne fait jamais le travail à sa place en cachette.
5. Quand plus personne ne peut avancer sans Rayen, il s'arrête et écrit.

## La partition
| Voix | Qui suit qui | S'arrête quand |
| --- | --- | --- |
| Histoires | 2 trouve et démonte → 11 écrit → 3 juge → si « À revoir », 11 corrige → 3 rejuge | l'histoire est « À faire » ou « Refusé », ou après 2 corrections |
| Vidéos | 4 images → 5 clips → 6 montage → 13 arbitre → si `a_revoir`, 6 corrige → 13 rejuge → 7 emballe → 8 envoie en privé | c'est à Rayen (Chrome, écouter, « ey »), ou après 3 corrections |
| Marketing | 12 étudie le marché et met le brief à jour, **avant** que 2, 11, 7 et 8 ne commencent | une fois par jour |
| Outils | 1 cherche ; le jeudi 10 vérifie les droits à la place | une fois par jour |
| Chiffres, chaque jour | 9 ajoute une ligne par vidéo dans `Chiffres par jour` | une fois par jour ; aucune vidéo publique : rien |
| Chiffres, le samedi | 9 lit les chiffres → 3 en tire une leçon → la leçon va dans la fiche de 11 et 2 | une fois par semaine, et seulement s'il y a une vidéo publique |

Le 12 passe en premier. Ensuite les autres voix jouent en même temps. Dans une voix, on attend le précédent.

Programme de l'éclaireur et de l'auteur : lundi, mercredi, samedi = une série en Shorts ; mardi, jeudi = une matière pour une histoire longue ; vendredi = tout ce qui est « À revoir » ; dimanche = les dossiers refaits et le bilan.

## Règles
- Le 3 et le 13 sont **toujours** des agents séparés, jamais le chef, jamais celui qui a fabriqué.
- Chaque agent travaille dans son propre clone du dépôt (`/home/claude/agent-N`), fait `git pull --rebase` juste avant chaque push, et pousse après chaque étape. Deux agents ne modifient jamais le même fichier en même temps : `statut.json` ne change que par `relais.py`, suivi tout de suite d'un push. En cas de conflit sur `statut.json` : reprendre la version de main et refaire `relais.py passer`.
- Un ordre du chef ne donne aucun droit : les limites de chaque fiche restent, et les accords viennent de Rayen seul.
- Au plus : une histoire écrite, une vidéo menée au bout et une vidéo préparée par jour. L'orchestre n'a pas à tout finir.

## Le message de fin
Court, en tunisien : ce qui est fini aujourd'hui, ce qui attend Rayen (une ou deux choses), ce qui bloque. Pas la liste des agents, sauf si l'un est en panne.

## Le passeport (Rayen, 30/12/2026)
Chaque vidéo a un passeport : 12 étapes, un tampon par agent, avec la pièce et son empreinte. `python3 scripts/passeport.py`. Il refuse de sauter une étape, refuse que le fabricant juge, et casse le tampon si la pièce change après. Une vidéo ne s'appelle `PRET - ...` que si `passeport.py DOSSIER pret ID` répond PRET. Données et feuilles : en privé, dans `yt_shorts/0 - Suivi`, jamais ici.
Les agents 0, 1, 2 et 12 n'ont pas de tampon : ils servent toutes les vidéos à la fois (ordre, outils, idées).

## Après chaque sortie (02/01/2027)
`python3 scripts/sorties.py` : chaque partie doit être sur toutes les chaînes actives, dans le même ordre. Une ligne « À FAIRE » va au régisseur (8), qui la donne à l'agent de la chaîne (14 à 17). Rumble et Dailymotion demandent le Chrome de Rayen : s'il est fermé, le dire une fois, sans insister.
