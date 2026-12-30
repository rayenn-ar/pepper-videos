#!/usr/bin/env python3
"""monter.py montage.json DOSSIER_CLIPS sortie.mp4 : monte un Short 1080x1920 ou une vidéo longue 1920x1080, 30 images/s.
montage.json : {"son": "x.mp3", "format": "16:9", "plans": [...], "textes": [[debut, fin, "phrase avec *mot fort*"], ...]}
« format » : absent ou "9:16" pour un Short, "16:9" pour une vidéo longue (sous-titres plus petits, tout en bas).
Un plan : {"duree": s, "src": "clip3.mp4", "de": s, "a": s, "zoom": 1.0, "x": 0.5, "y": 0.5, "secours": "image.jpg", "zoom_fin": 1.08, "couleur": "eq=..."}
  - la portion [de, a] du clip est étirée ou accélérée pour durer exactement « duree » ;
  - « zoom » recadre autour de (x, y) ; « zoom_fin » ajoute un lent travelling ;
  - si « src » manque dans DOSSIER_CLIPS, l'image « secours » est montrée avec un lent travelling, pour essayer le montage avant d'avoir les clips.
Chaque plan est un fichier à part, gardé dans _plans/ : changer un plan ne refait que celui-là."""
import sys, os, json, subprocess, hashlib, re

F, W, H = int(os.environ.get('IPS', '30')), 1080, 1920
ENC = ['-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(F), '-video_track_timescale', '15360']


def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        sys.exit('ffmpeg : ' + r.stderr[-1500:])


def plan(p, i, clips, base, tmp):
    n = round(p['duree'] * F)
    src = os.path.join(clips, p.get('src') or '-')
    reel = os.path.exists(src)
    cle = hashlib.md5(('v3' + json.dumps(p, sort_keys=True) + f'{W}x{H}' + str(reel) + (str(os.path.getsize(src)) if reel else '') + (hashlib.md5(open(os.path.join(base, p['secours']), 'rb').read()).hexdigest() if p.get('secours') and os.path.exists(os.path.join(base, p['secours'])) else '')).encode()).hexdigest()[:10]
    out = f"{tmp}/{i:02d}_{cle}.mp4"
    if os.path.exists(out):
        return out, reel
    z, x, y, zf = p.get('zoom', 1.), p.get('x', .5), p.get('y', .5), p.get('zoom_fin', 1.)
    # couvre 1080x1920 sans déformer, puis zoom fixe autour de (x, y)
    cadre = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
    if z > 1:
        cadre += f",crop={W}/{z}:{H}/{z}:(iw-ow)*{x}:(ih-oh)*{y},scale={W}:{H}:flags=lanczos"
    lent = f",scale={2 * W}:{2 * H},zoompan=z='1+{zf - 1:.4f}*on/{n}':x='(iw-iw/zoom)*{x}':y='(ih-ih/zoom)*{y}':d=1:s={W}x{H}:fps={F}" if zf > 1 else ''
    fin = ',' + p['couleur'] if p.get('couleur') else ''
    if reel:
        k = p['duree'] / (p['a'] - p['de'])
        vit = f"setpts={k:.5f}*(PTS-STARTPTS)"
        # ralenti : images intermédiaires calculées, sinon le mouvement saccade
        # même chose pour un clip à 16 images/s (Wan) joué à vitesse normale
        ips = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().strip(',') or '30', {'__builtins__': {}})
        vit += f",minterpolate=fps={F}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" if ips / k < 22 else f",fps={F}"
        ent = ['-ss', str(p['de']), '-t', str(p['a'] - p['de'] + .3), '-i', src]   # un peu de marge : l'interpolation mange les dernières images
        vf = f"{vit},{cadre}{lent}{fin},unsharp=5:5:0.4:5:5:0,tpad=stop_mode=clone:stop_duration=1,format=yuv420p"
    else:
        ent = ['-framerate', str(F), '-loop', '1', '-i', os.path.join(base, p['secours'])]
        vf = f"{cadre}{lent or ''}{fin},format=yuv420p"
    run(['ffmpeg', '-v', 'error', '-y', *ent, '-vf', vf, '-frames:v', str(n), *ENC, out[:-4] + '.tmp.mp4'])
    os.replace(out[:-4] + '.tmp.mp4', out)
    return out, reel


def ass(T, police):
    t = lambda s: f"{int(s // 3600)}:{int(s // 60 % 60):02d}:{s % 60:05.2f}"
    L = [f"Dialogue: 0,{t(a)},{t(b)},P,,0,0,0,,{{\\fad(60,40)\\t(0,110,\\fscx104\\fscy104)\\t(110,200,\\fscx100\\fscy100)}}"
         + re.sub(r'\*(.+?)\*', r'{\\c&H3FD0FF&}\1{\\c&HFFFFFF&}', x) for a, b, x in T]
    return (f"[Script Info]\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
            "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
            f"Style: P,{police},{'74' if W > H else '92'},&HFFFFFF,&HFFFFFF,&H2A1408,&H80000000,0,0,0,0,100,100,0,0,1,{'5,2,2,260,260,64' if W > H else '7,3,2,110,150,520'},1\n\n[Events]\n"
            "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n" + '\n'.join(L) + '\n')


def main(cfg, clips, sortie):
    global W, H
    C, base = json.load(open(cfg, encoding='utf8')), os.path.dirname(os.path.abspath(cfg))
    W, H = (1920, 1080) if C.get('format') == '16:9' else (1080, 1920)
    tmp = os.path.join(os.path.dirname(os.path.abspath(sortie)), '_plans')
    os.makedirs(tmp, exist_ok=True)
    fs, t = [], 0
    for i, p in enumerate(C['plans'], 1):
        f, reel = plan(p, i, clips, base, tmp)
        fs.append(f)
        print(f"{t:5.2f} -> {t + p['duree']:5.2f}  {'clip ' if reel else 'IMAGE'}  {p.get('src') if reel else p['secours']}  {p.get('note', '')}")
        t += p['duree']
    open(tmp + '/liste.txt', 'w').write(''.join(f"file '{f}'\n" for f in fs))
    open(tmp + '/textes.ass', 'w', encoding='utf8').write(ass(C['textes'], C.get('police', 'Baloo 2 ExtraBold')))
    pol = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polices')
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp + '/liste.txt', '-i', os.path.join(base, C['son']),
         '-map', '0:v', '-map', '1:a', '-vf', f"ass={tmp}/textes.ass:fontsdir={pol}", '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
         *(['-maxrate', '2100k', '-bufsize', '4200k'] if W > H else []), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(round(t, 2)), '-movflags', '+faststart', sortie])
    print(f"{sortie} : {t:.2f} s")


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
