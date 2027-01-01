"""The fake town on the bomber factory: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/town']
from props import *; import geo
S=Show('/home/claude/ink/town'); at_=S.at; shot=S.shot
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
_M={}; CF=dict(A=((-130,31,92),(-137,30,60)),B=((-119,46,34),(-121,46,22)))
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/town_geo_{n}_{G.W}.npy'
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
SHH=dict(hl=(-215,10),hr=(215,10),al=-150,ar=-30)
SEA=(-122.31,47.53); PH=(-157.95,21.36); US='United States of America'
def gl(xw,xt,yw=1040,yt=1590,s=1.,st=1.,sh=True,**k): s=X(s,st); x,y=X(xw,xt),X(yw,yt); sh and shadow(x,y,110*s); gull(x,y,s,S.now,**k)
def hz(xw,xt,yw,yt,k,kt,i,**m): hsi(X(xw,xt),X(yw,yt),X(k,kt),i,**m)
def cutb(T,move=0.,prop=1.):
    """the bombers and the people under the town"""
    y=X(1000,1570); w=X(900,1260); n=X(4,3); [b17((i*w+T*move)%(n*w)-w*.5+60,y-X(16,20),X(.76,1.12),T+i,1,prop) for i in range(n)]
def folk(T,y,s,L): [man(k,x,y+10*(i%2),s,T+i*.7,yaw=q,mth=('smile','flat','grin')[i%3],hr=(235,20+40*math.sin(T*9+i*2)),pr='fist',ar=-20,elb=-1) for i,(k,x,q) in enumerate(L)]
def sparks(x,y,T,n=9,k=1.):
    for i in range(n): u=(T*2.2+i*.37)%1; a=i*2.4; S.over.append(lambda x=x+math.cos(a)*130*u*k,y=y-abs(math.sin(a))*120*u*k+130*u*u*k,u=u:G.c.drawCircle(x,y,8*(1-u)*k+2,P((255,236,140),255*(1-u))))
def gag(t,n,title,q=None,b=.12,bgn='curt',**k):
    """THE RUNNING GAG: the critic gives the fake town a review"""
    S.bg(bgn,z=1.06,x=shake(t,b,10)); glow(X(960,540),X(560,960),X(700,700),(255,226,170),110); gl(520,540,950,1650,1.55,1.50,wing=.0,**k); u=pop(t,b); stars(X(1270,540),X(560,630),X(1.36,1.36)*max(.05,u),cl((t-b-.15)/.5)*n,T if False else 0,2*math.sin(S.now*2),title=title,q=q)
def peel(x,y,k,u): 
    """a corner of the burlap lawn, folded back"""
    with at(x,y,k): shp(poly((0,0),(-520*u,0),(0,-380*u)),(190,192,202),8,0); [line([(-480*u+i*80*u,-4),(-70*u*i*.9,-10)],4,(150,150,166)) for i in range(3)] if False else 0; shp(sm([(-520*u,0),(0,-380*u),(-120*u,-300*u),(-330*u,-330*u),(-420*u,-180*u)]),(176,150,96),8.5,.12); [line([(-440*u+i*50*u,-60*u-i*34*u),(-380*u+i*50*u,-150*u-i*26*u)],4,(130,108,66)) for i in range(6)]
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T):
    S.bg('air',z=1.30-.03*t,x=X(-60,-40)+20*t,y=-10); x,y=X(lerp(330,1060,t/d),lerp(250,720,t/d)),X(lerp(820,560,t/d),lerp(1290,940,t/d)); spy(x,y,X(1.0,1.05),X(68,42)+3*math.sin(T*2),T); S.title('SEATTLE, 1943',t,-.3,99,WH,z=X(150,140),y=X(190,420))
@shot('a1','your',-.25)
def a1b(t,d,T):
    S.bg('air',z=1.9,x=260*math.sin(t*1.3),y=120*math.cos(t*1.1))
    def g():
        p=skia.Path(); r=X(400,380); L=[(G.W/2-X(300,0),G.H/2-X(0,320)),(G.W/2+X(300,0),G.H/2+X(0,320))]
        for a in L: p.addCircle(a[0],a[1],r)
        p=skia.Simplify(p); G.c.save(); G.c.clipPath(p,skia.ClipOp.kDifference,True); G.c.drawPaint(P((34,24,40))); G.c.restore(); G.c.drawPath(p,LN(26,(70,64,90))); [line([(a[0]-40,a[1]),(a[0]+40,a[1])],5,WH) or line([(a[0],a[1]-40),(a[0],a[1]+40)],5,WH) for a in L]
    S.over.append(g); S.title('FIND THE FACTORY',t,rel('a1','find',-.15),99,YEL,z=X(140,112),y=X(200,400))
@shot('a2')
def a2(t,d,T): S.bg('air',z=1.5+.10*t,x=-40,y=-30); gl(960,540,860,1180,.95,1.0,sh=False,fly=True,look=(0,.8),mth='smile'); S.title('NICE LITTLE TOWN',t,rel('a2','nice',-.1),99,WH,z=X(140,116),y=X(190,420))
@shot('a3')
def a3(t,d,T):
    b=rel('a3','Trees',-.1); c=rel('a3',"Somebody's",-.1); S.bg('roof',z=1.06); u=pop(t,-.05); hz(560,390,920,1390,2.0*max(.05,u),1.75*max(.05,u),0); t>b and ftree(X(1180,850),X(930,1400),X(1.7,1.65)*pop(t,b),T,1); t>c and gl(1600,500,1040,1680,.95,1.10,look=(0,0),mth='smile')
    S.title('HOUSES',t,.0,b,WH,z=X(150,150),y=X(190,440)); S.title('TREES',t,b,c,GRN,z=X(150,150),y=X(190,440)); S.title('A LAWN',t,c,99,YEL,z=X(150,150),y=X(190,440))
@shot('a4')
def a4(t,d,T): b=rel('a4','chicken',-.12); S.bg('roof',z=1.5+.06*t,y=-60,blur=5); ftree(X(960,540),X(1330,1690),X(2.9,2.6),T,1); r=rng(5); t>b and [fea(X(960,540)+X(700,430)*math.cos(i*.9)*(.4+.6*cl((t-b)*2)),X(560,960)+X(330,420)*math.sin(i*.9)*(.4+.6*cl((t-b)*2))+60*(t-b),X(1.3,1.3)*pop(t,b),i*50+40*t,(252,250,240)) for i in range(12)]; S.title('CHICKEN FEATHERS',t,b,99,YEL,z=X(140,108),y=X(180,420))
@shot('a4','lawn',-.35)
def a4b(t,d,T): b=rel('a4','potato',-.15); u=eo(t/.5); S.bg('roof',z=1.12,x=30); peel(X(1560,1000),X(1000,1500),X(1.5,1.35),u); ff('dot',X(640,350),330,1.0,.92,1050,1590,yaw=.4,look=(.8,.5),mth='smirk',brow=-.2,hr=(300,X(40,40)),ar=10,hl=(-170,60),pl='fist',al=30); S.title('A POTATO SACK',t,b,99,YEL,z=X(140,124),y=X(180,420))
@shot('a5')
def a5(t,d,T): b=rel('a5','building',-.15); S.bg('cut',z=1.04,y=X(30,20)); cutb(T,60); folk(T,X(1000,1560),X(.30,.44),X((('wk1',300,.3),('dot',860,-.3),('wk2',1120,.3),('wk3',1680,-.3)),(('wk1',160,.3),('dot',560,-.3),('wk2',920,-.3)))); sparks(X(520,330),X(880,1400),T); S.title('30,000 PEOPLE',t,rel('a5','thirty',-.1),b,WH,z=X(150,124),y=X(190,430)); S.title('BOMBERS!',t,b,99,YEL,z=X(170,160),y=X(200,440))
@shot('a6')
def a6(t,d,T): S.bg('air',z=1.7,y=-20,x=40*t); S.title('NOBODY HOME',t,.15,99,WH,z=X(150,130),y=X(540,880))
@shot('a6',"It's",-.05)
def a6b(t,d,T):
    b=rel('a6','factory',-.05); S.bg('ext',z=1.06); k=X(1.,1.); y=X(.66*1080,.60*1920)+10-X(424,464); lift=X(150,170)*eo((t-.1)/.3)*(1-eo((t-b-.25)/.3)); tl=-9*lift/150; x0=G.W/2
    with at(x0,y-lift,X(1.,.95),tl): shp(rr(-X(790,500),-8,X(1580,1000),34,8),(206,154,104),8.5,.06); [ftree(x,-4,X(.50,.5),T,i+1,6) for i,x in enumerate(X((-640,-250,130,520),(-400,0,400)))]; [hsi(x,-2,X(.66,.66),i) for i,x in enumerate(X((-450,-60,330,700),(-205,205)))]
    for e in(-1,1): ex,ey=x0+e*X(330,335),y+X(250,262); shp(ell(ex,ey,66,72),WH,9,0); G.c.drawCircle(ex+14*math.sin(T*2),ey-22*(1 if lift>20 else 0),30,P(IN)); G.c.drawCircle(ex+14*math.sin(T*2)-9,ey-9-22*(1 if lift>20 else 0),9,P(WH))
    [line([(x0-90,y+X(330,340)),(x0,y+X(374,384)),(x0+90,y+X(330,340))],w,q) for w,q in((34,IN),(18,WH))]; S.title("IT'S A HAT",t,.1,b,YEL,z=X(150,150),y=X(1000-90,1290)); S.title('FOR A FACTORY',t,b,99,YEL,z=X(150,128),y=X(910,1290))
# ------------------------------------------------------------ B
@shot('b1',grade='dusk')
def b1(t,d,T): b=rel('b1','December',-.1); S.bg('coast',z=1.06,x=10*t); S.title('DECEMBER 1941',t,b,99,WH,z=X(130,120),y=X(300,560),r=0)
@shot('b1x')
def b1b(t,d,T): z=1.04+.03*t; mapshot('A',(),z,None,[(PH,'Pearl Harbor',X(190,210),X(90,110))],[(US,(226,150,60))])
@shot('b1x','now',-.2,grade='dusk')
def b1c(t,d,T):
    S.bg('coast',z=1.10)
    for i,x in enumerate(X((380,1540),(200,880))): a=.35*math.sin(T*.9+i*2)+(-.2 if i else .2); y=X(930,1560); S.over.insert(0,lambda x=x,a=a,y=y:G.c.drawPath(poly((x-14,y),(x+math.sin(a)*1500-150,y-1500),(x+math.sin(a)*1500+150,y-1500),(x+14,y)),P((255,244,190),84)))
    [ff(k,xw,xt,.80,.70,1060,1600,yaw=.1,look=(0,-.9),mth='flat',brow=.9,eyes=1.15,up=.4,sh=False) for k,xw,xt in(('wk1',650,230),('dot',960,540),('reader',1280,860))]
@shot('b2')
def b2(t,d,T):
    u=eio(t/(d*.8)); M=mp('B')[0]; q=M.xy(*SEA); z=lerp(1.03,X(1.9,1.8),u); c0=(lerp(G.W/2,q[0],u),lerp(G.H/2,q[1],u)); mapshot('B',(),z,c0,[(SEA,None,0,0)]); cx,cy=cl(c0[0],G.W/2/z,G.W-G.W/2/z),cl(c0[1],G.H/2/z,G.H-G.H/2/z); px,py=(q[0]-cx)*z+G.W/2,(q[1]-cy)*z+G.H/2; lab('Seattle',px,py-X(60,70),X(120,120),YEL)
@shot('b2','building',-.15)
def b2b(t,d,T): S.bg('ext',z=1.08+.03*t,y=X(20,0)); ff('dot',300,200,.62,.52,1040,1590,yaw=.4,look=(.6,-.8),mth='smile'); S.title('BOEING PLANT 2',t,rel('b2','Boeing',-.1),99,WH,z=X(140,124),y=X(170,430))
@shot('b2','makes',-.2)
def b2c(t,d,T): S.bg('fact',z=1.08,y=-10*t); b17f(X(960,540),X(960,1480),X(1.55,.92),T,0,.4); folk(T,X(1050,1590),X(.52,.50),X((('wk1',230,.5),('wk2',1690,-.5)),(('wk1',180,.5),('wk2',900,-.5)))); S.title('THE B-17',t,rel('b2','B-seventeen',-.1),99,YEL,z=X(160,160),y=X(190,420))
@shot('b2','busiest',-.25)
def b2d(t,d,T): b=rel('b2','more',-.1); S.bg('ext',z=1.10,y=X(40,0)); n=X(700,760); [b17((i*n+T*620)%(3*n)-n*.6,X(1020,1560)+14*(i%2),X(.62,.70),T+i,1) for i in range(3)]; S.title('10+ A DAY',t,b,99,YEL,z=X(180,170),y=X(200,430))
@shot('b3')
def b3(t,d,T): b=rel('b3','right',-.1); S.bg('airb',z=1.06+.05*t); S.title('HUGE',t,rel('b3','huge',-.1),b,WH,z=X(210,210),y=X(210,460)); S.title('GIANT BOX',t,b,99,YEL,z=X(160,150),y=X(190,440))
@shot('b3x',None,-.05)
def b3b(t,d,T):
    S.bg('airb',z=1.35,y=-20); bo=26*abs(math.sin(T*6)); x,y=X(960,560),X(470,870)-bo; k=X(1.,1.)*pop(t,-.05)
    S.over.append(lambda:(G.c.save(),G.c.translate(x,y),G.c.scale(k,k),shp(poly((-90,-300),(90,-300),(90,-110),(190,-110),(0,90),(-190,-110),(-90,-110)),(226,60,64),12,.08),text('HERE',0,-170,80,WH,'head'),G.c.restore()))
    S.title("YOU CAN'T MISS IT",t,.35,99,YEL,z=X(130,104),y=X(900,1260))
@shot('b4',cap=False)
def b4(t,d,T): S.bg('army',z=1.26,x=X(160,0),y=-20,blur=3); ecu('major',X(760,540),540,dy=X(40,0),yaw=.05,talk=tp(),mth='flat',brow=-.8,eyes=.85,look=(0,0),hr=(140,20),pr='fist',ar=-150,elb=-1); say('Hide it.',X(1440,540),X(470,400),t,.03,z=X(140,160),tail=X((-190,60),(0,20)),col=YEL)
@shot('b5',cap=False)
def b5(t,d,T): S.bg('fact',z=1.36,x=-40,blur=4); ecu('dot',X(1120,540),540,yaw=-.1,look=(-.2,0),talk=tp(),mth='flat',eyes=1.25,up=.6,brow=.5,hl=(-235,-20),hr=(235,-20),al=-150,ar=-30,tilt=-5); say('Hide it|where?',X(480,540),X(430,350),t,.03,z=X(130,140),tail=X((190,60),(0,20)))
@shot('b6')
def b6(t,d,T):
    b=rel('b6','roof',-.2); c=rel('b6','twenty',-.35); S.bg('airb' if t<c else 'so',z=1.5-.08*t if t<c else 1.06,y=-20 if t<c else 0)
    if t>c:
        nx,ny=X(5,4),X(4,5); w,h=X(290,228),X(150,126); x0,y0=G.W/2-(nx-1)*w/2,X(610,930)-(ny-1)*h/2
        for i in range(20): football(x0+(i%nx)*w,y0+(i//nx)*h,(w-14)*pop(t,c+i*.035),(h-12)*pop(t,c+i*.035))
    S.title('THE ROOF ALONE',t,b,c,WH,z=X(140,120),y=X(190,430)); S.title('20 FOOTBALL FIELDS',t,c,99,YEL,z=X(140,104),y=X(190,430))
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T): b=rel('c1','movies',-.3); S.bg('mgm',z=1.06); u=eo(t/.9); camf(X(1560,880),X(1000,1560),X(1.05,.95),T); G.c.save(); G.c.restore(); spotl(X(140,90),X(1010,1580),X(1.3,1.25),-14,True,1,X(700,420)); ff('major',lerp(-100,620,u),lerp(-160,360,u),1.0,.90,1050,1590,yaw=.35,walk=T*1.6 if u<.97 else None,look=(.7*math.sin(T*3),-.3),mth='flat',eyes=1.25,up=.5,brow=.4); S.title('HOLLYWOOD',t,b,99,YEL,z=X(170,150),y=X(180,430))
@shot('c2')
def c2(t,d,T): b=rel('c2','John',-.1); S.bg('mgm',z=1.24,y=-10,blur=3); ecu('det',X(960,540),540,dy=X(50,30),yaw=.1,look=(0,0),mth='grin',eyes=1.,up=.3,hr=(215,-190),pr='open',ar=-80+12*math.sin(T*9),hl=(-170,90),pl='fist',al=20,blink=False); S.title('JOHN DETLIE',t,b,99,YEL,z=X(140,140),y=X(150,360),x=X(960,540))
@shot('c2','designs',-.15)
def c2b(t,d,T): S.bg('mgm',z=1.10,x=-30); hz(1240,690,1000,1540,2.3,1.75,2); ff('det',520,250,.98,.86,1050,1600,yaw=.5,look=(.6,0),mth='smirk',hr=(300,X(-10,10)),pr='flat',ar=0,hl=(-170,60),pl='fist',al=30); S.title('MOVIE SETS',t,rel('c2','movie',-.1),99,WH,z=X(150,140),y=X(180,420))
@shot('c2','been',-.25)
def c2c(t,d,T): S.bg('so',z=1.06); oscar(X(960,540),X(900,1330),X(2.3,2.6)*max(.05,pop(t,-.02))); [star(X(960,540)+X(620,390)*math.cos(i*1.05+T*.3),X(560,930)+X(290,420)*math.sin(i*1.05+T*.3),X(40,38)*(1+.2*math.sin(T*6+i)),WH,6) for i in range(6)]; S.title('UP FOR AN OSCAR',t,.15,99,WH,z=X(140,120),y=X(180,400))
@shot('c2','married',-.25)
def c2d(t,d,T): b=rel('c2','Veronica',-.15); S.bg('sv',z=1.06); ff('vero',X(960,540),540,1.06,1.0,1060,1600,yaw=.0,look=(.2*math.sin(T*2),0),mth='smile',hr=(150,40),pr='fist',ar=160,elb=-1,hl=(-210,-40),pl='open',al=-130); fl=(T*3.1)%1; S.over.append(lambda:G.c.drawPaint(P(WH,150*max(0,1-fl*9)))); S.title('A MOVIE STAR',t,.1,b,WH,z=X(140,130),y=X(160,400)); S.title('VERONICA LAKE',t,b,99,YEL,z=X(140,124),y=X(160,400))
def flip_(x,y,k,a,i,real=True):
    """a house that is only a front: turn it and you see the sticks. a = angle in radians"""
    q=math.cos(a); G.c.save(); G.c.translate(x,y); G.c.scale(abs(q)+.03,1)
    if q>0: hsi(0,0,k,i,prop=False)
    else:
        with at(0,0,k): shp(rr(-150,-150,300,150,3),(222,188,130),8,.06); shp(poly((-184,-142),(-120,-270),(120,-270),(184,-142)),(214,176,120),8.5,.08); [line(z,16) or line(z,8,(176,120,76)) for z in(((-140,-10),(140,-140)),((-140,-140),(140,-10)),((-110,-255),(110,-150)),((110,-255),(-110,-150)),((-150,-148),(150,-148)))]; tube([(60,-120),(150,0)],15,(206,154,104),6)
    G.c.restore()
@shot('c3')
def c3(t,d,T): b=rel('c3','look',-.1); c=rel('c3','For',-.1); S.bg('mgm',z=1.16,x=40); a=math.pi*eio((t-.15)/.5)*(1 if t<b else 1-eio((t-b)/.4)); flip_(X(1200,640),X(1010,1540),X(2.7,2.2),a,0); ff('det',470,220,1.0,.84,1050,1600,yaw=.35 if t<c else .05,look=(.5,.1) if t<c else (0,0),mth='grin' if t>b else 'smirk',hr=(260,60),pr='flat',ar=10,hl=(-170,60),pl='fist',al=30,up=.6 if t>c else 0); S.title('FAKE',t,rel('c3','fake',-.15),b,RED,z=X(190,180),y=X(190,420)); S.title('LOOKS REAL',t,b,99,GRN,z=X(160,150),y=X(190,420))
@shot('c4')
def c4(t,d,T): b=rel('c4','flat',-.1); S.bg('roof2',z=1.06); ff('cap',640,330,1.0,.88,1050,1590,yaw=.4,look=(.8*math.sin(T*1.6),.1),mth='o',eyes=1.15,hr=(150,30),pr='fist',ar=-120,elb=-1); ff('major',1330,800,1.0,.88,1050,1590,yaw=-.35,look=(-.6,0),mth='flat',brow=-.4,eyes=.8,hl=(-60,70),hr=(60,70),pl='fist',pr='fist',al=10,ar=170); S.title('FLAT',t,b,rel('c4','ugly',-.1),WH,z=X(170,170),y=X(190,430)); S.title('UGLY',t,rel('c4','ugly',-.1),99,YEL,z=X(190,190),y=X(190,430))
@shot('c4','sees' if False else 'see',-.35)
def c4b(t,d,T): S.bg('roof2',z=1.5,blur=5); ecu('cap',X(960,540),540,s=1+.05*t,yaw=.05,look=(0,-.3),mth='o',eyes=1.4,up=1.,hl=(-225,235),hr=(225,235)); k=X(1.41,1.52); [star(X(960,540)+e*X(95,105)+4,X(652,1135),X(20,22)*(1+.3*math.sin(T*12)),YEL,3) for e in(-1,1)] if False else None
@shot('c5',cap=False)
def c5(t,d,T):
    b=rel('c5',"stage",-.5); u=eo((t-b)/.35); S.bg('roof2',z=1.12,blur=3)
    for e in(-1,1): 
        w=X(330,170); x=G.W/2+e*(G.W/2-w/2+ (1-u)*(w+60)); [shp(sm([(x+i*w/3-w/6-w/6,-30),(x+i*w/3+w/6-w/6,-30),(x+i*w/3+w/6-w/6,G.H+20),(x+i*w/3-w/6-w/6,G.H+20)]),((206,52,70),(190,44,64))[i%2],7,.1) for i in(-1,0,1,2)]
    ecu('cap',X(960,540),540,dy=X(70,0),s=.94,yaw=.1,look=(.2,-.2),talk=tp(),mth='big' if t>b else 'flat',eyes=1.3,up=.8,hl=(-235,-60) if t>b else (-200,235),hr=(235,-60) if t>b else (200,235),al=-140,ar=-40); say("That's not|a roof.",X(470,540),X(300,350),t,.02,b,z=X(100,120),tail=X((150,80),(0,20))); S.title("THAT'S A STAGE!",t,b,99,YEL,z=X(150,120),y=X(160,400))
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T):
    b=rel('d1x',None,-.1); c=rel('d1x','cars',-.1); e=rel('d1x','fifty-three',-.1); S.bg('roof2' if t<b else 'roof',z=1.06,y=shake(t,b,14)); 
    if t<b: ff('cap',X(960,540),540,.96,.92,1050,1590,yaw=.2*math.sin(T*3),look=(.5*math.sin(T*3),0),mth='grin',hl=(-235,-60),hr=(200,-60),al=-140,elb=-1,ar=-30,held=lambda a,q:mega(q[0]+10,q[1]-10,-24,.9)); S.title('ACTION!',t,.1,b,YEL,z=X(150,150),y=X(190,430))
    fl=lambda t0:-X(700,1100)*(1-back((t-t0)/.25)) if t<t0+.25 else 0
    [fcar(x,X(880,1200)+fl(c+i*.08)+(0 if i%2 else 40),X(1.0,.85),q) for i,(x,q) in enumerate(X(((420,(206,80,80)),(960,(70,140,180)),(1500,(230,180,80))),((240,(206,80,80)),(800,(70,140,180))))) if t>c+i*.08]
    [hz(xw,xt,1010,1580+20*(i%2),1.15,1.15,i) if False else hsi(X(xw,xt),X(1030,1610)+fl(e+i*.07),X(1.25,1.15),i) for i,(xw,xt) in enumerate(X(((260,0),(700,0),(1180,0),(1640,0)),((0,250),(0,810)))) if t>e+i*.07]
    S.title('STREETS',t,b,c,WH,z=X(160,160),y=X(190,430)); S.title('CARS',t,c,e,WH,z=X(180,170),y=X(190,430)); S.title('53 HOUSES',t,e,99,YEL,z=X(170,160),y=X(190,430))
@shot('d2')
def d2(t,d,T): u=t/d; x=X(lerp(700,1150,u),lerp(400,680,u)); S.bg('roof',z=1.10); bob=10*abs(math.sin(T*8)); ff('wk1',x,x,.86,.78,1070,1600,yaw=.35,walk=T*1.5,look=(.6,0),mth='grin',hl=(-170,-330),hr=(170,-330),al=-90,ar=-90); k=X(1.9,2.0); hsi(x,X(1070-.722*930,1600-.655*1230)-bob+X(0,0),X(1.25,1.45),2,prop=False); S.title('WOOD + CANVAS',t,.25,99,WH,z=X(120,118),y=X(930,1310))
@shot('d2','lot',-.3)
def d2b(t,d,T): b=rel('d2','shorter',-.1); S.bg('roof',z=1.16,x=-30,blur=1); hz(1170,720,1020,1560,2.15,1.95,4); ff('dot',560,300,1.06,.98,1060,1600,yaw=.4,look=(.6,.5),mth='flat',eyes=1.1,up=.5,hr=(280,X(-130,-120)),pr='flat',ar=0,hl=(-170,60),pl='fist',al=30); S.title('SHORTER THAN YOU',t,b,99,YEL,z=X(130,104),y=X(160,410))
@shot('d3',cap=False)
def d3(t,d,T): b=rel('d3','dog',-.15); S.bg('roof',z=1.5,x=-50,blur=5); hsi(X(1480,850),X(1180,1700),X(2.6,1.9),1); ecu('dot',X(760,400),380,s=.96,yaw=.3,look=(.6,.3) if t<b else (0,0),talk=tp(),mth='flat',brow=-.3,eyes=1.05,up=.4,hl=(-200,235),hr=(190,10),pr='open',ar=-40,elb=-1); say('Who lives|here?',X(1440,600),X(300,370),t,.02,b,z=X(110,130),tail=X((-200,70),(-60,20))); say('A dog?',X(1440,600),X(300,400),t,b,99,z=X(140,150),tail=X((-200,70),(-60,20)),col=YEL)
@shot('d4')
def d4(t,d,T): b=rel('d4','like',-.1); S.bg('roof',z=1.12,x=20); u=cl((t-b)/1.5); flat=cl((t-b-.1)/1.0); x=X(960,540); y=X(1000,1540); G.c.save(); G.c.translate(x,y); G.c.scale(1,2.3-1.3*flat); fcar(0,0,X(2.5,2.2),(206,80,80)); G.c.restore(); t>b and steamr(X(lerp(-300,1100,u),lerp(-350,560,u)),y-X(92*2.5*.6,92*2.2*.6)*0-X(170,150)*math.sin(math.pi*cl(u*1.0))*.9,X(1.25,1.05),T*2); S.title('FLAT CARS',t,.2,99,WH,z=X(150,150),y=X(170,410))
@shot('d4','steamroller',.62)
def d4g(t,d,T): gag(t,1,'CARS',None,mth='flat',eyes=.6,brow=-.6,look=(0,0))
@shot('d5',cap=False)
def d5(t,d,T): S.bg('roof',z=1.36,x=60,blur=4); ecu('cap',X(880,540),540,yaw=.1,look=(.4,-.9),talk=tp(),mth='grin',eyes=1.15,up=.6,hr=(215,-220),pr='point',ar=-80,hl=(-200,235)); say("From up there,|it's perfect!",X(1480,540),X(400,370),t,.05,z=X(92,112),tail=X((-210,60),(0,20)))
@shot('d6')
def d6(t,d,T): b=rel('d6','chicken',-.1); S.bg('sb',z=1.06); roll(X(560,250),X(960,1380),X(1.6,1.25),mesh=True); ftree(X(1180,690),X(980,1400),X(1.75,1.7)*max(.05,pop(t,.35)),T,1,bare=True); S.title('CHICKEN WIRE',t,b,99,WH,z=X(150,136),y=X(180,420))
@shot('d6','dip',-.25)
def d6b(t,d,T): u=eio(t/.45); S.bg('so',z=1.06); x=X(960,540); y=X(1000,1400); G.c.save(); G.c.translate(x,y-X(900,1020)+X(250,320)*u); G.c.rotate(180); G.c.scale(1,1); ftree(0,0,X(1.0,1.15),0,1,bare=True); G.c.restore(); bucket(x,y,X(2.6,2.7),T); S.title('TAR',t,rel('d6','tar',-.1),99,YEL,z=X(200,210),x=X(430,540),y=X(330,440))
@shot('d6','then',-.1)
def d6c(t,d,T): b=rel('d6','feathers',-.35); S.bg('sg',z=1.06,x=shake(t,b,14)); ftree(X(820,420),X(980,1400),X(1.85,1.7),T,1,bare=t<b); chick(X(1420,840),X(980,1420),X(1.8,1.6),T,bald=t>b,look=-1 if t>b else .2); t>b and [fea(X(960,540)+X(800,460)*math.cos(i*1.1)*(.3+.7*cl((t-b)*2.4)),X(560,950)+X(340,430)*math.sin(i*1.1)*(.3+.7*cl((t-b)*2.4)),1.2,i*60+60*t) for i in range(13)]; S.title('FEATHERS',t,b,99,YEL,z=X(170,160),y=X(180,420))
@shot('d7',cap=False)
def d7(t,d,T): S.bg('roof',z=1.24,x=-40,blur=3); ftree(X(1270,800),X(1150,1620),X(2.15,1.55),T,1); gl(600,360,1040,1560,1.5,1.55,look=(.9,-.1),mth='sad',eyes=1.2,up=.6,talk=tp(),brow=.8); say(X('Is that my aunt?','Is that|my aunt?'),X(960,540),X(170,380),t,.05,z=X(120,140),tail=(0,0))
@shot('d8')
def d8(t,d,T): b=rel('d8','Synthetic',-.15); c=rel('d8','Burlap',-.15); S.bg('roof',z=1.12+.03*t,x=30,blur=1); y=X(1060,1540); k=X(1.45,1.35); sgn(X(960,620),y,k); hz(1560,1010,1010,1500,1.5,.9,3); ff('wk2',430,200,.90,.80,1050,1590,yaw=.4,look=(.6,-.5),mth='grin',hr=(250,-90),pr='thumb',ar=-20,hl=(-170,60),pl='fist',al=30)
@shot('d9',cap=False)
def d9(t,d,T): S.bg('roof',z=1.4,x=50,blur=5); sgn(X(1500,850),X(1250,1560),X(1.25,.78),3); ecu('dot',X(760,400),400,yaw=.15,look=(0,0),talk=tp(),mth='smirk',eyes=.75,brow=-.2,hl=(-60,70),hr=(60,70),pl='fist',pr='fist',al=10,ar=170); say("At least|it's honest.",X(1460,540),X(250,380),t,.25,z=X(104,124),tail=X((-200,60),(-60,20)))
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): b=rel('e1','airfield',-.15); S.bg('tfield',z=1.08,x=14*t); [(ff(k,xw,xt,.80,.70,yw,yt,yaw=.3,look=(.4,.8),mth='smile',hr=(230,110),pr='fist',ar=50,hl=(60,60),pl='fist',al=40,held=lambda a,q:(tube([(a[0]-20,a[1]-40),(q[0]+70,q[1]+160)],16,(206,150,96),6),shp(rr(q[0]+10,q[1]+150+10*math.sin(S.now*5),130,46,14),(140,190,98),7,.1)))) for k,xw,xt,yw,yt in(('wk3',560,260,1030,1560),('wk1',1180,720,1050,1600))]; S.title('THE AIRFIELD TOO',t,b,99,YEL,z=X(140,112),y=X(180,420))
@shot('e2')
def e2(t,d,T): u=t/d; S.bg('tfield',z=1.14,x=-20,y=X(0,0)); x=lerp(X(-260,-460),X(1060,700),eo(u)); hz(1650,930,780,1180,.9,.66,0); ftree(X(1480,160),X(790,1190),X(.9,.8),T,2); b17(x,X(1010,1520),X(1.15,1.0),T,1); fcar(X(1700,870),X(1040,1600),X(.95,.75),(230,180,80)); S.title('REAL BOMBER',t,rel('e2','real',-.1),rel('e2','fake',-.1),WH,z=X(150,140),y=X(180,420)); S.title('FAKE STREET',t,rel('e2','fake',-.1),99,YEL,z=X(150,140),y=X(180,420))
@shot('e3')
def e3(t,d,T): b=rel('e3','pictures',-.1); S.bg('roof',z=1.12); hz(1240,760,960,1470,1.9,1.45,2); ff('dot',920,440,.92,.82,1050,1590,yaw=-.1,look=(-.3,0),mth='grin',hr=(190,-190+20*math.sin(T*9)),ar=-70,hl=(-150,90),pl='fist',al=20); ff('wk2',1560,840,.90,.80,1050,1600,yaw=-.3,look=(-.5,0),mth='smile',hr=(150,60),pr='fist',ar=160); camf(X(330,120),X(1040,1620),X(1.1,.80),T); fl=t-b; S.over.append(lambda:G.c.drawPaint(P(WH,230*max(0,1-fl*4))) if fl>0 else None); S.title('SMILE!',t,b,99,YEL,z=X(170,170),y=X(190,420))
@shot('e4',cap=False)
def e4(t,d,T): b=rel('e4',"Don't",-.1); c=rel('e4','house',-.05); S.bg('roof',z=1.3,x=-40,blur=4); a=86*eio((t-c)/.35) if t>c else 3*math.sin(T*3); G.c.save(); G.c.translate(X(1180,690),X(1130,1640)); G.c.scale(1,1); hs(0,0,X(2.5,2.0),*HP[0][:2],0,HP[0][2],prop=False,a=0) if t<c else (G.c.scale(1,max(.12,math.cos(math.radians(a)))),hs(0,0,X(2.5,2.0),*HP[0][:2],0,HP[0][2],prop=False)); G.c.restore(); t>c+.25 and smoke(X(1180,690),X(1060,1590),X(2.2,1.9),cl((t-c-.25)/.6)); ecu('dot',X(560,330),320,s=.92,yaw=.15 if t<c else .45,look=(0,0) if t<c else (.8,.6),talk=tp(),mth='grin' if t<c else 'wobble',eyes=1. if t<c else 1.3,up=0 if t<c else .6,hl=(-190,235),hr=(200,10),pr='open',ar=-50,elb=-1); say('Lovely day.',X(1280,540),X(210,390),t,.02,b,z=X(110,140),tail=X((-240,80),(-60,20))); say("Don't lean|on the house.",X(1300,540),X(200,370),t,b,99,z=X(100,126),tail=X((-240,80),(-60,20)),col=YEL)
@shot('e5')
def e5(t,d,T): b=rel('e5','night',-.1); S.bg('cut',z=1.06,y=X(24,16)); cutb(T,160); folk(T*1.4,X(1000,1560),X(.30,.44),X((('wk1',300,.3),('dot',900,-.3),('wk3',1500,.3)),(('wk1',200,.3),('wk3',860,-.3)))); [sparks(X(a,b_),X(860,1390),T+i*.3) for i,(a,b_) in enumerate(((620,300),(1260,800)))]; t>b and S.over.append(lambda:(G.c.drawRect(R(0,0,G.W,CY()+X(0,0)),P((20,20,70),int(140*cl((t-b)/.2)))),G.c.drawCircle(X(1640,840),X(130,430),X(60,70),P((255,246,206))))); S.title('DAY',t,rel('e5','Day',-.1),b,YEL,z=X(170,170),y=X(200,430)); S.title('AND NIGHT',t,b,99,WH,z=X(160,150),y=X(200,430))
@shot('e5','Almost',-.15)
def e5b(t,d,T): S.bg('sb',z=1.06); k=X(.42,.40); [b17t((i%X(6,4)+.5)*X(330,280)+20*math.sin(T+i),(i//X(6,4))*X(280,290)+X(140,300)-T*60%X(280,290)+X(60,60),k,0,True) for i in range(X(30,32))]; n=int(6981*eo(t/.8)); S.title('ALMOST 7,000',t,.05,99,YEL,z=X(190,150),y=X(590,960))
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T): b=rel('f1','fool',-.15); S.bg('air',z=1.16+.05*t); spy(X(lerp(500,800,t/d),lerp(300,480,t/d)),X(lerp(760,640,t/d),lerp(1240,1120,t/d)),X(.9,.9),X(66,45),T); qmark(T,X(1420,760),X(720,960),X(420,420)); S.title('DID IT WORK?',t,rel('f1','Did',-.1),99,WH,z=X(150,136),y=X(190,420))
@shot('f2')
def f2(t,d,T): b=rel('f2','stage',-.15); S.bg('roof',z=1.05); [spotl(x,X(1040,1620),X(1.2,1.0),-34,True,f,X(620,560)) for x,f in((X(170,90),1),(G.W-X(170,90),-1))]; ff('cap',X(960,540),540,.92,.90,1040,1590,yaw=.0,look=(.5*math.sin(T*2),-.1),mth='grin',hl=(-250,-60),hr=(250,-60),al=-150,ar=-30,up=.4); S.title('BIG STAGE',t,b,99,YEL,z=X(160,150),y=X(190,420))
@shot('f3',cap=False)
def f3(t,d,T): S.bg('roof',z=1.4,x=-40,blur=4,y=shake(t,.1,10)); ecu('cap',X(880,540),540,dy=X(0,30),yaw=.4,look=(.5,-.4),talk=0,mth='o',eyes=1.15,up=.5,brow=-.2,hr=(190,-130),pr='fist',ar=-60,elb=-1,hl=(-215,60),pl='fist',al=30,held=lambda a,q:mega(q[0]-40,q[1]-40,-16,1.0,1.,S.now)); say('Places,|everybody!',X(400,540),X(300,350),t,.03,z=X(110,140),tail=(0,0),col=YEL)
@shot('f4')
def f4(t,d,T): L=[('a',-9,'...'),(rel('f4','month',-.3),0,'1 MONTH'),(rel('f4','year',-.3),1,'1 YEAR'),(rel('f4','Three',-.12),2,'3 YEARS')]; i=max([j for j in(1,2,3) if t>=L[j][0]] or [0]); t0=L[i][0] if i else 0; S.bg(('roof','st','so','sp')[i],z=1.06,blur=0 if i else 1); u=cl((t-t0)/.18); (ff('cap',X(960,540),540,.96,.92,1050,1590,yaw=.3,look=(.4,-.9),mth='smile',eyes=1.1,hl=(-150,60),pl='fist',al=20) if i==0 else (clapb(X(960,540),X(560,960),X(1.55,1.45),-3,24*(1-u)**1.0,('WAITING',L[i][2])),gl(320,190,1040,1640,1.0+.0*i,.9,eyes=(0,1.,.75,.3)[i],mth='flat',tilt=(0,0,6,14)[i])))
@shot('f5',cap=False)
def f5(t,d,T): S.bg('seats',z=1.10,y=-20); gl(760,540,1010,1540,1.5,1.9,look=(.8*math.sin(T*2.4),0),mth='flat',eyes=1.25,up=.5,talk=tp()); [seat(x,X(1130,1700),X(1.9,1.8),(214,70,84)) for x in X((350,770,1190,1610),(130,540,950))]; say(X('Am I|early?','Am I early?'),X(1420,540),X(440,440),t,.1,z=X(130,136),tail=X((-210,60),(0,0)))
@shot('f6')
def f6(t,d,T): S.bg('roof',z=1.10,y=-20); [ff(k,xw,xt,.92,.74,1050,1590+15*(i%2),yaw=.1*(1-i),look=(.3*math.sin(T+i),-1),mth='flat',eyes=1.1,hr=(70,-215) if i==1 else None,hl=(-70,-215) if i==1 else None,pl='fist',pr='fist',al=-60 if i==1 else None,ar=-120 if i==1 else None,held=(lambda a,q:binoc(0,-790,1.5)) if i==1 else None) for i,(k,xw,xt) in enumerate((('dot',480,200),('major',960,540),('cap',1440,880)))]; fea(X(300,160)+t*X(260,160),X(420,640)+40*math.sin(T*2),1.4,40*math.sin(T*2)); S.title('NOBODY',t,.02,99,YEL,z=X(190,190),y=X(200,430))
@shot('f6','Not',-.05)
def f6b(t,d,T): b=rel('f6','enemy',-.1); S.bg('open',z=1.06,x=30*t); gl(960,540,X(1,1)*820,1300,1.0,1.1,sh=False,fly=True,look=(math.sin(T*3),0),mth='flat',eyes=1.15); S.title('0 ENEMY BOMBERS',t,b,99,WH,z=X(150,112),y=X(250,520))
@shot('f7')
def f7(t,d,T): S.bg('curt',z=1.06); ff('cap',X(960,540),540,1.02,1.0,1040,1600,yaw=.05,lean=0,look=(0,0),mth='grin',hl=(-240,-60),hr=(240,-60),al=-140,ar=-40); confetti(T,40); S.title('BIGGEST SHOW',t,rel('f7','biggest',-.1),99,YEL,z=X(140,130),y=X(190,420))
@shot('f7','And',-.1,grade='lamp')
def f7b(t,d,T): S.bg('seats',z=1.05); ff('cap',X(960,540),540,.86,.86,1110,1660,yaw=.05,look=(.6*math.sin(T*2),0),mth='wobble',eyes=1.15,brow=.9,hl=(-215,20),hr=(215,20),al=-140,ar=-40,sh=False); S.title('AUDIENCE: 0',t,rel('f7','audience',-.1),99,WH,z=X(160,140),y=X(190,420))
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): c=rel('g1','secret',-.2); S.bg('roof',z=1.36,x=40,blur=5,y=shake(t,c,14)); ecu('cap',X(960,540),540,yaw=.05,look=(0,0),talk=0,mth='big' if t<c else 'flat',eyes=1.1 if t<c else 1.3,up=.3 if t<c else .8,brow=.6 if t>c else 0,hr=(235,-205) if t<c else (235,20),pr='point' if t<c else 'open',ar=-80 if t<c else -40,hl=(-235,20) if t>c else (-200,235),al=-140 if t>c else None); S.over.append(lambda:rub(X(960,540),X(890,1300),X(1.25,1.15)*lerp(2.,1.,cl((t-c)/.15)),-7,'TOP SECRET',(214,50,56)) if t>c else None); S.title("CAN'T BRAG",t,rel('g1',"can't",-.1),c,WH,z=X(140,140),y=X(160,390))
@shot('g2')
def g2(t,d,T): b=rel('g2','summer',-.15); S.bg('porch',z=1.10,x=10*t); ff('reader',X(700,400),400,1.02,.96,1055,1600,yaw=.05,look=(.1,.7),mth='o',eyes=1.25,up=.8,hl=(-206,70),hr=(206,70),pl='fist',pr='fist',al=0,ar=180,elb=-1,held=lambda a,q:paper(0,-385,390,1,0,'THE TOWN|IS FAKE!',None,'SEATTLE NEWS')); S.title('SUMMER 1945',t,b,99,YEL,z=X(140,134),y=X(170,410)); t>.9 and say('Wait, what?',X(1380,700),X(470,640),t,.9,z=X(110,100),tail=X((-240,60),(-60,60)))
@shot('g2','war',-.25)
def g2b(t,d,T): S.bg('air',z=1.3-.04*t,y=-10); S.title('WAR: ALMOST OVER',t,.1,99,WH,z=X(140,108),y=X(540,900))
@shot('g3')
def g3(t,d,T):
    b=rel('g3','Houses',-.1); S.bg('roof2' if t>b-.02 else 'roof',z=1.06); up=lambda i:-X(900,1300)*eio((t-b-i*.16)/.55); L=X(((300,0),(820,1),(1400,2)),((270,0),(800,1)))
    for x,i in L: y=X(1000,1560)+up(i); line([(x,y-X(430,460)),(x,-100)],8); line([(x-110,y-X(330,350)),(x,y-X(430,460)),(x+110,y-X(330,350))],7); hsi(x,y,X(1.6,1.5),i)
    yy=X(1030,1610)+up(3); ftree(X(1720,540),yy,X(1.2,1.2),T,2); S.title('1946',t,.2,b,YEL,z=X(190,200),y=X(200,430)); S.title('GOING UP' if False else 'TOWN FOR SALE' if False else 'ALL GONE',t,rel('g3','trees',-.1),99,WH,z=X(170,160),y=X(200,430))
@shot('g4',cap=False)
def g4(t,d,T): S.bg('roof2',z=1.16,x=shake(t,0,20)); q=18*math.sin(T*16); x=X(1060,660)+q; ftree(x,X(960,1480)-X(60,80)*t,X(1.9,1.7),T,1); line([(x,-50),(x,X(960,1480)-X(60,80)*t-X(790,700))],9); gl(700,390,1020,1560,1.5,1.45,wing=1.,look=(.9,-.3),mth='o',eyes=1.35,up=1.,brow=1.,talk=tp(),sweat=True); say('My aunt!',X(420,540),X(230,400),t,.02,z=X(130,160),tail=(0,0),col=YEL)
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T): b=rel('h1','nobody',-.2); S.bg('roof2',z=1.08); ff('cap',X(820,420),420,.98,.92,1050,1590,yaw=.15,look=(.2,.6) if t<b else (0,0),mth='flat',brow=.8,eyes=1.05,hr=(150,-30) if t<b else (215,10),pr='fist' if t<b else 'open',ar=-110 if t<b else -30,elb=-1,hl=(-170,60),pl='fist',al=30); hz(1340,830,1020,1560,1.15,.95,4); S.title('NOW WHAT?',t,.3,99,WH,z=X(160,150),y=X(180,420))
def bprint(x,y,k,u=1.):
    with at(x,y,k): shp(rr(-330*u,-230,660*u,440,4),(60,110,186),8,.03); u>.9 and ([line(z,6,(226,240,252)) for z in(((-260,140),(260,140)),((-240,140),(-240,-60),(-90,-60)),((-90,140),(-90,-150),(90,-150),(90,140)),((90,-60),(240,-60),(240,140)),((-26,140),(-26,60),(26,60),(26,140)))],[shp(rr(-215+j*50 if j<3 else -35+j*50-20,-30+i*56,28,34,2),(60,110,186),4,0,line=(226,240,252)) for j in range(6) for i in range(2)]); [shp(rr(e*330*u-16,-240,32,460,12),(226,236,246),7,.1) for e in(-1,1)]
@shot('h2')
def h2(t,d,T): b=rel('h2','architect',-.15); S.bg('sb',z=1.06); bprint(X(1260,540),X(560,790),X(1.35,1.2),eo(t/.6)); ff('det',X(470,540),540,1.02,.80,1060,1640,yaw=.3,look=(.6,-.1) if G.H<G.W else (0,-.8),mth='smirk',hr=(260,-70) if G.H<G.W else (190,-60),pr='point',ar=-20 if G.H<G.W else -70,hl=(-170,60),pl='fist',al=30); S.title('ARCHITECT',t,b,99,YEL,z=X(150,150),y=X(170,400))
@shot('h2','Seattle',-.25)
def h2b(t,d,T): b=rel('h2','hospital',-.15); S.bg('hosp',z=1.05+.04*t); S.title('A REAL HOSPITAL',t,b,rel('h2','children',-.15),WH,z=X(140,112),y=X(160,410)); S.title('FOR CHILDREN',t,rel('h2','children',-.15),99,YEL,z=X(140,130),y=X(160,410)); ff('kid1',560,250,.56,.50,1050,1600,yaw=.2,look=(.3,0),mth='grin',hr=(190,-200+22*math.sin(T*9)),ar=-70); ff('kid2',1340,820,.54,.48,1050,1610,yaw=-.2,look=(-.3,0),mth='grin',hl=(-190,-200+22*math.sin(T*9+1)),al=-110)
@shot('h3')
def h3(t,d,T): b=rel('h3','Real' ,0); c=nth('h3','real',1); S.bg('hosp',z=1.8,x=X(-500,-300) if t<c else X(-760,-420),y=X(150,120),blur=2)if t<c else S.bg('sg',z=1.06); (ff('det',X(1120,640),640,1.04,.94,1060,1600,yaw=-.35,look=(-.6,0),mth='grin',hl=(-240,-70+14*math.sin(T*18)),pl='fist',al=-160,hr=(170,60),pr='fist',ar=150) if t<c else (PG.tree(X(1220,720),X(1040,1560),X(2.6,2.3),fir=False),gl(560,300,1030,1560,1.5,1.3,look=(.9,-.5),mth='smile',eyes=1.25,up=.6))); S.title('REAL WALLS',t,.0,c,WH,z=X(150,140),y=X(180,410)); S.title('REAL TREES',t,c,99,GRN,z=X(150,140),y=X(160,390))
@shot('h4',cap=False)
def h4(t,d,T): gag(t,5,'HOSPITAL',None,.0,mth='smile',eyes=1.1,up=.5,look=(0,0),talk=tp()); confetti(T,46)
@shot('h5')
def h5(t,d,T):
    b=rel('h5','fit',-.1); S.bg('hosp',z=X(2.2,2.3),y=X(330,300)); u=t/max(d,.1); ff('det',lerp(620,760,cl(t/1.2)),lerp(250,330,cl(t/1.2)),.98,.80,1060,1600,yaw=.3 if t<1.3 else 0,look=(.4,0) if t<1.3 else (0,0),walk=T*1.3 if t<1.2 else None,mth='grin',hr=(190,-190+20*math.sin(T*9)) if t>1.3 else None,ar=-70 if t>1.3 else None); ff('nurse',1200,750,.92,.76,1055,1590,yaw=-.2,look=(-.3,0),mth='smile'); ff('kid1',980,545,.60,.52,1060,1620,yaw=0,look=(0,0),mth='grin'); ff('kid2',1440,930,.58,.46,1060,1625,yaw=-.2,look=(-.3,0),mth='smile'); gl(330,120,1050,1640,.85,.62,look=(.6,0) if t<d-1.2 else (0,0),mth='smile',eyes=1.1); S.title('PEOPLE FIT!',t,b,99,YEL,z=X(150,140),y=X(170,400))
# ------------------------------------------------------------ hooks only the reels use
@shot('m1')
def m1(t,d,T): b=rel('m1','under',-.1); S.bg('cut',z=1.06+.03*t,y=X(26,16)); cutb(T,70); folk(T,X(1000,1560),X(.30,.44),X((('wk1',300,.3),('dot',860,-.3),('wk2',1120,.3),('wk3',1680,-.3)),(('wk1',160,.3),('dot',560,-.3),('wk2',920,-.3)))); sparks(X(520,330),X(880,1400),T); S.title('30,000 PEOPLE',t,-.3,99,WH,z=X(110,108),y=X(130,330)); S.title('HIDDEN HERE',t,-.3,99,YEL,z=X(110,108),y=X(240,444))
@shot('m1','And',-.08)
def m1b(t,d,T): b=rel('m1','fake',-.3); S.bg('roof',z=1.12); flip_(X(960,540),X(1010,1480),X(2.7,2.6),math.pi*eio((t-.25)/.6),1); S.title('ALL FAKE',t,b,99,RED,z=X(190,180),y=X(190,430))
@shot('m2')
def m2(t,d,T):
    b=rel('m2','disappear',-.15); S.bg('ext' if t<b+.12 else 'extn',z=1.08,y=X(20,-60),x=shake(t,b,16)); x0=G.W/2; y=X(.66*1080,.60*1920)+10-X(424,464)
    if t<b+.12:
        for e in(-1,1): ex,ey=x0+e*X(330,300)+3*math.sin(T*31),y+X(250,330); shp(ell(ex,ey,X(66,60),X(72,66)),WH,9,0); G.c.drawCircle(ex+16*math.sin(T*4),ey+8,26,P(IN)); G.c.drawCircle(ex+16*math.sin(T*4)-8,ey,8,P(WH))
        [line([(x0-90+i*30+3*math.sin(T*31),y+X(372,420)+(9 if i%2 else -9)) for i in range(7)],w,q) for w,q in((34,IN),(18,WH))]
    t>b and smoke(x0,y+X(260,300),X(5.2,4.6),cl((t-b)/.8))
    ff('major',X(330,540),540,.78,.74,1060,1640,yaw=.25 if t<b else 0,look=(.5,-.7) if t<b else (0,0),mth='flat' if t<b+.1 else 'o',brow=-.5 if t<b else .5,eyes=1. if t<b else 1.35,up=0 if t<b else .8,hr=(235,-205) if t<b else (215,10),pr='point' if t<b else 'open',ar=-80 if t<b else -30,hl=(-170,60) if t<b else (-215,10),pl='fist' if t<b else 'open',al=30 if t<b else -150,blink=False if t<1 else None)
    S.title('HIDE THIS',t,-.3,b,WH,z=X(150,140),y=X(150,340)); S.title('FACTORY',t,-.3,b,YEL,z=X(150,160),y=X(290,490)); S.title('POOF',t,b,99,YEL,z=X(190,200),y=X(190,430))
@shot('m2','So',-.05)
def m2b(t,d,T): b=rel('m2','Hollywood',-.15); S.bg('mgm',z=1.08); ff('det',X(960,540),540,1.04,1.0,1060,1600,yaw=.0,look=(0,0),mth='smirk',eyes=1.1,up=.6,hr=(215,-60),hl=(-170,60),pl='fist',al=30,elb=-1,ar=-30,held=lambda a,q:mega(q[0]-10,q[1]-10,-24,.9)); S.title('HOLLYWOOD',t,b,99,YEL,z=X(170,150),y=X(170,400))
S.ready()
S.S=[q for i,q in enumerate(S.S) if i+1>=len(S.S) or S.S[i+1][0]-q[0]>.12]; S.S[0]=(0.,)+S.S[0][1:]; S.end=S.L['h5'][1]+1.5
REELS=dict(r1='m1 b1 b1x b2 b3 b4 b5 d1 d1x d2 d3 d4 d6 d7 d8 d9 f1 f4 f5 f6 f7',r2='m2 c2 c4 c5 d1 d1x e1 e2 e3 e4 f2 f3 f4 f5 f6 g1')
CUES=[('a1',None,.1,'planeby',.45),('a1','find',0,'click',.4),('a2','nice',0,'bell',.25),('a3',None,0,'thud1',.5),('a3','Trees',0,'leaves',.5),('a3',"Somebody's",.05,'gull',.25),('a4','chicken',0,'leaves',.6),('a4','lawn',-.3,'papr',.6),('a5','thirty',0,'drill',.45),('a5','building',0,'boom',.4),('a6',"It's",0,'whoosh',.5),('a6','factory',.2,'boing',.3),
('b1x','looking',0,'wind1',.4),('b2','building',0,'boom',.35),('b2','B-seventeen',0,'engine2',.45),('b2','more',0,'engine2',.45),('b3','huge',0,'boom',.6),('b3x',None,0,'boing',.35),('b3x','miss',0,'thud1',.6),('b4',None,0,'drumm',.5),('b5',None,.6,'boing',.2),('b6','twenty',-.2,'cards',.5),
('c1',None,.1,'steps',.35),('c1','movies',0,'shing',.4),('c2','John',0,'ding',.35),('c2','Oscar',0,'cheer',.4),('c2','married',.1,'flashb',.5),('c2','Veronica',0,'flashb',.5),('c3','fake',-.1,'whoosh',.5),('c3','look',0,'whoosh',.5),('c3','For',0,'ding',.3),('c4','ugly',0,'boing',.25),('c5','stage',-.45,'shing',.5),('c5','stage',-.3,'cheer',.3),
('d1',None,.3,'snapb',.5),('d1x','cars',0,'thuds',.5),('d1x','fifty-three',0,'thuds',.7),('d2',None,.1,'steps',.35),('d2','shorter',0,'boing',.25),('d3','dog',.3,'bark',.45),('d4','like',0,'engine2',.5),('d4','steamroller',0,'crunch',.6),('d4','steamroller',.85,'ding',.35),('d5','perfect',0,'ding',.3),('d6','chicken',0,'chain',.25),('d6','tar',0,'glugk',.7),('d6','feathers',-.3,'squawk',.6),('d6','feathers',-.2,'leaves',.5),('d7',None,0,'gull',.35),('d8','puts',0,'chop',.5),('d8','Synthetic',0,'chop',.4),('d8','Burlap',0,'chop',.4),('d9','honest',.2,'ding',.25),
('e1','airfield',0,'brush',.5),('e1','streets',0,'brush',.4),('e2',None,0,'engine2',.6),('e2','fake',0,'honk',.4),('e3','pictures',-.05,'flashb',.7),('e4','house',0,'creak',.4),('e4','house',.25,'crash',.8),('e5',None,.2,'drill',.45),('e5','night',0,'drill',.4),('e5','seven',0,'planeby',.5),
('f1',None,.1,'planeby',.3),('f1','Did',0,'boing',.25),('f2','stage',0,'shing',.4),('f3',None,-.1,'honk',.3),('f4','month',-.15,'snapb',.7),('f4','year',-.15,'snapb',.7),('f4','Three',0,'snapb',.8),('f5',None,-.1,'creak',.35),('f6',None,.3,'wind1',.5),('f6','Not',.2,'gull',.35),('f7','biggest',0,'cheer',.5),('f7','audience',.1,'cough',.5),
('g1','secret',-.15,'stampy',.9),('g2',None,.2,'papr',.5),('g2','summer',0,'bell',.25),('g3','Houses',.1,'whoosh',.5),('g3','Houses',.3,'chain',.3),('g3','streets',0,'whoosh',.5),('g3','trees',0,'whoosh',.4),('g4',None,0,'squawk',.5),('h1','nobody',0,'thud1',.35),('h2',None,.1,'papr',.5),('h2','architect',0,'ding',.3),('h2','hospital',0,'shing',.4),('h3','walls',0,'knock',.7),('h3','trees',0,'leaves',.45),('h4',None,.1,'bell',.4),('h4','stars',0,'cheer',.5),('h5','fit',0,'cheer',.4),
('m1','under',0,'drill',.5),('m1',None,0,'thud1',.5),('m1','fake',-.3,'whoosh',.6),('m2',None,0,'drumm',.5),('m2','disappear',-.1,'whoosh',.5),('m2','Hollywood',0,'shing',.5)]
from cut import FXS,j,Y,BED,SR
def _tone(d,f,a,lpf=2400): t=np.arange(int(d*SR))/SR; p=2*np.pi*np.cumsum(f(t))/SR; return Y.norm(Y.lp((np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*a(t),lpf))
def meow(): return _tone(.55,lambda t:520+260*np.sin(np.pi*np.minimum(1,t/.5))**1.,lambda t:np.minimum(1,t/.05)*np.clip((.55-t)/.2,0,1),2200)
def chomp(): return j(*[(i*.19,Y.fade(Y.bp(Y.nz(.09),300,2600),.004,.06),1-.15*i) for i in range(3)],(0,Y.woodk(),.4))
def thud(f=120): t=np.arange(int(.16*SR))/SR; return Y.norm(np.sin(2*np.pi*(f*np.exp(-t*9))*t)*np.exp(-t*24)+.35*Y.lp(Y.nz(.16)[:len(t)],900)*np.exp(-t*40))
def squawk(): return j((0,_tone(.26,lambda t:620-700*t,lambda t:np.minimum(1,t/.02)*np.clip((.26-t)/.1,0,1)*(1+.7*np.sin(2*np.pi*46*t)),2600),1),(.30,_tone(.34,lambda t:560-500*t,lambda t:np.minimum(1,t/.02)*np.clip((.34-t)/.14,0,1)*(1+.7*np.sin(2*np.pi*42*t)),2600),.9))
def crash(): return j((0,Y.brush(.25),.5),(.05,thud(90),1),(.12,Y.woodk(),.7),(.2,thud(120),.6),(.3,Y.woodk(),.4))
def drill(): return j(*[(i*.07,thud(150+10*(i%2)),.5) for i in range(7)],*[(.75+i*.07,thud(140+10*(i%2)),.4) for i in range(6)])
def honk(): return _tone(.34,lambda t:330+0*t,lambda t:np.minimum(1,t/.02)*np.clip((.34-t)/.08,0,1)*(1+.3*np.sin(2*np.pi*30*t)),1500)
def bark(): return j(*[(a,_tone(.13,lambda t:420-900*t,lambda t:np.minimum(1,t/.01)*np.clip((.13-t)/.06,0,1)*(1+.6*np.sin(2*np.pi*50*t)),1500),1) for a in(0,.22)])
def cough(): return j(*[(a,Y.fade(Y.bp(Y.nz(.16),250,1400),.01,.1),1) for a in(0,.28)])
FXS.update(squawk=squawk,crash=crash,drill=drill,honk=honk,bark=bark,cough=cough,thud1=lambda:thud(100),thuds=lambda:j(*[(i*.10,thud(110+14*(i%4)),.8) for i in range(5)]),cards=lambda:j(*[(i*.07,Y.fade(Y.lp(Y.cloth(.12),2500),.01,.05),.7) for i in range(10)]),snapb=lambda:j((0,Y.woodk(),1),(.01,Y.snap(),.35)),flashb=lambda:j((0,Y.snap(),.6),(.03,Y.whoosh(.3),.6)),crunch=lambda:j(*[(i*.06,Y.fade(Y.bp(Y.nz(.1),200,1600),.005,.06),.8) for i in range(6)]),knock=lambda:j(*[(i*.17,Y.woodk(),1) for i in range(3)]),glugk=lambda:j((0,Y.woodk(),.6),(.05,Y.glug(),1),(.2,Y.glug(),.7)),wind1=lambda:Y.fade(Y.wind(1.8),.5,.8))
BED.update(air=('wind',.045),airb=('wind',.045),roof=('jungle',.030),roof2=('wind',.045),fact=('engine',.045),cut=('engine',.035),ext=('wind',.03),extt=('wind',.03),tfield=('wind',.035),coast=('sea',.05),hosp=('jungle',.03),porch=('jungle',.03),**{q:(None,0) for q in('mgm','army','curt','seats','st','so','sp','sb','sg','sv')})
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def town(y,k,L):
        for i,x in enumerate(L): hsi(x,y,k,i)
    def long():
        S.bg('cut',z=1.0); G.c.drawRect(R(-20,470,1960,640),P((40,84,104))); glow(960,760,760,(120,190,190),150); shp(rr(-40,452,2000,34,2),(206,154,104),9,0); [ftree(x,456,.80,1.,i+1) for i,x in enumerate((60,690,1290,1870))]; town(458,1.02,(370,990,1590)); b17f(1250,1180,1.20,1.3,0,.0); man('cap',330,1560,1.16,1.3,yaw=.1,look=(.1,0),mth='smirk',legs=False,eyes=1.05,hl=(-190,235),hr=(238,-215),pr='point',ar=-80); return lambda:big("IT'S ALL FAKE",1240,650,150,YEL,None,-2,1.,1100)
    def c1():
        S.bg('cut',z=1.0); G.c.drawRect(R(-20,800,1120,1200),P((40,84,104))); glow(540,1300,760,(120,190,190),150); shp(rr(-40,776,1200,40,2),(206,154,104),9,0); [ftree(x,780,.82,1.,i+1) for i,x in enumerate((40,540,1040))]; town(784,.98,(285,800)); b17f(540,1680,1.42,1.3); return lambda:(big("WHO'S HIDING",540,330,128,WH,None,-2,1.,940),big('UNDER HERE',540,1760,150,YEL,None,-2,1.,940) if False else big('DOWN HERE',540,1000,150,YEL,None,-2,1.,940))
    def c2():
        S.bg('roof',z=1.16,blur=2); man('cap',540,2050,1.36,1.3,yaw=.12,look=(0,0),mth='grin',eyes=1.15,up=.5,hl=(-170,60),pl='fist',al=30,elb=-1,hr=(215,-40),ar=-30,held=lambda a,q:mega(q[0]-10,q[1]-10,-24,.9)); return lambda:(big('HIDE A WHOLE',540,350,130,WH,None,-2,1.,940),big('FACTORY',540,530,200,YEL,None,-2,1.,940))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
