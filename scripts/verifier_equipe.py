#!/usr/bin/env python3
"""verifier_equipe.py : les fiches des agents sont-elles complètes et d'accord entre elles ? Sort 1 si quelque chose cloche.
Le chef (agent 0) le lance avant de donner le travail, et après toute modification d'une fiche."""
import re, os, sys, glob, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
P, F = [], sorted(glob.glob('agents/[0-9]*.md'))
N = {int(os.path.basename(p)[:2]): open(p, encoding='utf8').read() for p in F}
for k in range(20):
    if k not in N:
        P.append(f'agent {k} : pas de fiche')
O = open('agents/ORCHESTRE.md', encoding='utf8').read()
for k, s in N.items():
    for c in ('Reçoit', 'Rend', 'Ensuite', "S'arrête"):
        if not re.search(rf'^> \*\*{c}\*\* : \S', s, re.M):
            P.append(f'agent {k} : « {c} » manque en tête de fiche')
    if not re.search(rf'^\| {k} \|', O, re.M):
        P.append(f'agent {k} : absent du tableau de ORCHESTRE.md')
for p in F + ['agents/ORCHESTRE.md', 'METHODE.md', 'SUITE.md', 'outils/PROTOCOLE.md', 'scripts/LISEZMOI.md']:
    s = open(p, encoding='utf8').read()
    for m in set(re.findall(r'`((?:agents|scripts|outils|qualite|conformite|orchestre|moteur|emballage|scenes|refs|clips|polices)/[\w./-]+\.\w+)`', s)) | {'scripts/' + x for x in re.findall(r'\b(\w+\.(?:py|sh|js))\b', s) if p == 'scripts/LISEZMOI.md'}:
        if not re.search(r'NNN|/ID|X\.', m) and not os.path.exists(m):
            P.append(f'{p} : cite {m}, qui n\'existe pas')
    if p[7:9] in ('02', '04', '07', '08', '09', '11') and 'croissance/BRIEF.md' not in s:
        P.append(f'{p} : ne lit pas croissance/BRIEF.md (agent 12)')
    if re.search(r"orchestrateur|l'atelier", s):
        P.append(f'{p} : ancien nom (orchestrateur, atelier)')
sys.path.insert(0, 'scripts')
import relais
for e, (n, _, suite, _, _) in relais.ETATS.items():
    if n not in N:
        P.append(f'état {e} : agent {n} inconnu')
    if f'`{e}`' not in O:
        P.append(f'état {e} : absent de ORCHESTRE.md')
    P += [f'état {e} : suite inconnue {x}' for x in suite if x not in relais.ETATS]
for s in glob.glob('scripts/*.*'):
    if os.path.basename(s) not in open('scripts/LISEZMOI.md', encoding='utf8').read() and not s.endswith('.md'):
        P.append(f'{s} : absent de scripts/LISEZMOI.md')
for j in ('statut.json', 'sorties.json', 'qualite/avis.json', 'outils/outils.json', 'outils/usage.json', 'orchestre/equipe.json'):
    try:
        json.load(open(j, encoding='utf8'))
    except Exception as x:
        P.append(f'{j} : illisible ({x})')
print('À CORRIGER :\n - ' + '\n - '.join(P) if P else f'BON : {len(N)} fiches complètes, tous les fichiers cités existent, tous les états ont un agent')
sys.exit(bool(P))
