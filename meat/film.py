"""The Kentucky meat shower: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/meat']
from props import *; import geo
from props import _bean as BN
S=Show('/home/claude/ink/meat'); at_=S.at; shot=S.shot
# ------------------------------------------------------------ staging helpers
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,74))
        abs(tail[0])>15 and line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); abs(tail[0])>15 and line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def ecu(kind,xw,xt,dy=0,s=1.,**k): man(kind,X(xw,xt),X(1720,2290)+dy,X(1.41,1.52)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.86,st=.84,yw=1050,yt=1590,sh=True,**k): x,y,s=X(xw,xt),X(yw,yt),X(sw*.84,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def drift(t,d,x=30,y=0): return dict(x=lerp(-x,x,t/d),y=lerp(-y,y,t/d))
def tp(): return S.talk(S.now)
def rel(k,w=None,o=0.): return at_(k,w,o)-S.T0
def nth(k,w,n,o=-.1): return [tt for q,tt in S.K[k] if q.lower().startswith(w)][n]-S.T0+o
def stick(q,x,y,r,k,col=(255,250,234),tc=IN,z=None):
    if k<=.02: return
    z=z or X(66,60); m=F('head',z).measureText(q)
    with at(x,y,k,r): card(0,0,m+70,z*1.75,1,0,col); text(q,0,z*.36,z,tc,'head')
def pop(t,a): return back((t-a)/.22) if t>a else 0.
def shake(t,a,m=22,w=60,d=9): v=t-a; return m*math.exp(-d*v)*math.sin(v*w) if v>0 else 0
def lab(q,x,y,z,col=WH): S.over.append(lambda:big(q,x,y,z,col,None,0,1.,None,'serif'))
def smoke(x,y,k,u): 0<u<1 and [G.c.drawCircle(x+k*80*math.cos(i*1.05)*(.3+u),y+k*50*math.sin(i*1.05)*(.3+u)-60*u,k*(34+46*u),P((255,250,240),235*(1-u))) for i in range(7)]
WAVE=lambda T,i=0:dict(hl=(-190,-190+46*math.sin(T*10+i)),hr=(190,-190-46*math.sin(T*10+i)),al=-110,ar=-70)
SHRUG=dict(hl=(-215,10),hr=(215,10),al=-150,ar=-30)
_M={}; CF=dict(A=((-92,38.5,62),(-90,40,40)))
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/meat_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L=(),z=1.,c0=None,pts=(),lit=()):
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5; [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L: p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(YEL)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(60,60)/w)
    G.c=g0; c.restore(); return E
FL=dict(hl=(-60,90),hr=(60,90),pl='fist',pr='fist')
def qmark(T,x=None,y=None,z=None): S.over.append(lambda:big('?',x or X(960,540),y or X(640,900),(z or X(400,400))*(.92+.08*math.sin(T*4)),YEL,None,6*math.sin(T*3)))
US='United States of America'; OS=(-83.68,38.05); NY=(-74,40.7)
SKYX=dict(blur=0)
def drop(t,x,y0,y1,k,d=.5,v=0,r=0): u=cl(t/d); meat(x,lerp(y0,y1,u*u),k,r+200*(1-u),v)
def xout(x,y,q,u,col=(226,56,56)): u>0 and [line([(x-q*u,y-q*u*s_),(x+q*u,y+q*u*s_)],w,c_) for s_ in(-1,1) for w,c_ in((50,IN),(30,col))]
def ct(xw,xt,yw=1040,yt=1590,s=1.,st=1.,sh=True,**k): s=X(s,st); x,y=X(xw,xt),X(yw,yt); sh and shadow(x,y,150*s*(1+.6*k.get('fat',0))); cat(x,y,s,S.now,**k)
def board_(t,b,q,old,fat,bgn='rgt',ok=False,x=None,note=None,**kw):
    """the running gag: TODAY'S SPECIAL gets a new guess, and the cat gets a little rounder"""
    v=shake(t,b,16); S.bg(bgn,z=1.10,x=v,y=v*.6); menu(X(x or 720,500)+v,X(505,730),X(1.28,1.42),q if t>b else None,old,-1.5+1.2*math.sin(S.now*2),max(0,back((t-b)/.25)) if t>b else 1,ok,note); ct(1450,700,985,1390,1.30,.98,fat=fat,**kw)
def castle(x,y,k):
    with at(x,y,k): q=(74,60,104); [ (shp(rr(a-w/2,-h,w,h,2),q,8,.14),shp(poly((a-w/2-14,-h+4),(a,-h-w*1.3),(a+w/2+14,-h+4)),(120,60,96),8,.12),shp(rr(a-14,-h+40,28,46,12),(255,220,110),5,0)) for a,w,h in((-170,90,300),(170,90,340),(0,130,430),(-86,70,200),(90,70,220))]; shp(rr(-44,-90,88,90,40),(40,30,54),7,0)
def bat_(x,y,k,t): u=16*math.sin(t*14); shp(sm([(x,y),(x-40*k,y-24*k-u*k),(x-96*k,y-20*k-u*k),(x-70*k,y+10*k),(x-36*k,y+10*k),(x,y+30*k),(x+36*k,y+10*k),(x+70*k,y+10*k),(x+96*k,y-20*k-u*k),(x+40*k,y-24*k-u*k)]),(60,44,76),5,.1)
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T):
    S.bg('yard',z=1.10,**drift(t,d,14)); kx,ky=X(1370,690),X(1040,1590); ff('crouch',X(1010,330),330,1.0,.96,1050,1590,yaw=.4,look=(.5,.4),mth='smile',blink=False if t<1 else None,hl=(210+30*math.sin(T*3.2),-80),hr=(330+34*math.sin(T*3.2),-96),pl='fist',pr='fist',al=-20,ar=-20,elb=-1); kettle(kx,ky,X(1.12,1.0),T); ct(600,960,1050,1690,.80,.62,look=(.7,-.9),mth='o',eyes=1.2)
    u=cl((t+.2)/max(.5,d)); meat(X(1660,850),lerp(X(90,620),X(430,860),u),X(1.0,.95),-14+40*u,0); S.title('1876',t,-.3,99,WH,z=X(150,150),x=X(400,540),y=X(210,330)); S.title('IT RAINED MEAT',t,-.3,99,YEL,z=X(130,140),x=X(420,540),y=X(350,480),mw=X(700,920))
@shot('a1','Blue',-.05)
def a1(t,d,T): b=rel('a1','Not',-.05); S.bg('bare',z=1.06,y=-10*t); u=cl((t-b-.35)/.9); t>b+.35 and meat(X(1180,640),lerp(X(560,900),X(650,1060),u),.10+1.5*u**3,60*u,0); S.title('BLUE SKY',t,.1,b,WH,z=X(190,170),y=X(470,760)); S.title('NOT ONE CLOUD',t,b,99,YEL,z=X(150,124),x=X(560,540),y=X(360,520),mw=X(940,920))
@shot('a2')
def a2(t,d,T): b=.30; S.bg('yard',z=1.45,x=X(-60,-20),y=X(60,80)+shake(t,b,26),blur=3); x,y=X(960,540),X(1080,1560); kettle(x,y,X(1.9,1.75),T,stir=False); t>=b and (G.c.save(),G.c.clipRect(R(0,0,G.W,y-X(470,432))),meat(x+X(60,50),y-X(500,462)+10*math.sin(T*5)+70*math.exp(-6*(t-b)),X(1.15,1.05),18,0,face=(0,0,1)),G.c.restore()); u=cl((t+.1)/(b+.1)); (drop(t+.1,x,-200,y-X(480,440),X(1.1,1.1),b+.1,0) if t<b else [shp(ell(x+X(300,240)*math.cos(a)*q,y-X(520,470)-X(330,360)*math.sin(a)*q+X(420,420)*q*q,X(30,28)*(1.3-q),X(30,28)*(1.3-q)),(252,236,190),6,.1) for a in np.linspace(.3,2.84,9) for q in [cl((t-b)/.55)] if q<1]); S.title('SPLAT',t,b,rel('a2','raining',-.15),YEL,z=X(190,180),y=X(230,420))
@shot('a2','raining',-.18)
def a2b(t,d,T): S.bg('yardm',z=1.08,x=shake(t,.05,20)); ff('crouch',820,420,.98,.94,1050,1590,yaw=.15,look=(0,-.9),mth='big',eyes=1.4,up=.9,brow=.9,hl=(-170,-180),hr=(170,-180),al=-110,ar=-70); ct(1330,830,1040,1600,.92,.74,look=(0,-.9),mth='grin',eyes=1.25,up=.6); meatrain(T,24,900,X(.46,.50)); S.title('MEAT?!',t,.15,99,YEL,z=X(190,190),y=X(200,410))
@shot('a3',cap=False)
def a3(t,d,T): S.bg('yardm',z=1.36,x=-60,blur=5); meatrain(T,8,700,.5,9); ecu('crouch',X(860,540),540,yaw=.15,look=(.2,0),talk=tp(),mth='flat',brow=-.3,eyes=.85,hl=(-200,235),hr=(150,20),pr='open',ar=-40,elb=-1); drop(t-.1,X(860,540),-200,X(380,780)-X(210,120),X(.62,.66),.35,1); say("That's|not rain.",X(1510,540),X(430,380),t,.05,z=X(120,130),tail=X((-190,60),(0,20)))
@shot('a4')
def a4(t,d,T): b=rel('a4','Chunks',-.1); S.bg('rgo',z=1.1); z=1+.06*t; meat(X(960,540),X(620,960),X(3.3,3.2)*z*max(.1,back(t/.28)),-6+4*math.sin(T*2),0); t>b and [meat(X(960,540)+X(720,390)*math.cos(i*1.05+.5),X(600,960)+X(330,560)*math.sin(i*1.05+.5),X(.9,.8)*pop(t,b+i*.05),i*40,i) for i in range(6)]; S.title('REAL MEAT',t,.1,99,WH,z=X(160,160),y=X(190,380))
@shot('a4','dropping',-.08)
def a4b(t,d,T): S.bg('bare',z=1.1); meatrain(T,18,1100,X(.85,.85),4); ff('mr',X(960,540),540,1.05,1.0,1330,1900,yaw=0,look=(0,-1),mth='o',eyes=1.45,up=.9,hl=(-200,-60),hr=(200,-60),al=-140,ar=-40,sh=False); S.title('CLEAR BLUE SKY',t,rel('a4','clear',-.1),99,YEL,z=X(140,118),y=X(170,380))
@shot('a5')
def a5(t,d,T): b=rel('a5','not',-.05); S.bg('yardm',z=1.14,x=X(-20,0),blur=2); ff('crouch',700,330,1.0,.92,1060,1590,yaw=.4 if t>b else 0,look=(.7,.5) if t>b else (0,0),mth='flat',brow=.5,eyes=1.1,hl=(-210,20),al=-140,hr=(210,20),ar=-40); ct(1270,790,1050,1600,1.10,.90,look=(0,0) if t<b else (-.7,-.5),mth='smile'); S.title('TRUE STORY',t,.12,b,YEL,z=X(160,156),y=X(180,370)); S.title('NOT THE WEIRD PART',t,b,99,WH,z=X(130,100),y=X(170,370))
@shot('a6')
def a6(t,d,T): b=rel('a6','somebody',-.1); c=rel('a6','ate',0); S.bg('rgp',z=1.1,x=shake(t,c,20)); ecu('gent1',X(960,540),540,dy=X(-60,0),yaw=.1,look=(.3,.2) if t<c else (0,0),mth='grin' if t<c else 'flat',talk=0 if t<c else .5*abs(math.sin(T*9)),eyes=1.1 if t<c else 1.25,up=.5,hl=(-225,235),hr=(210,-40) if t<c else (200,40),pr='fist',ar=-80,elb=-1,held=lambda a,q:forkm(q[0]+6,q[1]-30,1.15,10,0,False) if t<c else forkm(q[0]+6,q[1]-30,1.15,10,0,True)); S.title('SOMEBODY',t,b,99,WH,z=X(130,130),x=X(420,540),y=X(330,330),mw=X(660,900)); S.title('ATE IT',t,c,99,YEL,z=X(180,160),x=X(420,540),y=X(510,480),mw=X(660,900))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): S.bg('rgg',z=1.1); k=max(.05,back(t/.25)); x=X(960,540); card(x,X(600,960),X(700,760),X(680,760),k,-3+1.5*math.sin(T*2),PAP); shp(rr(x-X(350,380)*k,X(262,582),X(700,760)*k,120*k,20),(214,60,64),9,.06); S.over.append(lambda:(text('MARCH',x,X(350,670),96*k,WH,'head'),text('3',x,X(740,1110),X(360,380)*k,IN,'head'),text('1876',x,X(880,1270),120*k,(190,44,48),'head')))
@shot('b1',"We're",-.05)
def b1b(t,d,T):
    u=eio((t-.15)/(d*.7)); M=mp('A')[0]; q=M.xy(*OS); z=lerp(1.03,X(3.0,2.5),u); mapshot('A',(),z,(lerp(G.W/2,q[0],u),lerp(G.H/2,q[1],u)),[(OS,None,0,0)],[(US,(226,70,60))] if u<.5 else []); cx,cy=cl(lerp(G.W/2,q[0],u),G.W/2/z,G.W-G.W/2/z),cl(lerp(G.H/2,q[1],u),G.H/2/z,G.H-G.H/2/z); px,py=(q[0]-cx)*z+G.W/2,(q[1]-cy)*z+G.H/2; lab('Olympia Springs',px,py-X(60,70),X(84,78),YEL); t>rel('b1','Kentucky',-.2) and lab('Kentucky',px-X(60,20),py+X(130,140),X(110,100)); bob=12*abs(math.sin(T*4)); S.over.append(lambda:meat(px,py+18-bob,.34,0,0))
