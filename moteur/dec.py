"""dec.py : personnage decoupe grace a la meme image VIDE (faite par Gemini) -> masque propre"""
from vivant import *
def masque(plein,vide,boite,sur,hors=[],seuil=26):
    A=cv2.imread(plein);B=cv2.imread(vide);d=cv2.GaussianBlur(np.abs(A.astype(np.float32)-B).max(-1),(0,0),2);x0,y0,x1,y1=boite
    m=np.full(A.shape[:2],cv2.GC_BGD,np.uint8);R=m[y0:y1,x0:x1];R[:]=np.where(d[y0:y1,x0:x1]>seuil,cv2.GC_PR_FGD,cv2.GC_PR_BGD)
    for x,y,rx,ry in sur:cv2.ellipse(m,(x,y),(rx,ry),0,0,360,cv2.GC_FGD,-1)
    for x,y,rx,ry in hors:cv2.ellipse(m,(x,y),(rx,ry),0,0,360,cv2.GC_BGD,-1)
    cv2.grabCut(A,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK);k=np.isin(m,(1,3)).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=(l==1+st[1:,4].argmax()).astype(np.uint8);return cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5)))
