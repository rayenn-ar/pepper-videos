#!/usr/bin/env python3
"""Voix d'un Short : texte -> plan.json (qui parle) -> wav + minutage.
  voix.py plan  texte.txt fr plan.json        découpe et attribue chaque réplique (à relire !)
  voix.py wav   plan.json sortie.wav temps.json [narrateur.json]
Modèles attendus dans $KOKORO (kokoro-v1.0.onnx, voices-v1.0.bin)."""
import sys,re,json,os,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))
NOMS={'Pepper':'Pepper','Olive':'Olive','Zuzu':'Zuzu','Biscuit':'Biscuit','Mamie Prune':'Mamie Prune','Mamie':'Mamie Prune','Grandma Plum':'Mamie Prune','Grandma':'Mamie Prune','Flint':'Flint','capitaine Flint':'Flint','Captain Flint':'Flint'}
VERBE=r"(?:dit|demande|répond|crie|murmure|souffle|chuchote|hurle|soupire|propose|lit|ajoute|avoue|s'écrie|annonce|commence|finit|reprend|gémit|essaie|appelle|déclare|raconte|explique|says?|asks?|answers?|shouts?|whispers?|breathes?|cries|sighs?|reads?|adds?|admits?|announces?|begins?|finishes|moans?|tries|calls?|declares?|explains?|screams?|yells?)"
GEN=[(r"petite? (?:voix|loutre|koala|souris|poussin|hérissonne|escargot|écureuil)|small voice|little|tiny voice|souris|mouse|monstre|monster|agneau|chick",'petit'),(r"\b(?:la|une|elle|she|her)\b|lady|dame|oie|goose|taupe|mole|chouette|owl|boulangère|maîtresse|tortue",'dame')]
def phrases(t): return [x.strip() for x in re.findall(r'.+?(?:[.!?…]+(?=\s|$)|$)',t) if x.strip()]
def qui(avant,apres,dernier):
    for zone in (apres[:70],avant[-70:]):
        m=re.search(VERBE+r"(?:-t-(?:il|elle)|-ils|-elles)?(?:\s+\w+){0,2}?\s+(?:le |la |les |the |l')?(?:petite? |vieux |vieille |old |little )?("+'|'.join(sorted(NOMS,key=len,reverse=True))+r")\b",zone) or re.search(r'\b('+'|'.join(sorted(NOMS,key=len,reverse=True))+r')\s+'+VERBE,zone)
        if m: return NOMS[m.group(1)]
        if re.search(VERBE,zone):
            for r,g in GEN:
                if re.search(r,zone): return g
            return 'grand'
    return dernier or 'grand'
def plan(t,lg):
    P=re.split(r'«\s*(.+?)\s*»' if lg=='fr' else r'"(.+?)"',t);S=[];d=None
    for i,x in enumerate(P):
        x=x.strip()
        if not x or not re.search(r'\w',x): continue
        if i%2==0: q='narrateur'
        else: q=d=qui(P[i-1],P[i+1] if i+1<len(P) else '',d)
        for p in phrases(x.lstrip(' ,.;:')): S.append({'qui':q,'texte':p})
    return {'langue':lg,'segments':S}
def wav(pl,out,temps,narr=None):
    import soundfile as sf,librosa
    from kokoro_onnx import Kokoro
    M=os.environ.get('KOKORO','.');k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin');V=np.load(f'{M}/voices-v1.0.bin')
    C=json.load(open(f'{ICI}/voix.json',encoding='utf8'));lg=pl['langue']
    if narr: C['narrateur'][lg]=narr
    A=[];T=[];t=0.35;sr=24000;A.append(np.zeros(int(sr*t),np.float32))
    for i,s in enumerate(pl['segments']):
        c=C.get(s['qui'],C['grand'])[lg];r=2**(c['demi']/12);x=re.sub(r'A+(h+)',r'Ah',s['texte'].strip(' ,'))
        if lg=='fr': x=re.sub('Pepper','Peppeur',x)
        else: x=re.sub('Zuzu','Zoozoo',x)
        la='fr-fr' if lg=='fr' else ('en-gb' if max(c['mix'],key=c['mix'].get)[0]=='b' else 'en-us')
        a,_=k.create(x,voice=sum(V[n]*w for n,w in c['mix'].items()).astype(np.float32),speed=float(np.clip(c['vitesse']/r,.5,2)),lang=la)
        if c['demi']: a=librosa.resample(a,orig_sr=int(sr*r),target_sr=sr)
        nz=np.where(abs(a)>.01)[0]
        if len(nz): a=a[max(0,nz[0]-300):nz[-1]+1800]
        a=a*(.11/max(1e-4,np.sqrt(np.mean(a**2))));a=np.tanh(a*1.05)
        nx=pl['segments'][i+1]['qui'] if i+1<len(pl['segments']) else None
        p=s.get('pause',.62 if s['texte'].endswith('…') else .4 if s['texte'][-1] in '!?' else .36)
        if nx and nx!=s['qui']: p=min(p,.24) if s['texte'][-1] not in '…' else p
        T.append({'qui':s['qui'],'texte':s['texte'],'debut':round(t,3),'fin':round(t+len(a)/sr,3)})
        A+=[a.astype(np.float32),np.zeros(int(sr*p),np.float32)];t+=len(a)/sr+int(sr*p)/sr
    a=np.concatenate(A);a*=.9/abs(a).max();sf.write(out,a,sr);json.dump({'duree':round(len(a)/sr,2),'segments':T},open(temps,'w',encoding='utf8'),ensure_ascii=False,indent=1);return len(a)/sr
if __name__=='__main__':
    if sys.argv[1]=='plan':
        p=plan(open(sys.argv[2],encoding='utf-8-sig').read().strip(),sys.argv[3]);json.dump(p,open(sys.argv[4],'w',encoding='utf8'),ensure_ascii=False,indent=1)
        for s in p['segments']: print(f"{s['qui']:12} {s['texte']}")
    else:
        n=json.load(open(sys.argv[5])) if len(sys.argv)>5 else None
        print('durée',round(wav(json.load(open(sys.argv[2],encoding='utf8')),sys.argv[3],sys.argv[4],n),1),'s')
