#!/usr/bin/env python3
"""controle_final.py VIDEO.mp4 [--longue] [--ranger DOSSIER [--texte FICHIER]]
Dernier contrôle technique avant Rayen, sans jeton Claude. BON = 0, sinon la liste des fautes avec les secondes.
--ranger : seulement si BON, copie « PRET - titre.mp4 » (et « PRET - titre et description.txt ») dans le dossier de l'histoire.
Il ne juge pas l'histoire ni le dessin : c'est l'agent 3, avec planches.py."""
import json, os, re, shutil, subprocess, sys


def lancer(*a):
    return subprocess.run(a, capture_output=True, text=True)


def controler(v, longue=False):
    fautes = []
    p = lancer('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', v)
    if p.returncode:
        return ['fichier illisible']
    d = json.loads(p.stdout)
    im = next((s for s in d['streams'] if s['codec_type'] == 'video'), None)
    so = next((s for s in d['streams'] if s['codec_type'] == 'audio'), None)
    duree = float(d['format']['duration'])
    if not im:
        return ["pas d'image"]
    taille = (int(im['width']), int(im['height']))
    if taille != ((1920, 1080) if longue else (1080, 1920)):
        fautes.append(f'taille {taille[0]}x{taille[1]}')
    if not longue and not 10 <= duree <= 60:
        fautes.append(f'durée {duree:.1f} s pour un Short')
    f = lancer('ffmpeg', '-hide_banner', '-i', v, '-an', '-vf', f'blackdetect=d=0.4:pix_th=0.06,freezedetect=n=0.0005:d={9 if longue else 3}', '-f', 'null', '-')
    if f.returncode:
        fautes.append('image abîmée, lecture impossible en entier')
    fautes += [f'écran noir de {a} à {b} s' for a, b in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', f.stderr)]
    fautes += [f'image figée à partir de {a} s' for a in re.findall(r'freeze_start: ([\d.]+)', f.stderr)]
    if not so:
        return fautes + ['pas de son']
    if abs(float(so.get('duration', duree)) - duree) > 0.5:
        fautes.append("le son et l'image n'ont pas la même longueur")
    s = lancer('ffmpeg', '-hide_banner', '-i', v, '-vn', '-af', 'silencedetect=n=-50dB:d=2,ebur128=peak=true', '-f', 'null', '-').stderr
    fautes += [f'silence à partir de {a} s' for a in re.findall(r'silence_start: (-?[\d.]+)', s)]
    fin = s[s.rfind('Summary:'):]
    i, c = re.search(r'I:\s+(-?[\d.]+|-inf) LUFS', fin), re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', fin)
    if i and not -20 <= float(i[1]) <= -11:
        fautes.append(f'volume {i[1]} LUFS (attendu entre -20 et -11)')
    if c and float(c[1]) > 0:
        fautes.append(f'son saturé ({c[1]} dBFS)')
    return fautes


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    fautes = controler(a[0], '--longue' in a)
    if fautes:
        print('À REVOIR'); print('\n'.join(' - ' + x for x in fautes)); sys.exit(1)
    print('BON (technique)')
    if '--ranger' in a:
        ou = a[a.index('--ranger') + 1]
        if not os.path.isdir(ou):
            sys.exit('Dossier introuvable : ' + ou)
        titre = re.sub(r'^\d+-\d+ - ', '', os.path.splitext(os.path.basename(a[0]))[0])
        shutil.copy2(a[0], os.path.join(ou, f'PRET - {titre}.mp4'))
        if '--texte' in a:
            shutil.copy2(a[a.index('--texte') + 1], os.path.join(ou, 'PRET - titre et description.txt'))
        print('Rangé dans', ou)
