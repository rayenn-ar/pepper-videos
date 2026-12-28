#!/bin/bash
# apercu.sh scene.html DUREE [PAS] : une image toutes les PAS secondes (0.5 par défaut) -> apercu_0.jpg, apercu_1.jpg… À regarder avant le rendu complet (~5 min pour 40 s).
S=$1; P=${3:-0.5}; read A <<<"$(python3 -c "print(*[f'{i*$P+.05:g}' for i in range(0,int(float('$2')/$P)+1,2) if i*$P+.05<float('$2')])")"; read B <<<"$(python3 -c "print(*[f'{i*$P+.05:g}' for i in range(1,int(float('$2')/$P)+1,2) if i*$P+.05<float('$2')])")"
(node cap.cjs $S 8101 $A >/dev/null & node cap.cjs $S 8102 $B >/dev/null & wait)
python3 - "$2" "$P" <<'PY'
import cv2,numpy as np,sys
D,P=map(float,sys.argv[1:]);ts=[i*P+.05 for i in range(int(D/P)+1) if i*P+.05<D]
for n in range(0,len(ts),44):
    I=[]
    for t in ts[n:n+44]:
        i=cv2.resize(cv2.imread(f's_{t:g}.jpg'),(216,384),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{t:g}',(6,20),0,.55,(255,255,255),2);I.append(i)
    I+=[I[0]*0]*((-len(I))%11);cv2.imwrite(f'apercu_{n//44}.jpg',np.vstack([np.hstack(I[k:k+11]) for k in range(0,len(I),11)]));print(f'apercu_{n//44}.jpg')
PY
