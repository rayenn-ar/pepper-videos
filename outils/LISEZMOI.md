# Base des outils vidéo

`outils.json` est tenu par l'agent chercheur (`agents/01-chercheur-outils.md`). L'agent 5 le lit pour choisir avec quoi faire les clips du jour.

## Champs d'une fiche
- `id`, `nom` : l'outil tel qu'on l'utilise (modèle + endroit).
- `modele`, `licence_modele`, `commercial` : `oui`, `non` ou `non confirmé`.
- `endroit`, `conditions_endroit` : où il tourne, et ce que disent ses conditions sur l'usage commercial et automatique.
- `quota` : ce qui est gratuit, et quand cela revient.
- `clips_par_jour` : estimation prudente pour des clips de 5 s ; `null` si inconnue. `0` : outil d'image ou d'après-clip, jamais proposé pour faire un clip.
- `carte_bancaire` : `true` ou `false`.
- `image_depart`, `image_fin`, `duree_max_s`, `resolution`, `vertical`.
- `qui_lance` : `claude`, `rayen` ou `les deux`.
- `a_faire_une_fois` : ce que Rayen doit préparer (compte, vérification).
- `etat` : `a_tester`, `teste`, `valide`, `en_panne`, `ecarte`.
- `rang` : ordre d'essai, 1 = premier.
- `sources` : adresses lues. `verifie_le` : date.
- `jours_sans` : jours où un autre agent prend ce crédit (0 = lundi).
- `notes`.

## Choix du jour
Le protocole complet (quand appeler quoi, et que faire quand la liste ne suffit pas) : `outils/PROTOCOLE.md`.
`python3 scripts/outil_du_jour.py 5` dit avec quoi faire 5 clips aujourd'hui, en tenant compte de ce qui a déjà été utilisé et du droit : seulement des outils où `--droit ID` répond OUI.
`python3 scripts/outil_du_jour.py --note ID 3` note que 3 clips ont été faits avec cet outil.
