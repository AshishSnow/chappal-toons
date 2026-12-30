import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/bly']
from props import *; import geo
S=Show('/home/claude/ink/bly'); at_=S.at; shot=S.shot
# ------------------------------------------------------------ staging helpers
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,96))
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
hb=lambda k=.62,**kw:(lambda a,b,c_:bag(a,b+250*k,k,3*math.sin(S.now*5),**kw))      # carrying the bag
BAGR=dict(hr=(150,190),pr='fist',ar=90)
def green(u=1.): CAST['nellie']['sk']=mix((252,212,180),(170,206,130),u)
def ungreen(): CAST['nellie']['sk']=(252,212,180)
def sea2(y,cols=((44,150,170),(30,126,156)),n=2,dy=70,seed=11): [swell(y+i*dy,cols[i%len(cols)],seed+i,9,S.now+i) for i in range(n)]
# maps
NY=(-74,40.7); SO=(-1.4,50.9); AM=(2.3,49.9); BR=(17.9,40.6); PS=(32.3,31.3); CO=(79.9,6.9); SI=(103.8,1.3); HK=(114.2,22.3); YO=(139.6,35.4); SF=(-122.4,37.8); CH=(-87.6,41.9)
R1=[NY,(-58,42),(-38,47),(-16,49.6),SO,AM]; R2=[BR,(24,35),PS,(35,27),(43,13),(52,12),(68,9),CO,(92,5.6),(100,4),SI]; R3=[SI,(108,10),HK]; RT=[SF,(-119.2,35.6),(-114.6,34.9),(-106.6,35.1),(-103.5,38),(-100,37.7),(-94.6,39.1),CH,(-80,40.6),(-74.1,40.7)]
CF=dict(A=((-35,44,112),(-36,42,101)),B=((62,20,140),(61,18,106)),C=((-97,38,68),(-97,37,62)),W=((20,15,335),(22,8,222)))
_M={}
def mp(n):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CF[n]),G.W,G.H); f=f'/home/claude/ink/cache/bly_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
def mapshot(n,L,z=1.,c0=None,pts=(),lit=()):
    """L = [(route, progress, colour)]; pts = [(lonlat, name, dx, dy)]. gives the screen place of every line end"""
    M,im=mp(n); cx,cy=c0 or (G.W/2,G.H/2); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; E=[]; w=z**.5
    [geo.light(M.path(q),col,.5,3) for q,col in lit]
    for r,u,col in L:
        p=skia.PathMeasure(sm([M.xy(*v) for v in r],False),False); q=[p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,min(1,u)),70)]; q=[(a.x(),a.y()) for a in q]; line(q,22/w,(40,20,30)); line(q,12/w,col); E.append(((q[-1][0]-cx)*z+G.W/2,(q[-1][1]-cy)*z+G.H/2))
    for p,nm,dx,dy in pts: a=M.xy(*p); c.drawCircle(*a,17/w,P(IN)); c.drawCircle(*a,11/w,P(WH)); nm and geo.label(nm,a[0]+dx/w,a[1]+dy/w,X(60,60)/w)
    G.c=g0; c.restore(); return E
def crowd(L,y0=0,**k):
    for i,(q,xw,xt,f) in enumerate(L): ff(q,xw,xt,.70,.72,960+y0+i%2*44,1480+i%2*56,yaw=.45*f,**{kk:(v[i] if isinstance(v,list) else v) for kk,v in k.items()})
def cap_up(a,b,c_):
    """her plaid cap in the hand"""
    with at(a,b-40,1,-10): p=sm([(-120,20),(-126,-40),(-60,-100),(60,-100),(126,-40),(120,20),(0,34)]); G.c.drawPath(p,P(COAT)); plaid(p,-130,130,-110,40,38); ink(p,7.5)
# ------------------------------------------------------------ A
@shot(None)
def a1(t,d,T):
    S.bg('rayb',z=1.12,x=20*math.sin(T)); x,y,r=X(1290,540),X(1150,1590),X(560,460); globe(x,y,r,T*.55); b=[rel('a1',w) for w in('bag','dress','planet')]
    man('nellie',x,y-r+X(16,14),X(.56,.66),T,yaw=.6,look=(.7,0),walk=T*1.7,run=True,lean=7,mth='grin',eyes=1.1,**BAGR,hl=(-60,150),pl='fist',hold_r=hb(.62))
    S.title('RACE AROUND THE WORLD',t,-.3,b[0]-.05,YEL,z=X(140,98),x=X(560,540),y=X(560,370),mw=X(980,920)); [S.title(q,t,b[i],b[i+1] if i<2 else 99,(WH,PK,GRN)[i],z=X(160,136),x=X(540,540),y=X(560,370)) for i,q in enumerate(('ONE BAG','ONE DRESS','ONE PLANET'))]
@shot('a1','yourself',-.25)
def a1b(t,d,T): b=rel('a1','1889'); S.bg('atl',z=1.12,**drift(t,d,40)); y=X(690,1130); steamer(X(960,540)+20*t,y,X(.44,.42),T); sea2(y+20,dy=X(90,130),n=3); S.title('ALL ALONE',t,.0,b,WH); S.title('1889',t,b,99,YEL,z=X(190,190))
@shot('a2')
def a2(t,d,T):
    b=rel('a2',"She's"); S.bg('press',z=1.25,blur=4); cu('nellie',1400,540,40,60,yaw=.25 if t<b else -.1,look=(.2,0),mth='smirk' if t<b else 'grin',eyes=1.,brow=-.3,hr=(150,-50),pr='fist',ar=-60,hl=(-120,130),hold_r=lambda a,c_,e:tube([(a+10,c_+30),(a+40,c_-110)],14,(255,206,80),6)); S.title('NELLIE BLY',t,.15,b,YEL,z=X(170,150),x=X(570,540),y=X(560,410)); S.title('NEWS REPORTER',t,b,99,WH,z=X(136,118),x=X(570,540),y=X(560,410))
@shot('a2','And',-.02)
def a2b(t,d,T):
    b=rel('a2','real',-.35); S.bg('rayo',z=1.1); book(X(560,300),X(560,840),X(1.15,.92),-5+2*math.sin(T*2)); e=spring(t-.25,1.7,4.5); man('fogg',X(1330,740),X(1040,1500),X(.68,.76)*max(.05,e),T,yaw=-.3 if t<b else 0,look=(-.6,0) if t<b else (0,0),mth='smirk' if t<b else 'flat',eyes=.8 if t<b else 1.1,brow=-.3,hr=(190,-60) if t>b else (130,240),ar=-60 if t>b else None,hl=(-120,120),up=.6*(t>b)); S.title('TO BEAT THIS GUY',t,.25,b,WH,z=X(130,112),y=X(170,400)); S.title('NOT A REAL PERSON',t,b,99,RED,z=X(130,104),y=X(170,400)); say("I'm a book.",X(1640,300),X(560,1300),t,b+.35,z=X(84,80),tail=X((-120,20),(150,-130)))
@shot('a3')
def a3(t,d,T):
    e=eio(t/1.0); M=mp('W')[0]; a=M.xy(*HK); mapshot('W',[(R1[:5]+[(20,38),PS,(43,13),CO,SI,HK],eo(t/1.1),(255,236,120))],lerp(1.,X(2.6,2.1),e),(lerp(G.W/2,a[0],e),lerp(G.H/2,a[1],e)),[(NY,'New York',0,-34),(HK,'Hong Kong',X(0,-130),-34)]); S.title('THE FAR SIDE OF THE WORLD',t,.35,99,YEL,z=X(118,80))
@shot('a3','somebody',-.1)
def a3b(t,d,T): b=rel('a3','losing'); S.bg('ofc',z=1.16); ff('clerk',1400,800,.88,.86,1050,1560,yaw=-.55,look=(-.9,0),mth='flat',up=.6,hl=(-160,40),pl='open',al=-150); ff('nellie',560,290,.90,.90,1060,1570,yaw=.5 if t<b else .1,look=(.8,0) if t<b else (0,0),mth='grin' if t<b else 'gasp',eyes=1. if t<b else 1.45,up=1.*(t>b),**BAGR,hold_r=hb(.6)); S.title("SHE'S LOSING",t,b-.1,99,RED)
@shot('a3','To',-.05)
def a3c(t,d,T): S.bg('hk',z=1.2+.06*t/d,blur=5); shadowlady(X(960,540),X(1010,1560),X(.80,.95)*(1+.03*t)); S.title('TO... WHO?',t,.2,99,YEL,z=X(160,140))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): S.bg('rayg',z=1.1); e=back(t/.3); book(X(960,540),X(610,980),X(1.25,1.25)*max(.05,e),-3+2*math.sin(T*2)); u=t*.9; balloon(X(1530,860),X(900,1280)-X(130,90)*u,X(1.,.78),T); train(X(300,190)+10*t,X(960,1440),X(.36,.24),T)
@shot('b1',"Everybody's",-.05)
def b1b(t,d,T):
    S.bg('street',z=1.14)
    for i,(q,xw,xt,f) in enumerate((('may',380,190,1),('joe',960,540,0),('newsie',1540,890,-1))): ff(q,xw,xt,.80,.80,1040+i%2*20,1520+i%2*50,yaw=.2*f,look=(.7*math.sin(T*5+i),.7),mth=('o','grin','smile')[i],eyes=1.2,up=.6,hl=(-110,40),hr=(110,40),pl='fist',pr='fist',held=lambda a,b_:book(6,-420,.52,0))
    S.title('BESTSELLER',t,.1,99,YEL,z=X(140,132))
@shot('b1','And',-.03)
def b1c(t,d,T):
    b=rel('b1','I'); S.bg('press',z=1.12); ff('boss',1370,800,.88,.84,1050,1550,yaw=-.5,look=(-.8,0),mth='flat',eyes=.8 if t<b+.5 else 1.2,up=.7*(t>b+.5),hl=(-60,100),hr=(90,100)); ff('nellie',600,280,.88,.88,1050,1550,yaw=.55,look=(.8,0),mth='grin',eyes=1.1,hr=(230,-140),pr='point',ar=-50,hl=(-60,110),hold_l=None,lean=4); S.title('80 DAYS? EASY.',t,b,99,YEL,z=X(140,118))
