"""couv.py : couverture de chaque Short. Nom de l'histoire + PART n of N, lisible dans la grille (zone 3:4 du milieu)."""
import sys,subprocess,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
H={'001':("THE LIGHTHOUSE|THAT WOKE UP",8,(226,60,52)),'101':("THE COAT|WITH NO BUTTONS",3,(42,112,214)),'102':("THE MONSTER|IN THE FOGHORN",3,(232,138,20))}
D={'001-8':430,'001-7':190,'001-6':40,'001-5':90,'101-1':190,'001-2':0,'102-2':150,'102-3':200,'101-3':60}
# source : (video ou image, seconde, centre x, haut y, zoom)
S={'001-8':('img/w5.png',None),'001-7':('couv/c7.png',None),'001-6':('img/y3.png',None),'001-5':('img/x7b.png',None),'001-1':('001-1v',28),'001-2':('001-2',20.5),'001-3':('001-3',34),'001-4':('001-4',13.2),'101-1':('101-1',37),'101-2':('101-2',25),'101-3':('101-3',34),'102-1':('102-1',40),'102-2':('img/e6.png',None),'102-3':('img/f7.png',None)}
F=lambda t:ImageFont.truetype('couv/Lilita.ttf',t)
def fond(i,t=None):
    s,q=S.get(i,(i,None));q=t if t is not None else q
    if s.endswith('.png'):return Image.open(s).convert('RGB').resize((1080,1890),3).resize((1080,1920),3) if 0 else Image.open(s).convert('RGB').resize((1097,1920),3).crop((8,0,1088,1920))
    v=glob.glob(s+'/*.mp4')[0] if not s.endswith('v') else 'couv/001-1.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(q),'-i',v,'-frames:v','1','couv/f.png'],check=True);return Image.open('couv/f.png').convert('RGB').resize((1080,1920),3)
def texte(d,x,y,t,f,c,o,oc=(12,16,34)):d.text((x,y),t,font=f,fill=c,anchor='mm',stroke_width=o,stroke_fill=oc)
def couv(i,t=None):
    h,n=i.split('-')[0],int(i.split('-')[1]);ti,N,co=H[h];A=np.asarray(fond(i,t)).astype(np.float32);u=D.get(i,110);A=np.concatenate([A[u:],np.repeat(A[-1:],u,0)])
    y=np.arange(1920)[:,None,None];k=np.clip((y-960)/260,0,1);k=k*k*(3-2*k)*.94;b=np.array(co)*.20+np.array([4,6,16]);I=Image.fromarray((A*(1-k)+b*k).astype(np.uint8));d=ImageDraw.Draw(I)
    z=max(F(100).getlength(l) for l in ti.split('|'));T=int(min(104,100*860/z))
    for j,l in enumerate(ti.split('|')):texte(d,540,1128+j*T*1.02,l,F(T),(255,226,120),9)
    y0=1300;d.rounded_rectangle((110,y0,970,y0+300),70,fill=co,outline=(255,255,255),width=12)
    texte(d,540-85,y0+148,f'PART {n}',F(190),(255,255,255),10,tuple(int(v*.45) for v in co));texte(d,540+318,y0+170,f'/ {N}',F(104),(255,255,255),6,tuple(int(v*.45) for v in co))
    I.save(f'img/couv/{i}.jpg',quality=92)
if __name__=='__main__':
    for a in sys.argv[1:]:i,_,t=a.partition('@');couv(i,float(t) if t else None)
def badge(i):
    h,n=i.split('-')[0],int(i.split('-')[1]);_,N,co=H[h];I=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(I);d.rounded_rectangle((350,395,730,505),50,fill=co+(255,),outline=(255,255,255,255),width=6);texte(d,540,449,f'PART {n} / {N}',F(74),(255,255,255),4,tuple(int(v*.45) for v in co));I.save(f'couv/b_{i}.png')
if __name__=='__main__':
    for a in sys.argv[1:]:badge(a.partition('@')[0])
