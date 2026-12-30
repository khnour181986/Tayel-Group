import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const R=160,W=34,N=9,ST=.7,A0=.35,ang=i=>A0+(i-1)*ST;            // زوايا المحطات جوه الحلقة
let S=7;const rnd=()=>(S=(S*16807)%2147483647)/2147483647,rr=(a,b)=>a+(b-a)*rnd();
const up=a=>new T.Vector3(-Math.sin(a),Math.cos(a),0),tan=a=>new T.Vector3(Math.cos(a),Math.sin(a),0),Z=new T.Vector3(0,0,1);
const at=(a,h,z)=>new T.Vector3(Math.sin(a)*(R-h),-Math.cos(a)*(R-h),z);
const U={t:{value:0},night:{value:0},fk:{value:.0032},res:{value:new T.Vector2(1,1)},gmap:{value:null}};
const COM=`
uniform float t,night,fk;uniform vec2 res;
float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 sky(){float y=gl_FragCoord.y/res.y,x=gl_FragCoord.x/res.x-.5;
 vec3 d=mix(vec3(.985,.945,.90),vec3(.66,.86,.83),smoothstep(.25,1.05,y+x*x*.5));d=mix(vec3(.86,.94,.91),d,smoothstep(0.,.42,y));
 vec3 n=mix(vec3(.10,.40,.39),vec3(.008,.075,.085),smoothstep(.2,1.,y));n=mix(vec3(.02,.13,.14),n,smoothstep(0.,.35,y));n+=vec3(.55,.13,.04)*exp(-pow((y-.42)*6.,2.))*.35;
 return mix(d,n,night);}
vec3 irid(float a){return .55+.45*cos(6.283*(a+vec3(.0,.33,.62)));}`;
const VS=`varying vec3 vN,vP,vC,vL;varying float vH;varying vec2 vUv;uniform float t;
void main(){vUv=uv;vC=vec3(1.);vec3 p=position,n=normal;
#ifdef MANTA
 float w=abs(p.x)/13.;p.y+=sin(t*1.7+PH-w*1.6)*w*w*7.;p.y+=sin(t*1.7+PH-p.z*.25)*.3;
#endif
#ifdef BLOB
 float q=sin(p.x*.32+t*.7)*sin(p.y*.36-t*.6)*sin(p.z*.3+t*.5);p+=normal*q*3.2;n=normalize(normal+.55*vec3(cos(p.x*.32+t*.7),cos(p.y*.36-t*.6),cos(p.z*.3+t*.5))*q);
#endif
 mat4 m=modelMatrix;vH=p.y;
#ifdef USE_INSTANCING
 vec3 sc=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));n/=sc*sc;vH=p.y*sc.y;m=modelMatrix*instanceMatrix;
#endif
#ifdef USE_INSTANCING_COLOR
 vC=instanceColor;
#endif
 vN=normalize(mat3(m)*n);vec4 wp=m*vec4(p,1.);vP=wp.xyz;vL=p;gl_Position=projectionMatrix*viewMatrix*wp;}`;
