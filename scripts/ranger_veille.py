#!/usr/bin/env python3
"""ranger_veille.py veille.json DOSSIER : range ce que l'éclaireur (agent 2) a trouvé, un sous-dossier par histoire.
Entrée : liste de {date, ou, chaine, serie, type: "shorts"|"longue", parties: [{titre, lien, vues, duree}], ressort, fins, appris, servi}.
Sortie : DOSSIER/A - Histoires divisees en Shorts/AAAA-MM-JJ - YouTube - Chaine - Serie (3 parties)/ avec
  0 - Fiche.txt            ce qui marche, dans nos mots
  1 - Titre.url, 2 - ...   double clic : la partie s'ouvre chez son auteur, dans l'ordre
et DOSSIER/B - Histoires completes/... pour une histoire en une seule vidéo, puis DOSSIER/0 - Liste.html, tout sur une page.
Aucune vidéo n'est téléchargée. Refuse une entrée sans lien, sans ordre ou sans leçon."""
import sys, os, re, json, html, shutil
OU = {'youtube.com': 'YouTube', 'youtu.be': 'YouTube', 'tiktok.com': 'TikTok', 'instagram.com': 'Instagram', 'facebook.com': 'Facebook', 'fb.watch': 'Facebook'}
RANG = {'shorts': 'A - Histoires divisees en Shorts', 'longue': 'B - Histoires completes'}


def propre(t, n=60):
    """lettres, chiffres, espaces, . _ - : le nom marche sur Windows et reste lisible"""
    t = re.sub(r'\s+', ' ', re.sub(r"[^\w .\-]", ' ', t, flags=re.UNICODE)).strip(' .-_')
    return (t[:n].rsplit(' ', 1)[0] if len(t) > n else t).strip(' .-_')


def controle(h, k):
    P = []
    for c in ('date', 'chaine', 'serie', 'type', 'ressort', 'appris'):
        if not str(h.get(c) or '').strip():
            P.append(f'« {c} » manque')
    if h.get('type') not in RANG:
        P.append('type : shorts ou longue')
    if not re.fullmatch(r'\d{4}-\d\d-\d\d', h.get('date', '')):
        P.append('date AAAA-MM-JJ')
    if not h.get('parties'):
        P.append('aucune partie')
    L = [p.get('lien', '') for p in h.get('parties', [])]
    for i, l in enumerate(L, 1):
        if not re.match(r'https://', l) or not any(d in l for d in OU):
            P.append(f'partie {i} : lien YouTube, TikTok, Instagram ou Facebook')
        if not h['parties'][i - 1].get('titre'):
            P.append(f'partie {i} : titre')
    if len(set(L)) < len(L):
        P.append('deux fois le même lien')
    return [f"{k}. {h.get('serie', '?')} : {x}" for x in P]


def nb(v):
    return f'{v:,}'.replace(',', ' ') if isinstance(v, int) else (v or 'non connu')


def main(src, D):
    H = json.load(open(src, encoding='utf8'))
    E = [x for k, h in enumerate(H, 1) for x in controle(h, k)]
    if E:
        sys.exit('REFUSÉ :\n - ' + '\n - '.join(E))
    for r in RANG.values():
        shutil.rmtree(os.path.join(D, r), ignore_errors=True)
        os.makedirs(os.path.join(D, r))
    T = []
    for h in sorted(H, key=lambda h: h['date'], reverse=True):
        P, ou = h['parties'], next(v for d, v in OU.items() if d in h['parties'][0]['lien'])
        n = len(P)
        nom = f"{h['date']} - {ou} - {propre(h['chaine'], 20)} - {propre(h['serie'], 36)} ({n} partie{'s' if n > 1 else ''})"
        S = os.path.join(D, RANG[h['type']], nom)
        os.makedirs(S)
        for i, p in enumerate(P, 1):
            with open(os.path.join(S, f"{i} - {propre(p['titre'], 40)}.url"), 'w', encoding='utf8', newline='') as g:
                g.write(f"[InternetShortcut]\r\nURL={p['lien']}\r\n")
        fiche = [h['serie'], '=' * len(h['serie']), '', f"Chaîne : {h['chaine']} ({ou})", f"Trouvée le : {h['date']}", f"Parties : {n}", '', 'LES PARTIES, DANS L\'ORDRE']
        fiche += [f"{i}. {p['titre']}\n   vues : {nb(p.get('vues'))}   durée : {p.get('duree') or 'non connue'}\n   {p['lien']}" for i, p in enumerate(P, 1)]
        for t, c in (("POURQUOI ÇA MARCHE", 'ressort'), ("COMMENT CHAQUE PARTIE FINIT", 'fins'), ("CE QUE NOUS EN APPRENONS", 'appris'), ("SERVI POUR", 'servi')):
            if h.get(c):
                fiche += ['', t, h[c]]
        fiche += ['', "Vidéo d'une autre chaîne : à regarder et à étudier, pas à télécharger ni à republier."]
        open(os.path.join(S, '0 - Fiche.txt'), 'w', encoding='utf-8-sig', newline='\r\n').write('\n'.join(fiche) + '\n')
        T.append((h, ou, n))
    e = html.escape
    lignes = ''.join(
        f"<article><p class=m>{e(h['date'])} · {ou} · {'en Shorts' if h['type'] == 'shorts' else 'complète'} · {n} partie{'s' if n > 1 else ''}</p><h2>{e(h['serie'])}</h2><p class=c>{e(h['chaine'])}</p>"
        f"<ol>{''.join('<li><a href=%s target=_blank rel=noopener>%s</a> <span>%s vues</span></li>' % (json.dumps(p['lien']), e(p['titre']), e(nb(p.get('vues')))) for p in h['parties'])}</ol>"
        f"<p><b>Pourquoi ça marche.</b> {e(h['ressort'])}</p><p><b>Pour nous.</b> {e(h['appris'])}</p></article>" for h, ou, n in T)
    open(os.path.join(D, '0 - Liste.html'), 'w', encoding='utf8').write(
        "<!doctype html><html lang=fr><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Idées trouvées</title>"
        "<style>body{font:16px/1.55 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#1d2433;background:#fbfaf7}h1{font-size:1.6rem}article{border-top:1px solid #d9d5ca;padding:1.2rem 0}"
        "h2{font-size:1.15rem;margin:.1rem 0}.m,.c,li span{color:#5d6475;font-size:.9rem;margin:0}a{color:#1f4fa3}</style>"
        f"<h1>Idées trouvées par l'éclaireur</h1><p>{len(T)} histoires. Un clic ouvre la partie chez son auteur.</p>{lignes}</html>")
    print(f"BON : {len(T)} histoires, {sum(n for _, _, n in T)} liens, dans {D}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
