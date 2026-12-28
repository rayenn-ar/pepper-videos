#!/usr/bin/env python3
"""voix30.py NNN P DOSSIER [p.json] : voix d'un Short calée sur 30 secondes.
Lit references/histoires.json (texte déjà au format 30 s), génère chaque phrase, répartit les silences pour finir une seconde avant la fin,
puis écrit dans DOSSIER : p.json (qui parle, à relire), v.wav, temps.json, sous-titres.srt et clips.json (début, fin et texte des 5 clips).
Relancer avec p.json corrigé si une réplique est donnée au mauvais personnage. Modèles Kokoro dans $KOKORO."""
import sys,os,json,textwrap,numpy as np,soundfile as sf
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI);import voix
n,p,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];os.makedirs(out,exist_ok=True)
P=[x for x in next(s for s in json.load(open(f'{ICI}/../references/histoires.json',encoding='utf8')) if s['number']==n)['parts'] if x['part']==p][0]
pl=json.load(open(sys.argv[4],encoding='utf8')) if len(sys.argv)>4 else voix.plan(P['voice'],'en')
json.dump(pl,open(f'{out}/p.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
voix.wav(pl,f'{out}/_.wav',f'{out}/_.json');v,sr=sf.read(f'{out}/_.wav');S=json.load(open(f'{out}/_.json'))['segments'];os.remove(f'{out}/_.wav');os.remove(f'{out}/_.json')
d=[s['fin']-s['debut'] for s in S];k=len(S);D=max(30.,.25+sum(d)+.3*(k-1)+.9);g=min(1.1,(D-1.25-sum(d))/max(1,k-1)) if D==30. else .3
o=np.zeros(int(D*sr));t=.25;R=[]
for s,l in zip(S,d):
    x=v[int((s['debut']-.01)*sr):int((s['fin']+.1)*sr)];i=int(t*sr);x=x[:len(o)-i];o[i:i+len(x)]+=x;R.append({**s,'debut':round(t,2),'fin':round(t+l,2)});t+=l+g
sf.write(f'{out}/v.wav',o,sr);json.dump({'duree':round(D,2),'segments':R},open(f'{out}/temps.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000);L=[]
for s in R:
    x=s['texte'];w=30
    for q in range(1,9):
        w=max(len(x)//q+4,12)
        if w<=32 and len(textwrap.wrap(x,w))<=q:break
    W=textwrap.wrap(x,w);T=sum(map(len,W));a=s['debut']
    for y in W:b=a+(s['fin']-s['debut'])*len(y)/T;L.append((a,b,y));a=b
open(f'{out}/sous-titres.srt','w',encoding='utf8').write('\n'.join(f"{i}\n{f(a)} --> {f(b)}\n{y}\n" for i,(a,b,y) in enumerate(L,1)))
# recale les clips prévus sur les vraies durées : même texte, nouveaux temps
C=[];j=0;pos=[]
plein=''.join(c for s in R for c in s['texte'] if c.isalnum());cum=[0]
for s in R:cum.append(cum[-1]+sum(c.isalnum() for c in s['texte']))
q=0
for a,b,x in P['clips']:
    m=min(range(len(R)),key=lambda i:abs(cum[i]-q));pos.append(0. if not C else round(R[m]['debut']-.12,2));C.append(x);q+=sum(c.isalnum() for c in x)
fin=pos[1:]+[round(D,2)];json.dump([{'clip':i+1,'debut':a,'fin':b,'texte':x} for i,(a,b,x) in enumerate(zip(pos,fin,C))],open(f'{out}/clips.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('durée',round(D,2),'s, silence',round(g,2),'s');[print(f"clip {i+1} {a:5.2f} -> {b:5.2f}  {x}") for i,(a,b,x) in enumerate(zip(pos,fin,C))]
