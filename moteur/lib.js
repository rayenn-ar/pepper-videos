import * as T from './node_modules/three/build/three.module.js';
export {T};
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},lerp=(a,b,x)=>a+(b-a)*x;
let seed=7;export const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
export const uT={value:0};
export function tex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
export const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.75,...o});
const N3=`float h3(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){return n3(p)*.5+n3(p*2.1)*.27+n3(p*4.3)*.15+n3(p*9.)*.08;}\n`;
export function rough(m,sc=6,b=.35,moss=0){m.onBeforeCompile=s=>{s.vertexShader='varying vec3 vW;\n'+s.vertexShader.replace('#include <worldpos_vertex>','#include <worldpos_vertex>\nvW=(modelMatrix*vec4(transformed,1.)).xyz;');s.fragmentShader='varying vec3 vW;\n'+N3+s.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {vec3 wp=vW*${sc.toFixed(2)};float e0=fb(wp),ep=.045;vec3 gg=vec3(fb(wp+vec3(ep,0.,0.)),fb(wp+vec3(0.,ep,0.)),fb(wp+vec3(0.,0.,ep)))-e0;gg=(viewMatrix*vec4(gg/ep,0.)).xyz;normal=normalize(normal-(gg-dot(gg,normal)*normal)*${b.toFixed(3)});}`).replace('#include <color_fragment>',`#include <color_fragment>
 float g0=fb(vW*${(sc*.6).toFixed(2)}+7.);diffuseColor.rgb*=.74+.52*g0;${moss?'diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.055,.105,.035),smoothstep(.50,.72,fb(vW*2.3+3.))*'+moss.toFixed(2)+');':''}`)};m.customProgramCacheKey=()=>'r'+sc+b+moss;return m}
export function mesh(g,m,x=0,y=0,z=0,sh=true){const a=new T.Mesh(g,m);a.position.set(x,y,z);a.castShadow=a.receiveShadow=sh;return a}
const sph=new T.SphereGeometry(1,48,36);
// ---------- fur
const furMats={};
function furMat(col,tip,k,N,len,den,mask){
  const key=[col,tip,k,len,den,mask].join();if(furMats[key])return furMats[key];
  const m=new T.MeshStandardMaterial({color:col,roughness:.95});const L=k/N;
  m.onBeforeCompile=s=>{
    s.uniforms.uT=uT;s.uniforms.uTip={value:new T.Color(tip)};
    s.vertexShader='varying vec3 vO;uniform float uT;\n'+s.vertexShader.replace('#include <begin_vertex>',`vO=position*${den.toFixed(1)};vec3 transformed=position+normal*${(len*L).toFixed(4)}+vec3(sin(uT*2.+position.y*3.)*.010,-.022,.0)*${(L*L).toFixed(3)};`);
    s.fragmentShader=`varying vec3 vO;uniform vec3 uTip;float hh(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}\n`+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
      vec3 ci=floor(vO),cf=fract(vO)-.5;float hs=hh(ci);${k?`if(hs*1.05<${L.toFixed(3)}||length(cf)>.66*(1.-${(L*.75).toFixed(3)}))discard;`:''}
      vec3 oo=vO/${den.toFixed(1)};${(mask==='head'||mask==='face')&&k?'vec3 ee=vec3(abs(oo.x)-.25,oo.y-.06,(oo.z-.40)*.7);if(length(ee)<.235)discard;':''}float st=0.;${mask==='head'?'st=smoothstep(.55,.8,sin(oo.x*15.+1.57))*smoothstep(.42,.6,oo.y)*smoothstep(.34,.2,abs(oo.x));':mask==='tail'?'st=0.;':''}
      vec3 fc=mix(diffuseColor.rgb*.42,mix(diffuseColor.rgb,uTip,.55),${(.25+.75*L).toFixed(3)})*(.86+.28*hs);fc*=1.-.42*st;diffuseColor.rgb=fc;`);
  };m.customProgramCacheKey=()=>key;return furMats[key]=m}
