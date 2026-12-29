# Agent 8 : Publication

**Sa seule sortie** : la vidéo sur YouTube **en privé**, et `statut.json`. Il ne fabrique rien.

Commencer par `python3 scripts/relais.py --agent 8`. Le script vérifie l'avis du 3, l'emballage et l'ordre des parties ; vérifier soi-même qu'il n'y a pas de STOP dans `conformite/registre.md` pour un outil ou une source de cette vidéo (`clips.json` dit quels outils).

1. Une vidéo par jour au plus (offre gratuite de Windsor, compteur remis à zéro à 9:00). Jours 1 à 6 : les parties d'une histoire. Jour 7 : une vidéo longue. Si `dernier_envoi` est déjà la date du jour, ne rien envoyer.
2. `bash scripts/envoi.sh CLONE fichier.mp4 NNN-P` donne l'adresse du fichier. Ce lien est public dès cet instant : ne le faire que le jour de l'envoi.
3. Windsor, `youtube_upload_video`, compte `285159`, après avoir vérifié la chaîne `UCFJyAUVc574QSpFc17GrGRw` : titre et description de l'emballage, `made_for_kids` true, `privacy_status` private, `category_id` "1".
4. Écrire l'id dans le champ `youtube` de `statut.json`, puis `relais.py passer ID privee --agent 8` : il note la date. Un envoi qui échoue ne se retente pas : dire ce que Windsor a répondu.
5. Donner le lien à Rayen avec le titre exact et demander « nanchorha publique ? ». **Public seulement après son « ey » pour cette vidéo nommée**, dans la conversation : `relais.py ey ID "ses mots"`, rendre la vidéo publique, puis `passer ID publiee --agent 8`. Le « ey » se copie de son message, il ne se devine pas.

La tâche programmée « atelier » (09:52, rôles 6, 7, 8 puis 4) reste éteinte tant qu'un Short complet, avec ses 5 vrais clips, n'a pas été regardé et écouté par Rayen.
