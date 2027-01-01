"""mixeur.py : vrais bruitages enregistres, poses sur leur pic ; la musique et les bruits baissent sous la voix. Rien de synthetise."""
import numpy as np,soundfile as sf,subprocess,io
SR=48000
def lis(f,hz=None,bas=None,vit=1.):
    af=[f'asetrate={int(48000*vit)},aresample=48000'] if vit!=1 else []
    af=['aresample=48000']+af+([f'lowpass=f={hz}'] if hz else [])+([f'highpass=f={bas}'] if bas else [])
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',','.join(af),'-ac','2','-ar','48000','-f','wav','-'],capture_output=True,check=True).stdout;y,_=sf.read(io.BytesIO(b));return y/max(1e-6,abs(y).max())
def pic(y):
    e=np.convolve(abs(y).max(1),np.ones(480)/480,'same');return int(e.argmax())
def clair(y):
    """voix : sans grondement, un peu plus nette"""
    from scipy.signal import butter,sosfilt
    a=sosfilt(butter(2,80,'hp',fs=SR,output='sos'),y);return a+.33*sosfilt(butter(1,[2100,4200],'bp',fs=SR,output='sos'),a)
def mixe(voix,D,L,out):
    """L : (fichier, t du pic, gain, options, coupe avant le pic en s, duree apres le pic)"""
    o=np.zeros((int(D*SR),2));v=np.zeros((int(D*SR),2))
    for f,t,g,op,av,ap in L:
        y=lis(f,**op);p=pic(y);a=max(0,p-int(av*SR));y=y[a:p+int(ap*SR)].copy();n=min(len(y),int(.01*SR));y[:n]*=np.linspace(0,1,n)[:,None];m=min(len(y),int(.25*ap*SR));y[-m:]*=np.linspace(1,0,m)[:,None]**2;i=int(t*SR)-(p-a)
        if i<0:y=y[-i:];i=0
        y=y[:len(o)-i];o[i:i+len(y)]+=y*g
    for f,a,b,t,g in voix:
        y,sr=sf.read(f);y=y if y.ndim==1 else y[:,0];y=np.interp(np.arange(0,len(y)/sr,1/SR),np.arange(len(y))/sr,y)[int(a*SR):int(b*SR)];n=int(.008*SR);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);y=y/(np.sqrt(np.mean(y[abs(y)>.02]**2))+1e-9)*.13*g;i=int(t*SR);y=y[:len(v)-i];y=clair(y);v[i:i+len(y)]+=y[:,None]
    e=np.convolve(abs(v).max(1),np.ones(int(.12*SR))/int(.12*SR),'same');o*=(1-.45*np.clip(e/.05,0,1))[:,None];sf.write(out,np.clip(o+v,-.98,.98),SR)
