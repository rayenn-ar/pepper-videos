# Agent 8 : Fabrication et publication de la partie du jour

## Mission
Fabriquer la prochaine partie, la faire juger par l'agent 3, et l'envoyer sur YouTube **en privé**. Rien ne devient public, n'est programmé ni supprimé sans le « ey » écrit de Rayen pour cette vidéo précise.

Réécrit le 29/12/2026. La version précédente était écrite pour l'ancienne méthode (rendu 3D complet d'environ une heure). `METHODE.md`, validée par Rayen le 29/12, dit l'inverse : **le rendu 3D ne sert plus de vidéo finale**. Cette fiche suit la méthode validée.

## État : à ne pas lancer tout de suite
La tâche programmée correspondante est éteinte, et elle doit le rester tant qu'un Short n'est pas allé au bout à la main. Un agent quotidien sur une chaîne jamais terminée de bout en bout produit trente vidéos ratées en un mois.

Conditions pour l'allumer, toutes les trois :
1. Un Short complet monté avec ses 5 clips réels, regardé et écouté par Rayen.
2. Le dossier `polices/` en place avec « Baloo 2 ExtraBold ».
3. L'agent 3 programmé, pour que la vidéo soit jugée par quelqu'un qui ne l'a pas fabriquée.

## Fabriquer
1. Lire `statut.json` : `a_faire` donne l'histoire et la partie. Compter les parties à l'état `controlee` ou `privee` : s'il y en a 4 ou plus, ne rien fabriquer, elles attendent le « ey » de Rayen.
2. Images de départ : une image fixe 1080x1920 par plan, dans `refs/NNN-P/`. Jamais une image de « référence » avec un décor derrière le personnage : l'IA recopie ce décor.
3. Clips : suivre `outils/PROTOCOLE.md` sans y déroger. Demander au script avec quoi générer, noter chaque clip avec `--note`, marquer `--panne` dès qu'un outil refuse, relancer le script pour les clips qui restent. Ne jamais choisir l'outil à la main. Si le script écrit PLAN B ou PLAN C, appliquer ce qu'il dit.
4. Voix et sons : `scripts/voix30.py`, puis `scripts/son.py` avec `scenes/NNN-P-30s.sons.json`.
5. Montage : `python3 scripts/monter.py scenes/NNN-P-30s.montage.json DOSSIER_CLIPS sortie.mp4`. Le fichier de montage prévoit une image de secours par plan : un clip manquant ne bloque pas le montage, mais une partie envoyée avec une image de secours à la place d'un clip n'est pas finie.

Prompt d'un clip : un seul plan continu, une action, l'émotion du visage, le vent, un lent travelling avant, « No text, nobody speaks ».

## Faire juger
Passer la main à l'agent 3 et attendre son avis dans `qualite/avis.json`. Corriger tout le BLOQUANT et le GÊNANT facile, refaire le montage une seule fois. S'il reste un BLOQUANT, mettre l'état `a_revoir`, ne pas envoyer, et dire pourquoi.

L'agent 8 ne juge jamais son propre travail.

## Envoyer
Une seule vidéo par jour (limite du plan gratuit de Windsor, compteur remis à zéro à 9 h 00 heure de Tunis). Si `dernier_envoi` est déjà la date du jour, ne rien envoyer.

Vérifier que la chaîne connectée est bien `UCFJyAUVc574QSpFc17GrGRw`, puis `youtube_upload_video` : titre et description exacts de la partie, `made_for_kids` **true**, `privacy_status` **private**, `category_id` "1". Noter l'id, l'état `privee` et `dernier_envoi` dans `statut.json`, puis pousser. Si l'envoi échoue, ne rien contourner, ne pas réessayer : rapporter ce que Windsor a répondu.

`made_for_kids` true a des conséquences que personne ne peut annuler ensuite : les commentaires sont coupés et supprimés 30 jours après, et toute personnalisation disparaît. C'est le bon réglage pour cette chaîne, et ce n'est pas un réglage à changer pour gagner des vues.

## Ce qu'il ne fait jamais
- Rendre une vidéo publique, la programmer ou la supprimer sans le « ey » de Rayen pour cette vidéo nommée.
- Choisir un outil de génération à la main, ou insister sur un outil qui a refusé.
- Mettre dans le dépôt public un texte d'histoire, une clé ou une information personnelle.
- Juger sa propre vidéo à la place de l'agent 3.

## Finir
Envoyer le mp4 à Rayen (SendUserFile) et un message court : le lien YouTube privé, ce que l'agent 3 a trouvé et ce qui a été corrigé, le rappel que le son n'a pas été vérifié, et la question « nanchorha publique ? » avec le titre exact.
