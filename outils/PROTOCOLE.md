# Protocole des clips : comment basculer d'un outil à l'autre

Tout agent qui fabrique des clips suit ces étapes. Sans elles, `outils/usage.json` reste faux et le basculement ne se fait pas : c'est ce qui manquait jusqu'au 29/12/2026.

## Avant de commencer la journée
```
python3 scripts/outil_du_jour.py N
```
N = le nombre de plans marqués `clip` dans `refs/ID/plan.json` (5 ou 6). Il répond avec quoi faire ces clips, du meilleur au dernier secours, en tenant compte de ce qui a déjà été consommé aujourd'hui et du quota commun aux Spaces Hugging Face. Suivre cet ordre : ne pas choisir soi-même.

Depuis le 01/01/2027, il ne propose que des outils pour lesquels `--droit ID` répond OUI, et il écrit en une ligne ceux qu'il a écartés pour cette raison. Un outil écarté revient tout seul le jour où l'agent 10 écrit `commercial` : `oui` dans `outils.json`. Personne d'autre ne change ce champ.

Crédits vidIQ : 20 gratuits par jour. Lundi, mercredi et samedi, l'éclaireur (agent 2) en prend jusqu'à 10, il n'en reste pas 15 pour un clip : le script saute MiniMax ces jours-là. Les autres jours, ils sont pour un clip.

## Combien de clips par semaine
Chiffres du 29/12/2026, avec Google Flow. Flow n'est plus proposé tant que son droit n'est pas confirmé : retirer 5 clips par jour de ces totaux.

Six Shorts et une vidéo longue : 6 x 5 + 12 = 42 clips. Sans compte Hugging Face, un jour normal en donne 7 (Flow 5, Wan 2), 8 les jours où MiniMax est libre : de 49 à 53 par semaine. Avec le compte créé le 29/12/2026, 5 clips Wan ont été faits le premier jour, sans refus : de 70 à 74 par semaine si cela se confirme.

## Après chaque clip réussi
```
python3 scripts/outil_du_jour.py --note ID 1
```
Tout de suite, pas à la fin de la journée : une conversation peut s'arrêter au milieu.

## Dès qu'un outil refuse
Quota fini, site fermé, file d'attente sans fin, compte ou paiement demandé, vérification « humain » :
```
python3 scripts/outil_du_jour.py --panne ID
```
Puis relancer `outil_du_jour.py N` avec les clips **qui restent** et continuer avec l'outil suivant. Ne jamais insister sur un outil qui a refusé, ne jamais chercher un autre chemin vers le même quota : c'est un contournement, et c'est interdit.

Le message d'erreur est une mesure (« 150s requested vs. 28s left ») : le recopier dans `outils/journal.md`.

## Quand la liste ne suffit pas
Le script écrit lui-même la décision, et elle s'applique telle quelle :

- **PLAN B** — regrouper le Short en moins de plans mais plus longs, tant que chaque clip tient dans la durée maximale de **son** outil et que l'ensemble remplit les 30 secondes, jamais moins de 4 plans. Prévenir l'agent qualité : un Short à 4 plans se juge autrement qu'à 10.
- **PLAN C** — reporter à demain et noter quel quota a manqué. On ne baisse pas la qualité pour tenir un rythme : une journée sans Short coûte moins cher qu'un Short raté.

## Ce qui remonte à l'agent 1
À la fin de la journée, une ligne dans `outils/journal.md` : quel outil a servi, combien de clips, lequel a lâché et avec quel message. L'agent 1 part de là à son passage suivant pour corriger les quotas et le classement.

## Ce qui n'est jamais fait
Créer un deuxième compte pour doubler un quota, changer d'adresse IP, passer par un miroir, ou relancer un Space en boucle pour grappiller du temps de carte.