@shot('b2',cap=True)
def b2(t,d,T): b=rel('b2',"You'd"); S.bg('press',z=1.34,blur=4); cu('boss',X(1330,540),540,60,90,yaw=.35*math.sin(t*7)*math.exp(-t*.9),look=(0,0),talk=tp(),mth='flat',brow=-.7,eyes=.85,hr=(300,-60) if t>b else (240,-215),pr='open' if t>b else 'point',ar=-40 if t>b else -80,hl=(-130,110)); S.title('IMPOSSIBLE',t,.0,rel('b2',"You're"),RED,z=X(150,146),x=X(500,540),y=X(460,470)); stick('A PROTECTOR',X(500,540),X(560,480),5,pop(t,rel('b2','protector',-.1)),z=X(80,84))
@shot('b2','And',-.05)
def b2b(t,d,T):
    S.bg('press',z=1.1); TR=[(0,0,(170,96,70)),(1,0,(90,130,150)),(2,0,(196,120,70)),(.5,1,(150,80,110)),(1.5,1,(110,140,90)),(1,2,(206,96,80)),(1,3,(226,160,80))]
    for i,(a,b_,q) in enumerate(TR):
        u=cl((t-.08*i)/.22); u>0 and trunk(X(1130,420)+a*X(300,250),X(1010,1490)-b_*X(176,152)-600*(1-u)**2,X(1.0,.85),q,(i%3-1)*2)
    ff('boss',480,230,.86,.70,1030,1590,yaw=.5,look=(.8,-.5),mth='teeth',brow=-.5,hr=(250,-60),ar=-20,talk=tp()); S.title('TOO MANY TRUNKS',t,.4,99,YEL,z=X(140,112),x=X(700,540))
@shot('b3')
def b3(t,d,T): S.bg('press',z=1.5,blur=6); cu('boss',960,540,0,100,s=1.06,yaw=.0,look=(0,.1),talk=tp(),mth='smirk',brow=-.8,eyes=.62,hl=(-70,80),hr=(80,80),tilt=-3); say('ONLY a man.',X(1550,540),X(430,440),t,.1,z=X(104,116),tail=X((-190,40),(0,50)))
@shot('b4')
def b4(t,d,T): b=rel('b4','Send'); S.bg('press',z=1.36,x=60,blur=5); cu('nellie',960,540,30,60,yaw=-.15,look=(-.2,0),talk=tp(),mth='flat',brow=-.8,eyes=.72 if t<b else .95,hl=(-90,110),hr=(230,-40) if t>b else (90,110),ar=-50); say('Fine.' if t<b else 'Send the man.',X(1500,540),X(420,430),t,0 if t<b else b,z=X(150,126) if t<b else X(100,110),tail=X((-160,40),(0,50)))
@shot('b4',"I'll",-.05)
def b4b(t,d,T): b=rel('b4','And'); S.bg('press',z=1.12); ff('boss',1380,810,.88,.84,1050,1550,yaw=-.4,look=(-.8,0),mth='wobble',eyes=1.3,brow=.9,sweat=True,up=.6,lean=8*eio((t-b)/.3)); ff('nellie',lerp(560,760,eio((t-b)/.3)),lerp(250,330,eio((t-b)/.3)),.92,.92,1060,1560,yaw=.6,look=(.9,0),talk=tp(),mth='flat',brow=-.8,hr=(300,-60),pr='point',ar=-8,hl=(-110,130),lean=6); S.title('SAME DAY. OTHER PAPER.',t,.15,b,WH,z=X(124,86)); S.title("I'LL BEAT HIM",t,b+.15,99,YEL,z=X(150,124))
@shot('b5')
def b5(t,d,T):
    S.bg('press',z=1.3,blur=5); n=int(t*9); MO=('NOV','DEC','JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV'); [calen(X(960,540)+(u*X(1100,700))*(1 if i%2 else -1),X(560,960)-500*u+900*u*u,X(1.6,1.6),MO[i%13],str(1+(i*7)%28),u*160*(1 if i%2 else -1)) for i in range(max(0,n-5),n) for u in[(t*9-i)/6]]; calen(X(960,540),X(560,960),X(2.,2.),MO[n%13],str(1+(n*7)%28)); S.title('ONE YEAR LATER',t,.3,99,YEL,z=X(140,118))
@shot('b5','Then',-.05,grade='lamp')
def b5b(t,d,T):
    b=rel('b5','Can'); S.bg('press',z=1.1); ff('boss',560,300,.90,.86,1040,1550,yaw=.55,look=(.9,0),mth='teeth' if t>b else 'flat',talk=tp()*(t>b),sweat=True,eyes=1.15,brow=.6,hr=(270,20) if t>b else (120,130),ar=-10,hl=(-110,130),lean=5*(t>b)); ff('nellie',1380,800,.84,.84,1040,1550,yaw=-.5,look=(-.8,0),mth='flat',eyes=1.05 if t<b else 1.3,up=.6*(t>b)); say(X('Leave the day|after tomorrow?','Leave the day|after tomorrow?'),X(960,540),X(270,520),t,b+.1,z=X(96,88),tail=X((-190,60),(-90,60)),col=YEL)
@shot('b6',grade='lamp')
def b6(t,d,T): b=.55; S.bg('press',z=1.2,x=-40); u=eo((t-b)/.9) if t>b else 0; ff('nellie',lerp(960,1700,u),lerp(540,1000,u),.92,.96,1060,1570,yaw=.0 if t<b else .65,look=(0,0),talk=tp(),mth='grin',eyes=1.2,up=.5,walk=T*2.2 if t>b else None,run=True,lean=12 if t>b else 0,**BAGR,hold_r=hb(.62),hl=(-190,-160) if t<b else (-60,120),al=-100); S.title('THIS MINUTE',t,.3,99,YEL,z=X(160,140)); t>b and [line([(X(lerp(960,1700,u),lerp(540,1000,u))-X(240,200)-i*50,X(560,1000)+i*130),(X(lerp(960,1700,u),lerp(540,1000,u))-X(460,380)-i*60,X(560,1000)+i*130)],13,WH,a=200) for i in range(4)]
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T):
    S.bg('room',z=1.08); ff('seam',560,250,.84,.80,1030,1560,yaw=.6,look=(.9,.1),mth='flat',eyes=1.2,sweat=True,hr=(260,30+40*math.sin(T*22)),pr='fist',ar=0,hl=(170,120+30*math.sin(T*19)),pl='fist',lean=6,hold_r=lambda a,b,c_:line([(a+20,b),(a+90,b-20)],8,(210,214,224))); x,y,s=X(1080,640),X(1030,1540),X(.92,.86); u=cl(t/1.7)
    with at(x,y,s): c=G.c; tube([(0,0),(0,-300)],22,(150,96,70),7); [tube([(0,-10),(q*90,0)],18,(150,96,70),6) for q in(-1,1)]; c.save(); c.clipRect(R(-400,-640+0,800,640*max(.06,u))) if u<1 else 0; shp(sm([(-70,-560),(70,-560),(96,-430),(60,-330),(190,-20),(0,0),(-190,-20),(-60,-330),(-96,-430)]),BLUE,8,.12); [line([(q*24,-310),(q*100,-26)],5,dk(BLUE,.7)) for q in(-1,0,1)]; [c.drawCircle(0,-520+i*46,8,P((255,226,130))) for i in range(4)]; shp(rr(-66,-344,132,26,8),(255,236,220),6,.1); c.restore(); shp(ell(0,-590,30,30),(196,140,96),7,.14)
    clock(X(1590,880),X(330,700),X(150,130),T*.9*2.4,T*.9*28.8); S.title('MADE IN ONE DAY',t,.7,99,YEL,z=X(130,104),x=X(800,470),y=X(170,430))
@shot('c1','And',-.03)
def c1b(t,d,T):
    S.bg('room',z=1.3,blur=4); x,y=X(960,540),X(960,1400); L=[('INK','Ink',-1.,-1),('PENS','Pens',.95,1),('SLIPPERS','Slippers',-.95,-1),('3 VEILS','Three',.9,1)]; n=sum(t>rel('c1',w) for _,w,_,_ in L); bag(x,y,X(2.2,2.0),0,1,.25+n*.25,T,sq=.12*math.exp(-6*max(0,t-(rel('c1',L[max(0,n-1)][1]))))*(n>0))
    for i,(q,w,a,sd) in enumerate(L):
        b=rel('c1',w); u=(t-b+.12)/.35
        if 0<u<1: px,py=lerp(x+sd*X(700,420),x+a*60,u),lerp(X(300,700),y-X(430,400),u)-X(160,160)*math.sin(u*3.1); [lambda:(bottle(px,py+60,.8,u*200)),lambda:[tube([(px+j*16,py),(px+60+j*16,py-130)],13,(255,206,80),6) for j in range(3)],lambda:[shp(ell(px+j*90,py,64,30),(226,100,130),7,.16) for j in(0,1)],lambda:[shp(sm([(px-90,py),(px,py-60+j*20),(px+90,py+j*16),(px,py+70)]),(230,220,250),6,.06) for j in range(3)]][i]()
        stick(q,X(960+a*620,540+a*290),X((420,420,760,760)[i],(560,640,1000,1060)[i]),(-5,4,4,-4)[i],pop(t,b+.1),z=X(84,68))
    S.title('ONE LITTLE BAG',t,.15,99,WH,z=X(140,118))
@shot('c2')
def c2(t,d,T):
    b=rel('c2','fights'); S.bg('room',z=1.3,blur=4); x,y=X(1240,540),X(1000,1430); ph=((t-b)*1.25)%1 if t>b else 0; up=0 if t<b else X(170,210)*math.sin(ph*math.pi); jy=lerp(X(200,600),y-X(440,390),eio(t/.9)) if t<b else y-X(400,370)-up; jar(x+30*math.sin(T*3),jy,X(1.9,1.8),14*math.sin(T*9)*(t>b),'mad',T,(0,.6 if t<b else 0)); bag(x,y,X(2.2,2.0),0,1 if t<b or .1<ph<.8 else .35,.5,T,sq=.16*math.exp(-6*ph)*(t>b)); [man_hand(x+q*X(420,330),y-X(380,360)+X(80,80)*math.sin(ph*3.1)*(t>b),q) for q in(-1,1)]
    S.title('COLD CREAM',t,.25,b,PK,z=X(150,144),x=X(450,540),y=X(420,470)); S.title("IT WON'T FIT",t,b,99,RED,z=X(140,130),x=X(450,540),y=X(420,470))
