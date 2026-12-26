"""3D samples: ray-marched signed distance shapes (moderngl on the CPU). 02 clay, 14 glossy vinyl toys"""
import moderngl, sys
from scenes import *
VS = '#version 330\nin vec2 p; void main(){gl_Position=vec4(p,0,1);}'
FS = '''#version 330
out vec4 O; uniform vec2 R; uniform float T,mo,lid,beard,day,seed,camx,brow,sq,bump,mo2,pull; uniform vec2 lk; uniform int S;
float h(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
float el(vec3 p,vec3 r){float k=length(p/r);return k*(k-1.)/length(p/(r*r));}
float bx(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float cap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
float tor(vec3 p,vec2 t){return length(vec2(length(p.xy)-t.x,p.z))-t.y;}
float sm(float a,float b,float k){float u=max(k-abs(a-b),0.)/k;return min(a,b)-u*u*k*.25;}
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
// ids: 1 skin 2 hair 3 white 4 ink 5 blanket 6 wood 7 pillow 8 wall 9 mouth 10 accent 11 shirt 12 grey hair 13 floor 14 lens 15 purple 16 blush
vec2 face(vec3 p,vec2 q,float ey,float er,float gp){            // p in head space (radius ~1), eyes on the front
  for(int i=-1;i<2;i+=2){vec3 e=p-vec3(float(i)*gp,ey,.86);float w=el(e,vec3(er,er*1.15,er*.7));q=U(q,vec2(w,3.));vec3 u=e-vec3(lk*er*.38,er*.52);q=U(q,vec2(el(u,vec3(er*.46,er*.52,er*.24)),4.));
    if(lid<.98){float s=max(el(e,vec3(er*1.13,er*1.3,er*.86)),-(e.y-(er*1.25*(2.*lid-1.))));q=U(q,vec2(s,1.));}
    vec3 b=e-vec3(0,er*1.75+brow*.05,.02);q=U(q,vec2(cap(b,vec3(-er*.9,float(i)*brow*-.09,0),vec3(er*.9,float(i)*brow*.09,0),er*.21),2.));}
  return q;}
vec2 map(vec3 P){vec2 q=vec2(1e3,0.);
 if(S==0){
  q=U(q,vec2(3.2-P.z*-1.,8.)); q.x=P.z+2.6; q.y=8.;
  float wn=bx(P-vec3(1.45,3.35,-2.55),vec3(.82,.95,.12),.1);float wi=bx(P-vec3(1.45,3.35,-2.5),vec3(.66,.79,.2),.05);q=U(q,vec2(max(wn,-wi),6.));if(wi<q.x&&P.z<-2.38)q=U(q,vec2(bx(P-vec3(1.45,3.35,-2.55),vec3(.66,.79,.05),.02),17.));q=U(q,vec2(bx(P-vec3(1.45,3.35,-2.42),vec3(.04,.8,.05),.03),6.));
  float a=day*6.283;q=U(q,vec2(length(P-vec3(1.45-.42*cos(a*1.),3.15+.5*abs(sin(a)),-2.42))-.17,mod(day*2.,2.)<1.?10.:3.));
  q=U(q,vec2(bx(P-vec3(0,.55,-2.),vec3(1.95,1.75,.16),.16),6.)); q=U(q,vec2(length(P-vec3(-1.85,2.4,-2.))-.24,10.));q=U(q,vec2(length(P-vec3(1.85,2.4,-2.))-.24,10.));
  q=U(q,vec2(el(P-vec3(0,.95,-1.35),vec3(1.5,.85,.45)),7.));
  vec3 H=P-vec3(0,1.12+sq,-.62);H.xy*=rt(.08*sin(T*1.7));if(length(H)<2.6){
   float s=el(H,vec3(1.,.95,.88));s=sm(s,length(H-vec3(-.98,-.05,0))-.2,.12);s=sm(s,length(H-vec3(.98,-.05,0))-.2,.12);s=sm(s,length(H-vec3(0,-.16,.93))-.13,.07);float m=el(H-vec3(0,-.5,.8),vec3(.24+.05*mo,.03+.22*mo,.3));vec2 f=vec2(max(s,-m),1.);f=U(f,vec2(el(H-vec3(0,-.5,.55),vec3(.24,.24,.12)),9.));q=U(q,f);
   float hr=1e3;for(int i=0;i<7;i++){float k=float(i)-3.;hr=sm(hr,el((H-vec3(k*.27,.80-.05*k*k*.55,.10+.05*mod(k,2.))),vec3(.24,.34,.42)),.12);}hr=sm(hr,el(H-vec3(0,.42,-.28),vec3(1.04,.72,.75)),.1);q=U(q,vec2(hr,beard>.5?12.:2.));
   if(beard>.01){float b=1e3;for(int i=0;i<7;i++){float k=float(i)-3.;b=sm(b,cap(H,vec3(k*.24,-.45-.03*k*k*-1.,.68-.05*k*k),vec3(k*(.24-.12*beard),-.62-beard*(.36-.02*k*k),.95+beard*(1.75-.12*k*k)),.17*min(1.,beard*3.)),.12);}b=max(b,-el(H-vec3(0,-.5,1.),vec3(.27,.06+.22*mo,.5)));b=U(vec2(b,1.),vec2(cap(H,vec3(-.32,-.36,.90),vec3(-.05,-.29,.97),.09*min(1.,beard*3.)),1.)).x;b=min(b,cap(H,vec3(.32,-.36,.90),vec3(.05,-.29,.97),.09*min(1.,beard*3.)));q=U(q,vec2(b,12.));}
   vec2 g=face(H,vec2(1e3,0.),.12,.205,.34);if(beard>.5&&g.y==2.)g.y=12.;q=U(q,g);}
  float br=.05*sin(T*2.2);float bl=bx(P-vec3(0,-.95,.45),vec3(1.82,.98,1.75),.42);bl=sm(bl,el(P-vec3(0,-.25,.5),vec3(1.15,.55+br,1.35)),.35);bl=sm(bl,cap(P,vec3(-1.45,-.0,-.15),vec3(1.45,-.0,-.15),.22),.2);bl+=.022*sin(P.x*6.+P.y*3.)*smoothstep(.2,-1.4,P.y);q=U(q,vec2(bl,5.));q=U(q,vec2(bx(P-vec3(0,-1.72,.45),vec3(1.78,.34,1.72),.1),6.));for(int i=-1;i<2;i+=2){q=U(q,vec2(cap(P,vec3(float(i)*1.6,-1.9,1.95),vec3(float(i)*1.6,-2.5,1.95),.17),6.));}q=U(q,vec2(P.y+2.62,13.));q=U(q,vec2(max(length((P-vec3(0,-2.6,1.6)).xz/vec2(2.6,1.5))-1.,abs(P.y+2.6)-.05)*.8,10.));q=U(q,vec2(min(el(P-vec3(-.55,-2.42,3.2),vec3(.24,.17,.42)),el(P-vec3(.1,-2.42,3.3),vec3(.24,.17,.42))),18.));
  q=U(q,vec2(el(P-vec3(-1.02,.22,.52),vec3(.25,.21,.2)),1.));q=U(q,vec2(el(P-vec3(1.02,.22,.52),vec3(.25,.21,.2)),1.));
 }else{
  q=vec2(P.y+1.9,13.);q=U(q,vec2(P.z+2.4,8.));
  vec3 D=P-vec3(0,.65,0);float sh=.05*sin(T*1.5);D.xz*=rt(-.12*lk.x);if(length(D-vec3(0,-.6,0))<3.){
   float b=el(D-vec3(0,-1.75,0),vec3(1.02,1.12,.85));q=U(q,vec2(b,11.));q=U(q,vec2(el(D-vec3(-.45,-2.5,.3),vec3(.34,.17,.5)),4.));q=U(q,vec2(el(D-vec3(.45,-2.5,.3),vec3(.34,.17,.5)),4.));
   vec3 H=D-vec3(0,.02+sq,0);H.xy*=rt(sh);float s=el(H,vec3(1.02,.92,.88));s=sm(s,el(H-vec3(0,-.45,.12),vec3(.98,.55,.80)),.25);s=min(s,el(H-vec3(-1.02,-.1,0),vec3(.17,.24,.17)));s=min(s,el(H-vec3(1.02,-.1,0),vec3(.17,.24,.17)));vec2 f=vec2(s,1.);f=U(f,vec2(el(H-vec3(0,-.62,.83),vec3(.20,.03+.17*mo,.12)),9.));f=U(f,vec2(el(H-vec3(0,-.13,.98),vec3(.21,.2,.2)),16.));
   f=U(f,vec2(min(cap(H,vec3(-.03,-.36,.98),vec3(-.42,-.44,.84),.11),cap(H,vec3(.03,-.36,.98),vec3(.42,-.44,.84),.11)),2.));f=U(f,vec2(min(el(H-vec3(-.93,.2,-.1),vec3(.2,.33,.5)),el(H-vec3(.93,.2,-.1),vec3(.2,.33,.5))),2.));f=U(f,vec2(cap(H,vec3(-.1,.9,.1),vec3(.18,1.16,.1),.07),2.));f=face(H,f,.13,.2,.33);
   for(int i=-1;i<2;i+=2){f=U(f,vec2(tor(H-vec3(float(i)*.35,.12,1.10),vec2(.29,.045)),10.));vec3 t=H-vec3(float(i)*.35,.80,.62);t.yz*=rt(.62);f=U(f,vec2(tor(t,vec2(.27,.05)),15.));}f=U(f,vec2(cap(H,vec3(-.07,.14,1.12),vec3(.07,.14,1.12),.04),10.));f=U(f,vec2(cap(H,vec3(-.07,.82,.66),vec3(.07,.82,.66),.045),15.));q=U(q,f);
   vec3 hl=mix(vec3(-1.25,-1.95,.25),vec3(-.72,.02,1.12),pull),hr=vec3(1.28,-1.75+.12*sin(T*3.),.3);q=U(q,vec2(cap(D,vec3(-.82,-1.15,0),mix((vec3(-.82,-1.15,0)+hl)*.5+vec3(-.25,0,.1),vec3(-1.25,-.9,.7),pull),.19),11.));q=U(q,vec2(cap(D,mix((vec3(-.82,-1.15,0)+hl)*.5+vec3(-.25,0,.1),vec3(-1.25,-.9,.7),pull),hl,.17),11.));q=U(q,vec2(cap(D,vec3(.82,-1.15,0),hr,.18),11.));q=U(q,vec2(length(D-hl)-.23,1.));q=U(q,vec2(length(D-hr)-.23,1.));}
  q=U(q,vec2(bx(P-vec3(6.05,1.2,0),vec3(.28,3.4,1.6),.08),6.));
  vec3 G=P-vec3(4.55+bump,-.05,0);if(length(G)<3.){G.xy*=rt(.10*bump);
   q=U(q,vec2(el(G-vec3(0,-1.05,0),vec3(.86,.92,.72)),15.));vec3 H=G-vec3(.08,.35,0);H.xz*=rt(-.75);float s=el(H,vec3(.82,.76,.72));s=sm(s,length(H-vec3(0,-.12,.75))-.12,.06);vec2 f=vec2(s,1.);f=U(f,vec2(el(H-vec3(0,-.40,.62),vec3(.16,.03+.15*mo2,.10)),9.));float hr=el(H-vec3(0,.28,-.2),vec3(.92,.68,.72));hr=min(hr,length(H-vec3(0,1.02,-.2))-.33);for(int i=0;i<5;i++){float k=float(i)-2.;hr=sm(hr,length(H-vec3(k*.33,.60-.07*k*k,.38-.04*k*k))-.21,.08);}f=U(f,vec2(hr,12.));
   for(int i=-1;i<2;i+=2){f=U(f,vec2(cap(H,vec3(float(i)*.27-.13,.05,.70),vec3(float(i)*.27+.13,.03,.70),.035),4.));}q=U(q,f);
   q=U(q,vec2(cap(G,vec3(.55,-.6,.4),vec3(1.12,-.35+.1*sin(T*5.),.45),.15),15.));q=U(q,vec2(length(G-vec3(1.15,-.33+.1*sin(T*5.),.45))-.18,1.));q=U(q,vec2(cap(G,vec3(-.6,-.6,.35),vec3(-.95,-1.2,.45),.15),15.));}
 }
 if(S==0&&q.x<.12)q.x+=.016*(n(P*9.+seed)-.5)+.007*(n(P*31.+seed*2.)-.5);return q;}
vec3 colr(float i,vec3 P){if(i<1.5)return S==0?vec3(.86,.56,.36):vec3(.95,.62,.42);if(i<2.5)return vec3(.16,.09,.10);if(i<3.5)return vec3(.97,.95,.9);if(i<4.5)return vec3(.05,.04,.07);if(i<5.5)return mix(vec3(.91,.34,.25),vec3(.97,.70,.17),step(.5,fract((P.x+P.y*.15)*1.1)));if(i<6.5)return S==0?vec3(.62,.37,.22):vec3(.95,.78,.45);if(i<7.5)return vec3(.95,.92,.86);if(i<8.5)return S==0?vec3(.31,.64,.65):vec3(1.,.55,.38);if(i<9.5)return vec3(.35,.07,.10);if(i<10.5)return vec3(.98,.73,.14);if(i<11.5)return vec3(.10,.62,.62);if(i<12.5)return vec3(.86,.84,.84);if(i<13.5)return S==0?vec3(.80,.52,.33):vec3(1.,.72,.42);if(i<15.5)return vec3(.42,.28,.72);if(i<16.5)return vec3(.96,.45,.36);if(i>17.5)return vec3(.95,.55,.6);float d=.5+.5*cos(day*12.566);return mix(vec3(.10,.12,.32),vec3(.55,.83,.95),d);}
void main(){vec2 u=(gl_FragCoord.xy*2.-R)/R.x;vec3 o=S==0?vec3(0.,1.35,8.6):vec3(camx,.6,9.1),t=S==0?vec3(0.,.75,0.):vec3(camx,.0,0.);vec3 f=normalize(t-o),r=normalize(cross(f,vec3(0,1,0))),v=cross(r,f);vec3 d=normalize(f*3.3+u.x*r+u.y*v);
 float s=2.;vec2 q;for(int i=0;i<110;i++){q=map(o+d*s);if(q.x<.004*s*.3||s>16.)break;s+=q.x*(S==0?.72:.85);}
 vec3 P=o+d*s;vec2 e=vec2(.006,0);vec3 N=normalize(vec3(map(P+e.xyy).x-map(P-e.xyy).x,map(P+e.yxy).x-map(P-e.yxy).x,map(P+e.yyx).x-map(P-e.yyx).x));
 vec3 L=S==0?normalize(vec3(-.55,.85,.75)):normalize(vec3(-.42,.62,1.05)),L2=normalize(vec3(.8,.25,.5));float sh=1.,k=.08;for(int i=0;i<18;i++){float a=map(P+N*.03+L*k).x;sh=min(sh,7.*a/k);k+=clamp(a,.06,.4);if(sh<.02||k>5.)break;}sh=clamp(sh,0.,1.);float ao=0.;for(int i=1;i<5;i++){float a=.09*float(i);ao+=(a-map(P+N*a).x)/pow(2.,float(i));}ao=clamp(1.-1.9*ao,0.,1.);
 vec3 c=colr(q.y,P);if(S==1&&q.y==8.)c=mix(c,c*1.09,smoothstep(.48,.5,abs(fract(P.x*.6)-.5)*2.));float df=clamp(dot(N,L)*.75+.25,0.,1.);float nl=max(dot(N,L),0.);vec3 H=normalize(L-d);float sp=S==0?pow(max(dot(N,H),0.),14.)*.13:pow(max(dot(N,H),0.),90.)*.85+pow(max(dot(N,H),0.),12.)*.10;if(q.y==8.||q.y==13.||q.y==17.)sp*=.15;if(q.y==3.||q.y==4.)sp+=pow(max(dot(N,H),0.),70.)*.9;float fr=pow(1.-max(dot(N,-d),0.),3.);
 vec3 I=vec3(1.18,1.05,.90)*df*mix(.35,1.,sh)+vec3(.30,.38,.52)*(.6+.4*N.y)*ao+vec3(.35,.22,.18)*max(dot(N,L2),0.)*.6;vec3 X=c*I*mix(.55,1.,ao)+c*c*.10+sp*sh*vec3(1.,.96,.9)+fr*(S==0?.06:.20)*vec3(1.,.95,.9)*(q.y==8.?0.:1.);if(S==0){float dd=.5+.5*cos(day*12.566);X*=mix(vec3(.55,.62,.95),vec3(1.),mix(1.,dd,step(.001,day)*step(day,.999)));if(q.y==17.)X=c;}
 X=X/(1.+.18*X);X=pow(clamp(X,0.,1.),vec3(.86));O=vec4(X,1.);}'''
