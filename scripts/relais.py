#!/usr/bin/env python3
"""relais.py                        : où en est chaque vidéo, à qui le tour, et ce qui lui manque.
relais.py --agent N                 : seulement le travail de l'agent N aujourd'hui.
relais.py version ID                : l'empreinte de la vidéo telle qu'elle est maintenant (à recopier dans l'avis).
relais.py passer ID ETAT --agent N  : l'agent N passe la vidéo à l'état suivant. Refuse si ce n'est pas son tour ou si la pièce manque.
relais.py ey ID "ses mots"          : note le oui de Rayen pour cette vidéo précise. Sans lui, rien ne devient public.
relais.py nouveau ID [ETAT]         : ajoute une vidéo (001-3, 101-1, L-002).
relais.py equipe                    : les 19 agents, leur dernier travail rendu et ce qui les bloque (pour le chef, agent 0).
relais.py rendu N "ce qu'il a livré" [--bloque "pourquoi"] : le chef note ce qu'un agent a rendu.
Une histoire vit dans la feuille privée (À juger, À revoir, À faire, Refusé). Une vidéo vit ici, dans statut.json, à partir du moment où son histoire est « À faire ».
Tout agent de fabrication commence par ce script et finit par « passer »."""
import sys, os, json, re, glob, hashlib, datetime
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
f = lambda *x: os.path.join(R, *x)
JOUR = str((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).date())   # heure de Tunis

# état : (à qui le tour, ce qu'il fait, états permis ensuite, état écrit dans la feuille, besoin de Rayen)
ETATS = {
    'a_faire':           (4, "une image de départ par plan et refs/ID/plan.json", ['images_pretes'], 'À faire', ''),
    'images_pretes':     (5, "un clip par plan et clips/ID/clips.json", ['clips_prets', 'a_faire'], 'Clips à lancer', 'son Chrome ouvert'),
    'clips_prets':       (6, "voix, son, montage dans scenes/", ['a_juger', 'images_pretes'], 'Clips reçus', ''),
    'a_juger':           (13, "mesurer (scripts/arbitre.py), regarder la vidéo entière et écrire dans qualite/avis.json", ['jugee_bonne', 'a_revoir'], 'Clips reçus', ''),
    'a_revoir':          (6, "corriger le montage, ou rendre le plan fautif au 5 (clip) ou au 4 (image de départ)", ['a_juger', 'images_pretes', 'a_faire'], 'Clips reçus', ''),
    'jugee_bonne':       (7, "titre, description et vignette dans emballage/", ['emballee'], 'Clips reçus', ''),
    'emballee':          (8, "envoyer sur YouTube en privé", ['privee'], 'Clips reçus', ''),
    'privee':            (8, "attendre le « ey » de Rayen, puis rendre public", ['publiee', 'a_revoir'], 'À valider', 'regarder, écouter, dire « ey »'),
    'publiee':           (9, "lire les chiffres le vendredi", [], 'Publié', ''),
}
NOMS = {1: 'Outils', 2: 'Éclaireur', 3: 'Qualité', 4: 'Images', 5: 'Clips', 6: 'Montage', 7: 'Emballage', 8: 'Publication', 9: 'Performance', 10: 'Conformité', 11: 'Auteur', 12: 'Marketing', 13: 'Arbitre', 14: 'YouTube', 15: 'Instagram', 16: 'Rumble', 17: 'Dailymotion', 18: 'TikTok (en sommeil)', 19: 'Facebook (en sommeil)'}


def lire(p, d=None):
    try:
        return json.load(open(f(p), encoding='utf8'))
    except FileNotFoundError:
        return d


