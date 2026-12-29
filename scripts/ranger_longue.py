#!/usr/bin/env python3
"""ranger_longue.py longues.json DOSSIER : vérifie des histoires longues (une vidéo 16:9 complète) et les range, un sous-dossier par histoire.
Entrée : liste de {date, titre, idee, pourquoi, personnages, conte:{titre, auteur, annee, lien}, chapitres:[{titre, action, voix}]}, voix en anglais.
« conte » vaut null pour une histoire à nous. Sortie : DOSSIER/NNN - Titre/{idee.txt, texte.txt, chapitres.txt, sous-titres.srt, plan.txt},
et à côté DOSSIER.tableau.json : une ligne par chapitre, à ajouter à l'onglet « Histoires longues » de la feuille privée.
Refuse et explique : durée hors de 3 à 8 min, moins de 3 chapitres, conte publié en 1929 ou après, lien absent, guillemet non fermé, plan de plus de 9 s.
Durées estimées avec les mêmes mesures que ranger_histoires.py. Aucun accès réseau, aucun texte gardé dans le dépôt."""
import sys, os, re, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voix
from ranger_histoires import A, B, phrases, srt

PAUSE, ENTRE = .36, 1.2        # silence entre deux phrases, puis entre deux chapitres
CIBLE, LIMITE = 5.5, 9.        # durée visée et durée maximale d'un plan, en secondes
CLIPS = 2                      # plans animés par l'IA, au plus, dans un chapitre : le reste est une image du moteur avec un lent travelling


def temps(v, t):
    R = []
    for x in phrases(v):
        d = sum(A * len(s['texte']) + B for s in voix.plan(x, 'en')['segments']) or A * len(x) + B
        R.append((round(t, 2), round(t + d, 2), x))
        t += d + PAUSE
    return R, t - PAUSE


def plans(R, debut, fin):
    """Coupe aux phrases, vers CIBLE secondes par plan."""
    P, cour = [], []
    for i, r in enumerate(R):
        cour.append(r)
        suite = R[i + 1][0] if i + 1 < len(R) else fin
        a = P[-1][1] if P else debut
        prochain = (R[i + 1][1] if i + 1 < len(R) else fin) - a
        if i + 1 == len(R) or (suite - a >= CIBLE * .8 and (suite - a >= CIBLE or prochain > CIBLE * 1.45)):
            P.append((a, suite, ' '.join(x[2] for x in cour)))
            cour = []
    if len(P) > 1 and P[-1][1] - P[-1][0] < 2.5:       # une fin trop courte rejoint le plan d'avant, ou lui prend sa dernière phrase
        (a, b, x), (c, d, y) = P[-2:]
        if d - a <= LIMITE - .5:
            P[-2:] = [(a, d, x + ' ' + y)]
        else:
            r = next(r for r in reversed(R) if r[0] < c)
            P[-2:] = [(a, r[0], x[:-len(r[2])].strip()), (r[0], d, r[2] + ' ' + y)]
    return P


def main(src, dst):
    H, pb, L = json.load(open(src, encoding='utf8')), [], []
    shutil.rmtree(dst, ignore_errors=True)
    propre = lambda s: re.sub(r"[^\w\s.-]", '', s).strip()
    m = lambda x: f"{int(x) // 60}:{int(x) % 60:02d}"
    for i, h in enumerate(H, 1):
        c, base = h.get('conte'), f"{dst}/{i:03d} - {propre(h['titre'])}"
        os.makedirs(base)
        if c and (int(c['annee']) >= 1929 or not str(c.get('lien', '')).startswith('http')):
            pb.append(f"{h['titre']} : conte d'origine à vérifier (année avant 1929 et lien vers le texte ancien)")
        if len(h['chapitres']) < 3:
            pb.append(f"{h['titre']} : il faut au moins 3 chapitres")
        t, tout, chap, plan, nimg, nclip = .4, [], [], [], 0, 0
        for k, ch in enumerate(h['chapitres'], 1):
            if ch['voix'].count('"') % 2:
                pb.append(f"{h['titre']}, chapitre {k} : guillemet non fermé")
            deb = 0. if k == 1 else t - ENTRE / 2
            R, f = temps(ch['voix'], t)
            fin = f + ENTRE / 2
            P = plans(R, deb, fin)
            tout += R
            chap.append(f"{m(deb)} {ch['titre']}")
            plan.append(f"\nCHAPITRE {k} : {ch['titre']}   {m(deb)} -> {m(fin)}\n{ch['action']}\n")
            anime = {0, len(P) - 1} if CLIPS == 2 else set(range(CLIPS))
            for n, (a, b, x) in enumerate(P):
                g = 'CLIP ' if n in anime else 'IMAGE'
                nclip, nimg = nclip + (g == 'CLIP '), nimg + (g == 'IMAGE')
                if b - a > LIMITE:
                    pb.append(f"{h['titre']}, chapitre {k}, plan {n + 1} : {b - a:.1f} s, trop long pour une seule image")
                plan.append(f"  {n + 1:2d}  {g}  {a:6.1f} -> {b:6.1f}  ({b - a:.1f} s)  {x}")
            L.append([h['date'], 'À juger', h['titre'], f"'{k}/{len(h['chapitres'])}", ch['titre'], ch['action'], ch['voix'], round(fin - deb, 1),
                      h['idee'], h['pourquoi'], h['personnages'], f"{c['titre']}, {c['auteur']}, {c['annee']}" if c else 'Histoire à nous', c['lien'] if c else None])
            t = f + ENTRE
        D = t - ENTRE + 1.5
        if not 180 <= D <= 480:
            pb.append(f"{h['titre']} : {m(D)}, il faut entre 3 et 8 minutes")
        mots = sum(len(x['voix'].split()) for x in h['chapitres'])
        w = lambda n, x: open(f'{base}/{n}', 'w', encoding='utf8').write(x)
        w('idee.txt', f"{h['titre']}\n{h['date']}, vidéo longue 16:9, {m(D)}, {len(h['chapitres'])} chapitres\n\nIDEE\n{h['idee']}\n\nPOURQUOI CA MARCHE\n{h['pourquoi']}\n\nPERSONNAGES\n{h['personnages']}\n\n"
          + (f"CONTE D'ORIGINE (libre de droits)\n{c['titre']}, {c['auteur']}, {c['annee']}\n{c['lien']}\n" if c else 'HISTOIRE A NOUS\n'))
        w('texte.txt', '\n\n'.join(f"{x['titre'].upper()}\n{x['voix']}" for x in h['chapitres']) + '\n')
        w('chapitres.txt', '\n'.join(chap) + '\n')
        w('sous-titres.srt', srt(tout))
        w('plan.txt', f"{h['titre']}   {m(D)}   {nimg + nclip} plans : {nimg} images du moteur, {nclip} clips animés\n" + '\n'.join(plan) + '\n')
        print(f"{h['titre']} : {m(D)}, {mots} mots, {len(h['chapitres'])} chapitres, {nimg + nclip} plans ({nimg} images, {nclip} clips)")
    json.dump(L, open(dst.rstrip('/') + '.tableau.json', 'w', encoding='utf8'), ensure_ascii=False)
    print('\nA CORRIGER\n' + '\n'.join(pb) if pb else f"\nBON : {len(H)} histoire(s) longue(s)")
    return 1 if pb else 0


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
