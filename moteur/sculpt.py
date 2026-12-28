import numpy as np,json
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
L=lambda p:np.sqrt((p**2).sum(-1))
A=np.array
def ell(p,c,r):
    q=p-A(c);r=A(r);k0=L(q/r);k1=L(q/(r*r))+1e-9;return k0*(k0-1)/k1
def cone(p,a,b,ra,rb,sz=1):
    a,b=A(a,float),A(b,float);q=p-a;d=b-a;h=np.clip((q@d)/(d@d),0,1);v=q-h[...,None]*d;v=v*A([1,1,1/sz]);return L(v)-(ra+(rb-ra)*h)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def sd(a,b,k):h=np.clip(.5-.5*(a+b)/k,0,1);return a+(-b-a)*h+k*h*(1-h)
def ss(x,a,b):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
hx=lambda h:A([(int(h[i:i+2],16)/255)**2.2 for i in(0,2,4)])
OUT={};BIN=bytearray()
def bake(name,f,col,lo,hi,s=.016):
    ax=[np.arange(l,h+s,s) for l,h in zip(lo,hi)];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1);V=f(P)
    v,F,_,_=marching_cubes(V,0,spacing=(s,)*3);v=v+A(lo);e=.004
    n=np.stack([f(v+A(d)*e)-f(v-A(d)*e) for d in np.eye(3)],-1);n/=L(n)[:,None]+1e-9
    v=v-n*f(v)[:,None]*.9;c=col(v)
    F=F[:,::-1]
    ao=np.ones(len(v))
    for h,wt in((.02,.9),(.045,.8),(.09,.7),(.16,.55)):ao-=wt*np.clip(h-f(v+n*h),0,h)/h*.42
    c=c*np.clip(ao,.32,1)[:,None]**np.array([1.0,1.06,1.0])
    t=v[F];gn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);
    if (gn*n[F[:,0]]).sum()<0:F=F[:,::-1]
    o=[]
    for a,ty in((v,'<f4'),(n,'<f4'),(np.clip(c,0,1),'<f4'),(F,'<u4')):
        b=a.astype(ty).tobytes();o.append([len(BIN),a.size]);BIN.extend(b)
    OUT[name]=o;print(name,len(v))
def mix(a,b,k):return a+(b-a)*k[...,None]
# ================= PEPPER
G,GD,CR,PK=hx('8f97ad'),hx('626b84'),hx('f3e9da'),hx('e59a9c')
EY=A([.215,.02,.375])
def headf(p):
    m=p.copy();ax=np.abs(p[...,0]);m[...,0]=ax
    d=ell(p,(0,.03,0),(.575,.475,.48))
    d=su(d,ell(m,(.33,-.17,.12),(.27,.21,.27)),.16)      # joues
    d=su(d,ell(m,(.085,-.17,.44),(.135,.105,.12)),.07)   # babines
    d=su(d,ell(p,(0,-.275,.33),(.13,.085,.13)),.09)      # menton
    d=su(d,ell(p,(0,-.045,.42),(.085,.09,.12)),.10)      # pont du nez
    d=su(d,ell(m,(.20,.215,.36),(.17,.06,.08)),.12)      # arcade
    e=cone(p,(-.33,.33,-.02),(-.455,.83,-.03),.205,.028,.55);d=su(d,e,.10);d=sd(d,cone(p,(-.335,.40,.12),(-.435,.72,.055),.115,.012,.6),.035)
    e=cone(p,(.33,.33,-.02),(.45,.60,-.01),.205,.125,.5);d=su(d,e,.10);d=su(d,cone(p,(.455,.60,.03),(.60,.335,.20),.125,.03,.62),.035)
    return sd(d,L(m-EY)-.178,.035)
def headc(v):
    x,y,z=v.T;ax=np.abs(x);c=np.tile(G,(len(v),1));c=mix(c,GD,.55*ss(y,.12,.50)*ss(.35-z,-.3,.5))
    st=np.zeros(len(v))
    for a,w,l in((0,.030,.13),(.115,.026,.20)):st=np.maximum(st,ss(w-np.abs(ax-a-.12*np.maximum(0,.45-y)*(a>0)),-.004,.016)*ss(y,l+.06,l+.13)*ss(z,-.05,.10))
    for yy in(-.06,-.16):st=np.maximum(st,ss(.022-np.abs(y-yy-.18*(ax-.45)),-.006,.012)*ss(ax,.44,.50)*ss(z,-.12,-.02)*ss(.30-z,0,.08))
    c=mix(c,hx('4d5570'),.8*st)
    w=ss(-(ell(np.stack([ax,y,z],-1),(.075,-.195,.44),(.21,.165,.22))),-.045,.03);w=np.maximum(w,ss(.052+.25*np.maximum(0,.05-y)-ax,-.02,.03)*ss(z,.30,.40)*ss(.24-y,0,.14));c=mix(c,CR,w)
    r=ss(-(L(np.stack([ax,y,z],-1)-EY)-.225),-.02,.03);c=mix(c,mix(c,CR,np.full(len(v),.75)),r)
    pk=ss(-(cone(v,(-.335,.42,.10),(-.435,.72,.045),.125,.016,.8)),-.012,.012)*ss(z,-.03,.01)*(x<0)*ss(y,.40,.47);c=mix(c,PK,pk)
    b=ss(.12-L((v-A([0,0,0]))*A([0,1,1])-A([0,-.17,.33])),0,.1)*ss(ax,.26,.36);c=mix(c,hx('e39a90'),.40*b);return c*(1-.45*ss(-y,.25,.42)*ss(.35-z,0,.2))[:,None]
