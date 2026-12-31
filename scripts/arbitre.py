#!/usr/bin/env python3
"""arbitre.py : les yeux de l'agent 13. Mesure le mouvement VRAI de chaque plan (personnages, une fois la camera retiree), la camera, le rythme, la lumiere, le son,
et fabrique les planches qui montrent le mouvement image par image.
  python3 scripts/arbitre.py VIDEO.mp4 DOSSIER [film.json]
film.json (liste de {duree}) donne les coupes ; sinon elles sont detectees."""
import sys,os,json,subprocess,re
import numpy as np,cv2
V,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);F=12;w,h=180,320
b=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'fps={F},scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
A=np.frombuffer(b,np.uint8).reshape(-1,h,w,3);G=[cv2.cvtColor(a,cv2.COLOR_BGR2GRAY) for a in A];N=len(A);D=N/F
if len(sys.argv)>3:c=np.cumsum([0]+[p['duree'] for p in json.load(open(sys.argv[3]))])
else:
    d=np.array([np.abs(A[i+1].astype(int)-A[i]).mean() for i in range(N-1)]);c=[0]+[(i+1)/F for i in range(N-1) if d[i]>26 and d[i]>2.5*np.median(d[max(0,i-6):i+7])]+[D]
P=[];gy,gx=np.mgrid[0:h,0:w].astype(np.float32);cen=np.stack([gx.ravel()-w/2,gy.ravel()-h/2,np.ones(w*h)],1);idx=np.arange(0,w*h,37)
for k in range(len(c)-1):
    a,z=int(np.ceil(c[k]*F))+0,min(N,int(np.floor(c[k+1]*F)));R=[];C=[];L=[G[i].mean() for i in range(a,z)]
    for i in range(a,z-1):
        f=cv2.calcOpticalFlowFarneback(G[i],G[i+1],None,.5,4,17,3,7,1.5,0);X=cen[idx];y=f.reshape(-1,2)[idx];m=np.ones(len(idx),bool)
        for _ in range(4):
            q,*_r=np.linalg.lstsq(X[m],y[m],rcond=None);e=np.hypot(*(X@q-y).T);m=e<=max(.25,np.percentile(e,65))
        r=np.hypot(*((cen@q).reshape(h,w,2)-f).transpose(2,0,1));lum=G[i]>14;r=r*lum;R.append(np.percentile(r,94)*F/h*100);C.append((q[2,0]*F/w*100,q[2,1]*F/h*100,(q[0,0]+q[1,1])/2*F*100))
    R=np.array(R or [0]);C=np.array(C or [(0,0,0)]);mv=float(R.mean());cx,cy,cz=C.mean(0)
    cam='fixe' if max(abs(cx),abs(cy),abs(cz))<1.2 else max((abs(cx),'suit a '+('gauche' if cx>0 else 'droite')),(abs(cy),'monte' if cy>0 else 'descend'),(abs(cz)*.9,'avance' if cz>0 else 'recule'))[1]
    P.append(dict(plan=k+1,de=round(float(c[k]),2),a=round(float(c[k+1]),2),duree=round(float(c[k+1]-c[k]),2),action=round(mv,1),pic=round(float(R.max()),1),camera=cam,vitesse_camera=round(float(np.abs(C).mean(0).max()),1),lumiere=round(float(np.mean(L or [0]))),niveau='FORT' if mv>=9 else 'MOYEN' if mv>=4 else 'FAIBLE'))
    # planche du mouvement : 10 images reparties, a 6 im/s au plus
    n=min(10,max(3,int((z-a)/2)));s=max(1,(z-a)//n);I=[cv2.resize(A[i],(144,256)) for i in range(a,z,s)[:10]] if z>a else []
    if I:cv2.imwrite(f'{O}/plan_{k+1:02d}.jpg',np.hstack(I))
hi=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-af','ebur128=peak=true,silencedetect=n=-42dB:d=0.7','-f','null','-'],capture_output=True,text=True).stderr
lu=re.findall(r'I:\s+(-?[\d.]+) LUFS',hi);pk=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',hi);si=[(float(a),float(b)) for a,b in zip(re.findall(r'silence_start: ([\d.]+)',hi),re.findall(r'silence_end: ([\d.]+)',hi))]
T=[p['duree'] for p in P];al=[]
fa=[p['plan'] for p in P if p['niveau']=='FAIBLE'];n=len(P)
if len(fa)>n/5:al.append(f'MOUVEMENT : {len(fa)} plans FAIBLES sur {n} (1 sur 5 au plus) : {fa}')
if n<D/3.5:al.append(f'RYTHME : {n} plans pour {D:.0f} s, il en faut au moins {int(np.ceil(D/3.5))}')
for p in P:
    if p['duree']>4.2:al.append(f"LONG : plan {p['plan']} dure {p['duree']} s ({p['de']}-{p['a']})")
for p,q in zip(P,P[1:]):
    if p['camera']==q['camera']!='fixe':al.append(f"CAMERA : plans {p['plan']} et {q['plan']}, meme mouvement ({p['camera']})")
if P and P[0]['niveau']=='FAIBLE':al.append(f"DEBUT : le premier plan ne bouge presque pas (action {P[0]['action']})")
if lu and not -17<=float(lu[-1])<=-12:al.append(f'SON : {lu[-1]} LUFS, viser -14')
if pk and float(pk[-1])>-.8:al.append(f'SON : crete {pk[-1]} dBFS, risque de saturation')
json.dump(dict(video=os.path.basename(V),duree=round(D,2),plans=P,son=dict(lufs=lu[-1:] ,crete=pk[-1:],silences=si),alertes=al),open(f'{O}/mesures.json','w'),indent=1,ensure_ascii=False)
print(f'{os.path.basename(V)} : {D:.1f} s, {n} plans');[print(f"{p['plan']:>2} {p['de']:>6}-{p['a']:<6} {p['duree']:>4}s action {p['action']:>5} (pic {p['pic']}) {p['niveau']:<6} camera {p['camera']} {p['vitesse_camera']}") for p in P];print('son',lu[-1:],pk[-1:],si);print('ALERTES');[print(' -',a) for a in al]