def man_hand(x,y,q): tube([(x+q*260,y+130),(x+q*60,y+20)],80,COAT,10); cast.hand(x,y,1.7,(252,212,180),'flat',180 if q>0 else 0,1 if q<0 else -1)
@shot('c3',cap=False)
def c3(t,d,T):
    S.bg('room',z=1.12); W_=[rel('c3',w) for w in('Get','In','There')]; i=max([j for j in range(3) if t>W_[j]]+[0]); u=t-W_[i]; h=X(110,110)*abs(math.sin(min(1,u/.34)*math.pi)); x,y=X(960,540),X(1010,1540); sq=.30*math.exp(-9*max(0,u-.30))*(u>.28); shadow(x,y,240); bag(x,y,X(1.5,1.4),0,.3 if u<.3 else .05,.2,T,sq=sq); man('nellie',x,y-X(290,270)*(1-sq*.6)-h+X(60,60),X(.80,.86),T,yaw=.1,mth='teeth',talk=tp(),brow=-1,eyes=.7,hl=(-200,-60-h*.8),hr=(200,-60-h*.8),pl='fist',pr='fist',al=-120,ar=-60,legs=False); jar(X(1500,870),X(1010,1560),X(.9,.8),0,'sad',T,(-1,-.5)) if t>W_[2]+.35 else 0
    [S.title(q,t,W_[j]-.02,W_[j+1]-.02 if j<2 else 99,YEL,z=X(190,180),x=X(430,540),y=X(420,430)) for j,q in enumerate(('GET.','IN.','THERE!'))]
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T):
    b=rel('d1','The'); S.bg('pier',z=1.08,**drift(t,d,20)); y=X(760,1240); x=X(lerp(900,1180,t/d),lerp(520,660,t/d)); steamer(x,y,X(1.05,.74),T,fun=(250,200,110)); swell(y+24,(44,126,160),7,8,T); yy=G.H*.86; shp(rr(-60,yy,G.W+120,500,0),(196,144,98),9,0); [ff(q,xw,xt,.56,.52,1100,1760,sh=False,yaw=.3,look=(.4,-.4),mth='grin',hr=(190,-200+40*math.sin(T*9+i)),ar=-70,hl=(-130,200),up=.4) for i,(q,xw,xt) in enumerate((('joe',250,150),('may',520,400),('newsie',1700,900)))]; S.title('NOVEMBER 14, 1889',t,.05,b+.3,YEL,z=X(130,100))
@shot('d1','And',-.03)
def d1b(t,d,T):
    b=rel('d1','seasick',-.1); u=eio((t-b)/.6); S.bg('liner',z=1.12,y=14*math.sin(T*1.7)); green(u); ff('nellie',1240,740,.92,.90,1060,1560,yaw=-.35,look=(-.7,0) if t<b else (0,.2),mth='smile' if t<b else 'wobble',eyes=1. if t<b else 1.35,brow=.9*u,hl=(-110,230) if t<b else (-50,-120),hr=(130,230),sweat=t>b,tilt=6*math.sin(T*1.7)); ungreen(); ff('joe',560,280,.88,.86,1050,1540,yaw=.55,look=(.8,0),mth='grin',talk=tp(),hr=(190,-60),ar=-60,up=.5); say('Seasick?',X(560,290),X(170,520),t,b,z=X(110,96),tail=X((40,60),(60,60)),col=YEL)
@shot('d2')
def d2(t,d,T): S.bg('atl',z=1.08,**drift(t,d,30)); y=X(740,1150); steamer(X(lerp(420,700,t/d),lerp(330,470,t/d)),y,X(.80,.62),T); sea2(y+26,n=3,dy=X(90,130)); S.title('28,000 MILES TO GO',t,.15,99,YEL,z=X(140,96))
@shot('d2','And',-.03)
def d2b(t,d,T):
    S.bg('liner',z=1.16,y=16*math.sin(T*1.7),x=-40); green(1.); x,y=X(840,400),X(1060,1560); man('nellie',x,y,X(.92,.92),T,yaw=.65,lean=34+3*math.sin(T*4),tilt=14,nod=.8,mth='o',eyes=.1,brow=1.,hl=(120,170),hr=(170,190),pl='fist',pr='fist',crouch=.1); ungreen(); yy=X(740,1290); [tube([(X(1010,470),yy+q),(G.W+40,yy+q)],20,(250,248,240),7) for q in(0,)]; [tube([(q,yy),(q,yy+X(330,300))],18,(250,248,240),7) for q in(X(1050,520),X(1400,800),X(1750,1040))]; say('BLEEUGH',X(1480,720),X(450,760),t,.35,z=X(120,104),tail=X((-110,60),(-30,50)),col=GRN); say('Off to a great start.',X(1330,540),X(210,480),t,1.1,z=X(72,70),tail=(0,10))
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T):
    u=eio(t/(d*.95)); E=mapshot('A',[(R1,u,(255,236,120))],lerp(1.05,X(1.7,1.5),u),(lerp(G.W*.4,G.W*.86,u),G.H*.46),[(NY,'New York',X(150,150),X(64,64)),(SO,'England',X(-40,-150),-40),(AM,'France',X(80,-90),X(70,96))]); steamer(E[0][0],E[0][1]+8,X(.17,.17),T,smoke=0) if u<.84 else 0; S.title('ENGLAND',t,rel('e1','England')-.1,rel('e1','Then')-.05,WH); S.title('FRANCE',t,rel('e1','France')-.1,99,WH)
@shot('e1','And',-.03)
def e1b(t,d,T):
    b=rel('e1','Jules'); S.bg('verne',z=1.08); ff('verne',1330,770,.88,.86,1040,1540,yaw=-.45,look=(-.8,0),mth='grin',eyes=1.05,hl=(-230,10),al=170,hr=(160,-20) if t>b else (130,230)); ff('nellie',570,290,.86,.86,1040,1540,yaw=.5,look=(.8,0),mth='grin',eyes=1.15,**BAGR,hold_r=hb(.6),hl=(-120,120)); S.title('JULES VERNE',t,b-.05,99,YEL,z=X(150,134))
@shot('e2',cap=True)
def e2(t,d,T):
    b=rel('e2','applaud',-.15); q=abs(math.sin(T*13))*110 if t>b else 0; S.bg('verne',z=1.4,blur=5); cu('verne',X(1300,540),540,50,90,yaw=-.15,look=(-.3,0),talk=tp(),mth='grin',eyes=1.,up=.4,hl=(-40-q,-10) if t>b else (-120,110),hr=(40+q,-10) if t>b else (235,-205),pr='open' if t>b else 'point',al=-60 if t>b else None,ar=-120 if t>b else -80); S.title('79 DAYS',t,rel('e2','seventy-nine'),b,YEL,z=X(180,170),x=X(480,540),y=X(480,470)); say('Clap clap clap',X(430,540),X(420,440),t,b+.1,z=X(90,96),tail=X((180,50),(0,40)))
@shot('e3')
def e3(t,d,T):
    b=rel('e3','And'); S.bg('verne' if t>=b else 'rayr',z=1.1)
    if t<b: clock(X(960,540),X(610,980),X(330,330),T*2.2,T*20); S.title('A DEADLINE',t,.2,99,WH,z=X(150,140))
    else: v=t-b; ff('verne',960,540,.92,.96,1050,1570,yaw=.1*math.sin(T*6),mth='grin',eyes=1.15,up=.7,hl=(-190,-190+40*math.sin(T*12)),hr=(190,-190-40*math.sin(T*12)),al=-110,ar=-70,pl='fist',pr='fist',hold_l=lambda a,c_,e:(line([(a,c_+40),(a,c_-190)],12),shp(sm([(a,c_-190),(a+90,c_-210),(a+190,c_-180),(a+190,c_-70),(a+90,c_-100),(a,c_-80)]),(214,60,66),7,.08),text('NELLIE!',a+96,c_-122,40,WH,'head')) if False else None); stick('GO NELLIE!',X(960,540),X(850,1290),-3+4*math.sin(T*6),pop(v,.05),(214,60,66),WH,z=X(120,110)); S.title('AND A FAN',t,b,99,YEL,z=X(150,140))
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T):
    W_=[('Italy',BR,0,-40),('Egypt',PS,X(-40,0),X(74,-40)),('Ceylon',CO,X(-20,-30),X(-44,-44))]; g=rel('f1','Ship'); u=eio(t/max(.1,g))*.72+.28*eio((t-g)/1.0); E=mapshot('B',[(R2,u,(255,236,120))],1.06,(G.W*.5,G.H*.5),[(p,n if t>rel('f1',n)-.1 else None,dx,dy) for n,p,dx,dy in W_]); steamer(E[0][0],E[0][1]+8,X(.17,.17),T,smoke=0); S.title('SHIP AFTER SHIP',t,g,99,YEL,z=X(140,112))
@shot('f1','in',-.35)
def f1b(t,d,T):
    b=rel('f1','she'); S.bg('sing',z=1.10,**drift(t,d,30)); u=eo(t/1.6); x=X(lerp(100,760,u),lerp(60,420,u)); ff('nellie',lerp(100,760,u),lerp(60,420,u),.84,.86,1020,1540,yaw=.6 if t<b+.3 else .3,look=(.7,0) if t<b+.3 else (.9,.4),walk=T*1.8 if t<1.3 else None,mth='smile' if t<b+.4 else 'o',eyes=1. if t<b+.4 else 1.35,up=.8*(t>b+.4),**BAGR,hold_r=hb(.6)); trunk(X(1420,850),X(1020,1530),X(1.0,.9),(196,140,86)); r=rng(2); q=T*6; [G.c.drawCircle(X(1420,850)+a*18,X(840,1370)-10,9,P(IN)) for a in(-1,1) if t>b+.6 and (T*1.3)%1>.1]; S.title('SINGAPORE',t,.1,b,YEL,z=X(150,136)); S.title('MID-RACE...',t,b+.3,99,WH,z=X(140,126))