@shot('b1','And',-.05)
def b1c(t,d,T): b=rel('b1','Mrs',-.15); S.bg('yard',z=1.16,x=X(60,0),**{}); kettle(X(1560,840),X(1070,1660),X(.9,.62),T); ff('crouch',X(960,540),500,1.04,.98,1060,1590,yaw=0,look=(0,0),mth='grin',eyes=1.05,hr=(190,-190+22*math.sin(T*9)),ar=-70,hl=(-150,60),pl='fist',al=20,elb=1); ct(420,200,1050,1650,.86,.64,look=(.5,-.3)); S.title('MRS. CROUCH',t,b,99,YEL,z=X(140,140),y=X(150,360))
@shot('b2')
def b2(t,d,T): b=rel('b2','Except',-.1); S.bg('yard',z=1.34,x=40,blur=4); r=rng(5); ecu('crouch',X(960,540),540,yaw=0,look=(.3*math.sin(T*2),-.8),mth='smile' if t<b else 'flat',eyes=1.15,hl=(-230,-30),hr=(230,-30),al=-130,ar=-50); [meat((r.uniform(0,G.W)+60*math.sin(T*1.3+i)),(r.uniform(0,G.H)+T*150*r.uniform(.8,1.2))%(G.H+200)-100,X(.42,.46),30*math.sin(T+i),i) if not (X(620,230)<((r.uniform(0,1)*0)+i*0)<0) else None for i in range(12)]; S.title('LIKE SNOWFLAKES',t,rel('b2','big',-.1),99,WH,z=X(120,110),x=X(960,540),y=X(140,330))
@shot('b2','Except',-.06)
def b2b(t,d,T): b=rel('b2','two',-.1); c=rel('b2','red',-.1); S.bg('rgt',z=1.1); meat(X(960,540),X(560,900),X(3.2,3.1)*max(.1,back(t/.25)),0,0,face=(0,0,1) if t>c else None); w=X(620,600)*.96; y=X(850,1230); x=X(960,540); u=eo((t-b)/.3); t>b and (shp(rr(x-w/2*u,y,w*u,X(74,74),6),(255,214,110),8,.05),[line([(x-w/2+w*i/8,y+4),(x-w/2+w*i/8,y+(44 if i%4==0 else 26))],6) for i in range(1,8)] if u>.95 else 0); S.title('2 INCHES WIDE',t,b,c,YEL,z=X(150,130),y=X(170,370)); S.title('AND RED',t,c,99,RED,z=X(180,170),y=X(180,390))
@shot('b3')
def b3(t,d,T):
    b=rel('b3','football',-.25); S.bg('yardm' if t<b else 'rgg',z=1.10+.03*t)
    if t<b: meatrain(T,22,700,X(.5,.5),11); ct(960,540,1040,1560,1.0,.95,look=(.8*math.sin(T*3),-.7),mth='o',eyes=1.25)
    else: k=pop(t,b); x,y=X(960,540),X(590,960); football(x,y,X(1260,900)*k,X(630,470)*k) ; r=rng(4); [meat(x+r.uniform(-.46,.46)*X(1260,900),y+r.uniform(-.42,.42)*X(630,470),X(.34,.30)*pop(t,b+.25+i*.02),i*50,i) for i in range(34)]
    S.title('A FEW MINUTES',t,.15,b,WH,z=X(140,126),y=X(170,370)); S.title('ONE FOOTBALL FIELD',t,b,99,YEL,z=X(130,104),y=X(170,400))
