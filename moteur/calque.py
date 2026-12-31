from vivant import *
class Calque:
    """decoupe un personnage (grabCut), reconstruit le decor derriere, et le fait vraiment avancer"""
    def __init__(s,img,boite,sur=[],hors=[],coupe=None,trou=[]):
        S=cv2.imread(img);m=np.full(S.shape[:2],cv2.GC_BGD,np.uint8);x0,y0,x1,y1=boite;m[y0:y1,x0:x1]=cv2.GC_PR_BGD
        for x,y,rx,ry in sur:cv2.ellipse(m,(x,y),(int(rx*1.25),int(ry*1.2)),0,0,360,cv2.GC_PR_FGD,-1)
        for x,y,rx,ry in sur:cv2.ellipse(m,(x,y),(int(rx*.7),int(ry*.7)),0,0,360,cv2.GC_FGD,-1)
        for x,y,rx,ry in hors:cv2.ellipse(m,(x,y),(rx,ry),0,0,360,cv2.GC_BGD,-1)
        cv2.grabCut(S,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);k=np.isin(m,(1,3)).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3)))
        n,l,st,_=cv2.connectedComponentsWithStats(k);k=(l==1+st[1:,4].argmax()).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9)));s.k=k if coupe is None else k*coupe(*np.mgrid[0:SH,0:SW][::-1]).astype(np.uint8);k=s.k
        s.m=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))).astype(np.float32),(0,0),1.2);s.src=S.astype(np.float32);g=cv2.dilate(k,np.ones((25,25)));g[:850]=cv2.dilate(k,np.ones((9,9)))[:850];[cv2.ellipse(g,(x,y),(rx,ry),0,0,360,1,-1) for x,y,rx,ry in trou];P=cv2.resize(S,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);f=cv2.inpaint(P,cv2.resize(g,(P.shape[1],P.shape[0]),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA);f=cv2.resize(f,(SW,SH),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        s.g=g;s.fond=f
    def fini(s,sources=((-300,10),(-330,-60),(180,30))):
        """bouche le trou : basse frequence reconstruite + vrai grain pris a cote (jamais dans le personnage)"""
        a=cv2.GaussianBlur(s.g.astype(np.float32),(0,0),6)[...,None];ok=1-cv2.dilate(s.g,np.ones((9,9)));N=(s.src*ok[...,None]);nb=lambda z,q:cv2.GaussianBlur(z,(0,0),q)
        bas=nb(N,16)/np.maximum(nb(ok.astype(np.float32),16),.02)[...,None];h=(s.src-bas)*ok[...,None];f=cv2.GaussianBlur(s.fond,(0,0),9);pris=np.zeros((SH,SW),np.float32)
        for dx,dy in sources:
            o=np.zeros((SH,SW),np.float32);t=np.zeros_like(h);M=np.float32([[1,0,-dx],[0,1,-dy]]);t=cv2.warpAffine(h,M,(SW,SH));o=cv2.GaussianBlur(cv2.warpAffine(ok.astype(np.float32),M,(SW,SH)),(0,0),4);w=np.clip(o*1.3-.3,0,1)*(1-pris);f+=t*w[...,None];pris+=w
        s.vide=np.clip(s.src*(1-a)+f*a,0,255).astype(np.float32);return s
    def pose(s,im,px,py,dx,dy,z=1.,ang=0.,ex=1.,ey=1.,ombre=.35,lum=1.):
        """(px,py)=pieds ; deplace, grandit, penche, ecrase"""
        a=np.deg2rad(ang);c,q=np.cos(a),np.sin(a);A=np.array([[c*z*ex,-q*z*ey],[q*z*ex,c*z*ey]],np.float32);t=np.array([px+dx,py+dy])-A@np.array([px,py]);M=np.c_[A,t].astype(np.float32)
        if ombre:
            Y,X=np.mgrid[0:SH:4,0:SW:4];d=np.exp(-(((X-px-dx)/(75*z))**2+((Y-py-dy)/(17*z))**2));im*=1-ombre*cv2.resize(d.astype(np.float32),(SW,SH))[...,None]
        k=cv2.warpAffine(s.m,M,(SW,SH))[...,None];im[:]=im*(1-k)+cv2.warpAffine(s.src,M,(SW,SH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*k*lum