@shot('f2',cap=True)
def f2(t,d,T):
    b=rel('f2','monkey',-.12); S.bg('sing',z=1.4,blur=5); e=spring(t-.45,1.9,4.2) if t>.45 else 0; x,y=X(960,540),X(1010,1480); t>.45 and mk(x,y-X(150,150)+X(500,520)*(1-min(1.12,e)),X(2.2,2.2),T,(0,0),'grin','wave'); trunk(x,y+X(130,160),X(2.2,2.0),(196,140,86)); S.title('A MONKEY',t,b,99,YEL,z=X(170,156)); say('Hi.',X(1500,830),X(480,700),t,b+.35,z=X(110,100),tail=X((-150,60),(-60,60)))
@shot('f3')
def f3(t,d,T):
    S.bg('rayy',z=1.1); W_=[rel('f3',w) for w in('bag','dress','monkey')]
    for i,a in enumerate(W_):
        k=pop(t,a-.12)
        if k<=.02: continue
        x,y=X((400,960,1520)[i],540),X(600,(620,925,1230)[i])
        with at(x,y,k*X(1.,.70),(-4,2,4)[i]+2*math.sin(T*3+i)): card(0,0,470,430 if G.H>G.W else 560); [lambda:bag(0,140,1.15),lambda:(shp(sm([(-50,-170),(50,-170),(74,-80),(46,-10),(150,170),(0,186),(-150,170),(-46,-10),(-74,-80)]),BLUE,8,.12),shp(rr(-50,-20,100,20,8),(255,236,220),5,.1)),lambda:mk(-6,170,.98,T,(0,0),'grin','wave')][i]()
    S.title('TRAVELING LIGHT-ISH',t,W_[2]+.35,99,WH,z=X(120,88),y=X(180,340))
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): S.bg('hk',z=1.06,**drift(t,d,24)); y=X(840,1290); swell(y-40,(110,120,166),5,8,T); steamer(X(lerp(500,900,eo(t/2)),lerp(330,540,eo(t/2))),y,X(1.0,.76),T,fun=(230,90,70)); sea2(y+30,((84,104,154),(70,88,138)),n=2); S.title('HONG KONG',t,.2,99,YEL,z=X(160,140))
@shot('g1','She',-.03)
def g1b(t,d,T): S.bg('ofc',z=1.08); u=eo(t/1.5); ff('nellie',lerp(-60,900,u),lerp(-40,520,u),.92,.92,1040,1560,yaw=.55 if t<1.4 else .1,walk=T*1.8 if t<1.3 else None,mth='grin',eyes=.95,brow=-.3,look=(.5,0),up=.4,**BAGR,hold_r=hb(.62),hl=(-200,-60) if t>1.3 else (-60,120),al=-120); mk(X(lerp(-420,520,u),lerp(-300,190,u)),X(1040,1590)-X(40,40)*abs(math.sin(T*7))*(t<1.4),X(.85,.80),T,(.6,0),'grin','sit'); S.title('FEELING GREAT',t,.6,99,GRN,z=X(140,122))
def counter(y): shp(rr(-60,y,G.W+120,X(56,60),6),(196,120,74),9,.06); shp(rr(-60,y+X(56,60),G.W+120,G.H,0),(150,80,62),9,0); [shp(rr(G.W*(i+.12)/X(4,2),y+X(100,110),G.W*.76/X(4,2),X(400,600),6),(130,66,56),7,0) for i in range(X(4,2))]
@shot('g2',cap=False)
def g2(t,d,T): b=rel('g2','race'); S.bg('ofc',z=1.32,x=-60,blur=4); man('clerk',X(960,540),X(1470,1960),X(1.30,1.40),T,yaw=.1,look=(.2,0),talk=tp(),mth='flat',eyes=1.1,up=.6,legs=False,hl=(-150,120),hr=(200,-40),ar=-60); counter(X(880,1390)); say(X("Aren't you|having a|RACE?","Aren't you|having a RACE?"),X(1560,540),X(560,530),t,.1,z=X(108,104),tail=X((-220,-40),(0,50)))
@shot('g3',cap=False)
def g3(t,d,T): b=rel('g3','Time'); S.bg('ofc',z=1.36,x=60,blur=4); cu('nellie',900,540,40,60,yaw=.2,look=(.4,0),talk=tp(),mth='grin',eyes=.95,brow=-.4,hr=(235,-195) if t>.7 else (120,120),pr='point',ar=-80,hl=(-120,120)); say("Yes. I'm racing|with TIME." if t>b-.35 else 'Yes.',X(1500,540),X(430,480),t,0,z=X(96,104),tail=X((-190,60),(0,50)),col=YEL)
@shot('g4',cap=False)
def g4(t,d,T): b=rel('g4','I'); S.bg('ofc',z=1.32+.05*t/d,x=-60,blur=4); man('clerk',X(960,540),X(1470,1960),X(1.30,1.40),T,yaw=0,look=(0,0) if t>b else (.5,-.6),talk=tp(),mth='flat',eyes=1.05,up=.3,legs=False,hl=(-140,110),hr=(140,110),tilt=6*eio((t-b)/.3)); counter(X(880,1390)); say('Time?' if t<b else X("I don't think|that's HER|name.","I don't think|that's HER name."),X(1550,540),X(560,530),t,0 if t<b else b,z=X(130,140) if t<b else X(104,100),tail=X((-220,-20),(0,50)))
@shot('g4','name',.42,cap=False)
def g4b(t,d,T): S.bg('ofc',z=1.5,x=60,blur=6); cu('nellie',960,540,-10,40,s=1.06,yaw=0,look=(0,0),mth='flat',eyes=1.5,blink=False,breath=.1,up=.9)
@shot('g5')
def g5(t,d,T): b=rel('g5','She'); S.bg('rayp',z=1.1); e=back(t/.35); ff('liz',960,540,.92*max(.05,e),.98*max(.05,e),1050,1560,yaw=.25,look=(.3,0),mth='smirk',eyes=.9,brow=-.2,hr=(170,-10) if t<b else (120,60),hl=(-150,60) if t<b else (-90,60),pl='fist',al=30,hold_r=None if t<b else lambda a,b_,c_:tube([(a+10,b_+30),(a+46,b_-100)],13,(255,206,80),6),held=None if t<b else lambda a,b_:shp(rr(-110,-520,180,120,6),(255,250,234),7,.05)); S.title('ELIZABETH BISLAND',t,.1,b,YEL,z=X(140,100)); S.title('MAGAZINE WRITER',t,b,99,WH,z=X(140,108))
@shot('g5','And',-.03)
def g5b(t,d,T): b=rel('g5',"let's",-.05); S.bg('room',z=1.3,blur=5); cu('mag',X(1380,540),540,60,80,yaw=0,look=(.6*math.sin(T*5),.8) if t<b else (0,0),mth='flat' if t<b else 'grin',talk=tp()*(t>b),eyes=1.1,up=.6*(t>b),brow=-.5*(t>b),hl=(-170,90),hr=(170,90) if t<b else (240,-190),pl='fist',pr='fist' if t<b else 'point',ar=None if t<b else -80,held=(lambda a,b_:paper(0,X(-452,-350),X(300,330),1,0,'BLY GOES|AROUND!',None,'THE WORLD')) if t<b else None); S.title("LET'S BEAT HER",t,b,99,RED,z=X(140,120),x=X(540,540),y=X(520,470))
@shot('g6')
def g6(t,d,T): S.bg('room',z=1.1); u=T*2.2; ff('liz',X(960,540)+math.sin(u)*X(330,160),540+math.sin(u)*160,.86,.86,1040,1550,yaw=.6*math.cos(u),walk=T*2.2,run=True,mth='teeth',eyes=1.35,brow=.9,sweat=True,hl=(-190,-170),hr=(190,-170),al=-110,ar=-70); trunk(X(1520,860),X(1010,1540),X(1.1,.80),(120,150,170)); r=rng(3); [shp(ell(X(1520,860)-X(700,500)*w+20*i,X(850,1400)-X(560,520)*math.sin(w*3.1),50,24),((226,100,130),(255,226,130),(120,196,206))[i%3],7,.1) for i in range(5) for w in[(t*.9+i*.2)%1]]; clock(X(330,200),X(300,560),X(140,120),T*.8,T*9.6); S.title('6 HOURS TO PACK',t,.35,99,YEL,z=X(140,112))
@shot('g7',cap=False)
def g7(t,d,T):
    S.bg('verne',z=1.34,blur=5); cu('liz',900,540,40,40,yaw=-.1,look=(0,0),talk=tp(),mth='flat',eyes=1.35,up=1,brow=.8,hl=(-110,40),hr=(170,-10),pr='open',ar=-10,hold_r=lambda a,b,c_:None,held=lambda a,b:(shp(ell(b[0]+40,b[1]-34,150,30),(226,230,236),7,.1),shp(sm([(b[0]-60,b[1]-50),(b[0]-50,b[1]-130),(b[0]+40,b[1]-160),(b[0]+130,b[1]-120),(b[0]+140,b[1]-50)]),(206,130,66),7,.16,True),tube([(b[0]+110,b[1]-100),(b[0]+190,b[1]-150)],26,(226,170,110),6))); say(X('I have|DINNER GUESTS!','I have|DINNER GUESTS!'),X(1500,540),X(430,440),t,.1,z=X(98,104),tail=X((-210,20),(0,50)))
@shot('g8')
def g8(t,d,T):
    b=rel('g8','Going'); E=mapshot('W',[(R1[:5]+[(16,38),PS,(43,13),CO,SI,HK],eio(t/(d*.9)),(255,226,90)),([NY,(-100,41),X((-122,38),(-92,40)),X((-150,33),(-93,40))],eio(t/(d*.45)),(255,130,190))]+([([X((190,34),(134,33)),X((150,34),(130,31)),(122,26),HK],eio((t-d*.45)/(d*.45)),(255,130,190))] if t>d*.45 else []),1.02,None,[(NY,'New York',X(0,130),X(-34,80)),(HK,'',0,0)]); stick('NELLIE',X(700,470),X(620,760),-4,pop(t,.3),(255,226,90),z=X(60,54)); stick('ELIZABETH',X(230,240),X(560,1080),4,pop(t,.6),(255,150,200),z=X(60,54)); S.title('SAME DAY. OPPOSITE WAY.',t,.35,99,WH,z=X(120,80))