bake('head',headf,headc,(-.75,-.5,-.6),(.75,.95,.72))
def bodyf(p):
    m=p.copy();m[...,0]=np.abs(m[...,0])
    d=ell(p,(0,.42,0),(.335,.34,.30));d=su(d,ell(p,(0,.74,-.01),(.235,.26,.21)),.16);d=su(d,ell(m,(.19,.24,.02),(.18,.19,.22)),.12);return su(d,ell(m,(.20,.86,.0),(.11,.10,.11)),.10)
def bodyc(v):
    x,y,z=v.T;c=mix(np.tile(G,(len(v),1)),GD,.5*ss(-z,-.05,.25));w=ss(-ell(v,(0,.56,.24),(.215,.44,.24)),-.05,.05);c=mix(c,CR,w);return c*(1-.55*ss(y,.70,.86))[:,None]
bake('body',bodyf,bodyc,(-.5,-.05,-.45),(.5,1.1,.45))
def armf(p):
    d=cone(p,(0,0,0),(0,-.27,.02),.088,.074);d=su(d,ell(p,(0,-.385,.035),(.098,.088,.105)),.05);d=su(d,ell(p,(.085,-.355,.07),(.038,.05,.04)),.03)
    for i in(-1,1):d=sd(d,cone(p,(i*.032,-.47,.09),(i*.03,-.42,.15),.011,.008),.02)
    return d
sock=lambda y0:(lambda v:mix(np.tile(G,(len(v),1)),CR,ss(-v[:,1],y0-.025+.02*np.sin(np.arctan2(v[:,0],v[:,2])*5),y0+.025)))
bake('arm',armf,sock(.27),(-.2,-.55,-.2),(.2,.15,.25),.011)
def legf(p):
    d=cone(p,(0,.16,-.02),(0,-.02,0),.125,.105);d=su(d,ell(p,(0,-.085,.085),(.115,.072,.165)),.06)
    for i in(-1,1):d=sd(d,cone(p,(i*.038,-.05,.26),(i*.036,-.12,.24),.012,.012),.022)
    return np.maximum(d,-p[...,1]-.155)
bake('leg',legf,sock(-.02),(-.25,-.2,-.25),(.25,.35,.35),.011)
bake('nose',lambda p:su(su(ell(p,(-.026,.012,0),(.034,.026,.026)),ell(p,(.026,.012,0),(.034,.026,.026)),.02),ell(p,(0,-.016,.004),(.02,.022,.022)),.03),lambda v:np.tile(hx('d9737d'),(len(v),1)),(-.1,-.08,-.06),(.1,.08,.06),.005)
def proj(f,x,y):
    z=np.linspace(.9,.1,1601);P=np.stack([np.full_like(z,x),np.full_like(z,y),z],-1);V=f(P);i=np.argmax(V<0);return float(z[i])
def curve(f,pts,o=.003):return [[x,y,proj(f,x,y)+o] for x,y in pts]
u=np.linspace(0,1,15)
OUT['pep']={'nose':[0,-.085,proj(headf,0,-.085)+.008],'mouth':[curve(headf,[(s*(.125*t),-.185-.046*np.sin(t*np.pi*.86)+.030*t**3) for t in u]) for s in(-1,1)]+[curve(headf,[(0,-.115-.07*t) for t in u])],'open':[0,-.247,proj(headf,0,-.24)-.028]}
# ================= OLIVE
O1,O2,O3=hx('86b06a'),hx('4f7d50'),hx('ecdfae');OE=A([.165,.045,.285])
def oh(p):
    m=p.copy();m[...,0]=np.abs(m[...,0]);d=ell(p,(0,.02,0),(.375,.355,.34));d=su(d,ell(m,(.20,-.13,.12),(.19,.15,.19)),.12);d=su(d,ell(p,(0,-.10,.27),(.17,.12,.13)),.10);return sd(d,L(m-OE)-.132,.03)
def ohc(v):
    x,y,z=v.T;c=mix(np.tile(O1,(len(v),1)),O2,.75*ss(y,.12,.36));c=mix(c,O3,.7*ss(-y,.06,.2)*ss(z,.05,.25));sp=np.zeros(len(v))
    for q in((.14,.31,.13,.05),(-.10,.34,.05,.06),(.02,.29,.23,.03),(-.22,.26,.10,.035),(.26,.22,.0,.05)):sp=np.maximum(sp,ss(q[3]-L(v-A(q[:3])),-.02,.012))
    return mix(mix(c,O2*.7,.6*sp),hx('e39a78'),.4*ss(.09-L(np.stack([np.abs(x),y,z],-1)-A([.25,-.10,.24])),0,.07))
