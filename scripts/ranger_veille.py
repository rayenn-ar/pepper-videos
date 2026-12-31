#!/usr/bin/env python3
"""ranger_veille.py veille.json DOSSIER : range ce que l'éclaireur (agent 2) a trouvé, un sous-dossier par histoire.
Entrée : TOUTES les histoires, car le dossier est refait en entier. Deux formes acceptées :
  - liste de {date, chaine, serie, type: "parties"|"complete", parties: [{titre, lien, vues, duree}], ressort, fins, appris, servi, analyse, recette, reunie: {titre, lien, vues, duree}} (reunie : la même histoire en une seule vidéo, si elle existe) ;
  - les lignes de l'onglet « Veille », sans l'en-tête (liste de listes, mêmes colonnes que COLONNES).
Sortie : DOSSIER/A - Histoires en plusieurs parties/AAAA-MM-JJ - YouTube - Chaine - Histoire (3 parties)/ avec
  0 - Fiche.txt            ce qui marche, dans nos mots, et comment c'est fait (analyse) si la vidéo a été regardée en entier
  0 - Recette.txt          ce que l'auteur peut reprendre, et ce qu'il laisse à l'autre chaîne
  1 - Titre.url, 2 - ...   double clic : la partie s'ouvre chez son auteur, dans l'ordre
et DOSSIER/B - Histoires completes/... pour une histoire en une seule vidéo, puis DOSSIER/0 - Liste.html, tout sur une page.
« ranger_veille.py veille.json --lignes » imprime les lignes à écrire dans la feuille.
Aucune vidéo n'est téléchargée. Refuse une fiche incomplète."""
import sys, os, re, json, html, shutil
OU = {'youtube.com': 'YouTube', 'youtu.be': 'YouTube', 'tiktok.com': 'TikTok', 'instagram.com': 'Instagram', 'facebook.com': 'Facebook', 'fb.watch': 'Facebook',
      'archive.org': 'Livre ancien', 'gutenberg.org': 'Livre ancien', 'wikisource.org': 'Livre ancien', 'surlalunefairytales.com': 'Livre ancien'}   # un conte libre de droits a aussi sa ligne dans « Veille »
RANG = {'parties': 'A - Histoires en plusieurs parties', 'complete': 'B - Histoires completes'}
COLONNES = ['Date', 'Où', 'Chaîne', 'Histoire ou série', 'Parties', 'Vues par partie', "Liens, dans l'ordre", 'Ressort', 'Comment chaque partie finit', "Ce qu'on en apprend", 'Servi pour', "Comment c'est fait (regardé en entier)", "Recette pour l'auteur"]


def propre(t, n=60):
    """lettres, chiffres, espaces, . _ - : le nom marche sur Windows et reste lisible"""
    t = re.sub(r'\s+', ' ', re.sub(r"[^\w .\-]", ' ', t, flags=re.UNICODE)).strip(' .-_')
    return (t[:n].rsplit(' ', 1)[0] if len(t) > n else t).strip(' .-_')


def controle(h, k):
    P = []
    for c in ('date', 'chaine', 'serie', 'type', 'ressort', 'fins', 'appris'):
        if not str(h.get(c) or '').strip():
            P.append(f'« {c} » manque')
    if h.get('type') not in RANG:
        P.append('type : parties ou complete')
    if not re.fullmatch(r'\d{4}-\d\d-\d\d', h.get('date', '')):
        P.append('date AAAA-MM-JJ')
    if not h.get('parties'):
        P.append('aucune partie')
    L = [p.get('lien', '') for p in h.get('parties', [])]
    for i, l in enumerate(L, 1):
        if not re.match(r'https://', l) or not any(d in l for d in OU):
            P.append(f'partie {i} : lien YouTube, TikTok, Instagram, Facebook ou livre ancien (archive.org, Gutenberg, Wikisource, SurLaLune)')
        if not h['parties'][i - 1].get('titre'):
            P.append(f'partie {i} : titre')
    if bool(h.get('analyse')) != bool(h.get('recette')):
        P.append('« analyse » et « recette » vont ensemble : on ne tire pas de recette d\'une vidéo pas regardée en entier')
    if len(set(L)) < len(L):
        P.append('deux fois le même lien')
    return [f"{k}. {h.get('serie', '?')} : {x}" for x in P]


def nb(v):
    return f'{v:,}'.replace(',', ' ') if isinstance(v, int) else (v or 'non connu')


def ligne(h):
    """une histoire -> sa ligne dans la feuille ; un lien par ligne : « 1. Titre | durée | lien »"""
    P = h['parties'] + ([{**h['reunie'], 'titre': 'EN UNE SEULE VIDÉO : ' + h['reunie']['titre']}] if h.get('reunie') else [])
    ou = next(v for d, v in OU.items() if d in P[0]['lien'])
    return [{'date': h['date']}, ou, h['chaine'], h['serie'], len(h['parties']), '\n'.join(nb(p.get('vues')) for p in P),
            '\n'.join(f"{i}. {p['titre'].replace('|', '/')} | {p.get('duree') or '?'} | {p['lien']}" for i, p in enumerate(P, 1)), h['ressort'], h['fins'], h['appris'], h.get('servi') or None, h.get('analyse') or None, h.get('recette') or None]


