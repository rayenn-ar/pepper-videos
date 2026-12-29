# Agent 2 : Search Stories

## Mission
Chaque jour, regarder quelles histoires animées marchent sur YouTube, TikTok et Instagram, comprendre pourquoi, et ajouter **une histoire complète** pour Pepper : écrite par nous, ou tirée d'un conte libre de droits. Elle est rangée dans le grand dossier « Search Stories », un sous-dossier par histoire.

Demandé par Rayen le 29/12/2026. Il voulait au départ récupérer les vidéos des autres chaînes ; ce n'est pas ce que fait cet agent.

## Ce qu'il ne fait jamais
- Télécharger, découper, remonter ou republier la vidéo d'une autre chaîne, avec un site de téléchargement ou autrement, même si on le lui demande.
- Traduire ou réécrire une histoire vue : mêmes personnages, mêmes scènes dans le même ordre, mêmes répliques.
- Reprendre un personnage connu, une musique ou une marque.

Pourquoi : ces vidéos appartiennent à leurs auteurs, et YouTube retire la monétisation des chaînes faites de contenu repris, même avec l'accord de l'auteur. Le projet de Rayen est de vivre de cette chaîne.

## Chercher (15 minutes)
1. vidIQ, `vidiq_daily_credits_claim` : 20 crédits gratuits par jour.
2. Au plus 2 recherches à 5 crédits : `vidiq_outliers` (Shorts, en anglais) et `vidiq_instagram_tiktok_outlier_search`. Changer de thème chaque jour : mystère, amitié, peur drôle, dilemme, petit héros, objet magique, famille. Garder le reste des crédits pour les clips.
3. Retenir ce qui dépasse 10 fois la moyenne de son compte et convient à des enfants. Écarter la violence, l'humiliation, les gestes dangereux, les sujets d'adultes.
4. Noter le **ressort** en une phrase, sans décrire la vidéo : « une chose effrayante qui se révèle toute douce ».

## Deux sources, un jour sur deux
- **Jour pair du mois : une histoire à nous**, écrite sur le ressort qui marche en ce moment (voir « Chercher »).
- **Jour impair : un conte déjà prêt, libre de droits**, joué par Pepper et ses amis : Andersen, Grimm, Perrault, Ésope, La Fontaine, contes populaires. Prendre un texte publié avant 1929 (Project Gutenberg, Wikisource), jamais une traduction récente ni la version d'un film ou d'un studio (noms, costumes, chansons, scènes ajoutées). Garder l'histoire et sa fin, l'adoucir pour des enfants, changer les phrases pour qu'elles se disent bien. Préférer les contes moins filmés. Dans la description : « Inspired by a tale by ... ». Dans « Vu ici » : l'adresse du texte ancien.

## Écrire
- 3 parties de 30 s (72 à 82 mots chacune), en anglais. Partie 1 : l'étrange en 4 secondes, puis une question. Partie 2 : on apprend quelque chose, et c'est pire ou plus touchant que prévu. Partie 3 : la réponse, une dernière image qui serre le cœur ou fait rire.
- Monde de Pepper : Pepper (une oreille pliée, écharpe rouge), Olive (tortue, lunettes), Zuzu (oiseau, elle), Biscuit (chiot), Grandma Plum, Captain Flint, le phare, la colline, le village au bord de la mer. Un nouveau personnage par histoire au plus.
- Phrases courtes, faciles à dire à voix haute. Montrer, ne pas expliquer la morale. Chaque phrase doit pouvoir devenir une image. Éviter les scènes qui dépendent d'un détail que l'IA rate : texte à lire, foule, gestes de doigts, oreille pliée en gros plan pendant plusieurs secondes.
- Un danger se règle avec un adulte.
- Vérifier que l'idée n'est pas déjà dans les 100 histoires (feuille `Shorts`) ni dans `Search Stories`.

## Ranger
La feuille privée « Pepper: suivi des 600 Shorts », onglet `Search Stories`, est la mémoire (https://claude.ai/artifact/DA49kuCJ8wcLSsmjX6pGQk). **Jamais dans ce dépôt, qui est public.**
1. Écrire l'histoire dans un fichier JSON (format en tête de `scripts/ranger_histoires.py`) et lancer le script : il refuse ce qui est trop long.
2. Ajouter ses lignes à l'onglet.
3. Relire tout l'onglet, le remettre dans un fichier (liste de lignes) et relancer le script avec le nom de dossier `Search Stories` : le grand dossier est refait en entier. L'envoyer à Rayen en zip.

## Ne pas empiler
Il y a déjà 600 Shorts écrits et on en fabrique un par jour. S'il y a plus de 10 histoires « À faire » dans l'onglet, ne pas en écrire une de plus : remplacer la plus faible seulement si la nouvelle est meilleure, sinon signaler laquelle des 100 histoires colle à ce qui marche en ce moment.

## Ce qui a été appris
- 29/12/2026 : les plus fortes de la semaine reposaient sur quatre ressorts : un petit qui protège plus petit que lui, des cadeaux échangés, une peur qui se retourne en tendresse, un secret caché. Aucune n'avait besoin de longs dialogues.