bake('ohead',oh,ohc,(-.55,-.45,-.5),(.55,.5,.55))
bake('obody',lambda p:su(ell(p,(0,.32,.03),(.25,.30,.21)),cone(p,(0,.5,0),(0,.72,.02),.13,.12),.1),lambda v:mix(np.tile(O1,(len(v),1)),O3,ss(-ell(v,(0,.33,.22),(.19,.27,.16)),-.03,.03)),(-.4,-.05,-.35),(.4,.95,.4))
SC=[(0,0)]+[(.21*np.cos(a),.21*np.sin(a)) for a in np.arange(6)*np.pi/3+.52]+[(.40*np.cos(a),.40*np.sin(a)) for a in np.arange(12)*np.pi/6]
def cell(p):
    d=np.stack([np.hypot(p[...,0]-a,p[...,1]-.36-b) for a,b in SC],-1);d.sort(-1);return d[...,1]-d[...,0]
def shell(p):
    d=ell(p,(0,.36,-.08),(.40,.42,.34));d=np.maximum(d,p[...,2]+.06);d=d+.016*(1-ss(cell(p),0,.05))*(p[...,2]<-.1);t=np.hypot(np.hypot(p[...,0]/.40,(p[...,1]-.36)/.42)*.41-.41,p[...,2]+.055)-.045;return su(d,t,.03)
bake('oshell',shell,lambda v:mix(mix(np.tile(hx('a8703f'),(len(v),1)),hx('d79a57'),ss(cell(v),.03,.15)),hx('64401f'),1-ss(cell(v),.0,.03)*(v[:,2]<-.09)-(v[:,2]>=-.09)*.65),(-.55,-.15,-.55),(.55,.9,.1),.013)
bake('oarm',lambda p:su(cone(p,(0,0,0),(0,-.20,.03),.07,.062),ell(p,(0,-.27,.045),(.075,.065,.085)),.04),lambda v:np.tile(O1,(len(v),1)),(-.16,-.4,-.16),(.16,.12,.2),.011)
bake('oleg',lambda p:np.maximum(su(cone(p,(0,.14,0),(0,-.03,0),.10,.10),ell(p,(0,-.085,.05),(.115,.065,.14)),.05),-p[...,1]-.145),lambda v:np.tile(O1,(len(v),1)),(-.2,-.2,-.2),(.2,.3,.25),.011)
OUT['ol']={'mouth':curve(oh,[(.10*(t*2-1),-.155-.030*(1-(t*2-1)**2)) for t in u]),'open':[0,-.185,proj(oh,0,-.185)-.03]}
# ================= ZUZU
Y1,Y2=hx('f0bf4d'),hx('d4932e');ZE=A([.135,.44,.215])
def zf(p):
    m=p.copy();m[...,0]=np.abs(m[...,0]);d=ell(p,(0,.25,0),(.265,.25,.25));d=su(d,ell(p,(0,.43,.01),(.235,.215,.22)),.12);d=su(d,ell(m,(.14,.36,.12),(.10,.08,.10)),.07);d=su(d,cone(p,(0,.16,-.18),(0,.24,-.42),.09,.03,.5),.08);return sd(d,L(m-ZE)-.098,.025)
bake('zbody',zf,lambda v:mix(mix(mix(np.tile(Y1,(len(v),1)),Y2,.7*ss(-v[:,2],-.02,.22)),hx('fdf0cd'),ss(-ell(v,(0,.20,.20),(.17,.19,.14)),-.04,.04)),hx('e58a5a'),.5*ss(.075-L(np.stack([np.abs(v[:,0]),v[:,1],v[:,2]],-1)-A([.185,.345,.175])),0,.05)),(-.4,-.05,-.55),(.4,.75,.4),.013)
bake('zwing',lambda p:su(su(ell(p,(0,-.12,0),(.045,.15,.10)),ell(p,(0,-.22,-.05),(.03,.08,.05)),.03),ell(p,(0,-.20,-.10),(.025,.06,.04)),.03),lambda v:mix(np.tile(Y1,(len(v),1)),Y2,ss(-v[:,1],.10,.24)),(-.1,-.35,-.2),(.1,.08,.15),.009)
bake('zcrest',lambda p:np.minimum.reduce([cone(p,(0,0,0),(a,.17-abs(a)*.5,b),.032,.012,.6) for a,b in((-.07,-.03),(0,-.01),(.07,-.04))]),lambda v:mix(np.tile(hx('3f6fae'),(len(v),1)),hx('8fc0e6'),ss(v[:,1],.05,.16)),(-.15,-.05,-.12),(.15,.22,.08),.008)
bake('zbeak',lambda p:cone(p,(0,0,0),(0,-.022,.095),.046,.012),lambda v:np.tile(hx('dd7a35'),(len(v),1)),(-.08,-.08,-.06),(.08,.08,.13),.006)
OUT['eyes']=dict(p=EY.tolist(),o=OE.tolist(),z=ZE.tolist())
open('geo.bin','wb').write(BIN);json.dump(OUT,open('geo.json','w'))
