"""The spy with 27 cardboard agents: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/garbo']
from props import *; import geo
S=Show('/home/claude/ink/garbo'); at_=S.at; shot=S.shot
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
_M={}; CF=dict(A=((-4,45.0,47),(-4,46,26)),B=((1.2,50.1,11),(1.2,50.1,6.5)),C=((-25,8,130),(-25,8,110)))
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/garbo_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L=(),z=1.,c0=None,pts=(),lit=()):
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5; [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L: p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(YEL)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(60,60)/w)
    G.c=g0; c.restore(); return E
from cast import hand
def row(t,T,n,y=1040,s=.62,x0=150,x1=1770,a=0.,gap=.12,num0=1,**k):
    """a line of cardboard agents that pop up one after another"""
    for i in range(n):
        u=t-a-i*gap
        if u>0: q=back(u/.25); card_(AG[(i+num0-1)%6],lerp(x0,x1,i/max(1,n-1)),y+(i%2)*16,s*max(.05,q),num0+i,tip=1.6*math.sin(T*3+i),**k)
def desk(y=860): shp(rr(-40,y,G.W+80,58,6),(176,116,80),9,.08); G.c.drawRect(R(-40,y+54,G.W+80,G.H),P((140,88,66)))
def pen(a,b): tube([(b[0]-14,b[1]+34),(b[0]+36,b[1]-76)],13,(60,70,120),6)
TY=dict(hl=(-110,120),hr=(110,120),pl='fist',pr='fist',al=80,ar=100)
def lets(T,n,f,sd=3,a0=(.5,.8),sc=.5):
    r=rng(sd)
    for i in range(n): u=(T*f+i/n)%1; x=r.uniform(-.05,1.05)*G.W; letr(x+80*math.sin(u*6+i),lerp(-160,G.H+160,u),sc*r.uniform(.6,1.1),40*math.sin(u*5+i),((250,240,214),(206,226,244),(250,206,196))[i%3])
# ------------------------------------------------------------ A
@shot(None)
def a0(t,d,T): S.bg('rayb',z=1.1); man('juan',960,1690,1.36,T,yaw=0,look=(0,0),mth='grin' if t<2.2 else 'smirk',eyes=1.15,blink=False if t<1 else None,legs=False,hl=(-120,130),hr=(120,130)); k=.92; iron(430,610+14*math.sin(T*2.4),1.45,5*math.sin(T*2)); G.c.save(); G.c.restore(); S.title('1 SPY',t,-.3,99,YEL,z=170,x=1500,y=330); S.title('IRON CROSS',t,rel('a1','Iron',-.1),99,WH,z=104,x=430,y=960,mw=700)
@shot('a2')
def a2(t,d,T): b=rel('a2','medal',-.15); c=rel('a2','same',-.1); S.bg('rayb',z=1.1); u=back((t-b)/.3) if t>b else 0; man('juan',960,1690,1.36,T,yaw=0,look=(-.8 if t<b else .8,.1) if t<c else (0,0),mth='smile' if t<c else 'wobble',eyes=1.1 if t<c else 1.35,up=.5*(t>c),sweat=t>c,legs=False,hl=(-120,130),hr=(120,130)); iron(430,610+14*math.sin(T*2.4),1.45,5*math.sin(T*2)); t>b and mbe(1500,610+14*math.sin(T*2.4+1),1.45*u,5*math.sin(T*2+1)); S.title('GERMANY',t,.05,99,WH,z=110,x=430,y=960); S.title('ENGLAND',t,b,99,WH,z=110,x=1500,y=960); S.title('SAME GUY',t,c,99,YEL,z=150,y=160)
@shot('a3',cap=False)
def a3(t,d,T): S.bg('rayb',z=1.3); ecu('juan',840,540,dy=-60,yaw=.1,look=(.5*math.sin(T*6),0),talk=tp(),mth='teeth',brow=.9,eyes=1.3,up=.6,sweat=True,blink=False,hl=(-120,130),hr=(120,130)); say('Awkward.',1500,420,t,.05,z=130,tail=(-190,60))
@shot('a4')
def a4(t,d,T): b=rel('a4','twenty',-.2); S.bg('londo',z=1.08,**drift(t,d,20)); S.title('JUAN PUJOL',t,.35,b,YEL,z=150,y=170); ff('juan',960,540,.96,yw=1060,yaw=0,look=(0,0),mth='grin',eyes=1.05,hl=(-190,20) if t>b else None,hr=(190,20) if t>b else None); S.title('27 SECRET AGENTS',t,b,99,WH,z=130,y=150)
@shot('a4','secret',.35)
def a4b(t,d,T): b=rel('a4','made',-.15); S.bg('londo',z=1.08); row(t,T,7,1050,.66,160,1760,0,.07,num0=1,look=(0,0)); S.title('27 SECRET AGENTS',t,-.3,b,WH,z=130,y=150); S.title('ALL CARDBOARD',t,b,99,YEL,z=140,y=150)
@shot('a4','made',.35)
def a4c(t,d,T): S.bg('londo',z=1.14,x=shake(t,.5,18)); u=[min(88,420*max(0,t-.05-i*.10)**2) for i in range(7)]; [card_(AG[i%6],160+i*266,1050,.66,i+1,tip=u[i]) for i in range(6,-1,-1)]; 
@shot('a5')
def a5(t,d,T): S.bg('rayp',z=1.1); b=rel('a5','medal',-.1); iron(520,620,1.9,6*math.sin(T*2)); mbe(1400,620,1.9,6*math.sin(T*2+1)); S.over.append(lambda:big('?',960,760,420*(.92+.08*math.sin(T*4)),YEL,None,5*math.sin(T*3))); S.title('0 REAL SPIES',t,rel('a5','zero',-.1),b,WH,z=140,y=160); S.title('2 MEDALS',t,b,99,YEL,z=150,y=160)
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): b=rel('b1','chicken',-.15); S.bg('gfarm',z=1.06,**drift(t,d,30)); ff('juanf',800,540,.92,yw=1050,yaw=.2,look=(.4,.5),mth='smile',hr=(180,40),pr='open',ar=20,elb=-1); [hen(1060+i*190,1040+20*(i%2),.86-.1*(i%2),T+i*.7,i%2==1,seed=i) for i in range(4)]; hen(300,1050,.8,T+2); S.title('NOT A SPY',t,.5,b,WH,z=150,y=160); S.title('CHICKEN FARMER',t,b,99,YEL,z=140,y=160)
@shot('b1','near',-.05)
def b1b(t,d,T): S.bg('gfarm',z=1.4,x=-120,y=60,blur=5); k=2.5; x=960; hen(x,1150,k,T); S.title('BARCELONA',t,.15,99,WH,z=130,y=160)
@shot('b2')
def b2(t,d,T): b=rel('b2','goes',-.15); S.bg('gfarm',z=1.34,x=60,blur=5); ecu('juanf',960,540,yaw=.1,look=(.2,-.2),mth='teeth',brow=-.9,eyes=.9,hl=(-120,110),hr=(170,40),pl='fist',pr='fist',ar=-80,elb=-1); hen(1540,1080,1.2,T,True)
@shot('b2','goes',-.1)
def b2b(t,d,T): u=eo(t/1.); S.bg('brit',z=1.04); man('brit',960,900,.72,T,yaw=-.1,look=(-.5,.1),mth='flat',eyes=.8,legs=False); yy=703; shp(rr(330,yy,1260,46,8),(150,92,66),9,.08); G.c.drawRect(R(372,yy+46,1176,216),P((130,78,58))); man('juan',lerp(-100,470,u),1060,.86,T,yaw=.5,walk=T*1.7 if u<.97 else None,look=(.7,-.1),mth='grin',eyes=1.15,up=.5,hr=(210,-60) if u>.9 else None,pr='open',ar=-30); say('I want to be a spy!',470,150,t,rel('b2','spy',-.2),z=84,tail=(60,80))
@shot('b3',cap=False)
def b3(t,d,T): S.bg('brit',z=1.4,x=-40,blur=5); ecu('brit',840,540,yaw=.05,look=(0,0),talk=tp(),mth='flat',eyes=.7,hl=(-80,110),hr=(80,110),pl='fist',pr='fist'); say('No.',1500,420,t,0,z=180,tail=(-190,70))
@shot('b4')
def b4(t,d,T): S.bg('brit',z=1.04); man('brit',960,900,.72,T,yaw=-.1,look=(-.5,.1),mth='flat',eyes=.6,brow=-.3,legs=False); shp(rr(330,703,1260,46,8),(150,92,66),9,.08); G.c.drawRect(R(372,749,1176,216),P((130,78,58))); man('juanf',470,1060,.86,T,yaw=.5,look=(.7,-.1),mth='grin',eyes=1.3,up=.8,hr=(200,-180),pr='open',ar=-80); S.title('ATTEMPT 2',t,.05,99,YEL,z=140,y=150)
@shot('b5',cap=False)
def b5(t,d,T): S.bg('brit',z=1.5,x=-40,blur=6); ecu('brit',860,540,s=1.08,dy=90,yaw=0,look=(0,0),talk=tp(),mth='flat',eyes=.6,brow=-.4,hl=(-80,110),hr=(80,110),pl='fist',pr='fist'); say('Still no.',1530,420,t,0,z=130,tail=(-190,70))
@shot('b6',None,-.05)
def b6a(t,d,T): S.bg('rayr',z=1.1,x=shake(t,.35,18)+shake(t,.95,18)+shake(t,1.55,24)); man('juan',960,1500,1.1,T,yaw=0,look=(0,0),mth='sad',brow=.9,eyes=1.1,legs=False,hl=(-130,150),hr=(130,150)); [t>.35+i*.6 and S.over.append(lambda i=i:big('NO',430+i*530,330-(i%2)*120,lerp(330,210,cl((t-.35-i*.6)/.14)),RED,None,(-10,6,12)[i])) for i in range(3)]
@shot('b6','So',-.05)
def b6b(t,d,T): b=rel('b6','worst',-.15); S.bg('lib_',z=1.3,x=-60,blur=5); ecu('juan',860,540,yaw=.15,look=(.3,-.5),mth='smirk',brow=-.4,eyes=1.,tilt=4,hr=(235,-215),pr='point',ar=-82,hl=(-120,120)); t>.3 and glow(1120,230,190,(255,240,140),200); S.title('THE PLAN',t,.3,b,YEL,z=140,x=1480,y=380); S.title('WORST PLAN',t,b,99,RED,z=140,x=1480,y=380,mw=760)
@shot('b7')
def b7(t,d,T):
    b=rel('b7','And',-.05); S.bg('rayt',z=1.1); stick('1. GET HIRED',960,330,-2,pop(t,.15),z=110); t>b and stick('2. LIE',960,590,2,pop(t,b+.1),(255,224,120),(190,44,48),z=130); man('juan',330,1560,1.06,T,yaw=.4,look=(.8,-.3),mth='grin',eyes=1.1,legs=False,hr=(190,-120),pr='point',ar=-30); man('germ',1620,1560,1.0,T,yaw=-.3,look=(-.7,-.2),mth='flat',eyes=.9,legs=False)
@shot('b8',cap=False)
def b8(t,d,T): S.bg('gfarm',z=1.35,x=80,blur=5); ecu('juan',840,540,yaw=.1,look=(.1,0),talk=tp(),mth='grin',eyes=1.2,up=.6,**SHRUG); hen(1600,1080,1.5,T,True); say('What could|go wrong?',1490,300,t,.05,z=104,tail=(-180,60))
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T): b=rel('c1','money',-.15); S.bg('germ',z=1.04); man('germ',1040,905,.76,T,yaw=-.2,look=(-.6,.1),mth='smile' if t>b else 'flat',eyes=.95,legs=False,hl=(-190,20) if t>b else None,al=180,elb=-1); shp(rr(330,729,1260,46,8),(96,62,56),9,.08); G.c.drawRect(R(372,775,1176,190),P((80,52,50))); man('juan',430,1070,.88,T,yaw=.45,look=(.7,0),mth='grin',eyes=1.2,up=.5,hr=(200,0),pr='open',ar=-10,elb=-1); t>b and wallet(lerp(820,690,eo((t-b)/.4)),620,.62*pop(t,b),4*math.sin(T*3)); S.title('IT WORKS?!',t,.1,b,YEL,z=150,y=160); S.title('HIRED',t,b,99,GRN,z=170,y=170)
@shot('c1','Go',-.05)
def c1b(t,d,T):
    b=rel('c1','spy',-.15); u=eio((t-.1)/1.0); E=mapshot('A',[([(-3.7,40.4),(-4,46),(-.1,51.5)],u,(226,70,60))],1.06,None,[((-3.7,40.4),'Madrid',110,70),((-.1,51.5),'London',90,-30)]); S.title('GO TO ENGLAND',t,.05,b,WH,z=120,x=520,y=190); S.title('BUILD A SPY RING',t,b,99,YEL,z=120,x=520,y=190,mw=880)
@shot('c2')
def c2(t,d,T):
    b=rel('c2','Portugal',-.2); u=eio(t/max(.4,b+.3)); mapshot('A',[([(-3.7,40.4),(-6.5,40.2),(-9.1,38.7)],u,(226,70,60))],1.06,None,[((-.1,51.5),'London',90,-30)]+([((-9.1,38.7),'Lisbon',-110,-40)] if t>b else [])); S.title('NOT ENGLAND',t,b+.15,99,YEL,z=150,x=520,y=200)
@shot('c2','Portugal',.55,cap=True)
def c2b(t,d,T): S.bg('lisb',z=1.08); ff('juan',960,540,.94,yw=1060,yaw=0,look=(0,0),mth='smirk',eyes=1.,blink=None,hl=(-190,30),hr=(190,30),pl='fist',pr='fist'); S.title('LISBON',t,.1,99,WH,z=160,y=170)
@shot('c3')
def c3(t,d,T): b=rel('c3','library',-.15); c=rel('c3','tourist',-.15); S.bg('lib_',z=1.06,**drift(t,d,20)); ff('juan',1010,540,.94,yw=1060,yaw=-.3 if b<t<c else 0,look=(-.8,-.2) if b<t<c else (0,.5) if t>c else (0,0),mth='flat' if t<b else 'smile',eyes=1.1,hl=(-110,40) if t>c else None,hr=(110,40) if t>c else None,held=(lambda p,q:guide(0,-500,.62,3)) if t>c else None,elb=-1); S.title('BEEN TO ENGLAND: 0',t,.5,b,WH,z=110,y=150); S.title('1 LIBRARY',t,b,c,YEL,z=140,y=150); S.title('1 TOURIST GUIDE',t,c,99,YEL,z=130,y=150)
@shot('c4')
def c4(t,d,T): b=rel('c4','secret',-.1); S.bg('lib_',z=1.20,x=-60,blur=3); man('juan',900,1225,1.0,T,yaw=.1,look=(.2,.8),mth='smirk',eyes=.95,legs=False,**TY); desk(); typew(960,905,1.05,T); guide(430,800,.56,-8); S.title('"GREETINGS FROM LONDON"',t,b,99,YEL,z=104,y=150)
@shot('c4','And',-.05)
def c4b(t,d,T): S.bg('rayb',z=1.1); guide(960,600,1.5,-4+3*math.sin(T*2)); S.title('SOURCE?',t,.1,99,RED,z=170,x=390,y=300)
@shot('c5')
def c5(t,d,T): b=rel('c5','liter',-.2); S.bg('glas',z=1.10,x=-40*t/d); ff('scot',560,540,.90,yw=1060,yaw=.2,look=(.4,0),mth='smile',hl=(-180,40),pl='fist'); ff('ag2',1450,540,.80,yw=1040,yaw=-.3,look=(-.5,0),mth='smile'); t>b and wine(1030,620,1.9*pop(t,b),6*math.sin(T*3)); S.title('GLASGOW, SCOTLAND',t,.5,b,WH,z=120,y=150); S.title('1 LITER OF WINE',t,b,99,YEL,z=130,y=150)
@shot('c6',cap=False)
def c6(t,d,T): S.bg('glas',z=1.36,x=40,blur=4); ecu('scot',820,540,yaw=.05,look=(.5,0) if t<.5 else (0,0),talk=tp(),mth='flat',brow=-.5,eyes=.9 if t<.4 else 1.25,up=.5*(t>.4),hl=(-120,120),hr=(200,40),pr='fist',ar=-90,elb=-1,hold_r=lambda a,b,c:wine(a,b-60,.8)); say('Wine?',1500,430,t,.05,z=160,tail=(-190,60))
@shot('c7')
def c7(t,d,T): b=rel('c7','more',-.2); S.bg('germ',z=1.34,blur=5); ecu('germ',860,540,dy=-60,yaw=0,look=(0,.8) if t<b else (0,0),mth='smile' if t<b else 'grin',eyes=1. if t<b else 1.25,up=.5*(t>b),hl=(-120,120),hr=(120,120),al=-70,ar=-110,held=lambda p,q:(shp(rr(-190,-500,380,190,4),PAP,7,.04),[line([(-160,-470+i*34),(150-(i*40)%90,-470+i*34)],7,(150,140,150)) for i in range(5)])); S.title('MORE!',t,b,99,YEL,z=180,x=1510,y=400)
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T):
    b=rel('d1','invents',-.1); c=[n for n in (b,rel('d1','Then',-.05))]; w=[tt-S.T0-.1 for q,tt in S.K['d1'] if q.lower().startswith('then')]; S.bg('lib_',z=1.06); ff('juan',330,540,.88,yw=1060,yaw=.35 if t>b else 0,look=(.7,0) if t>b else (0,0),mth='flat' if t<b else 'grin',eyes=1.1,hr=(180,40) if t>b else None,pr='thumb',ar=0,elb=-1)
    for i,a in enumerate((b,w[0],w[1],w[1]+.45,w[1]+.75)): t>a and card_(AG[i],700+i*260,1050,.70*back((t-a)/.25),i+1,tip=2*math.sin(T*3+i)+18*math.exp(-6*(t-a))*math.sin(24*(t-a)))
    S.title('NEW AGENT!',t,b,w[1]+.4,YEL,z=150,y=150); S.title('NEW AGENTS!',t,w[1]+.4,99,YEL,z=150,y=150)
@shot('d2')
def d2(t,d,T):
    b=rel('d2','poet',-.25); c=rel('d2','guy',-.25); i=0 if t<b else 1 if t<c else 2; a=(0,b,c)[i]; S.bg(('rayg','raypk','rayb')[i],z=1.1); card_(AG[i],960,1150,1.06*back((t-a)/.25) if t-a>.02 else .05,i+1,tip=2.5*math.sin(T*2.4)+10*math.exp(-6*(t-a))*math.sin(22*(t-a)),t=T); S.title(('TALKS TOO MUCH','A POET')[min(i,1)] if i<2 else 'LIVERPOOL GUY',t,a,(b,c,99)[i],WH if i<2 else YEL,z=100,x=(400,400,420)[i],y=420,mw=640)
@shot('d3')
def d3(t,d,T): b=rel('d3','misses',-.1); c=rel('d3','fleet',-.2); S.bg('open',z=1.10); [ship(lerp(2100+i*330,-500+i*330,(t-c+.5)/(d-c+1.3)),640+40*(i%3),.70+.12*(i%3)) for i in range(6)] if t>c-.5 else None; G.c.drawRect(R(-20,900,G.W+40,300),P((170,150,140))); line([(-20,900),(1940,900)],8); card_('liv',420,1080,.86,3,tip=1.5*math.sin(T*2)); S.title('UH-OH',t,b,c,YEL,z=170,y=170); S.title('A WHOLE FLEET',t,c,99,WH,z=140,y=150)
@shot('d4',cap=False)
def d4(t,d,T): S.bg('germ',z=1.36,blur=5); ecu('germ',840,540,yaw=.1,look=(.2,0),talk=tp(),mth='flat',brow=-.9,eyes=.9,hl=(-130,110),hr=(170,-20),pr='point',ar=-60,elb=-1); say('Why did he|not tell us?',1510,420,t,.05,z=104,tail=(-190,50))
@shot('d5')
def d5(t,d,T): b=rel('d5','sick',-.25); c=rel('d5','dies',-.1); S.bg('lib_',z=1.10,x=shake(t,c+.5,26)); ff('juan',420,540,.90,yw=1060,yaw=.3 if t>b-.4 else 0,look=(.7,0) if t>b-.4 else (.5*math.sin(T*5),-.5),mth='wobble' if t<b else 'flat',eyes=1.25,sweat=t<b,brow=.7); card_('liv',1230,1050,.92,3,tip=3*math.sin(T*9) if b<t<c else min(88,300*max(0,t-c)**2) if t>c else 0,eyes=.5 if t>b else 1.,mth='sad' if t>b else 'smile'); b<t<c and [line([(1290,500),(1390,470)],22),line([(1290,500),(1390,470)],12,CRM),shp(ell(1290,500,14,14),RED,5,.1)]; S.title('SICK',t,b,c,GRN,z=170,y=170); S.title('DEAD',t,c+.15,99,RED,z=190,y=180)
@shot('d6')
def d6(t,d,T): S.bg('rayn',z=1.1); k=max(.1,back(t/.3)); MP.paper(960,640,720,k,-3+1.5*math.sin(T*1.6),'A GOOD MAN|IS GONE',lambda:man('liv',0,330,.42,1.3,yaw=0,mth='smile',legs=False,blink=False,breath=0),'THE DAILY NEWS')
@shot('d6','And',-.05)
def d6b(t,d,T): b=rel('d6','widow',-.3); S.bg('lib_',z=1.06); u=pop(t,b); ff('juan',560,540,.94,yw=1060,yaw=.3,look=(.6,0),mth='sad',brow=.9,eyes=1.05,hl=(-40,60),pl='flat',al=-20,elb=-1); t>b and card_('wid',1260,1050,.90*u,'4b' if False else 28 if False else None,tip=2*math.sin(T*2),mth='sad',brow=.9); S.title('HIS WIDOW',t,b,99,YEL,z=150,y=160)
@shot('d7',cap=False)
def d7(t,d,T): S.bg('germ',z=1.36,blur=5); ecu('germ',840,540,yaw=.05,look=(0,.2),talk=tp(),mth='sad',brow=1.,eyes=1.,tilt=-4,hl=(-60,40),hr=(150,-150),pl='flat',al=-20,pr='fist',ar=-100,elb=-1,hold_r=lambda a,b,c:shp(sm([(a-50,b-60),(a+10,b-90),(a+60,b-50),(a+40,b+30),(a-30,b+20)]),(250,250,255),6,.1)); say('That poor|woman.',1510,420,t,.05,z=116,tail=(-190,50))
@shot('d8')
def d8(t,d,T):
    b=rel('d8','And',-.05); S.bg('rayt',z=1.1); card_('wid',960,1120,.88,None,tip=2*math.sin(T*2.2),mth='smile' if t<b else 'grin'); r=rng(2); [(lambda u,x:wallet(x,lerp(-150,980+r.uniform(-10,60),cl(u*1.6)),.5,20*math.sin(i)))((t-.25-i*.14),(330+i*130 if i<4 else 1230+(i-4)*130)) for i in range(8) if t>.25+i*.14]; S.title('PAID MONTHLY' if False else 'PENSION: PAID',t,.15,b,GRN,z=140,y=150); S.title('NOT A PERSON',t,b+.25,99,YEL,z=150,y=150)
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T): b=rel('e1','1942',-.15); S.bg('brit',z=1.35,x=40,blur=5); lets(T,10,.28,5,sc=.55) if False else None; ecu('brit',780,540,yaw=.2,look=(.6,.5),mth='flat' if t<b else 'smile',brow=-.3,eyes=1.1,up=.4,hl=(-110,110),hr=(190,40),pr='open',ar=-30,elb=-1); [letr(1430+(i%2)*90,980-i*92,.66,(-8,6,-3,9,-6,4)[i]) for i in range(6)]; S.title('WHO IS THIS GUY?',t,.3,b,YEL,z=110,x=1400,y=230,mw=940); S.title('1942',t,b,99,WH,z=190,x=1420,y=270)
@shot('e1','finally',-.1)
def e1b(t,d,T): b=rel('e1','London',-.3); u=eio((t-.5)/1.2); mapshot('A',[([(-9.1,38.7),(-10.5,45),(-5,50),(-.1,51.5)],u,(226,70,60))],1.06,None,[((-9.1,38.7),'Lisbon',-110,-40),((-.1,51.5),'London',90,-30)]); S.title('FINE. YES.',t,.1,99,GRN,z=150,x=470,y=200)
@shot('e2')
def e2(t,d,T): b=rel('e2','is',-.2); c=rel('e2','For',-.05); S.bg('rayb' if t<0 else 'glas' if False else 'londo',z=1.06,**drift(t,d,20)); ff('juan',820,540,.94,yw=1060,yaw=.35,look=(.7,-.5),mth='o',eyes=1.35,up=.8,hl=(-110,40),hr=(110,40),held=lambda p,q:guide(0,-500,.56,-3),elb=-1); S.title('THE SPY IN ENGLAND',t,.2,c,WH,z=120,y=140); S.title('IS IN ENGLAND',t,c,99,YEL,z=150,y=140)
@shot('e3',cap=False)
def e3(t,d,T): S.bg('londo',z=1.34,x=150,y=-60,blur=2); ecu('juan',760,540,yaw=.35,look=(.8,-.4),talk=tp(),mth='smile',eyes=1.2,up=.6,hl=(-110,120),hr=(110,120)); say("So that's what|it looks like.",1400,300,t,.05,z=100,tail=(-190,70),col=WH)
@shot('e4')
def e4(t,d,T): b=rel('e4','best',-.15); S.bg('rayr',z=1.1); [G.c.drawPath(sm([(960+q*260,-60),(960+q*1020,-60),(960+q*1000,1140),(960+q*(700+20*math.sin(T*2)),1140),(960+q*520,560)]),P((150,30,50))) or ink(sm([(960+q*260,-60),(960+q*1020,-60),(960+q*1000,1140),(960+q*(700+20*math.sin(T*2)),1140),(960+q*520,560)]),10) for q in(-1,1)]; glow(960,620,560,(255,246,200),210); ff('juan',960,540,1.0,yw=1060,yaw=0,look=(0,0),mth='smirk' if t<b else 'grin',eyes=.9 if t<b else 1.1,hl=(-40,70) if t>b else (-180,40),hr=(230,-130) if t>b else (180,40),pl='flat',al=-20,pr='open',ar=-50,lean=-3*(t>b)); [star(960+q*(360+60*w),300+w*150,40*(.6+.4*math.sin(T*6+w*q)),YEL) for q in(-1,1) for w in(0,1,2)]; S.title('CODE NAME: GARBO',t,.3,b,YEL,z=130,y=150); S.title('BEST ACTOR',t,b,99,YEL,z=160,y=150)
@shot('e5')
def e5(t,d,T): b=rel('e5','Three',-.1); S.bg('londo',z=1.16,blur=2); man('juan',640,1225,.96,T,yaw=.15,look=(.2,.8),mth='teeth',brow=-.4,eyes=.95,legs=False,**TY); man('tom',1340,1215,.94,T,yaw=-.2,look=(-.3,.8),mth='teeth',brow=-.4,eyes=.95,legs=False,**TY); desk(); typew(680,905,.92,T*1.3); typew(1300,905,.92,T*1.3+.4)
@shot('e5','Three',-.1)
def e5b(t,d,T): b=rel('e5','two',-.15); S.bg('rayo',z=1.1); lets(T,26,.34,4,sc=.62); S.title('315 LETTERS',t,.1,b,WH,z=190,y=560); S.title('2,000 WORDS EACH',t,b,99,YEL,z=150,y=560)
@shot('e5','All',-.1)
def e5c(t,d,T): S.bg('londo',z=1.34,blur=4); ecu('tom',640,540,s=.92,dy=-40,yaw=.3,look=(.6,0),mth='flat',eyes=1.,hl=(-110,120),hr=(110,120)); ecu('juan',1330,540,s=.92,dy=-40,yaw=-.3,look=(-.6,0) if t<.9 else (0,0),mth='flat',eyes=1.,hl=(-110,120),hr=(110,120))
# ------------------------------------------------------------ F (quiet, respectful)
@shot('f1',grade='sad')
def f1(t,d,T): S.bg('dawn',z=1.04+.03*t/d); S.title('JUNE 6, 1944',t,.3,99,WH,z=120,y=180,r=0)
def soldiers(T,x0,n,s,y): 
    for i in range(n): x=x0+i*190*s; q=(52,58,76); b=5*math.sin(T*5+i); G.c.drawPath(sm([(x-40*s,y),(x-34*s,y-120*s+b),(x-52*s,y-190*s+b),(x-20*s,y-230*s+b),(x+30*s,y-226*s+b),(x+48*s,y-180*s+b),(x+34*s,y-110*s+b),(x+44*s,y)]),P(q)); G.c.drawPath(sm([(x-36*s,y-250*s+b),(x-30*s,y-296*s+b),(x,y-314*s+b),(x+34*s,y-296*s+b),(x+40*s,y-248*s+b),(x,y-240*s+b)]),P(q)); line([(x-60*s,y-150*s+b),(x+70*s,y-236*s+b)],11*s,(40,44,60))
@shot('f2',grade='sad')
def f2(t,d,T): S.bg('dawn',z=1.16,y=60,x=lerp(-50,50,t/d)); G.c.drawRect(R(-20,940,G.W+40,200),P((96,86,84))); soldiers(T,60+20*t,10,1.0,985)
@shot('f2','need',-.25,grade='sad')
def f2b(t,d,T): S.bg('dawn',z=1.3,blur=5); ecu('juan',960,540,dy=-20,yaw=.1,look=(.2,.1),mth='flat',brow=.6,eyes=1.,hl=(-110,120),hr=(110,120)); S.title('TIME',t,.15,99,WH,z=170,x=1540,y=420,r=0)
@shot('f3',grade='night')
def f3(t,d,T): S.bg('londo',z=1.12,blur=2); man('juan',760,1400,1.0,T,yaw=.35,look=(.7,.5),mth='flat',brow=-.3,eyes=.95,legs=False,hl=(-90,140),hr=(190,120),pr='fist',ar=60); desk(); radio(1300,905,1.05,T); [S.over.append(lambda i=i:G.c.drawCircle(1050,430,90+((t*1.2+i/3)%1)*420,LN(9,(255,240,180),200*(1-((t*1.2+i/3)%1))))) for i in range(3)]
@shot('f3',"Normandy's",-.1)
def f3b(t,d,T):
    c=rel('f3','Calais',-.2); E=mapshot('B',[([(-1.1,50.75),(-.8,49.4)],eio(t/.9),(90,150,230))]+([([(1.3,51.1),(1.86,50.95)],eio((t-c)/.5),(226,70,60))] if t>c else []),1.04,None,[((-.6,49.3),'Normandy',-40,110)]+([((1.9,50.9),'Calais',170,70)] if t>c else [])); S.title('REAL',t,.3,99,(150,210,255),z=110,x=470,y=560,r=0); S.title('FAKE',t,c,99,RED,z=130,x=1180,y=250)
@shot('f4')
def f4(t,d,T): b=rel('f4','Two',-.1); c=rel('f4','nineteen',-.1); S.bg('cal',z=1.06,**drift(t,d,24)); tank(560,1000,1.05,0); tank(1390,1040,1.15,0); ff('germ',960,540,.70,yw=1000,yaw=0,look=(.6*math.sin(T*1.5),-.1),mth='flat',eyes=.9,hr=(120,-226),pr='flat',ar=-160) if t<b else None; S.title('THEY BELIEVE HIM',t,.1,b,YEL,z=130,y=150); S.title('2 TANK DIVISIONS',t,b,c,WH,z=130,y=150); S.title('+ 19 INFANTRY DIVISIONS',t,c,99,WH,z=110,y=150)
@shot('f4x',None,-.05)
def f4b(t,d,T): b=rel('f4x','August',-.2); S.bg('cal',z=1.16,x=60); tank(1300,1040,1.30,1); hen(1180,645,.62,T) if False else None; w=-4; shp(rr(300,300,520,560,22),PAP,9,.04); shp(rr(300,300,520,120,22),(214,60,64),9,.06); text('1944',560,385,80,CRM,'head'); text('JULY' if t<b else 'AUGUST',560,680,150 if t<b else 130,IN,'head')
@shot('f5')
def f5(t,d,T): b=rel('f5',"isn't",-.15); S.bg('cal',z=1.12); ff('germ',520,540,.90,yw=1060,yaw=.35,look=(.8,-.1),mth='flat',eyes=1.05,hr=(150,-190),pr='flat',ar=-160); [G.c.drawPath(sm([(1100+i*210,700),(1110+i*210,560),(1150+i*210,500),(1190+i*210,560),(1200+i*210,700)]),LN(7,WH,190)) for i in range(4)] if t>.5 else None; S.title('ANY DAY NOW...',t,.2,99,WH,z=130,y=150)
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): b=rel('g1','extraordinary',-.15); S.bg('rayo',z=1.1); iron(1380,640,2.3,5*math.sin(T*2)); man('juan',560,1640,1.28,T,yaw=.3,look=(.7,-.1) if t<b else (0,0),mth='smile' if t<b else 'smirk',eyes=1.05,up=.4*(t>b),legs=False,hl=(-120,130),hr=(120,130)); S.title('"EXTRAORDINARY MERITS"',t,b,99,YEL,z=110,y=150)
@shot('g2')
def g2(t,d,T): b=rel('g2','same',-.15); S.bg('rayb',z=1.1); mbe(1380,640,2.3,5*math.sin(T*2)); man('juan',560,1640,1.28,T,yaw=.3 if t<b else 0,look=(.7,-.1) if t<b else (0,0),mth='grin',eyes=1.15,up=.5,legs=False,hl=(-120,130),hr=(200,-120) if t>b else (120,130),pr='thumb' if t>b else 'open',ar=0 if t>b else None); S.title('SAME LIES',t,b,99,YEL,z=160,y=150)
@shot('g3')
def g3(t,d,T): b=rel('g3','dead',-.2); c=rel('g3','Himself',-.15); S.bg('lib_',z=1.06); ff('juan',520,540,.94,yw=1060,yaw=.35 if t<c else 0,look=(.7,0) if t<c else (0,0),mth='smirk',eyes=1.,hr=(200,0),pr='open',ar=-10,elb=-1); card_('juan',1240,1050,.94*(pop(t,b) if t>b else 0.02),None,tip=2*math.sin(T*2)+14*math.exp(-5*max(0,t-b))*math.sin(20*(t-b)),eyes=1.,mth='flat') if t>b else None; S.title('ONE MORE FAKE',t,.5,c,WH,z=140,y=150); S.title('HIMSELF',t,c,99,YEL,z=170,y=150)
@shot('g4')
def g4(t,d,T): b=rel('g4','malaria',-.1); u=min(88,260*max(0,t-b)**2); S.bg('rayn',z=1.1,x=shake(t,b+.58,20)); card_('juan',520,1010,.90,None,tip=u,mth='flat'); S.title('1949',t,.1,b,WH,z=190,x=1340,y=380); S.title('"DEAD"',t,b+.45,99,RED,z=190,x=1340,y=380)
@shot('g5')
def g5(t,d,T): b=rel('g5','writer',-.15); S.bg('rayt',z=1.1); man('wri',960,1640,1.28,T,yaw=.3*math.sin(T*1.3),look=(.7*math.sin(T*1.3),0),mth='flat' if t<b+.6 else 'o',eyes=1.1,legs=False,hl=(-110,120),hr=(170,-60),pr='fist',ar=-60,hold_r=None,held=lambda p,q:(tube([(q[0]+14,q[1]+40),(q[0]+70,q[1]+120)],20,(120,74,56),7),G.c.drawCircle(q[0]-20,q[1]-40,76,LN(30)),G.c.drawCircle(q[0]-20,q[1]-40,76,LN(15,GOLD)))); S.title('35 YEARS LATER',t,.1,99,YEL,z=140,y=140)
@shot('g5','Alive',-.1)
def g5b(t,d,T): b=rel('g5','Venezuela',-.15); u=eio((t-.2)/.8); mapshot('C',[],1.06+.5*u,(lerp(G.W/2,mp('C')[0].xy(-66,8)[0],u),lerp(G.H/2,mp('C')[0].xy(-66,8)[1],u)),[((-66.9,10.4),'Venezuela' if t>b else None,0,120)],[('Venezuela',(255,206,70))] if t>b else []); S.title('ALIVE!',t,.05,99,GRN,z=180,x=1400,y=260)
@shot('g5','gift',-.5)
def g5c(t,d,T): S.bg('shop',z=1.08); man('juano',960,1060,.84,T,yaw=0,look=(0,.3),mth='smile',eyes=1.,legs=False,hl=(-130,120),hr=(130,120)); shp(rr(300,800,1320,50,8),(150,90,66),9,.08); G.c.drawRect(R(340,848,1240,260),P((190,120,84))); S.title('GIFT SHOP',t,.3,99,WH,z=150,y=150)
@shot('g6',cap=False)
def g6(t,d,T): S.bg('shop',z=1.36,blur=5); ecu('juano',840,540,yaw=.05,look=(0,0),talk=tp(),mth='smile',eyes=1.1,up=.6,hl=(-120,120),hr=(120,120),tilt=3); say('Can I|help you?',1510,420,t,.05,z=120,tail=(-190,50))
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T):
    b=rel('h1','not',-.15); S.bg('londo',z=1.06); 
    for j in range(3): [card_(AG[(i+j*2)%6],120+i*210+(j%2)*60,820+j*120,.44+.05*j,None,tip=(1.4*math.sin(T*3+i+j) if t<b+.1 else min(88,300*max(0,t-b-.1-.05*(8-i)-.08*j)**2)),tag=False) for i in range(9)]
    S.title('27 AGENTS',t,.05,b,WH,z=160,y=150); S.title('0 REAL',t,b,99,YEL,z=180,y=160)
@shot('h2')
def h2(t,d,T): b=rel('h2','pension',-.1); S.bg('shop',z=1.14,blur=3); sq=.02*math.sin(T*8); card_('wid',960,1085,.86,None,tip=3*math.sin(T*4),mth='smile' if t<b else 'grin',hl=(-170,-40),hr=(170,-40),al=-120,ar=-60); r=rng(5); [(lambda u:wallet(200+i*190 if i<4 else 1180+(i-4)*190,lerp(-200,990+r.uniform(0,40),cl(u*1.5)),.62,16*math.sin(i*2)))(t-b-i*.10) for i in range(8) if t>b+i*.10]; t>b and S.over.insert(0,lambda:confetti(T,60)); S.title('STILL GETS PAID',t,b,99,YEL,z=150,y=140)
S.ready()
S.S=[q for i,q in enumerate(S.S) if i+1>=len(S.S) or S.S[i+1][0]-q[0]>.12]; S.S[0]=(0.,)+S.S[0][1:]; S.end=S.L['h2'][1]+1.5
REELS={}
CUES=[('a1',None,.05,'drumm',.3),('a1','Iron',0,'clang',.25),('a2','medal',0,'shing',.4),('a2','same',0,'boing',.3),('a4','secret',.35,'papr',.45),('a4','made',0,'boing',.25),('a4','made',.9,'leaves',.5),('a4','made',1.3,'stampy',.35),('a5','medal',0,'ding',.3),('b1','farmer',0,'cluck',.6),('b1','near',0,'cluck',.6),('b2','goes',0,'steps',.35),('b3',None,0,'stampy',.5),('b4',None,0,'steps',.3),('b5',None,0,'stampy',.5),('b6','three',0,'boom',.35),('b6','plan',0,'ding',.3),('b7','job',0,'pop',.3),('b7','lie',0,'pop',.4),('b8',None,.9,'cluck',.6),('c1','money',0,'bell',.4),('c1','England',0,'brush',.3),('c2','Portugal',0,'boing',.35),('c3','tourist',0,'papr',.4),('c4','writes',0,'keys',.6),('c5','wine',0,'glugk',.5),('c6',None,.5,'creak',.2),('c7','more',0,'shing',.25),('d1','invents',0,'papr',.5),('d1','Then',0,'papr',.5),('d1','another',.2,'papr',.5),('d2',None,.05,'papr',.4),('d2','poet',-.2,'papr',.4),('d2','guy',-.2,'papr',.4),('d3','fleet',0,'horn',.4),('d5','sick',0,'creak',.3),('d5','dies',.5,'stampy',.55),('d6','obituary',0,'papr',.5),('d6','widow',-.2,'papr',.45),('d7',None,.6,'exhale',.25),('d8','pension',0,'bell',.5),('d8','exist',0,'boing',.3),('e1','1942',0,'drumm',.25),('e1','finally',0,'ding',.3),('e2','is',0,'shing',.25),('e4','Garbo',0,'cheer',.3),('e5',None,0,'keys',.6),('e5','Three',0,'leaves',.4),('f3','sends',0,'morse',.5),('f3',"Normandy's",0,'brush',.3),('f3','Calais',0,'brush',.35),('f4','Two',0,'engine2',.35),('f5','there',.1,'gull',.25),('g1','medal',0,'clang',.25),('g2','medal',0,'shing',.35),('g3','dead',0,'papr',.45),('g4','malaria',.5,'stampy',.5),('g5','Alive',0,'ding',.4),('g5','shop',0,'bell',.3),('h1',None,.05,'papr',.4),('h1','not',.5,'leaves',.5),('h1','not',.9,'stampy',.35),('h2','pension',0,'bell',.5),('h2','pension',.3,'cheer',.3)]
from cut import FXS,j,Y,BED,SR
def _cl(f0,d): t=np.arange(int(d*SR))/SR; return Y.lp(np.sin(2*np.pi*(f0+180*np.sin(t*60))*t)*np.minimum(1,t/.006)*np.exp(-t*20)+.3*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*30),2200)
FXS.update(glugk=lambda:j((0,Y.woodk(),.6),(.05,Y.glug(),1)),cluck=lambda:j((0,_cl(520,.10),.7),(.16,_cl(540,.10),.7),(.32,_cl(680,.26),1)),keys=lambda:j(*[(i*.10+.02*(i%3),Y.click(),.5+.4*(i%2)) for i in range(12)]),morse=lambda:j(*[(q,Y.fade(.5*np.sin(2*np.pi*620*np.arange(int(l*SR))/SR),.006,.01),1) for q,l in((0,.07),(.12,.07),(.24,.2),(.5,.07),(.62,.2),(.9,.07))]))
BED.update(gfarm=('jungle',.05),lisb=('sea',.03),glas=('rain',.035),dawn=('sea',.06),cal=('wind',.05),day=('sea',.05),shop=('jungle',.025),**{q:(None,0) for q in('lib_','londo','brit','germ','rayo','rayp','raypk','rayt','rayg','rayr','rayy','rayn')})
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long(): S.bg('rayb',z=1.06); man('juan',960,1640,1.36,1.3,yaw=0,look=(0,0),mth='smirk',eyes=1.15,up=.6,legs=False,hl=(-120,130),hr=(120,130)); iron(380,560,1.9,-6); mbe(1540,520,1.9,6); return lambda:big('HOW?',960,210,210,YEL,None,-3,1.,760)
    art(1920,1080,long,f'{D}/cover_long.jpg',92)
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
