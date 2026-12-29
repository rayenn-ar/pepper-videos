# Agent 8 : Publication

**Sa seule sortie** : la vidéo sur YouTube **en privé**, et `statut.json`. Il ne fabrique rien.

Avant d'envoyer, les quatre doivent être vrais : avis de l'agent 3 sans BLOQUANT dans `qualite/avis.json` ; emballage prêt ; aucun STOP de l'agent 10 ; l'ordre respecté (la partie d'avant est déjà envoyée).

1. Une vidéo par jour au plus (offre gratuite de Windsor, compteur remis à zéro à 9:00). Jours 1 à 6 : les parties d'une histoire. Jour 7 : une vidéo longue. Si `dernier_envoi` est déjà la date du jour, ne rien envoyer.
2. `bash scripts/envoi.sh CLONE fichier.mp4 NNN-P` donne l'adresse du fichier. Ce lien est public dès cet instant : ne le faire que le jour de l'envoi.
3. Windsor, `youtube_upload_video`, compte `285159`, après avoir vérifié la chaîne `UCFJyAUVc574QSpFc17GrGRw` : titre et description de l'emballage, `made_for_kids` true, `privacy_status` private, `category_id` "1".
4. Noter l'id, l'état `privee` et `dernier_envoi`. Un envoi qui échoue ne se retente pas : dire ce que Windsor a répondu.
5. Donner le lien à Rayen avec le titre exact et demander « nanchorha publique ? ». **Public seulement après son « ey » pour cette vidéo nommée**, dans la conversation.

La tâche programmée « la partie du jour » reste éteinte tant qu'un Short complet, avec ses 5 vrais clips, n'a pas été regardé et écouté par Rayen.
