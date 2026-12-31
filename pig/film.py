"""The Pig War: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/pig']
from props import *; import geo
S=Show('/home/claude/ink/pig'); at_=S.at; shot=S.shot
# ------------------------------------------------------------ staging helpers
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,74))
        abs(tail[0])>15 and line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); abs(tail[0])>15 and line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def ecu(kind,xw,xt,dy=0,s=1.,**k): man(kind,X(xw,xt),X(1720,2290)+dy,X(1.41,1.52)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.86,st=.84,yw=1050,yt=1590,sh=True,**k): x,y,s=X(xw,xt),X(yw,yt),X(sw*.84,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def pf(xw,xt,yw,yt,s=2.3,st=None,**k):
    """pig close-up: x,y = middle of the face"""
    s=X(s,st or s); f=-1 if k.get('flip') else 1; pig(X(xw,xt)-150*s*f,X(yw,yt)+262*s,s,S.now,**k)
def pg(xw,xt,yw=1040,yt=1590,s=1.,st=1.,sh=True,**k): s=X(s,st); x,y=X(xw,xt),X(yw,yt); sh and not k.get('ghost') and shadow(x,y,270*s); pig(x,y,s,S.now,**k)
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
SAL=dict(hr=(120,-226),ar=-160,pr='flat')
def rifle(a,b): gun((a[0]+b[0])/2+30,(a[1]+b[1])/2+4,1.,-24)
GUN=dict(hl=(-70,70),hr=(110,10),pl='fist',pr='fist',held=rifle)
def tally(t,hum,pg_,bgn,mood='mad',hat=None,top=None):
    """the running gag: the scoreboard and the pig who is on it"""
    q=shake(t,pg_,16); S.bg(bgn,z=1.12,x=q,y=q*.6); board(X(820,540)+q,X(520,740),X(1.35,1.30)*max(.05,back(t/.25)),1. if t>pg_ else 0.,1. if t>hum else 0.,-2+1.2*math.sin(S.now*2)); pg(1530,560,1010,1385,.92,.80,flip=True,ghost=True,look=(-.7,-.3) if t<pg_+.5 else (0,0),mth='flat' if mood=='mad' else mood,brow=-1. if mood=='mad' and t>pg_ else 0,eyes=1.25 if t<pg_ else .85 if mood=='mad' else 1.,hat=hat); top and S.title(top,t,.05,99,WH,z=X(90,84),y=X(110,320))
def bigq(x,y,k,t): big('?',x,y,k,YEL,None,6*math.sin(t*3))
# maps
_M={}; CF=dict(A=((-122.5,48.2,40),(-122.6,48.4,24)),B=((-55,46,170),(-55,44,150)))
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/pig_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L=(),z=1.,c0=None,pts=(),lit=()):
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5; [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L: p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(YEL)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(60,60)/w)
    G.c=g0; c.restore(); return E
SJ=(-123.05,48.53); BE=(13.4,52.5)
def route(P_,u,col=RED):
    if u<=0: return
    p=skia.PathMeasure(sm(P_,False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,min(1,u),50)]; q=[(a.x(),a.y()) for a in q]; line(q,30); line(q,17,col)
def tugflags(t,x,y,k,who=None):
    a=0 if who else 6*math.sin(t*5); [pole(x+q*X(120,130)*k,y,X(260,300)*k,1.1*k,w,S.now,1 if who in(None,w) else 0) for q,w in((-1,'uk'),(1,'us')) if who in(None,w)]
def row(kinds,y,s,x0,x1,**k): [man(q,lerp(x0,x1,i/(len(kinds)-1)),y,s,S.now,seed=i*1.3,**k) for i,q in enumerate(kinds)]
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T): S.bg('field',z=1.3,x=X(120,60),blur=4); pf(1340,540,600,1010,2.35,2.5,blink=False if t<1 else None,mth='smile',chew=True,eyes=1.,look=(-.2,0),up=.3); S.title('THE',t,-.3,99,WH,z=X(130,120),x=X(480,540),y=X(330,350)); S.title('PIG WAR',t,-.3,99,YEL,z=X(210,200),x=X(480,540),y=X(520,530),mw=X(780,900)); stick('1859',X(480,850),X(680,1360),-4,1. if t>-.1 else 0,z=X(90,80))
@shot('a1','farmer',-.3)
def a1(t,d,T): S.bg('field',z=1.06,**drift(t,d,24)); ff('cut',1000,560,.88,.86,1040,1590,yaw=.1,look=(0,-.1),mth='smile',eyes=1.,hl=(-200,90),pl='fist',al=30,elb=-1,hr=(200,90),pr='fist',ar=150); S.title('TINY ISLAND',t,rel('a1','tiny',-.1),99,YEL,z=X(130,120),y=X(170,360))
@shot('a1','And',-.05)
def a1b(t,d,T): S.bg('field',z=1.12,x=40); u=back(t/.35); pg(1010,540,1010,1590,1.25,1.25,mth='smile',chew=True,look=(-.3,.4),eyes=.9); [plant(X(700,250)+i*X(140,150),X(1060,1640),X(1.5,1.3),T,i) for i in range(5)]; [spud(X(1010,540)+q*X(330,300)*(.6+.4*math.sin(T*3+q)),X(560,1000)-X(120,160)*abs(math.sin(T*3.1+q)),.6,T*200*q) for q in(-1,1)]
@shot('a2')
def a2(t,d,T): S.bg('field',z=1.5,blur=6); pf(960,540,540,960,2.9,2.9,mth='smile',chew=True,eyes=.75,look=(0,0))
@shot('a3',cap=False)
def a3(t,d,T): b=rel('a3','Get',-.05); S.bg('field',z=1.4,x=-60,blur=5,y=shake(t,b,12)); ecu('cut',X(820,440),440,yaw=.2,look=(.4,.1),talk=tp(),mth='big',brow=-.9,eyes=1.2,hr=(320,-70) if t>b else (180,-190),pr='point' if t>b else 'fist',ar=-6 if t>b else -80,hl=(-130,110)); say('Hey!' if t<b else 'Get out|of there!',X(1540,540),X(420,400),t,0 if t<b else b,z=X(130,150) if t<b else X(110,120),tail=X((-190,60),(0,30)))
@shot('a4')
def a4(t,d,T):
    b=rel('a4','shoot',.05); u=(t-b)/.9; S.bg('rayr' if t>b else 'field',z=1.14,x=shake(t,b,34),y=shake(t,b,20)); ff('cut',620,330,.92,.88,1080,1610,yaw=.6,look=(.8,0),mth='teeth',brow=-.9,eyes=.8 if t<b else 1.2,hl=(40,40),hr=(150,0),elb=-1,pl='fist',pr='fist',held=lambda p,q:gun(170,-548,1.05,-6,1 if b<t<b+.14 else 0)); t>b and smoke(X(1080,640)+X(80,60),X(560,1110),X(1.7,1.5),u); S.title('BANG!',t,b,99,YEL,z=X(230,210),x=X(1400,540),y=X(380,470))
@shot('a4','And',-.05)
def a4b(t,d,T):
    b=rel('a4','five',-.15); S.bg('bayp',z=1.08); L=((620,170,560,880,.42,.32),(1500,840,590,930,.46,.36),(1060,520,640,1010,.56,.42),(420,250,760,1180,.62,.50),(1560,800,790,1230,.70,.54))
    [frig(X(xw,xt)+X(1500,1000)*(1 if i%2 else -1)*(1-eo((t-.1-i*.22)/.7)),X(yw,yt),X(sw,st),T,1 if i%2==0 else -1,i) for i,(xw,xt,yw,yt,sw,st) in enumerate(L) if t>.1+i*.22]; man('cut',X(1010,540),X(1500,1950),X(.92,.92),T,yaw=0,look=(0,-.2),mth='gasp' if t>.8 else 'smile',eyes=1.5 if t>.8 else 1.,up=.8,blink=False,legs=False,hl=(-160,-40) if t>.8 else (-150,200),hr=(160,-40) if t>.8 else (150,200),al=-100 if t>.8 else None,ar=-80 if t>.8 else None); S.title('2 MONTHS LATER',t,.15,b,WH,z=X(110,104),y=X(140,340)); S.title('5 WARSHIPS',t,b,99,RED,z=X(150,150),y=X(150,350))
@shot('a5')
def a5(t,d,T): b=rel('a5',"It's",-.05); S.bg('rayo',z=1.12); ff('mar1',330,170,.86,.80,1060,1560,yaw=.4,look=(.7,.4),mth='teeth',brow=-.7,eyes=.9,**GUN); ff('sol1',1590,910,.86,.80,1060,1560,yaw=.4,look=(.7,.4),mth='teeth',brow=-.7,eyes=.9,flip=True,**GUN); pg(950,540,1050,1470,1.05,.85,mth='smile',chew=True,look=(.6*math.sin(t*3),0),eyes=1.); S.title('THE PIG WAR',t,.3,b,YEL,z=X(170,150),y=X(190,370)); S.title('100% REAL',t,b,99,GRN,z=X(150,150),y=X(190,370))
@shot('a5','And',-.05)
def a5b(t,d,T): b=rel('a5','lose',-.1); S.bg('chan',z=1.12+.08*t/d); x,y=CH('sj'); [frig(x+q*X(330,240),y+X(330,420)-abs(q)*30,X(.34,.28),T,-q,q) for q in(-1,1)]; tugflags(t,x,y+20,X(1.,1.)); S.title('ONE SIDE LOSES IT',t,b,99,WH,z=X(130,104),y=X(150,350))
@shot('a6')
def a6(t,d,T): S.bg('rayp',z=1.1); ff('mar2',400,230,.92,.86,1050,1580,yaw=.4,look=(.7,0),mth='flat',brow=-.8,eyes=.8,hl=(-60,90),hr=(60,90),pl='fist',pr='fist'); ff('sol3',1520,850,.92,.86,1050,1580,yaw=-.4,look=(-.7,0),mth='flat',brow=-.8,eyes=.8,hl=(-60,90),hr=(60,90),pl='fist',pr='fist'); ujack(X(260,90),X(40,360),X(280,250),X(180,164),T); usflag(X(1380,740),X(40,360),X(280,250),X(180,164),T); S.over.append(lambda:bigq(X(960,540),X(640,900),X(420,420)*(.9+.1*math.sin(T*4)),T))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T):
    b=rel('b1','up',-.1); u=eio((t-.4)/(d*.75)); M=mp('A')[0]; q=M.xy(*SJ); z=lerp(1.02,X(2.6,2.4),u); mapshot('A',(),z,(lerp(G.W/2,q[0],u),lerp(G.H/2,q[1],u)),[(SJ,None,0,0)],[('Canada',(226,70,60)),('United States of America',(70,110,210))]); f=1+.2*math.sin(T*8); cx,cy=cl(lerp(G.W/2,q[0],u),G.W/2/z,G.W-G.W/2/z),cl(lerp(G.H/2,q[1],u),G.H/2/z,G.H-G.H/2/z); px,py=(q[0]-cx)*z+G.W/2,(q[1]-cy)*z+G.H/2; G.c.drawCircle(px,py,X(46,46)*f,LN(16)); G.c.drawCircle(px,py,X(46,46)*f,LN(9,YEL)); S.title('SAN JUAN ISLAND',t,.45,99,YEL,z=X(120,100),y=X(150,360)); lab('Washington',px+X(420,210),py+X(300,360),X(76,66)); lab('Canada',px+X(300,190),py-X(230,300),X(76,66))
@shot('b1','Washington',-.05)
def b1b(t,d,T): b=rel('b1','Vancouver',-.1); S.bg('chan',z=1.06); x,y=CH('sj'); glow(x,y,X(330,320),(255,240,150),170); W_=CH('wa'); V=CH('vi'); lab('Washington',X(1660,800),X(520,1180),X(76,58)); t>b and lab('Vancouver Isl.',X(300,290),X(520,1180),X(76,58)); lab('San Juan',x+X(20,0),y-X(210,215),X(80,72),YEL); pg(x,x,y+X(60,70),y+X(60,70),.34,.36,mth='smile',chew=True,sh=False)
@shot('b2')
def b2(t,d,T): b=rel('b2','border',-.1); S.bg('rayb',z=1.1); scroll(X(1330,540),X(570,900),X(1.65,1.75)*max(.05,back(t/.3)),3+1.2*math.sin(T*2)); ff('offi',560,250,.90,.74,1050,1700,yaw=.5,look=(.8,-.1),mth='smile',hr=(240,-60),pr='point',ar=-10,hl=(-130,130)) if G.W>G.H else None; S.title('THE BORDER',t,b,99,YEL,z=X(130,130),x=X(560,540),y=X(170,370))
@shot('b2','runs',-.05)
def b2b(t,d,T): S.bg('chan',z=1.04); route(CHP('h'),0); u=eio(t/max(.6,d*.8)); P_=[(X(900,520),-40),(X(900,520),X(300,420))]; route([(X(1010,560),-60),(X(1010,560),X(140,300)),(X(1010,560),X(300,480))],u); u>.95 and bigq(X(1010,560),X(470,760),X(230,230),T); S.title('"THE CHANNEL"',t,.1,99,WH,z=X(110,100),x=X(470,540),y=X(170,340),mw=X(700,900))
@shot('b3')
def b3(t,d,T): b=rel('b3','two',-.1); S.bg('rayr',z=1.1); man('offi',X(960,540),X(1720,2290),X(1.41,1.52),T,legs=G.H>G.W,yaw=0,look=(-.5,.5) if t<b else (0,0),mth='flat' if t<b else 'wobble',eyes=1.1 if t<b else 1.45,sweat=t>b-.3,brow=.8,hl=(-110,110),hr=(110,110)); S.title('UH-OH',t,.1,99,YEL,z=X(170,170),x=X(1540,540),y=X(420,400))
@shot('b3','two',-.35)
def b3b(t,d,T): b=rel('b3','And',-.05); u=eio((t-.15)/.6); v=eio((t-.65)/.6); S.bg('chan',z=1.04); route(CHP('h'),u); route(CHP('r'),v,(120,90,240)); x,y=CH('sj'); t>b and glow(x,y,X(300,300)*(1+.08*math.sin(T*9)),(255,250,170),230); stick('CHANNEL 1',X(400,270),X(250,640),-4,pop(t,.45),(255,214,206),z=X(74,52)); stick('CHANNEL 2',X(1560,800),X(250,1250),4,pop(t,.95),(226,214,255),z=X(74,52)); t>b and lab('San Juan',x+X(20,0),y-X(210,215),X(80,72),YEL)
@shot('b4')
def b4(t,d,T): b=rel('b4','Americans',-.15); S.bg('farm',z=1.08); ff('grif',470,250,.90,.82,1050,1570,yaw=.35,look=(.6,0),mth='flat',brow=-.6,eyes=.8,hr=(120,120),hl=(-200,-10),pl='fist',al=-90,hold_l=lambda a,q,c:(tube([(a,q+240),(a,q-610)],14,(200,150,100),6),ujack(a+6,q-600,230,150,T))); t>b and ff('cut',1440,820,.90,.82,1050,1570,yaw=-.35,look=(-.6,0),mth='flat',brow=-.6,eyes=.8,hl=(-120,120),hr=(200,-10),pr='fist',ar=-90,hold_r=lambda a,q,c:(tube([(a,q+240),(a,q-610)],14,(200,150,100),6),usflag(a+6,q-600,230,150,T))); say("Ours.",X(700,300),X(330,480),t,.35,b,z=X(100,100),tail=X((-60,70),(0,60))); say("Ours.",X(1210,780),X(330,480),t,b+.2,99,z=X(100,100),tail=X((60,70),(0,60)))
@shot('b4','And',-.05)
def b4b(t,d,T): S.bg('farm',z=1.2,y=30); ff('grif',560,250,.88,.80,1050,1560,yaw=0,look=(.8,0) if (t*1.1)%2<1 else (0,0),mth='flat',eyes=.9); ff('cut',1360,840,.88,.80,1050,1560,yaw=0,look=(-.8,0) if (t*1.1)%2<1 else (0,0),mth='flat',eyes=.9); pg(960,540,1060,1480,.86,.76,mth='smile',chew=True,look=(0,0)); S.title('AWKWARD',t,.7,99,YEL,z=X(140,140),y=X(170,370))
@shot('b5')
def b5(t,d,T): b=rel('b5',"twenty-five",-.1); g=rel('b5','American',-.4); S.bg('field',z=1.12,**drift(t,d,20)); ff('cut',1000,540,.94,.92,1060,1590,yaw=.15,look=(.1,0),mth='grin' if t>g else 'smile',eyes=1.05,hr=(200,-150) if t>g else (150,220),pr='thumb',ar=0,hl=(-200,90),pl='fist',al=30,elb=1); S.title('LYMAN CUTLAR',t,.3,b,YEL,z=X(130,118),x=X(430,540),y=X(330,370),mw=X(680,900)); S.title('AGE 25',t,b,99,WH,z=X(150,140),x=X(430,540),y=X(330,370))
@shot('b5','one',-.1)
def b5b(t,d,T): S.bg('field',z=1.5,y=X(120,160),blur=2); u=back(t/.4); man('cut',X(1360,540),X(1600,2190),X(1.2,1.30),T,legs=G.H>G.W,yaw=-.3 if G.W>G.H else 0,look=(-.6,.4),mth='grin',eyes=1.1,hl=(-150,40),hr=(20,60),held=lambda a,b_:spud((a[0]+b_[0])/2,-545,1.5,-10)); [plant(X(120,60)+i*X(210,190),X(1060,1680),X(1.9,1.4),T,i) for i in range(4)]; S.title('HIS POTATOES',t,.15,99,YEL,z=X(130,120),x=X(500,540),y=X(330,370),mw=X(760,900))
@shot('b6')
def b6(t,d,T): S.bg('rayb',z=1.1); pole(X(1420,800),X(1050,1580),X(760,900),X(1.7,1.22),'uk',T); pg(840,460,1050,1590,1.35,1.12,mth='smug',eyes=.85,look=(.1,0),hat='crown'); S.title('WORKS FOR THE BRITISH',t,.35,99,YEL,z=X(120,84),y=X(150,350))
@shot('b6','He',-.05)
def b6b(t,d,T): b=rel('b6','giant',-.1); S.bg('farm',z=1.05,**drift(t,d,30)); ff('grif',700,380,.94,.90,1060,1590,yaw=.3,look=(.5,-.1),mth='smirk',brow=-.3,eyes=.95,hr=(255,40),pr='open',ar=-10,hl=(-150,200),elb=-1); [sheep(X(1180,760)+i*X(210,170),X(1040,1590)+(i%2)*24,X(1.25,1.05),T,False,i) for i in range(X(4,3))]; S.title('CHARLES GRIFFIN',t,.3,b,YEL,z=X(120,100),y=X(150,350)); S.title('SO MANY SHEEP',t,b,99,WH,z=X(120,106),y=X(150,350))
@shot('b7')
def b7(t,d,T): S.bg('hill',z=1.12); x=X(960,540); y=X(1050,1600); [shp(rr(x-14,X(690,1130)+i*X(76,96),28,X(46,60),4),(250,248,240),6,0) for i in range(5)]; u=t/d; [(tube([(xx,y-X(70,90)),(xx,y-X(300,340))],16,(170,112,74),7),stick(q,xx,y-X(330,380),r_,1.,z=X(84,66))) for q,xx,r_ in(('BRITISH',X(420,220),-4),('AMERICAN',X(1500,830),4))]; pg(lerp(500,1420,u),lerp(230,820,u),1060,1490,.98,.90,walk=T*1.7,mth='smile',look=(.5,0),eyes=.85)
@shot('b7','borders',.1,cap=True)
def b7b(t,d,T): S.bg('hill',z=1.4,blur=5); pf(960,540,540,960,2.7,2.7,mth='smug',eyes=.7,look=(0,0),up=.3)
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T): b=rel('c1','The',-.05); S.bg('field',z=1.08); calx=X(430,300); pg(lerp(1900,1260,eo((t-b)/.7)),lerp(1300,660,eo((t-b)/.7)),1040,1590,1.05,.98,flip=True,walk=T*2 if t<b+.6 else None,mth='smile',chew=t>b+.6,look=(-.3,.3)); calen(calx,X(500,720),X(1.5,1.35)*max(.05,back(t/.25)),'JUNE','15',-4); S.title("HE'S BACK",t,b+.1,99,YEL,z=X(140,130),x=X(1230,540),y=X(180,370))
@shot('c1','Cutlar',-.1)
def c1b(t,d,T): S.bg('field',z=1.4,x=60,blur=4); ecu('cut',960,540,yaw=.2,look=(.4,.1),mth='teeth',brow=-1,eyes=.7,hl=(-90,90),hr=(120,20),pl='fist',pr='fist',held=lambda a,b:gun(40,-500,1.25,-30),shiver=2)
@shot('c2')
def c2(t,d,T):
    b=.05; e=rel('c2','end',-.05); S.bg('field',z=1.12,x=shake(t,b,26),y=shake(t,b,16)); x,y=X(960,540),X(1010,1560); smoke(x,y-X(120,140),X(2.8,2.4),t/1.7); [spud(x+q*X(420,330)*u,y-X(700,900)*u*(1-u)*(1+.3*abs(q))-60,.62,q*500*u) for q in(-1,-.5,.45,1) for u in[cl(t/1.1)] if u<1]
    if t>e: v=t-e; pg(960,540,1010-190*eo(v/1.6),1590-260*eo(v/1.6),1.15,1.05,ghost=True,mth='o' if v<.7 else 'flat',eyes=1.4 if v<.7 else 1.,look=(0,.4) if v<.7 else (0,0),up=.8*(v<.7))
    [plant(X(330,120)+i*X(260,210),X(1070,1640),X(1.5,1.25),T,i) for i in range(5)]
@shot('c3')
def c3(t,d,T): b=rel('c3','offers',-.1); S.bg('farm',z=1.12,x=-40+40*t/d); u=t/d; ff('cut',lerp(520,1050,u),lerp(330,600,u),.90,.86,1050,1590,yaw=.6,walk=T*1.4,look=(.6,.1),mth='flat',brow=.5,hr=(170,60),pr='fist',ar=0,hold_r=lambda a,q,c:dollars(a+70,q-10,.62,-8),hl=(-60,120),elb=-1); pg(lerp(130,640,u),lerp(60,300,u),760,1060,.62,.62,ghost=True,mth='flat',brow=-.8,look=(.8,.3),eyes=.8); S.title('THE RIGHT THING',t,.4,b,GRN,z=X(120,106),y=X(140,340)); S.title('OFFERS TO PAY',t,b,99,YEL,z=X(130,110),y=X(140,340))
@shot('c4',cap=False)
def c4(t,d,T): S.bg('farm',z=1.45,blur=6,x=-60); ecu('cut',X(860,470),470,yaw=.2,look=(.4,0),talk=tp(),mth='smile',brow=.8,up=.4,eyes=1.15,hl=(-150,200),hr=(190,20),elb=-1,pr='fist',ar=-30,held=lambda a,b:dollars(b[0]+50,b[1]-30,.86,-8)); say('Ten dollars?',X(1520,540),X(420,390),t,.05,z=X(110,120),tail=X((-190,60),(0,40)))
@shot('c5',cap=False)
def c5(t,d,T): S.bg('farm',z=1.45,blur=6,x=80); b=.05; ecu('grif',X(1060,540),540,yaw=-.15,look=(-.3,0),talk=tp(),mth='flat',brow=-.7,eyes=.75,hl=(-60,90),hr=(60,90),pl='fist',pr='fist'); say('One hundred.',X(450,540),X(420,400),t,b,z=X(116,126),tail=X((190,60),(0,40)),col=YEL)
@shot('c5','hundred',.75,cap=False)
def c5b(t,d,T): S.bg('farm',z=1.5,blur=6,x=-60); ecu('cut',960,540,yaw=.1,look=(.2,0),mth='flat',eyes=1.45,up=1.,blink=False,breath=.2,hl=(-120,120),hr=(120,120))
@shot('c6')
def c6(t,d,T): b=rel('c6','For',-.05); g=rel('c6','1859',-.1); S.bg('raypk',z=1.12); pg(960,540,1010,1400,1.35,1.20,ghost=True,mth='smug',hat='crown' if t>b else None,eyes=.85,look=(0,0)); stick('$100',X(850,440),X(850,1270),6*math.sin(T*3),pop(t,.1),(206,240,180),z=X(110,100)); S.title('FOR A PIG?',t,b,g,WH,z=X(150,140),y=X(170,370)); S.title('IN 1859?!',t,g,99,RED if False else YEL,z=X(160,150),y=X(170,370))
@shot('c7',cap=False)
def c7(t,d,T): b=rel('c7','lightning',-.15); S.bg('farm',z=1.45,blur=5,x=shake(t,b,30)); ecu('cut',X(820,540),540,yaw=.15,look=(.3,0),talk=tp(),mth='big',brow=-.9,eyes=1.15,hr=(240,-190),pr='point',ar=-84,hl=(-130,110)); t>b and [bolt(x,X(330,720) if q else X(560,930),X(1.3,1.2),r_) for q,x,r_ in((1,X(1710,930),8),(0,X(130,120),-8))]; say("You've got|a better chance",X(1460,540),X(480,430),t,0,rel('c7','getting',-.05),z=X(92,104),tail=X((-190,40),(0,20))); say("of getting hit by|LIGHTNING!",X(1440,540),X(480,430),t,rel('c7','getting',-.05),99,z=X(92,104),tail=X((-190,40),(0,20)),col=YEL)
@shot('c8')
def c8(t,d,T): b=rel('c8','arrest',-.1); S.bg('farm',z=1.1); ff('gov',1240,740,.92,.84,1050,1580,yaw=-.45,look=(-.7,0),mth='big' if (T*3)%1<.6 else 'teeth',brow=-.9,hl=(-300,-80),pl='point',al=186,hr=(120,110)); ff('grif',1640,970,.88,.78,1050,1560,yaw=-.45,look=(-.7,0),mth='flat',brow=-.7,eyes=.8); ff('cut',500,230,.88,.82,1050,1590,yaw=.4,look=(.8,0),mth='wobble',eyes=1.35,sweat=True,hl=(-190,-110),hr=(190,-110),al=-110,ar=-70); S.title('ARREST HIM!',t,b,99,RED,z=X(140,130),y=X(150,350))
@shot('c8','Americans',-.15)
def c8b(t,d,T): S.bg('field',z=1.12); ff('cut',620,540,.94,.92,1050,1590,yaw=.0,look=(0,-.2),mth='big',eyes=1.3,brow=.8,hl=(-200,-190+40*math.sin(T*12)),hr=(200,-190-40*math.sin(T*12)),al=-110,ar=-70,held=None); pg(1330,300,800,1130,.80,.62,ghost=True,flip=True,mth='smug',eyes=.8,look=(-.7,.3)); S.title('HELP!',t,.1,99,YEL,z=X(210,200),x=X(1320,540),y=X(330,400))
@shot('c8','army',-.2)
def c8c(t,d,T): u=eo(t/.5); S.bg('rayb',z=1.12+.05*t); glow(X(960,540),X(560,950),X(800,760),(255,246,200),210); ff('pick',960,540,1.12*(.9+.1*u),1.06*(.9+.1*u),1110,1650,yaw=.55 if t<d*.5 else 0,look=(.6,-.1) if t<d*.5 else (0,0),mth='smirk',brow=-.4,eyes=.9,hl=(-200,90),hr=(200,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); [star(X(960,540)+X(520,400)*math.cos(i*1.05+T*.4),X(560,880)+X(300,420)*math.sin(i*1.05+T*.4),X(34,34)*(.6+.4*math.sin(T*6+i)),YEL) for i in range(6)]
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T): b=rel('d1','Great',-.1); S.bg('hill',z=1.36,blur=5); ecu('pick',960,540,yaw=.15 if t<b else 0,look=(.2,0) if t<b else (0,0),mth='smirk' if t<b else 'grin',brow=-.4,eyes=.95,hl=(-120,110),hr=(120,120) if t<b else (215,-215),pr='open',ar=None if t<b else -120,tilt=0 if t<b else -5+3*math.sin(T*4)); t>b and [star(X(960,540)+q*X(330,300),X(430,850)+w,X(30,30)*(.6+.5*abs(math.sin(T*5+q*w))),YEL) for q in(-1,1) for w in(-60,70,200)]; S.title('GEORGE PICKETT',t,.25,b,YEL,z=X(120,104),x=X(1530,540),y=X(300,370),mw=X(700,900)); S.title('GREAT HAIR',t,b,99,GRN,z=X(130,130),x=X(1520,540),y=X(300,370),mw=X(600,900))
@shot('d1','Last',-.1)
def d1b(t,d,T): b=.45; S.bg('presi',z=1.3,x=60,y=60,blur=4) if False else S.bg('rayo',z=1.1,x=shake(t,b,18)); x,y=X(1230,540),X(560,880); G.c.drawRect(R(x-X(330,330)+14,y-X(420,430)+18,X(680,680),X(840,900)),P((40,20,40),70)); shp(rr(x-X(340,340),y-X(430,440),X(680,680),X(840,900),8),PAP,9,.03); text('WEST POINT',x,y-X(330,330),84,IN,'serif'); [ (line([(x-250,y-X(240,240)+i*76),(x+100-(i*37)%90,y-X(240,240)+i*76)],14,(170,156,150)),text('✓' if False else 'OK',x+230,y-X(222,222)+i*76,46,(90,150,100),'head')) for i in range(7)]; t>b and (G.c.drawRect(R(x-300,y+X(290,310),600,92),P((255,224,120))),text('PICKETT',x-270,y+X(362,382),74,IN,'head','l'),text('LAST',x+274,y+X(362,382),74,(214,50,56),'head','r')); man('pick',X(480,240),X(1120,2090) if False else X(1080,2000),X(.90,.80),T,yaw=.5,look=(.8,.2) if t<b+.4 else (0,0),mth='smile' if t<b else 'grin',eyes=1. if t<b else 1.25,up=.6*(t>b),legs=G.W>G.H,hl=(-120,120),hr=(180,-160) if t>b+.3 else (120,120),pr='thumb',ar=0) if G.W>G.H else None
@shot('d2')
def d2(t,d,T): b=rel('d2','sixty',-.1); u=eo(t/1.4); S.bg('bayp',z=1.10); boat(lerp(-300,760,u),X(790,1240),X(1.25,.95),T,1,('pick','sol1'),'us') if G.W>G.H else boat(lerp(-300,400,u),1180,.95,T,1,('pick','sol1'),'us'); boat(lerp(-300,1440,eo((t-.3)/1.6))-X(0,620),X(620,960),X(.80,.62),T,1,('sol2','sol3')); G.c.drawPath(sm([(-60,G.H+60),(-60,X(960,1560)),(G.W*.4,X(930,1520)),(G.W*.8,X(970,1560)),(G.W+60,X(940,1530)),(G.W+60,G.H+60)]),P((250,226,160))); line([(-60,X(960,1560)),(G.W*.4,X(930,1520)),(G.W*.8,X(970,1560)),(G.W+60,X(940,1530))],8); S.title('ABOUT 60 MEN',t,b,99,YEL,z=X(130,116),y=X(170,360))
@shot('d2','British',-.15)
def d2b(t,d,T): b=rel('d2','thirty-one',-.1); u=eo(t/1.1); S.bg('bayp',z=1.16,x=shake(t,b,16)); frig(lerp(X(2600,1800),X(960,560),u),X(850,1290),X(1.42,.88),T,-1,1,fire=0); boat(X(260,190),X(960,1480) if G.W>G.H else 1420,X(.55,.50),T,1,('pick','sol1')); S.title('31 GUNS',t,b,99,RED,z=X(190,180),y=X(180,390))
@shot('d3',cap=False)
def d3(t,d,T): b=rel('d3','Bunker',-.1); S.bg('hill',z=1.4,blur=4,x=shake(t,b,16)); ecu('pick',X(840,540),540,yaw=.15,look=(.2,-.2),talk=tp(),mth='big',brow=-.8,eyes=1.1,hr=(230,-190),pr='fist',ar=-86,hl=(-130,110)); say("We'll make a|BUNKER HILL|of it!",X(1510,540),X(520,480),t,.05,z=X(104,112),tail=X((-190,20),(0,10)),col=YEL)
@shot('d4')
def d4(t,d,T): b=rel('d4','lost',-.1); S.bg('hill',z=1.12); ff('pick',1180,700,.94,.88,1050,1590,yaw=0 if t<b else -.2,look=(-.6,.1) if t<b else (0,0),mth='grin' if t<b else 'flat',eyes=1. if t<b else 1.45,up=.9*(t>b),blink=False if t>b else None,hr=(230,-190) if t<b else (170,200),pr='fist',ar=-86 if t<b else None,hl=(-130,150)); pg(560,300,960,1360,1.0,.86,ghost=True,mth='flat',look=(.8,-.2) if t<b+.5 else (0,0),eyes=.65,brow=-.3); S.title('BUNKER HILL?',t,.2,b,WH,z=X(130,110),y=X(150,350)); S.title('THEY LOST THAT ONE',t,b,99,RED,z=X(130,92),y=X(150,350))
@shot('d5')
def d5(t,d,T):
    W_=[0,nth('d5','another',0),nth('d5','another',1),rel('d5','five',-.35),rel('d5','five',-.1)]; S.bg('bayp',z=1.05); L=((960,540,560,860,.50,.36),(330,250,650,1000,.54,.40),(1580,850,680,1040,.58,.42),(560,330,860,1290,.76,.52),(1420,780,890,1340,.80,.54))
    [frig(X(xw,xt)+X(1700,1100)*(1 if i%2==0 else -1)*(1-eo((t-W_[i]+.1)/.7)),X(yw,yt),X(sw,st),T,-1 if i%2==0 else 1,i) for i,(xw,xt,yw,yt,sw,st) in enumerate(L) if t>W_[i]-.1]; S.title('ANOTHER ONE',t,W_[1],W_[2],WH,z=X(130,120),y=X(150,350)); S.title('AND ANOTHER',t,W_[2],W_[3],YEL,z=X(130,120),y=X(150,350)); S.title('5 WARSHIPS',t,W_[4],99,RED,z=X(160,150),y=X(160,360))
@shot('d5','about',-.05)
def d5b(t,d,T): S.bg('quar',z=1.08); [row(('mar1','mar2','mar3','mar1','mar2','mar3','mar1')[:X(7,4)],X(960,1440)+j*X(100,130),X(.62,.66)+j*.06,X(180,140)+j*X(60,40),X(1700,900)+j*X(60,40),yaw=0,look=(0,0),mth='flat',brow=-.4,eyes=.9,**({} )) for j in range(2)]; S.title('2,000 MEN',t,.15,99,RED,z=X(170,160),y=X(170,370))
@shot('d6')
def d6(t,d,T): b=rel('d6','fourteen',-.1); S.bg('hill',z=1.06,**drift(t,d,20)); [ff(q,xw,xt,.74,.70,880+i%2*16,1420+i%2*30,yaw=-.3,look=(-.6,0),mth='wobble' if i%2 else 'flat',eyes=1.15,sweat=i%2==1) for i,(q,xw,xt) in enumerate((('sol1',330,170),('sol2',760,410),('sol3',1180,650),('sol1',1600,890)))]; [cannon(X(430,230)+i*X(520,320),X(960,1600),X(.86,.72),-1,-6) for i in range(3)] if t>b-.1 else None; S.title('461 AMERICANS',t,.7,b,YEL,z=X(130,110),y=X(150,350)); S.title('14 CANNONS',t,b,99,WH,z=X(150,140),y=X(150,350))
@shot('d7')
def d7(t,d,T): b=nth('d7','tourists',1); S.bg('bayp',z=1.12); frig(X(1440,800),X(640,960),X(.52,.38),T,-1,2); u=eo(t/1.2); x=lerp(X(-500,-400),X(820,500),u); y=X(890,1330); k=X(1.35,1.15); boat(x,y,k,T,1,('gent','lady')); parasol(x+X(120,100),y-X(300,250),X(1.05,.9)); S.title('TOURISTS?!',t,.25,99,YEL,z=X(170,160),y=X(170,370))
@shot('d7','They',-.05)
def d7b(t,d,T): b=rel('d7','watch',-.1); S.bg('hill',z=1.14,x=-30); ff('gent',420,220,.92,.84,1050,1580,yaw=.3,look=(.5,0),mth='smile',hl=(-60,-120),hr=(90,-120),pl='fist',pr='fist',al=-60,ar=-120,held=lambda a,q:binoc(24,-772,1.25)); ff('lady',980,560,.92,.84,1050,1610,yaw=.2,look=(.5,-.1),mth='grin',eyes=1.2,hr=(180,40),pr='fist',ar=-90,hold_r=lambda a,q,c:(tube([(a,q+60),(a+4,q-330)],11,(190,130,90),5),parasol(a+4,q-330,1.1)),hl=(-120,120)); ff('lady2',1500,880,.90,.80,1050,1570,yaw=-.1,look=(-.3,0),mth='o',eyes=1.2,**WAVE(T)); say('Which one|has the pig?',X(1440,600),X(190,440),t,.35,z=X(76,84),tail=X((40,20),(-20,70)))
@shot('d8')
def d8(t,d,T): tally(t,rel('d8','so',-.05),rel('d8','One',-.02),'rayb')
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): b=rel('e1','land',-.1); S.bg('bayp',z=1.1); [boat(X(1500,800)-X(60,40)*t-i*X(420,300),X(600,1010)+i*X(80,110),X(.72,.56),T+i,-1,('mar2','mar1') if i%2 else ('mar3','mar1'),'uk') for i in range(2)]; man('gov',X(430,300),X(1330,1800),X(1.0,1.0),T,yaw=.5,look=(.8,-.1),mth='big' if (T*3)%1<.6 else 'teeth',brow=-.9,legs=False,hr=(290,-100),pr='point',ar=-12,hl=(-130,110)); S.title('SEND IN THE MARINES',t,b,99,RED,z=X(120,88),x=X(1050,540),y=X(150,350))
@shot('e1','One',-.05)
def e1b(t,d,T): b=rel('e1','real',-.1); S.bg('hill',z=1.45,blur=5); ecu('sol2',X(960,540),540,yaw=.0,look=(.7*math.sin(T*5),0),mth='wobble',eyes=1.4,brow=.9,sweat=True,shiver=5,hl=(-90,90),hr=(120,20),pl='fist',pr='fist',held=lambda a,q:gun(40,-500,1.2,-30)); S.title('DO NOT SNEEZE',t,.25,99,YEL,z=X(110,112),x=X(1560,540),y=X(330,380),mw=X(640,900))
@shot('e2')
def e2(t,d,T): b=rel('e2',"name's",-.1); S.bg('quar',z=1.08); u=eo(t/1.2); [ff(q,xw,xt,.76,.70,960,1490,yaw=f,look=(f,0),mth='flat',eyes=1.15,**SAL) for q,xw,xt,f in(('mar1',300,130,.4),('mar3',1650,970,-.4))]; ff('adm',lerp(1700,960,u),lerp(1200,540,u),.98,.96,1070,1620,yaw=-.5 if t<1.2 else 0,walk=T*1.6 if t<1.15 else None,look=(-.5,0) if t<1.2 else (0,0),mth='flat',brow=-.4,eyes=.85); S.title('ADMIRAL BAYNES',t,b,99,YEL,z=X(130,104),y=X(140,350))
@shot('e2','somebody',-.1)
def e2b(t,d,T): b=rel('e2','explain',-.1); S.bg('quar',z=1.2); ff('offi',520,230,.92,.84,1050,1580,yaw=.5,look=(.8,0) if t<b else (.6,.7),mth='wobble',eyes=1.3,brow=.9,sweat=True,hl=(-60,70),hr=(60,70)); ff('adm',1130,640,.96,.88,1060,1600,yaw=-.4,look=(-.7,0),mth='flat',eyes=.8,brow=-.2,hl=(-130,150),hr=(130,150)); pg(1620,850,700,610,.60,.48,ghost=True,flip=True,mth='grin',eyes=1.2,look=(-.6,.2)); say('So, sir...|funny story.',X(560,360),X(196,440),t,.15,z=X(76,88),tail=X((-20,60),(-60,60)))
@shot('e3',cap=False)
def e3(t,d,T): S.bg('quar',z=1.5,blur=6); ecu('adm',X(1000,540),540,yaw=0,look=(0,0),talk=tp(),mth='flat',eyes=1.05,up=.9 if t<.6 else .2,brow=.3 if t<.6 else -.5,blink=False,hl=(-120,120),hr=(120,120)); say('A pig?',X(420,540),X(470,390),t,.05,z=X(150,160),tail=X((190,40),(0,20)),col=YEL)
@shot('e3','pig',.55,cap=False)
def e3b(t,d,T): S.bg('quar',z=1.3,x=60,blur=4); pf(960,540,560,950,2.3,2.5,ghost=True,mth='grin',eyes=1.2,up=.5,look=(0,0))
@shot('e4')
def e4(t,d,T): S.bg('quar',z=1.10); ff('adm',960,540,1.0,.96,1080,1620,yaw=.1,look=(0,0),talk=tp(),mth='flat',brow=-.6,eyes=.95,hr=(235,-215),pr='point',ar=-80,hl=(-200,90),pl='fist',al=30); [ff(q,xw,xt,.76,.70,970,1500,yaw=f,look=(f*1.5,0),mth='o',eyes=1.3,up=.6) for q,xw,xt,f in(('offi',360,130,.4),('mar1',1590,970,-.4))]; S.title('2 GREAT NATIONS',t,rel('e4','two',-.1),rel('e4','war',-.1),WH,z=X(120,100),y=X(130,340)); S.title('A WAR',t,rel('e4','war',-.1),99,RED,z=X(150,150),y=X(140,350))
@shot('e4','over',-.05)
def e4b(t,d,T): b=rel('e4','pig',-.1); S.bg('quar',z=1.45,blur=6,x=shake(t,b,14)); ecu('adm',X(800,540),540,yaw=.1,look=(.1,0),talk=tp(),mth='big',brow=-.9,eyes=1.05,hl=(-130,110),hr=(120,120)); pg(1560,300,960,1380,.70,.50,ghost=True,flip=True,mth='o' if t>b else 'smile',eyes=1.3,look=(-.7,-.2)) if G.W>G.H else None; S.title('A SQUABBLE',t,rel('e4','squabble',-.1),b,WH,z=X(120,140),x=X(1520,540),y=X(330,370),mw=X(640,900)); S.title('ABOUT A PIG',t,b,99,YEL,z=X(120,140),x=X(1520,540),y=X(330,370),mw=X(640,900))
@shot('e5')
def e5(t,d,T): b=rel('e5','no',-.12); S.bg('rayb',z=1.1,x=shake(t,b,30),y=shake(t,b,16)); ff('adm',X(560,540),540,.96,.94,1070,1610,yaw=.1,look=(0,0),mth='flat',brow=-.5,eyes=.7,hl=(-60,90),hr=(60,90),pl='fist',pr='fist'); S.title('NOPE.',t,b,99,YEL,z=X(280,250),x=X(1330,540),y=X(620,440)); S.title('THAT\'S IT',t,.05,b,WH,z=X(150,150),x=X(1330,540),y=X(560,390))
@shot('e6')
def e6(t,d,T): b=rel('e6','almost',-.05); S.bg('presi',z=1.06); man('pres',X(960,540),X(1230,1790),X(.90,.96),T,yaw=0,look=(-.1,.7) if t<b else (0,0),mth='flat' if t<b else 'gasp',eyes=1. if t<b else 1.5,up=.9*(t>b),legs=False,hl=(-80,60) if t<b else (-200,-120),hr=(80,60) if t<b else (200,-120),pl='fist' if t<b else 'open',pr='fist' if t<b else 'open',al=None if t<b else -110,ar=None if t<b else -70,held=(lambda a,q:(shp(rr(-110,-560,220,250,6),PAP,7.5,.04),[line([(-80,-520+i*34),(80-(i%3)*24,-520+i*34)],7,(160,146,140)) for i in range(5)])) if t<b else None); y=X(900,1420); shp(rr(X(420,90),y,X(1080,900),X(56,60),8),(170,108,76),9,.08); shp(rr(X(460,120),y+54,X(1000,840),900,0),(136,84,64),9,.03); S.title('THE PRESIDENT',t,.2,b,WH,z=X(120,110),y=X(120,330)); S.title('ALMOST WHAT?!',t,b,99,RED,z=X(130,110),y=X(120,330))
@shot('e6','Over',-.08)
def e6b(t,d,T): S.bg('presi',z=1.4,blur=5); b=.45; pf(960,540,560,960,2.5,2.6,ghost=True,mth='o' if t>b else 'flat',eyes=1.4 if t>b else .9,up=.9*(t>b),brow=-.6*(t>b),look=(0,0)); say('Excuse me?',X(1590,540),X(330,460),t,b,z=X(96,110),tail=X((-120,70),(0,60)))
@shot('e6','So',-.05)
def e6c(t,d,T): b=rel('e6','top',-.1); S.bg('presi',z=1.10); u=t/.55; j=abs(math.sin(min(t,1.4)*2.2*math.pi)); hit=shake(t%.45,0,10,60,10) if t<1.4 else 0; ff('scott',1060,570,1.06,1.02,1100+hit,1640+hit,yaw=-.3 if t<1.4 else 0,walk=T*1.1 if t<1.4 else None,look=(-.4,0) if t<1.4 else (0,0),mth='flat',brow=-.6,eyes=.8); G.W>G.H and ff('pres',360,360,.70,.70,1050,1590,yaw=.4,look=(.7,-.4),mth='o',eyes=1.3); S.title('THE TOP GENERAL',t,b,99,YEL,z=X(110,100),x=X(410,540),y=X(330,330),mw=X(680,920))
@shot('e7')
def e7(t,d,T): b=rel('e7','deal',-.1); S.bg('hill',z=1.10); ff('scott',960,540,.96,.88,1040,1540,yaw=0,look=(0,0),mth='smile',brow=-.2,eyes=.95,hl=(-190,40),hr=(190,40)); ff('mar2',420,170,.86,.80,1060,1590,yaw=.5,look=(.8,0),mth='smile',hr=(230,20),pr='open',ar=0,hl=(-130,150)); ff('sol1',1500,910,.86,.80,1060,1590,yaw=-.5,look=(-.8,0),mth='smile',hl=(-230,20),pl='open',al=180,hr=(130,150)); S.title('A DEAL',t,b,99,GRN,z=X(160,150),y=X(130,340))
@shot('e7','Everybody',-.05)
def e7b(t,d,T): b=rel('e7','hundred',-.15); S.bg('bayp',z=1.08); [frig(X(500,300)+i*X(420,260)+X(170,120)*t*(1 if i%2 else 1),X(570,900)+i*X(50,70),X(.44,.32)+i*.05,T,1,i) for i in range(3)]; [man('sol2',X(1500,860),X(1220,1840),X(.80,.80),T,legs=False,yaw=-.2,look=(-.6,-.1),mth='smile',hr=(200,-190+50*math.sin(T*9)),ar=-70,hl=(-140,150)),man('mar1',X(420,240),X(1220,1840),X(.80,.80),T,legs=False,yaw=.2,look=(.6,-.1),mth='smile',hl=(-200,-190+50*math.sin(T*9)),al=-110,hr=(140,150))]; S.title('GO HOME',t,.2,b-.05,WH,z=X(150,150),y=X(150,350)); S.title('100 vs. 100',t,b,99,YEL,z=X(150,140),y=X(150,350))
@shot('e7','Just',-.05)
def e7c(t,d,T): S.bg('chan',z=1.18-.08*t/d); x,y=CH('sj'); tugflags(t,x,y+20,1.); S.over.append(lambda:bigq(x+X(500,0),y+X(120,500) if G.W>G.H else y+500,X(320,300),T)); S.title("WHO OWNS IT?",t,.3,99,WH,z=X(130,120),y=X(150,350))
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T): b=rel('f1','twelve',-.1); S.bg('rayp',z=1.1); yv=int(lerp(1860,1872,cl(t/max(.8,d*.62)))); calen(X(660,540),X(560,730),X(1.9,1.55),'YEAR',str(yv),-3+2*math.sin(T*14)*(t<d*.62)); pg(1430,540,1000,1410,.98,.84,ghost=True,flip=True,mth='flat',eyes=.5,look=(-.6,-.2)); S.title('12 YEARS',t,b,99,YEL,z=X(170,170),y=X(190,370))
@shot('f2')
def f2(t,d,T): b=rel('f2','British',-.1); S.bg('chan',z=1.42,x=X(-150,-50)); x,y=X(804,470) if False else (X(890,500),X(575,960)); xx=G.W/2+(CH('sj')[0]-G.W/2)*1.42+X(150,50); yy=G.H/2+(CH('sj')[1]-G.H/2)*1.42; xx,yy=xx-0,yy; t>.3 and (tent(xx+X(130,120),yy+X(190,180),X(.72,.72)*pop(t,.3)),pole(xx+X(230,210),yy+X(190,180),X(190,190),.8,'us',T)); t>b and (tent(xx-X(110,100),yy-X(110,110),X(.72,.72)*pop(t,b)),pole(xx-X(10,10),yy-X(110,110),X(190,190),.8,'uk',T)); S.title('AMERICANS',t,.3,b,WH,z=X(120,120),y=X(150,350)); S.title('BRITISH',t,b,99,RED,z=X(130,130),y=X(150,350))
@shot('f2','And',-.05)
def f2b(t,d,T): S.bg('hill',z=1.2); ff('sol1',960,540,.96,.94,1060,1590,yaw=0,lean=4,look=(.5*math.sin(t*1.4),-.4),mth='sad' if t<1. else 'o',eyes=.55,hl=(-120,130),hr=(110,40),pr='fist',ar=-60); f=T*2.2; G.c.drawCircle(X(960,540)+X(260,240)*math.cos(f*1.3),X(330,760)+X(90,120)*math.sin(f*2.1),11,P(IN)); S.title('SO. BORED.',t,.4,99,YEL,z=X(140,140),x=X(1500,540),y=X(330,360),mw=X(660,900))
@shot('f3')
def f3(t,d,T): S.bg('engc',z=1.06); w=math.sin(T*3); ff('mar3',620,330,.92,.88,1050,1590,yaw=.45,look=(.6,.8),mth='smile',eyes=1.,elb=-1,hr=(210,40),pr='fist',ar=20,hold_r=lambda a,q,c:(shp(rr(a-10,q-40,120,110,14),(120,170,200),7.5,.14),tube([(a+100,q+30),(a+190,q-30)],18,(120,170,200),6),[line([(a+196+i*12,q-14+((T*260+i*37)%180)),(a+200+i*12,q+16+((T*260+i*37)%180))],6,(190,230,250)) for i in range(5)]),hl=(-150,200)); ff('mar1',1480,880,.86,.74,1050,1600,yaw=-.3,look=(-.4,.7),mth='grin',hl=(-215,75),elb=-1,pl='fist',al=-90,hold_l=lambda a,q,c:[(line([(a+i*16,q),(a+i*26-10,q-110)],8,(90,160,90)),NP.rose(a+i*26-10,q-124,1.3,((226,70,90),(255,214,90),(250,250,240))[i%3])) for i in(-1,0,1)],hr=(150,200)); S.title('A NICE GARDEN',t,.4,99,WH,z=X(130,110),y=X(140,340))
@shot('f3','soon',-.1)
def f3b(t,d,T):
    b=rel('f3','parties',-.15); S.bg('engc',z=1.12); BP.bunting(X(20,240),X(.9,1.)); [man(q,X(xw,xt),X(1040,1540),X(.74,.74),T,elb=-1,yaw=f,look=(f,0),mth=('grin','smile')[i%2],eyes=1.05,seed=i,**(dict(hr=(205,X(-8,80)+8*math.sin(T*5+i)),pr='fist',ar=-90,hold_r=lambda a,c_,e:mug(a,c_)) if i%2==0 else dict(hl=(-205,X(-8,80)+8*math.sin(T*5+i)),pl='fist',al=-90,hold_l=lambda a,c_,e:mug(a,c_,0,(214,190,170))))) for i,(q,xw,xt,f) in enumerate((('mar1',310,150,.4),('sol1',720,410,-.4),('mar2',1190,670,.4),('sol3',1610,930,-.4)))]; y=X(930,1470); table(X(960,540),y,X(1300,960),X(240,460)); cake(X(960,540),y+6,X(1.0,1.0)); S.over.insert(0,lambda:confetti(T,50)); S.title('PARTY!',t,b,99,YEL,z=X(170,170),y=X(270,500) if G.W>G.H else 500)
@shot('f3','Even',-.05,grade='dusk')
def f3c(t,d,T):
    S.bg('hilln',z=1.12); cx=((X(430,250),X(260,560),(255,120,110)),(X(1480,820),X(230,640),(140,200,255)),(X(960,540),X(180,760),YEL)); S.over.append(lambda:[line([(x+X(190,170)*u*math.cos(a)*.4,y+X(190,170)*u*math.sin(a)*.4),(x+X(190,170)*u*math.cos(a),y+X(190,170)*u*math.sin(a))],16,c_,a=255*(1-u*.7)) for i,(x,y,c_) in enumerate(cx) for u in[(t*.9+i*.33)%1] for a in np.arange(0,6.28,.52)]); ff('mar2',760,300,.88,.80,1050,1580,yaw=0,look=(.6,-.6),mth='flat',eyes=1.2,up=.5,hl=(-40,-10),hr=(40,-10),pl='flat',pr='flat',al=-40,ar=-140); ff('sol2',1250,790,.88,.80,1050,1580,yaw=-.1,look=(-.2,-.5),mth='grin',eyes=1.2,**WAVE(T)); S.title('JULY 4TH',t,.4,99,WH,z=X(150,140),y=X(150,350))
@shot('f4',cap=False)
def f4(t,d,T): S.bg('engc',z=1.45,blur=5); S.over.insert(0,lambda:confetti(T,34)); ecu('sol2',X(860,540),540,yaw=.15,look=(.4,0),talk=tp(),mth='grin',eyes=1.15,up=.4,hr=(220,-60),pr='fist',ar=-90,hold_r=lambda a,q,c:mug(a,q-10),hl=(-130,110)); say('Happy birthday|to your queen!',X(1500,540),X(400,420),t,.05,z=X(96,110),tail=X((-190,60),(0,30)))
@shot('f5',cap=False)
def f5(t,d,T): b=rel('f5','whatever',-.1); S.bg('hill',z=1.45,blur=5); S.over.insert(0,lambda:confetti(T,34)); ecu('mar1',X(1060,540),540,yaw=-.1,look=(-.3,0) if t<b else (0,0),talk=tp(),mth='smile' if t<b else 'flat',eyes=1.1,up=.3 if t<b else .9,brow=.5*(t>b),hl=(-220,-60),pl='fist',al=-90,hold_l=lambda a,q,c:mug(a,q-10,0,(214,190,170)),hr=(130,110)); say('And a happy...' if t<b else '...whatever|this is.',X(420,540),X(400,420),t,0 if t<b else b,z=X(94,116),tail=X((190,60),(0,30)),col=WH if t<b else YEL)
@shot('f6')
def f6(t,d,T): tally(t,rel('f6','after',.2),rel('f6','one',-.05),'raypk','smug','party','12 YEARS LATER')
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): u=eio((t-.3)/max(1,d*.7)); mapshot('B',[([SJ,(-95,58),(-55,62),(-15,60),BE],u,YEL)],1.03,None,[(SJ,'San Juan',X(40,170),X(110,120)),(BE,'Berlin',X(30,-60),X(100,110))],[('Germany',(240,150,60))]); S.title('ASK SOMEBODY ELSE',t,.3,99,WH,z=X(120,92),y=X(140,350))
@shot('g1','Kaiser',-.3)
def g1b(t,d,T): S.bg('kai',z=1.08); shp(rr(X(720,340),X(300,760),X(480,400),X(600,760),30),(214,150,60),9,.12); shp(rr(X(752,368),X(336,800),X(416,344),X(600,760),20),(170,50,70),7,.06); ff('kais',960,540,.96,.92,1070,1610,yaw=0,look=(0,0),mth='flat',brow=-.3,eyes=.9,hl=(-200,90),hr=(200,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); S.title('THE KAISER',t,.2,99,YEL,z=X(140,136),y=X(130,340))
@shot('g2')
def g2(t,d,T): b=rel('g2','argue',-.1); S.bg('kai',z=1.12,x=40); [ff(q,xw,xt,.88,.78,1050,1540+i%2*50,yaw=f,look=(f*1.4,0),mth=('big' if (T*2.6+i*.37)%1<.55 else 'teeth') if t>b else 'smile',brow=-.9*(t>b),eyes=1.1,**(dict(hr=(230,-90+60*math.sin(T*8+i)),pr='point',ar=-20,hl=(-140,40)) if t>b and i%2==0 else dict(hl=(-200,-120+50*math.sin(T*9)),hr=(200,-120-50*math.sin(T*9)),al=-110,ar=-70) if t>b else {})) for i,(q,xw,xt,f) in enumerate((('ex1',430,190,.4),('ex2',960,540,.0),('ex3',1490,890,-.4)))]; S.title('3 EXPERTS',t,.3,b,YEL,z=X(140,136),y=X(120,340)); S.title('NEIN! NEIN!',t,b,99,RED,z=X(130,130),y=X(120,340))
@shot('g2','almost',-.1)
def g2b(t,d,T): S.bg('kai',z=1.3,y=40); [shp(rr(X(380,60)+i*X(200,170)+(j%2)*30,X(1010,1560)-j*X(40,46),X(190,170),X(34,40),4),PAP if (i+j)%2 else (236,220,190),6,.06) for i in range(6) for j in range((3,6,2,4,7,3)[i])]; pg(1000,540,740,1180,1.0,.98,ghost=True,mth='o' if (T*.5)%1<.5 else 'flat',eyes=.05,blink=True); S.title('ALMOST A YEAR',t,.1,99,WH,z=X(130,112),y=X(150,360)); say('Zzz',X(1500,870),X(420,760),t,.3,z=X(110,100),tail=(-20,30))
@shot('g3')
def g3(t,d,T): b=rel('g3','Two',-.05); S.bg('rayo',z=1.1); [ff(q,xw,xt,.86,.80,1050,1560,yaw=f,look=(f*.8,-.2),mth='wobble',eyes=1.35,brow=.9,sweat=True,hl=(-40,-10),hr=(40,-10),pl='fist',pr='fist',al=-60,ar=-120) for q,xw,xt,f in(('mar2',330,200,.3),('sol1',1590,880,-.3))]; pg(960,540,1010,1410,.90,.66,ghost=True,mth='flat',look=(.8*math.sin(T*3),0),eyes=1.2); S.title('OCTOBER 1872',t,.1,b,WH,z=X(130,112),y=X(150,350)); S.title('AND?',t,b,99,YEL,z=X(170,170),y=X(170,370))
@shot('g3','And',-.05)
def g3b(t,d,T): S.bg('kai',z=1.35+.06*t/d,blur=4); ecu('kais',960,540,yaw=0,look=(-.1,.8) if t<d-.7 else (0,0),mth='flat',eyes=1.,up=.3,brow=-.2,hl=(-80,60),hr=(80,60),pl='fist',pr='fist',held=lambda a,q:(shp(rr(-150,-560,300,240,6),PAP,8,.04),shp(ell(90,-380,30,30),(206,50,56),6,.14)))
@shot('g4',cap=False)
def g4(t,d,T): S.bg('kai',z=1.42,blur=4); ecu('kais',X(860,440),440,yaw=.1,look=(0,0),talk=tp(),mth='flat',eyes=1.,brow=-.2,hr=(300,-60),pr='point',ar=-8,hl=(-130,110)); say('The|Americans.',X(1520,540),X(490,440),t,.05,z=X(130,150),tail=X((-180,50),(0,20)),col=YEL)
@shot('g4','Americans',.55,cap=False)
def g4b(t,d,T): S.bg('hill',z=1.12); S.over.insert(0,lambda:confetti(T,70)); [ff(q,xw,xt,.90,.80,1050-abs(math.sin(T*6+i))*40,1590-abs(math.sin(T*6+i))*50,yaw=0,mth='grin',eyes=1.2,sh=False,**WAVE(T,i)) for i,(q,xw,xt) in enumerate((('sol2',470,200),('cut',960,540),('sol1',1450,880)))]
@shot('g5',grade='dusk')
def g5(t,d,T): b=rel('g5','sail',-.15); S.bg('engc',z=1.1); u=eio(t/max(.8,b*1.0)); pole(X(960,540),X(960,1500),X(640,860),X(1.35,1.3),'uk',T,1-.72*u); ff('mar2',560,240,.88,.80,1050,1580,yaw=.4,look=(.6,-.4),mth='flat',brow=.4,**SAL); ff('sol1',1400,850,.88,.80,1050,1580,yaw=-.4,look=(-.6,-.4),mth='flat',brow=.4,hl=(-120,-226),al=-20,pl='flat')
@shot('g5','sail',-.15,grade='dusk')
def g5b(t,d,T): S.bg('bayp',z=1.1); frig(X(760,430)+X(90,60)*t,X(700,1060),X(.95,.68)*(1-.05*t),T,1,0); man('sol2',X(1500,820),X(1300,1920),X(.86,.84),T,legs=False,yaw=-.45,look=(-.7,-.1),mth='sad',brow=.7,hl=(-190,-190+40*math.sin(T*6)),al=-110,hr=(140,160)); S.title("WAR'S OVER",t,rel('g5','whole',-.1),99,WH,z=X(130,120),y=X(150,360))
@shot('g5','only',-.45)
def g5c(t,d,T): b=[tt for q,tt in S.K['g5'] if q.lower().startswith('pig')][-1]-S.T0-.08; tally(t,.25,b,'rayb','mad')
# ------------------------------------------------------------ H
def vis(t,T,mood='smile',look=(.6,-.3)): ff('now1',330,170,.80,.72,1040,1590,yaw=.4,look=look,mth=mood,eyes=1.1); ff('now2',1600,930,.74,.64,1040,1590,yaw=-.4,look=(-look[0],look[1]),mth=mood,eyes=1.1)
@shot('h1')
def h1(t,d,T): b=rel('h1','Well',-.05); S.bg('park',z=1.08); x,y=X(960,540),X(960,1510); k=X(1.05,.98); ped(x,y,k); w=8*math.sin(T*2.4); shp(sm([(x-X(290,280),y-280*k),(x-X(270,262),y-X(560,560)),(x-X(120,110),y-X(690,680)),(x+X(80,80),y-X(740,730)),(x+X(230,220),y-X(690,680)),(x+X(280,268),y-X(500,500)),(x+X(296,284)+w,y-280*k),(x+100,y-X(250,240)),(x-110+w,y-X(276,262))]),(240,236,250),9,.12); [line([(x+q*X(120,110),y-X(600,600)),(x+q*X(180,160)+w*.5,y-X(310,300))],6,(190,186,214)) for q in(-1,0,1)]; vis(t,T,'o'); S.title('WHO WON?',t,.2,b,YEL,z=X(150,150),y=X(130,340)); S.title('A STATUE',t,b+.3,99,WH,z=X(140,150),y=X(120,340))
@shot('h2')
def h2(t,d,T):
    b=rel('h2',"admiral",-.45); S.bg('rayp',z=1.1)
    for q,xw,xt,yt,a,w in(('pick',560,540,720,.05,'captain'),('adm',1360,540,1175,b,'admiral')):
        if t>a:
            x,y,k=X(xw,xt),X(540,yt),X(1.,.60)*pop(t,a)
            with at(x,y,k,-3 if q=='pick' else 3): card(0,0,X(620,700),X(740,780),1,0,(214,232,240)); G.c.save(); G.c.clipPath(rr(-X(296,336),-X(356,376),X(592,672),X(712,752),14),True); man(q,0,X(960,980),1.12,T,yaw=0,look=(0,0),mth='smile' if t<rel('h2',w,.25) else 'sad',brow=.6,legs=False); G.c.restore(); z=cl((t-rel('h2',w,.15))/.15); z>0 and [line([(-200*z,-200*z*s_),(200*z,200*z*s_)],ww,c_) for s_ in(-1,1) for ww,c_ in((64,IN),(40,(226,56,56)))]
def stat(x,y,k,T,**q): ped(x,y,k); pig(x-10*k,y-288*k,1.02*k,T,bronze=True,**q)
@shot('h3')
def h3(t,d,T): b=.12; S.bg('park',z=1.10,x=shake(t,b,16)); x,y=X(960,540),X(980,1520); glow(x,y-X(480,470),X(620,560),(255,244,170),200+40*math.sin(T*5)); stat(x,y,X(1.12,1.10)*max(.3,back(t/.25)),T,potato=True); vis(t,T,'grin'); S.over.insert(0,lambda:confetti(T,60)); S.title("IT'S THE PIG",t,b,99,YEL,z=X(150,140),y=X(150,350))
@shot('h4')
def h4(t,d,T): b=rel('h4','potato',-.12); S.bg('park',z=1.4,blur=5); z=1+.10*eo((t-.2)/1.4); s=X(2.4,2.5)*z; pig(X(960,540)-150*s,X(500,900)+262*s,s,T,bronze=True,potato=True); t>b and [star(X(960,540)+q*X(330,320),X(700,1130)+w,34*(.6+.5*abs(math.sin(T*6+q+w))),YEL) for q in(-1,1) for w in(-70,60)]; S.title('A POTATO',t,b,99,YEL,z=X(140,160),x=X(400,540),y=X(330,400),mw=X(620,900))
@shot('h5')
def h5(t,d,T): b=rel('h5','keep',-.1); S.bg('park',z=1.12); x,y=X(560,290),X(980,1140); stat(x,y,X(.98,.62),T,potato=True); s=X(1.5,1.08); pig(X(1330,640),X(950,1420),s,T,ghost=True,mth='smile' if t<b else 'grin',chew=t>b,look=(-.7,-.2) if t<b else (0,0),eyes=1.1 if t<b+.9 else .85,up=.4,flip=False,potato=False); t>b+1.4 and S.over.insert(0,lambda:confetti(T,20,3,.8))
# ------------------------------------------------------------ reel hooks
@shot('m1')
def m1(t,d,T): b=rel('m1','And',-.05); S.bg('bayp',z=1.1) if t<b else S.bg('rayo',z=1.12); t<b and [frig(X(300,210)+i*X(1300,680),X(540,860),X(.50,.36),T,1-2*i,i) for i in(0,1)]; pf(960,540,X(640,640),1120,2.0,2.4,mth='flat' if t<b else 'smile',chew=False,eyes=.8 if t<b else 1.3,brow=-.5*(t<b),up=.7*(t>b),look=(0,0) if t<b else (.6*math.sin(T*3),-.9)); t>b and spud(X(960,540)+X(150,160)*math.sin(T*3),X(230,560),X(1.2,1.2),20*math.sin(T*3)); S.title('ONE PIG',t,-.3,rel('m1','war',-.1),YEL,z=X(170,190),y=X(170,370)); S.title('ALMOST A WAR',t,rel('m1','war',-.1),b,RED,z=X(150,124),y=X(170,370)); S.title('ONE POTATO',t,b+.6,99,WH,z=X(120,140),y=X(120,370))
@shot('m2')
def m2(t,d,T): b=rel('m2','And',-.05); g=rel('m2','twelve',-.15); S.bg('rayr' if t<b else 'hill',z=1.12); 
@shot('m2','And',-.05)
def m2b(t,d,T): g=rel('m2','twelve',-.15); S.bg('hill',z=1.10); [ff(q,xw,xt,.80,.76,1040+i%2*20,1540+i%2*50,yaw=f,look=(f*1.6,0),mth='teeth',brow=-.8,eyes=.9,hl=(-60,90),hr=(60,90),pl='fist',pr='fist') for i,(q,xw,xt,f) in enumerate((('mar2',180,-50,.4),('mar1',500,200,.4),('sol1',1420,890,-.4),('sol3',1740,1130,-.4)))]; pg(960,555,900,1240,.86,.58,ghost=True,mth='smug',eyes=.85,look=(.7*math.sin(T*2.4),0)); S.title('2 ARMIES',t,.2,g,WH,z=X(150,150),y=X(150,360)); S.title('12 YEARS',t,g,99,YEL,z=X(170,170),y=X(160,370))
def m2(t,d,T): S.bg('field',z=1.12,x=shake(t,.0,16)); u=eo(t/.9); smoke(X(960,540),X(900,1400),X(2.2,2.),t/1.2+.1); pg(1130,600,960-120*u,1540-200*u,1.15,1.05,ghost=True,mth='o' if t<1.1 else 'flat',eyes=1.4 if t<1.1 else .8,brow=-.6*(t>1.1),look=(-.6,.1)); ff('cut',380,200,.86,.78,1050,1620,yaw=.45,look=(.8,-.1),mth='wobble',eyes=1.35,**GUN); S.title('AMERICAN SHOOTS',t,-.3,99,WH,z=X(110,96),y=X(130,340)); S.title('BRITISH PIG',t,-.3,99,YEL,z=X(150,146),y=X(280,480))
S.S=[(a,m2 if f.__name__=='m2' else f,g,c) for a,f,g,c in S.S]
S.ready(); S.end=S.L['h5'][1]+1.5
REELS=dict(r1='m1 b5 b6 c1 c2 c3 c4 c5 c6 c7 c8 d1 d2 d3 d4 d8 e2 e3 e4 e5',r2='m2 b1 b2 b3 b4 f1 f2 f3 f4 f5 f6 g1 g3 g4 h1 h2 h3 h4 h5')
CUES=[('a1',None,.4,'gull',.25),('a1','pig',0,'oink',.6),('a2','Again',.2,'chop',.3),('a4','shoot',.05,'boom',.7),('a4','five',0,'horn',.35),('a5','Pig',0,'drumm',.35),('a5','lose',0,'whoosh',.3),('b1','island',0,'whoosh',.3),('b2','treaty',0,'papr',.4),('b2','runs',0,'brush',.4),('b3','problem',0,'boing',.3),('b3','two',0,'brush',.4),('b4','British',0,'pop',.3),('b4','Americans',0,'pop',.3),('b4','together',.1,'oink',.4),('b5','potato',0,'pop',.4),('b6','British',0,'ding',.3),('b7','borders',.2,'oink',.55),('c1',None,.1,'papr',.35),('c1','back',0,'oink',.5),('c1','gun',0,'click',.6),('c2',None,.02,'boom',.85),('c2',None,.12,'squeal',.35),('c2','end',.1,'shing',.35),('c3','goes',0,'steps',.35),('c4',None,.1,'papr',.4),('c5','hundred',.3,'boing',.25),('c6','dollars',0,'bell',.4),('c7','lightning',0,'thunder',.6),('c8','arrest',0,'chain',.35),('c8','help',0,'gasp',.3),('c8','army',.1,'drumm',.4),('d1','Great',0,'shing',.35),('d1','Last',.4,'stampy',.5),('d2','lands',0,'splash',.4),('d2','British',.1,'horn',.4),('d3','Bunker',0,'drumm',.35),('d4','lost',0,'stampy',.4),('d5','another',0,'horn',.3),('d5','five',0,'boom',.35),('d6','cannons',0,'clang',.25),('d7','tourists',.1,'cheer',.25),('d7','watch',0,'ding',.2),('d8','One',0,'stampy',.9),('d8','pig',.35,'oink',.5),('e1','marines',0,'splash',.35),('e1','nervous',0,'heart',.6),('e2',None,.2,'steps',.4),('e3','pig',.55,'oink',.5),('e4','squabble',0,'gasp',.2),('e5','no',0,'stampy',.7),('e6','almost',0,'gasp',.35),('e6','bacon',.1,'squeal',.35),('e6','top',-.2,'boom',.35),('e7','deal',0,'ding',.35),('e7','goes',0,'horn',.3),('f1',None,.05,'papr',.4),('f1','twelve',-.3,'papr',.4),('f1','twelve',0,'toll',.3),('f2','camp',0,'pop',.3),('f3','garden',0,'splash',.2),('f3','parties',0,'cheer',.5),('f3','Fourth',0,'boom',.3),('f3','July',0,'boom',.3),('f4',None,0,'ding',.3),('f5','whatever',0,'boing',.2),('f6','one',0,'stampy',.9),('f6','pig',.35,'oink',.5),('g1','ask',0,'whoosh',.3),('g1','Kaiser',0,'drumm',.35),('g2','argue',0,'papr',.4),('g3','island',.3,'drumm',.4),('g4','Americans',.5,'cheer',.55),('g5','sail',0,'horn',.35),('h1','statue',0,'whoosh',.25),('h2','captain',.15,'stampy',.4),('h2','admiral',.15,'stampy',.4),('h3',None,.12,'shing',.4),('h3',None,.2,'cheer',.4),('h4','potato',0,'ding',.4),('h5','keep',.3,'oink',.6),('m1',None,0,'oink',.6),('m1','war',0,'horn',.35),('m2',None,0,'boom',.6),('m2',None,.15,'squeal',.35),('m2','And',.1,'drumm',.4)]
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('bayp',z=1.06); [frig(x,y,k,1.3,f,i) for i,(x,y,k,f) in enumerate(((1560,520,.62,-1),(560,520,.50,1)))]; pf(480,480,740,740,2.0,mth='smile',chew=True,eyes=1.,look=(.4,0)); man('pick',1520,1480,.98,1.3,yaw=-.3,look=(-.7,.1),mth='teeth',brow=-.9,eyes=1.1,legs=False,hl=(-215,-190),pl='fist',al=-96,hr=(130,110)); return lambda:(big('HE ATE A POTATO',960,170,150,WH,None,-2,1.,1700),big('IT ALMOST MEANT WAR',960,325,150,YEL,None,-2,1.,1700))
    def c1():
        S.bg('field',z=1.3,blur=3); pf(540,540,0,1120,2.7,2.7,mth='smile',chew=True,eyes=.85,look=(0,0)); return lambda:(big('THIS PIG ALMOST',540,360,140,WH,None,-2,1.,960),big('STARTED A WAR',540,520,150,YEL,None,-2,1.,960))
    def c2():
        S.bg('engc',z=1.08); man('mar1',240,1560,.86,1.3,yaw=.3,mth='grin',look=(.6,0),elb=-1,hr=(205,0),pr='fist',ar=-90,hold_r=lambda a,b,c_:mug(a,b)); man('sol2',840,1560,.86,2.3,yaw=-.3,mth='grin',look=(-.6,0),elb=-1,hl=(-205,0),pl='fist',al=-90,hold_l=lambda a,b,c_:mug(a,b,0,(214,190,170))); pig(540,1700,.95,1.3,ghost=True,mth='flat',brow=-.8,eyes=.85,hat='party'); return lambda:(big('12 YEARS OF WAR',540,370,140,WH,None,-2,1.,960),big('ONE CASUALTY',540,530,150,YEL,None,-2,1.,960))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
