# scripts/ : qui se sert de quoi

| Script | Agent | À quoi il sert |
| --- | --- | --- |
| `relais.py` | tous | où en est chaque vidéo, à qui le tour ; refuse un passage quand une pièce manque |
| `etude.py` | 12 | les pourcentages (type, durée, jour, heure, pays) à partir de `croissance/observations.csv` |
| `passeport.py` | tous | 12 tampons par vidéo, avec la pièce ; données en privé ; refuse PRET s'il en manque un |
| `verifier_equipe.py` | 0 | contrôle les fiches : chaque agent a son entrée, sa sortie, son suivant, et tout fichier cité existe |
| `etude_video.js` | 2 | regarder une vidéo entière dans le navigateur, sans la télécharger |
| `ranger_veille.py` | 2 | la veille → la feuille et le dossier `4 - Idees trouvees` |
| `ranger_histoires.py`, `ranger_longue.py` | 11 | vérifier une histoire et la ranger |
| `arbitre.py` | 13 | mouvement vrai de chaque plan, caméra, rythme, son, et planches du mouvement |
| `planches.py` | 3 et 6 | toutes les images d'une vidéo, à regarder |
| `controle_final.py` | 3 | dernier contrôle technique, puis range la vidéo prête dans le dossier de son histoire |
| `preparer.sh` | 4 et 6 | installer le moteur et les voix dans une session neuve |
| `outil_du_jour.py` | 5 | avec quel outil faire les clips aujourd'hui |
| `voix.py`, `voix30.py`, `poser.py`, `voix.json` | 6 | la voix |
| `son.py`, `fredon.py` | 6 | bruitages, musique, la berceuse |
| `monter.py` | 6 et 3 | le mp4, à partir de `scenes/` |
| `leger.sh` | 8 | la version de moins de 3,8 Mo pour Instagram par le navigateur |
| `envoi.sh` | 8 | mettre le mp4 à une adresse que YouTube peut lire |

**Ancienne méthode, rendu 3D complet : ne plus s'en servir** (le skill `pepper-shorts` les cite encore) : `rendu.sh`, `assembler.sh`, `apercu.sh`, `controle.py`, `depot.sh`, `plan_laine.py`, `plan_phare.py`.
| `mixeur.py` | 6 | Vrais bruits enregistrés posés sur leur pic, voix éclaircie, tout baisse sous la voix |
- `sorties.py` : où chaque partie est sortie (YouTube, Instagram, Rumble, Dailymotion). Refuse une partie si celle d'avant n'y est pas.
