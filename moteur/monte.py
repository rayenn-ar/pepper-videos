"""monte.py 101-1 ... : voix + images + clips -> Short fini (IMG = dossier des images et clips)"""
import json,os,sys,re,subprocess
IMG=os.path.abspath(os.environ.get('IMG','img'));S='/home/claude/pepper-videos/scripts'
TITRE={'001-2':'The Footprints That Only Go Up','001-3':'The Loose Step','001-4':'The Box of Thirty Letters','001-5':'The Boat in the Dark','001-6':'The Face in the Shadow','001-7':'The Longest Path','001-8':'Three Flashes Before Sunrise','101-1':'Seven Blue Buttons','101-2':'The Light in the Window','101-3':'It Was Already On','102-1':'It Growls at Night','102-2':'Mostly Fur','102-3':"When You're Frightened, Purr"}
BR={'001-2':[(0,'goutte',.5),(9,'pas',.5),(10,'souffle',.3),(12,'etincelle',.3)],'001-3':[(3,'pas',.4),(4,'grince',.8),(6,'grince',.4),(11,'frotte',.4)],'001-4':[(0,'frotte',.4),(4,'frotte',.4),(12,'souffle',.7)],
'001-5':[(1,'souffle',.4),(4,'grince',.6),(9,'grince',.5),(10,'etincelle',.6),(11,'etincelle',.6)],'001-6':[(0,'etincelle',.4),(8,'frotte',.3)],'001-7':[(2,'pas',.5),(6,'frotte',.3),(8,'etincelle',.3)],'001-8':[(1,'etincelle',.5),(2,'grince',.5),(5,'etincelle',.6),(6,'pas',.5)],
'101-1':[(0,'etincelle',.4),(3,'clac',.25),(9,'etincelle',.5),(14,'boum',.4),(15,'pas',.5),(16,'clac',.4),(18,'souffle',.5)],'101-2':[(2,'pas',.6),(4,'souffle',.4),(6,'frotte',.5),(11,'etincelle',.3)],'101-3':[(0,'etincelle',.3),(3,'frotte',.5),(7,'etincelle',.4),(11,'pas',.5),(15,'etincelle',.6)],
'102-1':[(0,'souffle',.6),(2,'boum',.8),(3,'boum',.6),(12,'boum',.9),(13,'grince',.6),(16,'montee',.4),(17,'boum',.5)],'102-2':[(0,'boum',.8),(2,'boum',1),(2,'souffle',1),(8,'etincelle',.3),(10,'montee',.4),(13,'etincelle',.5)],'102-3':[(0,'boum',.9),(1,'etincelle',.4),(8,'frotte',.4),(13,'boum',.6),(15,'souffle',.5),(16,'etincelle',.6)],
'103-1':[(3,'souffle',.4),(6,'pas',.4),(16,'toc',1)],'103-2':[(0,'toc',1),(3,'frotte',.4),(4,'etincelle',.5),(10,'souffle',.4)],'103-3':[(0,'souffle',.4),(6,'clac',.5),(8,'etincelle',.7),(9,'etincelle',.4)],'104-1':[(0,'etincelle',.5),(6,'grince',.4),(7,'goutte',.7),(9,'mouille',1),(14,'souffle',.6)],'104-2':[(1,'goutte',.5),(5,'souffle',.4),(9,'mouille',.7),(12,'goutte',.5)],'104-3':[(3,'goutte',.9),(3,'etincelle',.6),(8,'goutte',.7),(11,'etincelle',.6),(14,'etincelle',.5)]}
AC=[[38,45,53],[41,48,56],[36,43,51],[43,50,58]]
FREDON={'001-2':[(42.7,.5),(48.3,.42),(51.0,.6)],'001-3':[(0.,.55),(4.0,.4),(10.2,.4),(14.0,.4)]}
def fredonne(f,L):
    import numpy as np,soundfile as sf
    x,r=sf.read(f);y=np.zeros(len(x));N=[(57,.55),(62,.8),(65,.45),(64,.45),(62,.95),(60,.45),(57,.9)]
    for t0,g in L:
        t=t0
        for n,d in N:
            k=int(d*r);u=np.arange(k)/r;fr=440*2**((n-69)/12)*(1+.006*np.sin(2*np.pi*5.1*u)*np.clip(u*3,0,1));ph=2*np.pi*np.cumsum(fr)/r;s=(np.sin(ph)+.42*np.sin(2*ph)+.12*np.sin(3*ph))*np.clip(u/.09,0,1)*np.clip((d-u)/.12,0,1);a=int(t*r);s=s[:max(0,len(y)-a)];y[a:a+len(s)]+=s*g*.085;t+=d*.97
    e=np.zeros(len(y))
    for q,h in((.0,1),(.09,.35),(.19,.22),(.33,.12)): b=int(q*r);e[b:]+=h*y[:len(y)-b]
    sf.write(f,x+(e[:,None] if x.ndim>1 else e),r)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