const FS=`varying vec3 vN,vP,vC,vL;varying float vH;varying vec2 vUv;uniform vec3 col;uniform float em,gl;uniform sampler2D map;`+COM+`
void main(){vec3 n=normalize(vN),u=normalize(vec3(-vP.xy,0.)),tg=vec3(-u.y,u.x,0.)*-1.;vec3 v=cameraPosition-vP;float D=length(v);v/=D;
#ifdef DS
 if(dot(n,v)<0.)n=-n;
#endif
 vec3 b=vC*col;float up=dot(n,u),k=dot(n,normalize(u*.55-tg*.35+vec3(0.,0.,.75)));
 vec3 shade=mix(vec3(.36,.56,.56),vec3(.13,.34,.37),night),lit=mix(vec3(1.06,1.02,.97),vec3(.30,.52,.52),night);
 vec3 c=b*mix(shade,lit,smoothstep(-.35,.95,k+.25*up));
#ifdef CITY
 c*=mix(.52,1.,smoothstep(0.,9.,vH));
 float wall=1.-smoothstep(.3,.6,abs(up)),fd=exp(-D*.013);vec2 g=vec2(dot(vP,normalize(cross(u,n)+1e-4))*1.02,vH*.92);vec2 f=fract(g),id=floor(g);
 float bar=smoothstep(.16,.26,f.y)*smoothstep(.84,.74,f.y),mul=mix(smoothstep(.06,.14,f.x)*smoothstep(.94,.86,f.x),1.,step(.5,fract(vC.r*173.)));
 float r=hh(id+floor(vC.r*91.));float win=wall*bar*mul;
 c=mix(c,c*vec3(.36,.56,.58)+.10*sky(),win*fd*.85*(1.-night*.5));
 c+=win*step(mix(.93,.52,night),r)*mix(vec3(1.,.26,.13),mix(vec3(1.,.36,.16),vec3(.75,1.,.92),step(.75,fract(r*7.))),night)*mix(.5,1.05,night)*max(fd,.35);
#endif
 float fr=pow(1.-max(dot(n,v),0.),2.5);
 c=mix(c,irid(fr*1.1+dot(vP,vec3(.012))+up*.3)*mix(1.,.6,night),min(1.,fr*.38+gl*(.3+.6*fr)));
 c+=pow(max(dot(reflect(-v,n),normalize(u+vec3(.0,.0,.5))),0.),24.)*(.15+gl*.9);
 c=mix(c,col*(1.+.5*fr),em);
#ifdef PHOTO
 vec2 e=min(vUv,1.-vUv);c=texture2D(map,vUv).rgb*mix(1.,.85,night);c=mix(vec3(1.,.27,.15),c,step(.012,e.x)*step(.018,e.y));
#endif
 gl_FragColor=vec4(mix(sky(),c,exp(-D*fk)),1.);
 #include <colorspace_fragment>
}`;
const mat=(col,{em=0,gl=0,def={},ds=0,map=null}={})=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:FS.replace('#include <colorspace_fragment>',''),defines:{...def,...(ds?{DS:1}:{})},side:ds?T.DoubleSide:T.FrontSide,uniforms:{...{t:U.t,night:U.night,fk:U.fk,res:U.res},col:{value:new T.Vector3(...col)},em:{value:em},gl:{value:gl},map:{value:map}}});
const RED=[1,.262,.149],PEARL=[.95,.96,.94],GLASS=[.62,.86,.82];

