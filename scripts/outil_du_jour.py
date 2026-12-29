#!/usr/bin/env python3
"""outil_du_jour.py N            : avec quels outils faire N clips aujourd'hui, du meilleur au dernier secours.
outil_du_jour.py --note ID N     : note que N clips ont été faits aujourd'hui avec l'outil ID.
outil_du_jour.py --panne ID      : met l'outil de côté pour aujourd'hui (crédit fini, site fermé).
Lit outils/outils.json, écrit outils/usage.json (un compteur par jour, 30 jours gardés)."""
import sys, os, json, datetime
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outils')
JOUR = str((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1)).date())  # heure de Tunis


def lire(nom, defaut):
    f = os.path.join(R, nom)
    return json.load(open(f, encoding='utf8')) if os.path.exists(f) else defaut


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
    choix = sorted((o for o in outils.values() if o['etat'] in ordre and o['id'] not in jour['panne']),
                   key=lambda o: (ordre[o['etat']], 99 if o.get('rang') is None else o['rang']))
    reste = besoin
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
            reste -= n
    if reste > 0:
        print(f"Il manque {reste} clip(s). À essayer ensuite :")
        for o in sorted((o for o in outils.values() if o['etat'] == 'a_tester'), key=lambda o: 99 if o.get('rang') is None else o['rang'])[:3]:
            print(f"   {o['nom']}  (à préparer : {o.get('a_faire_une_fois') or 'rien'})")
    return 1 if reste > 0 else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