@shot('b4')
def b4(t,d,T): b=rel('b4','awful',-.3); S.bg('yardm',z=1.14+.03*t,x=60,blur=2); ff('crouch',X(560,540),540,1.04,1.0,1060,1600,yaw=.2,look=(.6,-.3),mth='sad',brow=.9,eyes=1.15,up=.3,hl=(-50,60),hr=(50,60),pl='fist',pr='fist',al=-40,ar=-140)
@shot('b4','awful',-.75)
def b4b(t,d,T): S.bg('yardm',z=1.5,x=80,blur=7); ecu('crouch',960,540,s=1+.03*t,yaw=.1,look=(.5,-.1),mth='sad',brow=1.,eyes=1.25,up=.5,hl=(-55,70),hr=(55,70),pl='fist',pr='fist',al=-30,ar=-150)
@shot('b5',None,-.05)
def b5(t,d,T): u=t/d; S.bg('yardm',z=1.10,x=-40); ff('mr',lerp(700,800,u),lerp(330,370,u),1.0,.90,1060,1580,yaw=.3,walk=T*1.4,look=(.5,.5),mth='o',eyes=1.25,up=.5,hr=(190,-20),pr='open',ar=-60,elb=-1); ff('son',lerp(1180,1270,u),lerp(740,780,u),.92,.80,1060,1600,yaw=.2,walk=T*1.4+.3,look=(0,.8),mth='flat',eyes=1.2,brow=.4); S.title("THEY'RE FINE" if False else 'NOT THEM',t,.05,99,GRN,z=X(160,160),y=X(160,360))
@shot('b6')
def b6(t,d,T): b=rel('b6','sign',-.15); S.bg('heaven',z=1.12,y=-20*t); ff('crouch',X(960,540),540,1.0,.96,1130,1640,yaw=.1,look=(0,-1),mth='o',eyes=1.3,up=.7,hl=(-36,50),hr=(36,50),pl='flat',pr='flat',al=-80,ar=-100,elb=-1,sh=False); t>b and meat(X(960,540),X(210,620)+14*math.sin(T*3),X(.95,.95)*pop(t,b),0,0,face=(0,.6,1)); t>b and halo(X(960,540),X(105,500)+14*math.sin(T*3),X(.9,.95)); S.title('A SIGN?',t,b,99,WH,z=X(160,170),x=X(1470,540),y=X(330,390))
@shot('b7',cap=False)
def b7(t,d,T): S.bg('heaven',z=1.3,blur=5); ecu('crouch',X(860,540),540,yaw=.15,look=(.2,-.5),talk=tp(),mth='flat',brow=.8,eyes=1.2,hr=(225,-205),pr='point',ar=-80,hl=(-120,130)); say('Could be|a warning.',X(1510,540),X(430,390),t,.05,z=X(110,124),tail=X((-190,60),(0,20)))
@shot('b8')
def b8(t,d,T): b=rel('b8',"it's",-.1); S.bg('yardm',z=1.36,x=-40,blur=4); s=X(1.9,1.95); cat(X(960,540),X(1060,1440),s,T,look=(0,.9) if t<b else (0,0),mth='grin' if t>b+.2 else 'flat',chew=t>b+.3,cheek=.9 if t>b+.3 else 0,eyes=1.2,up=.5,bib=True,fat=.1); t<b+.25 and meat(X(960,540),lerp(X(1000,1400),X(700,1060),cl((t-b)/.25)),X(.9,.9),0,0); S.title('LUNCH',t,b,99,YEL,z=X(190,180),x=X(420,540),y=X(380,420))
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T): S.bg('yardm',z=1.08,**drift(t,d,26)); ff('crouch',300,130,.80,.60,1040,1540,yaw=.5,look=(.7,0),mth='flat',brow=.3); [ff(k,xw+40*t,xt+10*t,.84,.60,1050,1590+20*(i%2),yaw=-.4,look=(0,.8) if t>.6 else (-.5,0),mth='o',eyes=1.2,walk=T*1.3+i*.4 if t<.9 else None) if i<3 else None for i,(k,xw,xt) in enumerate((('son',760,370),('mr',1160,615),('trap',1600,870)))]; S.title('WORD GETS AROUND',t,.12,99,WH,z=X(130,106),y=X(150,350))
@shot('c1','two',-.15)
def c1b(t,d,T): S.bg('yardm',z=1.14,x=30,blur=1); ff('gent1',650,300,.98,.84,1050,1570,yaw=.35,lean=8,look=(.5,.9),mth='flat',eyes=1.,brow=-.3,hr=(215,90),pr='point',ar=50,elb=-1); ff('gent2',1290,790,.98,.84,1050,1570,yaw=-.35,lean=-8,look=(-.5,.9),mth='o',eyes=1.15,hl=(-120,100),pl='fist',al=150); meat(X(970,545),X(960,1500),X(.9,.9),-5,0); S.title('TWO GENTLEMEN',t,.15,99,YEL,z=X(130,116),y=X(150,350))
@shot('c1','fell',-.1)
def c1c(t,d,T): b=rel('c1','onto',-.05); S.bg('bare' if t<b else 'rgo',z=1.1,y=-30*t); x,y=X(960,540),X(600,960); u=cl(t/b) if t<b else 1; meat(x,y,X(2.2,2.2),200*t if t<b else -8,0); t>b and ([shp(ell(x+a,y+b_,q,q*.8),(150,104,72),5,.1) for a,b_,q in((-260,120,26),(-120,200,20),(140,190,30),(280,90,22),(-60,-100,14),(90,-60,18),(-130,30,16))],[line([(x+X(330,330)*math.cos(T*5+i*3),y-150+80*math.sin(T*8+i*3)),(x+X(330,330)*math.cos(T*5+i*3)+14,y-150+80*math.sin(T*8+i*3)+4)],16) for i in range(2)]); S.title('FROM THE SKY',t,.05,b,WH,z=X(150,130),y=X(180,380)); S.title('INTO THE DIRT' if False else 'ONTO THE DIRT',t,b,99,YEL,z=X(150,130),y=X(180,380))
@shot('c2')
def c2(t,d,T): b=rel('c2','taste',0); S.bg('yardm',z=1.24,blur=3,x=shake(t,b,16)); e=t>b; [ff(k,xw,xt,1.08,.86,1080,1600,yaw=y_,look=(0,0),mth='flat' if e else 'o',talk=.5*abs(math.sin(T*9+i)) if e else 0,eyes=1.1 if not e else 1.25,hr=(170,-30) if i==1 else (200,230),hl=(-200,-30) if i==0 else (-150,230),pr='fist' if i==1 else 'open',pl='fist' if i==0 else 'open',ar=-80 if i==1 else None,al=-100 if i==0 else None,elb=-1,held=(lambda a,q,i=i:forkm((q if i==1 else a)[0],(q if i==1 else a)[1]-30,1.0,-14 if i==0 else 14,i,e))) for i,(k,xw,xt,y_) in enumerate((('gent1',520,270,.2),('gent2',1400,830,-.2)))]; ff('crouch',960,550,.72,.56,1000,1400,yaw=0,look=(-.6 if (t*2)%2<1 else .6,0),mth='wobble',eyes=1.45,brow=.9,up=.8,sweat=e); S.title('THEY TASTE IT',t,b,99,YEL,z=X(140,126),y=X(140,340))
@shot('c3',cap=False)
def c3(t,d,T): b=rel('c3','Mutton',-.05); S.bg('yardm',z=1.4,x=-50,blur=6); ecu('gent1',X(850,540),540,yaw=.1,look=(.1,-.6) if t<b else (.1,0),talk=tp(),mth='flat',brow=-.3,eyes=.8 if t<b else 1.,hl=(-225,235),hr=(225,-205) if t>b else (225,235),pr='point' if t>b else 'open',ar=-80 if t>b else None); say('Hmm.',X(1500,540),X(430,390),t,.02,b,z=X(120,130),tail=X((-190,60),(0,20))); say('Mutton.',X(1500,540),X(430,390),t,b,99,z=X(140,150),tail=X((-190,60),(0,20)),col=YEL)
@shot('c4',cap=False)
def c4(t,d,T): b=rel('c4','Venison',-.05); S.bg('yardm',z=1.4,x=60,blur=6); ecu('gent2',X(860,540),540,dy=X(70,60),yaw=.08,look=(.7*math.sin(T*9),0) if t<b else (0,0),tilt=6*math.sin(T*11) if t<b else 0,talk=tp(),mth='flat',brow=-.6,eyes=.9 if t<b else 1.1,hl=(-120,130),hr=(220,-60),pr='flat',ar=-30); say('No, no, no.',X(1500,540),X(430,350),t,.02,b,z=X(110,120),tail=X((-190,60),(0,20))); say('Venison.',X(1500,540),X(430,350),t,b,99,z=X(130,140),tail=X((-190,60),(0,20)),col=YEL)
@shot('c5')
def c5(t,d,T): b=rel('c5','trapper',-.1); S.bg('yardm',z=1.14,blur=2,x=shake(t,b+.35,18)); menu(X(470,330),X(520,690),X(1.10,.94),'VENISON',('MUTTON',),-2); ct(860,230,1010,1390,.78,.70,fat=.2,chew=True,mth='flat',look=(.6,-.3)); u=eo((t-b+.1)/.5); ff('trap',lerp(2200,1390,u),lerp(1350,790,u),1.02,.80,1060,1600,yaw=-.35,walk=T*1.8 if u<.97 else None,look=(-.7,0),mth='grin',brow=-.4,eyes=1.); S.title('A TRAPPER',t,b+.2,99,YEL,z=X(130,130),x=X(1400,540),y=X(140,290))
@shot('c5','name',-.1)
def c5b(t,d,T): b=rel('c5','Benjamin',-.1); c=rel('c5','Ellington',-.1); S.bg('rgo',z=1.1); ff('trap',X(960,540),540,1.08,1.0,1110,1620,yaw=0,look=(0,0),mth='grin',eyes=1.05,up=.4,hl=(-190,60),pl='fist',al=30,hr=(190,60),pr='fist',ar=150,sh=False); S.title('I PROMISE',t,.1,b,WH,z=X(130,130),y=X(150,360)); S.title('BENJAMIN FRANKLIN',t,b,99,WH,z=X(120,98),x=X(960,540),y=X(130,310)); S.title('ELLINGTON',t,c,99,YEL,z=X(150,150),x=X(960,540),y=X(270,460)) if False else S.title('ELLINGTON',t,c,99,YEL,z=X(150,150),x=X(1560,540),y=X(480,450),mw=X(560,900))
@shot('c6',cap=False)
def c6(t,d,T): b=rel('c6','Or',-.05); S.bg('yardm',z=1.38,x=-60,blur=6); ecu('trap',X(840,540),540,dy=X(40,40),yaw=.1,look=(.1,0),talk=tp(),mth='grin',brow=-.7,eyes=1.1,hl=(-130,130),hr=(215,-60) if t<b else (60,20),pr='point' if t<b else 'thumb',ar=-50 if t<b else -90,elb=-1); say("That's|bear!",X(1500,540),X(430,380),t,.02,b,z=X(140,140),tail=X((-190,60),(0,20)),col=YEL); say("Or my name's not|Benjamin Franklin|Ellington!",X(1480,540),X(440,400),t,b,99,z=X(74,84),tail=X((-210,60),(0,20)))
@shot('c7')
def c7(t,d,T): board_(t,.55,'BEAR',('MUTTON','VENISON') if t>.3 else ('MUTTON',),.35,'rgt',chew=True,cheek=.5,mth='flat',look=(-.5,-.2))
@shot('c7','nobody',-.1)
def c7b(t,d,T): S.bg('yardm',z=1.10); [ff(k,xw,xt,.92,.70,1050,1580,yaw=0,look=(-.5+.5*i,0),mth='flat',brow=.6,eyes=1.15,**SHRUG) for i,(k,xw,xt) in enumerate((('gent1',420,190),('trap',960,545),('gent2',1500,890)))]; qmark(T,X(960,540),X(240,480),X(260,280))
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T): S.bg('rgb',z=1.1); u=eo(t/.45); paper(X(960,540),X(560,900),X(620,720),max(.05,u),360*(1-u)-3,'FLESH|DESCENDING|IN A SHOWER',lambda:([meat(a,b,.28,a,i) for i,(a,b) in enumerate(((-110,-40),(-50,10),(0,-60),(50,20),(110,-30),(-100,60),(20,66),(100,64)))]),'The New York Times',T)
@shot('d1','suddenly',-.15)
def d1b(t,d,T): b=rel('d1',"everybody's",-.1); S.bg('mnews',z=1.08); [ff(k,xw,xt,.96,.74,1050,1590,yaw=y_,look=(0,-.3),mth='grin',eyes=1.2,up=.6,hr=(215,-205),pr='point',ar=-80,talk=.6*abs(math.sin(T*8+i*2))) for i,(k,xw,xt,y_) in enumerate((('writer',430,200),('smith',960,540),('bran',1490,870))) for y_ in [(.2,0,-.2)[i]]] if False else [ff(k,xw,xt,.96,.74,1050,1590,yaw=(.2,0,-.2)[i],look=(0,-.3),mth='grin',eyes=1.2,up=.6,hr=(225,-215),pr='point',ar=-80,talk=.6*abs(math.sin(T*8+i*2))) for i,(k,xw,xt) in enumerate((('writer',430,190),('smith',960,530),('bran',1490,860)))]; S.title('THEORIES!',t,b,99,YEL,z=X(150,150),y=X(150,350))
@shot('d2')
def d2(t,d,T):
    b=rel('d2','made',-.1); S.bg('space',z=1.10,x=30*t); 
    for i in range(10): u=(t*.5+i*.37)%1; r=rng(i+2); x0=(-.35+.115*i)*G.W; x,y=x0+u*G.W*.6,lerp(-200,G.H*X(.95,.82),u)+r.uniform(-60,60); steakmeteor(x,y,X(.62,.60)*(.8+.3*(i%3)),X(36,56),T+i,i,(0,0,1) if t>b and i%2 else None)
    S.title('METEOR SHOWER',t,rel('d2','meteor',-.1),b,WH,z=X(150,120),y=X(170,370)); S.title('MADE OF MEAT',t,b,99,YEL,z=X(150,126),y=X(170,370))
