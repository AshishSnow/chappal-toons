"""Emperor Norton: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/norton']
from props import *; import geo
S=Show('/home/claude/ink/norton'); at_=S.at; shot=S.shot
# ------------------------------------------------------------ staging helpers
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,74))
        line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def cu(kind,xw,xt,dyw=0,dyt=0,s=1.,**k): man(kind,X(xw,xt),X(1660+dyw,2140+dyt),X(1.5,1.62)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.72,st=.86,yw=980,yt=1520,sh=True,**k): x,y,s=X(xw,xt),X(yw,yt),X(sw*.84,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def drift(t,d,x=30,y=0): return dict(x=lerp(-x,x,t/d),y=lerp(-y,y,t/d))
def tp(): return S.talk(S.now)
def rel(k,w=None,o=0.): return at_(k,w,o)-S.T0
def lerpt(a,b,u): return tuple(lerp(p,q,u) for p,q in zip(a,b))
def stick(q,x,y,r,k,col=(255,250,234),tc=IN,z=None):
    if k<=.02: return
    z=z or X(66,60); m=F('head',z).measureText(q)
    with at(x,y,k,r): card(0,0,m+70,z*1.75,1,0,col); text(q,0,z*.36,z,tc,'head')
def pop(t,a): return back((t-a)/.22) if t>a else 0.
def xout(x,y,q,u,col=(226,56,56)): u>0 and [line([(x-q*u,y-q*u*s_),(x+q*u,y+q*u*s_)],w,c_) for s_ in(-1,1) for w,c_ in((50,IN),(30,col))]
def ecu(kind,xw,xt,dy=0,s=1.,**k): man(kind,X(xw,xt),X(1720,2290)+dy,X(1.41,1.52)*s,S.now,legs=G.H>G.W,**k)
WAVE=lambda T,i=0:dict(hl=(-190,-190+46*math.sin(T*10+i)),hr=(190,-190-46*math.sin(T*10+i)),al=-110,ar=-70)
SAL=dict(hr=(120,-226),ar=-160,pr='flat')            # hand to the cap
def shake(t,a,m=22,w=60,d=9): v=t-a; return m*math.exp(-d*v)*math.sin(v*w) if v>0 else 0
RAYS=['rayb','rayg','rayo','rayp']
def gag(t,a,txt,bgn,z=62,done=False,x=None,k=None,look=None):
    """the running gag: an imperial order, and the stamp that comes down on it"""
    u=cl((t-a+.14)/.14); q=shake(t,a); S.bg(bgn,z=1.12,x=q,y=q*.6); e=back(t/.25); xx=X(960,540) if x is None else x; kk=X(1.42,1.62) if k is None else k; order(xx+q,X(545,960)+q*.5,kk*max(.05,e),-3+1.5*math.sin(S.now*2),txt,u,done,z)
    pigeon(X(1560,890),X(960,1770),X(1.5,1.2),S.now,(-.7,-.3) if t>a else (-.8,-.6),'mad' if t>a and not done else 'smile',flip=True,eyes=1. if t<a or done else .8)
# maps
SF=(-122.4,37.8); DC=(-77,38.9); CN=(113.3,22.6)
CF=dict(P=((174,28,152),(174,28,152)),U=((-98,38.5,68),(-97,38,62)))
_M={}
class Pac(geo.Map):
    """a Pacific map that runs past 180 degrees: American coasts are drawn at lon+360"""
    def path(s,name):
        p=skia.Path()
        for r in geo.topo()[name]:
            if np.ptp(r[:,0])>300: continue
            x,y=s.xy(r[:,0]+(360 if r[:,0].mean()<0 else 0),r[:,1])
            if x.max()<-50 or x.min()>s.W+50 or y.max()<-50 or y.min()>s.H+50: continue
            p.addPoly([skia.Point(float(a),float(b)) for a,b in zip(x,y)],True)
        return p
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=(Pac if n=='P' else geo.Map)(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/nor_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L,z=1.,c0=None,pts=(),lit=()):
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5; [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L: p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(WH)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(60,60)/w)
    G.c=g0; c.restore(); return E
def lab(q,x,y,z,col=WH): S.over.append(lambda:big(q,x,y,z,col,None,0,1.,None,'serif'))
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T): S.bg('rayb',z=1.12,x=20*math.sin(T)); shadow(X(1330,540),X(1040,1590),190); man('emp',X(1330,540),X(1040,1590),X(.76,.94),T,yaw=-.15,mth='grin',eyes=1.05,brow=-.4,hr=(170,150),pr='fist',ar=80,hl=(-230,-150),pl='open',al=-120,hold_r=cane); pigeon(X(900,190),X(1010,1600),X(1.25,1.1),T,(.8,-.6)); S.title('EMPEROR',t,-.3,99,YEL,z=X(210,190),x=X(560,540),y=X(380,350)); S.title('OF THE UNITED STATES?',t,-.3,99,WH,z=X(100,92),x=X(560,540),y=X(520,470),mw=X(900,920))
@shot('a1','you',-.12)
def a1(t,d,T):
    b=rel('a1h'); S.bg('news',z=1.1); u=eo((t-b)/1.1); ff('editor',X(1130,740) if False else 1150,760,.84,.82,1040,1560,yaw=0 if t<b else -.5,look=(0,0) if t<b else (-.8,0),mth='smile' if t<b else 'flat',up=.5*(t>b),eyes=1.,hl=(-60,100) if t<b else (-110,120),hr=(90,60),pr='fist',ar=-40,hold_r=lambda a,q,c_:tube([(a+10,q+20),(a+36,q-90)],13,(255,206,80),6)); t>b-.1 and ff('joshb',lerp(-260,480,u),lerp(-240,270,u),.84,.82,1040,1560,yaw=.6,walk=T*1.7 if u<.98 else None,look=(.8,0),mth='smile',hr=(150,190),hl=(-120,200)); S.title('SAN FRANCISCO',t,.5,b,YEL,z=X(140,110),y=X(190,400)); S.title('1859',t,b,99,WH,z=X(170,160),y=X(190,400))
@shot('a1h','hands',-.1)
def a1b(t,d,T): S.bg('news',z=1.35,blur=5); e=eo(t/.4); cu('joshb',X(560,440),440,60,110,yaw=.1,look=(.1,.1),mth='grin',eyes=1.05,hr=(X(330,190),X(-10,60)),pr='open',ar=0,hl=(-110,130)); note(X(1330,820),X(560,1235)+(1-e)*300,X(1.25,.95)*(.6+.4*e),5+2*math.sin(T*2))
@shot('a2',cap=False)
def a2(t,d,T): S.bg('news',z=1.35,x=-50,blur=5); cu('editor',900,540,60,90,yaw=-.1,look=(-.1,.8) if t<.7 else (0,0),talk=tp(),mth='flat',up=.7,eyes=1.15,hl=(-90,30),hr=(110,30),pl='fist',pr='fist',held=lambda a,b:note(6,-330,.62,-3)); say('Sir? What|is this?',X(1610,540),X(380,440),t,.0,z=X(104,116),tail=X((-190,40),(0,50)))
@shot('a3',cap=True)
def a3(t,d,T): b=rel('a3','Emperor',-.1); S.bg('news',z=1.4,blur=6); cu('joshb',960,540,20,70,yaw=0,look=(0,-.2) if t<b else (0,0),talk=tp(),mth='flat',brow=-.4,eyes=.95,up=.4,hl=(-90,30) if t<b else (-230,-120),al=None if t<b else -120,hr=(100,30),pl='fist' if t<b else 'open',pr='fist',tilt=-3); S.title('EMPEROR',t,b,99,YEL,z=X(150,190),x=X(1560,540),y=X(420,450),mw=X(640,920))
@shot('a3','States',.55,cap=False)
def a3b(t,d,T): S.bg('news',z=1.12); ff('joshb',560,290,.86,.84,1040,1560,yaw=.5,look=(.8,0),mth='smile',hl=(-110,120),hr=(120,120)); ff('editor',1340,790,.86,.84,1040,1560,yaw=0,look=(0,0),mth='flat',eyes=1.35,blink=False,up=.9,breath=.2,hl=(-130,230),hr=(130,230)); pigeon(X(960,540),X(1010,1580),X(.9,.9),T,(0,0),eyes=1.1)
@shot('a4')
def a4(t,d,T): b=rel('a4','completely'); S.bg('rayr' if t>=b else 'rayo',z=1.1); f=lambda q:lambda a,c_,e:(shp(sm([(a+q*4,c_-30),(a+q*70,c_-44),(a+q*84,c_+20),(a+q*60,c_+66),(a+q*8,c_+40)]),(236,230,214),6.5,.1)); man('joshb',X(960,540),X(1050,1560),X(.78,.88),T,yaw=0,look=(0,0) if t<b else (0,.5),mth='flat' if t<b else 'wobble',brow=.8*(t>b),eyes=1. if t<b else 1.25,hl=(-120,230) if t<b else (-210,120),hr=(120,230) if t<b else (210,120),pl='open' if t<b else 'fist',pr='open' if t<b else 'fist',al=None if t<b else 170,ar=None if t<b else 10,hold_l=None if t<b else f(-1),hold_r=None if t<b else f(1)); S.title('NOT KIDDING',t,.05,b,WH,x=X(420,540),y=X(420,440),z=X(130,140),mw=X(620,900)); S.title('TOTALLY BROKE',t,b,99,YEL,x=X(420,540),y=X(420,440),z=X(130,130),mw=X(620,900)); t>b and [(shp(ell(cx-26,yy-14*w,34,20),(214,186,230),6,.1),shp(ell(cx+26,yy-14*w,34,20),(214,186,230),6,.1),shp(ell(cx,yy,9,26),(120,90,120),5,.1)) if yy<X(720,1100) else 0 for q,o in((1,0),(1.35,.5)) for cx in[X(960,540)+q*X(330,290)] for w in[math.sin(T*12+o*5)] for yy in[X(700,1060)-((t-b+o)*150)%300]]
@shot('a5')
def a5(t,d,T):
    S.bg('town',z=1.1); W_=[('NO DOGS|ON HATS',.0)]; b=rel('a5','everybody'); ecu_=0; ff('emp',1010,560,.84,.82,1050,1580,yaw=.35*math.sin(t*2.2),look=(.5*math.sin(t*3),0),mth='big' if (T*2)%1<.5 else 'grin',brow=-.6,hr=(250,-130+30*math.sin(T*9)),pr='point',ar=-30,hl=(-120,120)); [ff(q,xw,xt,.70,.72,1060+i*20,1640,yaw=f,walk=T*1.8+i*.4,look=(f,-.3),mth='flat',eyes=.7) for i,(q,xw,xt,f) in enumerate((('mrs',330-60*t,170-40*t,-.7),('bkr',1600+70*t,920+40*t,.7)))]; S.title('20 YEARS OF ORDERS',t,.15,b,YEL,z=X(130,74),y=X(150,360)); S.title('ALL IGNORED',t,b,99,RED,z=X(150,140),y=X(150,360))
@shot('a5','But',-.05)
def a5b(t,d,T):
    b=rel('a5','And',-.05); S.bg('rayp',z=1.12); r=rng(3); [order(X(960,540)+(i-3)*X(270,130),X(560,960)+(i%2*2-1)*X(60,190),X(.60,.62),(i-3)*7,'?',1.,False,150) for i in range(7) if i!=3]; e=1+.10*math.sin(T*5); glow(X(960,540),X(560,960),X(560,560),(255,244,180),230); order(X(960,540),X(560,960),X(1.15,1.15)*e,2*math.sin(T*3),'?',0.,False,230); S.title('ONE COMES TRUE',t,.3,b,GRN,z=X(140,118),y=X(150,360)); S.title('THE CRAZIEST ONE',t,b,99,YEL,z=X(140,112),y=X(150,360))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): b=rel('b1','And'); S.bg('town',z=1.12,**drift(t,d,30)); ff('josh',960 if t<b else 1000,540,.92,.92,1050,1580,yaw=.2,look=(.3,0),mth='grin' if t>b else 'smile',eyes=1.05,hr=(200,-130) if t>b else (130,230),pr='thumb' if t>b else 'open',ar=0 if t>b else None,hl=(-150,130),pl='fist',al=80,hold_l=cane); S.title('JOSHUA NORTON',t,.35,b,YEL,z=X(130,120),x=X(430,540),y=X(330,380),mw=X(700,900)); S.title('BUSINESSMAN',t,b+.4,99,GRN,z=X(130,120),x=X(400,540),y=X(330,380),mw=X(640,900)); t>b+.8 and stick('1852',X(1560,860),X(330,700),5,pop(t,b+.8),z=X(110,86))
@shot('b2')
def b2(t,d,T): b=rel('b2','stops',-.1); mapshot('P',[],1.02,None,[((113.3,22.6),None,0,0),((237.6,37.8),None,0,0)]); M=mp('P')[0]; x,y=M.xy(*CN); f=M.xy(237.6,37.8); x+=X(130,330); y+=X(160,60); [sackr(x+(i-1)*X(120,74),y+X(60,80)-(i%2)*20,X(.8,.62),(i-1)*5) for i in range(3)]; t>b and xout(x,y-30,X(170,150),min(1,(t-b)/.15)); S.title('CHINA STOPS SELLING RICE',t,.2,99,WH,z=X(110,72)); lab('San Francisco',f[0]-X(230,150),f[1]-X(30,60),X(70,58)); lab('China',M.xy(*CN)[0]+X(20,80),M.xy(*CN)[1]-X(70,80),X(84,76))
@shot('b2','And',-.03)
def b2b(t,d,T):
    b=rel('b2','shoots',-.1); u=eio((t-b)/1.1); S.bg('shop',z=1.1); v=int(lerp(4,36,u)); y=X(820,1350); x=X(960,540); sackr(x,y,X(1.7,1.6)); 
    ff('mrs',330,170,.86,.76,1140,1700,yaw=.5,look=(.8,0) if t<b else (.8,-.6),mth='smile' if t<b else 'gasp',eyes=1. if t<b else 1.4,up=.9*(t>b),sh=False,hr=(130,220) if t<b else (190,-120),hl=(-130,220) if t<b else (-190,-120),al=-110 if t>b else None,ar=-70 if t>b else None); ff('miner',1610,930,.84,.72,1140,1700,yaw=-.5,look=(-.8,-.5*(t>b)),mth='flat' if t<b else 'big',eyes=1. if t<b else 1.3,sh=False,hl=(-170,-80) if t>b else (-130,220),al=-120 if t>b else None)
    S.over.append(lambda:big(f'{v}¢',x,X(330,560),X(190+90*u,190+80*u),mix(YEL,RED,u),None,-3)); u>.95 and stick('A POUND',x,X(430,700),4,1.,z=X(56,56))
@shot('b3')
def b3(t,d,T): S.bg('wharf',z=1.1); tall(X(lerp(1560,1240,eo(t/2)),lerp(900,640,eo(t/2))),X(800,1230),X(.98,.80),T,rice=True); yy=X(842,1325) if False else G.H*.78; G.c.drawRect(R(-10,yy,G.W+20,G.H),P((190,140,98))); line([(-10,yy),(G.W+10,yy)],9); [line([(-10,yy+i*X(44,60)),(G.W+10,yy+i*X(44,60))],5,(134,92,70)) for i in range(1,8)]; ff('josh',420,230,.86,.76,1050,1680,yaw=.6,look=(.9,-.2),mth='o' if t<1.2 else 'grin',eyes=1.3,up=.7,hr=(230,-60),pr='point',ar=-10,hl=(-120,140)); S.title('FULL OF RICE',t,.55,99,YEL,z=X(140,124),y=X(170,360),x=X(620,540))
@shot('b3','So',-.03)
def b3b(t,d,T):
    b=rel('b3','Twenty-five'); S.bg('wharf',z=1.18); xs=[(-2,0),(-1,0),(0,0),(1,0),(2,0),(-1.5,1),(-.5,1),(.5,1),(1.5,1),(-1,2),(0,2),(1,2)]; x,y=X(1240,540),X(1010,1640)
    for i,(a,c_) in enumerate(xs): u=cl((t-.07*i)/.2); u>0 and sackr(x+a*X(210,190),y-c_*X(180,160)-700*(1-u)**2,X(1.0,.92),(i%3-1)*4)
    t>.8 and man('josh',x,y-X(540,490)+X(0,0),X(.40,.52),T,mth='grin',yaw=0,**WAVE(T)); S.title('ALL OF IT',t,.35,b,WH,z=X(150,150),x=X(420,540),y=X(400,380)); S.title('$25,000',t,b,99,GRN,z=X(190,190),x=X(420,540),y=X(400,390))
@shot('b4',cap=False)
def b4(t,d,T): S.bg('rayg',z=1.12); cu('josh',X(860,540),540,120,230,s=.92,yaw=.15,look=(.3,-.4),talk=tp(),mth='grin',eyes=1.,brow=-.3,hl=(-60,40),hr=(60,40),pl='fist',pr='fist',al=-60,ar=-120); [G.c.drawPath(ell(q[0],q[1],26,24),P(GOLD)) or ink(ell(q[0],q[1],26,24),6) for i in range(X(16,16)) for q in[((i*197+60)%G.W,(T*420+i*311)%(G.H+100)-50)] if abs(q[0]-X(860,540))>X(360,390)]; say("I'm going to be|SO rich.",X(1500,540),X(400,400),t,.1,z=X(98,104),tail=X((-190,60),(0,50)),col=YEL)
@shot('b5')
def b5(t,d,T):
    W_=[rel('b5','another',-.1)]+[tt-S.T0-.1 for w,tt in S.K['b5'] if w.startswith('another')][1:]; S.bg('bay',z=1.1); n=sum(t>q for q in W_); L=((1420,800,650,900,.60,.44),(860,330,760,1080,.74,.56),(1560,760,900,1280,.86,.66))
    [tall(X(xw,xt)+X(1500,1000)*(1-eo((t-W_[i])/.8)),X(yw,yt),X(sw,st),T,flip=-1,rice=True,seed=i) for i,(xw,xt,yw,yt,sw,st) in enumerate(L) if t>W_[i]]; S.title('ANOTHER ONE',t,W_[0]+.15,W_[1],WH,z=X(130,120)); len(W_)>2 and (S.title('AND ANOTHER',t,W_[1]+.1,W_[2],YEL,z=X(140,126)),S.title('AND ANOTHER!',t,W_[2]+.1,99,RED,z=X(150,130)))
    x=X(270,220); man('josh',x,X(1340,1900),X(.95,.92),T,yaw=.6,look=(.9,-.2),mth='grin' if t<W_[0]+.3 else 'wobble' if t<W_[-1] else 'gasp',eyes=1. if t<W_[0]+.3 else 1.4,brow=.8*(t>W_[0]+.3),sweat=t>W_[0]+.3,legs=False,hl=(-120,120),hr=(110,110))
@shot('b6')
def b6(t,d,T):
    b=rel('b6','Now'); g=rel('b6','three',-.1); S.bg('rayr' if t>b else 'rayb',z=1.1,x=shake(t,g)); u=eo((t-b)/.5); k=lerp(1.9,.55,eio((t-g)/.3)); sackr(X(1300,740),X(960,1530),X(k,k)); man('josh',X(560,540) if G.W>G.H else 250,X(1050,1600),X(.80,.72),T,yaw=.5,look=(.8,.3),mth='smile' if t<b else 'gasp' if t<g+.6 else 'sad',eyes=1. if t<b else 1.4,brow=.9*(t>b),hl=(-120,130) if t<b else (-180,-130),al=None if t<b else -110,hr=(120,130) if t<b else (180,-130),ar=None if t<b else -70); S.title('PAID: 12¢',t,.3,g,WH,z=X(150,140),y=X(190,400)); S.title('WORTH: 3¢',t,g,99,RED if False else YEL,z=X(170,150),y=X(190,400))
@shot('b7')
def b7(t,d,T):
    b=rel('b7','He',0); b=[tt for w,tt in S.K['b7'] if w.startswith('loses')][0]-S.T0-.15; S.bg('court',z=1.08,x=shake(t,b),y=shake(t,b,14)); man('judge',X(960,540),X(1120,1640),X(.94,1.0),T,yaw=-.1,look=(-.5,.5),mth='flat',brow=-.6,eyes=.8,legs=False,hr=(230,-60) if t<b else (230,60),pr='fist',ar=-60,hold_r=lambda a,c_,e:gavel(a,c_,.62,-70 if t<b-.12 else -8)); y=X(660,1130); shp(rr(X(490,90),y,X(940,900),X(500,420),8),(176,110,74),9,.06); shp(rr(X(460,60),y-30,X(1000,960),46,6),(206,136,90),8,.08); [shp(rr(X(530,130)+i*X(300,280),y+60,X(260,250),X(230,250),6),(156,94,66),6,.05) for i in range(3)]; ff('josh',340,250,.74,.66,1060,1680,yaw=.5,look=(.8,-.4),mth='teeth' if t<b else 'gasp',eyes=1.1 if t<b else 1.4,sweat=True,brow=.7,hr=(210,-60) if t<b else (120,200),ar=-20 if t<b else None); S.title('LOST',t,b,99,RED,z=X(190,190),x=X(1590,540),y=X(330,400))
@shot('b7','money',-.55)
def b7b(t,d,T):
    b=rel('b7','pretty',-.1); S.bg('town',z=1.16); u=eo((t-b)/.3); kk='josh' if t<b else 'joshb'; ff(kk,960,540,.90,.90,1050,1580,yaw=0,look=(0,-.7) if t<b else (0,.1),mth='gasp' if t<b else 'sad',eyes=1.3 if t<b else .9,brow=.9,hl=(-130,230),hr=(130,230)); v=t; pull=lambda f,x0,y0,o,a:(lambda w:w>0 and f(x0+a*w*w*500,y0-w*w*900))(max(0,t-o))
    [money_(X(960,540)+q*X(330,260)+q*200*t*t,X(620,1050)-500*t*t-i*40,.5,q*20+t*90*q) for i,q in enumerate((-1,1,-1.4,1.4))]
    if t>b: c=X(960,540); y=X(330,740)-X(420,500)*u**1.6; feather_=0; [line([(c+q*60,y+90),(c+q*60,y-900)],6,(110,90,90)) for q in(-1,1)]; shp(rr(c-104,y-90,208,180,10),(74,64,70),8,.14); shp(rr(c-106,y+40,212,40,4),(214,150,60),6,.1); shp(ell(c,y+92,170,26),(74,64,70),8,.14)
    S.title('EVERYTHING',t,b,99,WH,z=X(150,140),x=X(420,540),y=X(420,400),mw=X(640,900))
def money_(x,y,k,r):
    with at(x,y,k,r): shp(rr(-200,-96,400,192,8),(176,216,160),8,.05); text('$',0,50,140,(50,110,76),'head')
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T): b=rel('c1','Norton',-.05); S.bg('town',z=1.12,x=-40); [ff(q,xw,xt,.70,.70,1050+i*20,1560+i*30,yaw=.65,walk=T*1.9+i*.3,look=(.8,0),mth='flat',eyes=.85,**(dict(hold_r=lambda a,c_,e:trunk(a,c_+130,.55),pr='fist',ar=90) if i!=1 else {})) for i,(q,xw,xt) in enumerate((('miner',260+230*t,90+130*t),('bkr',800+230*t,430+130*t),('kid2',1330+230*t,780+130*t)))]; S.title('GET A JOB?',t,.3,99,WH,z=X(150,140))
@shot('c1','Norton',-.05)
def c1b(t,d,T):
    b=rel('c1','promotion',-.12); S.bg('rayo' if t<b else 'rayb',z=1.12); k=1+.25*math.exp(-6*max(0,t-b))*(t>b); x,y=X(960,540),X(1050,1590)
    if t<b: man('joshb',x,y,X(.80,.90),T,yaw=0,mth='smile',eyes=.8,brow=-.4,hl=(-110,120),hr=(230,-200),pr='point',ar=-80)
    else: glow(x,X(600,960),X(700,700),(255,240,170),210); man('emp',x,y,X(.76,.90)*k,T,yaw=0,mth='grin',eyes=1.1,hl=(-200,90),hr=(200,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); S.over.insert(0,lambda:confetti(T,60))
    S.title('PROMOTION!',t,b,99,YEL,z=X(140,150),x=X(400,540),y=X(330,350),mw=X(640,920))
@shot('c2',cap=False)
def c2(t,d,T): b=rel('c2','Eh'); S.bg('news',z=1.35,x=-50,blur=5); cu('editor',900,540,60,90,yaw=.1,look=(.1,.8) if t<b else (0,0),talk=tp(),mth='flat' if t<b else 'smirk',up=.6,eyes=1. if t<b else .75,hl=(-90,30) if t<b else (-190,60),hr=(110,30) if t<b else (190,60),pl='fist' if t<b else 'open',pr='fist' if t<b else 'open',al=None if t<b else -150,ar=None if t<b else -30,held=(lambda a,c_:note(6,-330,.62,-3)) if t<b else None); say('Emperor, huh?' if t<b else 'Eh.|Page three.',X(1640,540),X(390,440),t,0 if t<b else b,z=X(96,112),tail=X((-190,60),(0,50)))
@shot('c3')
def c3(t,d,T): S.bg('town',z=1.16); ff('kid2',X(960,540) if G.W>G.H else 540,540,.90,.90,1050,1580,yaw=.1,look=(0,0),mth='big',eyes=1.2,up=.5,hl=(-170,20),pl='fist',al=0,hr=(170,20),pr='fist',ar=180,held=lambda a,b:paper(0,-330,X(330,330),1,-2+2*math.sin(T*7),'WE HAVE AN|EMPEROR?',None,'THE BULLETIN')); S.title('THEY PRINT IT',t,.1,99,YEL,z=X(130,130),x=X(420,540),y=X(420,360),mw=X(620,900))
@shot('c3','So',-.03)
def c3b(t,d,T): S.bg('palace',z=1.12); x=X(960,540); man('emp',x,X(1230,1800),X(.90,1.0),T,yaw=.05,look=(.2,.7),mth='smirk',brow=-.5,eyes=.8,legs=False,hl=(-190,215),pl='flat',al=20,hr=(110+26*math.sin(T*14),200),pr='fist',ar=60); y=X(950,1470); shp(rr(x-X(430,400),y,X(860,800),X(60,60),8),(176,112,76),9,.08); shp(rr(x-X(400,370),y+56,X(800,740),900,0),(140,86,64),9,.03); shp(poly((x-120,y+10),(x+230,y+10),(x+262,y+52),(x-146,y+52)),PAP,6,0); quill(x+124+26*math.sin(T*14),y+16,24,.9); pigeon(x-X(330,290),y+4,X(.95,.95),T,(.8,0)); S.title('FIRST ORDER',t,.15,99,WH,z=X(120,130),x=X(330,540),y=X(330,350),mw=X(560,900))
@shot('c3','thing',.15)
def c3c(t,d,T): b=rel('c3','fire',-.1); S.bg('rayb',z=1.1); capitol(X(960,540),X(1010,1540)+shake(t,b,12),X(1.25,1.10),False); order(X(420,540),X(500,760),X(1.05,1.0)*pop(t,b),-6,'FIRE|CONGRESS',0,False,74)
@shot('c4',cap=False)
def c4(t,d,T): b=rel('c4','Out',-.05); S.bg('town',z=1.4,blur=5,x=shake(t,b,24)); ecu('emp',X(820,430),430,yaw=.2,look=(.3,0),talk=tp(),mth='big' if t>b else 'flat',brow=-.9,eyes=.9 if t<b else 1.2,hr=(330,-60) if t>b else (235,-190),pr='point',ar=-6 if t>b else -80,hl=(-120,120)); say('All of them.' if t<b else 'OUT!',X(1510,540),X(500,390),t,0 if t<b else b,z=X(100,110) if t<b else X(210,190),tail=X((-190,70),(0,30)),col=WH if t<b else YEL)
@shot('c4','Out',.55,cap=False)
def c4b(t,d,T): S.bg('cong',z=1.08); [ff(q,xw,xt,.84,.78,1060,1600+i%2*30,yaw=(.2,0,-.2)[i],look=(0,0),mth='flat',eyes=1.2,blink=False,breath=.2) for i,(q,xw,xt) in enumerate((('cong1',470,210),('cong2',960,560),('cong3',1450,880)))]
@shot('c5')
def c5(t,d,T): gag(t,.18,'FIRE|CONGRESS','rayb',74)
@shot('c6')
def c6(t,d,T): b=rel('c6','march',-.2); S.bg('fort',z=1.1); [ff(q,xw+90*t*(t>.3),xt+60*t,.80,.78,1040+i%2*24,1560+i%2*50,yaw=.65,walk=T*1.8 if t>.3 else None,look=(.8,0),mth='flat',hr=(120,60),hl=(-60,120)) for i,(q,xw,xt) in enumerate((('sold',300,60),('sold2',700,330),('sold',1120,640)))]; order(X(1560,860),X(400,560),X(.80,.62)*pop(t,.25),5,'SEND IN|THE ARMY',0,False,74); S.title('SEND THE ARMY',t,b,99,YEL,z=X(130,112),x=X(620,540),y=X(170,340))
@shot('c6','over',.0)
def c6b(t,d,T): u=eio(t/max(.8,d*.75)); E=mapshot('U',[([SF,(-112,40),(-98,40),(-86,40.5),DC],u,(255,236,120))],1.04,None,[(SF,'San Francisco',X(190,190),X(70,-40)),(DC,'Washington',X(-40,-120),X(-44,-50))]); [ (shp(ell(E[0][0]+q*46,E[0][1]-34,17,18),(246,196,156),5,.1),shp(rr(E[0][0]+q*46-18,E[0][1]-62,36,22,5),(58,80,150),5,.1),shp(rr(E[0][0]+q*46-18,E[0][1]-18,36,40,6),(58,80,150),5,.1)) for q in(-1,0,1)]; S.title('THROW THEM OUT',t,.1,99,WH,z=X(130,104))
@shot('c7')
def c7(t,d,T): gag(t,rel('c7','ignored',-.02),'THROW|THEM OUT','rayo',74)
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T): b=rel('d1','San',-.1); S.bg('town',z=1.1); ff('emp',960,540,.84,.84,1050,1590,yaw=.0,look=(0,0) if t<b else (.5,.1),mth='smile',eyes=1. if t<b else 1.2,hl=(-120,130),hr=(150,170),pr='fist',ar=80,hold_r=cane); t>b and [ff(q,xw+f*X(500,360)*(1-eo((t-b)/.5)),xt+f*300*(1-eo((t-b)/.5)),.74,.70,1050,1640,yaw=-.5*f,lean=-9*f,look=(-.7*f,.2),nod=.6,mth='grin',hl=(-60,80) if f>0 else (-60,120),hr=(60,80)) for q,xw,xt,f in(('mrs2',1480,900,1),('miner',430,170,-1))]; S.title('PLAYING ALONG',t,b+.5,99,YEL,z=X(110,110),x=X(960,540),y=X(130,350)); t>b+.6 and say('Your Majesty.',X(400,360),X(330,520) if False else X(330,500),t,b+.7,z=X(74,76),tail=X((30,70),(-40,120)))
@shot('d2')
def d2(t,d,T):
    b=rel('d2','gold',-.1); S.bg('fort',z=1.14); x=X(1160,640); u=eo((t-.5)/.4)
    ff('sold',470,210,.84,.78,1050,1590,yaw=.55,look=(.8,0),mth='smile',hr=(230,40) if t<.9 else (130,220),pr='open',ar=0 if t<.9 else None)
    if t<.75: ff('joshb',1160,730,.84,.82,1050,1580,yaw=-.4,look=(-.7,.2),mth='smile',hl=(-190,40),hr=(130,220)); c=X(820,480); shp(rr(c-100,X(560,1010),200,70,10),NAVY,8,.1); shp(rr(c-90,X(520,970),180,50,10),NAVY,8,.1); [star(c+q*50,X(545,995),20) for q in(-1,1)]
    else: ff('emp',1160,730,.84,.82,1050,1580,yaw=-.2,look=(-.4,.6),mth='grin',eyes=1.15,hat=False,hl=(-200,90),hr=(200,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); [glow(X(1160,730)+q*X(80,86),X(645,1060),110+20*math.sin(T*9),(255,240,150),200) for q in(-1,1) if t>b]
    S.title('ARMY LEFTOVERS',t,.3,b,WH,z=X(130,108)); S.title('GOLD SHOULDERS',t,b,99,YEL,z=X(130,108))
@shot('d2','And',-.03)
def d2b(t,d,T):
    b=rel('d2','sticks',-.1); g=rel('d2','feather',-.15); S.bg('palace',z=1.35,blur=4); x,y=X(960,540),X(1720,2290); s=X(1.41,1.52); hatk=X(0,0)
    if t<b: man('emp',x,y,s,T,yaw=0,look=(0,-.6),mth='smile',hat=False,legs=G.H>G.W,hl=(-190,-150),hr=(190,-150),al=-100,ar=-80); yy=X(300,760)-X(330,400)*(1-eo(t/.6)); q=(120,92,74); shp(rr(x-X(170,184),yy-X(230,250),X(340,368),X(260,280),16),q,9,.14); shp(rr(x-X(172,186),yy-X(40,40),X(344,372),X(60,64),6),GOLD,7,.1); shp(ell(x,yy+X(26,28),X(290,320),X(36,40)),q,9,.14)
    else: ecu('emp',960,540,yaw=.0,look=(-.4,-.7) if t<g+.5 else (0,0),mth='grin',eyes=1.15,hl=(-120,120),hr=(120,120)); 
    S.title('TALL HAT',t,.2,b,WH,z=X(130,130),x=X(330,540),y=X(420,400)); S.title('GIANT FEATHER',t,g,99,YEL,z=X(150,130),x=X(1580,540),y=X(420,400),mw=X(600,900))
@shot('d3')
def d3(t,d,T): S.bg('town',z=1.14,x=-60+50*t); u=t/d; ff('emp',lerp(500,1200,u),lerp(330,660,u),.84,.86,1050,1580,yaw=.6,walk=T*1.5,look=(.6,0),mth='smirk',brow=-.4,hr=(170,170),pr='fist',ar=80,hold_r=cane,hl=(-60,120)); pigeon(X(lerp(500,1200,u),lerp(330,660,u))-X(330,250),X(1040,1590),X(1.0,.9),T,(.6,-.4),walk=True,hat='emp'); S.title('INSPECTION TIME',t,.2,99,YEL,z=X(130,104),y=X(130,350))
@shot('d3','Sidewalks',-.05)
def d3b(t,d,T): S.bg('town',z=1.3,y=X(60,60)); ff('emp',820,440,.84,.86,1060,1600,yaw=.5,look=(.6,1.),mth='flat',brow=-.6,eyes=.9,lean=16,crouch=.2,nod=.8,hr=(230,90),pr='fist',ar=20,hold_r=lambda a,b,c_:(tube([(a,b),(a+60,b+50)],18,(110,66,50),6),shp(ell(a+110,b+92,66,66),(200,236,246),9,.1)),hl=(-130,60)); shp(sm([(X(1130,640),X(1010,1600)),(X(1180,680),X(960,1550)),(X(1320,820),X(950,1540)),(X(1400,900),X(1010,1600)),(X(1260,770),X(1030,1620))]),(110,90,74),7,.1); S.title('SIDEWALKS',t,.05,99,WH,z=X(130,130),y=X(150,360))
@shot('d3','Streetcars',-.05)
def d3c(t,d,T): S.bg('town',z=1.12); x=X(1150,640)+X(200,120)*t; cablecar(x,X(960,1480),X(1.35,1.02),T); man('emp',x-X(220,166),X(850,1396),X(.42,.42),T,yaw=.6,mth='grin',hl=(-190,-170),al=-110,hr=(130,40),pr='fist'); S.title('STREETCARS',t,.05,99,WH,z=X(130,126),y=X(130,360))
@shot('d3','Even',-.05)
def d3d(t,d,T): S.bg('town',z=1.16,x=40); ff('emp',620,300,.84,.84,1050,1590,yaw=.55,look=(.9,.1),mth='flat',brow=-.6,eyes=.75,lean=9,hl=(-120,130),hr=(150,170),pr='fist',ar=80,hold_r=cane); [ff(q,xw,xt,.84,.76,1050,1590,yaw=-.2,look=(-.5,0),mth='wobble',eyes=1.25,sweat=True,hl=(-140,240),hr=(140,240),breath=.2) for q,xw,xt in(('cop2',1130,690),('cop3',1480,910))]; S.title('EVEN THE COPS',t,.05,99,WH,z=X(120,110),x=X(1290,540),y=X(150,360))
@shot('d4',cap=False)
def d4(t,d,T): b=rel('d4','disgrace',-.1); S.bg('town',z=1.4,blur=5,x=shake(t,b,12)); ecu('emp',X(820,540),540,yaw=.15,look=(.2,.8) if t<b else (0,0),talk=tp(),mth='flat',brow=-.9,eyes=.8,hr=(200,130) if t<b else (235,-190),pr='point',ar=60 if t<b else -80,hl=(-120,120)); say('This sidewalk...' if t<b else 'is a DISGRACE.',X(1500,540),X(500,390),t,0 if t<b else b,z=X(84,104) if t<b else X(94,110),tail=X((-190,90),(0,30)))
@shot('d5')
def d5(t,d,T): b=rel('d5',"It's"); S.bg('rayb',z=1.1); k=X(1.2,1.0); x,y=X(960,540),X(960,1480); Q=(250,226,170); [shp(rr(x+q*k-90*k,y-h*k,180*k,h*k,6),Q,9,.08) or shp(poly((x+q*k-110*k,y-h*k),(x+q*k,y-(h+170)*k),(x+q*k+110*k,y-h*k)),(214,90,90),9,.1) or shp(rr(x+q*k-30*k,y-(h-60)*k,60*k,90*k,28),(120,170,210),7,0) for q,h in((-330,430),(330,430),(0,560))]; shp(rr(x-440*k,y-220*k,880*k,220*k,6),Q,9,.06); shp(sm([(x-90*k,y),(x-90*k,y-130*k),(x,y-190*k),(x+90*k,y-130*k),(x+90*k,y)]),(150,90,70),8,.1); [shp(rr(x+(-420+i*110)*k,y-256*k,60*k,46*k,4),Q,8,.06) for i in range(8)]; S.title('THE PALACE',t,.2,99,YEL,z=X(150,140))
@shot('d5',"It's",-.05)
def d5b(t,d,T):
    b=rel('d5','Fifty',-.05); S.bg('palace',z=1.04); bx=X(640,330); y=X(960,1500); shp(rr(bx-X(80,190),y-90,X(520,560),90,10),(120,80,66),9,.08); shp(rr(bx-X(70,180),y-150,X(500,540),76,24),(120,150,200),8,.1); shp(rr(bx-X(56,170),y-196,130,70,24),(250,246,236),7,.1); man('emp',X(1090,740),X(1010,1580),X(.70,.80),T,yaw=-.1,look=(0,0) if t>b else (.6*math.sin(T*2.4),-.3),mth='flat',eyes=.95,hl=(X(-240,-230),-30),hr=(X(240,230),-30),pl='flat',pr='flat',al=180,ar=0); S.title('9 FEET BY 6',t,.3,b,WH,z=X(120,140),x=X(960,540),y=X(130,360)); S.title('50¢ A NIGHT',t,b,99,GRN,z=X(120,140),x=X(960,540),y=X(130,360))
@shot('d6')
def d6(t,d,T): b=rel('d6','prints',-.1); S.bg('news',z=1.16,x=60); ff('emp',430,250,.84,.80,1050,1590,yaw=.55,look=(.8,.2),mth='grin' if t>b else 'sad',eyes=1.1,hr=(230,60+50*math.sin(T*8)) if t>b else (130,220),pr='fist',ar=10,hl=(-120,130)); t>b and [money(X(1420,760)-X(560,330)*u-X(0,0),X(820,1240)-X(420,440)*math.sin(u*2.6),X(.62,.56),-20+u*70+i*9) for i in range(5) for u in[((t-b)*.7+i*.2)%1]]; S.title('OUT OF CASH?',t,.2,b,WH,z=X(130,120)); S.title('PRINT MORE',t,b,99,GRN,z=X(140,130))
@shot('d6','With',-.03)
def d6b(t,d,T): S.bg('rayg',z=1.1); money(X(960,540),X(600,960),X(2.2,2.0)*(1+.02*t)*max(.05,back(t/.3)),-4+2*math.sin(T*2)); S.title('HIS OWN MONEY',t,.3,99,YEL,z=X(140,116),y=X(180,380)); pigeon(X(1640,880),X(1020,1390),X(1.2,1.2),T,(-.7,-.7),flip=True)
@shot('d6','people',-.3)
def d6c(t,d,T):
    b=rel('d6','take',-.1); S.bg('shop',z=1.06); man('bkr',X(1290,770),X(1200,1800),X(.88,.90),T,yaw=-.35,look=(-.6,.3) if t<b+.5 else (0,0),mth='flat' if t<b else 'smile',eyes=1.1,up=.6*(t<b),legs=False,hl=(-200,60),pl='open',al=170,hr=(130,200),hold_l=(lambda a,c_,e:money(a-30,c_-10,.42,-8)) if t>b else None); y=X(860,1430); shp(rr(-20,y,G.W+40,60,6),(214,150,74),9,.06); shp(rr(-20,y+58,G.W+40,G.H,0),(150,84,64),9,0); [shp(ell(X(980,560)+a,y+6,X(110,100),22),(250,248,240),7,.08) or shp(sm([(X(980,560)+a-60,y-4),(X(980,560)+a-30,y-56),(X(980,560)+a+40,y-50),(X(980,560)+a+66,y-4)]),(226,150,80),7,.14) for a in(0,)]; ff('emp',560,260,.86,.82,1090,1690,sh=False,yaw=.5,look=(.8,0),mth='smile',brow=-.3,hr=(220,-10) if t<b else (120,110),pr='open',ar=-10,hl=(-120,120),hold_r=(lambda a,c_,e:money(a+40,c_-10,.42,6)) if t<b else None); S.title('IT WORKS',t,b,99,GRN,z=X(150,140),y=X(150,340)); say('Keep the change.',X(560,470),X(240,470),t,b+.35,z=X(72,72),tail=X((0,20),(-100,60))) if False else None
@shot('d7')
def d7(t,d,T): b=rel('d7j',None,-.05); S.bg('town',z=1.16); ff('cens',1280,770,.86,.84,1050,1580,yaw=-.45,look=(-.7,0) if t<b else (-.2,.8),mth='flat',eyes=1.,hl=(-40,60),pl='open',al=0,hr=(50+16*math.sin(T*16),20),pr='fist',ar=120,held=lambda a,c_:shp(rr(a[0]-50,a[1]-70,150,100,6),(150,60,70),7,.08)); ff('emp',640,290,.84,.82,1050,1590,yaw=.45,look=(.8,0),mth='smile',brow=-.3,hl=(-120,120),hr=(150,170),pr='fist',ar=80,hold_r=cane); S.title('1870 CENSUS',t,.2,99,WH,z=X(130,120),y=X(140,350))
@shot('d7j',None,-.05)
def d7b(t,d,T):
    b=rel('d7j','emperor',-.12); S.bg('rayo',z=1.12,x=shake(t,b)); x,y=X(960,540),X(590,960); c=X(1.35,.98)
    with at(x,y,c,-2): G.c.drawRect(R(-440,-250,920,540),P((40,20,40),70)); shp(rr(-460,-270,920,540,8),PAP,9,.04); text('CENSUS OF 1870',0,-180,72,IN,'serif'); [line([(-420,q),(420,q)],5,(150,120,110)) for q in(-140,20,190)]; text('NAME',-300,-60,54,(150,110,100),'head'); text('JOB',-300,110,54,(150,110,100),'head'); t>.35 and text('Joshua Norton',130,-54,84,(40,60,150),'serif'); t>b and big('EMPEROR',130,130,130,(255,214,60),None,-3,back((t-b)/.2))
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): b=rel('e1','one',-.05); S.bg('town',z=1.12); u=eo((t-b)/.6); ff('emp',560,300,.84,.82,1050,1590,yaw=.4,walk=None,look=(.4,-.4),mth='smile',hl=(-120,120),hr=(150,170),pr='fist',ar=80,hold_r=cane); t>b and ff('barb',lerp(2150,1300,u),lerp(1300,790,u),.88,.86,1050,1590,yaw=-.55,walk=T*2.2 if u<.97 else None,look=(-.8,0),mth='teeth',brow=-.9,hl=(-120,110),hr=(120,110),pl='fist',pr='fist'); S.title('1867',t,.15,b,WH,z=X(180,170),y=X(160,350)); S.title('THE NEW GUY',t,b+.4,99,RED,z=X(130,120),y=X(140,350)) if False else S.title('MISSED THE MEMO',t,rel('e1','misses',-.1),99,RED,z=X(130,106),y=X(130,350))
@shot('e2',cap=False)
def e2(t,d,T): S.bg('town',z=1.42,blur=5,x=shake(t,.12,20)); cu('barb',X(1130,680),680,110,240,s=.94,yaw=-.2,look=(-.3,0),talk=tp(),mth='big',brow=-1,eyes=1.25,hl=(-320,-40),pl='point',al=184,hr=(140,110),pr='fist'); say(X("You're under|ARREST!","You're under|ARREST!"),X(430,540),X(400,420),t,0,z=X(104,120),tail=X((190,60),(0,40)),col=YEL)
@shot('e2','arrest',.45,cap=False)
def e2b(t,d,T): S.bg('town',z=1.4,x=-40,blur=5); ecu('emp',960,540,yaw=.1,look=(.5,.1),mth='flat',eyes=1.45,up=1.,blink=False,breath=.2,hl=(-50,70),hr=(120,120),al=-50); say('Moi?',X(1520,850),X(500,480),t,.12,z=X(120,110),tail=X((-190,60),(-90,60)))
@shot('e3')
def e3(t,d,T): S.bg('jail',z=1.1); x=X(960,540); ff('emp',960,540,.86,.86,1050,1590,yaw=0,look=(0,-.2),mth='sad',brow=.8,eyes=1.05,hl=(-150,-20),hr=(150,-20),pl='fist',pr='fist',al=-90,ar=-90); [tube([(q,-20),(q,G.H+20)],X(26,26),(90,94,116),9) for q in np.arange(X(60,50),G.W,X(200,190))]; tube([(-20,X(200,520)),(G.W+20,X(200,520))],30,(90,94,116),9); S.title('LOCKED UP',t,.3,99,WH,z=X(150,150),x=X(420,540),y=X(420,400)) if G.W<G.H else stick('LOCKED UP',390,540,-4,pop(t,.3),z=110); pigeon(X(1560,860),X(1010,1590),X(1.1,1.),T,(-.7,-.6),'smile',flip=True,eyes=1.15)
@shot('e3','And',-.03)
def e3b(t,d,T): b=rel('e3','furious',-.1); S.bg('town',z=1.1,x=shake(t,b,14)); [ff(q,xw,xt,.80,.72,1050+i%2*24,1560+i%2*50,yaw=(.4,.15,-.15,-.4)[i],look=(.3*(1.5-i),0),mth='big' if (T*2+i*.3)%1<.6 else 'teeth',brow=-1,eyes=1.1,hl=(-180,-170+50*math.sin(T*11+i)),hr=(180,-170-50*math.sin(T*11+i)),pl='fist',pr='fist',al=-100,ar=-80) for i,(q,xw,xt) in enumerate((('miner',270,120),('mrs2',730,410),('bkr',1190,700),('mrs',1640,960)))]; S.title('FURIOUS',t,b,99,RED,z=X(170,170),y=X(150,360)); say('Free the Emperor!',X(700,520),X(330,500),t,.1,b,z=X(80,80),tail=X((40,60),(0,60)))
@shot('e4')
def e4(t,d,T): b=rel('e4','This',-.03); S.bg('news',z=1.2,blur=4); cu('editor',X(1360,540),540,60,130,yaw=-.15,look=(-.2,0),talk=tp(),mth='flat',brow=-.6,eyes=1.,hl=(-200,30),pl='open',al=-150,hr=(120,110),pr='fist'); paper(X(560,270) if G.W>G.H else 540,X(560,470),X(560,520) if G.W>G.H else 300,pop(t,.1),-4,'FREE OUR|EMPEROR',None,'DAILY PAPER') if G.W>G.H else S.title('FREE HIM',t,.2,99,YEL,z=150,y=430)
@shot('e4','This',-.03)
def e4b(t,d,T): b=rel('e4','robbed',-.4); g=rel('e4','How',-.05); S.bg('rayg' if t<b else 'rayb',z=1.1); man('emp',X(960,540),X(1050,1590),X(.74,.86),T,yaw=0,look=(0,0),mth='smile',eyes=1.,hl=(-220,-40),hr=(220,-40),al=-150,ar=-30); L=(('NO BLOOD',0,.5),('NO ROBBERY',1,b+.35)); [stick(q,X((430,1490)[i],540),X(560,(330,480)[i]),(-5,5)[i],pop(t,a),(150,236,130),z=X(84,92)) for q,i,a in L]
@shot('e4','How',-.05)
def e4c(t,d,T): S.bg('town',z=1.15); ff('barb',960,540,.90,.90,1050,1590,yaw=0,look=(-.8 if (T*1.4)%1<.5 else .8,0),mth='wobble',eyes=1.3,brow=.9,sweat=True,hl=(-130,230),hr=(130,230),sq=.03); [ff(q,xw,xt,.80,.70,1090,1700,sh=False,yaw=f,look=(f,0),mth='flat',brow=-1,eyes=.8,hl=(-60,90),hr=(60,90),pl='fist',pr='fist') for q,xw,xt,f in(('mrs',400,130,.6),('miner',1530,950,-.6))]; S.title('GOOD POINT',t,.35,99,YEL,z=X(140,130),y=X(150,360))
@shot('e5',cap=False)
def e5(t,d,T): b=rel('e5','We',-.05); S.bg('jail',z=1.3,blur=4); cu('chief',X(1080,540),540,100,220,s=.94,yaw=-.1,look=(-.2,.1),talk=tp(),mth='flat',brow=.9,eyes=1.15,hl=(-60,40),hr=(60,40),pl='open',pr='open',al=-50,ar=-130,nod=.5*(t>b),hat=True,sweat=True); say('Your Majesty.' if t<b else 'We are so,|so sorry.',X(420,540),X(430,400),t,0 if t<b else b,z=X(94,112),tail=X((200,60),(0,40)))
@shot('e6')
def e6(t,d,T): b=rel('e6','And',-.03); S.bg('town',z=1.1); ff('chief',1330,790,.86,.80,1050,1590,yaw=-.4,look=(-.7,0),mth='sad',brow=.8,lean=-10,nod=.6,hl=(-70,70),hr=(70,70)); ff('emp',600,300,.84,.82,1050,1590,yaw=.4,look=(.7,.1),mth='smirk',brow=-.2,eyes=.8,hl=(-120,120),hr=(150,170),pr='fist',ar=80,hold_r=cane); S.title('CHIEF OF POLICE',t,.2,99,YEL,z=X(130,110),y=X(130,350))
@shot('e6','He',-.05)
def e6b(t,d,T): b=rel('e6','imperial',-.1); S.bg('town',z=1.14,x=-40); ff('barb',1340,800,.86,.80,1050,1590,yaw=-.4,look=(-.8,0),mth='sad' if t<b else 'smile',brow=.9,eyes=1.15,hl=(-70,70),hr=(70,70)); ff('emp',560,280,.84,.82,1050,1590,yaw=.5,look=(.8,0),mth='smile',hr=(250,-40),pr='open',ar=-10,hl=(-120,120)); order(X(960,560),X(480,620),X(.86,.62)*pop(t,.25),4,'YOU ARE|FORGIVEN',0,False,74); S.title('IMPERIAL PARDON',t,b,99,GRN,z=X(130,106),y=X(120,340))
@shot('e7')
def e7(t,d,T): b=rel('e7','police',-.25); S.bg('town',z=1.1,x=-50+30*t); u=t/d; [ff(q,xw,xt,.78,.72,1020,1500,yaw=-.1,look=(-.4+.8*u,0),mth='flat' if t<b else 'smile',eyes=1.05,**(SAL if t>b+.1*i else dict(hr=(130,235))),hl=(-130,235)) for i,(q,xw,xt) in enumerate((('chief',820,330),('cop2',1240,640),('cop3',1600,920)))]; ff('emp',lerp(150,760,u) if False else lerp(120,430,u),lerp(60,260,u),.86,.80,1080,1690,yaw=.6,walk=T*1.4,look=(.6,-.1),mth='smirk',eyes=.85,hr=(170,170),pr='fist',ar=80,hold_r=cane,hl=(-60,120)); S.title('SALUTE!',t,b,99,YEL,z=X(150,150),y=X(140,350))
@shot('e7','salute',.3,cap=False)
def e7b(t,d,T): S.bg('town',z=1.34,blur=4); pigeon(X(960,540),X(960,1450),X(3.4,3.0),T,(.4,0),'smile',salute=True,hat='emp')
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T): S.bg('rayp',z=1.1); e=back(t/.35); b=rel('f1','bridge',-.12); order(X(960,540),X(560,960),X(1.5,1.7)*max(.05,e),-2+2*math.sin(T*2),'BUILD A|BRIDGE' if t>b else '?',0,False,74 if t>b else 230); S.title('THE BIG ONE',t,rel('f1','comes'),b,WH,z=X(150,140),y=X(170,340)) if G.H>G.W else stick('1872',330,400,-6,pop(t,.4),z=130)
@shot('f1','From',-.03)
def f1b(t,d,T):
    W_=[rel('f1',w,-.1) for w in('Oakland','island','San')]; S.bg('mapb',z=1.04); O,I,F_=MB['oak'](),MB['isl'](),MB['sf'](); u=eio((t-W_[0])/max(.2,W_[1]-W_[0])); v=eio((t-W_[1])/max(.2,W_[2]-W_[1]))
    L=[O,(lerp(O[0],I[0],u),lerp(O[1],I[1],u))]+([(lerp(I[0],F_[0],v),lerp(I[1],F_[1],v))] if v>0 else []); [line([L[i],L[i+1]],w_,c_) for i in range(len(L)-1) for w_,c_ in((34,IN),(20,(255,120,90)))]; [G.c.drawCircle(*p,24,P(IN)) or G.c.drawCircle(*p,15,P(WH)) for p,a in((O,W_[0]),(I,W_[1]),(F_,W_[2])) if t>a]
    t>W_[0] and lab('Oakland',X(1580,560),X(590,600),X(92,92)); t>W_[1] and lab('little island',X(980,740),X(400,1030),X(62,56)); t>W_[2] and lab('San Francisco',X(310,255),X(580,1290),X(84,58))
@shot('f1','Right',-.03)
def f1c(t,d,T): S.bg('wharf',z=1.08); y=X(1130,1680); man('emp',X(380,330),y+X(250,140),X(1.0,1.0),T,yaw=.6,look=(.9,-.3),mth='grin',brow=-.3,eyes=1.1,hr=(300,-120),pr='point',ar=-14,hl=(-120,120)); u=.5+.5*math.sin(T*5); c=G.c; q=X(640,560); [line([(q+i*X(90,58),X(520,900)-X(120,130)*math.sin(i/13*math.pi)),(q+i*X(90,58)+X(46,30),X(520,900)-X(120,130)*math.sin((i+.5)/13*math.pi))],16,WH,a=170+80*u) for i in range(int(min(13,t*16)))]; S.title('ACROSS THE BAY',t,.1,99,YEL,z=X(140,112),x=X(1150,540),y=X(190,370))
@shot('f2')
def f2(t,d,T):
    S.bg('bay',z=1.18-.1*t/d,y=30); x=X(960,540)+X(60,40)*math.sin(T*.6); y=X(850,1330)+8*math.sin(T*1.7)
    with at(x,y,X(1.0,.95),4*math.sin(T*1.7)): man('emp',-40,90,.52,T,yaw=.4,look=(.7,0),mth='flat',eyes=1.25,up=.5,legs=False,hl=(-130,140),hr=(240,10),pr='fist',ar=0,hold_r=lambda a,q,c_:[line([(a-20,q),(a+430,q-20)],w,c) for w,c in((30,IN),(18,(255,226,120)))]); pigeon(150,-26,.62,T,(.6,-.3)); shp(sm([(-270,-60),(-230,-30),(190,-28),(290,-70),(220,56),(-190,60)]),(176,104,66),9,.16); line([(-250,-30),(262,-34)],9,(255,214,110)); line([(-310+i*48,62+6*math.sin(T*4+i)) for i in range(13)],11,(236,250,252))
    S.title('MILES OF WATER',t,.25,99,WH,z=X(140,118),y=X(170,370))
@shot('f3')
def f3(t,d,T): gag(t,rel('f3','Ignored',.12),'BUILD A|BRIDGE','rayp',74)
@shot('f3','So',-.03)
def f3b(t,d,T): b=rel('f3','Under',-.05); S.bg('tube' if t>=b else 'palace',z=1.06 if t>=b else 1.3,blur=0 if t>=b else 4); t<b and ecu('emp',X(820,540),540,yaw=.1,look=(.3,.5),mth='smirk',brow=-.7,eyes=.8,hl=(-190,200),hr=(120+30*math.sin(T*16),130),pr='fist',ar=60,hold_r=lambda a,q,c_:quill(a,q+30,20,.8)); S.title('FINE. A TUNNEL.',t,.15,b,YEL,z=X(110,120),x=X(1480,540),y=X(420,380),mw=X(700,900)); t>=b and (S.title('UNDER THE BAY',t,b,99,WH,z=X(150,120),y=X(330,560)),man('emp',X(500,250)+X(150,90)*(t-b),G.H/2+(G.H*X(.60,.56)+X(286,346)-G.H/2)*1.06,X(.165,.185),T,yaw=.6,walk=T*1.8,mth='grin'),pigeon(X(420,170)+X(150,90)*(t-b),G.H/2+(G.H*X(.60,.56)+X(286,346)-G.H/2)*1.06,X(.24,.27),T,walk=True))
@shot('f4')
def f4(t,d,T): gag(t,rel('f4','Ignored',.10),'DIG A|TUNNEL','rayg',74)
@shot('f4','So',-.03)
def f4b(t,d,T): b=rel('f4','mad',-.15); S.bg('rayr',z=1.1+.1*t/d,x=shake(t,b,26)); ecu('emp',960,540,yaw=0,look=(0,0),mth='teeth',brow=-1,eyes=.7 if t<b else 1.2,shiver=5 if t>b else 0,hl=(-110,90),hr=(110,90),pl='fist',pr='fist',); [G.c.drawCircle(X(960,540)+q*(X(270,290)+90*u),X(500,960)-80*u,(26+50*u),P((255,250,246),230*(1-u))) for q in(-1,1) for o in(0,.5) for u in[(T*1.6+o)%1] if t>b]
@shot('f5',cap=True)
def f5(t,d,T): b=rel('f5','arrest',-.1); S.bg('town',z=1.12,x=shake(t,b,20)); ff('emp',600,300,.88,.86,1050,1590,yaw=.45,look=(.7,0),talk=tp(),mth='big',brow=-1,eyes=1.2,hr=(300,-80) if t>b else (190,-190),pr='point' if t>b else 'fist',ar=-10 if t>b else -80,hl=(-150,60),pl='fist',lean=6); ff('club1',1240,690,.80,.70,1050,1570,yaw=-.35,look=(-.6,0),mth='flat',eyes=.8,hl=(-70,90),hr=(70,90)); ff('cong2',1580,930,.80,.70,1050,1610,yaw=-.45,look=(-.6,0),mth='flat',eyes=.7,hl=(-120,230),hr=(-20,-60),pr='fist',ar=-160); S.title("BUILD IT!",t,.0,b,YEL,z=X(130,140),y=X(140,340),x=X(1300,540)); S.title('OR JAIL!',t,b,99,RED,z=X(140,140),y=X(140,340),x=X(1300,540))
@shot('f6')
def f6(t,d,T): gag(t,.95,'BUILD IT|OR ELSE!','rayo',74)
# ------------------------------------------------------------ G  (quiet)
@shot('g1',grade='night')
def g1(t,d,T): S.bg('nite',z=1.10,**drift(t,d,24)); lamp(X(1500,880),X(960,1500),X(1.2,1.2)); u=eo(t/d); ff('empg',lerp(420,1010,t/d),lerp(200,520,t/d),.82,.82,1050,1590,yaw=.6,walk=T*1.0,look=(.4,.1),mth='flat',eyes=.8,hr=(170,170),pr='fist',ar=80,hold_r=cane,hl=(-60,120),lean=5); S.over.insert(0,lambda:rain_(T,90)); S.title('JANUARY 8, 1880',t,.2,2.6,WH,z=X(110,74),y=X(150,360))
@shot('g1','falls',-.15,grade='night')
def g1b(t,d,T):
    """only the hat and the cane on the wet street, under the lamp"""
    S.bg('nite',z=1.2+.04*t/d); lamp(X(1400,840),X(960,1500),X(1.35,1.35)); x,y=X(800,430),X(960,1540); G.c.drawOval(R(x-300,y-20,640,70),P((30,30,70),120)); tube([(x-300,y+30),(x+70,y+14)],17,(110,66,50),7); shp(ell(x-310,y+30,26,22),GOLD,6,.16)
    with at(x+170,y-6,X(1.0,1.05),14): feather(-60,-70,.9,-30,T*.5); shp(rr(-112,-186,224,180,20),(120,92,74),8,.14); shp(rr(-114,-56,228,46,6),GOLD,6.5,.1); shp(sm([(-190,-26),(0,2),(190,-26),(150,20),(0,30),(-150,20)]),(120,92,74),8,.14)
    S.over.insert(0,lambda:rain_(T,90))
@shot('g2',grade='sad')
def g2(t,d,T): b=rel('g2',"That's",-.05); S.bg('palace',z=1.2,blur=2); y=X(800,1290); shp(rr(X(260,60),y,X(1400,960),X(60,60),8),(150,100,80),9,.08); shp(rr(X(300,100),y+56,X(1320,880),900,0),(120,80,70),9,.03); coins(X(900,480),y-8,X(1.5,1.3),5); money(X(1330,790),y-X(90,70),X(.60,.52),-8); hatstand_(X(560,300),y+6,X(1.0,.86),T*.5); S.title('ABOUT $5',t,.6,99,WH,z=X(150,140),x=X(1150,540),y=X(330,520))
def hatstand_(x,y,k,t):
    with at(x,y,k): feather(-70,-90,.9,-20,t); shp(rr(-112,-196,224,190,20),(120,92,74),8,.14); shp(rr(-114,-56,228,48,6),GOLD,6.5,.1); shp(sm([(-190,-28),(0,0),(190,-28),(150,20),(0,30),(-150,20)]),(120,92,74),8,.14); [shp(ell(-60+20*math.cos(a),-34+20*math.sin(a),15,15),(226,60,70),5,.1) for a in np.arange(0,6.2,1.047)]; shp(ell(-60,-34,13,13),GOLD,5,.1)
@shot('g3',grade='sad')
def g3(t,d,T): S.bg('fare',z=1.10); ff('club1',620,300,.86,.80,1050,1590,yaw=.3,look=(.5,.2),mth='sad',brow=.7,eyes=.95,hl=(-60,60),hr=(60,60)); ff('club2',1280,780,.86,.80,1050,1590,yaw=-.3,look=(-.5,.2),mth='sad',brow=.7,eyes=.95,hl=(-60,60),hr=(60,60))
@shot('g3','say',-.1,grade='sad',cap=False)
def g3b(t,d,T): S.bg('fare',z=1.34,blur=5); cu('club2',X(960,540),540,90,190,s=.94,yaw=0,look=(0,0),mth='flat',brow=-.2,eyes=1.,hl=(-110,110),hr=(110,110)); say('No.|Not for him.',X(1540,540),X(430,390),t,.25,z=X(96,120),tail=X((-190,60),(0,40)))
@shot('g3','buy',-.35,grade='sad')
def g3c(t,d,T): farew(t,d,T,1.16)
def farew(t,d,T,z=1.1):
    S.bg('fare',z=z); x,y=X(960,540),X(960,1500); W_=(150,66,60); shp(rr(x-X(480,420),y-X(130,130),X(960,840),X(150,150),12),(84,60,80),9,.08); shp(rr(x-X(440,390),y-X(300,300),X(880,780),X(180,180),24),W_,9,.12); line([(x-X(410,360),y-X(210,210)),(x+X(410,360),y-X(210,210))],8,GOLD); [shp(ell(x+q*X(250,220),y-X(180,180),34,12),GOLD,6,.1) for q in(-1,1)]; [rose(x-X(350,310)+i*X(64,62),y-X(312,312)-(i%2)*16,1.4,((226,70,90),(255,240,230),(250,190,90))[i%3]) for i in range(X(12,11)) if abs(x-X(350,310)+i*X(64,62)-x)>150]; hatstand_(x,y-X(300,300),X(.80,.84),T*.6); [candle(x+q*X(620,470),y+20,X(1.5,1.25),T,q) for q in(-1,1)]
@shot('g4',grade='sad')
def g4(t,d,T):
    S.bg('nite',z=1.08,x=-20+30*t/d) if False else S.bg('town',z=1.08,x=-20+30*t/d); Q=('mrs','club1','miner','mrs2','kid2','bkr','cop2','club2','cens','cop3'); 
    for r_ in range(3): [man(Q[(i*3+r_*4)%10],X(90,60)+i*X(250,190)+(r_%2)*X(120,90),X(790,1330)+r_*X(130,150),X(.44,.44)+r_*.06,T,yaw=.5,look=(.6,.2),mth='sad',eyes=.95,brow=1.,seed=i+r_*3,hl=(-60,90),hr=(60,90)) for i in range(X(8,6))]
    S.title('10,000 PEOPLE',t,.4,99,WH,z=X(130,120),y=X(150,360))
@shot('g4','goodbye',.35,grade='sad',cap=False)
def g4b(t,d,T): farew(t,d,T,1.08); pigeon(X(1330,850),X(975,1530),X(1.05,1.0),T,(-.6,-.3),'smile',flip=True,salute=t>.35,eyes=.85)
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T): b=rel('h1','bridge',-.12); S.bg('rayb',z=1.1); order(X(960,540),X(560,960),X(1.42,1.62)*max(.05,back(t/.3)),-3+2*math.sin(T*2),'BUILD A|BRIDGE',1.,False,74); pigeon(X(1560,890),X(960,1770),X(1.5,1.2),T,(-.8,-.6),flip=True,eyes=1.15)
@shot('h2')
def h2(t,d,T): b=rel('h2','The',-.1); S.bg('br36',z=1.10-.04*t/d); u=eio((t-.3)/1.7); susp(X(230,60),X(1700,1000),X(640,1170),X(300,400),2,X(1.15,.95),t=T,cars=t>1.9,build=.05+.95*u); S.title('NOV. 12, 1936',t,.1,b,WH,z=X(130,118),y=X(170,350)); S.title('THE BAY BRIDGE',t,b,99,YEL,z=X(140,120),y=X(170,350))
@shot('h2','Oakland',-.05)
def h2b(t,d,T):
    W_=[rel('h2',w,-.1) for w in('Oakland','island','San')]; S.bg('mapb',z=1.04); O,I,F_=MB['oak'](),MB['isl'](),MB['sf'](); 
    if G.W>G.H: susp(F_[0]-20,I[0],F_[1]-20,120,2,.62,t=T,cars=True); susp(I[0],O[0]+20,I[1]+20,90,3,.5,t=T,cars=True)
    else: [ (line([O,I,F_],w_,c_)) for w_,c_ in((60,IN),(44,(150,166,190)),(5,(255,240,160)))]; [car36(lerp(*q,v),lerp(*p,v)+10,.17,T,c_) for i,c_ in enumerate(((214,70,64),(240,190,80),(70,150,120),(250,246,236))) for v0 in[(T*.16+i*.25)%1] for q,p,v in[((O[0],I[0]),(O[1],I[1]),v0*2) if v0<.5 else ((I[0],F_[0]),(I[1],F_[1]),v0*2-1)]]
    [G.c.drawCircle(*p,24,P(IN)) or G.c.drawCircle(*p,15,P(YEL)) for p in(O,I,F_)]; t>W_[0] and lab('Oakland',X(1580,560),X(590,600),X(92,92)); t>W_[1] and lab('little island',X(980,740),X(740,1030) if False else X(700,1030),X(62,56)); t>W_[2] and lab('San Francisco',X(310,255),X(580,1290),X(84,58))
@shot('h2j',None,-.12)
def h2c(t,d,T): b=rel('h2j','ordered',-.1); gag(t,b,'BUILD A|BRIDGE','rayg',74,True); t>b and S.over.insert(0,lambda:confetti(T,80))
@shot('h3')
def h3(t,d,T): b=rel('h3','trains',-.15); S.bg('tube',z=1.05); y=G.H/2+(G.H*X(.60,.56)+X(286,346)-G.H/2)*1.05; metro(lerp(X(-100,-100),X(1700,1500),cl((t-b*.4)/(d-b*.4))),y,X(1.02,1.10),T); S.title('1974',t,.2,b,WH,z=X(190,180),y=X(330,540)); S.title('THE TUNNEL, TOO',t,b,99,YEL,z=X(140,112),y=X(330,540))
@shot('h3','Under',-.05)
def h3b(t,d,T): gag(t,.42,'DIG A|TUNNEL','rayb',74,True); t>.42 and S.over.insert(0,lambda:confetti(T,80))
@shot('h4')
def h4(t,d,T):
    b=rel('h4','He',-.05); g=rel('h4','sixty-four',-.12); w=rel('h4','Twice',-.1); S.bg('road36',z=1.06); k=.0 if t<b else 1.
    ff('dad36',X(420,190),190,.74,.62,1030,1540,yaw=.3,mth='grin',look=(.4,0),**WAVE(T)); ff('mom36',X(1500,890),890,.74,.62,1030,1540,yaw=-.3,mth='grin',look=(-.4,0),**WAVE(T,2)); ff('emp',960,540,.86,.84,1060,1610,yaw=0,look=(0,0) if t<g+.4 else (.5,.6),mth='smirk' if t<b else 'smile',brow=-.4*(t<b),up=.5*(t>b),eyes=.85 if t<b else 1.1,hl=(-200,90),pl='fist',al=30,elb=-1,hr=(200,90) if t<b else (150,-20),pr='fist',ar=150 if t<b else -40,hold_r=None if t<b else lambda a,c_,e:clock(a+40,c_-50,62,1.2,3.))
    for i,a in enumerate((rel('h4','right',-.05),w)): u=back((t-a)/.2) if t>a else 0; u>0 and t<b and stick('BRIDGE: YES' if i==0 else 'TUNNEL: YES',X((430,1490)[i],540),X(300,(330,490)[i]),(-4,4)[i],u,(150,236,130),z=X(76,74))
    S.title('64 YEARS EARLY',t,g,99,YEL,z=X(140,122),x=X(1440,540),y=X(250,400),mw=X(820,920))
@shot('h5')
def h5(t,d,T): b=rel('h5',"They're",-.05); S.bg('cong' if t>=b else 'rayb',z=1.08); t<b and capitol(X(960,540),X(1010,1500),X(1.25,1.10)); t>=b and [ff(q,xw,xt,.84,.78,1060,1600+i%2*30,yaw=(.2,0,-.2)[i],look=(0,0),mth=('smile','smirk','grin')[i],eyes=1.,**(WAVE(T,i) if i==1 else dict(hl=(-60,80),hr=(60,80)))) for i,(q,xw,xt) in enumerate((('cong1',470,210),('cong2',960,560),('cong3',1450,880)))]; S.title('CONGRESS?',t,.05,b,WH,z=X(150,150),y=X(150,340)); S.title('STILL THERE',t,b,99,YEL,z=X(130,126),y=X(120,320))
@shot('h6',cap=False)
def h6(t,d,T): b=rel('h6','out',-.05); S.bg('rayr',z=1.12,x=shake(t,b,30),y=shake(t,b,16)); ecu('emp',X(800,430),430,s=1.+.05*eo((t-b)/.2)*(t>b),yaw=.1,look=(.1,0),talk=tp(),mth='big' if t>b and t<b+.7 else 'teeth',brow=-1,eyes=.8 if t<b else 1.25,hr=(330,-60) if t>b else (120,110),pr='point' if t>b else 'fist',ar=-6,hl=(-120,120)); say('I said...' if t<b else 'OUT!',X(1510,540),X(470,390),t,0 if t<b else b,z=X(110,120) if t<b else X(240,210),tail=X((-190,70),(0,20)),col=WH if t<b else YEL); t>b+.75 and pigeon(X(1640,880),X(1040,1800)+X(400,500)*(1-min(1.08,spring(t-b-.75,1.8,5))),X(1.7,1.35),T,(-.8,-.2),'mad',flip=True,hat='emp')
# ------------------------------------------------------------ reel hooks
@shot('m3')
def m3(t,d,T): b=rel('m3','Emperor',-.15); S.bg('town',z=1.14); k=1+.18*math.exp(-6*max(0,t-b))*(t>b); ff('emp',960,540,.86*k,.86*k,1050,1590,yaw=.0,look=(0,0),mth='smile' if t<b else 'grin',eyes=1. if t<b else 1.15,hl=(-200,90),hr=(200,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); pigeon(X(1420,850),X(1020,1600),X(1.2,1.0),T,(-.6,-.3),flip=True,salute=t>b); S.title('NORTON',t,.2,b,WH,z=X(150,160),x=X(400,540),y=X(330,370)); S.title('EMPEROR?!',t,b,99,YEL,z=X(150,160),x=X(400,540),y=X(330,370),mw=X(640,920))
@shot('m1')
def m1(t,d,T): b=rel('m1',"He's",-.05); g=rel('m1','And',-.05); S.bg('town',z=1.36,blur=5); ecu('emp',X(820,430),430,yaw=.1,look=(.1,0),mth='grin' if t<b else 'wobble' if t<g else 'smirk',brow=-.6 if t<b else .5 if t<g else -.4,eyes=1.05 if t<b else 1.3 if t<g else .85,hr=(320,-60) if t<b else (120,120),pr='point' if t<b else 'open',ar=-8 if t<b else None,hl=(-120,120)); S.title('HE FIRED CONGRESS',t,-.3,b,YEL,z=X(120,104),x=X(1480,540),y=X(420,360),mw=X(760,930)); S.title('FLAT BROKE',t,b,g,RED,z=X(130,140),x=X(1500,540),y=X(420,370)); S.title('SALUTED DAILY',t,g+.5,99,WH,z=X(130,120),x=X(1500,540),y=X(420,370),mw=X(700,920))
@shot('m2')
def m2(t,d,T): b=rel('m2','Everybody',-.05); g=rel('m2','Big',-.08); S.bg('wharf',z=1.1); man('emp',X(430,330),X(1240,1760),X(1.0,1.0),T,yaw=.55 if t<b else 0,look=(.9,-.2) if t<b else (0,0),mth='grin' if t<b else 'flat',brow=-.4,eyes=1.1 if t<b else .8,hr=(290,-120) if t<b else (120,120),pr='point' if t<b else 'fist',ar=-14 if t<b else None,hl=(-120,120)); t<b and [line([(X(640,540)+i*X(90,58),X(520,880)-X(120,130)*math.sin(i/13*math.pi)),(X(640,540)+i*X(90,58)+X(46,30),X(520,880)-X(120,130)*math.sin((i+.5)/13*math.pi))],16,WH,a=230) for i in range(int(min(13,2+t*9)))]; S.title('BUILD A BRIDGE. NOW.',t,-.3,b,YEL,z=X(130,92),x=X(1150,540),y=X(190,360)); S.title('IGNORED',t,b+.3,g,RED,z=X(170,170),x=X(1200,540),y=X(330,380)); S.title('BIG MISTAKE',t,g,99,WH,z=X(150,140),x=X(1200,540),y=X(330,380))
S.ready(); S.end=S.L['h6'][1]+1.2
REELS=dict(r1='m1 b1 b2 b3 b5 b6 c1 d1 d2 e1 e2 e3 e5 e6 e7',r2='m2 m3 d2 f1 f2 f3 f6 g1 g4 h1 h2 h2j h3 h4')
CUES=[('a1',None,.1,'horn',.2),('a1h','guy',.1,'steps',.4),('a1h','hands',0,'papr',.4),('a3','Emperor',0,'drumm',.35),('a4','completely',.2,'boing',.3),('a5','everybody',.3,'stampy',.4),('a5','comes',0,'shing',.3),('b1','great',0,'ding',.3),('b2','stops',0,'stampy',.5),('b2','shoots',0,'whoosh',.4),('b2','nine',.3,'gasp',.3),('b3',None,.3,'gull',.35),('b3','buys',0,'stampy',.4),('b3','buys',.35,'stampy',.35),('b3','Twenty-five',0,'bell',.4),('b4',None,.3,'bell',.3),('b5','another',0,'splash',.4),('b5',None,1.2,'horn',.2),('b6','three',0,'boom',.45),('b7','loses',0,'chop',.6),('b7','pretty',.1,'whoosh',.4),('b7','money',0,'papr',.4),('c1','most',0,'steps',.3),('c1','promotion',0,'cheer',.45),('c2','Eh',0,'papr',.25),('c3','print',0,'papr',.4),('c3','So',.4,'brush',.35),('c3','fire',0,'stampy',.35),('c4','Out',0,'boom',.45),('c5',None,.18,'stampy',.9),('c6','march',-.3,'steps',.45),('c7','ignored',-.02,'stampy',.9),('d1','starts',0,'ding',.2),('d2','gold',0,'shing',.3),('d2','hat',-.2,'pop',.4),('d2','feather',0,'boing',.3),('d3',None,.3,'steps',.35),('d3','Streetcars',0,'ding',.45),('d3','cops',0,'heart',.4),('d5','palace',0,'shing',.25),('d5',"It's",.1,'creak',.35),('d6','prints',0,'papr',.4),('d6','prints',.4,'papr',.4),('d6','take',0,'bell',.4),('d7j','emperor',0,'stampy',.5),('e1','one',0,'steps',.4),('e2',None,.1,'chain',.45),('e3',None,.2,'clang',.35),('e3','furious',0,'boom',.35),('e4','robbed',0,'pop',.3),('e6','imperial',0,'ding',.3),('e7','police',.1,'stampy',.35),('e7','salute',.3,'pop',.5),('f1','bridge',0,'drumm',.4),('f1','Oakland',0,'pop',.4),('f1','island',0,'pop',.4),('f1','San',0,'pop',.4),('f2',None,.2,'splash',.4),('f3','Ignored',.12,'stampy',.9),('f3','tunnel',0,'brush',.3),('f4','Ignored',.1,'stampy',.9),('f4','mad',0,'boom',.4),('f5','arrest',0,'drumm',.4),('f6',None,.95,'stampy',.9),('g2','five',0,'click',.3),('g4','people',0,'steps',.15),('h2','opens',0,'cheer',.4),('h2','opens',.2,'horn',.3),('h2j','ordered',-.1,'stampy',.7),('h2j','ordered',.1,'cheer',.45),('h3','trains',0,'engine2',.4),('h3','Under',.42,'stampy',.7),('h3','Under',.55,'cheer',.4),('h4','right',0,'ding',.35),('h4','Twice',0,'ding',.35),('h4','sixty-four',0,'boing',.25),('h5',"They're",0,'boing',.25),('h6','out',-.05,'boom',.6),('h6','out',.75,'pop',.5),('m1',None,.0,'boom',.35),('m1',"He's",0,'boing',.25),('m1','salute',0,'ding',.3),('m2',None,.0,'whoosh',.4),('m2','Everybody',.3,'stampy',.6),('m2','Big',0,'drumm',.4),('m3','Emperor',-.1,'cheer',.35)]
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('town',z=1.06); man('emp',470,1330,1.05,1.3,yaw=.15,mth='grin',brow=-.4,eyes=1.05,look=(.3,0),hr=(330,-90),pr='point',ar=-10,hl=(-120,120),legs=False); pigeon(1720,1010,1.9,1.3,(-.7,-.4),flip=True,hat='emp',salute=True); order(1180,760,.98,4,'FIRE|CONGRESS',1.,False,74); return lambda:(big('EMPEROR OF',1330,200,150,WH,None,-2,1.,1080),big('AMERICA?',1330,390,200,YEL,None,-2,1.,1080))
    def c1():
        S.bg('town',z=1.06); man('emp',540,2010,1.20,1.3,yaw=.0,mth='smirk',brow=-.4,eyes=.95,look=(0,0),hl=(-200,90),hr=(200,90),pl='fist',pr='fist',al=30,ar=150,elb=-1); return lambda:(big('HE FIRED',540,290,170,WH,None,-2,1.,960),big('ALL OF CONGRESS',540,450,150,YEL,None,-2,1.,960))
    def c2():
        S.bg('br36',z=1.06); susp(40,1040,1010,300,2,1.0); man('emp',330,2050,1.10,1.3,yaw=.4,mth='smirk',brow=-.4,eyes=1.,look=(.8,-.3),hr=(290,-130),pr='point',ar=-30,hl=(-120,120)); order(800,1420,.80,5,'BUILD A|BRIDGE',1.,False,74); return lambda:(big('THEY LAUGHED',540,400,150,WH,None,-2,1.,960) if False else big('THEY IGNORED HIM',540,400,140,WH,None,-2,1.,960),big('HE WAS RIGHT',540,560,170,YEL,None,-2,1.,960))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
