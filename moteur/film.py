"""film.py ID : rend la ligne de temps LT[ID] a 15 images/s, 2 processus, reprenable"""
import sys,os,subprocess,threading,queue,json
from lignes import LT
I=sys.argv[1];d='f_'+I;os.makedirs(d,exist_ok=True);q=queue.Queue();FPS=int(os.environ.get('FPS','24'));L=LT[I];n0=0;k=0
for (a,sc,t0,t1),nx in zip(L[:-1],L[1:]):
    n1=round(nx[0]*FPS);n=n1-n0
    ts=[t0+(t1-t0)*i/n for i in range(n)]
    for j in range(0,n,40): q.put((k,sc,ts[j:j+40],j));
    k+=1;n0=n1
def w(p):
    while True:
        try:k,sc,ts,j=q.get_nowait()
        except queue.Empty:return
        o=f'{I}_{k:02d}_{j:03d}.mp4'
        if os.path.exists(f'{d}/{o}'):continue
        for e in range(3):
            subprocess.run(f"node capt.cjs {sc} {p} r {' '.join('%.4f'%t for t in ts)} | python3 post24.py {o} {len(ts)}",shell=True,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
            if os.path.exists(o):os.rename(o,f'{d}/{o}');break
T=[threading.Thread(target=w,args=(8500+i,)) for i in range(2)];[t.start() for t in T];[t.join() for t in T];open(d+'/DONE','w').write('ok')
