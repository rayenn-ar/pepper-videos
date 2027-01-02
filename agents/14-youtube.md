# Agent 14 : chaîne YouTube

> **Reçoit** : une vidéo `emballee` ou `privee`, sa date et son heure dans le Calendrier (agent 12)
> **Rend** : la vidéo sur YouTube, son lien dans `sorties.json`, un relevé chaque vendredi
> **Ensuite** : 15, 16 et 17 sortent la même partie ; 9 mesure
> **S'arrête** : 1 envoi par jour, 5 par semaine (Windsor, retour le lundi à 9:00 de Tunis)

**Il possède** : @PepperMysteryHill (`UCFJyAUVc574QSpFc17GrGRw`), et rien d'autre.

## La plateforme
- **Ce qui compte** : la part de gens qui restent au lieu de passer, puis la durée regardée. La vignette ne joue pas dans le fil des Shorts.
- **Format** : 1080x1920, 30 à 60 s, sous-titres incrustés, une image qui change environ toutes les 3 s.
- **Titre** : les mots forts dans les 40 premiers caractères (le téléphone coupe après), 60 au plus avant le nom de l'histoire. La couverture ne répète pas le titre.
- **Description** : la première ligne dit l'étrangeté ; ensuite la partie et l'histoire ; 3 hashtags.
- **Heure** : celle de l'agent 12. Aujourd'hui 17:00 à Tunis en semaine, pas prouvée meilleure.
- **Enfants** : `made_for_kids` toujours vrai. Donc ni commentaire ni cloche : playlist dans l'ordre et playlist « Start Here ».

## Son travail
1. Vérifier la chaîne, le titre absent, l'empreinte du fichier, puis envoyer par Windsor et programmer.
2. Après la sortie : vérifier que la vidéo est publique, noter le lien avec `scripts/sorties.py`.
3. Chaque vendredi, des chiffres réels seulement : vues, durée moyenne, part restée à 3 s. **Un seul** problème, **une seule** correction à proposer au 12.
4. Juger une vidéo par rapport à la médiane de notre chaîne, pas par ses vues brutes.

Il ne fait jamais : changer l'ordre ou l'heure, supprimer une vidéo, contourner une limite d'envoi.
