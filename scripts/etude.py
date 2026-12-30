#!/usr/bin/env python3
"""etude.py : les pourcentages de l'agent 12, calculés, jamais devinés.
etude.py                    le bilan de croissance/observations.csv (jour, heure, durée, type, pays)
etude.py --depuis AAAA-MM-JJ  seulement les vidéos publiées depuis cette date
etude.py --nous FICHIER.csv   le même bilan sur NOS vidéos (mêmes colonnes ; « multiple » = vues / médiane de la chaîne)
Ces vidéos sont choisies parce qu'elles ont marché : une part de 40 % dit « 40 % des succès vus sont de ce type », pas « 40 % de chances »."""
import csv, sys, os, datetime, statistics as st
from zoneinfo import ZoneInfo
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']


def tranche(s, f):
    b = [(15, 'moins de 15 s'), (30, '15 à 30 s'), (45, '31 à 45 s'), (60, '46 à 60 s')] if f == 'S' else [(480, 'moins de 8 min'), (1200, '8 à 20 min'), (2100, '20 à 35 min')]
    return next((n for m, n in b if s <= m), 'plus de 60 s' if f == 'S' else 'plus de 35 min')


def heure(l):
    if not l['heure_utc']:
        return ''
    t = datetime.datetime.fromisoformat(l['date'] + 'T' + l['heure_utc'].zfill(5) + ':00+00:00').astimezone(ZoneInfo('Europe/London'))
    return f'{t.hour // 3 * 3:02d} h à {t.hour // 3 * 3 + 3:02d} h (Londres)'


def bilan(L):
    for f, nom in (('S', 'SHORTS'), ('L', 'VIDÉOS LONGUES')):
        X = [l for l in L if l['format'] == f]
        if not X:
            continue
        print(f"\n== {nom} : {len(X)} vidéos" + (' (PEU : une piste, pas une règle)' if len(X) < 100 else ''))
        for q, g in (('Type', lambda l: l['type']), ('Durée', lambda l: tranche(int(l['secondes']), f)), ('Jour', lambda l: J[datetime.date.fromisoformat(l['date']).weekday()]), ('Heure', heure), ('Pays de la chaîne', lambda l: l['pays'])):
            K = {}
            for l in X:
                if g(l):
                    K.setdefault(g(l), []).append(l)
            n = sum(map(len, K.values()))
            print(f' {q} ({n} connus)' if n else f' {q} : pas de donnée')
            for k, v in sorted(K.items(), key=lambda x: -len(x[1])):
                print(f"   {k:28} {100 * len(v) / n:4.0f} %   médiane {st.median(int(l['vues']) for l in v):>11,.0f} vues, x{st.median(float(l['multiple']) for l in v):.0f} la chaîne   n={len(v)}".replace(',', ' '))


if __name__ == '__main__':
    a = sys.argv[1:]
    if '-h' in a or '--help' in a:
        sys.exit(__doc__)
    p = a[a.index('--nous') + 1] if '--nous' in a else os.path.join(R, 'croissance', 'observations.csv')
    L = {l['video']: l for l in csv.DictReader(open(p, encoding='utf8'))}   # la dernière lecture d'une vidéo remplace les autres
    d = a[a.index('--depuis') + 1] if '--depuis' in a else ''
    bilan([l for l in L.values() if l['date'] >= d])
