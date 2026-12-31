"""The man who mailed himself: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/bray']
from props import *; import geo
S=Show('/home/claude/ink/bray'); at_=S.at; shot=S.shot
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
_M={}; CF=dict(A=((-2,53.4,30),(-2.2,53.6,17)))
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/bray_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L=(),z=1.,c0=None,pts=(),lit=()):
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5; [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L: p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(YEL)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(60,60)/w)
    G.c=g0; c.restore(); return E
FL=dict(hl=(-60,90),hr=(60,90),pl='fist',pr='fist')
def dg(xw,xt,yw=1040,yt=1590,s=1.,st=1.,sh=True,**k): s=X(s,st); x,y=X(xw,xt),X(yw,yt); sh and shadow(x,y,220*s); dog(x,y,s,S.now,**k)
def df(xw,xt,yw,yt,s=2.,st=None,**k): s=X(s,st or s); f=-1 if k.get('flip') else 1; dog(X(xw,xt)-116*s*f,X(yw,yt)+300*s,s,S.now,**k)
def gag(t,b,fn,q='DELIVERED',col=(60,160,80),top=None,mood='flat',who='post',bgn='sort',r=-9,ry=None):
    """the running gag: the thing on the counter, the postman, the big rubber stamp"""
    v=shake(t,b,30); S.bg(bgn,z=1.10,x=v,y=v*.6,blur=2); y=X(880,1330); u=cl((t-b+.22)/.22); ff(who,X(330,250),215,.92,.80,1130,1500,sh=False,yaw=.35,look=(.7,.2) if t<b+.35 else (0,0),mth=mood,brow=-.3,eyes=.85,legs=False); shp(rr(-40,y,G.W+80,X(60,70),6),(206,146,92),9,.08); G.c.drawRect(R(-40,y+X(56,66),G.W+80,G.H),P((170,108,74)))
    fn(X(1160,640),y); S.over.append(lambda:rub(X(1160,560),ry or X(560,980),(lerp(2.4,1.,u) if u<1 else 1+.05*math.exp(-8*(t-b))*math.sin(40*(t-b)))*X(1.25,1.12) if t>b-.22 else 0,r,q,col)); top and S.title(top,t,b+.25,99,YEL,z=X(120,110),y=X(150,340))
def items(T,k=1.,n=6,rx=X,seed=0):
    L=[lambda x,y,s:turnip(x,y,s*.62,10*math.sin(T*3),T),lambda x,y,s:skull(x,y,s*.50,-8),lambda x,y,s:pan(x,y,s*.52,20),lambda x,y,s:slipper(x,y,s*.58,-12),lambda x,y,s:onion(x,y,s*.66,10),lambda x,y,s:collar(x,y,s*.68,-6),lambda x,y,s:pump(x,y,s*.55,30)]; return L[:n]
def qmark(T,x=None,y=None,z=None): S.over.append(lambda:big('?',x or X(960,540),y or X(640,900),(z or X(400,400))*(.92+.08*math.sin(T*4)),YEL,None,6*math.sin(T*3)))
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T): S.bg('door',z=1.30,x=X(-160,0),blur=4); ecu('post',1330,560,dy=X(-190,0),yaw=-.1,look=(-.25,.9) if t<1.3 else (0,0),mth='flat',brow=-.2,eyes=1.1,blink=False if t<1 else None,hl=(-104,150),hr=(104,150),pl='open',pr='open',al=-60,ar=-120,held=lambda a,b:turnip(0,X(-485,-420),X(.80,.86),3*math.sin(T*2),T)); S.title('DELIVER',t,-.3,99,WH,z=X(170,170),x=X(470,540),y=X(400,330)); S.title('THIS.',t,-.3,99,YEL,z=X(230,200),x=X(470,540),y=X(620,500))
@shot('a1','today',-.1)
def a1(t,d,T): b=rel('a1','turnip',-.12); S.bg('street',z=1.08,**drift(t,d,30)); ff('post',lerp(500,760,t/d),lerp(280,420,t/d),.92,.88,1050,1590,yaw=.6,walk=T*1.5,look=(.6,.1),mth='smile',hr=(170,60),pr='open',ar=-60,elb=-1,held=lambda a,q:turnip(q[0]+20,q[1]-110,.55,8*math.sin(T*8),T) if t>b else env(q[0]+30,q[1]-60,.5,-6)); S.title('A TURNIP',t,b,99,YEL,z=X(170,170),y=X(170,370))
@shot('a2')
def a2(t,d,T): b=rel('a2','wrapping',-.45); c=rel('a2','Just',-.05); S.bg('rayp',z=1.1); z=1+.10*eio(cl((t-c)/1.2)); turnip(X(960,540),X(600,960),X(1.9,1.95)*z,4*math.sin(T*2),T); S.title('NO BOX',t,.05,b,WH,z=X(140,140),x=X(370,540),y=X(300,360)); S.title('NO WRAPPING',t,b,c,WH,z=X(140,140),x=X(400,540),y=X(300,360),mw=X(680,900)); S.title('CARVED IN',t,rel('a2','carved',-.1),99,YEL,z=X(140,140),x=X(410,540),y=X(300,360),mw=X(700,900))
@shot('a3',cap=False)
def a3(t,d,T): S.bg('door',z=1.40,x=-60,blur=6); ecu('post',X(830,540),540,dy=X(-190,0),yaw=.1,look=(.1,0),talk=tp(),mth='flat',brow=.3,eyes=.8,hl=(-110,150),hr=(110,150),al=-60,ar=-120,held=lambda a,b:turnip(0,-400,.66,0,T)); say("It's a|turnip.",X(1500,540),X(430,400),t,.05,z=X(120,130),tail=X((-190,60),(0,30)))
@shot('a4')
def a4(t,d,T): b=.22; S.bg('sort',z=1.12,x=shake(t,b,20),blur=2); y=X(900,1300); u=eo(t/b); shp(rr(-40,y,G.W+80,70,6),(206,146,92),9,.08); G.c.drawRect(R(-40,y+60,G.W+80,G.H),P((170,108,74))); skull(X(960,520),lerp(-300,y-X(200,190),u),X(1.55,1.55),0,True); S.title('A SKULL',t,.2,99,WH,z=X(150,160),y=X(180,400))
@shot('a4','live',-.45)
def a4b(t,d,T): S.bg('rayo',z=1.1); dg(910,500,1010,1440,1.65,1.55,mth='grin',eyes=1.15,look=(0,0),tag='BRAY',stampd=True,tilt=8*math.sin(T*3)); S.title('A LIVE DOG',t,.12,99,YEL,z=X(150,150),y=X(150,360))
@shot('a5')
def a5(t,d,T): b=rel('a5','grown',-.12); c=rel('a5','bicycle',-.15); S.bg('street',z=1.08,**drift(t,d,24)); ff('post',480,205,.90,.76,1050,1560,yaw=.4,look=(.7,0),mth='flat',brow=.6,eyes=1.,); S.title('ONE DAY...',t,.1,99,WH,z=X(140,140),y=X(150,350))
@shot('a5','grown',-.4)
def a5b(t,d,T): c=rel('a5','bicycle',-.15); u=eo(t/.35); S.bg('rayb',z=1.1); t>c and bike(X(1440,800),X(1050,1580),X(1.15,.92)*pop(t,c),T,tag=True); ff('reg',X(820,400),400,1.05,1.0,1060,1590,yaw=.1,look=(0,0),mth='grin',eyes=1.15,up=.4,hl=(-200,-170-16*math.sin(T*9)),al=-110,hr=(170,40),pr='fist' if t>c else 'open',sq=.12*(1-u)); pst=1; S.title('A GROWN MAN',t,.1,c,WH,z=X(150,140),y=X(150,350)); S.title('AND A BICYCLE',t,c,99,YEL,z=X(150,130),y=X(150,350))
@shot('a6')
def a6(t,d,T):
    b=rel('a6','All',-.05); S.bg('rayt',z=1.1); L=items(T,1,7)
    if t>b: [f(X(960,540)+X(660,360)*math.cos(math.pi*(1.06+i*.147))*1.05,X(700,1010)+X(470,500)*math.sin(math.pi*(1.06+i*.147)),X(.86,.66)*pop(t,b+i*.09)) for i,f in enumerate(L)]
    ff('reg',960,540,.96,.92,1130,1620,yaw=0,look=(0,-.5) if t>b else (0,0),mth='grin',eyes=1.1,**(WAVE(T) if t>b else dict(hl=(-180,40),hr=(180,40)))); S.title('TRUE STORY',t,.15,b,YEL,z=X(170,160),y=X(180,370))
@shot('a6','And',-.05)
def a6b(t,d,T): S.bg('room',z=1.35,x=-40,blur=4); ecu('reg',X(960,540),540,yaw=.25,look=(.5,-.6),mth='smirk',brow=-.2,eyes=.95,tilt=5,hr=(95,-20),pr='point',ar=-100,elb=-1,hl=(-90,120))
@shot('a7')
def a7(t,d,T): b=rel('a7',"can't",-.1); S.bg('street',z=1.12); pbox(X(960,540),X(1050,1600),X(1.55,1.75),.04*math.sin(T*9),abs(math.sin(T*4))); qmark(T,X(1480,850),X(560,740),X(420,330)); S.title('ANYTHING',t,.2,99,YEL,z=X(160,170),x=X(440,540),y=X(480,400),mw=X(720,900))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): b=rel('b1','It',-.05); c=rel('b1','nineteen',-.25); S.bg('street',z=1.12,**drift(t,d,24)); ff('reg',1080,540,.98,.94,1070,1600,yaw=.15 if t<b else 0,look=(-.3,0) if t<b else (0,0),mth='grin' if t<b else 'smile',eyes=1.05,hr=(150,-150) if t<b else (170,180),pr='flat',ar=-150 if t<b else None,hl=(-170,150)); S.title('REGINALD BRAY',t,.35,b,YEL,z=X(130,116),x=X(480,540),y=X(330,360),mw=X(780,900)); S.title('1898',t,b,c,WH,z=X(200,190),x=X(480,540),y=X(360,370)); S.title('AGE 19',t,c,99,GRN,z=X(180,170),x=X(480,540),y=X(360,370))
@shot('b1','lives',-.15)
def b1b(t,d,T): LO=(-.12,51.5); u=eio((t-.15)/(d*.8)); M=mp('A')[0]; q=M.xy(*LO); z=lerp(1.03,X(2.4,2.2),u); mapshot('A',(),z,(lerp(G.W/2,q[0],u),lerp(G.H/2,q[1],u)),[(LO,None,0,0)],[('United Kingdom',(226,70,60))]); cx,cy=cl(lerp(G.W/2,q[0],u),G.W/2/z,G.W-G.W/2/z),cl(lerp(G.H/2,q[1],u),G.H/2/z,G.H-G.H/2/z); px,py=(q[0]-cx)*z+G.W/2,(q[1]-cy)*z+G.H/2; lab('London',px+X(170,40),py-X(50,70),X(90,86),YEL)
@shot('b1','Forest',-.05)
def b1c(t,d,T): S.bg('lond',z=1.06); x,y=MAPC(); y-=X(60,70); k=pop(t,.05); f=10*abs(math.sin(T*5)); shp(sm([(x,y-40-f),(x-54*k,y-150*k-f),(x,y-212*k-f),(x+54*k,y-150*k-f)]),(226,56,60),9,.14); G.c.drawCircle(x,y-150*k-f,20*k,P(WH)); lab('Forest Hill',x+X(300,240),y-X(150,-20)-X(0,190),X(96,84),YEL); lab('River Thames',X(420,300),X(420,720),X(66,56),(210,240,255))
@shot('b2')
def b2(t,d,T): S.bg('raybk' if False else 'rayb',z=1.1); rbook(X(960,540),X(600,960),X(1.55,1.85)*max(.05,back(t/.3)),-4+3*math.sin(T*2)); S.title('THE RULE BOOK',t,.5,99,YEL,z=X(140,120),y=X(150,340)); 
@shot('b2','And',-.05)
def b2b(t,d,T): b=rel('b2','really',-.1); S.bg('room',z=1.30,x=40,blur=4); ecu('reg',X(860,540),540,dy=X(-190,0),yaw=0,look=(.9*math.sin(T*2.2),0) if t<b else (0,0),mth='flat' if t<b else 'smirk',eyes=1.1 if t<b else .8,brow=-.3*(t>b),hl=(-96,150),hr=(96,150),al=-70,ar=-110,held=lambda a,q:rbook(8,-400,.62,0)); S.title('SOMETHING WEIRD',t,b,99,WH,z=X(120,110),x=X(1480,540),y=X(400,340),mw=X(720,900))
@shot('b3',None,-.12)
def b3b(t,d,T): b=.15; S.bg('room',z=1.06); shp(rr(X(620,170),X(700,1160),X(420,420),X(300,380),30),(214,90,84),9,.12); ff('reg',X(830,380),380,.86,.86,1060,1600,yaw=.1,look=(.3*math.sin(T*5),.8),mth='smile',eyes=.95,hl=(-120,110),hr=(120,110),al=-70,ar=-110,elb=-1,held=lambda a,q:(shp(poly((-190,-520),(0,-490),(190,-520),(190,-330),(0,-300),(-190,-330)),(212,60,64),8,.06),text('GUIDE',-96,-396,52,(255,240,206),'serif'),line([(0,-490),(0,-300)],6))); dg(1360,810,1060,1600,.72,.62,flip=True,mth='flat',look=(.5,-.3),eyes=1.1); S.title('HE READS IT',t,b,99,YEL,z=X(150,140),y=X(130,320))
@shot('b4')
def b4(t,d,T): b=rel('b4','living',-.15); S.bg('rayt',z=1.1); x,y=X(960,540),X(600,960); k=X(1.,.92); [shp(poly((x,y-330*k),(x+q*560*k,y-370*k),(x+q*560*k,y+330*k),(x,y+370*k)),PAP,9,.03) for q in(-1,1)]; [line([(x-500*k,y-(250-i*52)*k),(x-(60+40*(i%3))*k,y-(230-i*52)*k)],9,(170,154,144)) for i in range(11)]; t>b and rub(x+280*k,y+10*k,.62*pop(t,b),-6,'ANIMALS: OK',(60,150,90)); man('reg',X(960,540),X(1560,2120),X(.86,.86),T,legs=False,yaw=0,look=(0,-.8),mth='o' if t>b else 'flat',eyes=1.3 if t>b else 1.) if False else None; S.title('PAGE BY PAGE',t,.2,b,WH,z=X(110,110),y=X(150,330)); S.title('LIVING THINGS?!',t,b,99,YEL,z=X(130,118),y=X(150,330))
@shot('b4','As',-.05)
def b4b(t,d,T): S.bg('rayg',z=1.1); bee(X(960,540)+X(90,60)*math.sin(T*2),X(620,960)+50*math.sin(T*3),X(3.,2.8),T); S.title('BIGGER THAN A BEE',t,.25,99,YEL,z=X(130,112),y=X(150,350))
@shot('b4x',None,-.1)
def b4c(t,d,T): S.bg('po2',z=1.10,x=shake(t,.1,20),blur=3); eleph(X(1120,600),X(1070,1560),X(1.65,1.50),T,look=-.6 if t<.8 else 0); pstamp(X(820,330),X(560,1080),X(1.5,1.4),-8); ff('post',330,170,.80,.62,1060,1660,yaw=.4,look=(.9,-.6),mth='wobble',eyes=1.4,brow=.8,sweat=True) if G.W>G.H else None; S.title('SMALLER THAN AN ELEPHANT',t,.15,99,WH,z=X(110,80),y=X(130,340))
@shot('b5',cap=False)
def b5(t,d,T): S.bg('room',z=1.36,x=-60,blur=5); ecu('reg',X(860,540),540,yaw=.12,look=(.1,0),talk=tp(),mth='grin',eyes=1.25,up=.7,hr=(225,-215),pr='point',ar=-80,hl=(-120,130)); say('So, everything|in between!',X(1500,540),X(470,430),t,.05,z=X(96,116),tail=X((-190,30),(0,10)),col=YEL)
@shot('b6',cap=False)
def b6(t,d,T): S.bg('sort',z=1.20+.06*t,blur=4); ecu('post',X(880,540),540,s=1+.05*t,yaw=0,look=(0,0),talk=tp(),mth='wobble',brow=.9,eyes=1.4,up=.6,sweat=True,blink=False,hl=(-110,110),hr=(110,110)); say('Oh, no.',X(1530,540),X(420,400),t,.05,z=X(130,150),tail=X((-190,60),(0,30)))
# ------------------------------------------------------------ C
def box3(t,T,L,bgn,kz=1.):
    x,y=X(960,540),X(1060,1600); k=X(1.40,1.55); g=max([math.exp(-7*(t-a-.55)) if t>a+.55 else 0 for a,_ in L]+[0]); S.bg(bgn,z=1.10); pbox(x,y,k,.10*g*math.cos(20*g),max([1 if a+.05<t<a+.55 else 0 for a,_ in L]+[0]))
    for i,(a,f) in enumerate(L):
        u=(t-a)/.55
        if 0<u<1: xx=lerp(X(1700,1010) if i%2 else X(220,70),x,u); yy=lerp(y-X(560,560),y-400*k,u)-X(220,330)*math.sin(math.pi*u); s=lerp(1.,.42,u**2); f(xx,yy,s*X(.95,.95),u)
@shot('c1')
def c1(t,d,T): S.bg('street',z=1.12); pbox(X(560,330),X(1050,1590),X(1.40,1.30),.02*math.sin(T*5)); ff('reg',1300,730,.94,.88,1060,1600,yaw=-.45,look=(-.6,0),mth='smirk',eyes=.95,hl=(-250,40),elb=-1,al=180,pl='open',held=lambda a,b:onion(a[0]-40,a[1]-90,.62)); S.title('START SMALL',t,.1,99,YEL,z=X(130,130),y=X(140,350))
@shot('c1','onion',-.22)
def c1b(t,d,T):
    a=[.12,rel('c1','collar',-.25),rel('c1','slipper',-.25)]; q=[('AN ONION',onion,1.),('A COLLAR',collar,1.),('ONE SLIPPER',slipper,.95)]; i=sum(t>z for z in a[1:]); box3(t,T,[(a[j]+.42,lambda x,y,s,u,f=q[j][1],w=q[j][2]:f(x,y,s*w*1.1,200*u)) for j in range(3)],'rayt'); e=a[i]+.42; t<e+.02 and q[i][1](X(1700,1010) if i%2 else X(330,190),X(500,1040),X(1.1,1.05)*pop(t,a[i]-.12)*q[i][2],0); [S.title(q[j][0],t,a[j],a[j+1] if j<2 else 99,WH,z=X(150,140),y=X(140,340)) for j in range(3)]
@shot('c2')
def c2(t,d,T):
    b=rel('c2','bicycle',-.15); S.bg('sort',z=1.12,x=shake(t,.1,14)+shake(t,b,14),blur=3); ecu('post',X(700,540),540,dy=X(-180,40),yaw=0,look=(0,.8) if t<b+.5 else (0,0),mth='flat' if t<b else 'teeth',brow=.6,eyes=1.1 if t<b else 1.25,up=.4,hl=(-190,150),hr=(190,150),al=-70,ar=-110,held=lambda p,q:(pan(20,-440+shake(t,.1,14),.86,-4),t>b and pump(10,-520+shake(t,b,14),.80,8),onion(-120,-330,.4))); S.title('A FRYING PAN',t,.05,b,WH,z=X(130,130),x=X(1430,540),y=X(330,340),mw=X(740,900)); S.title('A BICYCLE PUMP',t,b,99,YEL,z=X(130,120),x=X(1430,540),y=X(330,340),mw=X(740,900))
@shot('c2','No',-.05)
def c2b(t,d,T): b=rel('c2','stamp',-.12); c=rel('c2','address',-.12); S.bg('rayp',z=1.1); pan(X(900,480),X(640,980),X(2.0,1.8),-6); x,y=X(860,450),X(620,960); t>b and pstamp(x+X(110,90),y-X(90,80),X(1.7,1.5)*pop(t,b),8); t>c and stick('R. BRAY',x-20,y+X(130,120),-4,pop(t,c),z=X(84,76)); S.title('NO BOX',t,.05,b,WH,z=X(150,150),y=X(140,350)); S.title('JUST A STAMP',t,b,c,YEL,z=X(140,130),y=X(140,350)); S.title('AND AN ADDRESS',t,c,99,YEL,z=X(140,120),y=X(140,350))
@shot('c3')
def c3(t,d,T): b=rel('c3','address',-.1); S.bg('room',z=1.12,blur=3); u=eo(t/.5); shp(rr(-40,X(880,1330),G.W+80,70,6),(214,160,104),9,.08); G.c.drawRect(R(-40,X(940,1390),G.W+80,G.H),P((186,122,84))); skull(X(980,540),X(660,1110),X(1.75,1.72)*max(.1,back(t/.3)),-3+1.5*math.sin(T*1.4),True); S.title('A RABBIT SKULL',t,.1,b,WH,z=X(140,126),y=X(150,350)); S.title('ADDRESS: NOSE',t,b,99,YEL,z=X(140,126),y=X(150,350))
@shot('c3','stamps',-.15)
def c3b(t,d,T): S.bg('rayo',z=1.1); z=X(2.8,2.5); skull(X(1180,720),X(700,1060),z,4,True); S.title('STAMPS: BACK',t,.05,99,GRN,z=X(140,130),y=X(150,350))
@shot('c4',cap=False)
def c4(t,d,T): S.bg('sort',z=1.24,blur=5); g=.5+.5*math.sin(T*6); ecu('post',X(720,400),400,yaw=.3,look=(.8,.5),talk=tp(),mth='wobble',brow=.9,eyes=1.35,blink=False,hl=(-120,130),hr=(210,60),ar=-20,elb=-1); skull(X(1440,760),X(800,1530),X(1.15,.86),6*math.sin(T*2),True,True,g); say("It's looking|at me.",X(1420,540),X(330,390),t,.05,z=X(110,120),tail=X((-190,60),(0,30)))
@shot('c5')
def c5(t,d,T): b=rel('c5','gets',-.05); gag(t,b,lambda x,y:(pan(x+X(190,130),y-X(170,150),X(.8,.62),-10),onion(x-X(250,190),y-X(120,110),X(.9,.8)),slipper(x-X(20,20),y-X(66,60),X(.8,.7)),skull(x+X(20,0),y-X(260,240),X(.72,.6),-4)),ry=X(330,760))
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T): b=rel('d1','makes',-.1); S.bg('room',z=1.26,x=-30,blur=4); ecu('reg',X(760,540),540,dy=X(-190,0),yaw=.15,look=(.2,.8),mth='smirk',brow=-.5,eyes=.8,hl=(-130,150),hr=(110,120),pr='fist',ar=80,held=lambda a,q:(shp(rr(-190,-430,380,30,4),PAP,7,.04),BP.quill(q[0]+4,q[1]+30,.9,18) if False else tube([(q[0]-14,q[1]+40),(q[0]+30,q[1]-70)],14,(240,180,70),6))); S.title('HARD MODE',t,b,99,YEL,z=X(160,160),x=X(1420,540),y=X(400,370),mw=X(700,900))
@shot('d1','writes',-.15)
def d1b(t,d,T): S.bg('rayb',z=1.1); pcard(X(960,540),X(620,960),X(2.1,1.85)*max(.1,back(t/.3)),-3+2*math.sin(T*2),mir=True); S.title('BACKWARDS',t,rel('d1','backwards',-.1),99,WH,z=X(150,150),y=X(150,370))
@shot('d1','You',-.05)
def d1c(t,d,T):
    b=rel('d1','mirror',-.1); S.bg('sort',z=1.18,blur=4); ff('post',X(420,215),215,.98,.78,1100,1560,yaw=.4,look=(.8,.1),mth='o' if t>b else 'flat',eyes=1.3 if t>b else .8,brow=.5 if t>b else -.6,up=.6*(t>b)); 
    if t<b: pcard(X(1240,650),X(600,960),X(1.6,1.30),4,mir=True)
    else:
        x,y=X(1260,640),X(560,900); k=pop(t,b); shp(ell(x,y,X(500,390)*k,X(380,330)*k),GOLD,10,.08); shp(ell(x,y,X(460,356)*k,X(340,296)*k),(206,234,244),7,0); pcard(x,y,X(1.35,1.10)*k,2); G.c.drawPath(sm([(x-X(330,250),y-X(190,150)),(x-X(250,190),y-X(250,210))],False),LN(16,WH,220)); tube([(x,y+X(380,330)*k),(x,y+X(560,520)*k)],34,GOLD,8)
    S.title('OH!',t,b+.2,99,YEL,z=X(170,170),x=X(420,540),y=X(170,370))
@shot('d2',cap=False)
def d2(t,d,T): gag(t,.18,lambda x,y:pcard(x,y-X(230,210),X(1.25,1.1),4,mir=True),ry=X(940,1430))
@shot('d3')
def d3(t,d,T):
    b=rel('d3','poem',-.12); S.bg('raypk',z=1.1); x,y=X(960,540),X(620,960); k=X(1.,1.)*max(.1,back(t/.3))
    with at(x,y,k,-2+1.5*math.sin(T*2)): card(0,0,X(900,840),X(660,700),1,0,PAP); [line([(-X(370,340),-X(210,220)+i*66)]+[(-X(370,340)+j*40,-X(210,220)+i*66+(8 if j%2 else -6)) for j in range(1,X(13,12)-(i%3)*2)],7,(110,110,160)) for i in range(7)]; w=cl((t-.8)/.5); G.c.drawRect(R(-X(376,346),-X(210,220)+3*66-34,X(410,410)*w,58),P((255,226,110))); text('...Forest Hill...',-X(366,336),-X(210,220)+3*66+14,56,(190,44,48),'serif','l'); pstamp(X(360,320),-X(230,250),1.1,6)
    S.title('A POEM',t,b,99,YEL,z=X(150,150),y=X(140,350))
@shot('d3','mom',-.25)
def d3b(t,d,T): S.bg('parl',z=1.08); w=20*math.sin(T*10); ff('mum',800,430,.96,.92,1060,1590,yaw=.05,look=(.1,.8),mth='smile',eyes=.95,hl=(-90,60+w*.4),hr=(90,60-w*.4),pl='fist',pr='fist',al=-40,ar=-140,held=lambda a,b:(knit(0,-420,.62,3),line([(-120,-560+w),(40,-480-w)],12,(120,80,60)),line([(120,-560-w),(-40,-480+w)],12,(120,80,60)))); yarn(X(1250,790),X(1000,1520),X(1.5,1.3)); line([(X(1250,790),X(1000,1500)),(X(1120,680),X(1060,1580)),(X(960,520),X(760,1270))],7,(200,70,130)); S.title('CROCHETED MAIL',t,.7,99,WH,z=X(130,114),y=X(130,330))
@shot('d4',cap=False)
def d4(t,d,T): b=rel('d4','Not',-.05); S.bg('parl',z=1.35,x=-60,blur=5); ecu('mum',X(840,540),540,dy=X(-190,0),yaw=.1,look=(.15,0),talk=tp(),mth='smile',brow=.3,eyes=1.,hl=(-120,150),hr=(120,150),al=-70,ar=-110,held=lambda a,q:knit(0,-410,.66,-3)); say("It's a letter,|dear.",X(1510,540),X(430,400),t,.05,b,z=X(100,110),tail=X((-190,40),(0,20))); say('Not a sock.',X(1510,540),X(430,440),t,b,99,z=X(110,124),tail=X((-190,60),(0,30)),col=YEL)
@shot('d5',cap=False)
def d5(t,d,T): S.bg('sort',z=1.24,blur=5); ecu('post',X(860,540),540,dy=X(-190,0),yaw=0,look=(0,0),talk=tp(),mth='sad',brow=.9,eyes=.9,tilt=-5,hl=(-120,150),hr=(120,150),al=-70,ar=-110,held=lambda a,q:knit(0,-400,.62,5)); say('I miss|the turnip.',X(1510,540),X(430,400),t,.05,z=X(110,124),tail=X((-190,50),(0,30))); 
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): b=rel('e1','And',-.05); S.bg('room',z=1.08); ff('reg',640,340,.94,.90,1060,1590,yaw=.35 if t>b+.3 else 0,look=(.8,.7) if t>b+.3 else (.6*math.sin(T*2),-.6),mth='smirk',brow=-.3,eyes=.95,hr=(100,-30) if t<b+.3 else (170,170),pr='point' if t<b+.3 else 'open',ar=-100 if t<b+.3 else None,elb=-1); dg(1300,720,1060,1590,1.10,.92,flip=True,mth='smile' if t<b+.5 else 'flat',eyes=1. if t<b+.5 else 1.35,up=.8*(t>b+.5),look=(.6,-.6),wag=1. if t<b+.5 else 0.); S.title('ALIVE',t,rel('e1','alive',-.1),b,WH,z=X(170,170),y=X(150,350)); S.title('UH-OH',t,b+.6,99,YEL,z=X(160,160),y=X(150,350))
@shot('e2',cap=False)
def e2(t,d,T): b=rel('e2','Hold',.1); S.bg('room',z=1.30,x=50,blur=4); s=X(2.0,1.65); dog(X(1080,640)-116*s,X(560,1080)+300*s,s,T,mth='flat',eyes=1.2,look=(0,-.9) if t<b+.5 else (0,0),up=.7,wag=0,stampd=t>b); hx=X(1180,690); hy=X(360,900)-X(260,240)*(1-eo(t/b) if t<b else eo((t-b-.12)/.4)); tube([(X(1900,1130),hy-X(200,250)),(X(1540,930),hy-X(80,100)),(hx+60,hy)],X(120,110),TW,10); hand(hx+20,hy,X(2.1,1.9),(252,208,172),'flat',X(168,160),-1); t<b and pstamp(hx-X(120,110),hy+20,1.3,6); say('Good boy.',X(470,540),X(330,400),t,.05,b-.1,z=X(110,130),tail=(0,0)); say('Hold still.',X(470,540),X(330,400),t,b-.1,99,z=X(110,130),tail=(0,0),col=YEL)
from cast import hand
@shot('e3')
def e3(t,d,T): S.bg('door',z=1.12,x=X(-60,0)); ff('reg',480,250,.88,.78,1060,1480,yaw=.4,look=(.7,.3),mth='grin',hl=(-190,-190+26*math.sin(T*9)),al=-110); dg(1300,690,1070,1470,1.25,1.02,mth='smile',tag='BRAY',stampd=True,eyes=1.05,look=(0,0)); S.title('IRISH TERRIER',t,.2,99,YEL,z=X(130,130),y=X(130,320))
@shot('e3','mailed',-.1)
def e3b(t,d,T): b=rel('e3','lives',-.4); u=t/d; S.bg('street',z=1.10,x=lerp(-60,60,u)); x=lerp(420,900,u) if G.W>G.H else lerp(120,380,u); ff('post',x,x,.90,.80,1050,1470,yaw=.6,walk=T*1.6,look=(.6,.5),mth='flat',brow=.3,hr=(170,60),pr='fist',ar=20,elb=-1); dx=x+X(520,390); line([(x+X(170,140),X(630,1050)),(x+X(330,240),X(780,1190)),(dx+X(60,50),X(800,1230))],9,(120,70,56)); dg(dx,dx,1050,1490,.92,.78,walk=T*2.2,mth='grin',tag='BRAY',stampd=True,look=(.5,0)); S.title('TO A FRIEND',t,rel('e3','friend',-.1),99,WH,z=X(130,130),y=X(130,340))
@shot('e4')
def e4(t,d,T): b=rel('e4','walk',-.1); S.bg('street',z=1.45,x=lerp(-160,160,t/d),blur=5); df(960,540,540+24*abs(math.sin(T*9)),1000+24*abs(math.sin(T*9)),2.0,2.0,mth='grin',eyes=1.15,look=(0,0),stampd=True,tag='BRAY',tilt=7*math.sin(T*9)); S.title('BEST WALK EVER',t,b,99,YEL,z=X(130,120),y=X(130,340))
@shot('e5',cap=False)
def e5(t,d,T): gag(t,.18,lambda x,y:dog(x-X(40,60),y+4,X(1.12,.98),T,mth='grin',tag='BRAY',stampd=False,eyes=1.1,look=(0,0)),mood='smile',r=-7,ry=X(960,1450))
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T):
    b=rel('f1','dog',-.1); S.bg('rayb',z=1.1); S.title('WORKS',t,.45,99,GRN,z=X(150,150),y=X(160,360)); turnip(X(560,540),X(640,680),X(1.25,.80)*pop(t,.05),4*math.sin(T*2),T)
    if t>b: k=pop(t,b); dog(X(1300,490),X(960,1500),X(1.3,1.12)*k,T,mth='grin',tag='BRAY',eyes=1.1)
    for a,x,y in((.55,X(790,810),X(840,880)),(b+.45,X(1690,900),X(840,1330))): t>a and S.over.append(lambda x=x,y=y,a=a:(line([(x-60,y),(x-16,y+46),(x+74,y-64)],50),line([(x-60,y),(x-16,y+46),(x+74,y-64)],30,(96,206,110))))
@shot('f1','And',-.05)
def f1b(t,d,T): S.bg('rayt',z=1.1); lineup(t,T); b=rel('f1','more',-.2); t>b and qmark(T,X(880,540),X(760,1060),X(420,380)); S.title('ONE MORE THING',t,b,99,YEL,z=X(130,124),y=X(130,340))
def lineup(t,T): bee(X(330,220),X(640,760),X(1.2,1.),T); eleph(X(1510,830),X(1000,1520),X(1.0,.72),T,True,.5); 
@shot('f2',cap=False)
def f2(t,d,T): S.bg('rayt',z=1.1,x=shake(t,.12,16)); lineup(t,T); u=back(t/.28); ff('reg',880,500,1.02*(.6+.4*u),.96*(.6+.4*u),1060,1590,yaw=0,look=(0,0),mth='grin',talk=tp(),eyes=1.2,up=.7,hl=(-70,40),hr=(70,40),pl='point',pr='point',al=-20,ar=200,elb=-1,front=None); say('Me.',X(880,540),X(170,440),t,.05,z=X(180,190),tail=(0,0),col=YEL)
def counter(): y=X(720,1180); shp(rr(-40,y,G.W+80,X(60,66),6),(206,146,92),9,.08); G.c.drawRect(R(-40,y+X(56,60),G.W+80,G.H),P((186,122,84))); [shp(rr(a,y+X(96,110),X(280,300),X(400,460),8),(170,108,74),7,.05) for a in np.arange(X(30,30),G.W,X(320,345))]
@shot('f3')
def f3(t,d,T): b=rel('f3','asks',-.1); S.bg('po2',z=1.05); man('clerk',X(1300,760),X(1130,1580),X(.86,.86),T,yaw=-.35,look=(-.8,.1),mth='smile' if t<b else 'flat',eyes=1. if t<b else 1.35,up=.6*(t>b),legs=False); counter(); u=eo(t/1.1); man('reg',X(lerp(100,640,u),lerp(-100,330,u)),X(1090,1640),X(.94,.92),T,yaw=.45,look=(.7,-.1),walk=T*1.6 if u<.98 else None,mth='grin',eyes=1.05,hr=(200,-30) if t>b else (150,200),pr='open',ar=-40 if t>b else None,elb=-1); S.title('1900',t,.1,b,WH,z=X(200,190),y=X(300,560) if False else X(200,340)); S.title('MAIL ME HOME',t,b+.4,99,YEL,z=X(140,124),y=X(180,340))
@shot('f3','bike',-.35)
def f3b(t,d,T): S.bg('po2',z=1.18,blur=3); bike(X(1060,560),X(1040,1520),X(1.45,1.25)*pop(t,.1),T*2); ff('reg',430,200,.98,.80,1080,1560,yaw=.4,look=(.6,.4),mth='grin',hr=(250,30),pr='open',ar=-10,elb=-1); S.title('AND THE BIKE',t,.2,99,YEL,z=X(140,130),y=X(140,340))
@shot('f4',cap=False)
def f4(t,d,T): S.bg('po2',z=1.38,blur=5); ecu('clerk',X(860,540),540,yaw=.1,look=(.2,0),talk=tp(),mth='flat',brow=-.2,eyes=.75,hl=(-120,130),hr=(150,40),pr='fist',ar=-50,elb=-1,held=lambda a,b:tube([(b[0]-20,b[1]+30),(b[0]+30,b[1]-80)],13,(240,180,70),6)); say('Is it|fragile?',X(1500,540),X(430,400),t,.05,z=X(120,130),tail=X((-190,50),(0,30)))
@shot('f4','fragile',.75,cap=False)
def f4b(t,d,T): S.bg('po2',z=1.38,x=60,blur=5); ecu('reg',960,540,yaw=0,look=(.6*(1 if (t*1.4)%2<1 else -1),0),mth='grin',eyes=1.15,up=.4,hl=(-120,130),hr=(120,130)); S.over.append(lambda:rub(X(960,540),X(960,1390),X(.9,1.05)*pop(t,.12),-6,'FRAGILE',(214,50,56)))
@shot('f5')
def f5(t,d,T): b=rel('f5','rules',-.15); S.bg('po2',z=1.16,x=shake(t,b,24),y=shake(t,b,16),blur=2); man('clerk',X(1440,810),X(1130,1580),X(.92,.84),T,yaw=-.2,look=(-.6,.5) if t>b else (0,0),mth='flat',eyes=.8 if t<b else 1.3,brow=-.2,legs=False); man('reg',X(430,230),X(1130,1600),X(.92,.84),T,yaw=.3,look=(.6,.3),mth='smirk',eyes=.9,legs=False,hr=(230,60),pr='flat',ar=10,elb=-1); counter(); u=eo((t-b+.18)/.18); t>b-.18 and rbook(X(940,540),lerp(-300,X(640,1090),u),X(1.05,1.0),-5); S.title("THEY CAN'T SAY NO",t,.15,b,WH,z=X(130,110),y=X(150,340)); S.title("IT'S IN THE RULES",t,b,99,YEL,z=X(130,110),y=X(150,340))
@shot('f5','So',-.05)
def f5b(t,d,T): u=t/d; S.bg('street',z=1.10,x=lerp(-70,70,u)); x=lerp(X(380,150),X(640,290),u); ff('post',x,x,.88,.74,1050,1560,yaw=.6,walk=T*1.5,look=(.7,0),mth='flat',brow=.5,hr=(200,0),pr='open',ar=-10,elb=-1); xx=x+X(640,410); bike(xx+X(170,110),X(1050,1590),X(.92,.76),T*6); ff('reg',xx-X(70,40),xx-40,.90,.76,1050,1570,yaw=.5,walk=T*1.5+.4,look=(0,0),mth='grin',eyes=1.1,hr=(200,30),pr='fist',ar=0,elb=-1,hl=(-150,-200+30*math.sin(T*8)),al=-110); S.title('ONE LARGE LETTER',t,.3,99,YEL,z=X(130,110),y=X(130,340))
@shot('f5','own',-.2)
def f5c(t,d,T): S.bg('door',z=1.04); ff('post',500,170,.86,.72,1060,1590,yaw=.4,look=(.6,-.1),mth='flat',hr=(240,-60),pr='fist',ar=-20); ff('reg',1370,800,.86,.74,1060,1600,yaw=-.35,look=(-.5,-.1),mth='grin',eyes=1.1); S.title('KNOCK KNOCK',t,.2,99,WH,z=X(120,120),y=X(80,300)) if G.W<G.H else stick('KNOCK KNOCK',440,190,-5,pop(t,.2),z=80)
@shot('f6')
def f6(t,d,T): cx,ty,w,h=DW(); b=rel('f6','opens',-.1); S.bg('door' if t<b else 'dooro',z=1.12,x=0,y=0); k=1.12; t>b and man('dad',G.W/2+(cx-G.W/2)*k,G.H/2+(ty+h-6-G.H/2)*k,X(.74,.84),T,yaw=0,look=(-.6 if (t-b)%1.<.5 else .6,.2),mth='o',eyes=1.45,up=.9,blink=False,brow=.6); ff('post',X(380,110),110,.92,.74,1120,1700,yaw=.3,look=(.7,0),mth='flat',eyes=.85) ; ff('reg',X(1540,960),960,.92,.76,1120,1700,yaw=-.3,look=(-.7,0) if t<b+.6 else (0,0),mth='grin',eyes=1.1,hl=(-190,-190+26*math.sin(T*10)),al=-110)
@shot('f6','it',.12)
def f6b(t,d,T): S.bg('dooro',z=1.5,blur=6); ecu('dad',960,540,s=1+.06*t,yaw=0,look=(0,0),mth='gasp' if t<.5 else 'flat',eyes=1.5 if t<.5 else .7,up=.9 if t<.5 else 0,blink=t>.42 and t<.52,brow=.4,hl=(-120,130),hr=(120,130)); S.title('HI, DAD',t,.12,99,YEL,z=X(170,170),x=X(1500,540),y=X(330,400))
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): b=rel('g1','1903',-.15); S.bg('rayo',z=1.1); u=0 if t<b else 1; calx=X(560,540); card(calx,X(600,790),X(620,640),X(560,520),max(.05,back((t if not u else t-b)/.25)),-3,PAP); shp(rr(calx-X(310,320),X(320,530),X(620,640),110,20),(214,60,64),9,.06); text('1900' if not u else '1903',calx,X(740,930),X(240,240),IN if not u else (190,44,48),'head'); man('reg',X(1420,540),X(1090,2020) if G.W>G.H else 2020,X(1.0,.98),T,yaw=-.3 if G.W>G.H else 0,look=(-.6,0) if t<b else (0,0),mth='smile' if t<b else 'grin',eyes=1.05,legs=G.W>G.H,**(WAVE(T) if t>b+.3 else {})); S.title('DID IT WORK?',t,.1,b,WH,z=X(130,130),x=X(600,540),y=X(170,350)); S.title('HE DOES IT AGAIN',t,b+.2,99,YEL,z=X(130,116),x=X(620,540),y=X(170,350),mw=X(1000,900))
@shot('g1','This',-.05)
def g1b(t,d,T): b=rel('g1','registered',-.12); S.bg('po2',z=1.35,blur=5); ecu('reg',960,540,dy=X(-190,0),yaw=0,look=(0,-.6) if t>b else (.3,0),mth='grin',eyes=1.1,up=.4,hl=(-120,130),hr=(120,130)); k=pop(t,b); t>b and S.over.append(lambda:rub(X(960,540),X(850,1330),X(.9,.92)*k,-5,'REGISTERED',(70,90,190)))
@shot('g2')
def g2(t,d,T): p=(1 if t>rel('g2x','Person',-.08) else 0)+(1 if t>rel('g2x','cyclist',-.08) else 0); z=1+.06*t/d; S.bg('rayp',z=1.1); form(X(960,540),X(610,960),X(1.55,1.42)*z,-2,p,0); S.title('CONTENTS?',t,rel('g2','what',-.1),rel('g2x','Person',-.1),YEL,z=X(130,130),y=X(130,340))
@shot('g3')
def g3(t,d,T): b=rel('g3','sign',-.2); S.bg('dooro',z=1.30,blur=5); ff('dad',X(500,540),540,1.02,.98,1130,1600,yaw=.2 if G.W>G.H else 0,look=(.7,.4) if G.W>G.H else (0,.8),mth='flat',eyes=.95,brow=.4,hl=(-190,40) if t<b else (-140,160),hr=(190,40) if t<b else (110,60),al=-150 if t<b else None,ar=-30 if t<b else -40,pr='open' if t<b else 'fist',elb=-1); form(X(1330,560),X(560,1130) if G.W>G.H else 1240,X(1.15,.98),3,2,0); S.title('WHO SIGNS?',t,.3,99,WH,z=X(130,130),y=X(110,330))
@shot('g3','dad',-.25)
def g3b(t,d,T): b=.35; u=(t-b)/1.1; S.bg('rayt',z=1.1); x,y=X(980,540),X(480,860); s=X(1.75,1.50); form(x,y,s,-1,2,u); uu=cl(u); hx,hy=x+(-110+400*uu)*s,y+(150+30*math.sin(uu*26))*s; tube([(G.W+80,G.H+X(60,-240)),(hx+X(420,300),hy+X(240,260)),(hx+90,hy+70)],X(130,120),(110,74,86),10); hand(hx+60,hy+50,X(2.,1.8),(248,192,160),'fist',X(-150,-140),1); tube([(hx,hy),(hx+70,hy-90)],20,(240,180,70),8); S.title('DAD.',t,u and rel('g3','signs',.5),99,YEL,z=X(160,160),x=X(330,540),y=X(330,340)) if False else None
@shot('g4',cap=False)
def g4(t,d,T): S.bg('dooro',z=1.42,blur=6); ecu('dad',X(840,540),540,yaw=.1,look=(.2,0),talk=tp(),mth='flat',brow=-.2,eyes=.7,hl=(-150,120),hr=(230,-80),pr='thumb',ar=0); say('Can I send|him back?',X(1500,540),X(430,400),t,.05,z=X(110,124),tail=X((-190,50),(0,30)))
@shot('g4','back',.55,cap=False)
def g4b(t,d,T): S.bg('door',z=1.36,blur=5); ecu('reg',X(880,540),540,yaw=0,look=(0,0),mth='sad',brow=.9,eyes=1.2,blink=False,hl=(-130,150),hr=(130,150)); dg(1500,860,1150,1690,1.05,.70,sh=False,flip=True,mth='sad',look=(.6,-.4),eyes=1.1,wag=0)
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T): b=rel('h1','accountant',-.25); S.bg('room',z=1.08); ff('reg2',760,540,.96,.92,1060,1590,yaw=.1,look=(.1,.7) if t>b else (0,0),mth='smile' if t<b else 'flat',eyes=1. if t<b else .8,hl=(-120,120),hr=(120,120),al=-70,ar=-110,held=lambda a,q:(shp(poly((-200,-520),(0,-490),(200,-520),(200,-320),(0,-290),(-200,-320)),(70,110,90),8,.06),line([(0,-490),(0,-290)],6),text('1 + 1 = 2',-100,-390,38,(230,240,220),'body'))); S.title('GROWN UP',t,.15,b,WH,z=X(150,150),y=X(130,330)); S.title('ACCOUNTANT',t,b,99,YEL,z=X(150,140),y=X(130,330))
@shot('h1','But',-.05)
def h1b(t,d,T): S.bg('street',z=1.10); pbox(X(620,330),X(1050,1590),X(1.40,1.30),.03*math.sin(T*8),abs(math.sin(T*5))); u=(T*1.6)%1; ff('reg2',1300,760,.92,.86,1060,1600,yaw=-.45,look=(0,0) if t>.9 else (-.6,0),mth='smirk',eyes=.9,hl=(-250,30),elb=-1,al=180); env(lerp(X(1070,560),X(620,330),u),lerp(X(560,1090),X(510,1080),u)-90*math.sin(math.pi*u),lerp(.6,.34,u),-10+20*u); S.title('NEVER STOPS',t,.4,99,YEL,z=X(140,134),y=X(130,340))
@shot('h2')
def h2(t,d,T):
    b=rel('h2','thirty',-.15); S.bg('raypk',z=1.1); r=rng(4)
    for i in range(26): u=(t*.42+i/26)%1; a=r.uniform(-1.15,1.15); q=1.5*u; env(X(960,540)+math.sin(a)*q*X(1250,900),X(700,1160)-math.cos(a)*q*X(760,1050)*.9,(.18+.5*u)*X(1,1.),r.uniform(-40,40)+60*u,None,((250,240,214),(206,226,244),(250,206,196))[i%3])
    pbox(X(960,540),X(1080,1600),X(1.05,1.30),.05*math.sin(T*16),1.); S.title('AUTOGRAPH, PLEASE?',t,.3,b,WH,z=X(130,104),y=X(170,350)); S.title('30,000 TIMES',t,b,99,YEL,z=X(170,146),y=X(180,360))
@shot('h3')
def h3(t,d,T): S.bg('wall',z=1.10); [ff(k,xw,xt,.86,.72,1060,1590+i%2*30,yaw=f,look=(f*.5,0),mth='grin',eyes=1.05,hl=(-120,120),hr=(170,-30),pr='open',ar=-60,elb=-1,held=lambda a,q,c=c:env(q[0]+20,q[1]-80,.5,6,'YES!',c,False)) for i,(k,xw,xt,f,c) in enumerate((('star1',420,200,.2,(255,226,150)),('star2',960,550,0,(250,206,216)),('star3',1500,890,-.2,(206,236,206))))]; S.title('HALF SAY YES',t,.3,99,GRN,z=X(140,130),y=X(120,330))
@shot('h3','Even',-.05)
def h3b(t,d,T): b=.35; S.bg('rayb',z=1.1); env(X(980,540),X(640,1010),X(2.0,1.95)*max(.1,back(t/.3)),-3,None,(250,240,214),False); shp(rr(X(980,540)-X(330,320),X(660,1030),X(660,640),X(150,140),10),(255,252,240),8,.03); text('Charlie Chaplin',X(980,540),X(762,1126),X(88,84),(50,60,140),'serif',mw=X(600,580)); x,y=X(980,540),X(420,770); [shp(q,(58,50,64),8,.12) for q in(sm([(x-150,y),(x-146,y-90),(x-80,y-160),(x+80,y-160),(x+146,y-90),(x+150,y)]),sm([(x-240,y-18),(x-150,y+4),(x,y+10),(x+150,y+4),(x+240,y-18),(x+180,y+34),(x,y+44),(x-180,y+34)]))]; tube([(X(1620,930),X(900,1360)),(X(1560,880),X(470,800)),(X(1500,820),X(420,740)),(X(1450,770),X(470,800))],22,(150,96,60),8); [star(X(980,540)+q*X(560,400),X(330,640)+w,34*(.6+.4*math.sin(T*6+w)),YEL) for q in(-1,1) for w in(0,110)]
@shot('h4')
def h4(t,d,T): b=rel('h4',"he's",-.1); S.bg('street',z=1.12,**drift(t,d,20)); ff('reg2',1100,560,1.0,.94,1070,1600,yaw=0,look=(0,0),mth='smile',eyes=1.,hl=(-190,60),hr=(150,60),pr='open',ar=-60,elb=-1); S.title('1932',t,.1,b,WH,z=X(210,200),x=X(480,540),y=X(380,380)); S.title('FIFTY-SOMETHING',t,b,99,YEL,z=X(120,110),x=X(480,540),y=X(360,360),mw=X(820,900))
@shot('h4','And',-.05)
def h4b(t,d,T): b=.5; S.bg('po2',z=1.32,x=shake(t,b,16),blur=5); ecu('reg2',960,540,yaw=0,look=(0,-.7) if t<b+.4 else (0,0),mth='flat' if t<b else 'grin',eyes=1.1,up=.5,hl=(-130,130),hr=(130,130)); t>b-.15 and S.over.append(lambda:pstamp(X(960,560),X(300,760),X(2.0,2.1)*lerp(2.,1.,cl((t-b+.15)/.15)),8)); S.title('ONE MORE TIME',t,b+.3,99,YEL,z=X(130,130),x=X(1500,540),y=X(420,370),mw=X(700,900))
@shot('h5',cap=False)
def h5b(t,d,T):
    S.bg('door',z=1.16,x=X(120,0),blur=3); w=2.5*math.sin(T*14); x,y=X(1160,700),X(1010,1560)
    ff('post2',X(560,280),280,1.0,.88,1070,1590,yaw=.3,look=(.1,0),talk=tp(),mth='teeth',brow=.9,eyes=1.2,sweat=True,shiver=2,hr=(250,90),pr='fist',ar=10,elb=-1,hl=(150,120),pl='fist',al=10)
    with at(x,y,1,w): s=X(1.,.86); tube([(-330*s,-330*s),(-210*s,-20*s)],22,(150,96,66),8); shp(rr(-230*s,-50*s,500*s,44*s,6),(196,134,84),8,.1); [G.c.drawCircle(q*s,14*s,40*s,LN(20)) or G.c.drawCircle(q*s,14*s,14*s,P(GOLD)) for q in(-140,190)]; man('reg2',20*s,-40*s,.86*s,T,yaw=0,look=(0,0),mth='grin',eyes=1.1,hl=(-90,150),hr=(180,-150+20*math.sin(T*9)),ar=-60,crouch=.55); tagl(60*s,-300*s,.9*s,6,'BRAY')
    say(X('You got heavier.','You got|heavier.'),X(560,540),X(165,400),t,.05,z=X(110,130),tail=X((0,0),(-60,50)))
# ------------------------------------------------------------ I
@shot('i1')
def i1(t,d,T): S.bg('street',z=1.12); pbox(X(960,540),X(1050,1600),X(1.55,1.75),.04*math.sin(T*7)); qmark(T,X(1480,850),X(560,740),X(420,330)); S.title('ANYTHING?',t,.3,99,YEL,z=X(150,170),x=X(440,540),y=X(480,400),mw=X(720,900))
@shot('i2')
def i2(t,d,T): S.bg('snow',z=1.30,blur=5); b=.25; ecu('post',960,540,yaw=0,look=(.7,-.2) if t<b+.35 else (0,0),mth='flat',brow=.6,eyes=1.,hl=(-120,130),hr=(120,130)); S.over.insert(0,lambda:BP.snowfall(T,50)); S.title('YEAH.',t,rel('i2','yeah',-.1),99,YEL,z=X(180,180),x=X(1500,540),y=X(380,400))
@shot('i2','One',-.05)
def i2b(t,d,T): b=rel('i2','Santa',-.15); S.bg('room',z=1.2,blur=4); k=X(1.9,1.85); env(X(960,540),X(600,960),k*max(.1,back(t/.3)),-4+1.5*math.sin(T*2),'Santa Claus' if t>b else None if False else (' ' if t<=b else 'Santa Claus')); S.title('DEAR SANTA',t,b,99,YEL,z=X(150,150),y=X(140,360))
@shot('i2','He',-.05)
def i2c(t,d,T): b=rel('i2','late',-.1); S.bg('snow',z=1.10); pbox(X(620,330),X(1050,1590),X(1.40,1.30),0,.6); u=cl((t-.5)/.6); ff('reg',1300,760,.92,.86,1060,1600,yaw=-.4,look=(-.6,0) if t<b else (0,-.8),mth='smile' if t<b else 'grin',eyes=1.1,hl=(-250,30),elb=-1,al=180,hr=(60,60),pr='fist'); u<1 and env(lerp(X(1070,560),X(620,330),u),lerp(X(560,1090),X(510,1080),u)-100*math.sin(math.pi*u),lerp(.7,.32,u),-10,'Santa'); S.over.insert(0,lambda:BP.snowfall(T,70)); S.title('PLEASE STOP BY',t,.15,b,WH,z=X(130,116),y=X(130,340)); S.title('LATE IN DECEMBER',t,b,99,YEL,z=X(130,108),y=X(130,340))
@shot('i3')
def i3(t,d,T): b=rel('i3','comes',.15); S.bg('snow',z=1.10,x=shake(t,b,24)); ff('post',230,160,.88,.70,1060,1590,yaw=.4,look=(.6,.2),mth='sad',brow=.9,eyes=.95,hr=(190,40),pr='open',ar=-10,elb=-1); ff('reg',1720,920,.88,.70,1060,1590,yaw=-.4,look=(-.6,.2),mth='sad' if t>b else 'smile',brow=.9*(t>b),eyes=1.1); env(X(970,540),X(560,640),X(1.7,1.6)*max(.1,back(t/.3)),-3,'Santa Claus'); u=cl((t-b+.2)/.2); t>b-.2 and S.over.append(lambda:rub(X(970,540),X(750,800),X(.74,.64)*lerp(2.2,1.,u),-7,'INSUFFICIENTLY ADDRESSED',(214,50,56))); S.over.insert(0,lambda:BP.snowfall(T,60)); dg(1330,690,1060,1610,.62,.52,flip=True,mth='sad',look=(.5,-.6),wag=0)
@shot('i4')
def i4(t,d,T):
    b=rel('i4','dog',-.12); c=rel('i4','man',-.25); S.bg('rayb',z=1.1); turnip(X(330,250),X(700,640),X(.95,.80)*pop(t,rel('i4','turnip',-.12)),4*math.sin(T*2),T); t>b and dog(X(880,730),X(1020,880),X(1.05,.86)*pop(t,b),T,mth='grin',tag='BRAY'); 
    if t>c: k=pop(t,c); bike(X(1520,560),X(1040,1590),X(1.0,1.0)*k,T*2,tag=False); man('reg',X(1440,470),X(1010,1540),X(.80,.78)*k,T,yaw=.4,look=(0,0),mth='grin',eyes=1.1,hr=(180,40),pr='fist',ar=0,elb=-1,hl=(-150,-200+24*math.sin(T*9)),al=-110)
    S.title('DELIVERED',t,.05,99,GRN,z=X(150,140),y=X(140,330))
@shot('i5')
def i5(t,d,T): b=rel('i5','one',-.1); S.bg('street',z=1.12,blur=2); ff('post',960,540,1.0,.94,1070,1600,yaw=.4 if (t*1.5)%2<1 else -.4,look=(.8 if (t*1.5)%2<1 else -.8,-.2),mth='flat',brow=.6,eyes=1.15,hr=(120,-190),pr='flat',ar=-150,hl=(-120,110),pl='fist',held=lambda a,q:env(a[0]+0,a[1]-50,.5,-6,'Santa')); S.title('WHERE?',t,.15,99,YEL,z=X(160,160),y=X(130,340))
@shot('i5','guy',-.35)
def i5b(t,d,T): b=rel('i5','everything',.5); S.bg('north',z=1.10); pbox(X(480,250),X(1040,1560),X(1.05,1.0)); shp(sm([(X(480,250)-130,X(1040,1560)-X(540,512)),(X(480,250),X(1040,1560)-X(630,600)),(X(480,250)+130,X(1040,1560)-X(540,512)),(X(480,250)+70,X(1040,1560)-X(520,494)),(X(480,250),X(1040,1560)-X(536,508)),(X(480,250)-60,X(1040,1560)-X(518,494))]),(250,252,255),7,.08); sack(X(1560,920),X(1060,1600),X(1.15,.86),1.,'TOYS'); ff('santa',1090,620,1.0,.96,1060,1600,yaw=-.35 if t<b else 0,look=(-.8,.2) if t<b else (0,0),mth='flat',brow=.8,eyes=1.15 if t<b else 1.,**(SHRUG if t>b else dict(hl=(-120,120),hr=(170,160)))); S.over.insert(0,lambda:BP.snowfall(T,80)); say('No mail?',X(1090,640),X(150,470),t,b,z=X(120,130),tail=(0,0))
# ------------------------------------------------------------ reel hooks
@shot('m1')
def m1(t,d,T): b=rel('m1','And',-.05); c=rel('m1','himself',-.15); S.bg('room' if t<b else 'rayo',z=1.30 if t<b else 1.1,blur=4 if t<b else 0); ecu('reg',960,540,yaw=0,look=(0,.8) if t<b else (0,0),mth='flat' if t<b else 'grin',eyes=1. if t<b else 1.3,up=0 if t<b else .8,blink=False if t<1 else None,hl=(-96,150),hr=(96,150),al=-70,ar=-110,held=(lambda a,q:rbook(8,-400,.64,0)) if t<c else None); t>c and S.over.append(lambda:pstamp(X(960,560),X(300,760),X(2.0,2.1)*lerp(2.,1.,cl((t-c)/.15)),8)); S.title('HE READ THE RULES',t,-.3,b,YEL,z=X(130,112),y=X(130,350)); S.title('HE MAILS HIMSELF',t,b+.3,99,WH,z=X(130,116),y=X(130,350),mw=X(1500,920))
@shot('m2')
def m2(t,d,T): b=rel('m2','No',-.05); c=rel('m2','address',-.1); S.bg('rayp',z=1.1); skull(X(980,540),X(640,1040),X(1.75,1.72)*(1+.03*t),-3+2*math.sin(T*2),True,False,.5+.5*math.sin(T*5)); S.title('SOMEBODY',t,-.3,b,WH,z=X(130,140),y=X(130,350)); S.title('MAILED THIS',t,-.3,b,YEL,z=X(150,146),y=X(290,510)); S.title('NO BOX',t,b,c,WH,z=X(150,160),y=X(150,400)); S.title('ADDRESS: NOSE',t,c,99,YEL,z=X(140,126),y=X(150,400))
@shot('m3')
def m3(t,d,T): b=rel('m3','pan',-.35); c=rel('m3','live',-.12); S.bg('rayb',z=1.1); skull(X(400,340),X(520,620),X(.95,.85)*pop(t,.3),-4); t>b and pan(X(900,660),X(800,960),X(1.,.85)*pop(t,b),-10); t>c and dog(X(1480,500),X(1000,1430),X(1.1,.95)*pop(t,c),T,mth='grin',tag='BRAY'); S.title('DELIVERED',t,.05,99,GRN,z=X(150,140),y=X(140,340))
S.ready()
S.S=[q for i,q in enumerate(S.S) if i+1>=len(S.S) or S.S[i+1][0]-q[0]>.12]; S.S[0]=(0.,)+S.S[0][1:]; S.end=S.L['i5'][1]+1.5
REELS=dict(r1='m1 b1 b4 b4x b5 b6 f2 f3 f4 f5 f6 g1 g2 g2x g3 g4 h1 h4 h5',r2='m2 c4 b1 b2 b3 c1 c2 c5 d1 d2 e1 e2 e3 e4 e5 i1 i2 i3 m3 i5')
CUES=[('a1',None,.1,'steps',.3),('a1','turnip',0,'pop',.5),('a2','carved',0,'brush',.35),('a3','turnip',.3,'boing',.25),('a4',None,.2,'stampy',.5),('a4','live',-.1,'yip',.6),('a5','bicycle',0,'bell',.4),('a6','All',0,'leaves',.3),('a7',"can't",0,'drumm',.3),('b1','Reginald',0,'ding',.3),('b1','lives',0,'whoosh',.3),('b1','Forest',0,'pop',.4),('b2','rule',0,'stampy',.4),('b2','weird',0,'heart',.4),('b3','reads',0,'papr',.5),('b4',None,.2,'papr',.4),('b4','living',0,'stampy',.4),('b4','bee',0,'buzz',.45),('b4x','elephant',-.1,'boom',.4),('b4x','elephant',.2,'horn',.35),('b5','everything',0,'shing',.3),('b6',None,0,'gasp',.3),('c1','onion',.4,'glugk',.5),('c1','collar',.3,'glugk',.5),('c1','slipper',.3,'glugk',.5),('c2','frying',.05,'clang',.4),('c2','pump',0,'click',.5),('c2','stamp',0,'stampy',.35),('c3',None,.1,'boing',.25),('c3','nose',0,'brush',.3),('c3','stamps',0,'stampy',.35),('c4',None,0,'creak',.35),('c5','gets',-.05,'stampy',.8),('d1','harder',0,'drumm',.3),('d1','backwards',0,'brush',.35),('d1','mirror',0,'shing',.45),('d2',None,.18,'stampy',.85),('d3','poem',0,'brush',.3),('d3','crochets',0,'click',.3),('d4','sock',.1,'boing',.2),('d5',None,0,'exhale',.3),('e1','dog',.1,'yip',.5),('e2','Hold',.1,'stampy',.5),('e3','terrier',.1,'yip',.5),('e3','mailed',0,'steps',.35),('e4','walk',0,'yip',.6),('e5',None,.18,'stampy',.85),('e5',None,.6,'yip',.5),('f1','works',0,'ding',.3),('f1','dog',.45,'ding',.3),('f1','elephant',0,'horn',.25),('f2',None,.08,'boom',.4),('f3','goes',0,'steps',.35),('f3','bike',0,'bell',.4),('f4','fragile',.8,'stampy',.5),('f5','rules',-.05,'boom',.45),('f5','mailman',0,'steps',.35),('f5','own',0,'knock',.8),('f6','opens',-.1,'creak',.5),('f6','it',.15,'gasp',.35),('g1','1903',0,'papr',.4),('g1','registered',0,'stampy',.5),('g2x','Person',0,'click',.6),('g2x','cyclist',0,'click',.6),('g2x','cyclist',.2,'bell',.35),('g3','signs',0,'brush',.6),('g4','back',.55,'boing',.25),('h1','accountant',0,'click',.4),('h1','mailing',0,'glugk',.4),('h2','thirty',0,'drumm',.35),('h2',None,.3,'leaves',.35),('h3','half',0,'cheer',.35),('h3','Even',.1,'shing',.4),('h4','1932',0,'ding',.3),('h4','And',.5,'stampy',.5),('h5',None,0,'creak',.5),('i1','anything',0,'drumm',.3),('i2','Santa',0,'bell',.45),('i2','stop',.3,'glugk',.4),('i3','comes',.15,'stampy',.9),('i4','turnip',0,'pop',.4),('i4','dog',0,'yip',.45),('i4','man',0,'bell',.35),('i5','guy',-.2,'whoosh',.3),('i5','guy',0,'bell',.4),('i5','everything',.5,'boing',.25),('m1',None,0,'papr',.5),('m1','himself',0,'stampy',.6),('m2',None,0,'boom',.45),('m2','address',0,'brush',.3),('m3','skull',0,'pop',.4),('m3','pan',0,'clang',.35),('m3','dog',0,'yip',.5)]
from cut import FXS,j,Y,BED,SR
def yip(): t=np.arange(int(.15*SR))/SR; f=520+420*np.exp(-t*26); q=np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR)+.25*np.random.default_rng(2).standard_normal(len(t)); y=Y.lp(q*np.minimum(1,t/.008)*np.exp(-t*17),2600); return j((0,y,1),(.19,y,.8))
FXS.update(yip=yip,buzz=lambda:Y.norm(Y.lp(sum(np.sin(2*np.pi*150*n*(np.arange(int(1.1*SR))/SR+.0006*np.sin(np.arange(int(1.1*SR))/SR*40)))/n for n in range(1,9)),1400)*np.sin(np.linspace(0,np.pi,int(1.1*SR)))),knock=lambda:j(*[(i*.17,Y.woodk(),1) for i in range(3)]),glugk=lambda:j((0,Y.woodk(),.6),(.05,Y.glug(),1)))
BED.update(street=('jungle',.035),snow=('wind',.05),north=('wind',.05),lond=('wind',.03),door=('jungle',.03),dooro=('jungle',.02),po=(None,0),sort=(None,0),room=(None,0),parl=('fire',.05),wall=(None,0),**{q:(None,0) for q in('rayo','rayp','raypk','rayt','rayg','rayr','rayy')})
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('door',z=1.04); man('post',380,1200,.82,1.3,yaw=.3,look=(.7,.0),mth='wobble',brow=.9,eyes=1.4,up=.5,legs=False,sweat=True,hr=(180,60),pr='open',ar=-20,elb=-1); man('reg',960,1200,.82,1.3,yaw=0,look=(0,0),mth='grin',eyes=1.2,up=.5,legs=False,hl=(-190,-150),al=-110,hr=(150,150)); dog(1580,1040,1.12,1.3,flip=True,mth='grin',tag='BRAY',stampd=True); return lambda:(pstamp(966,440,1.25,8),big('HE MAILED HIMSELF',960,145,150,WH,None,-2,1.,1720),big('AND IT WORKED',960,295,140,YEL,None,-2,1.,1500))
    def c1():
        S.bg('dooro',z=1.12,blur=2); man('reg',540,1960,1.30,1.3,yaw=0,look=(0,0),mth='grin',eyes=1.2,up=.5,hl=(-190,-140),al=-110,hr=(150,150)); return lambda:(pstamp(550,740,1.9,8),rub(540,1500,.95,-7,'DELIVERED'),big('HE MAILED',540,360,170,WH,None,-2,1.,960),big('HIMSELF',540,540,200,YEL,None,-2,1.,960))
    def c2():
        S.bg('sort',z=1.12,blur=3); man('post',540,2060,1.40,1.3,yaw=0,look=(0,.9),mth='wobble',brow=.9,eyes=1.35,up=.4,sweat=True,hl=(-150,150),hr=(150,150),al=-60,ar=-120); skull(540,1400,1.45,-4); return lambda:(big('SOMEBODY',540,350,170,WH,None,-2,1.,960),big('MAILED THIS',540,520,170,YEL,None,-2,1.,960))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
