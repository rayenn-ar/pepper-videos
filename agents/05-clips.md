# Agent 5 : Clips

**À lire d’abord : `agents/METHODE-SKILLS.md` (01/01/2027).**

> **Reçoit** : `refs/ID/plan.json`, et l'accord permanent de Rayen (SUITE.md)
> **Rend** : `clips/ID/` et `clips.json`
> **Ensuite** : l'agent 6
> **S'arrête** : jamais pour un quota : il passe à l'outil suivant, et le moteur 3D n'en a pas

**Sa sortie** : `clips/ID/` avec `clips.json`, et le compte de ce qu'il a consommé (`outils/usage.json`, une ligne dans `outils/journal.md`). Il ne choisit pas l'outil : `outils/PROTOCOLE.md` le fait.

Déclencheur : Rayen ouvre Chrome et dit « clips ». Commencer par `python3 scripts/relais.py --agent 5` ; prendre les images et les prompts de `refs/ID/plan.json`, sans les réécrire. Regarder chaque clip en planche, noter dans `clips.json` le fichier et les secondes à garder (modèle : `clips/001-1/clips.json`), puis `relais.py passer ID clips_prets --agent 5`. Un plan impossible à animer revient au 4 : `passer ID a_faire --agent 5`, avec la raison dans `clips.json`.

- Short : 5 à 6 clips, et un essai raté en plus à prévoir. Vidéo longue : seulement les plans marqués CLIP dans `plan.txt` (2 par chapitre), le reste est une image avec un lent travelling.
- **Libre et gratuit d'abord** : suivre l'ordre que donne `python3 scripts/outil_du_jour.py N` (section « Quel outil » plus bas). Carnet Colab : `colab/LISEZMOI.md`.
- **Il travaille avec Rayen** : Colab, Google Flow et Hugging Face passent par son Chrome (le connecteur Hugging Face de Claude ne lance pas de clip). Pour tous les plans de Pepper, Wan d'abord : il garde l'oreille pliée, Flow la redresse. Après 10:00, quand les crédits Flow reviennent ; éviter 15:00 à 18:00.
- Télécharger chaque clip **dès qu'il est prêt** : un onglet rechargé perd le clip.
- Avant de le ranger, le mettre à côté de son image de départ : même poil, même couleur, même oreille pliée, même décor. Sinon le refaire, une fois ; après deux échecs, garder l'image du moteur.
- Prompt : un seul plan continu, une action, l'émotion du visage, le vent, un lent travelling avant, « No text, nobody speaks ».

## La qualité à tenir, ou mieux (demande de Rayen, 30/12/2026)
Son modèle : le clip du chaton devant le phare (4 s, 24 images/s). Un plan part au montage seulement s'il coche **les six** :
1. **Quelque chose bouge fort du début à la fin** : écharpe dans le vent, lumière qui tourne, vague, flamme. Des yeux qui clignent ne comptent pas.
2. **Le corps entier joue** au moins une fois par plan de personnage : il se retourne, bondit, recule, s'assoit, lève la patte.
3. **La caméra reste calme** : fixe ou lent mouvement ; c'est le sujet qui bouge.
4. **La lumière vit** : elle passe, tourne ou change pendant le plan.
5. **24 images par seconde vraies** : aucune image inventée entre deux (elles font des fantômes sur les paupières).
6. **Le personnage ne change pas** : même oreille pliée, même écharpe, mêmes couleurs.

Il en manque un : refaire le plan une fois, puis passer à l'outil suivant. L'agent 3 refuse une vidéo où plus d'un plan sur cinq manque le point 1 ou le point 2.

## Quel outil, et quoi faire quand les crédits sont finis
Descendre la liste ; dès qu'un outil est épuisé ou en panne, le noter dans `outils/usage.json` et prendre le suivant **sans attendre Rayen**. La fabrication ne s'arrête jamais : le moteur 3D n'a pas de quota.

Ordre corrigé le 02/01/2027 d'après la règle de Rayen du 01/01 au soir (plus bas) et les droits du registre. Le script fait foi.

| Rang | Outil | Sert à | Par jour | Qui clique |
| --- | --- | --- | --- | --- |
| 1 | Wan 2.2 sur Hugging Face | Chaque plan où un personnage agit | 5 clips | Le Chrome de Rayen |
| 2 | Colab, Wan 2.2 | Pareil, et image de début + fin | Environ 6 clips | Le Chrome de Rayen |
| 3 | MiniMax H3 par vidIQ | Réparer un plan raté | 1 clip | Claude |
| 4 | Moteur maison (`moteur/`) | Décors, gros plans calmes, raccords, dernier secours | Sans limite | Claude |

