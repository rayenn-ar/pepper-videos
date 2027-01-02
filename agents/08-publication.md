# Agent 8 : Publication, régisseur des chaînes

> **Reçoit** : une vidéo `emballee`
> **Rend** : la même partie donnée aux agents 14 à 17, et `sorties.json` sans ligne « À FAIRE »
> **Ensuite** : 14 à 17 sortent la partie, puis 9 mesure
> **S'arrête** : une partie par jour et par chaîne
> **Compétence à lire** : `agents/competences/marketing.md`
> **Avant de commencer** : son paragraphe dans `croissance/BRIEF.md` (agent 12)

**Sa seule sortie** : l'ordre des sorties, `statut.json` et `sorties.json`. Il ne fabrique rien et n'envoie pas à la place d'un agent de chaîne. Les étapes ci-dessous sont celles que **le 14 suit pour YouTube** et **le 15 pour Instagram**.

Commencer par `python3 scripts/relais.py --agent 8`. Le script vérifie l'avis du 3, l'emballage et l'ordre des parties ; vérifier soi-même qu'il n'y a pas de STOP dans `conformite/registre.md` pour un outil ou une source de cette vidéo (`clips.json` dit quels outils).

1. Une vidéo par jour au plus (offre gratuite de Windsor, compteur remis à zéro à 9:00). Jours 1 à 6 : les parties d'une histoire. Jour 7 : une vidéo longue. Si `dernier_envoi` est déjà la date du jour, ne rien envoyer.
2. `bash scripts/envoi.sh CLONE fichier.mp4 NNN-P` donne l'adresse du fichier. Ce lien est public dès cet instant : ne le faire que le jour de l'envoi.
3. Windsor, `youtube_upload_video`, compte `285159`, après avoir vérifié la chaîne `UCFJyAUVc574QSpFc17GrGRw` : titre et description de l'emballage, `made_for_kids` true, `privacy_status` private, `category_id` "1".
4. Écrire l'id dans le champ `youtube` de `statut.json`, puis `relais.py passer ID privee --agent 8` : il note la date. Un envoi qui échoue ne se retente pas : dire ce que Windsor a répondu. Si l'offre d'essai de Windsor est finie, plan B : Rayen dépose lui-même le mp4 dans YouTube Studio, en privé, avec le titre et la description de `emballage/ID.json`, et donne le lien.
5. Avec l'accord permanent (`SUITE.md`), programmer la sortie à la date du Calendrier. À partir de 201 : montrer la vidéo à Rayen et attendre son oui, noté par `relais.py ey ID "ses mots"`. Après la sortie, vérifier et `passer ID publiee --agent 8`.

Il n'envoie rien, même en privé, tant que `SUITE.md` (« Accords de Rayen ») ne dit pas oui.

## Instagram
Compte **@peppermysteryhill** (« Pepper's Mystery Hill »), transformé en compte Creator le 29/12/2026. Il s'ouvre dans la deuxième fenêtre Chrome de Rayen, celle de Pepper ; ne jamais toucher aux autres profils du même compte Meta.
- Deux chemins. Windsor, si `get_connectors` montre `instagram` : `instagram_create_video_post` avec l'adresse du mp4 et `is_ai_generated` true. Sinon, par le Chrome de Pepper, quand Rayen est là :
  1. `bash scripts/leger.sh video.mp4 leger.mp4` : le navigateur n'accepte que 3,8 Mo.
  2. Barre de gauche, « Publication », donner le fichier au champ caché de la fenêtre, format **9:16**.
  3. Couverture : faire glisser le cadre sur un visage de Pepper, sans sous-titre.
  4. Légende : le titre puis la description de `emballage/ID.json`, sans `#shorts`. Allumer « mention IA ». Vérifier que « Partager sur Facebook » est **éteint** : c'est le profil personnel de Rayen.
  5. « Partager », attendre « Votre reel a été partagé », rouvrir le reel pour vérifier, écrire le lien dans la feuille.
- Instagram n'a pas de mode privé : le reel part quand la vidéo est publique sur YouTube.
- Les 49 anciennes publications : il les archive depuis son téléphone, le site web ne sait que supprimer. Ne jamais supprimer.

## Le calendrier et les approbations (audit, étape 3, 30/12/2026)
Feuille privée, onglet `Calendrier` : une ligne par vidéo, date, heure de Tunis, état, case « Ey » par plateforme, case « Publiée ». Le 8 tient l'état et la case « Publiée ». Une case « Ey » cochée est une **demande** : le chef la répète à Rayen avec le titre exact, et rien ne sort sans son « ey » écrit dans la conversation. Une histoire ne commence que quand toutes ses parties sont prêtes.

## Un agent par chaîne (02/01/2027)
Ordre de Rayen : « el videos yahebto b nafs l tartib 3la les chaines l kol », et un agent au rôle clair pour chaque chaîne.

| Chaîne | Agent | État |
| --- | --- | --- |
| YouTube | `14-youtube.md` | active |
| Instagram | `15-instagram.md` | active |
| Rumble | `16-rumble.md` | active, par le Chrome de Rayen |
| Dailymotion | `17-dailymotion.md` | active, par le Chrome de Rayen |
| TikTok | `18-tiktok.md` | en sommeil |
| Facebook | `19-facebook.md` | en sommeil |

**Le 8 devient le régisseur** : il donne la même partie aux 14, 15, 16 et 17, dans le même ordre et au même moment, puis lance `python3 scripts/sorties.py`. Il ne rend la main que quand la partie est sur toutes les chaînes actives. `sorties.py` refuse une partie 2 si la partie 1 n'y est pas.
- Partout, à partir de **Foghorn (102)**. Les histoires 001 et 101 restent sur YouTube et Instagram seulement : Rayen ne veut que du nouveau sur Rumble et Dailymotion.
- Une chaîne en panne ne bloque pas les autres : elle rattrape ensuite, dans l'ordre, et le 8 le dit à Rayen.
- Les heures viennent toujours de l'agent 12. Un agent de chaîne propose, le 12 décide.
