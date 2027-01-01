"""pose.py : de vraies poses (dessins differents du meme personnage, pieds au meme endroit), un passage court et souple de l'une a l'autre."""
from v001_6 import *
class Pose:
    def __init__(s,n,vert=35,teinte=(1,1,1)):
        S=cv2.imread(I+n+'.png').astype(np.float32);b,g,r=S[...,0],S[...,1],S[...,2];e=g-np.maximum(r,b);a=1-np.clip((e-vert)/55,0,1);k=(a>.5).astype(np.uint8);_n,l,st,_c=cv2.connectedComponentsWithStats(k);a=a*cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((7,7)));a=np.clip((a-.25)/.7,0,1);a=cv2.GaussianBlur(a,(0,0),.7)
        bo=cv2.GaussianBlur(a,(0,0),4)<.97;S[...,1]=np.where(bo,np.minimum(g,np.maximum(r,b)*1.0),g);s.a=a.astype(np.float32);s.p=S*np.array(teinte,np.float32)*s.a[...,None]
def plis(p,a,E):
    dx,dy=[cv2.resize(q,(SW,SH)) for q in(E.x,E.y)];Y,X=np.mgrid[0:SH,0:SW].astype(np.float32);return cv2.remap(p,X+dx,Y+dy,cv2.INTER_CUBIC),cv2.remap(a,X+dx,Y+dy,cv2.INTER_LINEAR)
def pose_sur(im,p,a,M,lum=1.,flou=(0,0)):
    p=cv2.warpAffine(p,M,(SW,SH),flags=cv2.INTER_CUBIC);a=cv2.warpAffine(a,M,(SW,SH))
    if max(flou)>1:k=np.zeros((31,31),np.float32);n=max(abs(flou[0]),abs(flou[1]),1);cv2.line(k,(int(15-flou[0]),int(15-flou[1])),(int(15+flou[0]),int(15+flou[1])),1,1);k/=k.sum();p=cv2.filter2D(p,-1,k);a=cv2.filter2D(a,-1,k)
    im[:]=im*(1-a[...,None])+p*lum
def Mt(px,py,dx,dy,z,ang=0,ex=1.,ey=1.):
    q=np.deg2rad(ang);c,n=np.cos(q),np.sin(q);A=np.array([[c*z*ex,-n*z*ey],[n*z*ex,c*z*ey]],np.float32);t=np.array([px+dx,py+dy])-A@np.array([px,py]);return np.c_[A,t].astype(np.float32)
FL={}
def passe(A,B,u,cle):
    """u 0..1 : le dessin A devient B en suivant le mouvement, pas en fondu"""
    if u<=0:return A.p,A.a
    if u>=1:return B.p,B.a
    if cle not in FL:
        g=[cv2.resize(np.clip(q.p+80*(1-q.a[...,None]),0,255).astype(np.uint8),(384,672)).mean(2).astype(np.uint8) for q in(A,B)];d=cv2.DISOpticalFlow_create(2);d.setFinestScale(0);FL[cle]=[cv2.resize(cv2.GaussianBlur(d.calc(x,y,None),(0,0),4),(SW,SH))*2 for x,y in(g,g[::-1])]
    f,b=FL[cle];Y,X=np.mgrid[0:SH,0:SW].astype(np.float32);w=lambda q,m,k:cv2.remap(q,(X+m[...,0]*float(k)).astype(np.float32),(Y+m[...,1]*float(k)).astype(np.float32),cv2.INTER_LINEAR)
    k=np.clip((u-.3)/.4,0,1);return w(A.p,b,u)*(1-k)+w(B.p,f,1-u)*k,w(A.a,b,u)*(1-k)+w(B.a,f,1-u)*k
def ressort(t,f=4.2,am=7.):return 0. if t<0 else float(1-np.exp(-am*t)*np.cos(6.283*f*t))
def choc1(t,f=5.,am=8.):return 0. if t<0 else float(np.exp(-am*t)*np.sin(6.283*f*t))