export function fur(geo,col,tip,o={}){const {N=9,len=.075,den=78,mask=''}=o;const g=new T.Group();for(let k=0;k<=N;k++){const m=new T.Mesh(geo,furMat(col,tip,k,N,len,den,mask));m.castShadow=k===0;m.receiveShadow=true;g.add(m)}return g}
const ell=(a,b,c,x=0,y=0,z=0)=>{const g=sph.clone();g.scale(a,b,c);g.translate(x,y,z);g.computeVertexNormals();return g};
function eyeTex(iris,dark){return tex(512,512,(x,w)=>{x.fillStyle='#fbfaf6';x.fillRect(0,0,w,w);const g=x.createRadialGradient(256,266,30,256,256,150);g.addColorStop(0,'#9fdcff');g.addColorStop(.55,iris);g.addColorStop(1,dark);x.fillStyle=g;x.beginPath();x.arc(256,256,150,0,7);x.fill();x.strokeStyle='rgba(255,255,255,.18)';for(let i=0;i<60;i++){x.beginPath();x.moveTo(256+70*Math.cos(i*.105),256+70*Math.sin(i*.105));x.lineTo(256+140*Math.cos(i*.105),256+140*Math.sin(i*.105));x.stroke()}x.fillStyle='#0d0b14';x.beginPath();x.arc(256,256,88,0,7);x.fill();})}
export function knit(c1,c2){return tex(256,256,(x,w)=>{x.fillStyle=c2;x.fillRect(0,0,w,w);x.lineCap='round';x.lineWidth=13;for(let i=0;i<8;i++)for(let j=-1;j<9;j++){x.strokeStyle=j%2?c1:c1;const X=i*32+16,Y=j*32;x.beginPath();x.moveTo(X-11,Y);x.lineTo(X,Y+20);x.stroke();x.beginPath();x.moveTo(X+11,Y);x.lineTo(X,Y+20);x.stroke()}})}
export const woolT=knit('#e2404c','#8f1a26');woolT.wrapS=woolT.wrapT=T.RepeatWrapping;
export function makePepper(col='#98a2b8',tip='#dde3ee',pale='#f1f2f6'){
  const R=new T.Group(),body=new T.Group(),head=new T.Group();R.add(body);
  const pts=[[0,.02],[.34,.03],[.47,.14],[.5,.32],[.44,.55],[.34,.76],[.27,.9],[0,.95]].map(p=>new T.Vector2(...p));
  const bg=new T.LatheGeometry(new T.SplineCurve(pts).getPoints(36),48);bg.computeVertexNormals();
  body.add(fur(bg,col,tip,{len:.07}));const belly=fur(ell(.32,.36,.2,0,.42,.29),pale,'#ffffff',{len:.06,N:7});body.add(belly);
  head.position.y=1.22;body.add(head);
  head.add(fur(ell(.62,.53,.52),col,tip,{len:.08,mask:'head',N:10}));
  head.add(fur(ell(.27,.19,.2,0,-.17,.4),pale,'#ffffff',{len:.045,N:7,den:84,mask:'face'}));
  for(const d of[-1,1])head.add(fur(ell(.15,.13,.12,d*.42,-.17,.27),col,tip,{len:.07,N:7,mask:'face'}));
  const nose=mesh(ell(.062,.046,.05),new T.MeshStandardMaterial({color:'#ef7f8c',roughness:.25}),0,-.09,.6);head.add(nose);
  const mm=new T.MeshStandardMaterial({color:'#4b2f3c',roughness:.8});const mg=new T.Group();mg.position.set(0,-.155,.645);head.add(mg);
  for(const d of[-1,1]){const t=mesh(new T.TorusGeometry(.05,.011,8,20,Math.PI),mm,d*.05,0,0,false);t.rotation.z=Math.PI;t.rotation.y=d*.3;mg.add(t)}
  const mo=mesh(ell(.075,.08,.05),new T.MeshStandardMaterial({color:'#6d2434',roughness:.6}),0,-.235,.615,false);head.add(mo);const tg=mesh(ell(.045,.035,.03),new T.MeshStandardMaterial({color:'#f28a97'}),0,-.265,.645,false);head.add(tg);
  const et=eyeTex('#2f7fd0','#143763'),eyes=[],lids=[];
  for(const d of[-1,1]){const e=new T.Group();e.position.set(d*.24,.06,.395);e.rotation.y=d*.2;head.add(e);
    const g=new T.SphereGeometry(.18,40,32);const uv=g.attributes.uv,p=g.attributes.position;for(let i=0;i<p.count;i++){uv.setXY(i,.5+p.getX(i)*2.35,.5+p.getY(i)*2.35)}
    const b=new T.Mesh(g,new T.MeshPhysicalMaterial({map:et,roughness:.12,clearcoat:1,clearcoatRoughness:.05,emissive:'#ffffff',emissiveMap:et,emissiveIntensity:.10}));b.scale.set(1,1.1,.8);e.add(b);
    const hl=new T.MeshBasicMaterial({color:'#ffffff'});const h1=mesh(ell(.04,.045,.012),hl,-.055,.08,.142,false),h2=mesh(ell(.018,.02,.01),hl,.06,-.065,.142,false);e.add(h1,h2);
    const rim=mesh(new T.TorusGeometry(.18,.016,10,44),new T.MeshStandardMaterial({color:'#2b2936',roughness:.6}),0,0,.035,false);rim.scale.y=1.1;e.add(rim);
    const lg=new T.SphereGeometry(.196,36,20,0,Math.PI*2,0,Math.PI/2);const lid=mesh(lg,mat('#8993aa',{side:T.DoubleSide,roughness:.95}),0,0,0,false);lid.scale.set(1,1.1,.86);e.add(lid);
    eyes.push(b);lids.push(lid);e.userData={h1,h2}}
  const brows=[];for(const d of[-1,1]){const b=mesh(new T.CapsuleGeometry(.018,.12,6,12),mat('#5d667b'),d*.24,.325,.43,false);b.rotation.z=Math.PI/2;head.add(b);brows.push(b)}
  const ear=(w,h)=>{const g=new T.ConeGeometry(w,h,32,8);const p=g.attributes.position;for(let i=0;i<p.count;i++){const y=(p.getY(i)/h+.5),k=1+.5*Math.sin(y*Math.PI);p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*.42*k)}g.computeVertexNormals();return g};
  const pink=mat('#e99aa3',{roughness:.9});
  const eL=new T.Group();eL.position.set(-.36,.42,.02);eL.rotation.z=.34;eL.add(fur(ear(.18,.42).translate(0,.13,0),col,tip,{len:.05,N:6}));const il=mesh(ear(.12,.3).translate(0,.1,.065),pink);eL.add(il);head.add(eL);
  const eR=new T.Group();eR.position.set(.36,.42,.02);eR.rotation.z=-.34;eR.add(fur(ell(.19,.15,.09,0,.05,0),col,tip,{len:.05,N:6}));const fl=new T.Group();fl.position.set(.02,.16,.03);fl.rotation.set(2.25,0,-.12);fl.add(fur(ear(.17,.34).translate(0,.13,0),col,tip,{len:.05,N:6}));eR.add(fl);head.add(eR);
  // scarf
  const wt=woolT.clone();wt.repeat.set(10,2);wt.needsUpdate=true;const wm=new T.MeshStandardMaterial({map:wt,roughness:.95,bumpMap:wt,bumpScale:2});
  const sc=mesh(new T.TorusGeometry(.33,.125,20,60),wm,0,.86,.02);sc.rotation.x=Math.PI/2-.1;sc.scale.set(1.06,1,1.05);body.add(sc);
  const kn=mesh(ell(.12,.12,.1),wm,.2,.8,.33);body.add(kn);
  const wt2=woolT.clone();wt2.repeat.set(1.5,4);wt2.needsUpdate=true;const sg=new T.BoxGeometry(.21,.6,.05,6,24,1);const base=sg.attributes.position.array.slice();const tail=mesh(sg,new T.MeshStandardMaterial({map:wt2,roughness:.95,bumpMap:wt2,bumpScale:2}),.24,.74,.38);body.add(tail);
  // limbs
  const arms=[],legs=[];
  for(const d of[-1,1]){const a=new T.Group();a.position.set(d*.33,.72,.08);const g=new T.CapsuleGeometry(.095,.3,10,24).translate(0,-.2,0);a.add(fur(g,col,tip,{len:.055,N:6}));a.add(fur(ell(.115,.105,.12,0,-.4,.02),pale,'#ffffff',{len:.05,N:6}));body.add(a);arms.push(a);
    const l=new T.Group();l.position.set(d*.2,.16,.08);l.add(fur(ell(.17,.11,.25,0,-.06,.1),pale,'#ffffff',{len:.05,N:6}));R.add(l);legs.push(l)}
  const tl=new T.Group();body.add(tl);const tb=[];for(let i=0;i<11;i++){const s=i>8?1.05:1;const b=fur(ell(.085*s,.085*s,.085*s),i>7?pale:col,i>7?'#fff':tip,{len:.05,N:4});tl.add(b);tb.push(b)}
  const wh=[];const wm2=new T.MeshBasicMaterial({color:'#e8ebf2'});for(const d of[-1,1])for(let i=-1;i<2;i++){const w=mesh(new T.CylinderGeometry(.0035,.0015,.34,5).translate(0,.17,0),wm2,d*.23,-.17+i*.03,.5,false);w.rotation.set(-.35,0,-d*(1.5-i*.16));head.add(w)}
  R.pose=(p,t)=>{const q={look:[0,0],blink:0,mouth:0,hx:0,hy:0,hz:0,aL:[0,0,.18],aR:[0,0,-.18],walk:0,wa:0,wind:.4,brow:0,sq:0,wide:0,...p};
    const w=q.walk,A=q.wa;R.scale.setScalar(R.userData.s||1);
    body.position.y=A*Math.abs(Math.sin(w))*.07;body.rotation.z=A*Math.sin(w)*.06;body.rotation.x=A*.08;body.scale.set(1+q.sq*.5,1-q.sq,1+q.sq*.5);
    legs.forEach((l,i)=>{const s=Math.sin(w+i*Math.PI);l.position.z=.08+A*s*.2;l.position.y=.16+A*Math.max(0,Math.cos(w+i*Math.PI))*.12;l.rotation.x=-A*Math.cos(w+i*Math.PI)*.3});
    [q.aL,q.aR].forEach((a,i)=>{const s=A*Math.sin(w+(1-i)*Math.PI)*.6;arms[i].rotation.set(a[0]+s,a[1],a[2],'ZXY');arms[i].rotation.z=(i?1:-1)*Math.abs(a[2])*Math.sign(a[2])*(i?-1:1)});
    head.rotation.set(q.hx+.015*Math.sin(t*1.7),q.hy,q.hz+.02*Math.sin(t*1.1));
    eyes.forEach((e,i)=>{e.rotation.set(-q.look[1]*.42,q.look[0]*.42,0);const s=1+q.wide*.13;e.parent.scale.set(s,s,1)});
    lids.forEach(l=>{l.rotation.x=lerp(-.95,1.28,q.blink)});
    brows.forEach((b,i)=>{b.position.y=.325+q.brow*.07+q.wide*.05;b.rotation.z=Math.PI/2+(i?-1:1)*(.28*q.brow)});
    const o=q.mouth;mo.visible=tg.visible=o>.08;mo.scale.set(.75+o*.35,.4+o*.8,1);tg.scale.set(1,o,1);
    eL.rotation.x=.06*Math.sin(t*2.3)+q.wide*.05;fl.rotation.x=2.25-q.wide*.35+.05*Math.sin(t*2);
    const P=sg.attributes.position;for(let i=0;i<P.count;i++){const x=base[i*3],y=base[i*3+1]-.28,z=base[i*3+2],u=-y/.6;const a=q.wind*(.75+.3*Math.sin(t*4-u*4));P.setXYZ(i,x+Math.sin(a*1.1)*u*.42,y*(Math.cos(a*.9)),z+u*u*.05+Math.sin(t*5-u*6)*.05*u*q.wind+u*.05)}P.needsUpdate=true;sg.computeVertexNormals();
    tb.forEach((b,i)=>{const u=i/10;b.position.set(Math.sin(t*2-u*2)*.28*u,.2+u*.75*Math.sin(u*1.7),-.42-.42*Math.sin(u*2.4))});}
  R.head=head;R.arms=arms;R.body=body;return R}
