#!/usr/bin/env python3
"""planches.py video.mp4 DOSSIER [montage.json]   : planches pour juger une vidéo.
planches.py video.mp4 DOSSIER --de 21 --a 24     : toutes les images entre deux secondes.
Écrit dans DOSSIER : tout_1.jpg, tout_2.jpg... (une image toutes les 0,5 s, seconde écrite en haut) ;
avec le montage : coupes.jpg (4 images avant et 4 après chaque changement de plan) et plans.jpg (image de départ, puis début, milieu et fin du plan)."""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]
arg = lambda k: float(a[a.index(k) + 1].replace(',', '.')) if k in a else None
if len(a) < 2:
    sys.exit(__doc__)
vid, out = a[0], a[1]
os.makedirs(out, exist_ok=True)
info = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'json', vid], capture_output=True, text=True).stdout)['streams'][0]
l, h = (270, 480) if info['height'] > info['width'] else (480, 270)
F = 30
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-vf', f'fps={F},scale={l}:{h}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, h, l, 3)
try:
    P = ImageFont.truetype('DejaVuSans-Bold.ttf', 22)
except OSError:
    P = ImageFont.load_default()


def case(im, t):
    im = (Image.fromarray(im) if isinstance(im, np.ndarray) else im).convert('RGB').resize((l, h))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 8 + d.textlength(t, font=P), 28], fill=(0, 0, 0))
    d.text((4, 1), t, font=P, fill=(255, 220, 90))
    return im


def planche(C, col, nom):
    W = Image.new('RGB', (col * l, -(-len(C) // col) * h))
    for i, c in enumerate(C):
        if c is not None:
            W.paste(c, (i % col * l, i // col * h))
    W.save(os.path.join(out, nom), quality=88)
    print(os.path.join(out, nom))


img = lambda n: V[min(max(int(n), 0), len(V) - 1)]
if arg('--de') is not None:
    A, B = round(arg('--de') * F), round(arg('--a') * F)
    N = list(range(A, min(B, len(V))))
    for k in range(0, len(N), 28):
        planche([case(img(n), f'{n / F:.2f}') for n in N[k:k + 28]], 7, f'detail_{k // 28 + 1}.jpg')
    sys.exit()
print(f'{len(V)} images, {len(V) / F:.2f} s')
N = list(range(0, len(V), F // 2))
for k in range(0, len(N), 20):
    planche([case(img(n), f'{n / F:.1f}') for n in N[k:k + 20]], 5 if h > l else 4, f'tout_{k // 20 + 1}.jpg')
M = next((x for x in a[2:] if x.endswith('.json')), None)
if M:
    D, base, t, coupes, plans = json.load(open(M, encoding='utf8')), os.path.dirname(M), 0., [], []
    for i, p in enumerate(D['plans'], 1):
        x, y = round(t * F), round((t + p['duree']) * F)
        if i > 1:
            coupes += [case(img(n), f'{i - 1}>{i} {n / F:.2f}') for n in range(x - 4, x + 4)]
        s = os.path.join(base, p.get('secours', '-'))
        plans += [case(Image.open(s), f'{i} depart') if os.path.exists(s) else None] + [case(img(n), f'{i} {n / F:.2f}') for n in (x + 2, (x + y) // 2, y - 3)]
        t += p['duree']
    planche(coupes, 8, 'coupes.jpg')
    planche(plans, 8, 'plans.jpg')
