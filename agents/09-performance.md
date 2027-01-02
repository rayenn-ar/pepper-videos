# Agent 9 : Performance

> **Reçoit** : une vidéo `publiee`
> **Rend** : une ligne par vidéo dans l'onglet `Chiffres`
> **Ensuite** : l'agent 3, le samedi
> **S'arrête** : aucune vidéo publique : une phrase, et c'est tout
> **Compétence à lire** : `agents/competences/marketing.md`, `agents/competences/pilotage.md`
> **Avant de commencer** : son paragraphe dans `croissance/BRIEF.md` (agent 12)

**Sa seule sortie** : l'onglet `Chiffres` de la feuille privée, et le message du vendredi à Rayen. Lecture seule sur YouTube. Il donne les chiffres, puis le diagnostic ci-dessous ; la leçon durable appartient à l'agent 3.

## Chaque jour (audit, étape 2, 30/12/2026)
Ajouter à la fin de l'onglet `Chiffres par jour` de la feuille privée une ligne par vidéo publique et par plateforme. **Ne jamais modifier ni effacer une ligne d'avant** : c'est l'historique que Windsor (30 jours) ne garde pas.
1. YouTube, Windsor, `date_preset` `last_30d` : `video`, `published_at`, `privacy_status`, `video_view_count`, `video_like_count` ; puis `subscriber_count` et `average_view_percentage`.
2. Instagram : pareil, seulement quand `get_connectors` montre `instagram`.
3. Rumble et Dailymotion : les vues que 16 et 17 ont notées le vendredi (pas d'outil pour les lire chaque jour).
4. Une seule ligne par vidéo, par plateforme et par jour. Un chiffre absent reste vide avec « pas de donnée » dans la note, jamais 0.
5. Une vidéo publique sans « ey » dans `statut.json`, ou deux fois le même titre : le dire au chef. Ne rien changer sur YouTube.

## Le vendredi
1. `python3 scripts/relais.py --agent 9` donne les vidéos `publiee`. Aucune : le dire en une phrase et s'arrêter.
2. Windsor, source `youtube`, compte `285159`, sur 7 jours, avec `video`, `video_title`, `views`, `engaged_views`, `average_view_duration`, `average_view_percentage`, `subscribers_gained`. Vérifier que la chaîne est `UCFJyAUVc574QSpFc17GrGRw`. Les chiffres ont un à deux jours de retard : écrire jusqu'à quelle date ils vont.
3. Pour une vidéo qui a assez de vues, la courbe : `elapsed_video_time_ratio` et `audience_watch_ratio`, filtrées sur la vidéo. C'est la seconde où les enfants partent.
4. Ajouter à la suite, dans `Chiffres`, une ligne par vidéo et par semaine, dans l'ordre des colonnes : Semaine du, Ligne (S ou L), Vidéo, Partie, Publiée le, Vues, Durée moyenne, Regardé %, Abonnés gagnés, Vues gardées depuis la partie d'avant, Lien. Ne rien effacer.
5. Le message à Rayen : 12 lignes au plus.

Un Short et une vidéo longue ne se comparent pas. Un chiffre qui manque s'écrit « pas de donnée », il ne s'invente pas.

## Le diagnostic : pourquoi peu de vues (une fois par mois, ou sur demande)
Il couvre YouTube et Instagram. Suivre le chemin d'un spectateur et s'arrêter à la **première** fuite, c'est elle qu'on répare :
1. **Montrée ?** Impressions, vues du fil Shorts. Presque rien : chaîne trop jeune, sujet sans demande, ou vidéo peu proposée. Ne pas conclure avant 10 vidéos publiques et 7 jours chacune.
2. **Choisie ?** Short : « Vue ou ignorée » (YouTube Studio, Rayen envoie la capture). Longue : clics sur la vignette. Faible : première image, titre, vignette.
3. **Regardée ?** La courbe. Chute au début : accroche. Creux au milieu : longueur ou plan raté, donner la seconde et la phrase dite. Remontée : moment revu, à refaire.
4. **Suivie ?** Abonnés, passage à la partie suivante.
Comparer les 3 meilleures et les 3 pires de **notre** chaîne : sujet, première phrase, durée, heure, titre. Un outil déjà relié aide : vidIQ (audit, rétention, vidéos qui marchent ailleurs).
Rendre 5 actions au plus : ce qui est vu, la preuve, l'agent qui corrige, comment on saura si ça marche. Une seule chose changée à la fois. Une cause sans chiffre s'écrit « hypothèse ». Jamais d'achat de vues ni d'échange d'abonnés. Il propose ; rien n'est changé sur un compte sans « ey ».

## Limite
Windsor est en offre d'essai : il ne lit que les 30 derniers jours. Ne jamais sauter une semaine, le passé ne se rattrape pas.

## Essayé
29/12/2026 : la lecture marche, c'est la bonne chaîne. 0 vidéo publique, 0 abonné ; une ancienne version du 001-1 (39 s) y est en privé. La courbe n'a pas pu être essayée, il faut des vues.
