"""dec.py : fond vert (Gemini) -> personnage detoure, bras separe si besoin ; se pose sur le decor vide (Gemini aussi)."""
from vivant import *
class Vert:
    def __init__(s,vert,decor,bras=None,epaule=(0,0),teinte=(1,1,1),pied=None,tout=False):
        s.pied=pied
        S=cv2.imread(vert).astype(np.float32);b,g,r=S[...,0],S[...,1],S[...,2];e=g-np.maximum(r,b);a=1-np.clip((e-18)/150,0,1);a=np.clip((a-.12)/.80,0,1)
        k=(a>.5).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(k);big=cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((9,9)));a=a*(big if not tout else cv2.dilate(np.isin(l,1+np.where(st[1:,4]>900)[0]).astype(np.uint8),np.ones((9,9))))
        S[...,1]=np.minimum(g,np.maximum(r,b)*.55+(r+b)*.25);s.src=S*np.array(teinte,np.float32);s.a=a.astype(np.float32);s.fond=cv2.imread(decor).astype(np.float32);s.ep=epaule
        s.m=None if bras is None else s.a*cv2.GaussianBlur(cv2.fillPoly(np.zeros((SH,SW),np.float32),[np.array(bras)],1),(0,0),1.)
        s.corps=s.a if bras is None else s.a*(1-cv2.fillPoly(np.zeros((SH,SW),np.float32),[np.array(bras)],1))
    def M(s,px,py,dx,dy,z,ang,ex=1.,ey=1.):
        q=np.deg2rad(ang);c,n=np.cos(q),np.sin(q);A=np.array([[c*z*ex,-n*z*ey],[n*z*ex,c*z*ey]],np.float32);t=np.array([px+dx,py+dy])-A@np.array([px,py]);return np.c_[A,t].astype(np.float32)
    def colle(s,im,m,M):
        k=cv2.warpAffine(m,M,(SW,SH),flags=cv2.INTER_AREA)[...,None];im[:]=im*(1-k)+cv2.warpAffine(s.src,M,(SW,SH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*k
    def pose(s,im,ang=0,lum=1.):
        I=s.M(0,0,0,0,1,0)
        if s.pied:X0,Y0,rx=s.pied;Y,X=np.mgrid[0:SH:4,0:SW:4];d=np.exp(-(((X-X0)/rx)**2+((Y-Y0)/24)**2));im*=1-.5*cv2.resize(d.astype(np.float32),(SW,SH))[...,None]
        if s.m is not None:s.colle(im,s.m,s.M(*s.ep,0,0,1,ang))
        s.colle(im,s.corps if s.m is not None else s.a,I)
    def marche(s,im,px,py,dx,dy,z,ang,ex,ey,ombre=.4):
        Y,X=np.mgrid[0:SH:4,0:SW:4];d=np.exp(-(((X-px-dx)/(170*z))**2+((Y-py-dy+4)/(26*z))**2));im*=1-ombre*cv2.resize(d.astype(np.float32),(SW,SH))[...,None];s.colle(im,s.a,s.M(px,py,dx,dy,z,ang,ex,ey))