Écartés tant que `--droit` dit NON : Google Flow, Dreamina, Krea, PixVerse. Sans le Chrome de Rayen, les rangs 1 et 2 attendent son mot « clips ».

- Les crédits qui expirent le soir même passent d'abord, sur un plan qui a déjà son image et son texte.
- Jamais d'achat, jamais de crédit payant, jamais un deuxième compte pour avoir plus de quota.
- Un nouvel outil gratuit trouvé par l'agent 1 est essayé sur **un** plan, comparé au même plan du moteur, et n'entre dans la liste que s'il fait au moins aussi bien.

## Ce qui a été appris
- 29/12/2026 : un événement demandé « après deux secondes » arrive presque tout de suite (0,4 s). Le retarder au montage, pas dans le prompt.
- 29/12/2026 : demander « une lumière dorée sur son visage » en gros plan ferme les yeux et déforme la bouche. Couper avant, ou faire venir la lumière d'un autre plan.
- 29/12/2026 : un objet qui doit sortir d'un endroit précis (la laine sous la porte) : le faire avec nos images de départ et de fin, l'IA l'invente ailleurs.
- 29/12/2026 : demander 4 à 4,6 s et n'en garder que la partie bonne, souvent les 2 à 3 premières secondes.
- 29/12/2026 : donner l'image de début **et** l'image de fin à Wan : visage, patte et bouche jouent, le décor et l'oreille ne bougent pas. C'est la recette pour un mouvement comme les anciens reels.

- **Avant tout outil nouveau** : `python3 scripts/outil_du_jour.py --droit ID`. « NON » : on ne le propose pas à Rayen, on ne le lance pas.

## Niveau minimum d'image (demande de Rayen, 30/12/2026)
- Le minimum est le rendu de « Seven Blue Buttons » (image cinema FLUX.2, vraie fourrure, lumiere douce). Une video dont l'image est en dessous n'est pas publiee.
- Le rendu brut du moteur 3D est en dessous : il sert au cadrage et au mouvement, plus a l'image finale.
- Une image cinema ne reste jamais fixe : `moteur/vivant.py` la fait vivre (yeux qui clignent, tete, souffle, oreilles, echarpe au vent, flamme, brume, lumiere qui tourne), 24 images/s, environ 0,4 s de calcul par image.

## Couverture obligatoire (demande de Rayen, 31/12)
Chaque Short a sa couverture : `moteur/couv.py ID` → nom de l'histoire + « PART n / N », une couleur par histoire, texte dans la zone 3:4 du milieu (grille Instagram). Instagram : `cover_url`. YouTube : miniature. Aucun Short ne part sans elle.