def ecrire(p, d):
    open(f(p), 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')


def toutes(S):
    return {**S.get('parties', {}), **S.get('longues', {})}


def fiche(S, i):
    return S['longues' if i.startswith('L-') else 'parties'].get(i)


def montage(i):
    """nom et contenu du montage : NNN-P-30s.montage.json pour un Short, L-NNN.montage.json pour une longue"""
    n = f'scenes/{i}.montage.json' if i.startswith('L-') else f'scenes/{i}-30s.montage.json'
    return n, lire(n)


def version(i):
    n, M = montage(i)
    if not M:
        return None
    h = hashlib.md5(open(f(n), 'rb').read() + open(f('scripts/monter.py'), 'rb').read())   # le même montage rendu autrement est une autre vidéo
    base = os.path.dirname(f(n))
    noms = [os.path.join(base, M['son'])] + [f('clips', i, p['src']) if p.get('src') else os.path.join(base, p['secours']) for p in M['plans']]
    for p in noms:
        h.update(open(p, 'rb').read() if os.path.exists(p) else b'absent')
    return h.hexdigest()[:10]


def avant(S, i):
    """la partie précédente de la même histoire, si elle existe"""
    m = re.fullmatch(r'(\d{3})-(\d+)', i)
    return f'{m[1]}-{int(m[2]) - 1}' if m and int(m[2]) > 1 else None


def manque(S, i, but):
    """ce qui empêche la vidéo i d'entrer dans l'état « but » : liste vide = tout est là"""
    P, d = [], fiche(S, i) or {}
    if but == 'images_pretes':
        L = lire(f'refs/{i}/plan.json')
        if not L:
            return [f'refs/{i}/plan.json']
        for p in L['plans']:
            for c in ('image', 'image_fin'):
                if p.get(c) and not os.path.exists(f('refs', i, p[c])):
                    P.append(f"refs/{i}/{p[c]}")
            if p.get('mouvement', 'clip') == 'clip' and not p.get('prompt'):
                P.append(f"prompt du plan {p['n']}")
    if but == 'clips_prets':
        L, C = lire(f'refs/{i}/plan.json'), lire(f'clips/{i}/clips.json')
        if not C:
            return [f'clips/{i}/clips.json']
        faits = {str(c['plan']): c for c in C['clips'] if c.get('garder')}
        for c in C['clips']:
            if c.get('fichier') and not os.path.exists(f('clips', i, c['fichier'])):
                P.append(f"clips/{i}/{c['fichier']}")
        for p in (L or {'plans': []})['plans']:
            if p.get('mouvement', 'clip') == 'clip' and str(p['n']) not in faits:
                P.append(f"clip du plan {p['n']} (ou l'image du moteur, si deux essais ont raté : le noter)")
    if but in ('a_juger', 'jugee_bonne', 'privee'):
        n, M = montage(i)
        if not M:
            return [n]
        base = os.path.dirname(f(n))
        if not os.path.exists(os.path.join(base, M['son'])):
            P.append('le son ' + M['son'])
        for p in M['plans']:
            if p.get('src') and not os.path.exists(f('clips', i, p['src'])):
                P.append(f"clips/{i}/{p['src']}")
        t = sum(p['duree'] for p in M['plans'])
        if not i.startswith('L-') and not 29.95 <= t <= 90:
            P.append(f'entre 30 et 90 s (le montage en fait {t:.2f})')
    if but == 'a_revoir' and d.get('etat') == 'a_juger':
        A = [a for a in lire('qualite/avis.json', []) if a['id'] == i and a.get('version') == version(i)]
        if not A or A[-1].get('verdict') != 'a_revoir' or not (A[-1].get('bloquant') or A[-1].get('genant')):
            P.append(f"un avis « a_revoir » sur la version {version(i)}, avec ce qu'il faut corriger")
    if but in ('jugee_bonne', 'privee'):
        A = [a for a in lire('qualite/avis.json', []) if a['id'] == i]
        if not A:
            P.append(f"l'avis de l'agent 3 sur {i} dans qualite/avis.json")
        else:
            a = A[-1]
            if a.get('version') != version(i):
                P.append(f"un avis sur la version actuelle ({version(i)}) : l'avis porte sur {a.get('version')}")
            if a.get('verdict') != 'bon' or a.get('bloquant'):
                P.append("un avis « bon » sans BLOQUANT")
    if but in ('emballee', 'privee'):
        E = lire(f'emballage/{i}.json')
        if not E:
            P.append(f'emballage/{i}.json')
        else:
            t = E.get('titre', '')
            if not 10 <= len(t) <= 100:
                P.append(f'un titre de 10 à 100 caractères ({len(t)})')
            if not i.startswith('L-') and not re.search(r'\d+/\d+', t):
                P.append('le numéro de partie dans le titre (2/6)')
            if not E.get('description'):
                P.append('la description')
            if E.get('made_for_kids') is not True:
                P.append('made_for_kids : true')
            if i.startswith('L-') and not os.path.exists(f('emballage', E.get('vignette') or '-')):
                P.append('la vignette')
    if but == 'privee':
        if not d.get('youtube'):
            P.append("l'id YouTube dans statut.json (champ « youtube »)")
        b = avant(S, i)
        if b and (fiche(S, b) or {}).get('etat') not in ('privee', 'publiee'):
            P.append(f"la partie d'avant ({b}) envoyée d'abord")
    if but == 'publiee' and not d.get('ey'):
        P.append(f'le « ey » de Rayen pour {i} (relais.py ey {i} "ses mots")')
    return P


def montre(S, seul=None):
    V, reste = toutes(S), []
    vu = {}
    for i in sorted(V, key=lambda x: (x.startswith('L-'), x)):
        e = V[i]['etat']
        if e not in ETATS:
            print(f'!! {i} : état inconnu « {e} »')
            continue
        if V[i].get('pause'):
            if not seul:
                print(f"{i:6} EN PAUSE : {V[i]['pause']}")
            continue
        n, quoi, suite, feuille, rayen = ETATS[e]
        vu.setdefault(e, []).append(i)
        if seul and n != seul:
            continue
        note = ''
        if e == 'a_revoir':
            A = [a for a in lire('qualite/avis.json', []) if a['id'] == i]
            if A:
                note = f"  (avis du {A[-1]['date']} : {len(A[-1].get('bloquant', []))} BLOQUANT, {len(A[-1].get('genant', []))} GÊNANT)"
        if e == 'emballee' and S.get('dernier_envoi') == JOUR:
            note = "  (une vidéo est déjà partie aujourd'hui : demain)"
        b = avant(S, i)
        if e == 'emballee' and b and V.get(b, {}).get('etat') not in ('privee', 'publiee'):
            note = f'  (attend {b})'
        print(f"{i:6} {e:18} -> agent {n}, {NOMS[n]} : {quoi}{note}" + (f"   [Rayen : {rayen}]" if rayen else ''))
        reste.append(i)
    if seul and not reste:
        print(f'Rien pour l’agent {seul}.')
    if not seul:
        # de l'avance : les images de la partie suivante se préparent sans attendre
        P = [i for i in V if not i.startswith('L-')]
        if P and len(vu.get('a_faire', []) + vu.get('images_pretes', [])) < 2:
            d = max(P)
            print(f"\nMoins de deux Shorts d'avance avant les clips : ajouter la partie après {d} (relais.py nouveau ...).")
        att = [i for i in vu.get('privee', []) if not (V.get(i) or {}).get('programmee')]
        if len(att) >= 4:
            print(f"\n{len(att)} vidéos attendent le « ey » de Rayen : ne plus en envoyer, les lui rappeler.")
    return 0


def main(a):
    S = lire('statut.json')
    n = None
    if '--agent' in a:
        k = a.index('--agent')
        n = int(a[k + 1])
        a = a[:k] + a[k + 2:]
    if not a:
        return montre(S, n)
    if a[0] == 'version':
        print(version(a[1]) or 'pas de montage')
        return 0
    if a[0] == 'equipe':
        E = lire('orchestre/equipe.json', {})
        for k in sorted(NOMS):
            e = E.get(str(k))
            if not e:
                print(f"{k:3} {NOMS[k]:12} jamais")
                continue
            j = (datetime.date.fromisoformat(JOUR) - datetime.date.fromisoformat(e['date'])).days
            quand = "aujourd'hui" if j == 0 else 'hier' if j == 1 else f'il y a {j} jours'
            print(f"{k:3} {NOMS[k]:12} {quand:15} {e['livre']}" + (f"   !! BLOQUÉ : {e['bloque']}" if e.get('bloque') else ''))
        return 0
    if a[0] == 'rendu':
        if not a[1].isdigit() or int(a[1]) not in NOMS or len(a) < 3:
            sys.exit(__doc__)
        E = lire('orchestre/equipe.json', {})
        q = a.index('--bloque') if '--bloque' in a else None
        E[str(int(a[1]))] = {'date': JOUR, 'livre': ' '.join(a[2:q] if q else a[2:]), **({'bloque': ' '.join(a[q + 1:])} if q else {})}
        os.makedirs(f('orchestre'), exist_ok=True)
        ecrire('orchestre/equipe.json', dict(sorted(E.items(), key=lambda x: int(x[0]))))
        print(f"{NOMS[int(a[1])]} : noté")
        return 0
    if a[0] == 'nouveau':
        i, e = a[1], (a[2] if len(a) > 2 else 'a_faire')
        if fiche(S, i):
            sys.exit(f'{i} existe déjà')
        S['longues' if i.startswith('L-') else 'parties'][i] = {'etat': e, 'youtube': None}
        ecrire('statut.json', S)
        print(f'{i} : {e}')
        return 0
    i = a[1]
    d = fiche(S, i) or sys.exit(f'{i} inconnu')
    if a[0] == 'ey':
        if d['etat'] != 'privee':
            sys.exit(f"REFUS : {i} est « {d['etat']} ». Le « ey » se donne sur une vidéo déjà envoyée en privé et regardée.")
        d['ey'] = {'date': JOUR, 'mots': ' '.join(a[2:])}
        ecrire('statut.json', S)
        print(f'Oui de Rayen noté pour {i}')
        return 0
    if a[0] == 'passer':
        but, (tour, _, suite, _, _) = a[2], ETATS[d['etat']]
        if but not in suite:
            sys.exit(f"REFUS : depuis « {d['etat']} », on va vers {' ou '.join(suite) or 'rien'}, pas vers « {but} ».")
        if n != tour:
            sys.exit(f"REFUS : c'est le tour de l'agent {tour} ({NOMS[tour]}), pas du {n}.")
        if d.get('pause'):
            sys.exit('REFUS, en pause : ' + d['pause'])
        P = manque(S, i, but)
        if P:
            sys.exit('REFUS, il manque :\n - ' + '\n - '.join(P))
        d['etat'] = but
        d.setdefault('trace', []).append(f'{JOUR} agent {n} : {but}')
        if but == 'privee':
            S['dernier_envoi'] = JOUR
        ecrire('statut.json', S)
        s = ETATS[but]
        print(f"{i} : {but}. Feuille : mettre « {s[3]} ». Au tour de l'agent {s[0]} ({NOMS[s[0]]}) : {s[1]}.")
        return 0
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
