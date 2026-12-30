#!/usr/bin/env python3
"""ranger_histoires.py histoires.json DOSSIER [PREMIER] : vérifie des histoires et les range, un sous-dossier par histoire complète.
Entrée : liste de {date, titre, idee, pourquoi, sources[], personnages, parties[{titre, description, action, voix}]}, voix en anglais, 30 à 90 s par partie, viser 40 à 55 (Rayen, 29/12/2026).
Ou bien les lignes de la feuille « Search Stories » (liste de listes, mêmes colonnes que COLONNES) : tout le dossier est refait à partir de la feuille.
Sortie : DOSSIER/NNN - Titre/idee.txt et Short N - Titre/{text.txt, plan.txt, subtitles.srt}, et à côté DOSSIER.tableau.json (lignes à ajouter à la feuille).
PREMIER = numéro de la première histoire : 101 pour l'onglet « Search Stories », les 100 premières ayant déjà leur numéro.
Refuse et explique si une partie dépasse 90 s, si un clip dépasse 8,5 s ou si un guillemet n'est pas fermé. Aucun accès réseau, aucun texte gardé dans le dépôt."""
import sys, os, re, json, math, shutil, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voix

A, B = 0.0496, 0.261          # durée d'une phrase = A x caractères + B, mesuré sur la voix du pilote (erreur moyenne 0,15 s)
SUITE = r'^(asks?|says?|shouts?|cries|whispers?|answers?|breathes?|yells?|screams?)\b'
COLONNES = ['Date', 'État', 'Histoire', 'Partie', 'Titre', 'Description', 'Ce qui se passe', 'Voix (30 s)', 'Durée (s)', 'Idée', 'Pourquoi ça marche', 'Personnages', 'Vu ici']
ENTETE = 'Original characters, story and animation. Voice made with AI.\n#shorts #cartoon #story'


def phrases(v):
    return [x.strip() for x in re.findall(r'.+?(?:[.!?…]+["”]?(?=\s|$)|$)', v.strip()) if x.strip()]


def temps(v):
    P = phrases(v)
    d = [sum(A * len(s['texte']) + B for s in voix.plan(x, 'en')['segments']) or A * len(x) + B for x in P]
    n, S = len(P), sum(d)
    D = max(30., .25 + S + .36 * (n - 1) + .9)
    g = min(1.1, (D - .25 - S - 1.) / max(1, n - 1)) if D == 30. else .36
    t, R = .25, []
    for x, y in zip(P, d):
        R.append((round(t, 2), round(t + y, 2), x))
        t += y + g
    return R, round(D, 1)


def clips(R, D, k=None):
    k = k or max(5, math.ceil(D / 6.5))
    n = len(R)
    ok = [i for i in range(n) if i == 0 or not (R[i][2][0].islower() or re.match(SUITE, R[i][2]))]
    k = min(k, len(ok))
    deb = [0. if i == 0 else R[i][0] - .12 for i in range(n)] + [D]
    pts = ok + [n]
    f = {(0, 0): (0, None)}
    for b in range(1, len(pts)):
        for c in range(1, k + 1):
            for a in range(b):
                if (a, c - 1) in f:
                    L = deb[pts[b]] - deb[pts[a]]
                    co = f[a, c - 1][0] + (L - D / k) ** 2 + (1000 * (L - 7.8) if L > 7.8 else 0)
                    if (b, c) not in f or co < f[b, c][0]:
                        f[b, c] = (co, a)
    b, c, coupe = len(pts) - 1, k, [len(pts) - 1]
    while c:
        b = f[b, c][1]
        coupe.append(b)
        c -= 1
    coupe = [pts[x] for x in coupe[::-1]]
    return [(round(deb[a], 1), round(deb[b], 1), ' '.join(r[2] for r in R[a:b])) for a, b in zip(coupe, coupe[1:])]