GL = {}
def march(sc, w=540, h=960, **u):
    if not GL: c = moderngl.create_standalone_context(backend='egl'); p = c.program(vertex_shader=VS, fragment_shader=FS); GL.update(c=c, p=p, v=c.vertex_array(p, [(c.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()), '2f', 'p')]), f=c.simple_framebuffer((w, h), 3)); GL['f'].use()
    p = GL['p']; base = dict(T=0, mo=0, lid=1, beard=0, day=0, seed=0, camx=0, brow=0, sq=0, bump=0, mo2=0, pull=0, lk=(0, 0)); p['R'] = (w, h); p['S'] = sc
    for k, v in {**base, **u}.items():
        if k in p: p[k].value = v
    GL['v'].render(); a = np.frombuffer(GL['f'].read(components=3), np.uint8).reshape(h, w, 3)[::-1, :, ::-1]; return cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
# 02
s, e = starts('02', (.5, .3, 1.75, .35)); V2 = Voice('02', s); JA, JB = s[1] + D['02_1'] + .15, s[2] - .15; T2 = e + 1.2; s2 = s
def draw2(t, k):
    day = ease((t - JA) / (JB - JA)) if t > JA else 0; g = max(V2.env(1, t), V2.env(3, t)); talk = s2[1] - .15 < t < JA or t > s2[3] - .15 and t < e + .15; lid = (.62 if t < JA else .55) if talk or s2[0] + .8 < t < s2[1] or s2[2] + .5 < t < s2[3] else .02
    im = march(0, T=t, mo=g if talk else .12 + .10 * math.sin(t * 3) * (not talk), lid=lid, beard=ease((t - JA - .2) / (JB - JA - .3)) if t > JA else 0, day=day if t < JB else 1, seed=float(k * 3 % 5) * 7.7, lk=(-.6, .3) if talk else (0, 0), brow=.6 if talk else 0, sq=.05 * g + .02 * math.sin(t * 2.2))
    if s2[0] - .1 < t < s2[0] + 1.5 or s2[2] - .1 < t < s2[2] + 1.1: q = min(1, spr(t, (s2[0] if t < JA else s2[2]) - .1, 3, .5)); im = text(im, 'MAA!', 200, 470, 84 * q, (1, .97, .9), 'Baloo 2', stroke=14, sc=(.2, .1, .1), rot=-.12, bold=True) if 0 else im
    if JA + .1 < t < JB: im = text(im, '40 saal baad...', 540, 420, 96, (1, .97, .88), 'Baloo 2', stroke=18, sc=(.18, .10, .14), bold=True)
    return im
