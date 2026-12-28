#!/usr/bin/env python3
"""son.py voix.wav sons.json sortie.wav : musique + bruitages synthétisés (aucun droit d'auteur) sous la voix.
sons.json : {"duree":42,"ambiance":{"vent":0.1,"mer":0.12},"accords":[[t,duree,[38,45,53]]],"cloches":[[t,74,0.09]],"bruitages":[[t,"boum",0.8]],"pistes":[[t,"fredon.wav",0.5]]}
Bruitages : boum clac souffle pas toc grince frotte montee etincelle goutte mouille ailes. Notes = numéros MIDI.
accords : 4e valeur facultative = volume (1 par défaut). pistes : fichiers wav ajoutés tels quels, non baissés sous la voix."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;R=np.random.default_rng(3);f=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*sr))/sr
def bande(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
bruit=lambda d:R.standard_normal(int(d*sr))
def cloche(m,d=2.2):
    t=T(d);w=f(m);return (np.sin(2*np.pi*w*t)*np.exp(-t*2.4)+.35*np.sin(2*np.pi*w*3.01*t)*np.exp(-t*6)+.12*np.sin(2*np.pi*w*5.9*t)*np.exp(-t*11))*np.minimum(1,t/.002)
def nappe(ns,d):
    t=T(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);x=0
    for n in ns:
        for det in(-.06,0,.07):x=x+np.sin(2*np.pi*f(n+det)*t+3*det)+.3*np.sin(4*np.pi*f(n+det)*t)
    return x*e/len(ns)/3
def boum(d=1.4,a=95,b=36):
    t=T(d);return np.sin(2*np.pi*np.cumsum(b+(a-b)*np.exp(-t*9))/sr)*np.exp(-t*3)
def clac():
    t=T(.35);return bande(R.standard_normal(len(t)),300,2600)*np.exp(-t*30)*.8+np.sin(2*np.pi*180*t)*np.exp(-t*18)*.6
def h(d,lo,hi):
    x=bande(bruit(d),lo,hi);return x*np.hanning(len(x))
def grince(d=2.2):
    t=T(d);c=np.zeros(len(t));p=0
    while p<len(t)-2500:
        u=p/len(t);n=np.arange(1800);c[p:p+1800]+=np.exp(-n/170)*np.sin(2*np.pi*(520+260*u+90*np.sin(u*13))*n/sr)*(.6+.4*R.random());p+=int(sr/(26+38*u+9*np.sin(u*19)))
    return c*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.4)*.25
def goutte():
    t=T(.5);return np.sin(2*np.pi*np.cumsum(620+900*np.exp(-t*26)+700*t)/sr)*np.exp(-t*16)*np.minimum(1,t/.003)*.8
def mouille():
    a=h(.16,500,2600)*.5;t=T(.16);return a*np.abs(np.sin(2*np.pi*23*t))+np.sin(2*np.pi*np.cumsum(260-900*t)/sr)*np.hanning(len(t))*.35
def ailes():
    t=T(.8);return bande(bruit(.8),500,3200)*np.clip(np.sin(2*np.pi*13*t),0,1)**2*np.hanning(len(t))*.6
FX={'goutte':goutte,'mouille':mouille,'ailes':ailes,'boum':boum,'clac':clac,'souffle':lambda:h(2,250,1600)*.6,'pas':lambda:h(.11,350,2400)*.5,'toc':lambda:np.sin(2*np.pi*210*T(.12))*np.exp(-T(.12)*45),'grince':grince,'frotte':lambda:h(1.5,900,3800)*.25,'montee':lambda:bande(bruit(1.6),400,5000)*(T(1.6)/1.6)**3*.5,'etincelle':lambda:sum(np.pad(cloche(n,1.2),(int(i*.07*sr),int((4-i)*.07*sr))) for i,n in enumerate((86,89,93,98,101)))*.35}
def main(v,js,out):
    S=json.load(open(js));D=S['duree'];N=int(D*sr);t=np.arange(N)/sr
    def add(b,t0,x,g):
        i=int(t0*sr);n=min(len(x),N-i)
        if n>0:b[i:i+n]+=x[:n]*g
    mus=np.zeros(N);fx=np.zeros(N)
    for a,d,n,*g in S.get('accords',[]):add(mus,a,nappe(n,d),.34*(g[0] if g else 1))
    for a,n,g in S.get('cloches',[]):add(mus,a,cloche(n),g)
    A=S.get('ambiance',{});fx+=A.get('vent',0)*bande(bruit(D)[:N],180,620)*(.55+.45*np.sin(.69*t+1));fx+=A.get('mer',0)*bande(bruit(D)[:N],90,900)*(.5+.5*np.sin(1.07*t))**2
    for a,n,g in S.get('bruitages',[]):add(fx,a,FX[n](),g)
    ir=bande(R.standard_normal(int(1.8*sr))*np.exp(-T(1.8)*3.6),200,5000);ir/=np.sqrt((ir**2).sum());w=lambda x,g:x+g*fftconvolve(x,ir)[:N]
    x,s0=sf.read(v);x=np.interp(np.arange(0,len(x),s0/sr),np.arange(len(x)),x)[:N];vo=np.zeros(N);vo[:len(x)]=x
    env=np.convolve((abs(vo)>.02)*1.,np.ones(int(.3*sr))/(.3*sr),'same')
    m=w(vo,.05)*.95+(w(mus,.45)*.55+w(fx,.25)*.5)*(1-.45*np.clip(env*1.4,0,1));
    for a,fl,g in S.get('pistes',[]):
        y,s1=sf.read(fl);y=np.interp(np.arange(0,len(y),s1/sr),np.arange(len(y)),y);b=np.zeros(N);add(b,a,y,g);m+=b*(1-.35*np.clip(env*1.4,0,1))
    m*=np.minimum(1,(D-t)/.35)
    g=10**(-16/20)*1.0/np.sqrt(np.mean(m[abs(m)>.01]**2));sf.write(out,np.tanh(m*min(g,2.5)*.95)*.93,sr)
if __name__=='__main__':main(*sys.argv[1:4])
