# Reprendre le travail ici (29/12/2026, 11:20)

Lire ensuite : `METHODE.md`, `agents/ORCHESTRE.md`, `statut.json`. Répondre en tunisien, lettres latines, court.

## Règles
- Chaque Short dure 30 s, en anglais. Rien ne devient public sans le « ey » du propriétaire pour cette vidéo précise.
- Pas de vidéos d'autres chaînes. Mots de passe jamais demandés ni tapés.
- Les textes des histoires restent dans la feuille Claude privée « Pepper: suivi des 600 Shorts », jamais dans ce dépôt public.

## Où on en est : Short 001-1
- `clips/001-1/clip1.mp4` : prêt, recadré en vertical.
- Clip 2 (Wan) : PERDU le 29/12 à 11:30, l'onglet Gradio a été rechargé. À refaire (quota : 2 clips par jour sans compte). Clips 3, 4, 5 (Flow) : faits. À prendre dans le dossier `yt_shorts` du Bureau, s'ils y ont été téléchargés. Sinon les télécharger depuis Flow et l'onglet Gradio.
  - clip 2 : 480x832, 3,56 s, Pepper se cache les yeux puis ouvre la bouche
  - clip 3 : 720x1280, 8 s, porte et laine ; la porte s'ouvre à tort entre 2,6 et 5,1 s
  - clip 4 : 720x1280, 8 s, laine contre écharpe ; oreille pliée perdue après 1 s, cadrer serré
  - clip 5 : 720x1280, 8 s, porte et chat noir ; garder jusqu'à 2,9 s, puis `refs/001-1/F_fin.jpg`
- Montage ESSAYÉ ET VALIDÉ le 29/12 à 13:25 : 30,00 s produites en 43 s, 11 plans, images de secours à la place des clips manquants. Commande : `python3 scripts/monter.py scenes/001-1-30s.montage.json DOSSIER_CLIPS sortie.mp4` avec clip1.mp4 à clip5.mp4. Le dossier `polices/` n'existe toujours pas : les sous-titres ne sont pas en « Baloo 2 ExtraBold ». Personne n'a encore regardé ni écouté un montage complet.

## Reste à régler avant de continuer (demande du propriétaire : tout régler d'abord)
1. Dossier `yt_shorts` relié au chat (chat commencé depuis Claude Desktop).
2. Hugging Face : compte et connecteur, puis vérifier que la tâche de 20:36 y a accès.
3. TikTok et Instagram : à relier dans Windsor.
4. Son programme de 11 agents : 3 existent (le 3, qualité, reste à programmer), 8 à définir avec lui.
   - Bascule des outils câblée le 29/12 (`outils/PROTOCOLE.md`) : reste à la faire appliquer par l'agent qui fabrique.
   - MiniMax H3 par vidIQ est le seul outil `valide`, mais son usage commercial est « non confirmé » : à régler avant de monétiser.
5. Qui fait quoi chaque jour, et à quelle heure.

Tâches programmées actives : Search Stories 08:40, agent outils 20:36, rapport du vendredi 19:11.
Flow : 8 crédits restants le 29/12, remis à 10:00 chaque jour.