def histoire(L):
    """l'inverse : une ligne de la feuille -> une histoire"""
    L = list(L) + [None] * (len(COLONNES) - len(L))
    d = L[0]['date'] if isinstance(L[0], dict) else str(L[0])
    v0 = L[5].get('number') if isinstance(L[5], dict) else L[5]
    V = [str(int(v0))] if isinstance(v0, (int, float)) else str(v0 or '').split('\n')
    P = []
    for k, x in enumerate(str(L[6]).strip().split('\n')):
        t, du, li = [y.strip() for y in x.rsplit('|', 2)]
        v = re.sub(r'\D', '', V[k]) if k < len(V) else ''
        P.append({'titre': re.sub(r'^\d+\. ', '', t), 'duree': '' if du == '?' else du, 'lien': li, 'vues': int(v) if v else None})
    R = P.pop() if P[-1]['titre'].startswith('EN UNE SEULE VIDÉO : ') else None
    if R:
        R['titre'] = R['titre'].split(' : ', 1)[1]
    return {'date': d, 'chaine': L[2], 'serie': L[3], 'type': 'parties' if len(P) > 1 else 'complete', 'parties': P, 'reunie': R, 'ressort': L[7], 'fins': L[8], 'appris': L[9], 'servi': L[10], 'analyse': L[11], 'recette': L[12]}


def main(src, D):
    H = json.load(open(src, encoding='utf8'))
    H = [histoire(h) if isinstance(h, list) else h for h in H]
    E = [x for k, h in enumerate(H, 1) for x in controle(h, k)]
    if E:
        sys.exit('REFUSÉ :\n - ' + '\n - '.join(E))
    if D == '--lignes':
        print(json.dumps([ligne(h) for h in H], ensure_ascii=False))
        return
    for r in [*RANG.values(), 'A - Histoires divisees en Shorts']:
        shutil.rmtree(os.path.join(D, r), ignore_errors=True)
        if r in RANG.values():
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
        R = h.get('reunie')
        if R:
            with open(os.path.join(S, f"{n + 1} - EN UNE SEULE VIDEO.url"), 'w', encoding='utf8', newline='') as g:
                g.write(f"[InternetShortcut]\r\nURL={R['lien']}\r\n")
        fiche = [h['serie'], '=' * len(h['serie']), '', f"Chaîne : {h['chaine']} ({ou})", f"Trouvée le : {h['date']}", f"Parties : {n}", '', 'LES PARTIES, DANS L\'ORDRE']
        fiche += [f"{i}. {p['titre']}\n   vues : {nb(p.get('vues'))}   durée : {p.get('duree') or 'non connue'}\n   {p['lien']}" for i, p in enumerate(P, 1)]
        if R:
            fiche += ['', 'EN UNE SEULE VIDÉO', f"{R['titre']}\n   vues : {nb(R.get('vues'))}   durée : {R.get('duree') or 'non connue'}\n   {R['lien']}"]
        for t, c in (("POURQUOI ÇA MARCHE", 'ressort'), ("COMMENT CHAQUE PARTIE FINIT", 'fins'), ("CE QUE NOUS EN APPRENONS", 'appris'), ("COMMENT C'EST FAIT", 'analyse'), ("SERVI POUR", 'servi')):
            if h.get(c):
                fiche += ['', t, h[c]]
        fiche += ['', "Conte ancien : la date et l'auteur sont dans la fiche ; écrire notre texte à nous." if ou == 'Livre ancien' else "Vidéo d'une autre chaîne : à regarder et à étudier, pas à télécharger ni à republier."]
        open(os.path.join(S, '0 - Fiche.txt'), 'w', encoding='utf-8-sig', newline='\r\n').write('\n'.join(fiche) + '\n')
        if h.get('recette'):
            open(os.path.join(S, '0 - Recette.txt'), 'w', encoding='utf-8-sig', newline='\r\n').write(f"RECETTE tirée de : {h['serie']}, {h['chaine']}\n\n{h['recette']}\n")
        T.append((h, ou, n))
    e = html.escape
    lignes = ''.join(
        f"<article><p class=m>{e(h['date'])} · {ou} · {'en plusieurs parties' if h['type'] == 'parties' else 'complète'} · {n} partie{'s' if n > 1 else ''}</p><h2>{e(h['serie'])}</h2><p class=c>{e(h['chaine'])}</p>"
        f"<ol>{''.join('<li><a href=%s target=_blank rel=noopener>%s</a> <span>%s vues</span></li>' % (json.dumps(p['lien']), e(p['titre']), e(nb(p.get('vues')))) for p in h['parties'])}</ol>"
        f"<p><b>Pourquoi ça marche.</b> {e(h['ressort'])}</p><p><b>Pour nous.</b> {e(h['appris'])}</p>"
        + (f"<details><summary>La recette</summary><p>{e(h['recette'])}</p></details>" if h.get('recette') else '') + "</article>" for h, ou, n in T)
    open(os.path.join(D, '0 - Liste.html'), 'w', encoding='utf8').write(
        "<!doctype html><html lang=fr><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Idées trouvées</title>"
        "<style>body{font:16px/1.55 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#1d2433;background:#fbfaf7}h1{font-size:1.6rem}article{border-top:1px solid #d9d5ca;padding:1.2rem 0}"
        "h2{font-size:1.15rem;margin:.1rem 0}.m,.c,li span{color:#5d6475;font-size:.9rem;margin:0}a{color:#1f4fa3}details p{white-space:pre-line}summary{cursor:pointer;font-weight:600}</style>"
        f"<h1>Idées trouvées par l'éclaireur</h1><p>{len(T)} histoires. Un clic ouvre la partie chez son auteur.</p>{lignes}</html>")
    print(f"BON : {len(T)} histoires, {sum(n for _, _, n in T)} liens, dans {D}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
