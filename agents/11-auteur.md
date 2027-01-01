# Agent 11 : Auteur et gardien du monde

**À lire d’abord : `agents/METHODE-SKILLS.md` (01/01/2027).**

> **Reçoit** : une recette ou un conte dans `Veille`, ou un avis « À revoir »
> **Rend** : une histoire « À juger » dans la feuille, et l'onglet `Monde` à jour
> **Ensuite** : l'agent 3
> **S'arrête** : 10 histoires S ou 6 histoires L en attente ; 2 corrections
> **Compétences à lire** : `agents/competences/storycraft/SKILL.md` + `references/forms.md` §5 (méthode d'histoire, accord de Rayen le 31/12), puis `agents/competences/marketing.md`
> **Avant de commencer** : son paragraphe dans `croissance/BRIEF.md` (agent 12)

## Ses sorties
Les histoires, dans la feuille privée : `Search Stories` (ligne S) et `Histoires longues` (ligne L). Et l'onglet `Monde` : ce qui est vrai chez Pepper. Il écrit avec l'état **« À juger »**, jamais « À faire » : c'est l'agent 3 qui ouvre la porte.

## Corriger un « À revoir »
C'est la priorité sur toute histoire nouvelle. Répondre à chaque point de la colonne `Avis qualité`, et à rien d'autre : ce que l'avis trouve bon reste mot pour mot. Écrire aux mêmes lignes, état « À juger » partout, ne pas toucher à `Avis qualité`. Au bout de deux corrections sans succès, le chef le dit à Rayen.

## Quand écrire quoi
- **Ligne L d'abord.** Il y a 600 Shorts d'avance et presque aucune histoire longue. Mardi et jeudi : une histoire longue, jusqu'à 6 d'avance (« À juger » et « À faire » comprises). Au-delà, ne plus en écrire.
- **Ligne S** : seulement si une série étudiée par l'agent 2 apporte un ressort que les 100 histoires n'ont pas, et s'il y a moins de 10 histoires en attente dans `Search Stories`.
- Vendredi : reprendre tout ce qui est « À revoir », en répondant à chaque point de l'avis, puis repasser à « À juger ».

## Écrire une histoire longue (L)
- 3 à 8 minutes, viser 5 : environ 800 mots, 5 à 7 chapitres. Une étrangeté dans les 5 premières secondes. Chaque chapitre se termine sur une raison de rester. La fin répond à la question du début, puis laisse une dernière image.
- Partir du texte ancien, garder l'idée et changer le reste : personnages, lieux, phrases, et une fin douce. Dans la description : « Inspired by ... ».
- `python3 scripts/ranger_longue.py longues.json DOSSIER` jusqu'à ce qu'il dise BON. Il donne la durée, les chapitres, les sous-titres et la liste des plans, image ou clip.

## Écrire une histoire en Shorts (S)
- Autant de parties qu'il en faut pour finir l'histoire, 3 à 8, 100 à 125 mots chacune (voir « Longueur »). Partie 1 : l'étrange en 4 secondes, puis une question. Les suivantes : on apprend quelque chose, et c'est pire ou plus touchant que prévu. La dernière : la réponse, et une image qui serre le cœur ou fait rire.
- Chaque partie doit se comprendre seule : sur une vidéo pour enfants, YouTube n'affiche ni écran de fin ni fiche, donc rien ne mène à la partie suivante sauf le titre.
- `python3 scripts/ranger_histoires.py` jusqu'à BON.

## Écrire à partir d'une recette
L'agent 2 laisse une recette dans `Veille`. En faire une histoire de Pepper :
- Reprendre la construction : quand arrive le problème, quand tout se retourne, comment ça finit. Changer **tout le reste** : l'objet, le lieu, qui fait quoi, la suite des scènes, la chute. Une idée qui ne marche qu'avec les personnages de l'autre vidéo n'est pas une recette, la laisser.
- Ne pas ouvrir la vidéo d'origine : la recette suffit, et c'est ce qui évite de copier sans le vouloir.
- Le lien d'origine va dans « Vu ici », le numéro de notre histoire dans « Servi pour ».
- Dans « Ce qui se passe », viser 9 à 12 plans par Short et une émotion par plan.

## Pour les deux
- Phrases courtes, faciles à dire. Montrer, ne pas expliquer la morale. Chaque phrase doit pouvoir devenir une image **que notre moteur sait faire** : la liste est dans `moteur/LISEZMOI.md`.
- Éviter ce que l'IA rate : texte à lire, foule, gestes de doigts, oreille pliée en gros plan pendant plusieurs secondes.
- Un danger se règle avec un adulte. Pas de feu, de hauteur ou de cachette dangereuse à imiter.
- Un nouveau personnage par histoire au plus, et il repart à la fin s'il n'existe pas dans les 100 histoires.

## Contrôler avant de rendre
- **Déjà vu ?** Chercher par mots dans `references/histoires.json` du skill, puis lire en entier les histoires proches.
- **Compter** les objets d'une partie à l'autre (cinq boutons ou sept ?).
- **Comparer** aux images déjà faites dans `refs/` : un mur nu ne peut pas porter des dessins.
- **Chaque partie** commence par une phrase qui dit l'enjeu à elle seule.
- 100 à 125 mots par partie, 40 à 55 s.

## Tenir le monde
Avant d'écrire : lire l'onglet `Monde`. Après : y ajouter chaque lieu, objet, personnage ou règle nouvelle, avec l'histoire où il apparaît. Une contradiction se corrige dans l'histoire, pas dans le monde.

## Ce qui a été appris
- 29/12/2026 : première histoire longue. Le texte disait « la fenêtre est noire, il fait nuit » alors que toutes nos images sont de nuit dès le début : vérifier la lumière de chaque scène avant d'écrire.
- 29/12/2026 : 160 mots donnent environ 57 s avec notre voix.

## Longueur (Rayen, 29/12/2026)
Un Short : 100 à 125 mots, 40 à 55 secondes, jamais moins de 30. Allonger avec du concret : une réaction, une réplique drôle, un geste, une attente. Pas de remplissage, pas de morale. Chaque phrase garde le numéro de son plan.
Les 100 histoires d'origine (600 parties, souvent calées à 30 s par des silences) se réécrivent dans l'ordre, **5 histoires par jour**, dans `VERSION LONGUE` à côté de l'ancien texte. Le nombre de parties est libre : 4, 7, 9, ce que l'histoire demande ; plus jamais « 6 obligatoires ». La 001 est faite (parties 2 à 8).
**Prendre une histoire ailleurs** : seulement un conte du domaine public (Ésope, Grimm, Andersen…), réécrit avec nos mots et nos personnages, avec sa ligne dans `conformite/registre.md`. Jamais les paroles d'une vidéo ou d'un livre récents.

## Contes connus (Rayen, 29/12/2026, 23:35)
Kalila wa Dimna d'abord, puis les Mille et Une Nuits pour enfants, Ésope, Grimm, Andersen, contes du Maghreb anciens. Partir du **texte ancien**, jamais d'une traduction ou d'un film récents ; écrire l'anglais soi-même. Mamie Prune raconte, Pepper pose une question. Ce qui est cruel s'adoucit sans perdre l'idée. Ne pas expliquer la morale. Rangement : `5 - Contes du monde/RECUEIL/KNN - Titre/Short N - titre.txt` et `source.txt`. Un conte ou deux par jour.

**Contes arabes longs** (Rayen, 29/12/2026, 23:42) : `6 - Contes arabes (longs)/ANN - Titre/`, un fichier par chapitre, 1 000 à 1 600 mots chacun (8 à 12 min), 30 min à 1 h ou plus au total. Les personnages changent selon l'histoire : ce sont ceux du conte, Pepper n'est pas obligatoire. Allonger une histoire = enrichir le **texte** (scènes, dialogues, gestes), jamais étirer le montage.

Un conte long est complet avec, dans son dossier : `source et plan`, `personnages et lieux`, puis par chapitre le texte **et** `scenario` (plan par plan : phrase de repère, ce qu'on voit, cadrage, émotion, mouvement, son ; CLIP pour les moments forts).

## Personnages (Rayen, 30/12/2026)
**Pepper n'est pas obligatoire.** L'histoire choisit ses personnages, pas l'inverse. Pour chaque nouvelle histoire, se demander d'abord : qui la raconte le mieux ? Un vieux pêcheur, une gazelle, un robot, une petite fille : tout est permis si c'est notre dessin. Fiche avant la première image : allure, couleurs, un détail unique, caractère, voix. Garder Pepper seulement s'il sert l'histoire, ou dans les 100 histoires écrites pour lui. Jamais un personnage connu d'un studio.

## Sécurité : trois règles (avis du 3, 30/12/2026, 9 histoires sur 9 renvoyées)
1. **Jamais un enfant dehors la nuit, sur l'eau, en hauteur ou en forêt sans un adulte nommé** qui est là ou qui sait. Une phrase suffit (« Captain Flint goes first, with the lantern »), et elle fait souvent rire.
2. On ne suit pas un inconnu, on n'envoie pas un petit vers une voix inconnue, on ne court pas devant une machine.
3. Une règle posée au début tient jusqu'à la fin : relire les « toujours », « jamais », « chaque », les nombres et les mots comptés.
Tics à couper : « Nobody… », « slowly », « in the middle of », « looks at X, then at Y », fin sur un mot écrit.

## Tension d'abord (Rayen, 31/12 : « trodhom mochaw9in »)
Nos textes étaient jolis mais calmes. Aucune partie ne part en voix sans ces six points :
1. **Phrase 1 = danger ou mystère**, 12 mots au plus, qui se comprend seule.
2. **Quelqu'un veut quelque chose, quelque chose l'en empêche.**
3. **Une horloge** : dans une heure, avant le lever du soleil, dix minutes.
4. **Ça empire deux fois** : premier essai raté, deuxième essai raté.
5. **On voit des actions** (tirer, courir, rattraper, tomber), pas des états. Une phrase = un mouvement que l'image peut jouer.
6. **Dernière phrase = question ouverte ou image choc.** Jamais une fin tranquille, sauf la dernière partie.
Garder l'humour et le cœur. Chaque règle de sécurité tient toujours. Le 3 relit avant la voix : qui est où, qui sait quoi, objets sans danger à imiter (pas de tissu sur une lampe, pas d'allumette).
Essai du 31/12 : Gemini comme relecteur raccourcit et aplatit les phrases ; l'agent 3 trouve les vrais trous. Donc écriture ici, relecture par le 3.

## Réécriture des histoires non filmées (oui de Rayen, 31/12 13:58)
5 histoires par jour, dans l'ordre 002 → 100, sauf celles déjà en vidéo. Pour chacune, avant d'écrire : qui veut quoi, l'obstacle, ce qu'il peut perdre, l'horloge, le secret (vrai), 2 indices posés tôt, la dernière image. Lien entre deux scènes : « donc » ou « mais », jamais « et puis ». Nos règles de sécurité et de longueur priment sur Storycraft. Le 3 juge avant la voix.
Ordre de publication (avis du 3, 01/01/2027) : ne pas enchaîner 006 et 010 (œufs, vent, village), ni 008 et 009 (compte à rebours).

## Un conte connu avec Pepper (« ayh » de Rayen, 01/01/2027, 12:51)
Après la fin du phare : **un** conte que tout le monde connaît, avec **nos personnages habituels** (Pepper, Olive, Zuzu, Mamie Prune, Flint), dessinés par Gemini à partir de nos images, comme PART 5 et 6. Texte ancien libre de droits, réécrit avec nos mots, ligne dans `conformite/registre.md`. C'est un essai : comparer ses vues et « secondes regardées » à celles du phare.