@shot('g8','And',-.03)
def g8b(t,d,T): S.bg('liner',z=1.12,y=10*math.sin(T*1.7)); ff('nellie',760,400,.88,.90,1040,1560,yaw=.2,look=(.4,-.4),mth='smile',eyes=.8,hl=(-190,-130),al=-110,hr=(130,220)); mk(X(1240,800),X(1040,1560),X(1.05,1.0),T,(-.5,0),'smile','sit'); S.title('NOBODY TOLD NELLIE',t,.05,99,RED,z=X(140,96),y=X(190,400)); say('Lovely day!',X(400,300),X(420,560),t,.3,z=X(86,78),tail=X((190,50),(50,60)))
@shot('g9',cap=False)
def g9(t,d,T): b=rel('g9','She',.0); g=[tt for w,tt in S.K['g9'] if w.startswith('She')][-1]-S.T0; S.bg('ofc',z=1.36,x=-60,blur=4); man('clerk',X(960,540),X(1470,1960),X(1.30,1.40),T,yaw=0,look=(0,0),talk=tp(),mth='flat' if t<g else 'smirk',eyes=.95,legs=False,hl=(-140,110),hr=(230,-190) if t<g else (140,110),pr='point' if t<g else 'open',ar=-80 if t<g else None,up=.4); counter(X(880,1390)); say('She left|3 DAYS ago.' if t<g else X("She's going|to WIN.","She's going|to WIN."),X(1550,540),X(560,500),t,0 if t<g else g,z=X(112,108),tail=X((-220,-20),(0,50)),col=WH if t<g else RED)
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T):
    b=rel('h1','Because'); S.bg('hk',z=1.12); yy=X(900,1380); shp(rr(-60,yy,G.W+120,900,0),(176,120,84),9,0); [line([(G.W*i/8,yy),(G.W*i/8,G.H)],6,(126,82,66)) for i in range(9)]; x,y=X(420,400),X(1040,1590); bag(x,y,X(1.15,1.15),0,.1); man('nellie',x,y-X(215,215)+X(60,60),X(.68,.84),T,yaw=.25,look=(.7,-.2) if t<b else (0,0),mth='flat',eyes=.62,brow=.3,hl=(-60,-60),pl='fist',al=-80,hr=(110,120),legs=False,nod=.2); mk(X(860,720),X(1040,1600),X(.95,.85),T,(-.6,-.3),'flat','shrug' if (T*.7)%1<.5 else 'sit'); x2,y2=X(1530,860),X(1040,1500); tube([(x2,y2),(x2,y2-X(560,620))],22,(130,84,66),8)
    with at(x2,y2-X(560,620),X(1.,.84),3): card(0,0,430,270); text('NEXT SHIP',0,-44,72,IN,'head'); text('DEC. 28' if t>b else '...',0,70,96,(206,46,50),'head')
    S.title('STUCK',t,rel('h1','stuck',-.1),b+.3,RED,z=X(180,170),x=X(1200,540)); S.title('NEXT SHIP: NOT TODAY',t,b+.3,99,WH,z=X(110,86),x=X(1220,540),mw=X(1280,920))
@shot('h2')
def h2(t,d,T): S.bg('hk',z=1.36,blur=6); w=(math.sin(T*31)>.4)*(t>1.0); cu('nellie',960,540,20,60,yaw=0,look=(0,0),talk=tp(),mth='teeth',eyes=1.0-.30*w,brow=-.2,hl=(-90,110),hr=(90,110),breath=.4,sweat=t>1.); say('Not racing.',X(1530,540),X(430,440),t,.15,z=X(108,120),tail=X((-190,40),(0,50)))
@shot('h3')
def h3(t,d,T):
    S.bg('atl',z=1.1); y=X(800,1180); x=X(1200,680)+X(50,34)*t; steamer(x,y,X(.98,.70),T*1.4,fun=(230,90,70),smoke=1); nx=x-X(660,470); c=G.c; c.save(); c.clipRect(R(-50,-50,G.W+100,y+X(60,70))); man('nellie',nx,y+X(300,290),X(.72,.72),T,yaw=.65,lean=18+4*math.sin(T*12),look=(.8,0),mth='teeth',brow=-1,eyes=.9,hl=(190,-20),hr=(230,10),al=0,ar=0,sweat=True,walk=T*2.4); c.restore(); [c.drawCircle(nx-X(150,130)+40*math.cos(i*2+T*9),y+X(30,40)-abs(math.sin(T*9+i))*X(120,110),20,P((240,250,252),220)) for i in range(7)]; sea2(y+X(44,54),n=3,dy=X(90,130)); S.title('SURE, NELLIE.',t,.1,99,YEL,z=X(160,132)); say('FASTER!',nx,X(300,640),t,.45,z=X(92,86),tail=(20,60))
# ------------------------------------------------------------ I
@shot('i1')
def i1(t,d,T): S.bg('atl',z=1.06,**drift(t,d,30)); y=X(800,1200); steamer(X(lerp(500,1000,t/d),lerp(330,600,t/d)),y,X(1.0,.76),T,fun=(230,90,70),name='OCEANIC',n=1); sea2(y+30,n=3,dy=X(90,130)); S.title('THE PACIFIC',t,.3,99,YEL,z=X(150,136))
def poem(x,y,k,n=99):
    with at(x,y,k,-1): shp(rr(-420,-160,840,320,10),(44,50,72),10,.05); q=["FOR NELLIE BLY,","WE'LL WIN OR DIE."]; m=int(n); text(q[0][:m],0,-26,104,(255,250,236),'head',mw=760); m>15 and text(q[1][:m-15],0,96,104,(255,214,90),'head',mw=760)
@shot('i1','And',-.03)
def i1b(t,d,T): S.bg('eng',z=1.08); poem(X(1160,540),X(330,560),X(1.0,.92),t*11); ff('chief',X(520,400),320,.88,.90,1040,1560,yaw=.6,look=(.8,-.7),mth='smile',hr=X((290,-200+26*math.sin(T*9)),(160+60*math.sin(T*5),-330)),pr='fist',ar=X(-30,-80),hl=(-120,120),hold_r=lambda a,b,c_:(tube([(a,b),(a+60,b-70)],15,(196,134,80),6),shp(ell(a+72,b-84,24,18),WH,6,.1)),up=.4)
@shot('i2',cap=False)
def i2(t,d,T): S.bg('eng',z=1.3,blur=4,x=6*math.sin(T*30)); poem(X(960,540),X(210,480),X(.86,.92)); man('chief',X(960,540),X(1560,1980),X(1.15,1.36),T,yaw=0,look=(0,0),talk=tp(),mth='big',brow=-.8,eyes=1.15,hl=(-120,100),hr=(270,-60+20*math.sin(T*9)),pr='fist',ar=-70,legs=False)
@shot('i3')
def i3(t,d,T): b=rel('i3','great'); S.bg('atl',z=1.08,**drift(t,d,50)); y=X(780,1180); steamer(X(960,540),y,X(1.0,.76),T,fun=(230,90,70),n=1); sea2(y+30,n=3,dy=X(90,130)); S.title('2 GREAT DAYS',t,.4,99,GRN,z=X(150,132))
@shot('i3','And',-.03,grade=None)
def i3b(t,d,T):
    S.bg('storm',z=1.12,x=30*math.sin(T*2)); fl=int(T*6)%7==0; fl and shp(poly((X(1500,820),0),(X(1380,700),X(220,420)),(X(1450,770),X(210,410)),(X(1350,680),X(420,700)),(X(1560,880),X(170,360)),(X(1480,800),X(180,370)),(X(1570,890),0)),(255,240,150),7,0); y=X(690,1120); bwave(y-20,(60,112,156),T,X(60,56),1)
    with at(X(960,540),y+X(40,36)*math.sin(T*2.1),1,13*math.sin(T*1.8)): steamer(0,0,X(.90,.72),T,fun=(230,90,70),n=1,roll=0)
    bwave(y+X(60,70),(46,92,138),T*1.2,X(74,66),3); bwave(y+X(200,260),(36,74,120),T*1.4,X(80,70),5); S.over.insert(0,lambda:rain_(T,130)); S.title('HUGE STORM',t,.3,99,WH,z=X(170,150),r=4*math.sin(T*3))
@shot('i3','sailors',-.25)
def i3c(t,d,T): b=rel('i3','who'); S.bg('wetdeck',z=1.14,y=20*math.sin(T*2)); [ff(q,xw,xt,.88,.84,1050,1540+i*40,yaw=.35 if t<b else .55,look=(.2,0) if t<b else (.9,.4),mth='flat' if t<b else 'teeth',brow=-.9,eyes=.8,lean=5*math.sin(T*2)) for i,(q,xw,xt) in enumerate((('salt',420,210),('salt2',840,480)))]; mk(X(1430,830),X(1040,1560),X(1.25,1.15),T,(-.7,0) if t>b else (.5,-.4),'smile' if t<b else 'o','sit',eyes=1. if t<b else 1.2); S.over.insert(0,lambda:rain_(T,80)); say('Who, me?',X(1430,760),X(650,980),t,b+.35,z=X(90,80),tail=X((0,40),(40,40)))
@shot('i4',cap=False)
def i4(t,d,T): S.bg('wetdeck',z=1.34,blur=4,x=8*math.sin(T*24)); cu('salt',900,540,50,80,yaw=.3,look=(.6,.2),talk=tp(),mth='big',brow=-1,eyes=1.3,hr=(320,-50),pr='point',ar=-5,hl=(-140,100)); S.over.insert(0,lambda:rain_(T,80)); say("It's the|MONKEY!",X(1480,540),X(470,470),t,.0,z=X(126,136),tail=X((-200,40),(0,40)),col=YEL)
@shot('i5')
def i5(t,d,T): S.bg('storm',z=1.25,blur=3); x,y=X(960,540),X(1010,1500); glow(x,y-300,X(520,480),(200,220,255),150); mk(x,y,X(2.0,1.9),T,(math.sin(T*2),0),'smile','sit',up=.4); [shp(poly((x+q*X(480,340)+20,y-X(620,600)),(x+q*X(480,340)-40,y-X(440,420)),(x+q*X(480,340)+4,y-X(446,426)),(x+q*X(480,340)-20,y-X(280,260)),(x+q*X(480,340)+70,y-X(480,460)),(x+q*X(480,340)+30,y-X(474,454))),(255,226,80),7,0) for q in(-1,1) if int(T*6)%3]; S.title('BAD LUCK',t,.5,99,RED,z=X(170,156))
@shot('i5','And',-.03)
def i5b(t,d,T):
    b=rel('i5','hundred'); S.bg('wetdeck',z=1.2,blur=3); x,y=X(840,440),X(1020,1400); sack(X(1430,830),y,X(1.7,1.35),8); [G.c.drawCircle(x+X(160,140)+i*36,y-X(330,300)+10*math.sin(T*9+i*2),12-i,P((226,220,212),230)) for i in range(6)]; mk(x,y,X(2.0,1.8),T,(.6,.1),'o' if int(T*7)%2 else 'grin','hold',eyes=1.1); ell_=1; S.title('ATE 100 LB OF CEMENT',t,b,99,YEL,z=X(124,84)); say('Crunchy.',X(1420,740),X(430,820),t,b+.55,z=X(90,80),tail=X((-180,80),(-60,90)))