reg('02', '3D CLAY', T2, draw2, V2, ['Beta, utha kya?', 'Paanch minute!', 'AB utha?', 'Bas... do minute.'], dict(font='Baloo 2', col='4A2C2A', box='FFF3DC'), [(JA, 'whoosh', .6), (JA + .5, 'ding', .3), (JB - .3, 'ding', .3), (e + .1, 'sad', .3)], 'waltz', 3)
# 14
s, e = starts('14', (.4, .2, .35, .95)); V14 = Voice('14', s); PAN = s[2] + D['14_2'] + .12; T14 = e + 1.2; s14 = s
def draw14(t, k):
    p = ease((t - PAN) / .7); g = max(V14.env(0, t), V14.env(2, t)); up = s14[1] + .4 < t < s14[2] - .05; pull = seg(t, s14[2] + .35, s14[2] + .7); hit = PAN + .55; b = -.35 + .42 * abs(math.sin(max(0, t - hit) * 4.2)) if t < s14[3] - .1 else -.12 + .03 * math.sin(t * 9)
    return march(1, T=t, mo=g, camx=lerp(0, 4.55, p), lid=1 if t > s14[1] else .8, lk=(math.sin(t * 5) * .9, 0) if t < s14[1] else (0, 1) if up else (.2, -.2), brow=-.6 if t < s14[1] else .5, pull=pull, bump=b, mo2=V14.env(3, t), sq=.03 * math.sin(t * 7) * g)
reg('14', '3D VINYL TOYS', T14, draw14, V14, ['WHERE are my glasses?!', 'On your head!', '...Then whose are THESE?', 'Who moved the WALL?'], dict(font='Fredoka', col='FFFFFF', box='4B3192'), [(s[1] + .3, 'pop', .4), (s[2] + .5, 'boing', .4), (PAN, 'whoosh', .5), (PAN + .62, 'thud', .9), (PAN + 1.35, 'thud', .7)], 'sneak', 2)
if __name__ == '__main__': exec(open('scenes.py').read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'))
