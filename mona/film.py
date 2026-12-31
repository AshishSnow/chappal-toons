"""The Mona Lisa theft: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/mona']
from props import *; import geo
S=Show('/home/claude/ink/mona'); at_=S.at; shot=S.shot
# ------------------------------------------------------------ staging helpers
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,74))
        line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def cu(kind,xw,xt,dyw=0,dyt=0,s=1.,**k): man(kind,X(xw,xt),X(1660+dyw,2140+dyt),X(1.5,1.62)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.72,st=.86,yw=980,yt=1520,sh=True,**k): x,y,s=X(xw,xt),X(yw,yt),X(sw*.84,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def tp(): return S.talk(S.now)
def rel(k,w=None,o=0.): return at_(k,w,o)-S.T0
def stick(q,x,y,r,k,col=(255,250,234),tc=IN,z=None):
    if k<=.02: return
    z=z or X(66,60); m=F('head',z).measureText(q)
    with at(x,y,k,r): card(0,0,m+70,z*1.75,1,0,col); text(q,0,z*.36,z,tc,'head')
def pop(t,a): return back((t-a)/.22) if t>a else 0.
def xout(x,y,q,u,col=(226,56,56)): u>0 and [line([(x-q*u,y-q*u*s_),(x+q*u,y+q*u*s_)],w,c_) for s_ in(-1,1) for w,c_ in((50,IN),(30,col))]
WAVE=lambda T,i=0:dict(hl=(-190,-190+46*math.sin(T*10+i)),hr=(190,-190-46*math.sin(T*10+i)),al=-110,ar=-70)
SHRUG=dict(hl=(-210,0),hr=(210,0),al=-110,ar=-70)
CROSS=dict(hl=(-60,90),hr=(60,90),pl='fist',pr='fist')
def shake(t,a,m=22,w=60,d=9): v=t-a; return m*math.exp(-d*v)*math.sin(v*w) if v>0 else 0
W_=lambda:X((960,330),(540,790)); K_=lambda:X(.84,1.15)            # her place on the wall
def wall(mood='smile',look=(0,0),gone=False,dx=0,dy=0,r=0,**k):
    S.bg('salon',z=1.04); x,y=W_(); hooks(x,y,K_()) if gone else mona(x+dx,y+dy,K_(),r,look,mood,2,t=S.now,**k)
def hold(**m): return dict(hl=(-150,130),hr=(150,130),pl='fist',pr='fist',al=0,ar=180,held=lambda a,b:mona(0,-340,.80,0,fr=0,t=S.now,**m))
def bulge(peek=False,look=(0,0),eyes=1.):
    """a very flat, very square belly under the smock"""
    def f():
        shp(sm([(-150,-560),(0,-572),(150,-560),(158,-380),(152,-196),(0,-186),(-152,-196),(-158,-380)]),SMK,8,.10); [line([(q*128,-540),(q*134,-214)],4.5,(176,172,186)) for q in(-1,1)]; [shp(ell(6,-250+i*40,8,8),(206,200,196),4.5,0) for i in range(1)]
        if peek:
            p=sm([(-92,-440),(0,-490),(92,-440),(0,-392)]); G.c.save(); G.c.clipPath(p,True); mona(0,-262,1.9*.98,0,look,'smile',0,t=S.now,eyes=eyes); G.c.restore(); ink(p,8)
    return f
# maps
PAR=(2.34,48.86); FLO=(11.25,43.77)
CF=dict(E=((7.4,46.6,24),(6.9,44.7,14.2)),W=((-20,38,150),(-8,40,80)))
_M={}
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/mona_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L,z=1.,c0=None,pts=(),lit=()):
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5; [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L: p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(WH)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(74,70)/w)
    G.c=g0; c.restore(); return E
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T):
    wall(gone=True); ff('gard',1420,800,.90,.90,1060,1600,yaw=-.1,look=(0,0),mth='smile',eyes=.95,brow=-.2,hl=(-190,90),hr=(190,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); rope(X(1010,1560),X(560,60),X(1130,560)); S.title("SHE'S GONE.",t,-.3,99,YEL,z=X(170,170),x=X(420,540),y=X(560,430),mw=X(560,920))
@shot('a1','And',-.05)
def a1(t,d,T): S.bg('salon',z=1.35,blur=5); b=rel('a1','one',-.1); cu('gard',X(1220,540),540,80,190,s=.94,yaw=-.1,look=(-.1,0),mth='smirk',brow=-.4,eyes=1.,hl=(-120,120),hr=(235,-150) if t>b else (120,120),pr='point',ar=-85); S.title('ONE JOB',t,b,99,WH,z=X(170,170),x=X(480,540),y=X(480,440))
@shot('a2')
def a2(t,d,T): b=rel('a2','paintings',-.1); wall(gone=True); ff('gard',470,200,.90,.80,1060,1600,yaw=.0,look=(0,0),mth='grin',eyes=1.05,hl=(-120,120),hr=(230,-60),pr='thumb',ar=0); xout(*W_(),X(150,190),min(1,max(0,(t-b)/.15))); S.title("DON'T LOSE THE PAINTINGS",t,.05,99,YEL,z=X(110,76),x=X(1240,540),y=X(780,400),mw=X(1100,920))
@shot('a3',cap=False)
def a3(t,d,T): S.bg('salon',z=1.35,blur=5,x=-60); cu('bero',X(780,540),540,90,200,s=.95,yaw=.3,look=(.6,0),talk=tp(),mth='flat',up=.6,brow=.5,eyes=1.15,hl=(-120,110),hr=(240,70),pr='open',ar=-30); say('Excuse me.|Where is the|Mona Lisa?',X(1440,540),X(500,430),t,.0,z=X(92,92),tail=X((-190,40),(0,30)))
@shot('a4',cap=False)
def a4(t,d,T): b=rel('a4',"She's",-.05); S.bg('salon',z=1.35,blur=5,x=60); cu('gard',X(1180,540),540,100,220,s=.92,yaw=-.2,look=(-.4,0),talk=tp(),mth='flat',up=.3,eyes=.7,hl=(-230,-10),pl='flat',al=-150,hr=(130,110)); say('Relax.' if t<b else "She's with the|photographers.",X(470,540),X(430,420),t,0 if t<b else b,z=X(120,140) if t<b else X(84,96),tail=X((190,60),(0,40)))
@shot('a5')
def a5(t,d,T):
    S.bg('studio',z=1.06); b=rel('a5','not',.1); camera(X(480,250),X(1000,1540),X(1.0,.95),T,max(0,1-abs(t-b)*4)); ff('pho',X(1130,640) if G.W>G.H else 640,700,.90,.88,1040,1590,yaw=0,look=(0,0),mth='flat',up=.8,eyes=1.2,**SHRUG); S.title('NOPE.',t,b,99,RED,z=X(170,170),x=X(1130,640),y=X(230,400))
@shot('a5',"She's",.0)
def a5b(t,d,T): b=rel('a5','more',-.1); q=shake(t,.05); S.bg('salon',z=1.24); hooks(X(960,540)+q,X(470,800),X(1.45,1.65)); clk=t; S.title('MORE THAN A DAY',t,b,99,YEL,z=X(130,104),y=X(970,390)) if G.W<G.H else (S.title('MORE THAN',t,b,99,YEL,z=130,x=330,y=480,mw=520),S.title('A DAY',t,b+.12,99,YEL,z=150,x=1590,y=490,mw=520))
@shot('a5','nobody',-.25)
def a5c(t,d,T): wall(gone=True); [ff(q,xw+f*170*t,xt+f*100*t,.84,.76,1050+i*10,1590+i*20,yaw=f*.65,walk=T*1.5+i*.4,look=(f*.6,.1),mth='smile',eyes=.95) for i,(q,xw,xt,f) in enumerate((('v1',330,170,1),('v3',1640,900,-1)))]; S.title('NOBODY NOTICED',t,.2,99,WH,z=X(130,110),y=X(970,390)) if G.W<G.H else S.title('NOBODY NOTICED',t,.2,99,WH,z=120,y=650)
@shot('a6')
def a6(t,d,T): b=rel('a6','not',-.1); wall('smile' if t<b else 'mad',(0,0) if t<b else (.7*math.sin(T*3),0)); ff('v4',450,220,.84,.76,1050,1610,yaw=-.6,look=(-.8,-.5),mth='o',eyes=1.1,hl=(-300,-50),pl='point',al=180); ff('v2',1480,880,.84,.76,1050,1610,yaw=.6,look=(.8,-.5),mth='smile',eyes=1.05); S.title('NOT EVEN FAMOUS',t,b,99,YEL,z=X(110,100),y=X(690,390))
@shot('a6','One',-.05)
def a6b(t,d,T): b=rel('a6','accident',-.4); g=rel('a6','change',-.2); S.bg('rayb' if t<b else 'rayo',z=1.1); cu('vin',X(1150,540),540,110,260,s=.96,yaw=-.1,look=(-.5 if (T*.8)%1<.5 else .5,0) if t<b else (0,0),mth='smirk' if t<b else 'flat',brow=-.5 if t<b else .8,eyes=.9 if t<b else 1.35,hl=(-60,10) if t<b else (-190,-20),hr=(120,120),pl='fist',al=-50 if t<b else -120); S.title('THIS GUY',t,.2,b,WH,z=X(150,160),x=X(430,540),y=X(470,410)); S.title('BY ACCIDENT',t,b,99,YEL,z=X(150,140),x=X(430,540),y=X(470,410),mw=X(660,920))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): S.bg('hall',z=1.1); b=rel('b1','handyman',-.15); ff('vin',1160,540,.94,.92,1050,1590,yaw=.1,look=(.1,0),mth='grin' if t>b else 'smile',eyes=1.05,hr=(200,-90) if t>b else (130,220),pr='fist',ar=-80,hold_r=(lambda a,q,c_:driver(a,q-30,.8,-86)) if t>b else None,hl=(-130,220)); S.title('VINCENZO',t,.35,99,YEL,z=X(150,130),x=X(480,540),y=X(400,300),mw=X(720,900)); S.title('PERUGGIA',t,.6,99,YEL,z=X(150,130),x=X(480,540),y=X(560,430),mw=X(720,900))
@shot('b1','used',-.15)
def b1b(t,d,T): b=rel('b1','glass',-.2); wall('flat',(-.8,.2),glass=t>b); ff('vin',500,230,.88,.80,1050,1600,yaw=.6,look=(.9,-.4),mth='smile',hr=(250,-90+14*math.sin(T*14)),pr='fist',ar=-10,hold_r=lambda a,q,c_:driver(a+40,q,.7,-10),hl=(-120,120)); S.title('GLASS MAN',t,.3,99,WH,z=X(140,140),y=X(860,390)) if G.W<G.H else S.title('GLASS MAN',t,.3,99,WH,z=130,x=1500,y=880,mw=700)
@shot('b2')
def b2(t,d,T): b=rel('b2','So',-.05); S.bg('salon',z=1.3,blur=4); mona(X(960,540),X(560,900),X(1.7,1.95),0,(.8 if t>b else 0,.7 if t>b else 0),'smile' if t<b else 'o',2,t=T,glass=True); t>b and driver(X(1420,960),X(860,1330),X(1.6,1.3),205+8*math.sin(T*9)); S.title('INCLUDING HERS',t,.0,b,WH,z=X(120,110),y=X(140,330)) if G.W<G.H else stick('HERS TOO',360,420,-6,pop(t,.0)*(t<b),z=100); t>b and stick('HE BUILT THIS',X(390,540),X(420,330),-5,pop(t,b+.5),z=X(80,90))
@shot('b3')
def b3(t,d,T): b=rel('b3','closed',-.1); S.bg('courty',z=1.08); BP.calen(X(960,540),X(430,760),X(1.7,1.7)*pop(t,.05),'AUGUST','21',-4); S.title('MONDAY, 1911',t,.15,b,WH,z=X(130,120),y=X(150,360)); S.title('CLOSED',t,b,99,RED,z=X(160,160),y=X(150,380)); ff('gard',1560,850,.80,.74,1050,1610,yaw=-.2,look=(-.3,0),mth='smile',eyes=.12,tilt=8,breath=2.)
@shot('b3',"He's",-.05)
def b3b(t,d,T): b=rel('b3','just',-.1); S.bg('courty',z=1.12,x=-40); [ff(q,xw+80*t,xt+46*t,.88,.80,1050+i%2*16,1590+i%2*30,yaw=.55,walk=T*1.5+i*.33,look=(.7,0) if q!='vin' else (0,0),mth='smile' if q!='vin' else 'smirk',brow=0 if q!='vin' else -.5) for i,(q,xw,xt) in enumerate((('w1',250,60),('vin',760,420),('w2',1270,800)))]; S.title('WHITE SMOCK',t,.35,b,WH,z=X(130,120),y=X(160,370)); S.title('BLENDS RIGHT IN',t,b,99,YEL,z=X(130,104),y=X(160,370))
@shot('b4')
def b4(t,d,T):
    r_=rel('b4','right',-.15); g=rel('b4','And',-.05); L=rel('b4','lifts',-.05); u=eo((t-L)/.35); s=0 if t>g else (-1 if t<r_ else 1); x,y=W_(); S.bg('salon',z=1.04); t>L and hooks(x,y,K_())
    ff('vin',560,170,.90,.82,1050,1590,yaw=.6 if t>g else s*.6,look=(.8,-.4) if t>g else (s*.95,0),mth='flat' if t<g else 'teeth',eyes=1.2 if t<g else 1.,sweat=t<g,brow=.4 if t<g else -.5,hl=(-130,200) if t<g else (120,-60),hr=(130,200) if t<g else (270,20)); mona(x-X(150,-90)*u,y+(X(130,260)*u),K_()*(1-.10*u),-9*u,(0,0) if t<g else (-.8,.3),'smile' if t<L else 'o',2,t=T,glass=True); S.title('LEFT...',t,.2,r_,WH,z=X(130,140),y=X(860,400),x=X(1420,540)); S.title('RIGHT...',t,r_,g,WH,z=X(130,140),y=X(860,400),x=X(1420,540)); S.title('YOINK.',t,L,99,YEL,z=X(170,190),y=X(860,410),x=X(1420,540))
@shot('b5',cap=False)
def b5(t,d,T): S.bg('stair',z=1.3,blur=5,x=20*math.sin(T*6)); mona(X(760,540),X(600,1010)+10*math.sin(T*9),X(2.2,2.35),-5+2*math.sin(T*5),(.5,-.3),'flat',2,talk=tp(),t=T); say('Excuse me.|Have we met?',X(1520,540),X(460,310),t,0,z=X(96,96),tail=X((-190,30),(0,30)))
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T):
    a=rel('c1','glass',-.2); b=rel('c1','frame',-.2); S.bg('stair',z=1.06); u=eo((t-b)/.4); x,y=X(960,650),X(700,1130); ff('vin',480,180,.88,.82,1060,1600,yaw=.6,look=(.8,.3),mth='teeth',brow=-.4,sweat=True,hr=(250,70+12*math.sin(T*16)),pr='fist',ar=0,hold_r=lambda q,w,c_:driver(q+30,w,.7,0),hl=(-110,120)); mona(x,y,X(.95,1.12),0,(-.6,-.2),'o' if t>a else 'flat',0 if t>b else 2,t=T,glass=t<a)
    if a<t<a+.7: v=(t-a)/.7; G.c.drawRect(R(x-150+v*X(500,300),y-230-v*600,300,430),P((210,240,250),190*(1-v))); ink(rr(x-150+v*X(500,300),y-230-v*600,300,430,3),6,(120,160,180))
    t>b and empty_frame(x+X(520,210)*u,y+X(60,120)*u,X(.90,.90),14*u,False); S.title('GLASS: OFF',t,a,b,WH,z=X(130,130),y=X(150,360)); S.title('FRAME: OFF',t,b,99,YEL,z=X(130,130),y=X(150,360))
@shot('c1','Now',-.05)
def c1b(t,d,T):
    b=rel('c1','hidden',-.1); S.bg('stair',z=1.12,x=30); kw=hold(look=(0,-.8),mood='flat') if t<b else dict(front=bulge(),hl=(-215,130),hr=(215,130),pl='flat',pr='flat',al=20,ar=160); ff('vin',960,540,.96,.96,1050,1590,yaw=0,look=(0,.7) if t<b else ((-.8 if (T*1.1)%1<.5 else .8),0),mth='smile' if t<b else 'flat',eyes=1. if t<b else 1.2,**kw); S.title('JUST A BOARD',t,.2,b,WH,z=X(130,130),x=X(420,540),y=X(400,360),mw=X(620,920)); S.title('TOTALLY NORMAL',t,b,99,YEL,z=X(130,120),x=X(420,540),y=X(400,360),mw=X(640,920))
@shot('c2')
def c2(t,d,T): b=rel('c2','locked',-.1); S.bg('hall',z=1.05); j=6*math.sin(T*40) if t>b-.5 else 0; door(X(1240,690)+j*.4,X(945,1650),X(.94,1.22)); ff('vin',760,300,.88,.88,1050,1690,yaw=.6,look=(.9,0),mth='smile' if t<b else 'teeth',brow=0 if t<b else .6,front=bulge(),hr=(270+j,40),pr='fist',ar=0,hl=(-190,130)); S.title('LOCKED',t,b,99,RED,z=X(170,180),x=X(420,540),y=X(300,380))
@shot('c3')
def c3(t,d,T): b=rel('c3','doorknob',-.15); S.bg('hall',z=1.3,blur=3); door(X(1100,640),X(1700,2300),X(2.1,2.3),0,t<b); kx,ky=X(1100,640)-160*X(2.1,2.3),X(1700,2300)-445*X(2.1,2.3); t<b and driver(kx-X(330,250),ky,X(1.5,1.2),6*math.sin(T*14)); t>b and knob_(kx-X(140,30)*eo((t-b)/.3),ky+X(560,520)*(t-b)**2*1.6,X(1.9,1.9),t*200); S.title('OFF IT COMES',t,b,99,WH,z=X(130,120),x=X(480,540),y=X(210,380),mw=X(760,900))
@shot('c3','And',-.05)
def c3b(t,d,T): b=rel('c3','no',-.1); S.bg('hall',z=1.05); door(X(1240,690),X(945,1650),X(.94,1.22),0,False); ff('vin',760,290,.88,.88,1050,1690,yaw=.35,look=(.9,0) if t<b else (.2,.4),mth='flat',brow=.7,eyes=1.2,front=bulge(),hr=(255,10),pr='open',ar=-80,hl=(-190,130),held=lambda a,q:knob_(q[0]+8,q[1]-66,1.1,90)); S.title('STILL LOCKED',t,.1,b,WH,z=X(130,130),x=X(430,540),y=X(250,340),mw=X(700,920)); S.title('NOW NO KNOB',t,b,99,YEL,z=X(130,130),x=X(430,540),y=X(250,340),mw=X(700,920))
@shot('c4',cap=False)
def c4(t,d,T): S.bg('hall',z=1.35,blur=5); cu('vin',X(1050,540),540,110,260,s=.94,yaw=0,look=(-.3,.6) if t<.5 else (0,0),talk=tp(),mth='flat',up=.7,brow=.6,eyes=1.15,hl=(-300,-60),pl='open',al=-100,hr=(120,110),hold_l=lambda a,q,c_:knob_(a,q-60,.9,90)); say('Huh.',X(1560,540),X(430,420),t,0,z=X(170,180),tail=X((-190,40),(0,30)))
@shot('c5')
def c5(t,d,T): b=rel('c5','somebody',-.1); S.bg('hall',z=1.12,x=40); u=eo((t-b)/1.3); ff('shad',lerp(-260,420,u),lerp(-260,240,u),1.06,.98,1050,1590,yaw=.4,walk=T*1.2 if u<.97 else None,eyes=.1); ff('vin',1180,730,.94,.92,1050,1590,yaw=.35 if t<b+.6 else 0,look=(.5,0) if t<b+.6 else (-1,0),mth='flat' if t<b else 'wobble',eyes=1. if t<b else 1.45,brow=.9,sweat=t>b,shiver=2 if t>b else 0,front=bulge(True,(-.9,0)) if t>b+.4 else bulge(),hl=(-200,130),hr=(200,130),pl='flat',pr='flat',al=20,ar=160); S.title('UH-OH.',t,b+.5,99,YEL,z=X(170,170),x=X(960,540),y=X(170,350))
@shot('c6')
def c6(t,d,T): b=rel('c6','key',-.45); S.bg('hall',z=1.35,blur=5); cu('plum',X(840,540),540,90,220,s=.94,yaw=.15,look=(.2,0),mth='smile' if t<b else 'grin',eyes=1.,hl=(-130,110),hr=(130,110) if t<b else (290,-110),pr='fist',ar=-80,hold_r=(lambda a,q,c_:key_(a+4,q-90,.95,-80)) if t>b else None); S.title('A PLUMBER',t,.2,b,WH,z=X(150,150),x=X(1500,540),y=X(340,400),mw=X(640,920)); S.title('WITH A KEY',t,b,99,YEL,z=X(150,150),x=X(1500,540),y=X(340,400),mw=X(640,920))
@shot('c7',cap=False)
def c7(t,d,T): b=rel('c7','Here',-.05); S.bg('hall',z=1.05); door(X(1420,830),X(945,1650),X(.94,1.1),0,False); ff('vin',1010,590,.86,.80,1050,1690,yaw=-.35,look=(-.7,0),mth='teeth',eyes=1.35,sweat=True,front=bulge(),hl=(-180,150),hr=(180,150),pl='flat',pr='flat',al=20,ar=160,hold_r=lambda a,q,c_:knob_(a+30,q+20,.6,20)); ff('plum',500,210,.92,.84,1050,1690,yaw=.45,look=(.8,0),talk=tp(),mth='smile',hr=(130,110) if t<b else (270,60),pr='fist',ar=-10,hold_r=(lambda a,q,c_:key_(a+50,q,.7,0)) if t>b else None,hl=(-130,110)); say('Stuck, huh?' if t<b else 'Here you go, pal.',X(500,340),X(200,560),t,0 if t<b else b,z=X(96,96),tail=X((0,40),(-60,70)))
@shot('c8')
def c8(t,d,T): b=rel('c8','door',-.2); u=eio((t-b)/.5); S.bg('hall',z=1.05); u>.1 and glow(X(1240,620),X(520,1000),X(700,700),(255,246,200),220*u); door(X(1240,620),X(945,1650),X(.94,1.2),u,False); ff('plum',1660,930,.88,.78,1060,1710,yaw=-.4,look=(-.7,0),mth='grin',hl=(-240,-20),pl='open',al=170,hr=(130,110)); ff('vin',700,230,.86,.82,1060,1710,yaw=.6,look=(.9,0),mth='gasp' if u>.5 else 'flat',eyes=1.35,up=.6,front=bulge(),hl=(-190,150),hr=(190,150),pl='flat',pr='flat',al=20,ar=160); S.title('THANKS, BUDDY',t,b+.3,99,WH,z=X(120,110),x=X(480,540),y=X(200,330),mw=X(760,900))
@shot('c8','And',-.05)
def c8b(t,d,T): S.bg('courty',z=1.08); u=t/d; ff('vin',lerp(560,1380,u),lerp(280,760,u),.90,.86,1050,1590,yaw=.6,walk=T*1.7,look=(.7,0),mth='smirk',brow=-.5,eyes=.9,front=bulge(True,(.8*math.sin(T*3),-.3)),hl=(-190,130),hr=(190,130),pl='flat',pr='flat',al=20,ar=160); S.title('OUT THE DOOR',t,rel('c8','outside',-.2),99,YEL,z=X(140,124),y=X(170,360))
@shot('c9',cap=False)
def c9(t,d,T):
    S.bg('courty',z=1.5,blur=6); s=X(2.6,2.7); x,y=X(1180,540),X(1770,2140); man('vin',x,y,s,T,yaw=0,legs=False,mth='smirk',brow=-.4,hl=(-215,130),hr=(215,130),pl='flat',pr='flat',al=20,ar=160,front=bulge(True,(.5*math.sin(T*2),-.4))); say('Ooh.|Fresh air.',X(400,540),X(480,1560),t,0,z=X(120,130),tail=X((200,40),(0,0)))
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T): wall(gone=True); u=eo(t/1.2); ff('bero',lerp(-100,520,u),lerp(-100,300,u),.90,.86,1050,1590,yaw=.6,walk=T*1.8 if u<.97 else None,look=(.7,0),mth='smile',hr=(150,60),pr='fist',ar=-60,hold_r=lambda a,q,c_:tube([(a-10,q+60),(a+30,q-130)],13,(206,150,90),6),hl=(-120,130)); easel(X(1450,850),X(1050,1600),X(.95,.90)); S.title('TUESDAY',t,.2,99,WH,z=X(150,160),x=X(1460,540),y=X(330,390) if G.H>G.W else 230)
@shot('d1','He',-.05)
def d1b(t,d,T):
    a=rel('d1','four',-.1); S.bg('salon',z=1.24); hooks(X(1080,540),X(450,820),X(1.45,1.7)); t>a and [stick(str(i+1),X(1080,540)+q*X(330,300),X(450,820)+z*X(200,250),(-6,5,4,-5)[i],pop(t,a+i*.13),z=X(80,84)) for i,(q,z) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1)))]; man('bero',X(330,540),X(1800,2540),X(1.25,1.3),T,yaw=X(.35,0),look=(X(.6,0),-.7),mth='o',eyes=1.35,up=.9,legs=False,hl=(-120,120),hr=(120,120))
@shot('d1','asks',-.35)
def d1c(t,d,T): wall(gone=True); ff('bero',560,250,.88,.80,1050,1590,yaw=.45,look=(.7,0),mth='o' if (T*2)%1<.5 else 'flat',eyes=1.15,hr=(200,-120),pr='thumb' if False else 'point',ar=-50,hl=(-120,120)); ff('gard',1380,790,.90,.82,1050,1590,yaw=-.4,look=(-.6,0),mth='smile',eyes=.8,hl=(-250,40),pl='flat',al=-170,hr=(130,120))
@shot('d2')
def d2(t,d,T): b=rel('d2','with',-.1); S.bg('studio',z=1.06); fl=max(0,1-abs(t-b-.3)*5); camera(X(1560,900),X(1000,1540),X(.95,.80),T,fl,-1); fl>0 and G.c.drawRect(R(0,0,G.W,G.H),P((255,255,240),150*fl)); ff('gard',470,230,.88,.80,1050,1600,yaw=.5,look=(.8,0),mth='smile' if t<b+.4 else 'flat',eyes=1. if t<b+.4 else 1.3,hr=(200,0),pr='open',ar=-30); ff('pho',1050,620,.88,.80,1050,1600,yaw=-.3,look=(-.6,0),mth='flat',up=.7,eyes=1.15,**(SHRUG if t>b+.3 else {})); S.title('NOT HERE',t,b+.4,99,RED,z=X(150,150),y=X(150,370))
@shot('d2','And',-.05)
def d2b(t,d,T): u=eo(t/1.6); wall(gone=True); ff('gardp',lerp(2000,1240,u),lerp(1200,650,u),.92,.90,1050,1590,yaw=-.4 if u<.97 else 0,walk=T*1.0 if u<.97 else None,look=(-.4,0) if u<.97 else (0,0),mth='wobble',eyes=1.45,brow=1.,sweat=True,breath=.3,hl=(-150,230),hr=(150,230)); S.title('VERY, VERY PALE',t,rel('d2','very',-.1),99,WH,z=X(120,110),x=X(960,540),y=X(960,390)) if G.H>G.W else S.title('VERY PALE',t,rel('d2','very',-.1),99,WH,z=140,x=440,y=640,mw=620)
@shot('d3',cap=False)
def d3(t,d,T): S.bg('salon',z=1.35,blur=5); cu('gardp',X(1200,540),540,100,220,s=.92,yaw=0,look=(0,0),talk=tp(),mth='wobble',brow=1.,eyes=1.35,sweat=True,blink=False,shiver=1.5,hl=(-60,60),hr=(60,60),al=-50,ar=-130); say("She's NOT|with the|photographers.",X(480,540),X(430,400),t,0,z=X(88,92),tail=X((190,60),(0,40)),col=YEL)
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): S.bg('courty',z=1.12); x,y=X(960,540),X(1050,1620); [line([(x+q*X(330,300),y-X(640,900)),(x,y-X(780,1050))],8) for q in(-1,1)]; e=pop(t,.15); stick('CLOSED',x,y-X(520,800),-3+2*math.sin(T*2),max(.05,e),(255,240,220),(200,40,50),X(170,170)); S.title('ONE WHOLE WEEK',t,rel('e1','week',-.4),99,YEL,z=X(120,110),y=X(140,330)); ff('gardp',1500,860,.76,.66,1050,1620,yaw=-.2,mth='sad',brow=1.,look=(0,.3)); ff('bero',420,210,.76,.66,1050,1620,yaw=.2,mth='flat',look=(.3,0),brow=.4)
@shot('e1','Sixty',-.05)
def e1b(t,d,T):
    S.bg('salon',z=1.06); hooks(X(960,540),X(270,720),X(.66,1.0))
    for r_ in range(X(2,3)): [man(('det1','det2','det3')[(i+r_)%3],X(120,60)+i*X(280,240)+(r_%2)*X(140,110)+shake(t,.0,10),X(900,1340)+r_*X(210,190),X(.62,.62),T,yaw=(.4,-.4,0)[(i+r_)%3],look=((.8,-.8,0)[(i+r_)%3]*math.sin(T*3+i),.3),mth='flat',brow=-.6,seed=i+r_*4,hr=(170,-90),pr='fist',ar=-60,hl=(-120,160),hold_r=(lambda a,q,c_:lens_(a+30,q-80,.36,60)) if (i+r_)%2 else None) for i in range(X(7,5))]
    S.title('60 DETECTIVES',t,.05,99,YEL,z=X(140,126),y=X(150,360))
@shot('e1','find',-.25)
def e1c(t,d,T): S.bg('stair',z=1.06); empty_frame(X(900,560),X(740,1180),X(1.0,1.15),-10); ff('det1',430,200,.88,.80,1050,1610,yaw=.6,look=(.9,.4),mth='o',eyes=1.25,up=.7,lean=8,hr=(230,0),pr='point',ar=20,hl=(-120,120)); S.title('EMPTY FRAME',t,.3,99,WH,z=X(140,120),y=X(150,360))
@shot('e1','thumbprint',-.55)
def e1d(t,d,T): S.bg('rayb',z=1.1); u=eo(t/.4); empty_frame(X(960,540),X(640,1000),X(2.2,2.2),0); x,y=X(960,540),X(560,960); lens_(x+(1-u)*600,y+(1-u)*300,X(1.55,1.7),0,lambda:thumb(x+(1-u)*600,y+(1-u)*300,X(1.45,1.6),8)); S.title('ONE THUMBPRINT',t,.25,99,YEL,z=X(120,106),y=X(150,340))
@shot('e2')
def e2(t,d,T): b=rel('e2','But',-.1); S.bg('poli',z=1.08); e=back(t/.35); pcard(X(960,540),X(500,740),X(1.55,1.55)*max(.05,e),-3); ff('det2',300,170,.84,.72,1080,1700,yaw=-.5 if t>b else .2,look=(-.8,0) if t>b else (.3,0),mth='flat',eyes=.8,hl=(-120,120),hr=(110,-170) if t>b else (120,120),ar=-120); ff('det3',1620,920,.84,.72,1080,1700,yaw=.5 if t>b else -.2,look=(.8,-.3) if t>b else (-.3,0),mth='smile',eyes=.9); S.title('ALREADY ON FILE',t,.3,b,WH,z=X(120,106),y=X(130,350)); S.title('NO MATCH?!',t,b+.3,99,RED,z=X(150,150),y=X(140,370))
@shot('e3')
def e3(t,d,T): b=rel('e3','Pablo',-.1); S.bg('poli' if t<b else 'rayr',z=1.12); u=eo((t-.2)/.7); t<b and ff('det1',lerp(-200,560,u),lerp(-200,250,u),.88,.80,1050,1600,yaw=.4,walk=T*1.8 if u<.97 else None,look=(.6,0),mth='flat',brow=-.8,hr=(240,20),pr='fist',ar=0); (ff('pab',lerp(80,930,u),lerp(50,640,u),.88,.82,1050,1600,yaw=.2,walk=T*1.8 if u<.97 else None,look=(-.5,0),mth='gasp',eyes=1.35,brow=.8,hl=(-140,140),hr=(140,140)) if t<b else cu('pab',X(1160,540),540,90,220,s=.94,yaw=0,look=(0,0),mth='wobble',eyes=1.35,brow=.9,**SHRUG)); S.title('PABLO',t,b,99,YEL,z=X(170,150),x=X(420,540),y=X(400,310)); S.title('PICASSO?!',t,b+.15,99,YEL,z=X(150,150),x=X(420,540),y=X(570,450),mw=X(620,900))
@shot('e4')
def e4(t,d,T): b=rel('e4','But',-.1); g=rel('e4','Awkward',-.1); S.bg('poli',z=1.2,blur=5); ff('pab',960,540,.94,.92,1050,1590,yaw=0,look=(0,0) if t<b else (.8*math.sin(T*3),0),mth='flat' if t<b else 'wobble' if t<g else 'teeth',eyes=1.1 if t<b else 1.4,brow=.5 if t<b else 1.,sweat=t>b,**(SHRUG if t<b else dict(hl=(-270,60),hr=(270,60),pl='flat',pr='flat',al=180,ar=0,held=lambda a,b_:(statue(a[0]-50,a[1]-12,1.15,0),statue(b_[0]+50,b_[1]-12,1.15,1))))); S.title("DIDN'T DO IT",t,.1,b,GRN,z=X(130,130),y=X(140,350)); S.title('ALSO STOLEN',t,rel('e4','swiped',-.2),g,WH,z=X(130,130),y=X(140,350)); S.title('AWKWARD.',t,g,99,YEL,z=X(150,160),y=X(140,350))
@shot('e4','Awkward',-.1,cap=True)
def e4b(t,d,T): S.bg('rayr',z=1.12); cu('pab',X(960,540),540,90,220,s=.94,yaw=0,look=(.9*math.sin(T*4),0),mth='teeth',eyes=1.4,brow=1.,sweat=True,hl=(-60,90),hr=(60,90)); S.title('AWKWARD.',t,.05,99,YEL,z=X(150,170),x=X(420,540),y=X(300,410),mw=X(660,920)); [statue(X(960,540)+q*X(560,400),X(1000,1800),X(2.1,1.5),i) for i,q in enumerate((-1,1)) if G.H<G.W or True]
@shot('e5')
def e5(t,d,T): S.bg('street2',z=1.08); u=t/d; ff('pab',lerp(560,1340,u),lerp(330,760,u),.90,.86,1050,1590,yaw=.7,run=True,walk=T*2.6,look=(.8,0),mth='grin',eyes=1.2,lean=8,hl=(-140,0),hr=(140,0),pl='fist',pr='fist'); [G.c.drawCircle(X(lerp(560,1340,u),lerp(330,760,u))-q*70-60,X(1040,1580)-10*q,30-q*5,P((255,250,240),210)) for q in range(1,5)]
# ------------------------------------------------------------ F
def crowd(T,mth='o',up=-.7,n=None):
    """visitors on both sides, looking up at the middle"""
    L=((('v3',160,'l'),('v1',420,'l'),('v4',1330,'r'),('v2',1540,'r'),('bero',1770,'r')) if G.W>G.H else (('v3',90,'l'),('v1',300,'l'),('v4',800,'r'),('v2',990,'r')))
    for i,(q,x,s) in enumerate(L): f=1 if s=='l' else -1; sc=X(.70,.76)*(.8 if q=='v5' else 1); man(q,x,X(1070,1640)+(i%2)*16,sc,T,yaw=.55*f,look=(.8*f,up),nod=-.3,mth=mth if i%2 else 'smile',eyes=1.15,seed=i,hl=(-60,90),hr=(60,90))
@shot('f1')
def f1(t,d,T): S.bg('courty',z=1.08); L=('v3','v1','v4','v2','v5','bero','v3'); [ff(q,120+i*285-60*t,40+i*230-40*t,.74*(.82 if q=='v5' else 1),.66,1050+(i%2)*14,1590+(i%2)*24,yaw=-.55,walk=T*.8+i*.3,look=(-.6,0),mth='smile' if i%2 else 'flat',eyes=1.) for i,q in enumerate(L)]; S.title('OPEN AGAIN',t,.2,rel('f1','thousands',-.1),WH,z=X(140,140),y=X(150,360)); S.title('THOUSANDS IN LINE',t,rel('f1','thousands',-.1),99,YEL,z=X(130,96),y=X(150,360))
@shot('f1','look',-.15)
def f1b(t,d,T): wall(gone=True); rope(X(960,1440),X(640,240),X(1280,840)); crowd(T); S.title('AT NOTHING',t,.35,99,YEL,z=X(130,140),y=X(690,390))
@shot('f2',cap=False)
def f2(t,d,T): S.bg('salon',z=1.35,blur=5); b=rel('f2','I',-.05); cu('v1',X(1130,540),540,120,260,s=.92,yaw=-.15,look=(-.3,-.5),talk=tp(),mth='smile',eyes=1.1,up=.5,hl=(-60,10),hr=(60,10),al=-60,ar=-120,tilt=-5); say('Wow.' if t<b else 'I love|the hooks.',X(420,540),X(480,390),t,0 if t<b else b,z=X(140,150) if t<b else X(120,130),tail=X((190,60),(0,20)))
@shot('f3')
def f3(t,d,T): S.bg('street2',z=1.1); pc=lambda:mona(0,0,.42,0,fr=2,look=(.6*math.sin(T*3),0),t=T); ff('v5',X(960,540),540,.96,.92,1060,1600,yaw=0,look=(0,0),mth='big',eyes=1.2,up=.5,hl=(-190,40),pl='fist',al=0,hr=(190,40),pr='fist',ar=180,held=lambda a,b:paper(0,-330,340,1,-2+2*math.sin(T*7),'SHE IS GONE!',pc,'PARIS NEWS')); S.title('FRONT PAGE',t,.25,99,YEL,z=X(140,140),x=X(400,540),y=X(400,340),mw=X(600,900))
@shot('f3','Suddenly',-.05)
def f3b(t,d,T):
    M,_=mp('W'); mapshot('W',[],1.03,None,[]); C=((-74,40.7),(-0.1,51.5),(2.34,48.8),(13.4,52.5),(12.5,41.9),(-3.7,40.4),(30,59.9),(-58,-10) ) ; C=C[:7]
    for i,p in enumerate(C):
        x,y=M.xy(*p); a=.15+i*.14
        if X(80,60)<x<G.W-X(80,60) and t>a: k=back((t-a)/.25)*X(.40,.40); sx,sy=((0,0),(-150,-120),(-60,150),(110,-150),(150,120),(-230,100),(230,-60))[i]; line([(x,y),(x+sx,y+sy)],7); G.c.drawCircle(x,y,12,P(RED)); G.c.drawCircle(x,y,12,LN(5)); empty_frame(x+sx,y+sy,k,(-6,5,-4,6,-5,4,-3)[i],False); text('?',x+sx,y+sy+46*k/.4,130*k/.4,(255,96,84),'head')
    S.title('WHERE IS SHE?',t,.4,99,YEL,z=X(140,120),y=X(870,340))
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): S.bg('rayp',z=1.1); empty_frame(X(960,540),X(560,900),X(1.6,1.75)*max(.05,back(t/.3)),3*math.sin(T*3),False); S.over.append(lambda:big('?',X(960,540),X(690,1040),X(330,360),YEL,None,6*math.sin(T*4))); [ff(q,xw,xt,.84,.72,1070,1680,yaw=f,look=(f*(1 if (T+i)%1<.5 else -1),0),mth='flat',eyes=1.1,hr=(130,-190),ar=-130) for i,(q,xw,xt,f) in enumerate((('det2',330,150,.3),('det3',1590,930,-.3)))]
@shot('g2',grade='dusk')
def g2(t,d,T): z=1.04+.30*eio(t/max(.8,d)); S.bg('paris',z=z,x=X(-120,60)*(z-1.04)*3,y=60*(z-1.04)*3); S.title('STILL IN PARIS',t,.25,99,WH,z=X(140,118),y=X(220,380)); x,y=X(560,430),X(800,1290); r_=X(110,120)*(1+.12*math.sin(T*6)); t>.9 and [G.c.drawCircle(x,y,r_,LN(w,c_)) for w,c_ in((26,IN),(14,YEL))]
@shot('g2','apartment',-.35)
def g2b(t,d,T): S.bg('apt',z=1.05); bed(X(1480,800),X(930,1600),X(1.1,.90)); stove(X(760,520),X(900,1480),X(.80,.80)); chest(X(1080,430),X(1000,1690),X(.62,.70)); ff('vin',400,170,.86,.76,1050,1650,yaw=.4,look=(.7,.2),mth='smirk',brow=-.4,hl=(-120,120),hr=(120,120)); S.title('ONE TINY ROOM',t,.15,99,YEL,z=X(130,118),y=X(110,340))
def inbox(T,look=(0,0),mood='flat',talk=0.,eyes=1.):
    """she lies on her side under the fake bottom"""
    return lambda:(G.c.drawRect(R(-284,-276,568,60),P((120,96,90))),line([(-284,-214),(284,-214)],16,IN),line([(-284,-214),(284,-214)],8,(206,160,104)),mona(0,-116,.62 if False else .42,0,look,mood,0,talk=talk,t=T,eyes=eyes))
def boxed(x,y,k,T,**q):
    """cutaway of the trunk: a shelf (the fake bottom) and her below it, lying sideways, but her face stays readable"""
    def ins():
        c=G.c; c.save(); c.clipPath(rr(-284,-276,568,256,8),True); c.drawRect(R(-290,-280,580,70),P((104,80,84))); mona(0,-10,1.10,0,q.get('look',(0,0)),q.get('mood','flat'),0,talk=q.get('talk',0.),t=T,eyes=q.get('eyes',1.)); shp(rr(-290,-216,580,20,2),(206,160,104),7,.05); c.restore(); ink(rr(-284,-276,568,256,8),9)
    chest(x,y,k,0,ins,True)
@shot('g2','trunk',-.45)
def g2c(t,d,T): b=rel('g2','fake',-.15); S.bg('apt',z=1.35,blur=3,y=80); x,y,k=X(960,540),X(1010,1420),X(1.85,1.50); (chest(x,y,k) if t<b else boxed(x,y,k,T,look=(.6*math.sin(T*2),-.5),mood='flat')); S.title('FAKE BOTTOM',t,b,99,YEL,z=X(150,140),y=X(150,400))
@shot('g3')
def g3(t,d,T): b=rel('g3',"It's",-.05); S.bg('apt',z=1.06); q=shake(t,rel('g3','knock',-.05),14)+shake(t,rel('g3','knock',.2),14); door(X(1470,840)+q,X(960,1600),X(.86,.90),eio((t-b)/.35)*.9,True,(150,104,80),(206,176,140),False); t>b+.1 and ff('det1',1440,800,.86,.76,1040,1610,yaw=-.35,look=(-.6,0),mth='flat',brow=-.6,eyes=.85,hl=(-120,120),hr=(130,-20),pr='fist',ar=-80); chest(X(900,520),X(1010,1690),X(.62,.62)); ff('vin',420,190,.88,.80,1050,1640,yaw=.4,look=(.9,0),mth='flat' if t<b else 'gasp',eyes=1.3 if t<b else 1.5,sweat=True,brow=.9,breath=.3,hl=(-130,230),hr=(130,230)); S.title('KNOCK KNOCK',t,rel('g3','knock',-.05),b,WH,z=X(140,130),y=X(140,350)); S.title('THE POLICE!',t,b,99,RED,z=X(140,140),y=X(140,350))
@shot('g4')
def g4(t,d,T): b=rel('g4','looks',-.15); S.bg('apt',z=1.06); s=math.sin((t-b)*4) if t>b else 0; ff('det1',1240,760,.92,.86,1050,1620,yaw=-.5 if t<b else .5*s,look=(-.7,0) if t<b else (s,-.3),mth='flat',brow=-.5,eyes=1.,hl=(-60,60),pl='open',al=0,hr=(50+14*math.sin(T*16),20),pr='fist',ar=120,held=lambda a,c_:shp(rr(a[0]-30,a[1]-50,120,80,6),(250,240,212),7,.08)); boxed(X(790,430),X(945,1700),X(.76,.76),T,look=(.9,-.8),mood='o'); ff('vin',380,130,.84,.76,1050,1640,yaw=.4,look=(.8,.0),mth='teeth',eyes=1.35,sweat=True,brow=.9,hl=(-60,90),hr=(60,90)); S.title('HE LOOKS AROUND',t,b,99,YEL,z=X(120,100),y=X(130,350))
@shot('g4','And',-.05)
def g4b(t,d,T): S.bg('apt',z=1.06); u=eio((t-.2)/.9); door(X(1540,880),X(960,1600),X(.86,.90),1-eio((t-.75)/.3) if t<1.05 else 0,True,(150,104,80),(206,176,140),False); t<.85 and ff('det1',lerp(1240,1540,u),lerp(660,880,u),.88,.76,1050,1620,yaw=.7,walk=T*1.8,look=(.8,0),mth='smile',eyes=.9); boxed(X(960,520),X(945,1700),X(.84,.84),T,look=(.9,-.4),mood='mad'); ff('vin',420,150,.86,.78,1050,1640,yaw=.3,look=(.8,0),mth='wobble',eyes=1.2,brow=.9,sweat=True); S.title('...AND LEAVES',t,.35,99,WH,z=X(140,120),y=X(140,350))
@shot('g5',cap=False)
def g5(t,d,T): S.bg('apt',z=1.4,blur=5,x=shake(t,.05,14)); boxed(X(960,540)+shake(t,.05,14),X(1050,1560),X(2.05,1.62),T,look=(0,-.2),mood='mad',talk=tp()); say("I'M RIGHT HERE!",X(960,540),X(250,520),t,0,z=X(150,120),tail=(0,60),col=YEL)
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T): S.bg('apt',z=1.2,blur=2,y=60); boxed(X(960,540),X(1010,1420),X(1.40,1.35),T,look=(0,-.6),mood='flat',eyes=.55); [stick(q,X(500,250)+i*X(460,290),X(340,640)+(i%2)*20,(-5,3,-3)[i],pop(t,.15+i*.35),z=X(100,84)) for i,q in enumerate(('1911','1912','1913'))]; S.title('OVER 2 YEARS',t,rel('h1','more',-.1),99,YEL,z=X(140,140),y=X(160,390))
@shot('h2')
def h2(t,d,T): b=rel('h2','gets',-.1); S.bg('shopg',z=1.06); ff('geri',960,540,.92,.90,1050,1590,yaw=0,look=(0,0) if t<b else (0,.8),mth='smile' if t<b else 'o',eyes=1.05 if t<b else 1.3,up=.6*(t>b),hl=(-130,150) if t<b else (-100,60),hr=(130,150) if t<b else (100,60),pl='fist',pr='fist',held=(lambda a,q:letter(0,-370,.56,-3)) if t>b else None); S.title('FLORENCE, ITALY',t,.3,b,WH,z=X(120,106),y=X(140,340)); S.title('1913',t,b,99,YEL,z=X(150,160),x=X(1420,540),y=X(330,340)) if G.H>G.W else stick('1913',1400,420,5,pop(t,b),z=120)
@shot('h2j',None,-.1)
def h2b(t,d,T): b=rel('h2j','signed',-.2); S.bg('rayb' if t<b else 'rayo',z=1.1); letter(X(960,540),X(500,860),X(1.75,1.95)*max(.05,back(t/.3)),-3+1.5*math.sin(T*2),cl((t-b-.35)/.35)); t>b+.9 and ff('geri',1580,850,.74,.56,1080,1760,yaw=-.4,look=(-.7,-.3),mth='flat',up=.9,eyes=1.2)
@shot('h3')
def h3(t,d,T):
    M=mp('E')[0]; u=eio((t-.15)/1.5); E=mapshot('E',[([PAR,(5,47),(7.6,45.2),(9.5,44.6),FLO],u,(255,236,120))],1.03,None,[(PAR,'Paris',X(-130,120),X(60,20)),(FLO,'Florence',X(230,-20),X(20,110))],[('France',(80,120,200)),('Italy',(90,170,100))]); x,y=E[0]; chest(x,y+30,X(.30,.30),0); S.title('SHE GOES TO ITALY',t,.3,99,YEL,z=X(120,94),y=X(140,340))
@shot('h3','museum',-.45)
def h3b(t,d,T): S.bg('hotel',z=1.05); ff('geri',1000,600,.88,.78,1050,1600,yaw=-.45,look=(-.7,0),mth='flat',eyes=1.1,**CROSS); ff('pogg',1420,880,.88,.78,1050,1610,yaw=-.45,look=(-.7,0),mth='flat',eyes=1.1,**CROSS); b=rel('h3','guy',-.4); u=eo((t-b)/.4); ff('vinc',lerp(-250,430,u),lerp(-200,220,u),.90,.80,1050,1600,yaw=.4,look=(.6,0),mth='grin',eyes=1.,hr=(200,-60),pr='open',ar=-60,hl=(-120,120)); S.title('HOTEL, FLORENCE',t,.1,b,WH,z=X(120,100),y=X(140,340)); S.title('THAT GUY AGAIN',t,b,99,YEL,z=X(120,104),y=X(140,340))
@shot('h3','opens',-.25)
def h3c(t,d,T):
    b=rel('h3','pulls',-.15); S.bg('hotel',z=1.12); u=eo((t-.15)/.4); v=eo((t-b)/.6); x,y=X(960,540),X(1010,1560); ff('vinc',X(430,200),200,.88,.80,1050,1600,yaw=.6,look=(.9,.2),mth='smile',hr=(250,30),ar=10,hl=(-120,120)); chest(x,y,X(1.15,1.0),u); v>0 and silk(x,y-X(300,280)-X(250,330)*v,X(.95,1.05),4*math.sin(T*3)) 
    if v>0: G.c.save(); G.c.clipRect(R(0,y-X(1.15,1.0)*306,G.W,G.H)); chest(x,y,X(1.15,1.0),u); G.c.restore()
    ff('geri',1520,900,.86,.74,1050,1610,yaw=-.5,look=(-.8,-.1),mth='o',eyes=1.35,up=.8,**CROSS); S.title('RED SILK',t,rel('h3','red',-.1),99,WH,z=X(150,140),y=X(140,340)) if G.H>G.W else None
@shot('h4',cap=False)
def h4(t,d,T): S.bg('hotel',z=1.35,blur=5); u=eo((t+.1)/.6); cu('geri',X(1230,560),560,100,120,s=.92,yaw=-.35,look=(-.7,.2),talk=tp(),mth='gasp',eyes=1.45,up=1.,hl=(-190,-60) if G.W>G.H else (-150,120),hr=(190,-60) if G.W>G.H else (150,120),al=-110,ar=-70); silk(X(480,540),X(560,1610),X(1.55,1.10),-3,u,T,look=(.5,-.3),mood='grin'); say('Oh, my|goodness.',X(1660,540),X(380,400),t,0,z=X(96,120),tail=X((-150,80),(0,30)))
@shot('h5')
def h5(t,d,T): b=rel('h5','So',-.05); S.bg('rayg',z=1.1); mona(X(960,540),X(640,930),X(2.0,2.1),0,(.3*math.sin(T*2),0),'grin',0,t=T); lens_(X(1240,800)+60*math.sin(T*2),X(700,1130),X(.9,1.0),0); S.title("IT'S REALLY HER",t,.1,99,YEL,z=X(130,110),y=X(140,340)) if G.H>G.W else stick("IT'S HER!",400,360,-5,pop(t,.1),z=110)
@shot('h5','So',-.05)
def h5b(t,d,T): b=rel('h5','wait',-.1); S.bg('hotel',z=1.05); u=eio((t-b-.3)/1.); ff('vinc',420,200,.88,.80,1050,1600,yaw=.4,look=(.7,0),mth='smile',hr=(200,-90),pr='thumb',ar=0,hl=(-120,120)); ff('pogg',1200+700*u,680+500*u,.88,.78,1050,1610,yaw=-.4 if u<.02 else .6,walk=T*2.2 if u>.02 else None,look=(-.7,0) if u<.02 else (.6,0),mth='grin',eyes=1.2,sweat=True,hl=(-200,-10),pl='flat',al=-160); ff('geri',1560+600*u,930+400*u,.88,.78,1060,1620,yaw=-.4 if u<.02 else .6,walk=T*2.2+.4 if u>.02 else None,look=(-.7,0) if u<.02 else (.6,0),mth='teeth',eyes=1.25,sweat=True); S.title('WAIT RIGHT HERE',t,b,99,WH,z=X(120,104),y=X(140,340))
@shot('h5','He',-.05)
def h5c(t,d,T):
    b=rel('h5','police',-.35); S.bg('hotel',z=1.05,x=shake(t,b,16)); bed(X(560,330),X(960,1500),X(1.0,.90)); u=eo((t-b)/.4); ff('vinc',860,300,.90,.82,1060,1620,yaw=-.1 if t<b else .4,look=(0,-.4) if t<b else (.9,0),mth='smile' if t<b else 'gasp',eyes=1. if t<b else 1.5,hl=(-130,220),hr=(130,220),up=.5*(t>b)); t<b and BP.clock(X(960,540),X(210,650),X(110,130),1.+t*.6,t*7); t>b and [ff(q,lerp(2300,xw,u),lerp(1500,xt,u),.90,.78,1050+i*16,1610+i*24,yaw=-.45,look=(-.8,0),mth='flat',brow=-1,hl=(-300,20),pl='point',al=180) for i,(q,xw,xt) in enumerate((('carb',1330,800),('carb2',1690,1010)))]; S.title('STILL WAITING',t,.4,b,WH,z=X(110,110),x=X(960,540),y=X(420,360) if G.H>G.W else 420) if G.H>G.W else None; S.title('BUSTED',t,b+.1,99,RED,z=X(170,170),x=X(620,540),y=X(210,360))
# ------------------------------------------------------------ I
@shot('i1')
def i1(t,d,T): S.bg('court',z=1.08); man('judm',X(960,540),X(1100,1620),X(.94,1.0),T,yaw=-.1,look=(-.4,.4),mth='flat',brow=-.6,eyes=.9,legs=False,hl=(-160,60),hr=(160,60)); y=X(660,1130); shp(rr(X(490,90),y,X(940,900),X(500,420),8),(176,110,74),9,.06); shp(rr(X(460,60),y-30,X(1000,960),46,6),(206,136,90),8,.08); ff('vinc',330,240,.80,.70,1060,1680,yaw=.4,look=(.6,-.3),mth='flat',brow=.6,**CROSS); S.title('WHY?',t,.15,99,YEL,z=X(180,190),x=X(1600,540),y=X(330,400))
@shot('i2',cap=False)
def i2(t,d,T): b=rel('i2',"I'm",-.05); S.bg('rayr' if t<b else 'rayg',z=1.12); cu('vinc',X(1180,540),540,110,240,s=.93,yaw=-.1,look=(0,-.2),talk=tp(),mth='big',brow=-.8 if t<b else .4,eyes=1.2,hl=(-120,110) if t>b else (-250,-110),pl='fist' if t<b else 'open',al=None if t>b else -90,hr=(120,110) if t<b else (60,-20),pr='fist' if t<b else 'open',ar=None if t<b else -130); say('Napoleon|stole her|from Italy!' if t<b else "I'm bringing|her home!",X(440,540),X(440,400),t,0 if t<b else b,z=X(100,100),tail=X((190,60),(0,30)),col=YEL if t<b else WH)
@shot('i3')
def i3(t,d,T): b=rel('i3',"didn't",-.1); S.bg('rayb',z=1.1,x=shake(t,b)); ff('nap',960,540,.96,.92,1050,1590,yaw=0,look=(0,0) if t<b else (0,.4),mth='smirk' if t<b else 'flat',brow=-.6,up=.4*(t>b),**hold(look=(0,-.7),mood='mad')); t>b and xout(X(960,540),X(690,1170),X(260,280),min(1,(t-b)/.15)); S.title('NAPOLEON?',t,rel('i3','Except',-.1),b,WH,z=X(130,140),x=X(400,540),y=X(400,350),mw=X(600,900)); S.title('NOPE.',t,b,99,RED,z=X(170,180),x=X(400,540),y=X(400,350))
@shot('i3','Leonardo',-.12)
def i3b(t,d,T): u=t/d; S.bg('chat',z=1.08); ff('leo',lerp(560,1240,u),lerp(300,720,u),.92,.88,1050,1590,yaw=.45,walk=T*1.3,look=(.5,0),mth='grin',eyes=1.05,**hold(look=(.6,0),mood='smile')); S.title('LEONARDO DA VINCI',t,.15,99,YEL,z=X(120,92),y=X(150,350)); S.title('BROUGHT HER HIMSELF',t,rel('i3','himself',-.1),99,WH,z=X(100,80),y=X(280,470)) if G.H>G.W else None
@shot('i3','king',-.35)
def i3c(t,d,T): S.bg('chat',z=1.14,x=-30); ff('king',960,540,.96,.92,1050,1590,yaw=.1,look=(0,0),mth='grin',eyes=1.05,**hold(look=(-.4,-.6),mood='grin')); [(shadow(X(960,540)+q*X(420,330),X(1040,1590),130),sackp(X(960,540)+q*X(420,330),X(1040,1590),X(1.25,1.0)*pop(t,.25+.12*(q>0)))) for q in(-1,1) if t>.25+.12*(q>0)]; S.title('PAID FOR.',t,.35,99,GRN,z=X(150,150),y=X(150,360))
def sackp(x,y,k):
    with at(x,y,k): shp(sm([(-120,0),(-150,-100),(-70,-190),(-84,-240),(0,-222),(84,-240),(70,-190),(150,-100),(120,0),(0,10)]),(170,96,70),9,.14); line([(-72,-190),(0,-180),(72,-190)],12,GOLD); shp(ell(0,-86,50,50),GOLD,7,.14)
@shot('i4')
def i4(t,d,T): b=rel('i4','So',-.05); S.bg('rayo',z=1.1); e=back((t-.15)/.35) if t>.15 else 0; ff('vinc',620,280,.92,.86,1050,1590,yaw=.3 if t<b else 0,look=(.8,.2) if t<b else (0,0),mth='smirk' if t<b else 'teeth',eyes=1. if t<b else 1.2,up=.5*(t>b),hl=(-120,120),hr=(230,-20),pr='open',ar=0); e>.02 and lira(X(1260,760),X(960,1390),X(2.1,1.65)*e,3*math.sin(T*2)); S.title('NOT CHEAP',t,.6,99,YEL,z=X(140,140),y=X(170,360))
# ------------------------------------------------------------ J
@shot('j1')
def j1(t,d,T):
    b=rel('j1','out',-.35)
    if t<b: g=rel('j1','year',-.15); S.bg('court',z=1.08,x=shake(t,g)); man('judm',X(960,540),X(1120,1640),X(.94,1.0),T,yaw=0,look=(0,.2),mth='flat',brow=-.6,eyes=.9,legs=False,hr=(230,-60) if t<g else (230,60),pr='fist',ar=-60,hold_r=lambda a,c_,e:NP.gavel(a,c_,.62,-70 if t<g-.1 else -8)); y=X(660,1130); shp(rr(X(490,90),y,X(940,900),X(500,420),8),(176,110,74),9,.06); shp(rr(X(460,60),y-30,X(1000,960),46,6),(206,136,90),8,.08); S.title('ABOUT A YEAR',t,g,99,WH,z=X(120,130),x=X(1580,540),y=X(330,400),mw=X(560,900))
    else: S.bg('street2',z=1.08); ff('vinc',lerp(500,900,(t-b)/1.6),lerp(300,540,(t-b)/1.6),.92,.88,1050,1590,yaw=.5,walk=T*1.6,look=(.4,-.4),mth='smile',eyes=.95,hl=(-140,60),hr=(140,60)); S.title('OUT EARLY',t,b,99,GRN,z=X(150,150),y=X(150,370))
@shot('j2')
def j2(t,d,T): b=rel('j2','wall',-.3); u=eo((t-b)/.35); x,y=W_(); S.bg('salon',z=1.04); hooks(x,y,K_()); mona(x,y-X(420,620)*(1-u),K_(),0,(0,0),'grin',2,t=T,glass=True); ff('gard',430,220,.88,.80,1050,1610,yaw=.4,look=(.7,-.5),mth='grin',eyes=1.15,**(WAVE(T) if t>b+.3 else {})); ff('w1',1480,870,.86,.76,1050,1610,yaw=-.4,look=(-.7,-.5),mth='smile',hl=(-220,-90),al=-150); S.title('JANUARY 1914',t,.2,b+.2,WH,z=X(130,120),y=X(690,360)); S.title("SHE'S BACK",t,b+.2,99,YEL,z=X(140,150),y=X(690,370))
@shot('j2','two',-.15)
def j2b(t,d,T):
    wall('grin',(.8*math.sin(T*2.4),.5),glass=True); Q=('v1','v3','v2','v4','bero','v5','w1','pho')
    for r_ in range(X(1,2)): [man(Q[(i+r_*3)%8],X(60,40)+i*X(300,200)+r_*90,X(1340,1720)+r_*150,X(.76,.66),T,yaw=(.35 if X(60,40)+i*X(300,200)<G.W/2 else -.35),look=((.6 if X(60,40)+i*X(300,200)<G.W/2 else -.6),-.8),mth=('grin','o')[i%2],eyes=1.2,seed=i,legs=G.H>G.W) for i in range(X(7,6))]
    S.title('100,000 PEOPLE',t,rel('j2','hundred',-.4),99,YEL,z=X(130,116),y=X(170,360)) if G.H>G.W else (S.title('100,000',t,rel('j2','hundred',-.4),99,YEL,z=170,x=370,y=330,mw=640),S.title('PEOPLE',t,rel('j2','hundred',-.2),99,YEL,z=170,x=1560,y=330,mw=640))
# ------------------------------------------------------------ K
@shot('k1')
def k1(t,d,T): mapshot('E',[([PAR,(5,47),(7.6,45.2),(9.5,44.6),FLO],1,(255,236,120))],1.03,None,[(PAR,'Paris',X(-130,120),X(60,20)),(FLO,'Florence',X(230,-20),X(20,110))],[('France',(80,120,200)),('Italy',(90,170,100))]); ff('vinc',X(1440,760),720,.86,.76,1060,1600,yaw=-.4,look=(-.5,-.3),mth='teeth',brow=-.6,sweat=True,lean=10,**hold(look=(-.8,0),mood='mad')); S.title('THE PLAN',t,.2,99,WH,z=X(150,150),y=X(160,350),x=X(1300,540))
@shot('k1','Instead',-.05)
def k1b(t,d,T): b=rel('k1','famous',-.35); S.bg('rayy' if t>b else 'rayb',z=1.1); k=1+.10*math.exp(-6*max(0,t-b))*(t>b); glow(X(960,540),X(600,940),X(760,760),(255,246,190),220); mona(X(960,540),X(620,960),X(1.55,1.85)*k,0,(0,0),'smile' if t<b else 'grin',2,t=T); t>b and (S.over.insert(0,lambda:confetti(T,70)),[star(X(960,540)+q*X(520,400),X(420,700)+z*X(340,560),X(70,64)*pop(t,b+.1*i),(255,96,120)) for i,(q,z) in enumerate(((-1,0),(1,0),(-1,1),(1,1)))]); S.title('MOST FAMOUS EVER',t,b,99,WH,z=X(110,100),y=X(130,330)) if G.H>G.W else (S.title('MOST',t,b,99,WH,z=170,x=330,y=640),S.title('FAMOUS',t,b+.12,99,WH,z=150,x=1590,y=640,mw=520))
def phones(T,n,y,k,up=0.,seed=1):
    r=rng(seed)
    for i in range(n): x=G.W*(i+.5)/n+r.uniform(-20,20); yy=y+r.uniform(-30,30)+6*math.sin(T*3+i)+up; sk=((250,206,176),(150,98,74),(246,198,160),(226,168,128))[i%4]; tube([(x+20*k,G.H+80),(x+10*k,yy+150*k)],70*k,((80,190,200),(250,170,70),(170,120,210),(120,200,120))[i%4],8); hand(x+4*k,yy+124*k,1.5*k,sk,'fist',-90); phone(x,yy,k,r.uniform(-7,7),(.5*math.sin(T+i),0))
@shot('k2')
def k2(t,d,T):
    S.bg('nowr',z=1.04); mona(X(960,540),X(400,780),X(.80,1.0),0,(.7*math.sin(T*2),.4),'smile',2,t=T,glass=True); Q=('t1','t2','t3','t4')
    for i in range(X(7,5)): x=X(110,60)+i*X(285,240); f=1 if x<G.W/2 else -1; man(Q[i%4],x,X(1330,1760)+(i%2)*30,X(.78,.74),T,yaw=.3*f,look=(.5*f,-.8),mth=('grin','o')[i%2],eyes=1.15,seed=i,legs=G.H>G.W)
    S.title('TODAY',t,.15,99,YEL,z=X(150,160),x=X(330,540),y=X(330,350))
@shot('k2','everybody',-.15)
def k2b(t,d,T): S.bg('nowr',z=1.2); u=back(t/.35); mona(X(960,540),X(330,760),X(.95,1.2),0,(.8*math.sin(T*3),.6),'grin',2,t=T,glass=True); phones(T,X(7,4),X(620,1130),X(.84,.80),X(500,500)*(1-u),3); phones(T,X(6,4),X(850,1500),X(1.05,1.0),X(600,600)*(1-u),5); [star(X(200,140)+((i*431)%X(1520,800)),X(560,1020)+((i*257)%X(300,400)),X(60,56)*max(0,1-abs(((T*1.7+i*.37)%1)-.5)*4),(255,255,236),5) for i in range(6)]
@shot('k3')
def k3(t,d,T): b=rel('k3','just',-.1); S.bg('rayb' if t<b else 'rayy',z=1.1); ff('gard',960,540,.96,.94,1050,1590,yaw=0,look=(0,0),mth='flat' if t<b else 'smirk',eyes=1.1 if t<b else .8,brow=.5 if t<b else -.4,hl=(-190,90) if t>b else (-130,230),hr=(190,90) if t>b else (130,230),pl='fist' if t>b else 'open',pr='fist' if t>b else 'open',al=30 if t>b else None,ar=150 if t>b else None,elb=-1 if t>b else 1); S.title('WRONG?',t,.3,b,WH,z=X(150,160),x=X(400,540),y=X(400,360)); S.title('EARLY.',t,b,99,RED,z=X(170,180),x=X(400,540),y=X(400,360))
@shot('k4',cap=False)
def k4(t,d,T):
    b=rel('k4',"She's",-.05); g=S.L['k4'][1]-S.T0+.18; S.bg('nowr',z=1.25,blur=3 if t<g else 0)
    if t<g: phones(T,X(6,4),X(330,1010),X(.62,.60),0,7); cu('gard',X(1230,540),540,110,230,s=.92,yaw=-.1,look=(0,0),talk=tp(),mth='smirk',eyes=.8,brow=-.3,hl=(-230,-10),pl='flat',al=-150,hr=(130,110)); say('Told you.' if t<b else "She's with the|photographers.",X(470,540),X(430,400),t,0 if t<b else b,z=X(120,130) if t<b else X(84,96),tail=X((190,60),(0,40)))
    else: w=t-g; mona(X(960,540),X(560,960),X(1.75,2.0)*(1+.04*w),0,(0,0),'grin',2,t=.5,eyes=1. if not .45<w<.75 else 0.,glass=True); [star((X(260,110) if i%2 else X(1660,960))+((i*61)%60),X(200,420)+((i*367)%X(700,1050)),X(80,70)*max(0,1-abs(((T*1.9+i*.37)%1)-.5)*4),(255,255,236),5) for i in range(5)]
# ------------------------------------------------------------ reel hooks
@shot('m1')
def m1(t,d,T):
    b=rel('m1','And',-.05)
    if t<b: S.bg('salon',z=1.1); ff('vin',820+60*t,480+30*t,.96,.96,1050,1600,yaw=.5,walk=T*1.9,look=(-.6,0),mth='teeth',brow=-.4,eyes=1.2,sweat=True,**hold(look=(-.6,-.4),mood='o'))
    else: S.bg('hall',z=1.05); door(X(1240,560),X(945,1650),X(.94,1.2),0,False); ff('plum',1640,890,.88,.80,1060,1700,yaw=-.4,look=(-.7,0),mth='grin',hl=(-200,-100),pl='fist',al=-90,hold_l=lambda a,q,c_:key_(a,q-70,.7,-84)); ff('vin',700,220,.86,.82,1060,1700,yaw=.5,look=(.9,0),mth='gasp',eyes=1.35,sweat=True,front=bulge(),hl=(-190,150),hr=(190,150),pl='flat',pr='flat',al=20,ar=160)
    S.title('STEALING',t,-.3,b,WH,z=X(130,130),x=X(1480,540),y=X(330,300)); S.title('THE MONA LISA',t,-.3,b,YEL,z=X(130,130),x=X(1480,540),y=X(480,440),mw=X(700,920)); S.title('WAIT, WHAT?',t,b+.3,99,YEL,z=X(140,140),x=X(500,540),y=X(210,350))
@shot('m2')
def m2(t,d,T): b=rel('m2',"isn't",-.3); wall(gone=True); rope(X(960,1440),X(640,240),X(1280,840)); crowd(T); S.title('WHAT ARE THEY',t,-.3,b,WH,z=X(110,112),y=X(690,300)); S.title('LOOKING AT?',t,-.3,b,YEL,z=X(110,122),y=X(820,430)); S.title('NOTHING.',t,b,99,YEL,z=X(150,180),y=X(720,410))
@shot('m3')
def m3(t,d,T): b=rel('m3','And',-.05); S.bg('apt',z=1.06); boxed(X(850,440),X(945,1700),X(1.0,.90),T,look=(.8*math.sin(T*2.4),-.6),mood='flat' if t<b else 'mad'); ff('det1',1360,840,.94,.84,1050,1610,yaw=-.2 if t<b else .5,look=(-.6*math.sin(T*2),-.3),mth='flat',brow=-.5,eyes=1.05,hr=(150,-70),pr='fist',ar=-60,hold_r=lambda a,q,c_:lens_(a+20,q-90,.40,40),hl=(-120,130)); S.title('SHE IS RIGHT THERE',t,-.3,99,YEL,z=X(130,98),y=X(140,350))
S.ready(); S.end=S.L['k4'][1]+1.6
REELS=dict(r1='m1 b1 b2 b3 b4 b5 c1 c2 c3 c4 c5 c6 c7 c8 c9',r2='m2 d1 a4 d2 d3 e1 e3 e4 e5 f1 f2 k2 k3 k4',r3='m3 g2 g3 g4 g5 h1 h2 h2j h3 h4 h5 i1 i2 i3 i4 k1')
CUES=[('a1',None,.1,'drumm',.35),('a1','one',0,'ding',.25),('a2','paintings',0,'stampy',.4),('a4',None,.1,'exhale',.15),('a5','not',.1,'click',.5),('a5',"She's",.05,'boom',.4),('a5','nobody',0,'steps',.35),('a6','not',0,'boing',.25),('a6','accident',-.3,'boing',.35),('b1','handyman',0,'shing',.25),('b2','So',.3,'creak',.3),('b3',None,.05,'papr',.4),('b3',"He's",.2,'steps',.35),('b4','left',0,'whoosh',.3),('b4','right',0,'whoosh',.3),('b4','lifts',0,'boing',.4),('c1',None,0,'steps',.35),('c1','glass',0,'clang',.25),('c1','frame',0,'chop',.4),('c1','hidden',0,'brush',.35),('c2',None,.5,'chain',.3),('c2','locked',0,'chop',.5),('c3','doorknob',0,'click',.5),('c3','doorknob',.5,'clang',.3),('c5','somebody',0,'heart',.6),('c5','somebody',.7,'heart',.6),('c6','key',-.4,'shing',.4),('c7','Here',0,'chain',.3),('c8','door',0,'creak',.5),('c8','And',.2,'steps',.4),('d1',None,.2,'steps',.35),('d1','four',0,'boing',.2),('d2','with',.3,'click',.6),('d2','And',.2,'steps',.25),('d3',None,.0,'drumm',.35),('e1','shut',0,'boom',.35),('e1','Sixty',0,'steps',.5),('e1','empty',0,'clang',.2),('e1','thumbprint',-.4,'whoosh',.4),('e2',None,.1,'papr',.4),('e3','Pablo',0,'drumm',.45),('e4','statues',0,'pop',.35),('e4','Awkward',0,'boing',.3),('e5',None,.1,'steps',.5),('f1','thousands',0,'steps',.35),('f1','empty',0,'boing',.2),('f3',None,.2,'papr',.4),('f3','Suddenly',.2,'whoosh',.3),('g2','trunk',0,'creak',.35),('g2','fake',0,'chop',.35),('g3','knock',0,'chop',.8),('g3','knock',.22,'chop',.8),('g3',"It's",0,'creak',.4),('g4',None,.4,'brush',.2),('g4','leaves',.1,'chop',.6),('h1',None,.15,'stampy',.35),('h1',None,.5,'stampy',.35),('h1',None,.85,'stampy',.35),('h2','gets',0,'papr',.45),('h2j','signed',.2,'brush',.35),('h3',None,.2,'engine2',.35),('h3','guy',-.3,'boing',.25),('h3','opens',0,'creak',.45),('h3','pulls',0,'brush',.4),('h5',None,.1,'ding',.35),('h5','waits',.0,'click',.4),('h5','waits',.7,'click',.4),('h5','police',-.3,'boom',.4),('i3',"didn't",0,'stampy',.6),('i3','bought',0,'bell',.4),('i4','half',0,'bell',.45),('j1','year',-.1,'chop',.7),('j1','out',0,'steps',.35),('j2','wall',0,'chop',.4),('j2','hundred',0,'cheer',.45),('k1','famous',0,'cheer',.4),('k2','everybody',0,'whoosh',.3),('k2','phone',0,'click',.5),('k2','phone',.3,'click',.5),('k3','just',0,'ding',.3),('k4',None,1.0,'click',.3),('k4','photographers',.6,'click',.5),('k4','photographers',1.2,'shing',.4),('m1',None,0,'steps',.45),('m1','plumber',0,'creak',.35),('m2',"isn't",0,'boing',.35),('m3','And',.2,'steps',.3)]
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('salon',z=1.04); hooks(1120,555,.60); man('vin',560,1290,1.12,1.3,yaw=.35,mth='teeth',brow=-.4,eyes=1.3,look=(.8,0),sweat=True,legs=False,**hold(look=(.7,-.2),mood='o')); man('gard',1640,1280,.95,1.3,yaw=.1,mth='smile',eyes=.0,tilt=6,legs=False); return lambda:(big('THEY LOST',1330,170,160,WH,None,-2,1.,1000),big('THE MONA LISA',1330,325,150,YEL,None,-2,1.,1010))
    def c1():
        S.bg('hall',z=1.06); door(800,1780,1.25,0,False); man('vin',400,2000,1.15,1.3,yaw=.3,mth='wobble',eyes=1.4,brow=.9,look=(.8,0),sweat=True,front=bulge(True,(.6,-.3)),hl=(-190,150),hr=(190,-60),pl='flat',pr='open',al=20,ar=-80,held=lambda a,q:knob_(q[0]+8,q[1]-66,1.1,90)); return lambda:(big('HE STOLE HER',540,330,150,WH,None,-2,1.,940),big('THEN GOT STUCK',540,490,140,YEL,None,-2,1.,940))
    def c2():
        S.bg('salon',z=1.04); hooks(540,770,1.15); [man(q,x,2010,.92,1.3,yaw=.5*f,look=(.8*f,-.8),mth=m_,eyes=1.25) for q,x,f,m_ in(('v3',150,1,'o'),('v1',420,1,'grin'),('v2',930,-1,'o'),('v4',700,-1,'smile'))]; return lambda:(big('THEY LINED UP',540,310,140,WH,None,-2,1.,940),big('TO SEE THIS?!',540,460,150,YEL,None,-2,1.,940))
    def c3():
        S.bg('apt',z=1.06); man('det1',800,1900,1.05,1.3,yaw=.4,look=(.8,-.3),mth='flat',brow=-.4,hr=(150,-70),pr='fist',ar=-60,hold_r=lambda a,q,c_:lens_(a+20,q-90,.40,40)); boxed(400,1760,1.20,1.3,look=(.8,-.6),mood='mad'); return lambda:(big('HE MISSED THE',540,330,140,WH,None,-2,1.,940),big('MONA LISA',540,490,170,YEL,None,-2,1.,940))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); [art(1080,1920,f,f'{D}/cover_r{i+1}.jpg') for i,f in enumerate((c1,c2,c3))]
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