@shot('i5','washed',-.2)
def i5c(t,d,T): S.bg('wetdeck',z=1.2,blur=3,x=40); x,y=X(860,460),X(1020,1400); mk(x,y,X(2.0,1.8),T,(.7,-.5),'o','wave',eyes=.9); bottle(x+X(330,280),y-X(420,380)+8*math.sin(T*5),X(1.7,1.5),-70); sack(X(1540,900),y+10,X(1.2,.9),70); S.title('AND SOME LAMP OIL',t,.1,99,YEL,z=X(130,92)); say('Burp.',X(400,300),X(420,760),t,.75,z=X(96,86),tail=X((190,70),(60,90)))
@shot('i6')
def i6(t,d,T): S.bg('wetdeck',z=1.12,x=-60+80*t,y=14*math.sin(T*2)); u=t/d; mk(X(lerp(1100,1560,u),lerp(660,900,u)),X(1000,1520)-X(90,80)*abs(math.sin(T*8)),X(1.0,.95),T,(-.8,0),'o','shrug',eyes=1.3); [ff(q,X(xw,xt)+X(330,200)*u,X(xw,xt)+X(330,200)*u,.84,.80,1040,1520+i*40,yaw=.65,walk=T*2.3+i*.3,run=True,lean=12,mth='big',brow=-.9,look=(.9,.3),hl=(170,-20),hr=(230,-50),al=0,ar=0) for i,(q,xw,xt) in enumerate((('salt2',180,60),('salt',560,310)))]; S.over.insert(0,lambda:rain_(T,80)); S.title('OVERBOARD!',t,.3,99,RED,z=X(170,140))
@shot('i6','But',-.03)
def i6b(t,d,T): b=rel('i6','And',-.05); S.bg('liner' if False else 'wetdeck',z=1.12); [ff(q,xw,xt,.90,.88,1050,1540+i*30,yaw=(.25,-.25)[i],look=(0,0),mth=('smile','grin')[i],eyes=1. if t<b+.6 else 1.35,up=.6*(t>b+.6),hl=(-40,60),hr=(40,60),pl='open',pr='open',al=-50,ar=-130) for i,(q,xw,xt) in enumerate((('rev',690,320),('rev2',1230,760)))]; S.title('ALSO BAD LUCK: MINISTERS',t,.4,b,YEL,z=X(112,78)); S.title('UH OH.',t,b,99,WH,z=X(170,160),y=X(190,380)); say('Good evening.',X(330,300),X(520,600),t,b+.3,z=X(84,78),tail=X((190,50),(0,60)))
@shot('i7',cap=True)
def i7(t,d,T): b=rel('i7','Then'); S.bg('wetdeck',z=1.34,blur=4); cu('nellie',X(860,470),470,50,60,yaw=-.2,look=(-.5,0),talk=tp(),mth='flat',brow=-.8,eyes=.8,hl=(-300,-50) if t<b else (-90,100),pl='point',al=185 if t<b else None,hr=(120,120)); mk(X(1420,850),X(1010,1560),X(1.6,1.25),T,(-.6,-.2),'smirk' if False else 'smile','sit',eyes=.8); say('Them first.',X(330,380),X(440,470),t,.3,b,z=X(110,120),tail=X((170,60),(0,50))); say("Then we'll talk.",X(400,440),X(440,470),t,b,z=X(84,96),tail=X((170,60),(0,50)))
@shot('i8')
def i8(t,d,T): S.bg('liner',z=1.2); x,y=X(960,540),X(1010,1510); trunk(x,y+X(60,90),X(1.7,1.6),(206,96,80)); mk(x,y-X(230,190),X(1.55,1.55),T,(0,0),'grin','sit',eyes=.55)
# ------------------------------------------------------------ J
@shot('j1')
def j1(t,d,T): b=rel('j1',"She's"); M=mp('C')[0]; a=M.xy(*SF); z=X(2.0,1.7)-.2*t/d; mapshot('C',[(RT,.004,(255,236,120))],z,a,[(SF,'San Francisco',X(300,250),-20)]); S.title('2 DAYS LATE',t,b,99,RED,z=X(160,146))
@shot('j1','And',-.03)
def j1b(t,d,T):
    S.bg('snow',z=1.08); y=X(1010,1500); train(X(1010,640),y,X(1.0,.62),T,sp=0,steam=.35); [shp(sm([(X(1010,640)+a*X(1.,.62),y+90),(X(1010,640)+(a+60)*X(1.,.62),y-h*X(1.,.62)),(X(1010,640)+(a+240)*X(1.,.62),y-(h+50)*X(1.,.62)),(X(1010,640)+(a+430)*X(1.,.62),y-(h-20)*X(1.,.62)),(X(1010,640)+(a+520)*X(1.,.62),y+90)]),WH,8,.05) for a,h in((-1000,130),(-640,190),(-260,150),(80,230),(420,170))]; shp(rr(-60,y+20,G.W+120,700,0),(246,250,255),0,0); S.over.insert(0,lambda:snowfall(T,110)); S.title('BURIED FOR A WEEK',t,.3,99,WH,z=X(140,104)); say('Choo?',X(1500,860),X(440,1060),t,.7,z=X(90,80),tail=X((40,60),(30,60)))
def winN(x,y): man('nellie',x,y+330,.42,S.now,yaw=.3,mth='grin',legs=False,look=(.4,0))
@shot('j2')
def j2(t,d,T): b=rel('j2','and'); u=eio((t-b+.2)/2.2)*.97; E=mapshot('C',[(RT,u,(255,236,120))],1.06,None,[(SF,'San Francisco',X(120,190),-44),(CH,'Chicago' if t>b+.8 else None,X(0,-40),-44)]); a=mp('C')[0].xy(-113,42.5); [G.c.drawCircle(a[0]+q*X(60,40),a[1]+p*X(44,40),X(56,44),P((250,252,255),225)) for q,p in((-2,0),(-1,-1),(0,0),(1,-.6),(2,0),(-1,1),(1,.8),(0,-1.4),(3,.5))]; text('SNOW',a[0]+X(26,18),a[1]+22,X(76,60),(90,120,190),'head'); train(E[0][0],E[0][1]+8,X(.15,.13),T,steam=.6); S.title('THEIR OWN TRAIN',t,.2,b,YEL,z=X(140,112)); S.title('AROUND THE SNOW',t,b,99,WH,z=X(140,112))
@shot('j2','Almost',-.03)
def j2b(t,d,T): b=rel('j2','sixty-nine',-.1); S.bg('mesa',z=1.14,x=(-70+90*t)); y=X(980,1420); rails(y); train(X(lerp(860,1060,t/d),lerp(600,480,t/d)),y,X(1.05,.70),T,win=winN,wave=3,sp=11); [line([((a-T*1500)%(G.W+400)-200,y-b_),((a-T*1500)%(G.W+400)-20,y-b_)],10,WH,a=170) for a,b_ in((100,520),(900,430),(1500,560),(500,120))]; S.title('2,577 MILES',t,.05,b,YEL,z=X(160,140)); S.title('69 HOURS',t,b,99,WH,z=X(180,160))
@shot('j3')
def j3(t,d,T): S.bg('mesa',z=1.1,x=40*t); y=X(850,1240); rails(y); train(X(1960,1100)-X(700,420)*(1-t/d)*1-X(500,200),y,X(.86,.62),T,win=winN,wave=3); [ff(q,xw,xt,.60,.62,1060+i%2*26,1580+i%2*60,yaw=.3,look=(.4,-.4),mth='grin',eyes=1.15,hl=(-190,-190+50*math.sin(T*10+i)),hr=(190,-190-50*math.sin(T*10+i)),al=-110,ar=-70) for i,(q,xw,xt) in enumerate((('tex',300,160),('may',640,400),('newsie',1000,640),('joe',1360,890),('seam',1700,2000)))]; say('NELLIE!',X(640,420),X(300,560),t,.25,z=X(130,120),tail=(0,60),col=YEL)
@shot('j3','And',-.03)
def j3b(t,d,T): S.bg('street',z=1.12); G_=[('joe',400,200,'3:20!'),('seam',960,540,'4:15!'),('newsie',1520,880,'3:52!')]; [ff(q,xw,xt,.80,.78,1030+i%2*20,1520+i%2*40,yaw=(.3,0,-.3)[i],look=((.5,0),(0,0),(-.5,0))[i],mth='big' if (T*1.5+i*.33)%1<.4 else 'grin',eyes=1.2,up=.5,brow=-.2,hr=(190,-180),pr='point',ar=-75,hl=(-120,120)) for i,(q,xw,xt,_) in enumerate(G_)]; [stick(q,X(xw,(250,540,830)[i]),X((290,370,290)[i],(560,690,560)[i]),(-5,3,5)[i],pop(t,.35+i*.4),z=X(90,70)) for i,(_,xw,xt,q) in enumerate(G_)]; S.title('GUESS THE MINUTE',t,.1,99,YEL,z=X(120,104),y=X(150,420))
@shot('j4')
def j4(t,d,T): S.bg('england',z=1.2-.08*t/d); shadowlady(X(1300,720),X(960,1480),X(.62,.66),(56,56,96)); S.over.insert(0,lambda:rain_(T,70)); S.title("WHERE'S ELIZABETH?",t,.05,99,PK,z=X(140,100))
# ------------------------------------------------------------ K
@shot('k1')
def k1(t,d,T): S.bg('england',z=1.1); u=eo(t/1.4); ff('liz',lerp(-60,800,u),lerp(-60,460,u),.86,.88,1040,1560,yaw=.6,walk=T*2.2 if t<1.3 else None,run=True,look=(.9,-.1),mth='teeth' if t<1.3 else 'smile',eyes=1.2,brow=.3,hr=(150,190),pr='fist',ar=90,hl=(-60,120),hold_r=lambda a,b,c_:(line([(a,b),(a,b+50)],8),shp(rr(a-70,b+50,140,110,30),(250,170,190),7,.12))); S.title('ENGLAND',t,.2,99,WH,z=X(150,140)); S.over.insert(0,lambda:rain_(T,60))
@shot('k1','All',-.03)
def k1b(t,d,T): b=rel('k1','And'); S.bg('england',z=1.08,x=-30); y=X(800,1200); steamer(X(1080,560),y,X(1.05,.80),T,hull=(250,246,236),fun=(255,206,80),n=2); swell(y+26,(90,128,142),7,6,T); yy=X(900,1330); shp(rr(-60,yy,G.W+120,900,0),(150,142,146),9,0); S.title('THE FAST SHIP',t,.4,b,YEL,z=X(150,128)); S.title('PAID TO WAIT',t,b+.3,99,GRN,z=X(150,132)); t>b and stick('$$$',X(1080,560),X(560,960),-6,pop(t,b+.5),(150,236,130),z=X(110,100)); ff('liz',300,190,.56,.58,1060,1600,yaw=.55,look=(.8,-.3),mth='grin',eyes=1.1,hr=(190,-190+30*math.sin(T*9)),ar=-70)
@shot('k2')
def k2(t,d,T): b=rel('k2','gone',-.1); S.bg('england',z=1.16,x=30); ff('shady',560,290,.94,.90,1060,1560,yaw=.5,look=(.8,0),mth='flat',talk=tp(),eyes=.6,hr=(250,-20),ar=-30); ff('liz',1370,800,.90,.88,1060,1560,yaw=-.45,look=(-.8,0),mth='smile' if t<b else 'gasp',eyes=1. if t<b else 1.45,brow=.9*(t>b),up=.9*(t>b),hl=(-120,120) if t<b else (-150,-120),hr=(130,220) if t<b else (150,-120),al=None if t<b else -110,ar=None if t<b else -70); S.over.insert(0,lambda:rain_(T,60)); say('She already left.',X(520,300),X(230,520),t,b-.3,z=X(88,76),tail=X((60,50),(60,60)))
@shot('k2','And',-.03,grade='night')
def k2b(t,d,T): b=rel('k2','nobody'); g=rel('k2','lie',-.15); S.bg('england',z=1.34,blur=5); cu('shady',X(1330,540),540,40,60,yaw=lerp(.7,0,eio((t-b)/.5)),look=(0,0),mth='flat' if t<g else 'smirk',eyes=.5,brow=-.5,hl=(-120,120),hr=(120,120)); S.title('WAS IT A LIE?',t,g,99,YEL,z=X(140,132),x=X(520,540),y=X(760,470)); [big('?',X(520,540)+q*X(200,340),X(480,760)+30*math.sin(T*2+q),X(300,240),CY,None,q*12) for q in(-1,1) if t>b]
@shot('k3',grade=None)
def k3(t,d,T):
    b=rel('k3','January',-.15); S.bg('storm',z=1.1,x=20*t); y=X(760,1160); bwave(y-20,(60,112,156),T*.8,X(40,40),1)
    def cr(): man('liz',20,-150,.26,T,yaw=.2,mth='wobble',eyes=1.1,brow=.8,hl=(-60,60),hr=(60,60),shiver=4)
    with at(X(960,540)+12*t,y+X(26,26)*math.sin(T*1.7),1,7*math.sin(T*1.5)): steamer(0,0,X(1.0,.78),T,fun=(170,120,100),hull=(120,96,96),n=1,roll=0,crew=cr)
    bwave(y+X(66,76),(46,92,138),T,X(50,46),3); bwave(y+X(200,260),(36,74,120),T*1.2,X(56,50),5); S.over.insert(0,lambda:snowfall(T,90,1.4,260)); S.title('THE SLOW BOAT',t,.3,b,WH,z=X(150,128)); S.title('IN JANUARY',t,b,99,CY,z=X(160,140)); say('Brrr.',X(1430,860),X(420,740),t,b+.2,z=X(90,80),tail=X((-150,60),(-80,90)))
