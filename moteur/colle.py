"""colle.py ID : joint les morceaux, 15 -> 30 images/s plan par plan, pose voix et textes (monte.py) -> Short fini"""
import sys,os,glob,json,subprocess,re
sys.path.insert(0,'/home/claude/r2');from lignes import LT
import cv2,numpy as np
def nettoie(j,o,n):
    """une image calculee entre deux est remplacee par la vraie quand ca bouge trop vite (sinon : fantomes)"""
    A=cv2.VideoCapture(j);B=cv2.VideoCapture(o);t=o[:-4]+'_n.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',t],stdin=subprocess.PIPE)
    pe=lambda f:cv2.resize(f,(54,96),interpolation=cv2.INTER_AREA).astype(np.int16);ok,a=A.read();c=0
    for i in range(0,n,2):
        ok,b=A.read();b=b if ok else a;B.read();ok2,m=B.read();p.stdin.write(a.tobytes())
        fort=np.abs(pe(a)-pe(b)).mean(2);g=np.sort(fort.ravel())[-26:].mean()>95 or not ok2;c+=g
        p.stdin.write((a if g else m).tobytes());a=b
    p.stdin.close();assert p.wait()==0;os.replace(t,o);print(o[-10:],'gardees',c,'/',n//2)
I=sys.argv[1];R='/home/claude/r2';d=f'{R}/f_{I}';L=LT[I];F='/home/claude/prive/fab';IMG=F+'/film';os.makedirs(IMG,exist_ok=True);P=[];n0=0;FPS=int(os.environ.get('FPS','24'))
for k,(a,b) in enumerate(zip(L[:-1],L[1:])):
    n1=round(b[0]*FPS);n=n1-n0;n0=n1;fs=sorted(glob.glob(f'{d}/{I}_{k:02d}_*.mp4'));t=f'{d}/l{k}.txt';open(t,'w').write(''.join(f"file '{x}'\n" for x in fs));o=f'{I}_{k:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',t,'-vf',f'setpts=N/{FPS}/TB','-r',str(FPS),'-frames:v',str(n),'-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'{IMG}/{o}'],check=True)
    P.append(dict(duree=n/FPS,src=o,de=0.,a=round(n/FPS,4),secours=o))
json.dump(P,open(f'{F}/{I}/film.json','w'));print(I,len(P),sum(p['duree'] for p in P))
