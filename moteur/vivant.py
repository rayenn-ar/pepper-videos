"""vivant.py : donne une vraie vie a une image cinema (regard, tete, souffle, tissu, vent, lampe, brume). 24 i/s, 1080x1920."""
import numpy as np,cv2,subprocess,json,os,sys
W,H,SW,SH=1080,1920,768,1344;FPS=24;Q=4
cv2.setNumThreads(1)
gy,gx=np.mgrid[0:SH//Q,0:SW//Q].astype(np.float32)*Q+Q/2
def ss(x,a,b): u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def ell(cx,cy,rx,ry,d=.45):
    r=np.sqrt(((gx-cx)/rx)**2+((gy-cy)/ry)**2);return (1-ss(r,1-d,1+d)).astype(np.float32)
def bruit(seed,n=5):
    r=np.random.default_rng(seed);ph=r.uniform(0,6.28,n);fr=r.uniform(.12,.55,n);return lambda t:float(sum(np.sin(6.283*f*t+p)/(1+i*.4) for i,(f,p) in enumerate(zip(fr,ph)))/2.2)
class Champ:
    def __init__(s): s.x=np.zeros_like(gx);s.y=np.zeros_like(gx)
    def add(s,m,dx,dy): s.x-=m*dx;s.y-=m*dy
    def rot(s,m,px,py,deg):
        a=np.deg2rad(deg);X=gx-px;Y=gy-py;s.x+=m*(np.cos(a)*X+np.sin(a)*Y-X);s.y+=m*(-np.sin(a)*X+np.cos(a)*Y-Y)
    def ech(s,m,px,py,kx,ky): s.x+=m*(gx-px)*(1/kx-1);s.y+=m*(gy-py)*(1/ky-1)
def paupiere(im,cx,cy,rx,ry,c,ang=0.):
    """la fourrure du dessus descend sur l'oeil, l'oeil ne bouge pas"""
    if c<.02:return
    x0,x1=int(cx-rx*1.12),int(cx+rx*1.12)+1;top=int(cy-ry*1.9);bot=int(cy+ry*1.15);R=im[top:bot,x0:x1].copy();h,w=R.shape[:2]
    X=(np.arange(w)+x0-cx)/rx;b=np.sqrt(np.clip(1-(X/1.12)**2,0,1));yt=cy-ry*1.06*b-top;yb=cy+ry*(.80*b+.16*b*b)-top;yl=yt+(yb-yt)*c
    Y=np.arange(h)[:,None].astype(np.float32);d=ry*.42;src=np.where(Y<yl[None],(yt-d)[None]+(Y-(yt-d)[None])*d/np.maximum(yl-yt+d,1)[None],Y);src=np.where(Y<(yt-d)[None],Y,src).astype(np.float32)
    mx=np.repeat(np.arange(w)[None].astype(np.float32),h,0);L=cv2.remap(R,mx,src,cv2.INTER_LINEAR)
    m=(1/(1+np.exp(-(yl[None]-Y)/1.2)))*(b[None]>0.05)*(Y>(yt-d)[None]);v=np.clip((Y-yt[None])/np.maximum(yb-yt,1)[None],0,1);L=L*(1-.22*v*(v>0))[...,None]
    lash=np.exp(-((Y-yl[None])/3.2)**2)*(b[None]>.12)*min(1,c*3)
    im[top:bot,x0:x1]=(R*(1-m[...,None])+L*m[...,None])*(1-.72*lash[...,None])
def clign(t,L,d=.20):
    c=0
    for a in L:
        u=(t-a)/d
        if 0<u<1:c=max(c,np.sin(np.pi*u)**.6)
    return float(c)
def cube_brume(seed):
    r=np.random.default_rng(seed);n=np.zeros((256,512),np.float32)
    for k,a in((4,1),(8,.6),(16,.35),(32,.18)):
        z=r.random((k,k*2)).astype(np.float32);z=np.hstack([z,z[:,:1]]);n+=a*cv2.resize(z,(512,256),interpolation=cv2.INTER_CUBIC)
    n=(n-n.min())/(n.max()-n.min());return np.hstack([n,n])
class Grains:
    def __init__(s,n,seed,vx=8,vy=-10,taille=(1.2,4),coul=(255,214,150),force=.5):
        r=np.random.default_rng(seed);s.p=r.random((n,2))*[W,H];s.v=np.c_[r.normal(vx,abs(vx)*.5+3,n),r.normal(vy,abs(vy)*.5+3,n)];s.r=r.uniform(*taille,n);s.f=r.uniform(.3,1,n);s.q=r.uniform(0,6.28,n);s.c=np.array(coul[::-1],np.float32);s.k=force
    def trace(s,F,t,vent=0.):
        C=np.zeros((H//2,W//2),np.float32)
        for (x,y),(a,b),r,f,q in zip(s.p,s.v,s.r,s.f,s.q):
            X=(x+a*t+vent*(.5+f)+18*np.sin(q+t*1.1))%W/2;Y=(y+b*t+12*np.cos(q*2+t*.9))%H/2;cv2.circle(C,(int(X*16),int(Y*16)),max(8,int(r*8)),float(f*(.55+.45*np.sin(q+t*2.4))),-1,cv2.LINE_AA,4)
        C=cv2.GaussianBlur(C,(0,0),1.3);C=cv2.resize(C,(W,H));F+=C[...,None]*s.c*s.k
def rends(img,out,dur,scene,cam,graine=1):
    """scene(t,im,D)->dict(lum,brume,grains,vent,post) ; cam(k,t)->(cx,cy,zoom,roulis)"""
    S=cv2.imread(img).astype(np.float32);N=round(dur*FPS)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    br=cube_brume(graine);nz=np.random.default_rng(3)
    oy,ox=np.mgrid[0:H,0:W].astype(np.float32);jb=(bruit(graine+7),bruit(graine+8),bruit(graine+9));vg=1-.20*ss(np.hypot((ox-W/2)/W,(oy-H/2)/H),.45,.85)
    for i in (range(N) if 'SEUL' not in os.environ else [int(float(v)*FPS) for v in os.environ['SEUL'].split(',')]):
        t=i/FPS;k=i/max(1,N-1);im=S.copy();D=Champ();o=scene(t,im,D) or {}
        cx,cy,z,ro=cam(k,t);cx+=2.2*jb[0](t);cy+=2.2*jb[1](t);ro+=.12*jb[2](t);s=SH/H/z;a=np.deg2rad(ro)
        hw,hh=W*s/2+3,H*s/2+3;cx=float(np.clip(cx,hw,SW-hw)) if hw*2<SW else SW/2;cy=float(np.clip(cy,hh,SH-hh)) if hh*2<SH else SH/2
        X=(ox-W/2)*s;Y=(oy-H/2)*s;mx=cx+np.cos(a)*X-np.sin(a)*Y;my=cy+np.sin(a)*X+np.cos(a)*Y;mx=mx.astype(np.float32);my=my.astype(np.float32)
        dx=cv2.remap(D.x,mx/Q-.5,my/Q-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);dy=cv2.remap(D.y,mx/Q-.5,my/Q-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        im=im.astype(np.float32);F=cv2.remap(im,mx+dx,my+dy,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101)
        if 'brume' in o:
            f,v,y0,c=o['brume'];u=(t*v*.25)%512;q=cv2.getRectSubPix(br,(112,256),(56+u,128));B=cv2.resize(cv2.GaussianBlur(q,(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC);B=np.clip(B*1.5-.45,0,1)*ss(oy/H,y0,y0+.45)*f;F=F*(1-B[...,None])+np.array(c[::-1],np.float32)*B[...,None]
        for g in o.get('grains',[]): g.trace(F,t,o.get('vent',0.))
        if 'post' in o:F=o['post'](F,mx,my)
        F=F*vg[...,None]*o.get('lum',1.)+nz.normal(0,1.1,(H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None]
        F=np.clip(F,0,255).astype(np.uint8)
        if 'SEUL' in os.environ: cv2.imwrite(out[:-4]+f'_{t:.1f}.jpg',F)
        else:p.stdin.write(F.tobytes())
    p.stdin.close();p.wait()
class Ruban:
    """decoupe un pan d'echarpe et le fait voler le long d'une courbe ; dessous, la fourrure est reconstruite"""
    def __init__(s,img,m,x,y0,y1,larg):
        S=cv2.imread(img);s.x,s.y0,s.L,s.w=x,y0,y1-y0,larg;m8=(m>.25).astype(np.uint8);f=cv2.inpaint(S,cv2.dilate(m8,np.ones((13,13))),9,cv2.INPAINT_TELEA).astype(np.float32)
        r=np.random.default_rng(1).normal(0,1,(SH,SW)).astype(np.float32);r=cv2.GaussianBlur(r,(0,0),.8,sigmaY=5)*16;a=cv2.GaussianBlur(cv2.dilate(m8,np.ones((13,13))).astype(np.float32),(0,0),3)[...,None]
        s.fond=S*(1-a)+(f+r[...,None])*a;s.src=S.astype(np.float32);s.m=cv2.GaussianBlur(cv2.erode(m8,np.ones((3,3))).astype(np.float32),(0,0),1.1)
    def pose(s,im,ang,lum=1.):
        """ang(s01)->degres : 0 = pend, negatif = part a gauche"""
        n=70;u=np.linspace(0,1,n);A=np.deg2rad(np.array([ang(v) for v in u]));T=np.c_[np.sin(A),np.cos(A)];C=np.r_[[[0,0]],np.cumsum((T[1:]+T[:-1])/2*s.L/(n-1),0)]+[s.x,s.y0]
        x0,y0=np.maximum(0,C.min(0)-s.w).astype(int);x1,y1=np.minimum([SW,SH],C.max(0)+s.w).astype(int);Y,X=np.mgrid[y0:y1:2,x0:x1:2];d=(X[...,None]-C[:,0])**2+(Y[...,None]-C[:,1])**2;i=d.argmin(-1);px,py=X-C[i,0],Y-C[i,1];t=T[i]
        al=px*t[...,0]+py*t[...,1];nr=px*t[...,1]-py*t[...,0];sm=s.y0+u[i]*s.L+al;ok=(np.abs(nr)<s.w)&((i<n-1)|(al<24))&((i>0)|(al>-3))
        sz=(x1-x0,y1-y0);mx=cv2.resize((s.x+nr).astype(np.float32),sz);my=cv2.resize(sm.astype(np.float32),sz);k=cv2.resize(ok.astype(np.float32),sz)
        a=(cv2.remap(s.m,mx,my,cv2.INTER_LINEAR)*k)[...,None];c=cv2.remap(s.src,mx,my,cv2.INTER_CUBIC)*lum
        om=cv2.GaussianBlur(a[...,0],(0,0),7)[...,None];R=im[y0:y1,x0:x1];R*=1-.30*om;im[y0:y1,x0:x1]=R*(1-a)+c*a
def lampe(im,cx,cy,r,g):
    """la flamme respire : lumiere additive chaude autour de la lampe"""
    x0,x1=max(0,int(cx-r)),min(SW,int(cx+r));y0,y1=max(0,int(cy-r)),min(SH,int(cy+r));Y,X=np.mgrid[y0:y1,x0:x1];d=np.hypot(X-cx,Y-cy)/r;m=np.clip(1-d,0,1)**2;im[y0:y1,x0:x1]*=(1+g*m[...,None]*np.array([.6,.85,1.],np.float32))