# ------------------------------------------------------------ L
@shot('l1')
def l1(t,d,T): b=rel('l1','3:51',-.1); S.bg('stat',z=1.1); u=eo(t/2.2); y=X(960,1370); rails(y); train(X(lerp(-700,1060,u),lerp(-560,420,u)),y,X(1.0,.70),T,sp=9*(1-u),win=winN,wave=3); S.title('JANUARY 25, 1890',t,.1,b,YEL,z=X(140,110),y=X(330,560)); S.title('3:51 P.M.',t,b,99,WH,z=X(170,160),y=X(330,560)); [ff(q,xw,xt,.50,.50,1110,1780,sh=False,yaw=.2,mth='grin',look=(0,-.6),hl=(-190,-190+40*math.sin(T*9+i)),hr=(190,-190),al=-110,ar=-70) for i,(q,xw,xt) in enumerate((('tex',180,130),('may',470,360),('joe',1500,620),('seam',1780,890)))]
@shot('l1',"Nellie's",-.05)
def l1b(t,d,T):
    b=rel('l1','feet',.1); S.bg('stat',z=1.5,y=X(180,200),blur=3); u=cl((t-b+.35)/.35); hit=math.exp(-7*max(0,t-b))*(t>b); y=X(900,1360); G.c.save(); G.c.translate(0,14*hit*math.sin(T*60))
    [ (tube([(x,-60),(x,y-X(700,900)*(1-u*u)-70)],X(120,120),(58,44,60),11),shp(sm([(x-60,y-X(700,900)*(1-u*u)),(x-66,y-X(700,900)*(1-u*u)-90),(x+20,y-X(700,900)*(1-u*u)-100),(x+130,y-X(700,900)*(1-u*u)-40),(x+136,y-X(700,900)*(1-u*u))]),(110,56,60),11,.16)) for x in(X(780,340),X(1100,640))]; shp(sm([(X(560,110),-80),(X(1420,960),-80),(X(1480,1010),y-X(700,900)*(1-u*u)-X(330,420)),(X(980,540),y-X(700,900)*(1-u*u)-X(290,380)),(X(500,60),y-X(700,900)*(1-u*u)-X(330,420))]),BLUE,11,.06); [G.c.drawCircle(X(940,490)+q*(X(330,300)+300*(1-hit)),y-20,50*hit+4,P((236,220,200),220*hit)) for q in(-1.2,-.8,.8,1.2)]; G.c.restore(); S.title('TOUCHDOWN',t,b,99,YEL,z=X(170,140),y=X(260,520))
@shot('l1','And',-.03)
def l1c(t,d,T): S.bg('pier',z=1.1,x=8*math.sin(T*40)*math.exp(-3*((t-.35)%.55))); [cannon(X(420+i*420,240+i*300),X(980,1500+i%2*90),X(1.15,.95),T,cl(((t-.30-i*.14)%1.1)*1.5) if t>.3+i*.14 else 0) for i in range(3)]; S.title('BOOM!',t,.32,99,YEL,z=X(230,220),r=-5); S.over.insert(0,lambda:confetti(T,60))
@shot('l2')
def l2(t,d,T): W_=[rel('l2',w,-.05) for w in('Seventy-two','Six','Eleven')]; S.bg('stat',z=1.12); [ff(q,xw,xt,.66,.62,1000,1440,yaw=(.4 if xw<960 else -.4),mth='grin',eyes=1.15,hl=(-190,-190+50*math.sin(T*10+i)),hr=(190,-190-50*math.sin(T*10+i)),al=-110,ar=-70) for i,(q,xw,xt) in enumerate((('tex',250,110),('may',530,330),('newsie',1390,780),('joe',1680,980)))]; h0=CAST['nellie']['hat']; CAST['nellie']['hat']=lambda rx,ry,cy,hy,fx,yaw,hc,t:(bun(rx,ry,cy,yaw,hc),shp(sm([(-rx*1.04,cy),(-rx*1.08,cy-ry*.6),(-rx*.5,cy-ry*1.12),(rx*.5,cy-ry*1.12),(rx*1.08,cy-ry*.6),(rx*1.04,cy),(rx*.8,cy-ry*.5),(-rx*.8,cy-ry*.5)]),hc,7,.1),fringe(rx,ry,cy,hy,fx,hc)); ff('nellie',960,545,.92,.92,1070,1580,yaw=0,look=(0,0),mth='grin',eyes=1.15,up=.6,hr=(215,-215+24*math.sin(T*8)),pr='fist',ar=-80,hold_r=cap_up,hl=(-170,-60),pl='fist',al=-120); CAST['nellie']['hat']=h0; S.over.insert(0,lambda:confetti(T,90)); [S.title(q,t,W_[i],W_[i+1] if i<2 else 99,(YEL,WH,GRN)[i],z=X(170,140),x=X(500,540),y=X(210,390)) for i,q in enumerate(('72 DAYS','6 HOURS','11 MINUTES'))]
@shot('l3')
def l3(t,d,T): b=rel('l3','So'); S.bg('pier',z=1.1,x=-30); y=X(800,1240); steamer(X(1440,820),y,X(.72,.52),T,fun=(170,120,100),hull=(120,96,96),n=1); swell(y+20,(44,126,160),7,7,T); yy=X(880,1330); shp(rr(-60,yy,G.W+120,900,0),(196,144,98),9,0); ff('liz',700,460,.90,.92,1050,1580,yaw=.1,look=(0,0),mth='smile' if t<b else 'grin',eyes=.75 if t<b else 1.05,hr=(130,220) if t<b else (190,-150),ar=None if t<b else -70,hl=(-120,120),hat=True); S.title('4 DAYS LATER',t,rel('l3','She'),b,WH,z=X(150,130)); S.title('ALSO UNDER 80',t,b,99,PK,z=X(150,120)); t>b and S.over.insert(0,lambda:confetti(T,50))
@shot('l4')
def l4(t,d,T): b=rel('l4','butler',-.1); g=rel('l4','bag',-.1); S.bg('rayo',z=1.1); ff('fogg',700,360,.92,.88,1050,1560,yaw=.1,look=(.6,0) if t<g+.6 else (0,0),mth='smirk' if t<g+.6 else 'wobble',eyes=.75 if t<g+.6 else 1.2,brow=-.4,hl=(-110,120),hr=(130,230),sweat=t>g+.6); t>b and man('butler',X(1240,790),X(1050,1560)+X(700,700)*(1-min(1,spring(t-b,1.8,5))),X(.86,.80),T,yaw=-.35,look=(-.6,0),mth='grin',hr=(190,190),pr='fist',ar=90,hl=(-120,120),hold_r=(lambda a,b_,c_:bag(a+20,b_+170,.62)) if t>g else None); t>g and [stick('$',X(1240,790)+q*X(150,110),X(700,1300)-h-30*math.sin(T*4+q),q*14,pop(t,g+.1+.08*i),(150,236,130),z=X(70,56)) for i,(q,h) in enumerate(((1.4,60),(2.1,220)))]; S.title('A BUTLER',t,b,g,WH,z=X(160,150)); S.title('AND A BAG OF CASH',t,g,99,GRN,z=X(140,100))
@shot('l5')
def l5(t,d,T): S.bg('press',z=1.4,blur=5); cu('boss',960,540,0,100,yaw=0,look=(-.7*math.sin(t*3),.1),talk=tp(),mth='wobble',brow=.8,eyes=1.1,hl=(-70,80),hr=(80,80),tilt=-3,sweat=True); say('Only a man...',X(1540,540),X(430,440),t,.1,z=X(92,108),tail=X((-190,40),(0,50)))
@shot('l6')
def l6(t,d,T):
    b=1.35; S.bg('press',z=1.26,x=40,blur=4); cu('nellie',900,500,50,60,yaw=-.15 if t<b else .3,look=(-.3,0) if t<b else (.8,.6),talk=tp(),mth='smirk',eyes=.72 if t<b else 1.15,brow=-.7 if t<b else .3,up=.4,hl=(-80,100),hr=(90,100)); mk(X(1400,820),X(1000,1500),X(1.35,1.05),T,(-.5,-.1) if t<b else (.6,.3),'grin' if t<b else 'o','sit',eyes=.8 if t<b else 1.2); say('You were|saying?',X(400,540),X(420,440),t,.05,z=X(120,128),tail=X((170,50),(0,50)),col=YEL)
    if t>b-.1: e=spring(t-b+.1,1.8,4.5); jar(X(1720,960) if G.W>G.H else 900,X(1080,1700)+X(420,420)*(1-min(1.1,e)),X(1.7,1.3),6*math.sin(T*6),'mad',T,(-1,-.3))
