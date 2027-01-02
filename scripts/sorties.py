#!/usr/bin/env python3
"""Où chaque partie est sortie, et dans quel ordre.
  sorties.py                       le tableau et les problèmes
  sorties.py note ID PLATEFORME ETAT [LIEN]   ETAT : programmee | publiee
Règle de Rayen (02/01/2027) : même histoire, même ordre, sur toutes les chaînes."""
import json, os, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sorties.json')
def lire(): return json.load(open(F, encoding='utf-8'))
def problemes(d):
    r = []
    for v, p in d['videos'].items():
        h, n = v.rsplit('-', 1)
        for c in d['plateformes']:
            if c in p and int(n) > 1:
                a = d['videos'].get(f'{h}-{int(n)-1}', {})
                if c not in a and v not in d['exceptions'].get(c, []):
                    r.append(f"{c} : {v} est là, mais pas la partie d'avant")
        if h in d['partout']:
            m = [c for c in d['plateformes'] if c not in p]
            if p and m: r.append(f"{v} manque sur : {', '.join(m)}")
    return r
def main(a):
    d = lire()
    if a[:1] == ['note']:
        if len(a) < 4 or a[2] not in d['plateformes'] or a[3] not in ('programmee', 'publiee'): sys.exit(__doc__)
        n = a[1].rsplit('-', 1)
        if int(n[1]) > 1 and a[2] not in d['videos'].get(f'{n[0]}-{int(n[1])-1}', {}):
            sys.exit(f"REFUS : {n[0]}-{int(n[1])-1} n'est pas sur {a[2]}. On garde l'ordre.")
        d['videos'].setdefault(a[1], {})[a[2]] = {'etat': a[3], 'lien': a[4] if len(a) > 4 else None}
        json.dump(d, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    s = {'programmee': 'prog.', 'publiee': 'OK'}
    print('vidéo   ' + ''.join(f'{c:13}' for c in d['plateformes']))
    for v, p in d['videos'].items():
        print(f'{v:8}' + ''.join(f"{s[p[c]['etat']] if c in p else '-':13}" for c in d['plateformes']))
    for x in problemes(d): print('À FAIRE  ' + x)
if __name__ == '__main__': main(sys.argv[1:])