export function build(cv,photos){
 const rd=new T.WebGLRenderer({canvas:cv,antialias:true,powerPreference:'high-performance',alpha:false});rd.outputColorSpace=T.LinearSRGBColorSpace;
 const sc=new T.Scene(),cam=new T.PerspectiveCamera(56,1,.5,2600),city=mat([1,1,1],{def:{CITY:1}});
 // --- أماكن فاضية: الطريق، ميادين المحطات، والصور
 const hole=[];for(let i=1;i<N-1;i++)hole.push([ang(i)+.42,0,15]);
 const free=(a,z,r)=>{for(const[b,y,q]of hole)if(Math.hypot((a-b)*R,z-y)<q+r)return false;return true};
 const PH=[];photos.forEach((p,i)=>{const st=1+(i>>1),s=i%2?1:-1,a=ang(st)+.27,z=s*20.5;PH.push([p,a,z,s]);hole.push([a-.05,z,9]);hole.push([a-.13,z*.8,8])});
 // --- المبانى
 const twist=g=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i),q=y*1.5,x=p.getX(i),z=p.getZ(i),k=1-.35*y;p.setXYZ(i,(x*Math.cos(q)-z*Math.sin(q))*k,y,(x*Math.sin(q)+z*Math.cos(q))*k)}g.computeVertexNormals();return g},base=g=>g.translate(0,.5,0);
 const L=pts=>new T.LatheGeometry(pts.map(([x,y])=>new T.Vector2(x,y)),20);
 const geos=[base(new RoundedBoxGeometry(1,1,1,1,.05)),base(new T.CylinderGeometry(.5,.5,1,18)),twist(base(new T.BoxGeometry(1,1,1,1,14,1))),
  L([[.5,0],[.34,.25],[.3,.5],[.38,.8],[.5,.94],[.46,1],[0,1]]),L([[.07,0],[.06,.55],[.2,.62],[.42,.7],[.5,.8],[.42,.9],[.2,.98],[0,1]]),L([[.5,0],[.5,.12],[.4,.12],[.4,.45],[.32,.45],[.32,.75],[.2,.75],[.2,.92],[.03,.94],[.02,1.25],[0,1.25]]),
  base(new RoundedBoxGeometry(1,1,1,1,.05))];
 const bk=geos.map(()=>[]),foot=[],q=new T.Matrix4(),C=(h)=>new T.Color(h);
 const pal=['#f4f3ee','#f7f6f2','#e9f0ec','#f4f3ee','#cfe7e1','#a9d6cf','#2f7475','#f3ddd2','#f4f3ee'];
 for(let i=0;i<2600;i++){const a=rnd()*Math.PI*2,s=rnd()<.5?-1:1,e=rnd(),z=s*(8.5+e*23),big=rnd();let w=rr(2.6,5.4),h=(4+Math.pow(rnd(),2.6)*34)*(.45+.75*e);if(!free(a,z,w*.7))continue;
  let ok=1;for(let k=foot.length-1;k>=0&&ok;k--){const f=foot[k];let da=Math.abs(a-f[0]);if(da>3.14)da=6.283-da;if(da*R<(w+f[2])*.56&&Math.abs(z-f[1])<(w+f[2])*.56)ok=0}if(!ok)continue;
  foot.push([a,z,w]);let g=big<.42?0:big<.6?1:big<.72?2:big<.82?3:big<.9?4:big<.96?5:6;if(g===4){h=Math.max(h,13);w*=1.35}if(g===2)h*=1.25;if(g===3)h=Math.max(h,9);
  const b=q.clone().makeBasis(tan(a).multiplyScalar(w*(g===6?1.6:1)),up(a).multiplyScalar(g===6?h*.4:h),Z.clone().multiplyScalar(w*(g===0?rr(.7,1.1):1))).setPosition(at(a,-.1,z));
  const c=C(rnd()<.028?'#ff7a60':pal[Math.floor(rnd()*pal.length)]);c.r+=rnd()*.02;bk[g].push([b,c])}
 const inst=(g,m,l)=>{const o=new T.InstancedMesh(g,m,l.length);l.forEach(([b,c],i)=>{o.setMatrixAt(i,b);o.setColorAt(i,c)});o.frustumCulled=false;sc.add(o);return o};
 geos.forEach((g,i)=>bk[i].length&&inst(g,city,bk[i]));
 // شجر زجاجى وكرات مرجانية
 const tr=[];for(let i=0;i<900;i++){const a=rnd()*6.283,s=rnd()<.5?-1:1,near=rnd()<.6,z=s*(near?6.6:rr(9,32)),r=rr(.6,1.5);let ok=near;if(!near){ok=1;for(const f of foot)if(Math.abs(a-f[0])*R<f[2]*.6+r&&Math.abs(z-f[1])<f[2]*.6+r){ok=0;break}}if(ok)tr.push([q.clone().makeBasis(tan(a).multiplyScalar(r),up(a).multiplyScalar(r*1.15),Z.clone().multiplyScalar(r)).setPosition(at(a,r*1.1,z)),C(rnd()<.13?'#ff6a4a':rnd()<.5?'#58b5a4':'#8fd3c2')])}
 inst(new T.IcosahedronGeometry(1,2),mat([1,1,1],{gl:.12}),tr);
 // --- أرض الحلقة (خريطة مرسومة فيها ضل المبانى والطرق)
 const gc=document.createElement('canvas');gc.width=4096;gc.height=304;const x=gc.getContext('2d'),sx=4096/6.2832,sy=304/(2*W),X=a=>a*sx,Y=z=>(z+W)*sy;
 x.fillStyle='#dfe9e3';x.fillRect(0,0,4096,304);for(let i=0;i<150;i++){x.fillStyle=['#b9dccf','#cfe3da','#a5d2c4'][i%3];x.beginPath();x.ellipse(rnd()*4096,Y((rnd()<.5?-1:1)*rr(12,32)),rr(8,38),rr(6,24),0,0,7);x.fill()}
 x.strokeStyle='#f7f7f3';x.lineWidth=5;for(let i=0;i<78;i++){x.beginPath();x.moveTo(i*52.5,0);x.lineTo(i*52.5,304);x.stroke()}for(const z of[-19,19]){x.beginPath();x.moveTo(0,Y(z));x.lineTo(4096,Y(z));x.stroke()}
 x.shadowColor='#0c3a3cdd';x.shadowBlur=13;x.fillStyle='#4f7f7d';for(const[a,z,w]of foot){x.fillRect(X(a)-w*2,Y(z)-w*2.1,w*4,w*4.2)}x.shadowBlur=0;
 x.fillStyle='#164a4c';x.fillRect(0,Y(-5.2),4096,10.4*sy);x.fillStyle='#f4f3ee';x.fillRect(0,Y(-5.6),4096,2);x.fillRect(0,Y(5.3),4096,2);
 const gt=new T.CanvasTexture(gc);gt.wrapS=T.RepeatWrapping;gt.anisotropy=8;gt.colorSpace=T.NoColorSpace;
 const gm=mat([1,1,1],{map:gt,ds:1,def:{GROUND:1}});gm.fragmentShader=gm.fragmentShader.replace('vec3 b=vC*col;',`vec2 gu=vec2(vUv.x,vUv.y);vec3 b=texture2D(map,gu).rgb;float zz=vP.z,ar=vUv.x*1005.;float ln=exp(-pow((abs(zz)-2.6)*2.6,2.));float ds=step(.72,fract(ar*.035+sign(zz)*t*.55+.5*step(0.,zz)));float cen=exp(-pow(zz*5.,2.))*step(.5,fract(ar*.12));`)
  .replace('c+=pow(','c+=(ln*ds*vec3(1.,.30,.16)*1.25+cen*vec3(.7,.85,.8)*.6)*exp(-D*.004);c+=pow(').replace('min(1.,fr*.38','min(1.,fr*.16');
 {const g=new T.BufferGeometry(),n=360,p=[],u=[],no=[],ix=[];for(let i=0;i<=n;i++){const a=i/n*Math.PI*2;for(const s of[-1,1]){const v=at(a,0,s*W);p.push(v.x,v.y,v.z);const w=up(a);no.push(w.x,w.y,0);u.push(i/n,s<0?1:0)}if(i<n){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('normal',new T.Float32BufferAttribute(no,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(ix);const m=new T.Mesh(g,gm);m.frustumCulled=false;sc.add(m)}
 // --- جسم الحلقة من بره: قشرة، حواف، ضلوع، وخطوط متوهجة
 const add=(g,m,p)=>{const o=new T.Mesh(g,m);if(p)o.position.copy(p);sc.add(o);return o},rim=(r0,r1,z0,z1,m)=>add(new T.LatheGeometry([[r0,z0],[r1,z0],[r1,z1],[r0,z1],[r0,z0]].map(([a,b])=>new T.Vector2(a,b)),220).rotateX(Math.PI/2),m);
 const shell=mat(PEARL,{ds:1,gl:.1}),glow=mat(RED,{em:1}),ink=mat([.12,.36,.37],{ds:1,gl:.2});
 for(const s of[-1,1]){rim(R-4.5,R+9,s*W-1.4,s*W+1.4,shell);rim(R+1.5,R+3.5,s*W-1.75,s*W+1.75,glow);rim(R-5.1,R-4.6,s*W-.5,s*W+.5,glow)}
 rim(R+1.5,R+4,-W,W,ink);for(const z of[-17,0,17])rim(R+4,R+6.5,z-1,z+1,shell);
 {const l=[];for(let i=0;i<72;i++){const a=i/72*6.2832;l.push([q.clone().makeBasis(tan(a).multiplyScalar(2.2),up(a).multiplyScalar(i%6?4.5:9),Z.clone().multiplyScalar(2*W)).setPosition(at(a,i%6?-6.5:-11,0)),C(i%6?'#dfe9e3':'#f7f6f2')])}inst(base(new T.BoxGeometry(1,1,1)),mat([1,1,1]),l)}
 // --- لوجو TG فى قلب الحلقة
 const logo=new T.Group();[[256,165,480,38,727,180,727,302,686,302,686,204,520,109,520,703,840,703,840,65,610,65,543,24,881,24,881,744,480,744,480,96,423,128,423,744,382,744,382,150,256,219],[161,24,435,24,365,65,202,65,202,703,330,703,330,744,161,744],[645,371,727,418,727,661,557,661,557,621,686,621,686,441,645,418]].forEach(a=>{const s=new T.Shape();for(let i=0;i<a.length;i+=2)s[i?'lineTo':'moveTo']((a[i]-521)*.2,(384-a[i+1])*.2);logo.add(new T.Mesh(new T.ExtrudeGeometry(s,{depth:16,bevelSize:.5,bevelThickness:.5,bevelSegments:1}).translate(0,0,-8),mat(RED,{em:.55,gl:.05,ds:1})))});sc.add(logo);
 // --- كائنات طايرة
 const mg=(()=>{const g=new T.PlaneGeometry(2,2,26,12),p=g.attributes.position;for(let i=0;i<p.count;i++){const u=p.getX(i),v=p.getY(i),w=Math.abs(u),c=Math.pow(1-w,.75);p.setXYZ(i,u*13,(1-w)*(1-v*v)*1.1,(v*c*6.2)+w*w*4.2-(v>.2?(1-w)*(1-w)*3*Math.max(0,.35-w)*4*v:0))}g.computeVertexNormals();return g})();
 const mantas=[0,1,2,3,4,5,6,7].map(i=>{const g=new T.Group(),m=mat(i%3===2?RED:[.90,.95,.93],{gl:.35,em:i%3===2?.35:0,ds:1,def:{MANTA:1,PH:(i*1.3).toFixed(2)}});g.add(new T.Mesh(mg,m));const tl=new T.Mesh(new T.CylinderGeometry(.16,.02,16,5).rotateX(Math.PI/2).translate(0,0,13),mat(RED,{em:.8}));g.add(tl);g.scale.setScalar([1,1.5,.8,1.25,.9,1.7,1.1,.8][i]);g.children.forEach(o=>o.frustumCulled=false);sc.add(g);return{g,a:ang(1+i*.95)+.55,h:[40,56,33,50,37,70,44,60][i],z:rr(-16,16),s:rr(.012,.022)}});
 // --- كرات سايلة بتعكس الألوان
 const chrome=mat([.80,.93,.90],{gl:1}),dr=[];for(let i=0;i<34;i++){const r=i<22?rr(.8,2.6):rr(3,6),o=add(new T.IcosahedronGeometry(r,4),chrome);dr.push({o,a:rnd()*6.283,h:rr(30,80),z:rr(-24,24),p:rnd()*6})}
 // --- معلم لكل محطة
 const LM=[],lm=(i,h,f)=>{const g=new T.Group(),a=ang(i)+.38;g.scale.setScalar(1.25);g.position.copy(at(a,h,0));g.quaternion.setFromRotationMatrix(q.clone().makeBasis(Z.clone().multiplyScalar(-1),up(a),tan(a)));const s=new T.Group();g.add(s);f(s);sc.add(g);LM.push(s)};
 const M=(g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);return o},pearl=mat(PEARL,{gl:.16,ds:1}),red=mat(RED,{em:.5,gl:.1,ds:1}),mint=mat(GLASS,{gl:.5});
 lm(1,37,g=>{for(let i=0;i<5;i++){const o=M(new RoundedBoxGeometry(15-i*1.5,1.5,9,1,.5),i===2?red:pearl,0,i*3.1-6,0);o.rotation.y=i*.32;g.add(o)}});
 lm(2,37,g=>{for(let i=0;i<5;i++){const h=M(new T.LatheGeometry([[.5,0],[.7,4],[1.1,8],[2.2,12],[4.4,14.5],[5,14.8]].map(p=>new T.Vector2(...p)),30),i%2?red:pearl),b=i/5*6.283;h.rotation.set(Math.cos(b)*1.05,0,-Math.sin(b)*1.05);h.position.y=-3;g.add(h)}g.add(M(new T.IcosahedronGeometry(2.8,3),mint,0,-3,0))});
 lm(3,37,g=>{g.add(M(new T.TorusGeometry(12,.55,10,70),red));for(let i=0;i<26;i++){const r=Math.sqrt(rnd())*8.5,b=rnd()*6.283,h=(1-r/11)*rr(6,14);g.add(M(geos[i%4],city,Math.cos(b)*r,-5,Math.sin(b)*r));const o=g.children.at(-1);o.scale.set(2,h,2)}const d=M(new T.CylinderGeometry(10.5,3,5,40),pearl,0,-7.5,0);g.add(d);const t2=M(new T.TorusGeometry(12,.25,8,70),pearl);t2.rotation.y=1.57;g.add(t2)});
 lm(4,38,g=>{g.add(M(new T.IcosahedronGeometry(9,14),mat([.8,.93,.9],{gl:1,def:{BLOB:1}})));const r=M(new T.TorusGeometry(13,.3,8,80),red);r.rotation.x=1.2;g.add(r)});
 lm(5,38,g=>{const k=new T.TorusKnotGeometry(8.5,1.5,190,12,2,3);k.scale(1,1,1);g.add(M(k,pearl));g.add(M(new T.TorusKnotGeometry(8.5,1.64,190,4,2,3),mat([.12,.36,.37],{gl:.2})));});
 lm(6,38,g=>{for(let i=0;i<6;i++){const o=M(new T.TorusGeometry(3+i*1.9,.55,10,60),i%2?red:pearl);o.rotation.set(i*.42,i*.6,0);g.add(o)}g.add(M(new T.IcosahedronGeometry(2,3),chrome))});
 lm(7,38,g=>{for(let i=0;i<6;i++){const b=i/6*6.283;g.add(M(new T.IcosahedronGeometry(3.3,4),i%2?mint:red,Math.cos(b)*9.5,Math.sin(b*2)*1.5,Math.sin(b)*9.5))}g.add(M(new T.IcosahedronGeometry(4.4,4),chrome))});
 // --- صور المجلة على شاشات منحنية جنب الطريق
 PH.forEach(([src,a,z,s])=>{const im=new Image();im.onload=()=>{const tx=new T.Texture(im);tx.colorSpace=T.NoColorSpace;tx.generateMipmaps=true;tx.needsUpdate=true;const w=Math.min(15.5,11*im.width/im.height),h=w*im.height/im.width,g=new T.PlaneGeometry(w,h,14,1),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,p.getX(i)**2*.012);const o=new T.Mesh(g,mat([1,1,1],{map:tx,ds:1,def:{PHOTO:1}}));o.position.copy(at(a,12+h/2,z));o.up.copy(up(a));o.lookAt(at(a-.42,18,z*.12));sc.add(o)};im.src=src});
 // --- أشعة الأيقونات
 const beam=new T.InstancedMesh(new T.CylinderGeometry(.09,.22,1,6).translate(0,.5,0),mat(RED,{em:1}),60);beam.count=0;beam.frustumCulled=false;sc.add(beam);
 // --- سما على الشاشة كلها، فى الآخر
 const skm=new T.ShaderMaterial({depthWrite:false,uniforms:{t:U.t,night:U.night,fk:U.fk,res:U.res,iv:{value:new T.Matrix4()}},vertexShader:'uniform mat4 iv;varying vec3 d;void main(){vec4 q=iv*vec4(position.xy,1.,1.);d=q.xyz/q.w;gl_Position=vec4(position.xy,1.,1.);}',fragmentShader:'varying vec3 d;'+COM+`void main(){vec3 c=sky(),r=normalize(d);vec2 g=vec2(atan(r.y,r.x)*60.,r.z*70.),f=fract(g)-.5;float h=hh(floor(g));c+=night*step(.9,h)*smoothstep(.12,.0,length(f-(h-.95)*4.))*.8;gl_FragColor=vec4(c,1.);}`});
 const sk=new T.Mesh(new T.PlaneGeometry(2,2),skm);sk.frustumCulled=false;sk.renderOrder=99;sc.add(sk);
 // --- الكاميرا
 const pose=(p,l,u)=>{const o=new T.Matrix4().lookAt(p,l,u);return{p,q:new T.Quaternion().setFromRotationMatrix(o)}};let P=[],asp=1,fov=56;
 const out=(s)=>{const d=asp<1?400/asp*.86:372,o=pose(new T.Vector3(s*d*.52,d*.2,d*.84),new T.Vector3(0,asp<1?-38:0,0),new T.Vector3(0,1,0));if(asp>=1){const r=new T.Vector3(1,0,0).applyQuaternion(o.q);o.p.addScaledVector(r,Math.min(150,95*asp/1.8))}return o};
 const inn=(a)=>pose(at(a,16,0),at(a+.36,28,0),up(a));
 const v=new T.Vector3(),pj=new T.Matrix4();let zoom=0,zt=null,anchors=[];
 const camAt=s=>{const i=Math.min(N-2,Math.floor(s)),f=s-i,e=f*f*f*(f*(f*6-15)+10);
  if(i>0&&i<N-2){const o=inn(ang(i)+ST*e);cam.position.copy(o.p);cam.quaternion.copy(o.q)}else{const A=P[i],B=P[i+1];cam.position.lerpVectors(A.p,B.p,e);cam.quaternion.slerpQuaternions(A.q,B.q,e)}
  U.fk.value=.0034*(i===0?e:i===N-2?1-e:1)+.0001;cam.updateMatrixWorld()};
 return{N,cam,rd,
  size(w,h,dpr){asp=w/h;cam.aspect=asp;cam.fov=fov=asp<.8?68:asp<1.3?62:56;cam.updateProjectionMatrix();rd.setPixelRatio(dpr);rd.setSize(w,h,false);U.res.value.set(cv.width,cv.height);P=[out(.9)];for(let i=1;i<N-1;i++)P.push(inn(ang(i)));P.push(out(-.8))},
  anchor(list){anchors=list.map(({st,x,y})=>{camAt(st);const p=new T.Vector3(x,y,.5).unproject(cam).sub(cam.position);const f=new T.Vector3();cam.getWorldDirection(f);p.multiplyScalar(44/p.dot(f)).add(cam.position);return p});let n=0;anchors.forEach((p,i)=>{if(list[i].st===N-1)return;const r=Math.hypot(p.x,p.y),a=Math.atan2(p.x,-p.y);beam.setMatrixAt(n++,q.clone().makeBasis(tan(a),up(a).multiplyScalar(Math.max(1,R-r)),Z).setPosition(at(a,0,p.z)))});beam.count=n;beam.instanceMatrix.needsUpdate=true},
  project(i,w,h){v.copy(anchors[i]).applyMatrix4(cam.matrixWorldInverse);if(v.z>-2)return null;const d=-v.z;v.applyMatrix4(cam.projectionMatrix);return[(v.x+1)/2*w,(1-v.y)/2*h,44/d]},
  frame(s,t,mx,my,z,zi){U.t.value=t;U.night.value=T.MathUtils.smoothstep(s,5.25,6.6);camAt(s);
   if(z>0&&zi!=null&&anchors[zi]){v.copy(anchors[zi]).sub(cam.position);cam.position.addScaledVector(v,z*.55)}
   cam.rotateY(-mx*.035);cam.rotateX(-my*.025);cam.updateMatrixWorld();
   logo.rotation.y=Math.sin(t*.25)*.3+(s<4?.42:-.38);logo.scale.setScalar(.38+.62*Math.max(1-T.MathUtils.smoothstep(s,.25,.8),T.MathUtils.smoothstep(s,N-1.8,N-1.25)));LM.forEach((o,i)=>o.rotation.y=t*.16+i);
   for(const m of mantas){const a=m.a-t*m.s,h=m.h+Math.sin(t*.4+m.a)*4,p=at(a,h,m.z+Math.sin(t*.2+m.a)*7);m.g.position.copy(p);m.g.quaternion.setFromRotationMatrix(pj.makeBasis(Z.clone().multiplyScalar(-1),up(a),tan(a)))}
   for(const d of dr){d.o.position.copy(at(d.a+t*.004,d.h+Math.sin(t*.5+d.p)*2.5,d.z))}
   skm.uniforms.iv.value.copy(cam.matrixWorld).setPosition(0,0,0).multiply(cam.projectionMatrixInverse);rd.render(sc,cam)}}}
window.World=build;