def srt(R):
    f = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, round(t * 1000) % 1000)
    o, k = [], 1
    for a, b, x in R:
        for q in range(1, 9):
            w = max(len(x) // q + 4, 12)
            if w <= 32 and len(textwrap.wrap(x, w)) <= q:
                break
        W = textwrap.wrap(x, w)
        T, t = sum(map(len, W)), a
        for y in W:
            e = t + (b - a) * len(y) / T
            o.append(f"{k}\n{f(round(t, 3))} --> {f(round(e, 3))}\n{y}\n")
            t, k = e, k + 1
    return '\n'.join(o)


def depuis_feuille(L):
    H = {}
    brut = lambda c: next(iter(c.values())) if isinstance(c, dict) else (c or '')   # la feuille rend {"date": ...} pour une date
    for r in L:
        r = [brut(c) for c in r] + [''] * 13
        if r[0] == 'Date' or not r[2]:
            continue
        h = H.setdefault(r[2], dict(date=r[0], titre=r[2], idee=r[9], pourquoi=r[10], personnages=r[11], sources=r[12].split(), parties=[], etats=[]))
        h['parties'].append(dict(titre=r[4], description=r[5], action=r[6], voix=r[7]))
        h['etats'].append(r[1])
    return list(H.values())


def main(src, dst, premier=1):
    H, pb, lignes = json.load(open(src, encoding='utf8')), [], []
    if H and isinstance(H[0], list):
        H = depuis_feuille(H)
    shutil.rmtree(dst, ignore_errors=True)
    propre = lambda s: re.sub(r"[^\w\s.-]", '', s).strip()
    t = lambda x: f"{int(x) // 60}:{x % 60:04.1f}"
    vus = set()
    for i, h in enumerate(H, int(premier)):
        base, N = f"{dst}/{i:03d} - {propre(h['titre'])}", len(h['parties'])
        if h['titre'].lower() in vus:
            pb.append(f"{h['titre']} : titre déjà utilisé")
        vus.add(h['titre'].lower())
        os.makedirs(base)
        open(base + '/idee.txt', 'w', encoding='utf8').write(
            f"{h['titre']}\n{h['date']}, {N} Shorts\n\nIDEE\n{h['idee']}\n\nPOURQUOI CA MARCHE\n{h['pourquoi']}\n\n"
            f"PERSONNAGES\n{h['personnages']}\n\nVU ICI (pour comprendre, ne pas copier)\n" + '\n'.join(h['sources']) + '\n')
        for n, p in enumerate(h['parties'], 1):
            ou = f"{h['titre']} {n}/{N}"
            R, D = temps(p['voix'])
            K = clips(R, D)
            titre = f"{p['titre']} | {h['titre']} {n}/{N}"
            if D > 90:
                pb.append(f"{ou} : {D} s, trop long de {round((D - 90) * 2.5)} mots environ")
            if p['voix'].count('"') % 2:
                pb.append(f"{ou} : guillemet non fermé")
            if len(K) < 5 or max(b - a for a, b, _ in K) > 8.5:
                pb.append(f"{ou} : découpage en clips à revoir ({len(K)} clips)")
            if len(titre) > 100:
                pb.append(f"{ou} : titre de plus de 100 caractères")
            d = f"{base}/Short {n} - {propre(p['titre'])}"
            os.makedirs(d)
            desc = f"{p['description']}\nPart {n} of {N} of \"{h['titre']}\".\n{ENTETE}"
            open(d + '/text.txt', 'w', encoding='utf8').write(f"TITLE\n{titre}\n\nDESCRIPTION\n{desc}\n\nVOICE\n{p['voix']}\n")
            open(d + '/subtitles.srt', 'w', encoding='utf8').write(srt(R))
            open(d + '/plan.txt', 'w', encoding='utf8').write(
                f"SHORT {n}/{N}   {D} s   {len(K)} clips\n\nCE QUI SE PASSE\n{p['action']}\n\n"
                + '\n'.join(f"CLIP {j}   {t(a)} -> {t(b)}   ({b - a:.1f} s)\n{x}\n" for j, (a, b, x) in enumerate(K, 1)))
            etat = (h.get('etats') or ['À juger'] * N)[n - 1]
            lignes.append([h['date'], etat, h['titre'], f"'{n}/{N}", p['titre'], p['description'], p['action'], p['voix'], D,
                           h['idee'], h['pourquoi'], h['personnages'], ' '.join(h['sources'])])
            print(f"{ou:44s} {D} s  {len(p['voix'].split())} mots  clips " + ' '.join(f"{b - a:.1f}" for a, b, _ in K))
    json.dump(lignes, open(dst.rstrip('/') + '.tableau.json', 'w', encoding='utf8'), ensure_ascii=False)
    print('\nA CORRIGER\n' + '\n'.join(pb) if pb else f"\nBON : {len(H)} histoires, {len(lignes)} Shorts")
    return 1 if pb else 0


if __name__ == '__main__':
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
