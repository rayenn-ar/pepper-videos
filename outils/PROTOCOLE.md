# Protocole des clips : comment basculer d'un outil à l'autre

Tout agent qui fabrique des clips suit ces étapes. Sans elles, `outils/usage.json` reste faux et le basculement ne se fait pas : c'est ce qui manquait jusqu'au 29/12/2026.

## Avant de commencer la journée
```
python3 scripts/outil_du_jour.py 5
```
Il répond avec quoi faire les 5 clips, du meilleur au dernier secours, en tenant compte de ce qui a déjà été consommé aujourd'hui et du quota commun aux Spaces Hugging Face. Suivre cet ordre : ne pas choisir soi-même.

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

- **PLAN B** — regrouper le Short en moins de plans mais plus longs, tant que chaque plan tient dans la durée maximale d'un outil disponible, et jamais moins de 4 plans pour 30 secondes. Prévenir l'agent qualité : un Short à 4 plans se juge autrement qu'à 7.
- **PLAN C** — reporter à demain et noter quel quota a manqué. On ne baisse pas la qualité pour tenir un rythme : une journée sans Short coûte moins cher qu'un Short raté.

## Ce qui remonte à l'agent 1
À la fin de la journée, une ligne dans `outils/journal.md` : quel outil a servi, combien de clips, lequel a lâché et avec quel message. L'agent 1 part de là le soir à 20:36 pour corriger les quotas et le classement.

## Ce qui n'est jamais fait
Créer un deuxième compte pour doubler un quota, changer d'adresse IP, passer par un miroir, ou relancer un Space en boucle pour grappiller du temps de carte.
