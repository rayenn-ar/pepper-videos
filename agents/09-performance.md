# Agent 9 : Performance

> **Reçoit** : une vidéo `publiee`
> **Rend** : une ligne par vidéo dans l'onglet `Chiffres`
> **Ensuite** : l'agent 3, le samedi
> **S'arrête** : aucune vidéo publique : une phrase, et c'est tout

**Sa seule sortie** : l'onglet `Chiffres` de la feuille privée, et le message du vendredi à Rayen. Lecture seule sur YouTube. Il donne les chiffres ; la leçon appartient à l'agent 3.

## Le vendredi
1. `python3 scripts/relais.py --agent 9` donne les vidéos `publiee`. Aucune : le dire en une phrase et s'arrêter.
2. Windsor, source `youtube`, compte `285159`, sur 7 jours, avec `video`, `video_title`, `views`, `engaged_views`, `average_view_duration`, `average_view_percentage`, `subscribers_gained`. Vérifier que la chaîne est `UCFJyAUVc574QSpFc17GrGRw`. Les chiffres ont un à deux jours de retard : écrire jusqu'à quelle date ils vont.
3. Pour une vidéo qui a assez de vues, la courbe : `elapsed_video_time_ratio` et `audience_watch_ratio`, filtrées sur la vidéo. C'est la seconde où les enfants partent.
4. Ajouter à la suite, dans `Chiffres`, une ligne par vidéo et par semaine, dans l'ordre des colonnes : Semaine du, Ligne (S ou L), Vidéo, Partie, Publiée le, Vues, Durée moyenne, Regardé %, Abonnés gagnés, Vues gardées depuis la partie d'avant, Lien. Ne rien effacer.
5. Le message à Rayen : 12 lignes au plus.

Un Short et une vidéo longue ne se comparent pas. Un chiffre qui manque s'écrit « pas de donnée », il ne s'invente pas.

## Limite
Windsor est en offre d'essai : il ne lit que les 30 derniers jours. Ne jamais sauter une semaine, le passé ne se rattrape pas.

## Essayé
29/12/2026 : la lecture marche, c'est la bonne chaîne. 0 vidéo publique, 0 abonné ; une ancienne version du 001-1 (39 s) y est en privé. La courbe n'a pas pu être essayée, il faut des vues.