// ---------- world
export const hgt=(x,z)=>{const r=Math.hypot(x,z);return -.05*Math.pow(Math.max(0,r-9),1.35)+.10*Math.sin(x*.55+1)*Math.cos(z*.5)*cl((r-4)/4)};
export function world(S){
  const W={};S.fog=new T.FogExp2('#16264a',.006);
  const sky=new T.Mesh(new T.SphereGeometry(180,40,30),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{uT},vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform float uT;
   float h(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
   float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
   void main(){vec3 v=normalize(d);float y=v.y;vec3 c=mix(vec3(.055,.12,.27),vec3(.010,.022,.085),smoothstep(-.05,.65,y));c+=vec3(.10,.10,.17)*exp(-abs(y)*7.);
   vec3 m=normalize(vec3(.34,.42,-.84));float a=acos(clamp(dot(v,m),-1.,1.));
   vec3 s=v*150.;vec3 si=floor(s);float hs=h(si);float st=step(.9965,hs)*smoothstep(.5,.1,length(fract(s)-.5));c+=st*(.6+.5*sin(uT*3.+hs*900.))*vec3(.9,.95,1.1)*smoothstep(0.,.15,y);
   float cl=n(v*vec3(3.,9.,3.)+vec3(uT*.02,0,0))*.6+n(v*vec3(7.,20.,7.)+vec3(uT*.03,0,0))*.4;cl=smoothstep(.5,.85,cl)*smoothstep(.0,.2,y);
   c+=vec3(.55,.62,.8)*exp(-a*7.)*.55;float md=smoothstep(.088,.085,a);c=mix(c,vec3(1.9,1.8,1.5)*(.62+.45*n(v*30.)*n(v*12.+4.)*2.),md);
   c=mix(c,vec3(.13,.17,.29)+vec3(.35,.38,.45)*exp(-a*5.),cl*.7);gl_FragColor=vec4(c,1.);
   }`}));S.add(sky);
  const sea=new T.Mesh(new T.PlaneGeometry(400,400,1,1).rotateX(-Math.PI/2),new T.ShaderMaterial({uniforms:{uT},vertexShader:'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:`varying vec3 w;uniform float uT;
   void main(){vec2 p=w.xz;float dd=length(cameraPosition-w);float k=exp(-dd*.012);vec3 n=normalize(vec3(k*(.16*sin(p.x*.9+uT*1.1)+.13*sin(p.y*1.7-uT*1.4+p.x*.4)+.08*sin(p.x*3.1+p.y*2.+uT*2.)),1.,k*(.16*cos(p.y*1.1+uT)+.13*cos(p.x*1.3+p.y*.6-uT*1.2)+.08*sin(p.y*3.7-uT*2.3))));
   vec3 v=normalize(cameraPosition-w),m=normalize(vec3(.34,.42,-.84));vec3 hv=normalize(v+m);float sp=pow(max(dot(n,hv),0.),160.);float fr=pow(1.-max(dot(n,v),0.),4.);
   vec3 c=mix(vec3(.012,.04,.095),vec3(.09,.15,.27),fr)+vec3(1.,.95,.8)*sp*1.6;c=mix(c,vec3(.085,.14,.28),1.-exp(-dd*.010));gl_FragColor=vec4(c,1.);
   }`}));sea.position.y=-4.6;S.add(sea);
  const gg=new T.PlaneGeometry(90,90,150,150).rotateX(-Math.PI/2);const p=gg.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hgt(p.getX(i),p.getZ(i))-.02);gg.computeVertexNormals();
  const gt=tex(512,512,(x,w)=>{x.fillStyle='#3d6b45';x.fillRect(0,0,w,w);for(let i=0;i<5000;i++){x.fillStyle=['#2f5a3a','#4c7f50','#35613c','#5a8f58'][i%4];x.globalAlpha=.5;x.beginPath();x.ellipse(rnd()*w,rnd()*w,2+rnd()*3,5+rnd()*7,rnd()*3,0,7);x.fill()}});gt.wrapS=gt.wrapT=T.RepeatWrapping;gt.repeat.set(44,44);
  S.add(mesh(gg,rough(mat('#ffffff',{map:gt,roughness:1}),3,.6)));
  // grass
  const bl=new T.BufferGeometry();bl.setAttribute('position',new T.Float32BufferAttribute([-.022,0,0,.022,0,0,-.021,.11,.012,.021,.11,.012,-.014,.21,.045,.014,.21,.045,0,.31,.11],3));bl.setIndex([0,1,2,1,3,2,2,3,4,3,5,4,4,5,6]);bl.setAttribute('normal',new T.Float32BufferAttribute([-.5,.8,.2,.5,.8,.2,-.5,.8,.2,.5,.8,.2,-.4,.9,.2,.4,.9,.2,0,1,.2],3));
  const gm=new T.MeshStandardMaterial({color:'#ffffff',side:T.DoubleSide,roughness:.9});gm.onBeforeCompile=s=>{s.uniforms.uT=uT;s.vertexShader='uniform float uT;varying float vH;\n'+s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position;vH=position.y/.31;vec4 ip=instanceMatrix*vec4(0,0,0,1);transformed.x+=vH*vH*(.10*sin(uT*2.2+ip.x*.6+ip.z*.4)+.05*sin(uT*4.+ip.x*2.));');s.fragmentShader='varying float vH;\n'+s.fragmentShader.replace('#include <normal_fragment_begin>',T.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0','1.0')).replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb=mix(diffuseColor.rgb*.42,mix(diffuseColor.rgb*1.15,vec3(.16,.30,.14),.30),smoothstep(0.,1.,vH));')};
  const N=105000,im=new T.InstancedMesh(bl,gm,N),M=new T.Matrix4(),Q=new T.Quaternion(),E=new T.Euler(),C=new T.Color();
  for(let i=0;i<N;i++){let x,z,r;do{const a=rnd()*6.283;r=2.6+Math.pow(rnd(),.66)*24;x=r*Math.cos(a);z=r*Math.sin(a)}while(r<2.7||(z>0&&Math.abs(x-.5*Math.sin(z*.35))<.95+.2*Math.sin(z*3)+(z>10?.12:0)));
    E.set((rnd()-.5)*.5,rnd()*6.28,(rnd()-.5)*.5);const s=.55+rnd()*.85+.25*Math.sin(x*1.3)*Math.sin(z*1.1);M.compose(new T.Vector3(x,hgt(x,z)-.02,z),Q.setFromEuler(E),new T.Vector3(1.1,s,1));im.setMatrixAt(i,M);im.setColorAt(i,C.setHSL(.36+.05*Math.sin(x*.4)*Math.cos(z*.3)+rnd()*.03,.30+rnd()*.08,.26+.05*Math.sin(x*.7+z*.5)+rnd()*.06))}
  im.receiveShadow=true;im.frustumCulled=false;S.add(im);
  // path stones + rocks + flowers
  const rock=new T.SphereGeometry(1,44,30);const rp=rock.attributes.position;for(let i=0;i<rp.count;i++){const v=new T.Vector3().fromBufferAttribute(rp,i);const k=1+.07*Math.sin(v.x*3+v.y*2)+.06*Math.sin(v.z*4+v.y*3)+.012*Math.sin(v.x*19+v.z*13)*Math.sin(v.y*17);rp.setXYZ(i,v.x*k,v.y*k,v.z*k)}rock.computeVertexNormals();
  for(let i=0;i<46;i++){const z=2.7+i*.42+rnd()*.15,x=.5*Math.sin(z*.35)+(rnd()-.5)*.85;const s=(.15+rnd()*.13)*(z>12?.75:1);const m=mesh(rock,rough(mat(new T.Color().setHSL(.09+.5*(rnd()>.5),.07,.30+rnd()*.10),{roughness:.85}),5,.30,.45),x,hgt(x,z)-.03,z);m.scale.set(s*1.3,s*.32,s);m.rotation.y=rnd()*6;S.add(m)}
  for(let i=0;i<26;i++){const a=rnd()*6.28,r=3.3+rnd()*17,x=r*Math.cos(a),z=r*Math.sin(a);if(z>0&&Math.abs(x)<2)continue;const s=.2+rnd()*.6;const m=mesh(rock,rough(mat(new T.Color().setHSL(.6,.06,.34+rnd()*.10)),3,.40,.8),x,hgt(x,z)+s*.1,z);m.scale.set(s*1.2,s*.8,s);m.rotation.set(rnd(),rnd()*6,0);S.add(m)}
  {const pg=new T.CircleGeometry(.05,5).rotateX(-1.2).translate(0,.30,.03),fm=new T.MeshStandardMaterial({color:'#fff',side:T.DoubleSide,emissive:'#8fa6ff',emissiveIntensity:.12});const f=new T.InstancedMesh(pg,fm,900),cc=['#f4f1ff','#ffd9e6','#cfd8ff','#ffeeb8'];for(let i=0;i<900;i++){let x,z;do{const a=rnd()*6.283,q=3+Math.pow(rnd(),.7)*20;x=q*Math.cos(a);z=q*Math.sin(a)}while(z>0&&Math.abs(x-.5*Math.sin(z*.35))<1.15);const s=.6+rnd()*.8;M.compose(new T.Vector3(x,hgt(x,z),z),Q.setFromEuler(E.set(0,rnd()*6,0)),new T.Vector3(s,.75+rnd()*.5,s));f.setMatrixAt(i,M);f.setColorAt(i,C.set(cc[i%4]))}f.frustumCulled=false;S.add(f)}
  {const im2=new T.MeshBasicMaterial({color:'#132447'}),im3=new T.MeshBasicMaterial({color:'#1b3160'}),lw=new T.MeshBasicMaterial({color:new T.Color('#ffbf6a').multiplyScalar(2.2)});for(const [x,z,w0,h0,mm] of[[-34,96,30,9,im3],[18,104,38,12,im3],[-8,84,24,6.5,im2],[46,82,26,8,im2],[-60,80,30,8,im2]]){const g=new T.SphereGeometry(1,40,18);const p2=g.attributes.position;for(let i=0;i<p2.count;i++){const X=p2.getX(i),Z=p2.getZ(i);p2.setY(i,p2.getY(i)*(1+.22*Math.sin(X*9+x)+.12*Math.sin(X*19+Z*8)))}const o=mesh(g,mm,x,-5,z,false);o.scale.set(w0,h0,9);S.add(o)}
   for(let i=0;i<16;i++)S.add(mesh(new T.SphereGeometry(.16+rnd()*.10,8,6),lw,-20+rnd()*24,-3.6+rnd()*2.8,74+rnd()*2,false));
   const wm=rough(mat('#6d4f3a',{roughness:.85}),8,.4);for(const sd of[-1,1])for(let i=0;i<9;i++){const z=6.6+i*1.45,x=.5*Math.sin(z*.35)+sd*(1.95+.12*Math.sin(i*2));const y=hgt(x,z);const q=mesh(new T.BoxGeometry(.11,.78,.11),wm,x,y+.33,z);q.rotation.set((rnd()-.5)*.14,rnd(),(rnd()-.5)*.16);S.add(q);if(i<8&&!(sd>0&&i==4)){const z2=z+1.45,x2=.5*Math.sin(z2*.35)+sd*(1.95+.12*Math.sin((i+1)*2)),y2=hgt(x2,z2);for(const hh of[.28,.52]){const l=Math.hypot(x2-x,z2-z,y2-y),b=mesh(new T.BoxGeometry(.045,.075,l+.1),wm,(x+x2)/2,(y+y2)/2+hh+(rnd()-.5)*.04,(z+z2)/2);b.lookAt(x2,y2+hh,z2);S.add(b)}}}
   const im4=mat('#23262f',{metalness:.6,roughness:.4});for(const [x,z] of[[-1.75,5.2],[2.35,13.4]]){const y=hgt(x,z);S.add(mesh(new T.CylinderGeometry(.035,.05,1.5,10),im4,x,y+.75,z),mesh(new T.CylinderGeometry(.13,.10,.05,8),im4,x,y+1.5,z),mesh(new T.ConeGeometry(.17,.14,8),im4,x,y+1.85,z));S.add(mesh(new T.CylinderGeometry(.095,.08,.26,12),new T.MeshBasicMaterial({color:new T.Color('#ffb256').multiplyScalar(3.4)}),x,y+1.65,z,false));const l=new T.PointLight('#ffab55',2.6,6.5,1.7);l.position.set(x,y+1.65,z);S.add(l)}}
  // lighthouse
  const L=new T.Group();S.add(L);W.house=L;
  const st=tex(1024,1024,(x,w)=>{const cs=['#f2ede2','#b93a3c'];for(let i=0;i<6;i++){x.fillStyle=cs[i%2];x.fillRect(0,i*w/6,w,w/6)}x.globalAlpha=.10;for(let i=0;i<34;i++)for(let j=0;j<18;j++){x.strokeStyle='#201820';x.lineWidth=3;x.strokeRect((j+(i%2)*.5)*w/18,i*w/34,w/18,w/34)}x.globalAlpha=.07;for(let i=0;i<260;i++){x.fillStyle=i%2?'#2a2320':'#fff';x.beginPath();x.ellipse(rnd()*w,rnd()*w,4+rnd()*20,20+rnd()*90,0,0,7);x.fill()}});
  L.add(mesh(new T.CylinderGeometry(1.35,2.15,11,64,1,true).translate(0,5.5,0),rough(mat('#fff',{map:st,roughness:.8,bumpMap:st,bumpScale:3}),4,.16)));
  L.add(mesh(new T.CylinderGeometry(2.4,2.6,.5,48),rough(mat('#767c88'),5,.28,.6),0,.05,0));
  L.add(mesh(new T.CylinderGeometry(1.95,1.5,.35,48),mat('#d9d4c8'),0,11.1,0));
  const iron=mat('#2b2f3c',{metalness:.5,roughness:.45});
  const rl=mesh(new T.TorusGeometry(1.85,.045,8,60),iron,0,12.05,0);rl.rotation.x=Math.PI/2;L.add(rl);const rl2=rl.clone();rl2.position.y=11.7;L.add(rl2);
  for(let i=0;i<20;i++){const a=i*Math.PI/10;L.add(mesh(new T.CylinderGeometry(.03,.03,.85,6),iron,1.85*Math.cos(a),11.65,1.85*Math.sin(a)))}
  for(let i=0;i<8;i++){const a=i*Math.PI/4+.39;L.add(mesh(new T.CylinderGeometry(.05,.05,1.9,8),iron,1.08*Math.cos(a),12.2,1.08*Math.sin(a)))}
  W.glass=mesh(new T.CylinderGeometry(1.05,1.05,1.85,40,1,true),new T.MeshStandardMaterial({color:'#9fc6e8',transparent:true,opacity:.22,roughness:.05,emissive:'#ffd98a',emissiveIntensity:0,side:T.DoubleSide}),0,12.2,0,false);L.add(W.glass);
  W.bulb=mesh(new T.SphereGeometry(.42,24,20),new T.MeshBasicMaterial({color:'#33302a'}),0,12.2,0,false);L.add(W.bulb);
  L.add(mesh(new T.ConeGeometry(1.5,1.3,48),mat('#8f2b30',{roughness:.5}),0,13.8,0));L.add(mesh(new T.SphereGeometry(.16,16,12),iron,0,14.5,0));
  const wm=mat('#2a3350',{roughness:.2,emissive:'#ffc46b',emissiveIntensity:0});W.win=wm;for(const [y,a] of[[5,.35],[8,-.3]]){const r=lerp(2.15,1.35,y/11);const g=new T.Group();g.position.set(Math.sin(a)*r,y,Math.cos(a)*r);g.rotation.y=a;const f=mesh(new T.BoxGeometry(.62,.95,.16),mat('#ece6d8'));g.add(f,mesh(new T.BoxGeometry(.44,.75,.2),wm),mesh(new T.BoxGeometry(.05,.75,.23),mat('#ece6d8')),mesh(new T.BoxGeometry(.44,.05,.23),mat('#ece6d8')));L.add(g)}
  // doorway (built proud of the wall)
  const D=new T.Group();D.position.set(0,.28,1.75);L.add(D);W.door=D;
  const wd=tex(512,1024,(x,w,h)=>{x.fillStyle='#5b3a26';x.fillRect(0,0,w,h);for(let i=0;i<6;i++){x.fillStyle=['#6b4630','#5f3d29','#74503a'][i%3];x.fillRect(i*w/6+3,0,w/6-6,h);x.strokeStyle='rgba(30,15,8,.35)';for(let j=0;j<9;j++){x.beginPath();const X=i*w/6+8+j*8;x.moveTo(X,0);x.bezierCurveTo(X+7,h*.3,X-7,h*.7,X+3,h);x.stroke()}}});
  const arch=(w,h)=>{const s=new T.Shape();s.moveTo(-w,0);s.lineTo(-w,h);s.absarc(0,h,w,Math.PI,0,true);s.lineTo(w,0);s.closePath();return s};
  const fr=arch(1.02,1.75);const ho=arch(.8,1.75);fr.holes.push(ho);D.add(mesh(new T.ExtrudeGeometry(fr,{depth:.75,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:3,curveSegments:30}),rough(mat('#a9a69f',{roughness:.9}),6,.28)));
  W.inside=mesh(new T.ShapeGeometry(arch(.8,1.75),30),new T.ShaderMaterial({vertexShader:'varying vec2 q;void main(){q=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 q;void main(){float d=length((q-vec2(0.,1.25))*vec2(1.,.75));vec3 c=mix(vec3(1.5,1.15,.62),vec3(.75,.27,.06),smoothstep(.0,1.15,d));gl_FragColor=vec4(c,1.);}'}),0,0,.42,false);D.add(W.inside);
  const dg=new T.ExtrudeGeometry(arch(.79,1.74),{depth:.1,bevelEnabled:true,bevelSize:.01,bevelThickness:.015,curveSegments:30});const uv=dg.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,(uv.getX(i)+.8)/1.6,uv.getY(i)/2.6);dg.translate(.79,0,0);
  W.leaf=new T.Group();W.leaf.position.set(-.79,.045,.62);W.leaf.add(mesh(dg,rough(mat('#fff',{map:wd,roughness:.6}),5,.10)));for(const y of[.45,1.75])W.leaf.add(mesh(new T.BoxGeometry(1.05,.1,.05),iron,.55,y,.13));const kn=mesh(new T.TorusGeometry(.1,.022,10,24),new T.MeshStandardMaterial({color:'#c79a48',metalness:.8,roughness:.3}),1.36,1.05,.16);W.leaf.add(kn);D.add(W.leaf);
  D.add(mesh(new T.BoxGeometry(2.5,.2,1.0),rough(mat('#8d9099'),6,.28,.35),0,-.12,.95));D.add(mesh(new T.BoxGeometry(2.9,.2,1.0),rough(mat('#7f838d'),6,.28,.5),0,-.28,1.35));
  W.doorGlow=new T.PointLight('#ffb65c',0,9,1.6);W.doorGlow.position.set(0,.9,1.35);D.add(W.doorGlow);
  // lights
  S.add(W.hemi=new T.HemisphereLight('#8d9cc8','#2a3a30',.32));
  const mo=W.moon=new T.DirectionalLight('#cbd7f7',1.7);mo.position.set(9,13,-6);mo.castShadow=true;mo.shadow.mapSize.set(2048,2048);Object.assign(mo.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:50});mo.shadow.bias=-.0006;mo.shadow.normalBias=.03;S.add(mo,mo.target);
  W.key=new T.DirectionalLight('#c3cdec',.7);W.key.position.set(-4,5,9);S.add(W.key,W.key.target);
  const sp=W.spot=new T.SpotLight('#ffe0a0',0,60,.13,.6,0);sp.position.set(0,12.2,0);sp.castShadow=true;sp.shadow.mapSize.set(1024,1024);sp.shadow.camera.near=3;sp.shadow.bias=-.0008;S.add(sp,sp.target);
  // volumetric beam
  const bg=new T.CylinderGeometry(.35,1,1,48,1,true).translate(0,-.5,0).rotateX(-Math.PI/2);
  W.beam=new T.Mesh(bg,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,uniforms:{I:{value:0},uT},vertexShader:'varying vec3 vN,vV;varying float vL;void main(){vL=clamp(position.z,0.,1.);vec4 p=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 vN,vV;varying float vL;uniform float I;void main(){float e=pow(abs(dot(normalize(vN),normalize(vV))),1.6);float a=I*e*mix(.55,.10,pow(vL,.6))*smoothstep(1.,.75,vL);gl_FragColor=vec4(vec3(1.,.86,.55)*a,a);}'}));W.beam.position.set(0,12.2,0);W.beam.frustumCulled=false;S.add(W.beam);
  W.lamp=(I,to)=>{const o=I>0;W.bulb.material.color.set(o?'#fff2c8':'#33302a').multiplyScalar(o?1+I:1);W.glass.material.emissiveIntensity=I*1.3;W.spot.intensity=I*1.7;W.spot.target.position.copy(to);W.beam.material.uniforms.I.value=I*2.0;W.beam.visible=o;const d=to.distanceTo(W.beam.position);W.beam.lookAt(to);W.beam.scale.set(d*.12,d*.12,d*1.02)};
  // fireflies
  const fg=new T.BufferGeometry(),fp=[];for(let i=0;i<70;i++){fp.push((rnd()-.5)*18,.3+rnd()*2.6,3+rnd()*17)}fg.setAttribute('position',new T.Float32BufferAttribute(fp,3));
  S.add(W.fire=new T.Points(fg,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{uT},vertexShader:'uniform float uT;varying float a;void main(){vec3 p=position;float k=position.x*7.;p.x+=sin(uT*.7+k)*.5;p.y+=sin(uT*.9+k*2.)*.25;a=.5+.5*sin(uT*2.+k*3.);vec4 q=modelViewMatrix*vec4(p,1.);gl_PointSize=90./-q.z;gl_Position=projectionMatrix*q;}',fragmentShader:'varying float a;void main(){float d=length(gl_PointCoord-.5);float g=smoothstep(.5,.0,d);gl_FragColor=vec4(vec3(1.,.85,.35)*g*g*a,g*a);}'})));W.fire.frustumCulled=false;
  return W}
