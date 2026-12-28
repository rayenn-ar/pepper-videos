"""fredon.py sortie.wav tempo stop : la berceuse de Mamie Prune fredonnee par Flint (thème original de la chaîne).
Demande pyworld et les voix Kokoro (dossier courant). AIR = la melodie, a reprendre partout ou la chanson revient."""
import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
sr=48000
# (note MIDI, temps) : berceuse de Mamie Prune, 3/4, composee pour la chaine
AIR=[(62,1),(65,.5),(64,.5),(62,1),(69,2),(67,1),(65,1),(67,.5),(65,.5),(64,1),(60,2),(64,1),(65,1.5),(64,.5),(62,1),(57,2),(60,1),(62,3)]
def hum(air,tempo=.52,oct=-12,stop=None,src='m_bm_george_1.wav',a0=165,b0=250,form=.94):
    """timbre : le vrai « m » tenu de la voix Kokoro, rejoue sur la melodie (vocodeur WORLD)"""
    import pyworld as pw
    v,fs=sf.read(src);v=v.astype(float);f,tt=pw.harvest(v,fs,f0_floor=60,f0_ceil=400);sp=pw.cheaptrick(v,f,tt,fs);ap=pw.d4c(v,f,tt,fs)
    D=sum(b for _,b in air)*tempo+1.2;n=int(D/.005);t=np.arange(n)*.005;F=np.zeros(n);a=np.zeros(n);p=0
    for i,(m,b) in enumerate(air):
        i0,i1=int(p*tempo/.005),int((p+b)*tempo/.005);F[i0:]=m+oct;L=i1-i0;k=np.arange(L)/L;ph=i in(0,5,11,15)           # debut de phrase : petite respiration et attaque par en dessous
        if ph:F[i0:i0+22]-=np.linspace(1.6,0,22)
        a[i0:i1]=(.66+.34*np.clip(np.sin(np.pi*k),0,1)**.7)*(1-(.95 if ph else .38)*np.exp(-np.arange(L)*.005/(.10 if ph else .045)))*(1-(.85 if i in(4,10,14) else .18)*np.clip((k-.82)/.18,0,1));p+=b
    e=min(n,int((p*tempo+.7)/.005));i1=int(p*tempo/.005);a[i1:e]=a[i1-1]*np.linspace(1,0,e-i1)**1.5;F[i1:]=F[i1-1]
    sm=lambda x,k:np.convolve(np.pad(x,(k,k),'edge'),np.hanning(k)/np.hanning(k).sum(),'same')[k:-k]
    r=np.random.default_rng(5);w=sm(r.standard_normal(n),40);w/=abs(w).max();F=sm(F,19)+.16*np.sin(2*np.pi*4.8*t+.8*np.sin(t*1.1))*np.clip(.55+.5*np.sin(t*1.3),0,1)+.13*w;a=sm(a,9)*(1+.10*sm(r.standard_normal(n),30))
    per=b0-a0;q=np.abs((np.arange(n)*.7)%(2*per)-per)+a0;q=np.clip(q.astype(int),a0,b0-1);S=sp[q];S=S/S.sum(1,keepdims=True)*S.sum(1).mean();A=ap[q]
    fr=np.arange(S.shape[1]);S=np.stack([np.interp(fr/form,fr,x) for x in S])*(a[:,None]**2)+1e-14;y=pw.synthesize(440*2**((F-69)/12),S.copy(order='C'),np.clip(A,0,1).copy(order='C'),fs)
    y=np.interp(np.arange(0,len(y),fs/sr),np.arange(len(y)),y);y/=abs(y).max()
    if stop:y[int(stop*sr):]=0;k=int(.05*sr);z=int(stop*sr);y[z-k:z]*=np.linspace(1,0,k)
    return y
def loin(x,d=2.4,wet=.55,lp=2800):  # cage d'escalier en pierre
    r=np.random.default_rng(8);n=int(d*sr);t=np.arange(n)/sr;ir=r.standard_normal(n)*np.exp(-t*2.8);ir[:int(.018*sr)]=0
    for k,g in((.031,.8),(.057,.6),(.083,.45),(.127,.3)):ir[int(k*sr)]+=g*14
    ir=sosfilt(butter(2,[160,lp],'band',fs=sr,output='sos'),ir);ir/=np.sqrt((ir**2).sum());return (1-wet)*np.pad(x,(0,n-1))+wet*fftconvolve(x,ir)
def source(p='fredon_m.wav'):  # le « m » de reference, tire de la voix bm_george
    import os
    if not os.path.exists(p):
        from kokoro_onnx import Kokoro
        a,r=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin').create('hˈʌmːːːː mːːːːː',voice='bm_george',speed=.6,lang='en-us',is_phonemes=True);sf.write(p,a,r)
    return p
if __name__=='__main__':
    o,te,st=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);y=loin(hum(AIR,te,stop=st,src=source()));sf.write(o,y/abs(y).max()*.7,sr)
