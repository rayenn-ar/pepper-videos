"""synchro.py : une seule horloge pour l'image et le son (demande de Rayen, 01/01/2027).
  B=Bouche('201-1'); B('First Pig',t) -> 0 fermee .. 1 grande ouverte, lue dans la vraie voix ; 0 quand un autre parle
  A=Actions('201-1'); A.u('pas1',t) -> 0..1 ; les bruitages sont ecrits depuis la MEME liste (A.sons())
actions.json : [{"nom":"pas1","t":3.20,"avant":0.17,"apres":0.25,"son":"pas","gain":0.6}] ; t = l'instant du contact."""
import json,os,numpy as np,soundfile as sf
class Bouche:
    def __init__(s,o,pas=1/24):
        y,sr=sf.read(o+'/v.wav');y=y if y.ndim==1 else y[:,0];n=int(len(y)/sr/pas)+1;k=int(pas*sr)
        e=np.array([np.sqrt(np.mean(y[max(0,int(i*pas*sr)-k//2):int(i*pas*sr)+k]**2)+1e-12) for i in range(n)])
        s.S=json.load(open(o+'/temps.json'))['segments'];s.p=pas;s.v=np.zeros(n)
        for g in s.S:
            a,b=int(g['debut']/pas),min(n,int(g['fin']/pas)+1);r=np.percentile(e[a:b],92)+1e-9;s.v[a:b]=np.clip((e[a:b]/r-.12)/.75,0,1)
        q=0
        for i in range(n):q=s.v[i] if s.v[i]>q else max(s.v[i],q-.34);s.v[i]=q     # ouvre d'un coup, referme en 3 images
    def __call__(s,qui,t):
        for g in s.S:
            if g['qui']==qui and g['debut']-.04<=t<=g['fin']+.1:return float(np.interp(t+.04,np.arange(len(s.v))*s.p,s.v))   # 1 image d'avance : l'oeil avant l'oreille
        return 0.
    def dessin(s,qui,t,n=3):
        """numero du dessin de bouche, 0 fermee .. n-1 ouverte ; change au plus toutes les 2 images"""
        return int(round(s(qui,round(t*12)/12)*(n-1)))
class Actions:
    def __init__(s,o):s.o=o;f=o+'/actions.json';s.L={a['nom']:a for a in (json.load(open(f)) if os.path.exists(f) else [])}
    def u(s,nom,t):
        a=s.L[nom];return float(np.clip((t-a['t']+a.get('avant',.17))/(a.get('avant',.17)),0,1)) if t<=a['t'] else 1.+float(np.clip((t-a['t'])/a.get('apres',.25),0,1))   # 0..1 elan, 1 contact, 1..2 retour
    def sons(s):
        L=sorted([[round(a['t'],3),a['son'],a.get('gain',.6)] for a in s.L.values() if a.get('son')]);f=s.o+'/sons_main.json';d=json.load(open(f)) if os.path.exists(f) else {'cloches':[]};d['bruitages']=L;json.dump(d,open(f,'w'));return L
