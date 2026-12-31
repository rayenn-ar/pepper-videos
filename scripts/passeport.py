#!/usr/bin/env python3
"""passeport.py : prouve par quels agents une vidéo est passée. Les données restent en privé (DOSSIER), jamais dans ce dépôt.
passeport.py DOSSIER nouveau ID "titre"
passeport.py DOSSIER tampon ID ETAPE --par QUI --piece FICHIER [--note "..."]   refuse si l'étape d'avant manque, si la pièce manque, ou si le juge est le fabricant
  pour l'étape « droits » : ajouter --outils ID[,ID] (les id de outils/outils.json)
passeport.py DOSSIER voir [ID]          une ligne par vidéo
passeport.py DOSSIER ecrire SORTIE      SORTIE/ID.txt pour chaque vidéo et SORTIE/SUIVI.txt
passeport.py DOSSIER pret ID            code 0 seulement si la vidéo peut s'appeler PRET
Une pièce qui change après son tampon casse le tampon, et tous ceux d'après."""
import sys, os, json, hashlib, datetime, subprocess
ETAPES = [  # clé, agent, ce qu'il fait, fabricant à ne pas confondre avec le juge
    ('texte', 11, "Auteur : le texte est écrit", None),
    ('avis_texte', 3, "Qualité : le texte est accepté", 'texte'),
    ('droits', 10, "Conformité : outils et source permis", None),
    ('images', 4, "Images : une image par plan", None),
    ('clips', 5, "Clips : le mouvement est fait", None),
    ('montage', 6, "Montage : voix, son, sous-titres", None),
    ('controle', 'machine', "Contrôle technique : taille, noir, son", None),
    ('avis_video', 13, "Arbitre : la vidéo entière est mesurée et regardée", 'montage'),
    ('emballage', 7, "Emballage : titre et description", None),
    ('prive', 8, "Publication : envoyée en privé, ou rangée chez Rayen", None),
    ('ey', 'Rayen', "Rayen a dit « ey » pour cette vidéo", None),
    ('chiffres', 9, "Performance : les vues sont lues", None)]
CLES = [e[0] for e in ETAPES]
PRET = CLES.index('emballage')


def empreinte(p):
    h = hashlib.md5()
    for q in sorted(os.path.join(d, x) for d, _, fs in os.walk(p) for x in fs) if os.path.isdir(p) else [p]:
        h.update(open(q, 'rb').read())
    return h.hexdigest()[:10]


def valides(v):
    """nombre d'étapes bonnes à la suite, et pourquoi la suivante ne l'est pas"""
    for n, k in enumerate(CLES):
        t = v['tampons'].get(k)
        if not t:
            return n, 'pas encore faite'
        if t.get('piece') and not os.path.exists(t['piece']):
            return n, 'la pièce a disparu'
        if t.get('piece') and empreinte(t['piece']) != t['empreinte']:
            return n, 'la pièce a changé après le tampon : à refaire'
    return len(CLES), ''


def fiche(i, v):
    n, pq = valides(v)
    L = [f"PASSEPORT {i} - {v['titre']}", '', "OUI = fait et prouvé. NON = pas encore.", '']
    for k, (c, a, quoi, _) in enumerate(ETAPES):
        t = v['tampons'].get(c, {})
        qui = f'agent {a}' if isinstance(a, int) else a
        L.append(f"[{'OUI' if k < n else 'NON'}] {k + 1:2}. {qui:9} {quoi}" + (f"  ({t['date']}{', ' + t['note'] if t.get('note') else ''})" if k < n else f"  <- {pq}" if k == n else ''))
    L += ['', 'PRETE : tu peux la publier.' if n > PRET else f"PAS PRETE : elle attend l'étape {n + 1}."]
    return '\n'.join(L) + '\n'


def main(a):
    if len(a) < 2:
        sys.exit(__doc__)
    dos, act = a[0], a[1]
    os.makedirs(dos, exist_ok=True)
    f = os.path.join(dos, 'passeports.json')
    D = json.load(open(f, encoding='utf8')) if os.path.exists(f) else {}
    opt = lambda n: a[a.index(n) + 1] if n in a else None
    if act == 'nouveau':
        D.setdefault(a[2], {'titre': a[3], 'tampons': {}})
    elif act == 'tampon':
        v, k = D[a[2]], a[3]
        n, _ = valides(v)
        c, par, piece = CLES.index(k), opt('--par'), opt('--piece')
        if c > n:
            sys.exit(f"REFUS : il manque d'abord « {CLES[n]} » ({ETAPES[n][2]})")
        if not par or (k != 'ey' and not (piece and os.path.exists(piece))):
            sys.exit('REFUS : il faut --par et une --piece qui existe')
        if k == 'droits':
            ids = opt('--outils')
            if not ids or subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outil_du_jour.py'), '--droit', ids]).returncode:
                sys.exit('REFUS : « droits » demande --outils ID[,ID], tous permis pour une chaîne qui gagne de l’argent')
        fab = ETAPES[c][3]
        if fab and v['tampons'][fab]['par'] == par:
            sys.exit('REFUS : celui qui a fabriqué ne juge pas')
        for x in CLES[c:]:
            v['tampons'].pop(x, None)
        t = {'par': par, 'date': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%d/%m %H:%M'), 'note': opt('--note') or ''}
        if piece:
            t.update(piece=os.path.abspath(piece), empreinte=empreinte(piece))
        v['tampons'][k] = t
    elif act == 'pret':
        n, pq = valides(D[a[2]])
        print('PRET' if n > PRET else f'NON : {CLES[n]}, {pq}')
        sys.exit(0 if n > PRET else 1)
    elif act == 'ecrire':
        os.makedirs(a[2], exist_ok=True)
        S = ['SUIVI DES VIDEOS', 'Chaque # est un agent passe et prouve. 9 # = prete.', '']
        for i, v in sorted(D.items()):
            open(os.path.join(a[2], i + '.txt'), 'w', encoding='utf8').write(fiche(i, v))
            n, pq = valides(v)
            S.append(f"{i:6} {'#' * n + '.' * (len(CLES) - n)}  {v['titre'][:32]:32} " + ('PRETE' if n > PRET else 'attend : ' + ETAPES[n][2]))
        open(os.path.join(a[2], 'SUIVI.txt'), 'w', encoding='utf8').write('\n'.join(S) + '\n')
        return print('\n'.join(S))
    elif act == 'voir':
        for i, v in sorted(D.items()):
            if len(a) < 3 or a[2] == i:
                print(fiche(i, v))
        return
    else:
        sys.exit(__doc__)
    json.dump(D, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('noté')


if __name__ == '__main__':
    main(sys.argv[1:])
