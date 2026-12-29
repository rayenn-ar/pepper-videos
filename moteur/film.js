import {T,uT} from './lib.js';
const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
export function film(r,S,cam,W,H,ss=1.25){
  const w=Math.round(W*ss),h=Math.round(H*ss);r.setPixelRatio(1);r.setSize(W,H);
  const rt=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:4,depthTexture:new T.DepthTexture(w,h,T.FloatType)});
  const mk=(a,b)=>new T.WebGLRenderTarget(a,b,{type:T.HalfFloatType});const A=mk(w,h),q=[4,8,16,32].map(k=>[mk(W/k|0,H/k|0),mk(W/k|0,H/k|0)]);
  const sc=new T.Scene(),oc=new T.OrthographicCamera(-1,1,1,-1,0,1),quad=new T.Mesh(new T.PlaneGeometry(2,2));quad.frustumCulled=false;sc.add(quad);
  const M=(fs,u)=>new T.ShaderMaterial({vertexShader:V,fragmentShader:'varying vec2 v;\n'+fs,uniforms:u,depthTest:false,depthWrite:false,toneMapped:false});
  const U={C:{value:rt.texture},D:{value:rt.depthTexture},iP:{value:new T.Matrix4()},P:{value:new T.Matrix4()},cw:{value:new T.Matrix4()},px:{value:new T.Vector2(1/w,1/h)},foc:{value:5},ap:{value:1},fogc:{value:new T.Color('#26406f')},fogd:{value:.02},fy:{value:0},ao:{value:1},uT};
  const lens=M(`uniform sampler2D C,D;uniform mat4 iP,P,cw;uniform vec2 px;uniform float foc,ap,fogd,fy,ao,uT;uniform vec3 fogc;
   vec3 pos(vec2 u){vec4 p=iP*vec4(vec3(u,texture2D(D,u).r)*2.-1.,1.);return p.xyz/p.w;}
   float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
   float coc(float z){return clamp(ap*abs(z-foc)/z*(z<foc?.8:1.),0.,1.);}
   float occ(vec2 u,vec3 p){vec3 a=pos(u+vec2(px.x*1.5,0.))-p,a2=p-pos(u-vec2(px.x*1.5,0.)),b=pos(u+vec2(0.,px.y*1.5))-p,b2=p-pos(u-vec2(0.,px.y*1.5));a=abs(a.z)<abs(a2.z)?a:a2;b=abs(b.z)<abs(b2.z)?b:b2;vec3 n=normalize(cross(a,b));float R=.42,s=0.,g=ign(gl_FragCoord.xy)*6.283;
     for(int i=0;i<9;i++){float k=(float(i)+.5)/9.,t=g+float(i)*2.4;float rr=R*k*P[1][1]*.5/max(.4,-p.z);vec3 d=pos(u+vec2(cos(t)*px.x/px.y,sin(t))*rr)-p;float l=length(d);s+=max(0.,dot(n,d/(l+1e-4))-.14)*smoothstep(R*1.6,R*.3,l);}
     return clamp(1.-s/9.*2.1,0.,1.);}
   vec3 fogm(vec3 c,vec3 p){vec3 wp=(cw*vec4(p,1.)).xyz;float d=length(p);float hh=exp(-max(0.,wp.y-fy)*.55);float f=1.-exp(-d*fogd*hh*(.8+.35*sin(wp.x*.35+uT*.25)*sin(wp.z*.3-uT*.18)));return mix(c,fogc,d>150.?0.:f);}
   void main(){vec3 p=pos(v);float z=-p.z,c0=coc(z);vec3 s=vec3(0.);float ws=0.,g=ign(gl_FragCoord.xy)*6.283;float R=.0125;
     float o=(z<60.&&ao>0.)?mix(1.,occ(v,p),ao*(1.-c0*.6)):1.;
     vec3 b=min(texture2D(C,v).rgb,vec3(9.))*mix(vec3(.10,.10,.20),vec3(1.),o);s=fogm(b,p);ws=1.;vec3 net=s;
     float mx=c0;for(int i=0;i<6;i++){float t=float(i)*1.047;mx=max(mx,coc(-pos(v+vec2(cos(t)*px.x/px.y,sin(t))*R*.7).z)*.999);}
     if(mx>.015)for(int i=1;i<26;i++){float k=sqrt(float(i)/26.),t=g*.35+float(i)*2.39996;vec2 u=v+vec2(cos(t)*px.x/px.y,sin(t))*k*R*mx;vec3 q=pos(u);float zz=-q.z,cc=coc(zz);float wt=(zz>z-.05?min(cc,c0+ (zz>z?0.:1.)):cc);wt=smoothstep(k*mx-.12,k*mx+.05,wt)+.0001;vec3 cl=min(texture2D(C,u).rgb,vec3(9.));wt*=1.+dot(cl,vec3(.25));s+=fogm(cl,q)*wt;ws+=wt;}
     gl_FragColor=vec4(mix(net,s/ws,smoothstep(.02,.30,mx)),1.);}`,U);
  const dn=M(`uniform sampler2D C;uniform vec2 px;uniform float th;void main(){vec3 s=vec3(0.);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)s+=texture2D(C,v+vec2(i,j)*px).rgb*(i==0?2.:1.)*(j==0?2.:1.);s/=16.;float l=max(s.r,max(s.g,s.b));s*=smoothstep(th,th+.7,l);gl_FragColor=vec4(s,1.);}`,{C:{value:null},px:{value:new T.Vector2()},th:{value:1}});
  const bl=M(`uniform sampler2D C;uniform vec2 d;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-6;i<7;i++){float k=exp(-float(i*i)/14.);s+=texture2D(C,v+d*float(i)).rgb*k;w+=k;}gl_FragColor=vec4(s/w,1.);}`,{C:{value:null},d:{value:new T.Vector2()}});
  const G=M(`uniform sampler2D C,b0,b1,b2,b3;uniform float ex,uT;
   vec3 aces(vec3 x){const mat3 a=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);x=a*x;x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081);return clamp(b*x,0.,1.);}
   void main(){vec2 q=v-.5;vec3 c=texture2D(C,v).rgb;c+=texture2D(b0,v).rgb*.20+texture2D(b1,v).rgb*.22+texture2D(b2,v).rgb*.24+texture2D(b3,v).rgb*.22;
    c*=ex*(1.-.62*smoothstep(.12,.72,dot(q*vec2(.95,1.),q*vec2(.95,1.))*1.7));c=aces(c);c=pow(c,vec3(1./2.2));
    float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,1.07);c+=vec3(-.010,.002,.022)*(1.-smoothstep(0.,.45,l))+vec3(.022,.008,-.020)*smoothstep(.5,1.,l);c=mix(c,c*c*(3.-2.*c),.28);
    float n=fract(sin(dot(gl_FragCoord.xy+fract(uT)*91.,vec2(12.9898,78.233)))*43758.5453)-.5;c+=n*.014;gl_FragColor=vec4(c,1.);}`,{C:{value:A.texture},b0:{value:q[0][0].texture},b1:{value:q[1][0].texture},b2:{value:q[2][0].texture},b3:{value:q[3][0].texture},ex:{value:1},uT});
  const go=(m,t)=>{quad.material=m;r.setRenderTarget(t);r.render(sc,oc)};
  return{U,G,render(focus,o={}){U.iP.value.copy(cam.projectionMatrixInverse);U.P.value.copy(cam.projectionMatrix);U.cw.value.copy(cam.matrixWorld);U.foc.value=focus;U.ap.value=o.ap??1;U.fogd.value=o.fog??.02;U.fy.value=o.fy??0;G.uniforms.ex.value=o.ex??1;
    r.toneMapping=T.NoToneMapping;r.setRenderTarget(rt);r.render(S,cam);go(lens,A);let src=A;q.forEach(([a,b],i)=>{dn.uniforms.C.value=src.texture;dn.uniforms.px.value.set(1.5/src.width,1.5/src.height);dn.uniforms.th.value=i?-1:.85;go(dn,a);bl.uniforms.C.value=a.texture;bl.uniforms.d.value.set(1/a.width,0);go(bl,b);bl.uniforms.C.value=b.texture;bl.uniforms.d.value.set(0,1/a.height);go(bl,a);src=a});go(G,null)}}}
export function studioEnv(r){const s=new T.Scene();s.add(new T.Mesh(new T.SphereGeometry(20,32,20),new T.ShaderMaterial({side:T.BackSide,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=mix(vec3(.10,.15,.12),vec3(.16,.24,.46),smoothstep(-.25,.12,n.y));c=mix(c,vec3(.08,.12,.30),smoothstep(.1,.9,n.y));
   c+=vec3(2.6,3.,4.2)*smoothstep(.93,.985,dot(n,normalize(vec3(.5,.62,-.6))));c+=vec3(3.2,1.7,.65)*smoothstep(.95,.99,dot(n,normalize(vec3(-.75,.22,.62))));c+=vec3(.5,.6,.9)*smoothstep(.80,.97,dot(n,normalize(vec3(.6,.35,.75))));gl_FragColor=vec4(c,1.);}`})));const g=new T.PMREMGenerator(r);return g.fromScene(s,.03).texture}