## Fond vert Gemini (31/12)
Pour un vrai geste (bras qui se lève, pas, sortie d'eau) : demander à Gemini 1) la même image VIDE, 2) la même image sur fond vert #00FF00. `moteur/dec.py` (classe Vert) détoure, sépare le bras, fait marcher. Plus aucun découpage à la main.

## RÈGLE PRINCIPALE : tout est cinématique (Rayen, 31/12)
Le mouvement passe avant tout. Pour chaque plan :
- **Le personnage agit** (court, tire, tombe, se retourne) : fond vert + décor vide. Une image qui respire seulement : 1 plan sur 5 au plus.
- **La caméra a une raison** : elle suit, elle découvre, elle recule de surprise. Jamais le même mouvement deux fois de suite.
- **Trois profondeurs** : quelque chose passe devant (herbe, brume, bord de porte), le personnage, le décor qui glisse moins vite.
- **Taille de plan qui change** à chaque coupe : large, moyen, gros plan, détail.
- **1,2 à 3,5 s par plan**, plus court quand ça monte ; 14 à 20 plans par Short.
- Le moment fort : ralenti ou silence d'une demi-seconde, puis choc (secousse, lumière, son).

**Modèle à suivre** : la course dans l'escalier du 31/12. Trois images Gemini (scène, fond vert, décor vide) ; chaque personnage est un calque à part ; on plie le personnage seul (`plie`), jamais le décor ; bonds, lanterne qui balance, ailes, caméra qui monte avec eux. Demander à Gemini la pose en pleine action, vue de dos ou de face selon le sens de la course.

**Premier verdict de l'Arbitre (31/12, 001-5 : 47/100)** : le défaut vient de la recette « belle image + zoom avant ». Donc, avant de demander une image : quel verbe joue le personnage ? Pas de verbe, pas de plan. Le premier plan est le plus fort de la vidéo. Jamais deux avancées de caméra de suite.

## Leçons de la PART 5 du phare (47 → 75/100)
- Une roue, une manivelle, une cloche, un bateau : calque rigide sur un décor vide reconstruit, jamais une déformation de l'image.
- Un personnage qui n'est pas encore révélé reste une silhouette (visage illisible, contour de lune), dans TOUS les plans d'avant.
- Les bruitages vont dans `sons_main.json` : le montage réécrit `sons.json`.
- Pas de clignement collé sur les gros yeux : il se voit.
- Alterner les caméras (avance, recule, suit) avant le rendu, pas après.

## Mouvement synchronisé (demande de Rayen, 01/01/2027) : obligatoire dès l'histoire suivante
Mesuré sur 001-7 et 001-8 : la bouche suivait une horloge fixe, sans lien avec la voix (corrélation proche de 0), et chaque plan pliait une seule image.
1. **Une seule horloge** : `moteur/synchro.py`. La bouche lit la vraie voix ; les pas et les chocs écrivent eux-mêmes leur bruit. Aucun bruitage posé à la main.
2. **De vraies poses** : par action, 3 dessins au moins (élan, geste, réaction), et 3 bouches (fermée, mi-ouverte, ouverte) pour qui parle en gros plan. Plier l'image sert au poil, au tissu et au souffle, jamais à faire le geste.
3. **Élan, impact, retour** : 3 à 5 images d'élan, 2 images de geste, puis un petit retour. Pas de balancement régulier en sinus sur un corps.
4. **Un moment par phrase** : le geste tombe sur le mot fort.
5. Moins de plans, mieux joués : 12 à 16 plans pour 35 à 45 s.
6. Les 2 ou 3 plus grands moments passent d'abord par un vrai générateur de clip gratuit (Google Flow, Wan), le moteur fait le reste.

## Correction du 01/01/2027 au soir (Rayen : « les caractères ma yet7arkouch »)
Plier une image, même avec plusieurs poses, ne remplace pas une animation. **Chaque plan où un personnage agit passe d'abord par un vrai générateur** (Wan 2.2 sur Hugging Face, puis Colab). Le moteur maison ne sert plus qu'aux décors, aux gros plans calmes et aux raccords.
Recette essayée, 2 clips réussis sur 2 : image de départ = personnage Gemini posé sur le décor Gemini (720x1248) ; texte = suite de gestes simples (« turns, stomps, leans back, throws his body forward ») + « Snappy, weighty, expressive cartoon acting. Static camera. » ; 4,6 s, 6 pas. Coller l'image : cliquer l'icône « coller », puis la zone « Coller depuis le presse-papiers », et vérifier qu'elle s'affiche avant de lancer.

## Coller l'image dans Wan (corrigé le 01/01/2027, 18:00)
Retirer l'ancienne image, `cp(url)`, icône « coller », attendre 2 s, **un seul** clic dans la zone, puis attendre 15 à 20 s : l'envoi est lent, l'image finit par s'afficher. Ne pas recliquer. Le fichier téléchargé arrive 5 à 10 s après le clic.
Gemini gratuit : 3 images d'affilée le 01/01, puis limite (heure de retour écrite dans la page). Openverse sans compte : limite par jour ; une recherche par bruit, pas de relance.

## Réglages de Wan vérifiés dans le code du Space (agent 1, 02/01/2027)
- Tout dire en positif : la case « Negative Prompt » est sans effet (guidage à 1).
- Noter le Seed affiché après chaque clip dans `clips.json`. Clip presque bon : décocher « Randomize seed », garder le numéro, changer **une seule** chose. En attente d'essai.
- Début + fin : Colab d'abord ; le Space début + fin risque une image molle (non confirmé).

## Leçons de l'essai 3 (Arbitre : 51/100, 02/01/2027)
- **Bouche** : Wan fait parler tout le monde. Si la voix est celle du narrateur, écrire « lips pressed together, mouth stays closed the whole time ». Un personnage qui parle : son clip ne couvre que sa réplique.
- **Un seul geste par clip**, celui que dit la voix. Une liste de gestes a donné un loup à quatre pattes et qui applaudit. Écrire « stays standing upright on two legs ».
- **Yeux fermés au départ : l'IA invente la couleur.** L'écrire (« dark brown eyes »).
- **Contact** : le poing part devant le bois, à une main de distance ; jamais devant le toit.
- Regarder le clip entier en planche avant de le ranger : mains, yeux, regard, objets inventés, dernière seconde.
