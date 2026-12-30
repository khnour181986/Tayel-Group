#version 300 es
precision highp float;out vec4 O;uniform vec2 R;uniform vec3 ro,ta;uniform float fov,G,DAY,T,ROLL;uniform vec2 J;
#define F(a) fract(sin(a)*43758.5453)
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
float n3(vec3 p){float z=floor(p.z),f=fract(p.z);f=f*f*(3.-2.*f);return mix(n2(p.xy+z*37.1),n2(p.xy+(z+1.)*37.1),f);}
float rx(float z){return z>0.?9.*sin(z*.028)*smoothstep(8.,90.,z):0.;}
float dune(vec2 p){float w=n2(p*.018)*9.;float r=1.-abs(2.*n2(vec2(p.x*.022+w*.12,p.y*.034+w*.1))-1.);float q=1.-abs(2.*n2(p*.07+w*.2)-1.);float h=r*r*9.+q*1.3+n2(p*.3)*.15;
float c=abs(p.x-rx(p.y));h*=smoothstep(3.5,26.,c);float city=smoothstep(-20.,-55.,p.y)*smoothstep(-330.,-280.,p.y)*smoothstep(130.,90.,abs(p.x));h*=1.-city*.93;h*=1.-.8*smoothstep(26.,12.,length(vec2((p.x-11.)*.7,p.y)));return h;}
float sg(vec2 p,vec2 a,vec2 b){vec2 d=normalize(b-a);float l=length(b-a);p-=a;vec2 q=vec2(dot(p,d),dot(p,vec2(-d.y,d.x)));q.x=abs(q.x-l*.5)-l*.5-.0;q.y=abs(q.y);vec2 e=vec2(q.x,q.y-.9);return length(max(e,0.))+min(max(e.x,e.y),0.);}
float mark(vec2 p){float d=1e5;
#define S(a,b,c,e) d=min(d,sg(p,vec2(a,b),vec2(c,e)));
if(p.x<-7.||p.x>30.||p.y<-3.||p.y>37.){vec2 q=abs(p-vec2(11.1,17.))-vec2(17.5,18.);return length(max(q,0.))+.9;}
S(-5.3,33.,7.,33.)S(-5.3,33.9,-5.3,0.)S(-5.3,0.,1.8,0.)S(12.5,33.,28.4,33.)S(27.5,33.9,27.5,-.9)S(27.5,0.,10.1,0.)S(-1.7,25.5,9.6,32.)S(8.8,32.,20.6,25.)S(20.,26.,20.,20.5)S(5.4,29.,5.4,-.9)S(10.1,30.5,10.1,-.9)S(17.4,16.,20.8,13.8)S(20.1,14.8,20.1,3.1)S(20.9,4.,13.,4.)
return d;}
float gate(vec3 p){vec2 w=vec2(mark(p.xy-vec2(0.,7.)),abs(p.z)-1.5);return min(max(w.x,w.y),0.)+length(max(w,0.))-.06;}
vec2 cell(vec2 p){return floor(p/11.);}
float hgt(vec2 c){float r=h1(c+3.7),d=length(vec2(c.x*11.+5.5,(c.y*11.+5.5+140.)*.6));if(h1(c*1.7+9.)<.12)return 0.;return (5.+r*r*30.)*mix(1.35,.45,smoothstep(20.,120.,d));}
float grow(vec2 c){float o=clamp((-c.y*11.-50.)/250.,0.,1.);return smoothstep(0.,1.,G*2.1-o*.9-h1(c+1.3)*.25);}
float tower(vec3 p,vec2 c,out float H){H=hgt(c);float g=grow(c);H*=g;if(H<.3)return 1e4;float r=h1(c+8.1);vec2 w=vec2(2.4+r*1.3,2.4+h1(c+2.2)*1.3);
vec3 q=p;float d;vec3 a=abs(vec3(q.x,q.y-H*.35,q.z))-vec3(w.x,H*.35,w.y);d=length(max(a,0.))+min(max(a.x,max(a.y,a.z)),0.);
a=abs(vec3(q.x,q.y-H*.5,q.z))-vec3(w.x*.72,H*.5,w.y*.72);d=min(d,length(max(a,0.))+min(max(a.x,max(a.y,a.z)),0.));
if(r>.45){float y=q.y-H;float rr=mix(w.x*.5,.05,clamp(y/(H*.35),0.,1.));d=min(d,max(max(length(q.xz)-rr,y-H*.35),-y)*.8);}
else if(r>.25){d=min(d,length(vec3(q.x,(q.y-H)*.85,q.z))-w.x*.66);}
return d;}
float city(vec3 p){if(p.z>-43.||p.z<-309.||abs(p.x)>122.){vec3 q=vec3(abs(p.x)-121.,p.y-72.,abs(p.z+176.)-132.);return max(max(q.x,q.z),0.)+max(q.y,0.)*.5+1.5;}if(p.y>74.)return p.y-72.;
vec2 c=cell(p.xz);vec2 f=p.xz-(c+.5)*11.;float H;float d=1e4;if(abs(c.x+.5)>.6&&abs(c.x+.5)<10.6&&c.y<-4.5&&c.y>-27.5)d=tower(vec3(f.x,p.y,f.y),c,H);float e=5.5-max(abs(f.x),abs(f.y));return min(d,e+1.8);}
float isl(vec3 p,vec3 c,float r){p-=c;float b=length(p)-r*1.7;if(b>2.)return b;float a=length(p.xz);float n=n3(p*.55/r*3.)*r*.5;float top=p.y-(.12*r+n2(p.xz*1.2)*.15);float bot=-(p.y+ (1.-pow(clamp(a/r,0.,1.),1.4))*r*1.25)+n*.8;float d=max(max(a-r+n*.35,top),bot)*.55;
for(int i=0;i<4;i++){float k=float(i);vec2 o=vec2(cos(k*1.9+c.x),sin(k*1.9+c.x))*r*.42*min(k,1.);float hh=r*(.75-.13*k);vec3 q=abs(p-vec3(o.x,hh*.5,o.y))-vec3(r*.11,hh*.5+.1,r*.11);d=min(d,length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.));}return d;}
const vec3 I0=vec3(-46,38,-22),I1=vec3(58,50,-60),I2=vec3(-78,62,-110),I3=vec3(40,29,38),I4=vec3(88,40,-10);
float isles(vec3 p){float d=isl(p,I0,7.);d=min(d,isl(p,I1,9.));d=min(d,isl(p,I2,12.));d=min(d,isl(p,I3,4.));return min(d,isl(p,I4,6.));}
float M;float map(vec3 p){float d=(p.y-dune(p.xz))*.62;M=0.;float g=gate(p);if(g<d){d=g;M=1.;}float c=city(p);if(c<d){d=c;M=2.;}float i=isles(p);if(i<d){d=i;M=3.;}return d;}
vec3 nor(vec3 p,float t){vec2 e=vec2(.0012*t+.004,0);return normalize(vec3(map(p+e.xyy)-map(p-e.xyy),map(p+e.yxy)-map(p-e.yxy),map(p+e.yyx)-map(p-e.yyx)));}
const vec3 MD=normalize(vec3(.17,.255,-1.));
vec3 hor(){return mix(vec3(.95,.40,.13),vec3(1.,.62,.26),DAY);}
vec3 sky(vec3 d,bool full){float y=max(d.y,0.);float az=pow(max(dot(normalize(d.xz+1e-4),normalize(MD.xz)),0.),2.);
vec3 c=mix(vec3(.045,.085,.30),vec3(.35,.34,.55),DAY);c=mix(c,mix(vec3(.018,.026,.085),vec3(.10,.16,.38),DAY),smoothstep(.05,.55,y));c+=hor()*exp(-y*9.5)*(.22+.80*az);c+=vec3(.30,.12,.34)*exp(-abs(y-.17)*9.)*.20*(.4+az);
if(!full)return c;
vec2 u=d.xz/(abs(d.y)+.28);float cl=fb(u*1.3+vec2(T*.02,0.));float cc=smoothstep(.50,.86,cl)*smoothstep(.02,.16,y);
/* nebula */float nb=fb(d.xy*3.+4.);float nb2=fb(d.xy*6.+nb*2.);c+=(vec3(.10,.30,.42)*smoothstep(.45,.9,nb2)*.55+vec3(.55,.24,.34)*smoothstep(.5,.9,nb)*.28)*smoothstep(.12,.5,y)*(1.-DAY*.6);
/* stars */vec3 a=abs(d);vec2 s=d.xy/(a.z+.35)*150.;vec2 id=floor(s);float r=h1(id);vec2 o=vec2(h1(id+3.),h1(id+7.))*.7+.15;float st=smoothstep(.16*fract(r*77.)+.05,0.,length(fract(s)-o))*step(.90,r);c+=vec3(1.,.93,.8)*st*smoothstep(.06,.3,y)*(1.3-DAY)*(1.-cc);
/* planet */float ca=dot(d,MD);vec3 rt=normalize(cross(vec3(0,1,0),MD)),up=cross(MD,rt);vec2 q=vec2(-dot(d,rt),dot(d,up))/max(ca,.01);float pr=.155;float L=length(q);
c+=hor()*.30*exp(-max(L-pr,0.)*6.)*step(0.,ca)+vec3(1.,.8,.5)*.25*exp(-max(L-pr,0.)*26.)*step(0.,ca);
float ti=.42;mat2 m=mat2(cos(ti),-sin(ti),sin(ti),cos(ti));vec2 k=m*q;k.y/=.20;float rl=length(k)/pr;float ring=smoothstep(1.32,1.38,rl)*smoothstep(2.12,2.02,rl)*(.45+.55*n2(vec2(rl*34.,1.)))*(1.-.9*smoothstep(.02,.0,abs(rl-1.78)));bool fr=(m*q).y<0.;vec3 rc=vec3(1.,.80,.52)*ring*.62;
if(ca>0.){if(!fr&&L>pr)c+=rc;if(L<pr){float z=sqrt(max(pr*pr-L*L,0.))/pr;vec3 N=vec3(q/pr,z);float li=clamp(dot(N,normalize(vec3(-.45,.38,.75))),0.,1.);vec2 b=m*q/pr;float band=fb(vec2(b.x*1.2,b.y*7.+fb(b*3.)*1.6));vec3 pc=mix(vec3(.98,.80,.55),vec3(.70,.42,.30),band);pc=mix(pc,vec3(1.,.93,.78),smoothstep(.55,.8,fb(vec2(b.x*2.+3.,b.y*13.))) );vec3 pl=pc*(.10+1.05*li)+vec3(1.,.6,.3)*pow(1.-z,3.)*.5;c=mix(c,pl,smoothstep(pr,pr-.0018,L));}if(fr)c=c*(1.-ring*.3)+rc;}
vec3 ccol=mix(vec3(.16,.13,.26),hor(),.28+.6*az)*(.45+.5*exp(-y*3.));c=mix(c,ccol,cc*.55);return c;}
void main(){vec2 uv=(gl_FragCoord.xy+J-.5*R)/R.y;vec3 w=normalize(ta-ro),u=normalize(cross(w,vec3(sin(ROLL),cos(ROLL),0))),v=cross(u,w);vec3 rd=normalize(uv.x*u+uv.y*v+fov*w);
float t=.1,gl=0.,rg=0.;float mt=-1.;bool hit=false;for(int i=0;i<260;i++){vec3 p=ro+rd*t;if(p.y>115.&&rd.y>0.)break;float d=map(p);if(d<.0007*t+.001){hit=true;mt=M;break;}
float dg=gate(p);gl+=exp(-max(dg,0.)*.9)*min(d,1.)*.05;t+=d*.92;if(t>520.)break;}
vec3 sk=sky(rd,!hit);vec3 c=sk;vec3 K=normalize(vec3(-.35,.42,.55));
if(hit){vec3 p=ro+rd*t,n=nor(p,t);float ao=1.;{float s=0.;for(int i=1;i<5;i++){float h=float(i)*.45;s+=(h-map(p+n*h))/exp2(float(i));}ao=clamp(1.-s*.75,0.,1.);}
vec3 bl=normalize(MD+vec3(0,.05,0));float sh=1.;{float s=.3;for(int i=0;i<40;i++){float d=map(p+n*.05+bl*s);sh=min(sh,10.*d/s);s+=clamp(d,.25,5.);if(sh<.02||s>120.)break;}sh=clamp(sh,0.,1.);}
float dif=max(dot(n,bl),0.)*sh,k=max(dot(n,K),0.),rim=pow(1.-max(dot(n,-rd),0.),3.);vec3 sc=vec3(1.,.72,.42)*mix(1.6,2.6,DAY),am=mix(vec3(.10,.115,.24),vec3(.26,.27,.40),DAY)*(.6+.4*n.y);vec3 al,em=vec3(0);
if(mt<.5){float rp=n2(vec2(p.x*.6+n2(p.xz*.2)*6.,p.z*3.))*.5+.5;al=mix(vec3(.60,.38,.25),vec3(.78,.54,.34),rp);float cx=p.x-rx(p.z);float dst=t;
float rd0=smoothstep(3.1,2.9,abs(cx));if(p.z<175.&&p.z>-300.){al=mix(al,vec3(.05,.055,.08),rd0);float ed=smoothstep(.22,.0,abs(abs(cx)-2.8)-.05),ds=smoothstep(.16,.05,abs(cx))*step(.45,fract(p.z*.16));em+=vec3(1.,.58,.18)*(ed*5.+ds*3.6);em+=vec3(1.,.52,.18)*.30*exp(-max(abs(cx)-2.8,0.)*.5)*(1.-rd0);}
c=al*(sc*dif+am+k*vec3(.10,.12,.2))*ao;c+=al*sc*pow(max(dot(rd,bl),0.),6.)*.25*rim+em;c+=vec3(1.,.8,.5)*step(.9965,h1(floor(p.xz*9.)))*dif*1.2*smoothstep(60.,10.,t);}
else if(mt<1.5){al=vec3(.95,.66,.32);float br=.75+.25*n2(vec2(p.y*7.,p.x*7.+p.z*3.));vec3 rf=reflect(rd,n);vec3 e=sky(rf,false);c=al*br*(e*1.5+sc*dif*.9+vec3(.55,.36,.18)*k*1.1+am*.7)*(.35+.65*ao)+al*rim*.7;float dm=mark(p.xy-vec2(0.,7.));if(abs(n.z)>.7)c+=vec3(1.,.72,.34)*smoothstep(.17,.03,abs(dm+.30))*4.5;c*=mix(.55,1.,smoothstep(2.,14.,p.y));}
else if(mt<2.5){vec2 ce=cell(p.xz);float r=h1(ce+5.);al=mix(vec3(.30,.27,.36),vec3(.62,.46,.34),r);float vx=abs(n.x)>.6?p.z:p.x;if(abs(n.y)<.12){vec2 g=vec2(vx*1.9,p.y*1.35);vec2 gi=floor(g),gf=fract(g);float on=step(.52,h1(gi+ce*7.));float wi=step(.28,gf.x)*step(gf.x,.76)*step(.28,gf.y)*step(gf.y,.74);vec3 wc=mix(vec3(1.,.50,.16),vec3(1.,.74,.40),h1(gi+2.));float aa=smoothstep(260.,60.,t);em=wc*mix(.30*.5,wi*on*(1.3+2.6*h1(gi+9.)),aa)*mix(1.25,.35,DAY);al*=1.-.4*wi*aa;}
c=al*(sc*dif*.9+am*1.2+k*vec3(.13,.13,.2))*ao+em+vec3(1.,.55,.2)*.35*exp(-p.y*.35);}
else{al=mix(vec3(.34,.25,.24),vec3(.62,.47,.32),smoothstep(.5,.9,n.y));float vx=abs(n.x)>.6?p.z:p.x;c=al*(sc*dif+am*1.3+k*vec3(.22,.19,.26))*(.4+.6*ao)+vec3(1.,.6,.3)*rim*.28;if(abs(n.y)<.05){vec2 g=vec2(vx*2.6,p.y*1.9);vec2 gf=fract(g);c+=vec3(1.,.7,.34)*step(.25,gf.x)*step(.3,gf.y)*step(.35,h1(floor(g)))*1.1;}}
float fo=1.-exp(-pow(t*.0035,1.6));fo=max(fo,(1.-exp(-t*.007))*exp(-max(p.y,0.)*.2)*.4);vec3 fs=sky(normalize(vec3(rd.x,.035,rd.z)),false);c=mix(c,fs,clamp(fo,0.,1.));}
/* توهج */c+=vec3(1.,.62,.26)*gl*.33*(1.-.5*DAY);c+=hor()*pow(max(dot(rd,MD),0.),10.)*.16;
/* لون سينمائى */c*=mix(.41,.40,DAY);c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.22);c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),.45);c+=vec3(-.022,.0,.035)*(1.-c);c*=1.-.28*pow(length(uv*vec2(.78,1.)),2.4);O=vec4(c,1);}
