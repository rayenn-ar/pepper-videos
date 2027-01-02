#!/usr/bin/env python3
"""outil_du_jour.py N            : avec quels outils faire N clips aujourd'hui, du meilleur au dernier secours.
outil_du_jour.py --note ID N     : note que N clips ont été faits aujourd'hui avec l'outil ID.
outil_du_jour.py --panne ID      : met l'outil de côté pour aujourd'hui (crédit fini, site fermé).
outil_du_jour.py --droit ID[,ID] : a-t-on le droit de s'en servir ? La liste du jour ne propose que des outils qui ont « OUI » ici.
À appeler avant chaque clip et après chaque clip : protocole dans outils/PROTOCOLE.md.
Lit outils/outils.json, écrit outils/usage.json (un compteur par jour, 30 jours gardés)."""
import sys, os, json, datetime
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outils')
JOUR = str((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).date())  # heure de Tunis


def lire(nom, defaut):
    f = os.path.join(R, nom)
    return json.load(open(f, encoding='utf8')) if os.path.exists(f) else defaut


def permis(o):
    """La seule règle de droit du script : elle sert à --droit et à la liste du jour. C'est l'agent 10 qui change « commercial »."""
    return o['commercial'] == 'oui' and o['etat'] != 'ecarte'


def main(a):
    base = lire('outils.json', {'outils': []})
    outils = {o['id']: o for o in base['outils']}
    groupes = base.get('groupes', {})
    usage = lire('usage.json', {})
    jour = usage.setdefault(JOUR, {'faits': {}, 'panne': []})
    if a and a[0] in ('--note', '--panne'):
        if len(a) < 2 or a[1] not in outils:
            sys.exit('Outil inconnu. Connus : ' + ', '.join(outils))
        if a[0] == '--note':
            jour['faits'][a[1]] = jour['faits'].get(a[1], 0) + int(a[2])
        elif a[1] not in jour['panne']:
            jour['panne'].append(a[1])
        garde = dict(sorted(usage.items())[-30:])
        json.dump(garde, open(os.path.join(R, 'usage.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print('Noté.')
        return 0
    besoin = int(a[0]) if a else 5
    # un outil validé passe toujours avant un outil seulement essayé ; les autres ne servent pas pour la chaîne
    ordre = {'valide': 0, 'teste': 1}
    # clips_par_jour à 0 : outil d'image ou d'après-clip (agrandir, fluidité), jamais proposé pour faire un clip
    # un outil d'un groupe a refusé : tout le groupe attend demain, c'est le même quota (outils/PROTOCOLE.md)
    fermes = {outils[i].get('groupe') for i in jour['panne'] if i in outils} - {None}
    libres = [o for o in outils.values() if o['etat'] in (*ordre, 'a_tester') and o.get('clips_par_jour') != 0 and o['id'] not in jour['panne']
              and o.get('groupe') not in fermes
              and datetime.date.fromisoformat(JOUR).weekday() not in o.get('jours_sans', [])]   # crédit déjà pris par un autre agent ces jours-là
    sans_droit = [o['id'] for o in libres if not permis(o)]
    if sans_droit:
        print("Écartés, pas de « oui » pour l'usage commercial (--droit dit NON) : " + ', '.join(sans_droit))
    choix = sorted((o for o in libres if o['etat'] in ordre and permis(o)),
                   key=lambda o: (ordre[o['etat']], 99 if o.get('rang') is None else o['rang']))
    reste = besoin
    pris = []
    # plusieurs outils peuvent partager le même quota (un seul compte Hugging Face) : on compte ensemble
    budget = {g: v['budget'] - sum(n * (outils[i].get('cout_clip') or 0) for i, n in jour['faits'].items()
                                   if i in outils and outils[i].get('groupe') == g) for g, v in groupes.items()}
    for o in choix:
        if reste <= 0:
            break
        q = o.get('clips_par_jour')
        if q is None:
            print(f"?  {o['nom']} : quota inconnu, essayer un clip")
            continue
        n = min(reste, max(0, int(q) - jour['faits'].get(o['id'], 0)))
        g = o.get('groupe')
        if g in budget and o.get('cout_clip'):
            n = max(0, min(n, int(budget[g] // o['cout_clip'])))
            budget[g] -= n * o['cout_clip']
        if n:
            print(f"{n} clip(s)  {o['nom']}  [{o['etat']}]  lancé par : {o.get('qui_lance', '?')}")
            pris.append((o, n))
            reste -= n
    if reste > 0:
        print(f"Il manque {reste} clip(s). À essayer ensuite :")
        for o in sorted((o for o in libres if o['etat'] == 'a_tester' and permis(o)
                         and (o.get('groupe') not in budget or budget[o['groupe']] >= (o.get('cout_clip') or 0))), key=lambda o: 99 if o.get('rang') is None else o['rang'])[:3]:
            print(f"   {o['nom']}  (à préparer : {o.get('a_faire_une_fois') or 'rien'})")
        print(plan_de_secours(pris))
    return 1 if reste > 0 else 0


def plan_de_secours(pris, duree=30.):
    """Que faire quand la liste du jour ne couvre pas les clips demandés (règle de outils/PROTOCOLE.md).
    Plan B : au moins 4 clips, et leurs durées maximales, outil par outil, suffisent à remplir la vidéo. Sinon plan C : reporter."""
    L = sorted((min(o.get('duree_max_s') or 0, 8.) for o, n in pris for _ in range(n)), reverse=True)
    if not L:
        return "PLAN C : aucun clip possible aujourd'hui. Reporter. Ne rien fabriquer à moitié."
    if len(L) >= 4 and sum(L) >= duree:
        k = duree / sum(L)
        return ('PLAN B : faire le Short en ' + str(len(L)) + ' plans de ' + ', '.join(f'{x * k:.1f}' for x in L)
                + " s, les plus longs avec les outils qui le permettent. Prévenir l'agent qualité : moins de plans.")
    return (f'PLAN C : {len(L)} clip(s), {sum(L):.0f} s au plus pour {duree:.0f} s. Reporter à demain '
            'et noter dans outils/journal.md quel quota a manqué.')


def droit(ids):
    """--droit ID[,ID] : a-t-on le droit de s'en servir pour une chaîne qui gagne de l'argent ? Code 0 seulement si « oui » partout."""
    O = {o['id']: o for o in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outils', 'outils.json'), encoding='utf8'))['outils']}
    bon = True
    for i in ids.split(','):
        o = O.get(i)
        ok = bool(o) and permis(o)
        bon &= ok
        print(('OUI  ' if ok else 'NON  ') + i + ('' if ok else ' : inconnu, le faire vérifier par l’agent 10' if not o else f" : commercial « {o['commercial']} », {o['etat']}. {o['notes'][:160]}"))
    return 0 if bon else 1


if __name__ == '__main__':
    if '--droit' in sys.argv:
        sys.exit(droit(sys.argv[sys.argv.index('--droit') + 1]))
    sys.exit(main(sys.argv[1:]))