for o in sys.argv[1:]:
    J=json.load(open(f'{o}/temps.json'));R=J['segments'];D=J['duree'];G=[]
    for s in R:
        if G and G[-1][0]==s['plan']: continue
        G.append([s['plan'],0. if not G else round(s['debut']-.12,2)])
    P=[];vu={}
    for i,(n,a) in enumerate(G):
        b=G[i+1][1] if i+1<len(G) else D;d=b-a;c=f'{IMG}/v_{n}.mp4';k=vu.get(n,0);vu[n]=k+1
        im=f'{IMG}/{n}.png'
        if not os.path.exists(im) and not os.path.exists(f'{o}/film.json'): sys.exit('image manque '+n)
        fixe=lambda d,z,y,zf:dict(duree=round(d,3),secours=im,zoom=z,y=y,zoom_fin=zf)
        if os.path.exists(c) and k==0:
            L=dur(c)-.08;u=min(d,L*1.25);reste=d-u
            if reste<1.2: u=d
            P.append(dict(duree=round(u,3),src=f'v_{n}.mp4',de=0.,a=round(min(L,u),3),secours=im))
            if u<d: P.append(fixe(d-u,1.32,.36,1.07))
        elif d>5.2:
            h=d*.52;P+= [fixe(h,1.,.45,1.10),fixe(d-h,1.38,.36,1.08)]
        else: P.append(fixe(d,1.35 if k%2 else 1.,.36 if k%2 else .45,1.09))
    film=os.path.exists(f'{o}/film.json')
    if film: P=json.load(open(f'{o}/film.json'))
    # durées exactes en images entières
    t=0;acc=0
    for p in P:
        t+=p['duree'];IPS=int(os.environ.get('IPS','30'));n=round(t*IPS)-acc;acc+=n;p['duree']=n/IPS
        if 'src' in p: p['a']=min(p['a'],dur(f"{IMG}/{p['src']}")-(0 if film else .05))
    X=[]
    for s in R:
        m=[]
        for ph in re.findall(r'[^.!?…]+[.!?…]*["”’]?|[.!?…]+',s['texte']):
            w=ph.split()
            while w:
                q=4 if len(w)!=5 else 3;m.append(w[:q]);w=w[q:]
        tot=sum(len(' '.join(z)) for z in m);a=s['debut']
        for z in m:
            b=a+(s['fin']-s['debut'])*len(' '.join(z))/tot;g=max(range(len(z)),key=lambda i:len(re.sub(r'\W','',z[i])))
            z=list(z);z[g]=re.sub(r"^(\W*)(.*?)(\W*)$",r"\1*\2*\3",z[g]);X.append([round(a,2),round(b,2),' '.join(z)]);a=b
    acc=[];t=0;i=0
    while t<D-.5: acc.append([round(t,2),min(5.2,D-t),AC[i%4],.9]);t+=4.6;i+=1
    json.dump(dict(duree=D,ambiance=dict(vent=.13,mer=.08 if o[:3] in('001','102') else .0),accords=acc,cloches=[[round(s['fin'],2),[74,77,81,86][n%4],.06] for n,s in enumerate(R) if n%3==1 and s['fin']<D-1],bruitages=[[max(0,round(R[n]['debut']-.15,2)),b,g] for n,b,g in BR.get(o,[])]),open(f'{o}/sons.json','w'))
    if os.path.exists(f'{o}/sons_main.json'):
        q=json.load(open(f'{o}/sons.json'));q.update(json.load(open(f'{o}/sons_main.json')));json.dump(q,open(f'{o}/sons.json','w'))
    if os.path.exists(f'{o}/bruits.json'):  # vrais bruits : [fichier, t du pic, gain, options, avant, apres]
        from mixeur import mixe
        mixe([(f'{o}/v.wav',0,D,0,1.)],D,json.load(open(f'{o}/bruits.json')),f'{o}/mix.wav')
    elif int(o[:3])>=201 or o[:3] in('103','104'): sys.exit(f'{o} : bruits.json manque ; pas de bruits fabriques par le code (Rayen, 01/01/2027)')
    else:
        subprocess.run([sys.executable,S+'/son.py',f'{o}/v.wav',f'{o}/sons.json',f'{o}/mix.wav'],check=True)
    if o in FREDON: fredonne(f'{o}/mix.wav',FREDON[o])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{o}/mix.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-b:a','192k',f'{o}/son.mp3'],check=True)
    json.dump(dict(son='son.mp3',police='Baloo 2 ExtraBold',plans=P,textes=X),open(f'{o}/montage.json','w'),ensure_ascii=False,indent=1)
    out=f'{o}/{TITRE.get(o,'essai')}.mp4';subprocess.run([sys.executable,S+'/monter.py',f'{o}/montage.json',IMG,out],check=True,stdout=subprocess.DEVNULL)
    open(f'{o}/clips_utilises.txt','w').write('\n'.join(p['src'] for p in P if 'src' in p))
    print(o,round(D,1),'s',len(P),'plans',sum('src' in p for p in P),'clips');subprocess.run([sys.executable,S+'/controle_final.py',out])