# ------------------------------------------------------------ reel hooks
@shot('m1')
def m1(t,d,T): b=rel('m1','And'); g=rel('m1','monkey',-.1); S.bg('sing',z=1.1,x=(40*t if t<b else 40*b)); ff('nellie',600,310,.90,.92,1040,1560,yaw=.65 if t<b else .4,look=(.8,0) if t<b else (.9,.2),walk=T*2.2 if t<b else None,run=True,lean=9 if t<b else 0,mth='teeth' if t<b else 'grin',eyes=1.15,brow=-.4 if t<b else .2,**BAGR,hold_r=hb(.62),hl=(-60,120)); t>b-1.2 and (trunk(X(1360,800)+X(900,600)*max(0,(b-t)/1.2),X(1040,1570),X(1.3,1.05),(196,140,86)),mk(X(1360,800)+X(900,600)*max(0,(b-t)/1.2),X(1040,1570)-X(225,180),X(1.5,1.3),T,(-.6,0),'grin','wave' if t>b else 'sit')); S.title('RACE AROUND THE WORLD',t,-.3,b,YEL,z=X(130,92)); S.title('BUYS A MONKEY',t,g,99,WH,z=X(150,120))
@shot('m2')
def m2(t,d,T): b=rel('m2','A',0) ; b=[tt for w,tt in S.K['m2'] if w.startswith('race')][-1]-S.T0-.15; S.bg('ofc',z=1.22+.06*t/d,blur=3); cu('nellie',X(1380,540),540,50,80,yaw=.15,look=(.3,0) if t<b else (0,0),mth='gasp' if t<b else 'flat',eyes=1.35,blink=False,up=.8,brow=.5,hl=(-150,-60),hr=(150,-60),al=-110,ar=-70); S.title("SHE'S LOSING",t,-.3,b,RED,z=X(150,136),x=X(540,540),y=X(520,430)); S.title('WHAT RACE?!',t,b,99,YEL,z=X(150,144),x=X(540,540),y=X(520,430))
S.ready(); S.end=S.L['l6'][1]+1.2
REELS=dict(r1='m1 b1 b2 b3 b4 c2 c3 f2 f3 i3 i4 i5 i6 i7 i8 l2',r2='m2 g2 g3 g4 g5 g6 g7 g8 g9 h2 h3 k1 k2 k3 l1 l2 l3')
CUES=[('a1',None,.1,'whoosh',.4),('a1','bag',0,'stampy',.3),('a1','1889',0,'horn',.25),('a2',None,.2,'ding',.25),('a2','real',-.3,'boing',.25),('a3',None,.3,'whoosh',.3),('a3','losing',0,'drumm',.35),('b1',None,.1,'papr',.4),('b2',None,.05,'stampy',.5),('b2','And',.2,'stampy',.35),('b2','And',.45,'stampy',.35),('b2','And',.7,'stampy',.4),('b4',None,.0,'shing',.2),('b5',None,.1,'papr',.35),('b5',None,.6,'papr',.35),('b6',None,.55,'steps',.4),('c1',None,.2,'brush',.3),('c1','Ink',.2,'pop',.4),('c1','Pens',.2,'pop',.4),('c1','Slippers',.2,'pop',.4),('c1','Three',.2,'pop',.4),('c2','fights',.1,'boing',.3),('c2','fights',.9,'boing',.3),('c2','fights',1.7,'boing',.3),('c3','Get',.28,'stampy',.5),('c3','In',.28,'stampy',.5),('c3','There',.28,'stampy',.6),('d1','The',0,'horn',.4),('d2','And',.3,'splash',.35),('d2',None,.2,'gull',.25),('e2','applaud',0,'cheer',.3),('e3',None,.2,'click',.4),('e3','And',.0,'cheer',.35),('f1','Ship',0,'horn',.25),('f2','monkey',-.2,'boing',.3),('f2','monkey',.35,'monk',.5),('f3','bag',0,'stampy',.3),('f3','dress',0,'stampy',.3),('f3','monkey',.1,'monk',.4),('g1',None,.2,'horn',.35),('g1','She',.1,'steps',.35),('g4','name',.5,'drumm',.4),('g5',None,.05,'shing',.25),('g6',None,.1,'steps',.4),('g8',None,.3,'whoosh',.3),('g9','win',0,'toll',.35),('h1','stuck',-.1,'stampy',.3),('h3',None,.2,'splash',.4),('h3',None,.9,'splash',.4),('i1',None,.3,'horn',.3),('i2',None,.1,'clang',.35),('i3','huge',-.2,'thunder',.55),('i3','who',.2,'thunder',.35),('i4',None,.0,'boom',.3),('i5',None,.6,'thunder',.35),('i5','hundred',.2,'chop',.4),('i5','hundred',.7,'chop',.35),('i5','washed',.1,'tip',.4),('i6',None,.1,'steps',.4),('i6',None,.6,'monk',.45),('i6','And',.1,'boing',.2),('i8',None,.3,'monk',.45),('j1',None,.3,'gull',.3),('j1','buried',0,'exhale',.4),('j2','Almost',0,'engine2',.35),('j2',None,.2,'horn',.3),('j3',None,.1,'cheer',.5),('j3','And',.3,'pop',.3),('k1',None,.1,'steps',.35),('k1','And',.4,'bell',.35),('k2','gone',0,'drumm',.35),('k2','lie',0,'shing',.2),('k3',None,.4,'thunder',.35),('k3',None,.8,'creak',.3),('l1',None,.2,'engine2',.3),('l1',None,.9,'horn',.35),('l1','feet',.1,'stampy',.7),('l1','And',.3,'boom',.6),('l1','And',.6,'boom',.5),('l2',None,.0,'cheer',.5),('l2','Eleven',.2,'cheer',.4),('l3',None,.2,'horn',.25),('l3','So',.2,'cheer',.35),('l4','butler',0,'boing',.25),('l4','bag',0,'bell',.35),('l6',None,1.3,'boing',.35),('m1',None,.0,'whoosh',.4),('m1',None,.1,'steps',.35),('m1','monkey',.1,'monk',.5),('m2',None,.0,'drumm',.4)]
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('rayb',z=1.1); globe(560,1560,800,.55); man('nellie',400,850,.80,1.3,yaw=.55,walk=.12,run=True,lean=5,mth='grin',eyes=1.2,look=(.7,0),**BAGR,hold_r=hb(.62),hl=(-60,150)); mk(790,850,1.15,1.3,(-.3,0),'grin','wave'); return lambda:(big('AROUND THE',1430,360,150,WH,None,-2,1.,860),big('WORLD',1430,560,220,YEL,None,-2,1.,860),big('WITH A MONKEY',1430,730,130,WH,None,-2,1.,860))
    def c1():
        S.bg('sing',z=1.06); trunk(760,1560,1.5,(196,140,86)); mk(760,1305,1.75,1.3,(-.5,0),'grin','wave'); man('nellie',290,1700,1.0,1.3,yaw=.45,mth='gasp',eyes=1.4,up=1,look=(.9,.1),**BAGR,hold_r=hb(.62),hl=(-120,120)); return lambda:(big('MID-RACE, SHE',540,400,140,WH,None,-2,1.,960),big('BOUGHT A MONKEY',540,560,150,YEL,None,-2,1.,960))
    def c2():
        S.bg('hk',z=1.06,blur=3); shadowlady(790,1660,1.02); man('nellie',330,2040,1.30,1.3,yaw=.4,mth='gasp',eyes=1.45,up=1,brow=.6,look=(.9,-.1),hl=(-150,-60),hr=(150,-60),al=-110,ar=-70); return lambda:(big('RACING A WOMAN',540,400,140,WH,None,-2,1.,960),big("SHE'S NEVER MET",540,560,150,YEL,None,-2,1.,960))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