@shot('d3')
def d3(t,d,T): b=rel('d3','Probably',-.05); S.bg('mnews',z=1.34,blur=5); ecu('writer',960,540,yaw=.1 if t<b else 0,look=(0,0) if t<b else (.9,0),mth='grin' if t<b else 'flat',eyes=1.05 if t<b else .9,brow=-.2 if t<b else .6,up=.3,hl=(-120,130),hr=(200,-40),pr='fist',ar=-70,held=lambda a,q:MP.quill(q[0]+6,q[1]-20,20,1.0))
@shot('d4')
def d4(t,d,T): b=rel('d4','Then',-.1); S.bg('mlab',z=1.12,x=-20,blur=1); ff('smith',X(620,330),300,1.02,.90,1060,1580,yaw=.35 if t<b else 0,look=(.7,.5) if t<b else (-.8,0),mth='grin' if t<b else 'wobble',eyes=1.1,brow=0 if t<b else .9,hr=(215,-10) if t<b else (170,225),pr='open',ar=-30,elb=-1 if t<b else 1,sweat=t>b); (t<b or t<b+.5) and eggs(X(1180,640)+(900*eio((t-b)/.5) if t>b else 0),X(940,1375),X(1.35,1.0)*pop(t,rel('d4','frog',-.35)),T); frog(X(1600,890),X(1000,1600),X(1.1,.80),T,(-.6,-.4) if t<b else (0,0)); S.title('FROG EGGS?',t,rel('d4','dried',-.1),b,GRN,z=X(150,146),y=X(150,350)); S.title('NEVER MIND',t,b+.2,99,WH,z=X(150,146),y=X(150,350))
@shot('d5')
def d5(t,d,T): b=rel('d5','relax',-.1); S.bg('mlab',z=1.16,blur=2); ff('bran',X(960,540),540,1.06,1.0,1080,1610,yaw=.1,look=(0,0),mth='smirk',eyes=.9 if t>b else 1.05,brow=-.3,hl=(-205,20),hr=(205,20),pl='flat',pr='flat',al=160,ar=20); S.title('LEOPOLD BRANDEIS',t,rel('d5','Leopold',-.1),b,YEL,z=X(130,104),y=X(150,350)); S.title('RELAX',t,b,99,WH,z=X(170,170),y=X(160,360))
@shot('d5',"isn't",-.15)
def d5b(t,d,T): b=rel('d5','nostoc',-.15); S.bg('rgk',z=1.1); x,y=X(960,540),X(560,880); t<b and (meat(x,y,X(2.6,2.6),-5,0),S.over.append(lambda:xout(x,y,X(230,240),eo(t/.25)))); t>=b and nostoc(x,X(880,1240),X(2.2,2.1)*max(.1,pop(t,b)),T,.9); S.title('NOT MEAT',t,.05,b,WH,z=X(150,150),y=X(180,370)); S.title('NOSTOC',t,b,99,YEL,z=X(190,190),y=X(220,400))
@shot('d6')
def d6(t,d,T): b=rel('d6','puffs',-.1); S.bg('yard',z=1.40,x=X(-60,0),y=X(60,80),blur=3); u=eio((t-b)/.9); nostoc(X(960,540),X(950,1380),X(1.9,1.9),T,u); S.title('WEIRD JELLY',t,.15,b,WH,z=X(150,140),y=X(180,370)); S.title('JUST ADD RAIN',t,b,99,CY,z=X(150,130),y=X(180,370)); t>b-.3 and S.over.insert(0,lambda:BP.rain_(T,X(110,120)))
@shot('d7',cap=False)
def d7(t,d,T): S.bg('mlab',z=1.36,x=-60,blur=5); ecu('bran',X(850,540),540,yaw=.12,look=(.1,0),talk=tp(),mth='grin',eyes=1.05,up=.5,hl=(-150,80),pl='fist',al=20,hr=(220,-70),pr='thumb',ar=0); say('Mystery|solved!',X(1510,540),X(430,380),t,.02,z=X(120,130),tail=X((-190,60),(0,20)),col=YEL)
@shot('d8')
def d8(t,d,T): b=rel('d8','One',-.1); board_(t,-1,'JELLY',('BEAR','METEOR','FROG EGGS'),.55,'rgk',chew=t<b,cheek=.5 if t<b else 0,mth='flat',look=(-.5,-.2) if t<b else (0,0),eyes=1. if t<b else 1.2); S.over.append(lambda:big('ONE PROBLEM',1450,250,120,RED,None,-3,pop(t,b),800) if t>b and G.W>G.H else None)
@shot('d8','There',-.05)
def d8b(t,d,T): S.bg('yardm',z=1.12,x=X(30,10)); ff('bran',X(560,290),290,1.0,.86,1060,1590,yaw=.2,look=(.2,-.9),mth='wobble',eyes=1.3,brow=.8,hl=(-210,20),hr=(210,20),al=-140,ar=-40,sweat=t>.4); nostoc(X(1300,780),X(1040,1590),X(1.0,.85),T,0.); S.title('NO RAIN',t,.3,99,YEL,z=X(190,180),x=X(960,540),y=X(190,380))
@shot('d9',cap=False)
def d9(t,d,T): b=rel('d9','meat',.1); S.bg('yardm',z=1.38,x=50,blur=6); ecu('crouch',X(860,540),540,yaw=.05,look=(0,0),talk=tp(),mth='flat',eyes=.75,brow=-.2,hl=(-130,130),hr=(130,130)); t>b and (lambda u:meat(X(1290,880),lerp(-200,G.H+200,u),X(.9,.8),200*u,1))(cl((t-b)/.55)); say('Just|the meat.',X(1500,540),X(430,380),t,.02,z=X(120,130),tail=X((-190,60),(0,20)))
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): b=rel('e1','Seven',-.1); S.bg('mlab',z=1.10,x=-10,blur=2); y=X(900,1340); ff('kas',X(430,300),300,1.0,.88,1130,1560,yaw=.4,lean=6,look=(.8,.4),mth='flat',eyes=1. ,brow=-.3,legs=False,sh=False); shp(rr(-40,y,G.W+80,60,6),(206,146,92),9,.08); G.c.drawRect(R(-40,y+56,G.W+80,G.H),P((170,108,74))); scope(X(900,790),y,X(1.40,1.25),T); t>b and [meat(X(1240,200)+(i%4)*X(165,230),(X(480,560)+(i//4)*X(180,165)),X(.62,.72)*pop(t,b+i*.06),i*30,i) for i in range(7)]; S.title('SEVEN PIECES',t,b,99,YEL,z=X(140,130),y=X(150,350))
@shot('e2')
def e2(t,d,T):
    b=rel('e2','Three',-.1); c=rel('e2','two',-.1) ; c=nth('e2','two',1); S.bg('rgp',z=1.1); L=[(0.05,'lung','2 LUNG'),(b,'muscle','3 MUSCLE'),(c,'cart','2 CARTILAGE')]
    for i,(a,k,q) in enumerate(L):
        if t>a: x,y=X(370+i*590,(290,790,540)[i]),X(560,(630,630,1080)[i]); r=X(230,178)*pop(t,a); r>8 and slide(x,y,r,k,T); S.over.append(lambda x=x,y=y,q=q,a=a:big(q,x,y+X(345,282),X(92,76),YEL if i==2 else WH,None,-2,pop(t,a+.05),X(540,440)))
@shot('e3')
def e3(t,d,T): b=rel('e3',"it's",-.05); S.bg('rgo',z=1.1,x=shake(t,b+.05,26)); x,y=X(960,540),X(560,900); meat(x,y,X(3.,3.),-4,0,face=(0,0,-1)); u=cl((t-b+.12)/.17); t>b-.12 and S.over.append(lambda:rub(x,y+X(60,60),X(1.7,1.6)*lerp(2.2,1.,u),-9,'MEAT',(214,50,56)))
@shot('e4',cap=False)
def e4(t,d,T): S.bg('yardm',z=1.38,x=-50,blur=6); ecu('crouch',X(850,540),540,yaw=.1,look=(.1,0),talk=tp(),mth='flat',brow=-.8,eyes=1.,hl=(-200,0),hr=(200,0),al=-150,ar=-30); say("I could've|told them that!",X(1480,540),X(430,390),t,.02,z=X(90,112),tail=X((-210,60),(0,20)))
@shot('e5')
def e5(t,d,T): b=rel('e5',"that's",-.05); b=nth('e5',"that's",1); S.bg('rgt',z=1.1); x,y=X(960,540),X(720,1060); k=X(1.,.72); shp(ell(x,y,X(620,460),X(200,190)),(206,212,226),10,.12); shp(ell(x,y-14,X(540,400),X(156,150)),(244,246,250),7,0); r=rng(3); t>b and [meat(x+a*k,y+b_*k-20,X(.95,.85)*pop(t,b+i*.05),q,i) for i,(a,b_,q) in enumerate(((-360,-10,-10),(-180,60,8),(0,-50,0),(180,50,12),(360,-20,-6),(-90,-120,14),(100,-130,-12)))]; t<=b and meat(x,y-60,X(2.2,2.0),0,0); S.title('ONE STEAK?',t,.1,b,WH,z=X(150,146),y=X(190,400)); S.title('VARIETY PACK',t,b,99,YEL,z=X(160,140),y=X(190,400))
@shot('e5','So',-.05)
def e5b(t,d,T): S.bg('bare',z=1.1,y=-20*t); ff('crouch',X(700,380),380,1.0,.95,1260,1760,yaw=.1,look=(0,-1),mth='o',eyes=1.3,up=.7,sh=False,**SHRUG); ct(1330,830,1130,1770,1.0,.66,sh=False,look=(0,-1),mth='o',eyes=1.3,fat=.6); qmark(T,X(1010,540),X(330,640),X(300,380)); drop((t*1.1)%1.4-.1,X(1640,880),-150,X(1300,2050),X(.7,.7),1.1,1)
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T): b=rel('f1','farmer',-.15); S.bg('ohio',z=1.10,x=lerp(-40,10,t/d)); ff('ohio',X(640,400),400,1.04,.98,1060,1600,yaw=.15,look=(.2,0),mth='smile',eyes=.95,hl=(-170,90),pl='fist',al=20,hr=(150,160)); S.title('OHIO',t,rel('f1','old',-.1) ,99,YEL,z=X(190,190),x=X(1120,540),y=X(190,380))
@shot('f2',cap=False)
def f2(t,d,T): b=rel('f2','up',-.05); S.bg('ohio',z=1.36,x=-60,blur=5); ecu('ohio',X(850,540),540,dy=X(40,40),yaw=.1,look=(.1,0) if t<b else (.2,-.8),talk=tp(),mth='smile',eyes=1.,up=.3,hl=(-130,130),hr=(215,-215) if t>b-.2 else (160,120),pr='point',ar=-85); say('Did anybody|look up?',X(1510,540),X(430,370),t,.02,z=X(100,116),tail=X((-200,60),(0,20)))
@shot('f3',None,-.15)
def f3(t,d,T): S.bg('high',z=1.14,x=shake(t,.12,26),blur=2); k=max(.1,back(t/.32)); [vfar(X(200+i*300,120+i*170),X(260,560)+60*math.sin(i*2),X(1.3,1.1),T,i) for i in range(6)]; vul(X(960,540),X(770,1020),X(1.55,1.25)*k,T,fly=True,mth='flat',look=(0,0),eyes=.85); S.title('VULTURES',t,.1,99,YEL,z=X(140,180),y=X(150,400))
@shot('f4')
def f4(t,d,T): b=rel('f4','barely',-.15); S.bg('ohio',z=1.24,x=40,blur=4); g=min(1,t/2.2); vul(X(900,500),X(1050,1580),X(1.36,1.9)*(1+.05*abs(math.sin(T*6))*(t<b)),T,mth='o' if t<b else 'flat',look=(.5,.6) if t<b else (0,0),eyes=1.1 if t<b else .6,cheek=.8*(t<b),talk=.6*abs(math.sin(T*8))*(t<b)); [meat(X(1420,860)+X(60,36)*(i%2),X(1010,1540)-i*X(92,86),X(.8,.66),8*(i%2),i) for i in range(max(0,int(7-t*4)))]; S.title('ALL YOU CAN EAT',t,.2,b,WH,z=X(130,112),x=X(960,540),y=X(150,360)); S.title('TOO HEAVY TO FLY',t,b,99,YEL,z=X(130,108),y=X(150,360))
@shot('f4','So',-.05)
def f4b(t,d,T): b=rel('f4','light',-.3); S.bg('ohio',z=1.30,x=-40+shake(t,.25,18),blur=5); vul(X(960,540),X(1090,1600),X(1.66,1.95),T,mth='o',look=(.9*math.sin(T*7),0),eyes=1.35,up=.9,blink=False,green=.45*cl((t-b)/.5),cheek=cl((t-b)/.6)); S.title('SCARED?',t,.15,b,WH,z=X(150,150),x=X(440,540),y=X(330,380),mw=X(680,900)); S.title('TOO HEAVY?',t,b,99,WH,z=X(150,150),x=X(440,540),y=X(330,380),mw=X(660,900))
def hurl(x,y,t,k=1.,n=9,seed=1,sp=1.):
    """cartoon version: whole clean chunks, nothing wet"""
    r=rng(seed)
    for i in range(n):
        u=t-i*.05
        if u>0: meat(x+r.uniform(-170,170)*u*k*1.6*sp,y+(-160*u+900*u*u)*k,k*.62,u*400*(1 if i%2 else -1),i)
@shot('f4','throws',-.22)
def f4c(t,d,T): b=.22; S.bg('high',z=1.16,x=shake(t,b,24),y=-60*t); up_=X(150,190)*eo((t-b)/.5) if t>b else 0; t>b and hurl(X(960,540),X(700,900)-up_,t-b,X(1.5,1.4),11); vul(X(960,540),X(840,1010)-up_,X(1.36,1.16),T,fly=True,flap=math.sin(T*(4 if t<b else 9)),green=.7 if t<b else 0,cheek=1. if t<b else 0,mth='flat' if t<b else 'open',eyes=1.3,up=.6,blink=False); S.title('IT THROWS UP',t,b,99,YEL,z=X(160,140),y=X(930,1320) if False else X(150,370))
@shot('f5')
def f5(t,d,T): b=rel('f5','doctor',-.1); S.bg('mlab',z=1.14,blur=2); ff('kas',X(960,540),540,1.06,1.0,1080,1610,yaw=.1,look=(0,0),mth='smile',eyes=1.05,hr=(215,-205),pr='point',ar=-80,hl=(-150,80),pl='fist',al=20); S.title('THE BEST PART',t,.15,b,WH,z=X(140,126),y=X(150,350)); S.title('DR. KASTENBINE',t,rel('f5','Kastenbine',-.15),99,YEL,z=X(130,116),y=X(150,350))
@shot('f5','when',-.05)
def f5b(t,d,T):
    b=rel('f5','goes',0); c=rel('f5','others',-.1); e=rel('f5','all',-.1); S.bg('high',z=1.12,x=12*t); P_=X([(330,600),(960,600),(1590,600)],[(540,660),(540,1000),(540,1340)]); 
    for i,(x,y) in enumerate(P_): a=(b-.15,e+.02,e+.14)[i]; g=cl((t-a+.5)/.4) if t<a else 0; seen=t>c+.1*i and i>0; t>a and hurl(x,y+10,t-a,X(.9,.8),8,i+2); vul(x,y+10*math.sin(T*2+i),X(.95,.72),T+i*.4,fly=True,green=.7*g,cheek=g,mth='open' if t>a else 'flat',eyes=1.3 if seen or g else .8,look=((-.9,0) if G.W>G.H else (0,-.9)) if seen and t<a else (0,0),up=.6*seen,blink=False if seen else None)
    S.title('ONE GOES...',t,.1,e,WH,z=X(140,120),y=X(160,300)); S.title('THEY ALL GO',t,e,99,YEL,z=X(150,130),y=X(160,300))
@shot('f6')
def f6(t,d,T): b=rel('f6','nobody',-.1); S.bg('high',z=1.06+.02*t); r=rng(8); [vfar(X(960,540)+X(560,360)*math.cos(T*.5+i*.9)*r.uniform(.5,1),X(430,760)+X(200,240)*math.sin(T*.5+i*.9)*r.uniform(.5,1),X(.62,.56)*r.uniform(.8,1.3),T,i) for i in range(11)]; S.title('WAY UP HERE',t,.25,99,WH,z=X(140,140),y=X(160,380))
@shot('f6','And',-.05)
def f6b(t,d,T): S.bg('high',z=1.2,x=14*t,blur=4); g=.25+.35*cl(t/d); [vul(x,y,X(.66,.5),T+i,fly=True,eyes=.8) for i,(x,y) in enumerate(X(((230,330),(1700,360)),((170,560),(920,600))))]; vul(X(960,540),X(740,1120),X(2.1,1.5),T,fly=True,flap=.5*math.sin(T*3)+.1*math.sin(T*17),green=g,cheek=.5*g,mth='flat',eyes=.9,look=(.3*math.sin(T*2),.4),tilt=3*math.sin(T*4))
@shot('f7',cap=False)
def f7(t,d,T): S.bg('high',z=1.3,blur=6); q=3*math.sin(T*40); vul(X(960,540)+q,X(1000,1500),X(3.0,2.5),T,fly=True,flap=.1,green=.85,cheek=.5+.5*cl(t/.4),mth='flat',talk=tp(),eyes=1.35,look=(0,0),blink=False,up=.7); say('Uh-oh.',X(1540,540),X(300,420),t,.02,z=X(150,160),tail=X((-200,60),(0,0)),col=YEL)
@shot('f7',None,.62)
def f7b(t,d,T): S.bg('high',z=1.10,x=shake(t,.0,24),y=-20*t); r=rng(8); [(lambda x,y,i:(hurl(x,y,t-.03*i,X(.7,.66),7,i+3),vul(x,y-60*t,X(.52,.42),T+i,fly=True,flap=math.sin(T*9+i),mth='open',eyes=1.3,blink=False,up=.5)))(X(210+(i%4)*500,160+(i%3)*380) ,X(310+(i//4)*330,520+(i//3)*340),i) for i in range(X(8,9))]; 
@shot('f8')
def f8(t,d,T):
    b=rel('f8','meteor',-.35); S.bg('heaven' if t<b else 'space',z=1.1); x,y=X(960,540),X(560,900); 
    if t<b: meat(x,y,X(2.,2.),0,0,face=(0,-.5,-1)); halo(x,y-X(210,210),X(2.0,2.))
    else: steakmeteor(x,y,X(1.9,1.6),X(20,30),T,0,(0,0,-1))
    a=(.55 if t<b else t-0); u=eo((t-rel('f8','sign',0))/.22) if t<b else eo((t-rel('f8','meteor',.1))/.22); S.over.append(lambda:xout(x,y,X(260,270),u)); S.title('NOT A SIGN',t,.1,b,WH,z=X(140,130),y=X(160,360)); S.title('NOT A METEOR',t,b,99,WH,z=X(140,126),y=X(160,360))
@shot('f8','It',0)
def f8_(t,d,T): pass
@shot('f8','most',-.35)
def f8b(t,d,T): b=rel('f8','vulture',-.1); w=t>b+.35; board_(t,b,'VULTURE|VOMIT',('METEOR','FROG EGGS','JELLY'),.75,'rgg',chew=not w,cheek=.9,mth='flat' if not w else 'wob',look=(-.6,-.3) if t<b+.2 else (0,0),eyes=1. if not w else 1.4,green=.9*cl((t-b-.4)/.5),brow=0 if not w else -.8,blink=False if w else None)
@shot('f9')
def f9(t,d,T): b=rel('f9','mutton',-.15); S.bg('mlab',z=1.34,blur=5); ecu('kas',X(840,540),540,dy=X(30,0),yaw=.2,look=(.5,.4),mth='flat',eyes=.35 if t<b else 1.1,up=.5*(t>b),brow=.2,hl=(-130,130),hr=(200,-10),pr='fist',ar=-80,elb=-1,held=lambda a,q:forkm(q[0]+10,q[1]-10,1.0,0,0)); S.title('SMELLS LIKE...',t,rel('f9','smelled',-.1),b,WH,z=X(110,110),x=X(1480,540),y=X(400,350),mw=X(720,900)); S.title('MUTTON',t,b,99,YEL,z=X(160,160),x=X(1480,540),y=X(400,360),mw=X(720,900))
@shot('f9','So',-.05)
def f9b(t,d,T): b=rel('f9','right',-.3); S.bg('yardm',z=1.16,x=-20,blur=2); ff('gent1',X(960,540),540,1.06,1.0,1080,1610,yaw=0,look=(0,0),mth='smile' if t<b else 'grin',eyes=1.1 if t<b else 1.25,up=.3 if t<b else .8,hl=(-60,130),hr=(60,130),pl='flat',pr='flat',al=-20,ar=200); S.title('HE WAS RIGHT?!',t,b,99,YEL,z=X(150,128),y=X(150,350))
@shot('f10',cap=False)
def f10(t,d,T): S.bg('yardm',z=1.36,x=-60,blur=6); ecu('gent1',X(850,540),540,yaw=.1,look=(.2,0),talk=tp(),mth='grin',brow=-.6,eyes=1.,up=.3,hl=(-130,130),hr=(230,-80),pr='thumb',ar=0); say('Told you!',X(1510,540),X(430,390),t,.02,z=X(130,150),tail=X((-190,60),(0,20)),col=YEL)
@shot('f11')
def f11(t,d,T): b=rel('f11','used',-.1); S.bg('rgo',z=1.10,x=shake(t,b,16)); menu(X(560,370),X(505,690),X(1.24,1.20),'MUTTON',(),-2,1.,True); w=cl((t-b-.15)/.4); ff('gent1',X(1390,790),790,1.05,.80,1090,1620,yaw=-.15,look=(-.4,-.1) if t<b else (0,0),mth='grin' if t<b else 'wobble',eyes=1.1 if t<b else 1.45,brow=0 if t<b else .9,up=.2+.5*w,sweat=t>b+.3,blink=False if t>b else None,hl=(-225,235),hr=(225,235) if t<b else (50,170),sh=False); u=cl((t-b+.1)/.18); t>b-.1 and S.over.append(lambda:rub(X(560,370),X(700,900),X(1.15,1.1)*lerp(2.2,1.,u),-10,'USED',(214,50,56)))
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): S.bg('rgp',z=1.1); [vul(X(960,540),X(1030,1500),X(1.36,1.8),T,mth='flat',look=(.8 if (t*1.3)%2<1 else -.8,-.3),eyes=1.1,up=.4)]; S.title('NEVER PROVEN',t,.25,99,WH,z=X(140,126),y=X(150,360))
@shot('g1','But',-.05)
def g1b(t,d,T): b=rel('g1','one',-.1); S.bg('vault',z=1.30,blur=5); glow(X(960,540),X(600,1000),X(560,520),(255,236,150),200); meat(X(960,540),X(600,1000),X(2.,2.)*max(.05,back(t/.3)),5*math.sin(T*2),1); S.title('ONE PIECE LEFT?',t,b,99,YEL,z=X(140,120),y=X(170,380))
@shot('g2')
def g2(t,d,T): b=rel('g2','cleaning',-.1); S.bg('vault',z=1.06,**drift(t,d,20)); ff('aprof',X(960,540),540,1.0,.94,1060,1600,yaw=.5 if (t*1.1)%2<1 else -.5,look=(.7 if (t*1.1)%2<1 else -.7,.2),mth='flat',eyes=1.05,hl=(-205,-90),hr=(205,-90),al=-120,ar=-60); shp(rr(X(1240,690),X(880,1430),X(300,270),X(190,190),6),(206,160,110),8,.1); text('STUFF',X(1390,825),X(1000,1550),76,(120,80,60),'head'); S.title('2004',t,.1,b,WH,z=X(190,190),y=X(170,370)); S.title('ONE MESSY CLOSET',t,b,99,YEL,z=X(130,110),y=X(150,350))
@shot('g2','Transylvania',-.15)
def g2b(t,d,T):
    b=rel('g2','Kentucky',-.15); c=rel('g2','Not',-.05); S.bg('space' if False else 'nite_',z=1.10); castle(X(960,540),X(960,1400),X(1.35,1.45)); [bat_(X(960,540)+X(620,390)*math.sin(T*.8+i*1.7),X(420,760)+X(170,240)*math.cos(T*1.1+i*2.1),X(.9,.8),T+i) for i in range(4)]; t>c and S.over.append(lambda:xout(X(960,540),X(640,1080),X(250,270),eo((t-c)/.22)))
    S.title('TRANSYLVANIA',t,.05,b,WH,z=X(150,130),y=X(170,360)); S.title('...KENTUCKY',t,b,c,YEL,z=X(150,140),y=X(170,360)); S.title('NOT THIS ONE',t,c,99,RED,z=X(150,140),y=X(170,360))
@shot('g3')
def g3(t,d,T): b=rel('g3','jar',-.15); S.bg('vault',z=1.20,blur=3); u=pop(t,b); ecu('aprof',X(820,540),540,dy=X(-150,0),yaw=.1,look=(.2,.8),mth='flat' if t<b else 'o',eyes=1.25,up=.5,hl=(-130,160),hr=(130,160),al=-50,ar=-130,held=(lambda a,q:jar(0,X(-425,-320),X(.60,.74),0,t=T)) if t>b else None); S.title('A LITTLE JAR',t,b,99,WH,z=X(120,126),x=X(1480,540),y=X(400,360),mw=X(720,900))
@shot('g3','label',-.15)
def g3b(t,d,T): b=rel('g3','Olympia',-.15); S.bg('rgt',z=1.1); k=lerp(1.,1.14,eio(t/d)); jar(X(1080,540),X(1010,1400),X(2.1,2.0)*k,0,t=T,glowr=True,lab='OLYMPIA' if t>b else '?'); S.title('OLYMPIA',t,b,99,YEL,z=X(150,160),x=X(400,540),y=X(480,350),mw=X(640,900))
@shot('g4')
def g4(t,d,T): b=rel('g4','too',-.1); S.bg('mlab2',z=1.10,blur=2); y=X(880,1320); ff('aprof',X(470,290),290,1.0,.90,1120,1540,yaw=.4,look=(.8,.3),mth='flat',eyes=1.05,legs=False,sh=False); shp(rr(-40,y,G.W+80,60,6),(222,228,238),9,.06); G.c.drawRect(R(-40,y+56,G.W+80,G.H),P((186,196,214))); scope(X(1010,650),y,X(1.45,1.15),T); jar(X(1480,905),y+4,X(1.15,.74),0,t=T); S.title('THEY TEST IT',t,.1,b,WH,z=X(140,130),y=X(150,350)); S.title('TOO OLD',t,b,99,RED,z=X(160,160),y=X(160,360))
@shot('g4','closest',-.3)
def g4b(t,d,T): b=rel('g4','goat',-.15); S.bg('rgg' if t>b else 'rgp',z=1.1,x=shake(t,b,16)); t<=b and qmark(T,X(960,540),X(700,1060),X(520,560)); t>b and goat_(X(1010,540),X(960,1400),X(1.75,1.5)*pop(t,b),T); S.title('CLOSEST MATCH',t,.05,b,WH,z=X(140,122),y=X(170,370)); S.title('GOAT',t,b,99,YEL,z=X(200,200),x=X(330,540),y=X(300,400),mw=X(520,900))
@shot('g5')
def g5(t,d,T): S.bg('vault',z=1.30,x=40,blur=5); ecu('aprof',X(740,540),540,yaw=.3 if G.W>G.H else 0,look=(.8,.2) if t<1.6 else (0,0),mth='smirk' if t>1.6 else 'flat',brow=-.3,eyes=.95,hl=(-170,235),hr=(170,235),blink=False); G.W>G.H and jar(1480,960,1.5,0,t=T); G.W<G.H and jar(830,1400,1.0,4,t=T); S.title('MYSTERY MEAT?',t,rel('g5','mystery',-.1),99,YEL,z=X(130,128),x=X(960,540),y=X(150,360))
@shot('g6')
def g6(t,d,T): b=rel('g6','jelly',-.2); S.bg('rgk',z=1.1); x,y=X(960,540),X(760,1120); r=rng(6); tin(x,y,X(1.9,1.75),True); [(_b:=cl((t-b-i*.035)/.35)) and BN(x+r.uniform(-300,300)*X(1.,.9),lerp(-100,y-40+r.uniform(-60,50),_b*_b),X(1.35,1.25),((226,60,70),(255,150,160),(255,214,190))[i%3],r.uniform(-60,60)+200*(1-_b)) for i in range(20)]; S.title('A NEW FLAVOR',t,.1,b,WH,z=X(150,130),y=X(190,400)); S.title('JELLY BEANS',t,b,99,YEL,z=X(170,150),y=X(190,400))
@shot('g7')
def g7(t,d,T): b=rel('g7','ate',-.1); S.bg('rgt',z=1.1); [ff(k,xw,xt,1.0,.74,1070,1600,yaw=0,look=(0,.6) if t<b else (0,0),mth=('smile' if t<b else 'wobble'),eyes=1. if t<b else (1.45,.3,1.4)[i],brow=0 if t<b else .9,up=.4*(t>b),talk=0,hr=(175,-105) if t<b else (170,225),pr='fist' if t<b else 'open',ar=-100 if t<b else None,sweat=t>b+.4,sh=False,held=(lambda a,q,i=i:BN(q[0]-10,q[1]-46,.9,(214,96,90),0)) if t<b else None) for i,(k,xw,xt) in enumerate((('fan1',420,190),('fan2',960,540),('fan3',1500,880)))]; S.title('THEY ATE THEM' if False else 'PEOPLE ATE THOSE',t,b,99,YEL,z=X(140,110),y=X(150,360))
# ------------------------------------------------------------ H
CROWD=(('fan3',250,160),('fan1',640,410),('fan2',1280,680),('fan4',1670,930))
@shot('h1')
def h1(t,d,T): b=rel('h1','hundred',-.15); c=rel('h1','party',-.15); S.bg('fest',z=1.06,**drift(t,d,22)); [ff(k,xw,xt,.88,.64,1050,1600+20*(i%2),yaw=0,look=(0,0),mth='grin',eyes=1.1,up=.3,talk=0,hop_=0,**WAVE(T,i)) if False else ff(k,xw,xt,.84,.56,1050-20*abs(math.sin(T*6+i)),1600+20*(i%2)-26*abs(math.sin(T*6+i)),yaw=0,look=(0,0),mth='grin',eyes=1.1,up=.3,**WAVE(T,i)) for i,(k,xw,xt) in enumerate(CROWD)]; t>c-.2 and S.over.insert(0,lambda:confetti(T,80)); S.title('2026',t,.3,b,WH,z=X(200,200),y=X(200,400)); S.title('150 YEARS LATER',t,b,c,YEL,z=X(140,116),y=X(170,380)); S.title('PARTY!',t,c,99,YEL,z=X(190,190),y=X(200,400))
@shot('h2')
def h2(t,d,T): S.bg('bare',z=1.10,x=40*t); u=t/max(.1,d); plane_(lerp(X(300,160),X(1250,760),u),X(560,980),X(1.35,.95),T); S.title('LITTLE PLANE',t,.15,99,WH,z=X(140,130),y=X(190,420))
@shot('h2','And',-.05)
def h2b(t,d,T): b=rel('h2','seventy',-.35); S.bg('bare',z=1.2,blur=2); x,y=X(960,540),X(510,800); [ (lambda u:0<u<1.3 and jerky(x-X(60,40)+r_*X(520,330)*u,y+X(60,40)+u*u*X(620,1000),X(.9,.9)*(.5+.5*min(1,u*2)),300*u*(1 if i%2 else -1),i))((t*.8+i*.083)%1.2-.0) for i,r_ in enumerate(rng(5).uniform(-1,1,14)) if t>i*.06]; plane_(x,y,X(1.5,1.1),T); S.title('1,876 PIECES',t,rel('h2','thousand',-.1),99,YEL,z=X(130,150),y=X(140,390))
@shot('h2','beef',-.15)
def h2c(t,d,T): S.bg('fest',z=1.08); [ff(k,xw,xt,.86,.56,1050,1600+20*(i%2),yaw=0,look=(0,-.9),mth='big' if i%2 else 'grin',eyes=1.3,up=.7,hl=(-170,-180),hr=(200,-150) if i in(1,3) else (170,-180),pr='fist' if i in(1,3) else 'open',al=-110,ar=-80,held=(lambda a,q,i=i:umb(q[0],q[1]-10,.9,((90,150,210),(240,120,120))[i//2],True,L=350)) if i in(1,3) else None) for i,(k,xw,xt) in enumerate(CROWD)]; jerkyrain(T,24,800,X(.52,.52)); S.title('OF BEEF JERKY',t,.05,99,YEL,z=X(160,140),y=X(180,390))
@shot('h3',cap=False)
def h3(t,d,T): S.bg('bare',z=1.2,blur=3); y=10*math.sin(T*2.4); jerkyrain(T,7,700,.55,12); man('crouch',X(820,500),X(1420,1900)+y,X(1.24,1.32),T,yaw=.1,look=(.2,.5) if t<.3 else (.1,0),talk=tp(),mth='flat',brow=-.2,eyes=.75,hl=(-200,10),hr=(200,10),al=-150,ar=-30); halo(X(835,512),X(225,625)+y,X(1.5,1.6)); G.W>G.H and (cat(1480,1060+y,1.05,T,look=(0,-.8),mth='o',eyes=1.25,fat=.9),halo(1480,566+y,.95)); say("Oh,|not again.",X(1480,540),X(290,440),t,.02,z=X(110,130),tail=X((-210,60),(0,10)))
@shot('h4')
def h4(t,d,T): b=rel('h4','wrapper',-.15); S.bg('rgo',z=1.1); k=lerp(1.,1.12,eio(t/2)); jerky(X(960,540),X(600,960),X(5.2,3.2)*max(.1,back(t/.28))*k,-4+3*math.sin(T*2.2),0); S.title('THIS TIME...',t,.05,b,WH,z=X(140,140),y=X(190,420)); S.title('IN A WRAPPER',t,b,99,YEL,z=X(160,140),y=X(190,420))
@shot('h4','wrapper',.45)
def h4b(t,d,T): board_(t,.15,'BEEF|JERKY',('MUTTON','BEAR','JELLY'),1.,'rgt',ok=True,mth='grin' if t<.6 else 'flat',chew=t>.75,cheek=1. if t>.75 else 0,look=(0,0),eyes=1.15,up=.4,item=(lambda x,y:jerky(x,y,.9,-4,0)) if t<.75 else None); G.W>G.H and halo(1450,361,1.1)
# ------------------------------------------------------------ reel hooks
@shot('m1')
def m1(t,d,T): b=rel('m1','And',-.05); S.bg('yardm' if t<b else 'rgp',z=1.12 if t<b else 1.1,x=shake(t,b,16)); (t<b) and (ff('crouch',960,520,1.0,1.0,1050,1600,yaw=.1,look=(0,-.9),mth='big',eyes=1.4,up=.9,brow=.9,blink=False if t<1 else None,hl=(-170,-180),hr=(170,-180),al=-110,ar=-70),ct(1400,860,1040,1640,.9,.70,look=(0,-.9),mth='grin',eyes=1.2),meatrain(T,24,800,X(.5,.52))); c=rel('m1','tasted',0); t>=b and ecu('gent1',960,540,yaw=.1,look=(0,0),mth='grin' if t<c else 'flat',talk=0 if t<c else .5*abs(math.sin(T*9)),eyes=1.2,up=.5,hl=(-225,235),hr=(200,-30),pr='fist',ar=-80,elb=-1,held=lambda a,q:forkm(q[0]+6,q[1]-30,1.15,10,0,t>c)); S.title('IT RAINED',t,-.3,b,WH,z=X(140,140),y=X(150,330)); S.title('MEAT',t,-.3,b,YEL,z=X(190,210),y=X(310,520)); S.title('PEOPLE ATE IT' if False else 'AND THEY ATE IT',t,b,99,YEL,z=X(150,124),y=X(150,350))
@shot('m2')
def m2(t,d,T): b=rel('m2','And',-.05); c=rel('m2','terrible',-.15); S.bg('mlab' if t<b else 'rgk',z=1.14,blur=2*(t<b)); (t<b) and (ff('bran',1300,790,1.0,.84,1060,1610,yaw=-.2,look=(-.4,-.6),mth='o',eyes=1.35,up=.8,blink=False if t<1 else None,**SHRUG),ff('kas',560,290,1.0,.84,1060,1590,yaw=.2,look=(.4,-.6),mth='o',eyes=1.35,up=.8,**SHRUG),meat(X(960,545),X(460,760)+16*math.sin(T*3),X(1.5,1.5),10*math.sin(T*2),0)); S.title('WHY DID',t,-.3,99,WH,z=X(120,140),y=X(140,340)); S.title('IT RAIN MEAT?',t,-.3,99,YEL,z=X(140,140),y=X(280,490))
@shot('m2','And',-.05)
def m2b(t,d,T): c=rel('m2','terrible',-.15); S.bg('rgk',z=1.1); frog(X(400,290),X(900,1350),X(1.6,1.25)*pop(t,.05),T); steakmeteor(X(1010,640),X(520,720),X(1.1,1.05)*pop(t,.2),24,T,0,(0,0,1)); nostoc(X(1540,790),X(900,1350),X(1.3,.95)*pop(t,.35),T,.8); S.over.append(lambda:rub(X(960,540),X(620,1060),X(1.3,1.1)*lerp(2.2,1.,cl((t-c)/.17)),-8,'TERRIBLE',(214,50,56)) if t>c else None); S.title('FIRST GUESSES',t,.05,99,WH,z=X(140,128),y=X(160,360))
@shot('m3')
def m3(t,d,T): b=rel('m3','fell',-.3); S.bg('vault',z=1.16,blur=3); jar(X(960,540),X(1010,1400),X(2.0,2.35),0,t=T,glowr=True); S.title('REAL JAR',t,-.3,99,WH,z=X(130,140),y=X(150,330)); 
@shot('m3','And',-.05)
def m3b(t,d,T): b=rel('m3','fell',-.1); S.bg('bare',z=1.1,y=-60*t); meatrain(T,12,1200,X(.6,.6),4); meat(X(960,540),X(560,960)+20*math.sin(T*4),X(2.2,2.2),T*90,0); S.title('IT FELL',t,b,99,WH,z=X(160,160),y=X(160,350)); S.title('FROM THE SKY',t,rel('m3','sky',-.35),99,YEL,z=X(150,134),y=X(310,500))
S.ready()
S.S=[q for q in S.S if q[1].__name__!='f8_']
S.S=[q for i,q in enumerate(S.S) if i+1>=len(S.S) or S.S[i+1][0]-q[0]>.12]; S.S[0]=(0.,)+S.S[0][1:]; S.end=S.L['h4'][1]+1.5
REELS=dict(r1='m1 b3 c1 c2 c3 c4 c5 c6 c7 f1 f2 f3 f4 f8 f9 f10 f11',r2='m2 d2 d3 d4 d5 d6 d7 d8 d9 e1 e2 e3 e4 e5 f1 f2 f3 f5 f7 f8',r3='m3 b1 a5 a6 f8 g1 g2 g3 g4 g5 g6 g7 h1 h2 h3 h4')
CUES=[('a1',None,.1,'creak',.15),('a1','Not',.5,'whoosh',.35),('a2',None,.30,'splash',.7),('a2','raining',0,'thuds',.6),('a3',None,.4,'glugk',.6),('a4',None,.05,'boom',.4),('a4','dropping',0,'thuds',.5),('a5','not',0,'meow',.35),('a6','ate',0,'chomp',.7),('b1',None,.05,'papr',.4),('b1',"We're",.1,'whoosh',.3),('b1','Mrs',0,'ding',.3),('b2','snowflakes',0,'bell',.2),('b2','two',0,'click',.4),('b2','red',0,'boing',.2),('b3',None,.1,'thuds',.45),('b3','football',0,'cheer',.3),('b4','awful',0,'heart',.5),('b5',None,0,'steps',.3),('b6','sign',0,'shing',.45),('b7',None,.1,'thunder',.25),('b8',"it's",.25,'chomp',.6),('b8','lunch',.1,'meow',.4),('c1','Word',0,'steps',.35),('c1','onto',0,'glugk',.6),('c2','taste',0,'chomp',.75),('c3','Mutton',0,'ding',.3),('c4','Venison',0,'ding',.3),('c5','trapper',.2,'boom',.4),('c5','Ellington',0,'drumm',.35),('c6',None,0,'growl',.3),('c7',None,.55,'chalk',.5),('c7','nobody',0,'boing',.2),('d1',None,.1,'papr',.5),('d2','meteor',0,'whoosh',.45),('d2','made',.1,'boing',.2),('d3','Probably',.1,'click',.3),('d4','frog',0,'ribbit',.6),('d4','Then',.1,'whoosh',.4),('d4','back',.1,'ribbit',.4),('d5',"isn't",.1,'brush',.4),('d5','nostoc',0,'glugk',.6),('d6','puffs',0,'rain3',.5),('d6','puffs',.3,'boing',.2),('d7',None,0,'shing',.4),('d8','One',0,'boom',.45),('d8','There',.2,'exhale',.3),('d9','meat',.5,'glugk',.6),('e1','Seven',0,'thuds',.35),('e2',None,.05,'pop',.4),('e2','Three',0,'pop',.4),('e3',"it's",.05,'stampy',.85),('e5','variety',-.2,'thuds',.45),('e5','So',0,'whoosh',.3),('f1',None,.2,'rooster',.3),('f2','up',0,'whoosh',.3),('f3',None,-.1,'squawk',.6),('f3',None,-.1,'boom',.4),('f4',None,.1,'chomp',.45),('f4','barely',0,'exhale',.35),('f4','scared',0,'squawk',.45),('f4','throws',0,'bleh',.6),('f5','goes',0,'bleh',.5),('f5','all',0,'bleh',.6),('f6','one',0,'tummy',.5),('f7',None,0,'tummy',.5),('f7',None,.62,'bleh',.8),('f7',None,.8,'bleh',.6),('f8','sign',.05,'brush',.4),('f8','meteor',.1,'brush',.4),('f8','vulture',-.05,'chalk',.5),('f8','vomit',.3,'meow',.45),('f9','smelled',0,'exhale',.25),('f9','right',-.2,'ding',.35),('f11','used',-.02,'stampy',.9),('g1','But',0,'shing',.35),('g2','closet',0,'creak',.4),('g2','Transylvania',0,'thunder',.5),('g2','Not',0,'brush',.45),('g3','jar',0,'shing',.5),('g3','Olympia',0,'ding',.3),('g4','test',0,'click',.4),('g4','goat',0,'baa',.6),('g6','jelly',.1,'thuds',.4),('g7','ate',0,'chomp',.5),('g7','ate',.5,'bleh',.25),('h1','party',0,'cheer',.5),('h2',None,0,'planeby',.4),('h2','drops',0,'leaves',.4),('h2','beef',0,'cheer',.35),('h4',None,.05,'papr',.5),('h4','wrapper',.60,'chalk',.5),('h4','wrapper',1.2,'chomp',.6),('h4','wrapper',1.55,'meow',.35),('m1',None,0,'thuds',.6),('m1','tasted',0,'chomp',.7),('m2',None,0,'whoosh',.4),('m2','And',.05,'ribbit',.5),('m2','terrible',0,'stampy',.7),('m3',None,0,'shing',.4),('m3','fell',0,'thuds',.5)]
from cut import FXS,j,Y,BED,SR
def _tone(d,f,a,lpf=2400): t=np.arange(int(d*SR))/SR; p=2*np.pi*np.cumsum(f(t))/SR; return Y.norm(Y.lp((np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*a(t),lpf))
def meow(): return _tone(.55,lambda t:520+260*np.sin(np.pi*np.minimum(1,t/.5))**1.,lambda t:np.minimum(1,t/.05)*np.clip((.55-t)/.2,0,1),2200)
def chomp(): return j(*[(i*.19,Y.fade(Y.bp(Y.nz(.09),300,2600),.004,.06),1-.15*i) for i in range(3)],(0,Y.woodk(),.4))
def thud(f=120): t=np.arange(int(.16*SR))/SR; return Y.norm(np.sin(2*np.pi*(f*np.exp(-t*9))*t)*np.exp(-t*24)+.35*Y.lp(Y.nz(.16)[:len(t)],900)*np.exp(-t*40))
def squawk(): return j((0,_tone(.26,lambda t:620-700*t,lambda t:np.minimum(1,t/.02)*np.clip((.26-t)/.1,0,1)*(1+.7*np.sin(2*np.pi*46*t)),2600),1),(.30,_tone(.34,lambda t:560-500*t,lambda t:np.minimum(1,t/.02)*np.clip((.34-t)/.14,0,1)*(1+.7*np.sin(2*np.pi*42*t)),2600),.9))
def bleh(): return j((0,_tone(.34,lambda t:210-240*t,lambda t:np.minimum(1,t/.03)*np.clip((.34-t)/.12,0,1)*(1+.6*np.sin(2*np.pi*31*t)),1300),1),*[(.16+i*.09,thud(150-10*i),.7) for i in range(4)])
def tummy(): return _tone(.7,lambda t:88+34*np.sin(2*np.pi*3.1*t),lambda t:np.sin(np.pi*t/.7)*(1+.8*np.sin(2*np.pi*17*t)),700)
def ribbit(): return j(*[(a,_tone(.13,lambda t,f=f:f+500*t,lambda t:np.sin(np.pi*t/.13)*(1+.8*np.sin(2*np.pi*62*t)),1700),1) for a,f in((0,190),(.17,250))])
def baa(): return _tone(.7,lambda t:330+14*np.sin(2*np.pi*9*t),lambda t:np.minimum(1,t/.05)*np.clip((.7-t)/.2,0,1)*(1+.55*np.sin(2*np.pi*9*t)),1900)
def rooster(): return j(*[(a,_tone(d_,lambda t,f=f,g=g:f+g*t,lambda t,d_=d_:np.minimum(1,t/.02)*np.clip((d_-t)/.06,0,1),2400),1) for a,d_,f,g in((0,.13,520,300),(.17,.13,600,300),(.33,.55,800,-380))])
FXS.update(meow=meow,chomp=chomp,thuds=lambda:j(*[(i*.11+.03*(i%3),thud(110+14*(i%4)),.6+.4*((i*7)%5)/5) for i in range(7)]),squawk=squawk,bleh=bleh,tummy=tummy,ribbit=ribbit,baa=baa,rooster=rooster,growl=lambda:Y.growl(.7),chalk=lambda:j((0,Y.brush(.3),.8),(.16,Y.click(),.6),(.28,Y.click(),.6)),glugk=lambda:j((0,Y.woodk(),.6),(.05,Y.glug(),1)))
BED.update(yard=('jungle',.035),yardm=('jungle',.030),ohio=('jungle',.035),fest=('jungle',.03),bare=('wind',.045),high=('wind',.06),heaven=('wind',.03),nite_=('night',.05),**{q:(None,0) for q in('mnews','space','mlab','mlab2','vault','rgo','rgt','rgp','rgk','rgg','rgb')})
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('yardm',z=1.06); man('crouch',420,1240,.92,1.3,yaw=.25,look=(.3,-.8),mth='big',eyes=1.45,up=.9,brow=.9,legs=False,hl=(-170,-150),hr=(170,-150),al=-110,ar=-70); meatrain(1.3,12,520,.62,21); man('gent1',1450,1490,1.16,1.3,yaw=-.15,look=(0,0),mth='grin',eyes=1.15,up=.4,legs=False,hl=(-170,-20),pl='fist',al=-100,elb=-1,held=lambda a,b:forkm(a[0],a[1]-30,1.2,-12,0)); return lambda:(big('IT RAINED MEAT',960,160,165,WH,None,-2,1.,1700),big('SOMEBODY ATE IT',960,310,135,YEL,None,-2,1.,1500))
    def c1():
        S.bg('yardm',z=1.16,blur=2); man('crouch',540,1980,1.30,1.3,yaw=.05,look=(0,-.8),mth='big',eyes=1.45,up=.9,brow=.9,hl=(-180,-150),hr=(180,-150),al=-110,ar=-70); [meat(a,b,k,r,i) for i,(a,b,k,r) in enumerate(((150,760,1.1,20),(930,700,1.2,-20),(300,1000,.8,50),(900,1060,.9,10),(110,1330,1.,-30),(980,1420,.9,30)))]; return lambda:(big('IT RAINED',540,370,170,WH,None,-2,1.,940),big('MEAT',540,580,240,YEL,None,-2,1.,940))
    def c2():
        S.bg('high',z=1.12,blur=2); vul(540,1330,1.45,1.3,fly=True,flap=.25,green=.75,cheek=1.,mth='flat',eyes=1.35,up=.7,blink=False); [vul(a,b,.42,1.3+i,fly=True,eyes=1.2) for i,(a,b) in enumerate(((200,820),(880,860)))]; return lambda:(big('WHAT DROPPED',540,350,130,WH,None,-2,1.,940),big('THE MEAT?',540,530,180,YEL,None,-2,1.,940))
    def c3():
        S.bg('vault',z=1.14,blur=2); jar(540,1590,2.45,0,t=1.3,glowr=True); return lambda:(big('IT FELL FROM',540,340,140,WH,None,-2,1.,940),big('THE SKY',540,500,180,YEL,None,-2,1.,940))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg'); art(1080,1920,c3,f'{D}/cover_r3.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
