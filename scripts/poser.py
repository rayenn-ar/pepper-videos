#!/usr/bin/env python3
"""poser.py ID-30s.voix.json sortie.wav [duree] : dit chaque phrase et la pose à sa seconde de début.
voix.json : [[texte, début, fin], ...]. Modèles Kokoro dans $KOKORO. Affiche l'écart entre la fin prévue et la fin réelle."""
import sys, os, json, tempfile
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voix
L, sortie, D = json.load(open(sys.argv[1], encoding='utf8')), sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 30.
o = None
for texte, a, b in L:
    with tempfile.TemporaryDirectory() as t:
        P = voix.plan(texte, 'en')
        P['segments'] = [{**P['segments'][0], 'texte': texte}]   # d'un seul souffle
        voix.wav(P, t + '/v.wav', t + '/t.json')
        v, sr = sf.read(t + '/v.wav')
        S = json.load(open(t + '/t.json'))['segments']
    if o is None:
        o = np.zeros(int(D * sr))
    x = v[max(0, int((S[0]['debut'] - .01) * sr)):int((S[-1]['fin'] + .1) * sr)]
    i = int(a * sr)
    x = x[:len(o) - i]
    o[i:i + len(x)] += x
    print(f"{a:6.2f}  prévu {b:6.2f}  réel {a + S[-1]['fin'] - S[0]['debut']:6.2f}  {texte}")
sf.write(sortie, o, sr)
