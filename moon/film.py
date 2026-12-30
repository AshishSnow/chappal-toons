import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/moon']
from props import *; import geo
S=Show('/home/claude/ink/moon'); at_=S.at; shot=S.shot
# ------------------------------------------------------------ staging helpers
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,96))
        line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def cu(kind,xw,xt,dyw=0,dyt=0,s=1.,**k): man(kind,X(xw,xt),X(1660+dyw,2140+dyt),X(1.5,1.62)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.72,st=.86,yw=980,yt=1520,sh=True,**k): x,y,s=X(xw,xt),X(yw,yt),X(sw,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def drift(t,d,x=30,y=0): return dict(x=lerp(-x,x,t/d),y=lerp(-y,y,t/d))
def tp(): return S.talk(S.now)
def rel(k,w=None,o=0.): return at_(k,w,o)-S.T0
def lerpt(a,b,u): return tuple(lerp(p,q,u) for p,q in zip(a,b))
def stick(q,x,y,r,k,col=(255,250,234),tc=IN,z=None):
    if k<=.02: return
    z=z or X(62,60); m=F('head',z).measureText(q)
    with at(x,y,k,r): card(0,0,m+70,z*1.75,1,0,col); text(q,0,z*.36,z,tc,'head')
def pop(t,a): return back((t-a)/.22) if t>a else 0.
def rd(kind,xw,xt,sw=.72,st=.86,yw=980,yt=1520,head='LIFE ON|THE MOON!',pic=None,pw=290,**k): ff(kind,xw,xt,sw,st,yw,yt,**{**dict(hl=(-150,70),hr=(150,70),pl='fist',pr='fist',held=lambda a,b:paper(0,-396,pw,1,2*math.sin(S.now*2+xw),head,pic)),**k})
def iris(t,r=None,x=None,y=None,ring=True):
    """looking through the telescope"""
    r=(r or X(500,500))*(.25+.75*back(t/.28)); x=x or X(960,540); y=y or X(540,960); m=skia.Path(); m.setFillType(skia.PathFillType.kInverseWinding); m.addCircle(x,y,r); S.over.insert(0,lambda:(G.c.drawPath(m,P((18,14,34))),G.c.drawCircle(x,y,r+8,LN(34)),G.c.drawCircle(x,y,r+8,LN(20,(214,158,76))),[G.c.drawPath(sm([(x+(r-44)*math.cos(a),y+(r-44)*math.sin(a)) for a in np.linspace(3.5,4.2,6)],False),LN(16,WH,120))]))
def xout(x,y,q,u,col=(226,56,56)): u>0 and [line([(x-q*u,y-q*u*s_),(x+q*u,y+q*u*s_)],w,c_) for s_ in(-1,1) for w,c_ in((50,IN),(30,col))]
pbeav=lambda:(G.c.drawRect(R(-160,40,320,90),P((130,190,150))),beaver(0,96,.40,.3,mth='grin'))
pgoat=lambda:(G.c.drawRect(R(-160,40,320,90),P((130,190,150))),goat(-10,90,.42,.3))
pbat=lambda:(G.c.drawRect(R(-160,50,320,90),P((130,190,150))),bat(0,98,.19,.3,fl=.6,mth='grin'))
def penny(x,y,k,r=0):
    with at(x,y,k,r): shp(ell(0,0,90,90),(206,126,70),9,.16,True); G.c.drawCircle(0,0,70,LN(5,(140,76,46))); text('1¢',0,30,86,(120,62,40),'head')
def crowd(L,y0=0,**k):
    for i,(q,xw,xt,f) in enumerate(L): ff(q,xw,xt,.70,.72,960+y0+i%2*44,1480+i%2*56,yaw=.45*f,**{kk:(v[i] if isinstance(v,list) else v) for kk,v in k.items()})
def moonface(t,d,z=1.06,n='moon',**k): S.bg(n,z=z+.04*t/d,**drift(t,d,24))
# ------------------------------------------------------------ A
@shot(None)
def a1(t,d,T):
    S.bg('street',z=1.08+.05*t/d); ff('boy',1500,870,.66,.66,990,1440,yaw=-.5,mth='big',talk=.5+.5*math.sin(T*9),hl=(-190,-230),pl='fist',al=-100,hr=(60,90),look=(-.6,0),up=.6,hold_l=lambda a,b,c_:paper(a-10,b-70,150,1,8*math.sin(T*8)))
    rd('gent',760,430,.80,.92,1080,1570,yaw=.1,pw=330,look=(0,.5) if t<1.2 else (0,0),eyes=1.35,up=1,mth='gasp',pic=pbeav); S.title('LIFE ON THE MOON?',t,-.3,99,YEL); say('Extra! Extra!',X(1640,790),X(320,560),t,1.0,z=X(80,64),tail=X((-20,60),(40,50)))
@shot('a1','You',-.12)
def a1b(t,d,T):
    S.bg('street',z=1.4,blur=5); cu('boy',900,480,40,-60,yaw=.3,look=(.7,-.3),mth='grin',eyes=1.15,up=.7,hr=(250,-190),pr='fist',ar=-70,hl=(-150,60),pl='fist',hold_r=lambda a,b,c_:penny(a+26,b-92+10*math.sin(T*6),.9,8*math.sin(T*5)),hold_l=lambda a,b,c_:paper(a-40,b-40,200,1,-10)); S.title('ONE PENNY',t,rel('a1','one')-S.now*0,99,YEL)
@shot('a1','page',-.1)
def a1c(t,d,T):
    S.bg('news',z=1.1); k=lerp(.94,1.12,eio(t/d)); paper(X(960,540),X(660,960),X(760,860),k,-3+3*t/d,pic=pbeav)
@shot('a2')
def a2(t,d,T):
    S.bg('rayg',z=1.1); x,y=X(960,540),X(560,960); r=X(290,300); c=G.c; shp(ell(x,y,r,r),(236,250,236),12,.05); tube([(x+r*.74,y+r*.74),(x+r*1.4,y+r*1.4)],50,(190,110,70),10)
    for i,(a,b,q) in enumerate(((-110,-60,(236,120,150)),(100,-100,(150,120,220)),(20,90,(250,180,80)))): px,py=x+a+14*math.sin(T*4+i),y+b+10*math.cos(T*5+i); [line([(px,py),(px+88*math.cos(q_+T),py+88*math.sin(q_+T))],12,dk(q,.8)) for q_ in np.arange(0,6.2,.7)]; shp(ell(px,py,62,58),q,7,.14); [(c.drawCircle(px+e*20,py-8,13,P(WH)),c.drawCircle(px+e*20,py-8,6,P(IN))) for e in(-1,1)]; line([(px-14,py+22),(px,py+16),(px+14,py+22)],6)
    xout(x,y,r*.8,eo((t-rel('a2','germs')-.1)/.2)); S.title('NOT GERMS',t,rel('a2','germs'),99,WH)
@shot('a2','goats',-.35)
def a2b(t,d,T):
    b=rel('a2','Blue'); h=rel('a2','With'); moonface(t,d); y=X(990,1450); goat(X(560,330),y-X(90,120),X(.62,.55),T+1,look=(.3,0),chew=True); goat(X(1120,560),y,X(1.35,1.15),T,look=(.8 if t<h else .2,-.2 if t<h else -.9),chew=t<b,up=.6*(t>h),eyes=1.1)
    S.title('GOATS',t,.02,b,WH); S.title('BLUE GOATS',t,b,h,CY); S.title('WITH ONE HORN',t,h,99,YEL); say('Baa?',X(1660,860),X(420,760),t,h+.35,z=X(86,80),tail=X((-90,40),(-40,50)))
@shot('a3')
def a3(t,d,T):
    h=rel('a3','lives'); moonface(t,d); y=X(960,1440); hut(X(1420,760),y-X(40,60),X(1.25,1.02),T); x=X(lerp(260,880,eo(t/2.6)),lerp(120,400,eo(t/2.6))); w=t<2.4; beaver(x,y+X(20,30),X(1.12,1.0),T,(.5,0) if w else (0,0),'smile' if w else 'grin',walk=T*1.7 if w else None,hr=(96,-120) if w else (150,-200)); S.title('A BEAVER',t,.1,h,YEL); S.title('WITH A HOUSE',t,h,99,WH); say('Morning.',x,X(400,820),t,h+.25,z=X(84,80),tail=(0,50))
@shot('a4')
def a4(t,d,T):
    h=rel('a4','With'); S.bg('moon',z=1.1,y=-30+20*t); [bat(X(420+i*540,250+i*290)+30*math.sin(T*1.3+i),X((800,960,830)[i],(1120,1330,1080)[i])+26*math.sin(T*2.4+i*2),X((.62,.68,.60)[i],(.52,.62,.50)[i]),T,fly=True,seed=i*2,yaw=(.4,0,-.4)[i],mth='grin',look=((.4,.3),(0,0),(-.4,.3))[i]) for i in(0,2,1)]; S.title('AND PEOPLE',t,.1,h,WH); S.title('WITH WINGS',t,h,99,YEL)
@shot('a5')
def a5(t,d,T):
    S.bg('street',z=1.12); u=.5+.5*math.sin(T*2); [ff(q,xw,xt,.80,.84,1020+i%2*30,1510+i%2*40,yaw=f*.4,look=(f*.5,-.8),mth=m,eyes=1.2,up=.8,hl=(-230,-30),hr=(230,-30),al=-120,ar=-60) for i,(q,xw,xt,f,m) in enumerate((('lady',430,220,1,'o'),('gent',960,560,0,'flat'),('dandy',1480,880,-1,'wobble')))]; S.title("CAN'T CHECK",t,rel('a5','check')-.1,99,RED)
@shot('a5','Only',-.05)
def a5b(t,d,T):
    b=rel('a5','And'); S.bg('cape',z=1.08+.25*eio((t-b)/.6),x=-30); e=eio((t-b)/.4); scope(X(1240,760),X(930,1420),X(.95,.82),-38,T); ff('john',620,340,.86,.92,1010,1500,yaw=lerp(.6,0,e),look=lerpt((.8,-.6),(0,0),e),mth='smile' if t<b else 'flat',eyes=1.+.2*e,up=.6*e,hr=(260,-20) if t<b else (130,250)); S.title('ONLY THIS GUY',t,.1,b,YEL); say('Told me what?',X(1130,420),X(250,520),t,b+.45,z=X(96,86),tail=X((-230,60),(-30,60)))
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T):
    S.bg('street',z=1.25-.12*eio(t/d),x=-20); r=rng(3)
    for i in range(12): u=(T*.55+i/12)%1; a=r.uniform(-1,1); paper(X(960,540)+a*X(900,560)*u,X(700,1150)-X(900,900)*u+X(900,900)*u*u*1.1,110,.7+.5*u,T*160*(1 if i%2 else -1)+i*40)
    ff('boy',X(960,540),540,.62,.66,1000,1500,yaw=.3*math.sin(T*2),mth='grin',hl=(-200,-200),hr=(200,-200),al=-110,ar=-70)
    [stick(q,X(xw,xt),X(yw,yt),r_,pop(t,rel('b1',w)),z=X(72,64)) for q,w,xw,xt,yw,yt,r_ in(('ALMOST 2 YEARS OLD','two',440,400,400,560,-5),('ONE PENNY','cheap',1500,700,360,720,4),('WANTS EVERYBODY','every',960,540,190,440,-3))]
@shot('b2')
def b2(t,d,T):
    h=rel('b2','Sir'); S.bg('news',z=1.12,x=-40+40*t/d); x,y=X(960,540),X(560,960); k=1+.05*t/d
    with at(x,y,X(1.,1.02)*k,2): shp(rr(-330,-390,660,780,10),(214,160,76),10,.08); shp(rr(-280,-340,560,680,4),(120,180,190),8,.05); G.c.save(); G.c.clipRect(R(-280,-340,560,680)); [shp(ell(a,b,8,8),(255,240,190),0,0) for a,b in((-200,-260),(180,-280),(220,-120),(-230,-80))]; man('john',0,900,1.12,T,yaw=.3,look=(.4,-.4),mth='smirk',legs=False); G.c.restore(); ink(rr(-280,-340,560,680,4),8)
    S.title('SIR JOHN HERSCHEL',t,h,99,YEL,z=X(140,104)); stick('FAMOUS',X(1420,830),X(300,1290),8,pop(t,rel('b2','famous')),(255,226,90),z=X(80,70))
@shot('b3')
def b3(t,d,T):
    b=rel('b3','Because'); S.bg('office',z=1.3,blur=4); cu('locke',960,540,40,-40,yaw=.2,look=(.3,0) if t<b-.2 else (0,0),mth='smirk',eyes=.8,brow=-.6,hr=(170,-150),pr='point',ar=-120,hl=(-130,120)); S.title('PRETTY SMART',t,.4,99,YEL)
@shot('b3','Because',-.05)
def b3b(t,d,T):
    a=rel('b3','telescope'); h=rel('b3','South'); S.bg('capeday',**drift(t,d,24)); scope(X(1330,800),X(960,1440),X(1.0,.84),-40,T); ff('john',640,330,.86,.92,1020,1510,yaw=.3,look=(0,0) if t<a else (.8,-.4),mth='grin',hr=(150,-160+30*math.sin(T*9)) if t<a else (300,-60),pr='open' if t<a else 'point',ar=-80 if t<a else -20); S.title('REAL GUY',t,.1,a-.3,WH); S.title('REAL TELESCOPE',t,a-.2,h,YEL); S.title('SOUTH AFRICA',t,h,99,GRN)
_M={}
NY=(-74,40.7); CT=(18.4,-33.9); RT=[NY,(-58,37),(-38,20),(-28,2),(-24,-14),(-10,-28),(6,-34),CT]
def mp():
    k=(G.W,G.H)
    if k not in _M:
        M=geo.Map(*X((-25,2,190),(-28,4,112)),G.W,G.H); f=f'/home/claude/ink/cache/moon_geo_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType),M.path('United States of America'),M.path('South Africa'))
    return _M[k]
def mapshot(T,u,z,cx,cy,back_=False,sa=1.,us=1.,bk=1.):
    M,im,A_,B_=mp(); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; us and geo.light(A_,(60,120,230),.5*us,3); sa and geo.light(B_,(240,120,40),.8*sa,3)
    q=np.array([M.xy(*p) for p in RT]); q=np.array([(p.x(),p.y()) for p in [skia.PathMeasure(sm([tuple(v) for v in q],False),False)] for p in [p.getPosTan(p.getLength()*v)[0] for v in np.linspace(0,max(.004,u),60)]]); line([tuple(p) for p in q],20/z**.5,(40,20,30)); line([tuple(p) for p in q],10/z**.5,(255,236,120))
    for p,n,dx,dy in((NY,'New York',X(0,40),-34),(CT,'Cape Town',X(215,-120),X(10,64))): a=M.xy(*p); c.drawCircle(*a,16/z**.5,P(IN)); c.drawCircle(*a,10/z**.5,P(WH)); geo.label(n,a[0]+dx/z**.5,a[1]+dy/z**.5,X(62,62)/z**.5)
    G.c=g0; c.restore(); p=q[-1]; boat((p[0]-cx)*z+G.W/2,(p[1]-cy)*z+G.H/2+6,X(.24,.24)*bk,T)
@shot('b4')
def b4(t,d,T): M=mp()[0]; e=eio(t/1.1); a=M.xy(*NY); mapshot(T,eio((t-.2)/(d-.5)),lerp(X(2.4,1.9),1.02,e),lerp(a[0],G.W/2,e),lerp(a[1],G.H/2,e)); S.title('ALMOST 8,000 MILES',t,rel('b4','eight')-.1,99,YEL,z=X(104,98),x=X(640,540),y=X(620,350))
@shot('b4',"There's",-.05)
def b4b(t,d,T):
    b=rel('b4','just',-.3); S.bg('open',z=1.06,**drift(t,d,40)); y=X(830,1200); swell(y-50,(40,170,206),2,6,T); boat(X(lerp(700,860,t/d),lerp(420,520,t/d)),y,X(1.35,1.1),T); [swell(y+20+i*70,((40,170,206),(26,140,192))[i%2],11+i,10,T+i) for i in range(2)]; S.title('NO PHONE',t,.1,b,RED); S.title('JUST A BOAT',t,b,99,WH); say('Are we there yet?',X(1580,460),X(480,600),t,b+.35,z=X(76,70),tail=X((-150,70),(30,60)))
@shot('b5',cap=False)
def b5(t,d,T):
    h=rel('b5','Nothing'); S.bg('cape',z=1.10+.05*t/d); scope(X(1230,770),X(960,1440),X(1.05,.86),-38,T); ff('john',700,350,.90,.94,1020,1510,yaw=.65 if t<h else .2,look=(.8,-.5) if t<h else (0,0),mth='smile',talk=tp(),hr=(250,-40) if t<h else (150,240),pr='fist' if t<h else 'open',up=.4); say('Lovely night.',X(320,470),X(300,540),t,.05,h-.05,z=X(96,86),tail=(X(190,20),60)); say('Nothing weird.',X(310,470),X(300,540),t,h,z=X(90,86),tail=(X(200,20),60))
    u=(t-h)/1.4; u>0 and bat(X(lerp(900,2100,u),lerp(500,1200,u)),X(330,560),X(.22,.24),T,fly=True,mth='grin')
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T):
    h=rel('c1','The',0)+0; S.bg('capeday',z=1.08); scope(X(1080,600),X(1040,1470),X(1.75,1.32),-44,T); man('john',X(300,170),X(1030,1500),X(.34,.36),T,yaw=.4,look=(.7,-.9),mth='gasp',up=1,eyes=1.3); S.title('DAY ONE',t,.0,rel('c1','monster')-.1,WH); S.title('A MONSTER',t,rel('c1','monster')-.1,99,YEL)
@shot('c1','lens',-.2)
def c1b(t,d,T):
    b=rel('c1','weighs'); S.bg('rayb',z=1.1); y=X(960,1420); x=X(1160,640); f=max(0,1-(t/.35))**2*600; lens(x,y-X(350,400)-f,X(330,380),kx=.8); shadow(x,y+10,X(320,300)); ff('john',430,190,.34,.40,970,1430,yaw=.4,look=(.6,-.9),mth='gasp',up=1,eyes=1.3)
    a=rel('c1','twenty-four'); u=eo((t-a)/.3); ax=x+X(400,370); t>a and (line([(ax,y-X(350,400)-X(330,380)*u),(ax,y-X(350,400)+X(330,380)*u)],12),[line([(ax-22,y-X(350,400)+q*X(330,380)*u-q*26),(ax,y-X(350,400)+q*X(330,380)*u),(ax+22,y-X(350,400)+q*X(330,380)*u-q*26)],12) for q in(-1,1)]); S.title('24 FEET WIDE',t,a,b,YEL); S.title('ALMOST 7 TONS',t,b+.2,99,RED); say('Careful!',X(430,240),X(560,860),t,b+.5,z=X(80,72),tail=(0,50))
@shot('c2')
def c2(t,d,T):
    S.bg('observ',z=1.12); scope(X(1230,720),X(1050,1500),X(1.7,1.22),X(-12,-24),T); ff('john',400,200,.80,.80,1070,1530,yaw=.7,look=(.9,.1),mth='flat',eyes=.9 if (t%.7)>.1 else .1,hr=(150,100),pr='fist',lean=X(13,10),crouch=.5,brow=-.4); S.title('DAY TWO',t,.0,99,YEL)
@shot('c2','And',-.05)
def c2b(t,d,T):
    b=rel('c2','Big'); S.bg('moon',z=1.2); iris(t); r=rng(4); y=X(960,1350); [poppy(X(960,540)+a*X(470,440),y-(1-abs(a))*30+b_*60,k*eo((t-.1-i*.05)/.3)*X(1.15,1.15),T,i) for i,(a,b_,k) in enumerate(((-.8,0,1.2),(-.4,.3,1.5),(0,-.2,1.75),(.42,.4,1.45),(.8,0,1.2),(-.6,1.,1.1),(.2,1.1,1.2))) if t>.1+i*.05]; S.title('FLOWERS?',t,rel('c2','flowers')-.1,b,WH); S.title('BIG RED ONES',t,b,99,RED)
@shot('c3')
def c3(t,d,T):
    b=rel('c3','flap'); S.bg('moon',z=1.12,x=-40); iris(t); y=X(890,1240); [buffalo(X(960,540)+a*X(420,400),y+c_,k*X(1.,.86),T+i,.0 if t<b+i*.12 else back((t-b-i*.12)/.25),seed=i,look=(.3-.3*i,0)) for i,(a,c_,k) in enumerate(((-.72,-90,.52),(.72,-70,.55),(-.1,50,.92)))]; S.title('TINY BUFFALO',t,rel('c3','tiny')-.1,b,YEL); S.title('WITH EYE FLAPS',t,b,99,GRN)
@shot('c3','Like',-.05)
def c3b(t,d,T):
    S.bg('moon',z=1.35,blur=4); x,y=X(960,540),X(560,820); glow(x+X(520,260),y-X(360,330),X(420,360),(255,236,150),230); fl=0 if t<.45 else back((t-.45)/.25); buffalo(x-X(360,300),y+X(520,560),X(2.35,2.0),T,fl); S.title('BUILT-IN SUN VISOR',t,.5,99,YEL,z=X(130,98)); say('Better.',X(1650,800),X(420,600),t,.95,z=X(100,88),tail=X((-130,40),(40,60)))
@shot('c4')
def c4(t,d,T):
    b=rel('c4','Really'); S.bg('beach',**drift(t,d,30)); u=t/d; x=X(lerp(-150,2150,u),lerp(-150,1250,u)); y=X(830,1290)-abs(math.sin(u*9))*X(60,50); shadow(x,X(950,1400),110); [line([(x-150-i*60,y-60+i*50),(x-330-i*80,y-60+i*50)],12,WH,a=200) for i in range(3)]; roller(x,y,X(130,115),u*1300,T); S.title('A ROUND THING',t,.4,b,WH); S.title('REALLY FAST',t,b,99,YEL); say('Wheeee!',x,y-X(230,230),t,.6,z=X(86,78),tail=(0,40))
@shot('c4','Nobody',-.05)
def c4b(t,d,T):
    S.bg('beach',z=1.1); x=X(960,540); y=X(810,1260); u=min(1,t/.5); roller(x+X(700,500)*(1-eo(u)),y,X(210,190),-360*(1-eo(u))-(8*math.sin(T*3)),T,1.3); [ff(q,xw,xt,.62,.58,960,1420,yaw=f*.5,look=(f*.8,0),mth='flat',eyes=1.2,up=.7,hl=(-210,-40),hr=(210,-40),al=-110,ar=-70) for q,xw,xt,f in(('john',400,180,1),('gent',1520,890,-1))]; S.title('???',t,.35,99,YEL,z=X(200,190))
@shot('c5')
def c5(t,d,T): S.bg('moon',z=1.14,x=30); iris(t); goat(X(930,500),X(900,1260),X(1.25,1.1),T,look=(.5,.2),chew=True,eyes=.8); S.title('THE BLUE GOAT',t,.4,99,CY)
@shot('c5','They',-.05)
def c5b(t,d,T):
    b=rel('c5','through'); S.bg('observ',z=1.05); x,y,w,h=X((760,170,860,640),(150,470,760,640)); shp(rr(x-24,y-24,w+48,h+48,8),(120,80,70),9,.1); c=G.c; c.save(); c.clipRect(R(x,y,w,h)); c.drawRect(R(x,y,w,h),P((190,150,220))); c.drawRect(R(x,y+h*.68,w,h),P((110,190,170))); goat(x+w*X(.40,.62),y+h*.96,X(1.0,.95),T,look=(-.2 if t<b else .9,0),chew=t<b,up=.5*(t>b),eyes=1. if t<b else 1.3,flip=True); c.restore(); ink(rr(x,y,w,h,4),8)
    ff('john',430,230,.92,.66,1040,1570,yaw=.6,look=(.8,-.1),mth='o',hr=(X(330,260)+20*math.sin(T*6),X(-110,-330)),pr='open',ar=-15 if G.W>G.H else -60,lean=6,up=.6); say('Here, boy...',X(1360,310),X(300,400),t,.15,z=X(100,74),tail=X((-330,60),(-40,60)))
@shot('c5','runs',-.4)
def c5c(t,d,T): S.bg('moon',z=1.08,x=60*t); u=t/d; x=X(lerp(700,1900,u*u),lerp(420,1250,u*u)); y=X(960,1420); [cloud(x-X(330,280)-i*X(150,120)-60*t,y+10,X(.38,.32)*(1-.2*i),(240,250,246),(170,200,196),i+3) for i in range(3)]; goat(x,y,X(1.2,1.05),T,run=T*2.6,look=(-.6,0),eyes=1.3,up=.6); S.title('NOPE',t,.12,99,WH,z=X(190,180))
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T):
    b=rel('d1','beaver'); S.bg('moon',z=1.08); hut(X(1480,840),X(930,1360),X(1.1,.86),T); e=spring(t-b+.15,1.9,5); beaver(X(840,440),X(1010,1480)+X(700,700)*(1-min(1,max(0,e))) if t<b+.4 else X(1010,1480),X(1.5,1.35),T,(0,0),'grin',hr=(156,-240) if (t-b)%1.2<.9 else (96,-120),eyes=1.1,up=.5); S.title('DAY THREE',t,.0,b,WH); S.title('THE BEAVER',t,b,99,YEL)
@shot('d1','It',-.05)
def d1b(t,d,T): S.bg('rayg',z=1.1); u=math.sin(min(1,t/.8)*math.pi); x,y=X(960,540),X(1010,1440); shadow(x,y,220); beaver(x,y,X(1.6,1.5),T,(.8*math.cos(t*5),.7),'o',hl=(-110,-60),hr=(110,-60),tilt=12*math.sin(t*5),eyes=1.2,up=.8,flip=int(t*2.2)%2==1); S.title('NO TAIL',t,.25,99,RED); say('Hey. Where is it?',X(1500,540),X(420,620),t,.7,z=X(76,74),tail=X((-190,60),(20,60)))
@shot('d1','carries',-.25)
def d1c(t,d,T): moonface(t,d,1.1); beaver(X(960,540),X(1020,1470),X(1.65,1.5),T,(math.sin(T*2)*.5,.6),'smile',hl=(-74,-150),hr=(74,-150),apron=True,held=lambda a,b:(baby(-52,-146,1.,T,0,-8),baby(54,-140,.95,T,1,8))); S.title('BABIES',t,rel('d1','babies')-.15,99,YEL); say('Shhh.',X(1480,820),X(330,650),t,.5,z=X(90,80),tail=X((-190,60),(-30,60)))
@shot('d1',"And",-.02)
def d1d(t,d,T): S.bg('moon',z=1.2,y=-20); hut(X(960,520),X(1060,1520),X(2.2,1.7),T); S.title('SMOKE?',t,rel('d1','smoke'),99,WH,x=X(480,540)); beaver(X(1640,900),X(1020,1500),X(.95,.80),T,(-.6,-.8),'smile',flip=False)
@shot('d2')
def d2(t,d,T):
    S.bg('moon',z=1.3,blur=4); x,y=X(1220,680),X(1010,1470); glow(x,y-120,X(460,420),(255,190,90),210); [tube([(x-120,y),(x+120,y-26)],34,(150,96,70),8),tube([(x-120,y-26),(x+120,y)],34,(170,110,76),8)]; flame(x,y-24,X(1.7,1.5),T); beaver(X(680,320),X(1020,1480),X(1.45,1.2),T,(.6,.2),'grin',hr=(190,-150),brow=.7,eyes=.8,held=lambda a,b:(line([(b[0]-20,b[1]+10),(b[0]+130,b[1]-20)],12,(120,80,60)),shp(ell(b[0]+140,b[1]-22,26,20),(240,150,130),6,.1))); S.title('THE BEAVER HAS FIRE',t,.5,99,RED,z=X(140,96))
@shot('d3',cap=False)
def d3(t,d,T):
    S.bg('moon',z=1.12,x=30); hut(X(1500,860),X(900,1300),X(1.05,.80),T); beaver(X(840,460),X(1030,1480),X(1.6,1.45),T,(.3,0),'big',talk=tp(),apron=True,hr=(176,-270),hl=(-150,-190),up=.7,eyes=1.1,held=lambda a,b:(line([(b[0],b[1]+20),(b[0]+30,b[1]-110)],18),line([(b[0],b[1]+20),(b[0]+30,b[1]-110)],10,(200,206,216)),shp(ell(b[0]+36,b[1]-128,34,26),(200,206,216),7,.2))); [baby(X(1380+i*210,760+i*160)-t*X(260,150)*(1+.2*i),X(1030,1500)-36*abs(math.sin(T*9+i)),X(1.1,1.),T,i) for i in range(3)]; say("Dinner's ready!",X(960,540),X(210,540),t,.0,z=X(120,112),tail=X((-60,40),(-30,40)))
# ------------------------------------------------------------ E
@shot('e1')
def e1(t,d,T):
    b=rel('e1','big'); S.bg('street',z=1.14); rd('gent',1000,560,.80,.92,1070,1560,yaw=0,head='DAY|FOUR',look=(0,.8),eyes=1.2,mth='flat',pw=330); [ff(q,xw,xt,.80,.76,1030,1500,yaw=f*.6,look=(f*.9,.5),mth='gasp' if t>b else 'flat',eyes=1.3 if t>b else 1.,lean=f*lerp(0,9,eio(t/.8)),up=.7*(t>b)) for q,xw,xt,f in(('lady',560,200,1),('dandy',1440,900,-1))]; S.title('DAY FOUR',t,rel('e1','day')-.05,99,YEL)
@shot('e2')
def e2(t,d,T):
    b=rel('e2',"They've"); h=rel('e2','wings'); S.bg('moon',z=1.08); e=eo(t/.7); k=X(.82,.80); x,y=X(960,540),X(1010,1460); shadow(x,y,170); bat(x,y-X(800,900)*(1-e),k,T,fl=math.sin(T*(9 if t<.8 else 2.2)),wg=1. if (t<.9 or t>h-.1) else .25,yaw=.1,look=(0,0),mth='grin',hl=(-170,20) if t>.8 else None,hr=(170,20) if t>.8 else None,pl='fist',pr='fist',brow=-.4); ax=X(400,110); u=eo((t-.7)/.3); t>.7 and t<h and [line([(ax,y),(ax,y-1000*k*u)],w,q) for w,q in((14,IN),)] and [line([(ax-24,y-q),(ax+24,y-q)],14) for q in(0,1000*k*u)]
    [stick(q,X(xw,xt),X(yw,yt),r_,pop(t,a),z=X(66,58)) for q,xw,xt,yw,yt,r_,a in(('4 FEET TALL',400,330,560,560,-4,.75),('COPPER HAIR',1520,740,330,430,4,b+.1))]
@shot('e2','Bat',-.12)
def e2b(t,d,T): S.bg('rayp',z=1.1); r=0; bat(X(960,540),X(1330,1580),X(1.12,1.0),T,fl=.5*math.sin(T*7),yaw=0,mth='teeth',brow=-.7,hl=(-210,-170),hr=(210,-170),al=-110,ar=-70); S.title('BAT PEOPLE',t,.0,99,YEL,z=X(180,150))
@shot('e3')
def e3(t,d,T): S.bg('moon',z=1.1); temple(X(960,540),X(850,1130),X(1.2,1.15)); [bat(X(xw,xt),X(1010,1460),X(.76,.74),T,wg=.35,seed=i*3,yaw=.5,flip=i==1,look=(.8,0),mth='grin' if (T*1.3+i*.5)%1<.5 else 'smile',talk=.6*abs(math.sin(T*9)) if (T*.8+i*.5)%1<.5 else 0,hr=(200,-30+40*math.sin(T*5+i)),ar=-30) for i,(xw,xt) in enumerate(((600,300),(1320,790)))]; say('Nice wings.',X(560,320),X(240,600),t,.25,z=X(80,72),tail=(0,60)); say('Oh, these?',X(1360,760),X(240,500) if False else X(240,490),t,1.0,z=X(80,72),tail=(X(0,20),X(60,140)))
@shot('e3','They',1.35)
def e3b(t,d,T):
    S.bg('beach',z=1.06); y=X(640,1010); [ (G.c.save(),G.c.clipRect(R(0,0,G.W,y+i*X(80,110))),bat(X((430,1000,1520)[i],(230,560,860)[i]),y+i*X(80,110)+X(330,300)+14*math.sin(T*3+i),X(.70,.62),T,wg=.2,seed=i,yaw=.2,mth='grin',eyes=.9,hl=(-230,-120+40*math.sin(T*6+i)),hr=(230,-120-40*math.sin(T*6+i))),G.c.restore(),swell(y+i*X(80,110)-6,((70,190,200),(54,170,190))[i%2],2+i,8,T)) for i in range(3)]; S.title('POOL DAY',t,.1,99,WH)
@shot('e3','shake',-.12)
def e3c(t,d,T): S.bg('beach',z=1.1); x,y=X(960,540),X(1020,1470); sh=16*math.sin(T*42)*(t<1.2); bat(x+sh,y,X(.78,.80),T,fl=math.sin(T*30)*(t<1.2),yaw=0,mth='teeth' if t<1.2 else 'smile',eyes=.1 if t<1.2 else 1.,hl=(-190,60),hr=(190,60)); r=rng(int(T*12)); t<1.25 and [G.c.drawPath(ell(x+math.cos(a)*q,y-X(560,520)+math.sin(a)*q*.8,r.uniform(8,20),r.uniform(8,20)),P((190,236,250))) or G.c.drawPath(ell(x+math.cos(a)*q,y-X(560,520)+math.sin(a)*q*.8,14,14),LN(4,(60,120,160))) for a,q in zip(r.uniform(0,6.28,40),r.uniform(X(380,330),X(700,560),40))]; S.title('LIKE DUCKS',t,.35,99,YEL)
@shot('e4')
def e4(t,d,T):
    b=rel('e4','things'); S.bg('moon',z=1.1); x,y=X(960,540),X(1000,1450); [bat(x+q*X(210,170)+6*math.sin(T*8+q),y-X(40,60),X(.72,.66),T,wg=.5,seed=q+2,yaw=-.4*q,mth='grin',look=(-.5*q,0),brow=.2) for q in(-1,1)]; [bush(x+a*X(1.,.72),y+60,X(1.7,1.4),q,i+3,8) for i,(a,q) in enumerate(((-420,(74,160,148)),(420,(96,184,164)),(-150,(96,184,164)),(160,(74,160,148))))]
    k=pop(t,b); k and (lambda:0)(); t>b and S.over.append(lambda:[shp(rr(x-X(560,470)*k,y-X(720,680),X(1120,940)*k,X(620,560),14),(34,28,48),10,0),text('NOT PRINTING THIS',x,y-X(385,380),X(104,84),YEL,'head',mw=X(1040,860)*max(.05,k))]); say('Do you mind?',X(1560,760),X(230,500) if False else X(230,560),t,b+.7,z=X(84,78),tail=X((-110,60),(-30,60)))
@shot('e4','So',-.05)
def e4b(t,d,T): S.bg('street',z=1.14); [rd(q,xw,xt,.78,.80,1050+i%2*20,1530+i%2*50,yaw=0,head='DAY|FOUR',pw=310,pic=pbat,look=(.7*math.sin(T*7+i),.8),eyes=1.25,up=.8,mth=('o','grin','smirk')[i],brow=.4) for i,(q,xw,xt) in enumerate((('lady',430,205),('gent',960,560),('dandy',1490,890)))]; S.title('READ IT TWICE',t,rel('e4','twice')-.5,99,YEL,z=X(150,116))
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T):
    S.bg('street',z=1.1,x=-60+60*t); L=(('dandy',300,120),('lady',700,390),('gent',1120,650),('rival',1560,910)); [ff(q,X(xw,xt)+X(160,90)*(t-.6),X(xw,xt)+X(160,90)*(t-.6),.72,.70,980+i%2*40,1460+i%2*60,yaw=.65,run=True,walk=T*2.2+i*.3,lean=9,mth='big',eyes=1.25,look=(.8,0),hr=(170,-190),pr='open',ar=-60,hl=(-60,120)) for i,(q,xw,xt) in enumerate(L)]; S.title('NEW YORK GOES NUTS',t,.05,1.05,YEL,z=X(140,100)); say('MOOOON!',X(1000,560),X(190,560),t,1.1,z=X(130,110),tail=(-30,40))
@shot('f1','The',0)
def f1b(t,d,T):
    S.bg('rayy',z=1.1); x,y=X(960,540),X(1030,1440); n=5; [ (shp(rr(x-X(330,300)+8*math.sin(i*3),y-60-i*44,X(660,600),44,4),PAP,7,.06),line([(x-X(300,270),y-38-i*44),(x+X(280,250),y-38-i*44)],4,(180,166,150))) for i in range(int(min(n,1+t*9)))]; yy=y-16-min(n,1+t*9)*44; man('boy',x,yy,X(.52,.66),T,yaw=0,mth='grin',hl=(-240,-170),hr=(240,-170),al=-120,ar=-60,pl='fist',pr='fist',eyes=1.1,brow=-.4); S.title("WORLD'S BIGGEST*",t,.35,99,(255,255,255),z=X(150,108)); stick('*SAYS THE SUN',X(1540,700),X(800,1230),-6,pop(t,1.2),z=X(58,52))
@shot('f1','Other',-.05)
def f1c(t,d,T):
    S.bg('office',z=1.12,x=-40); writer('rival',900,540,T,26,16,yaw=.1,look=(-.8+1.6*((T*1.4)%1>.5),.7),mth='teeth',brow=-.7,sweat=True,hl=(-210,205)); paper(X(400,205),X(740,1240),X(270,270),1,-6); [paper(X(1340+i*110,800+i*46),X(740-i*16,1250-i*18),X(230,200),1,4-i*5,'LIFE ON|THE MOON!',None,'THE COPY') for i in range(int(min(4,1+t*2)))]; say('Copy. Copy.|Copy.',X(1420,540),X(300,520),t,.3,z=X(88,84),tail=X((-190,60),(0,60)))
def desk(y=None):
    y=y or X(850,1400); shp(rr(-40,y,G.W+80,X(60,64),6),(196,126,84),9,.06); shp(rr(-40,y+X(60,64),G.W+80,G.H,0),(150,92,70),9,0); [line([(G.W*q,y+80),(G.W*q,G.H)],7,(110,64,54)) for q in(.25,.75)]
def writer(kind,xw,xt,T,amp=20,sp=14,s=1.,pen=True,**k):
    """somebody writing at a desk"""
    x,y,s=X(xw,xt),X(1180,1740),X(1.,1.02)*s; hx=120+amp*math.sin(T*sp); man(kind,x,y,s,T,legs=False,**{**dict(hl=(-210,205),hr=(hx,205),pl='flat',al=20,pr='fist',ar=60),**k}); desk(); yy=X(850,1400); shp(poly((x-90*s,yy+8),(x+210*s,yy+8),(x+240*s,yy+48),(x-110*s,yy+48)),(255,250,234),6,0); [line([(x-70*s,yy+18+i*11),(x+(60+i*20)*s,yy+18+i*11)],4,(120,110,140)) for i in range(3)]
    if pen: quill(x+(hx+14)*s,yy+14+4*math.sin(T*sp*2),24+6*math.sin(T*sp),.95)
@shot('f2')
def f2(t,d,T):
    b=rel('f2','A')-.1; S.bg('office',z=1.16); ff('rival',480,250,.92,.88,1060,1570,yaw=.55,look=(.9,0),mth='flat' if t<b else 'sad',brow=-.6,hr=(300,-40) if t<b else (120,240),pr='point' if t<b else 'open',ar=-10,lean=5*(t<b)); ff('locke',1400,810,.92,.88,1060,1570,yaw=-.5,look=(-.9 if t<b else .4,0 if t<b else -.6),mth='wobble' if t<b else 'grin',sweat=t<b,eyes=1.25 if t<b else 1.,hl=(-120,230) if t<b else (-100,60),hr=(130,230) if t<b else (240,-190),pr='point' if t>b else 'open',ar=-40,up=.6); say('Source?',X(910,280),X(270,500),t,.35,b,z=X(110,86),tail=X((-190,50),(0,60))); say(X('Uh...|Scotland.','Uh... Scotland.'),X(940,700),X(270,520),t,b+.15,z=X(110,84),tail=X((220,40),(60,60)))
@shot('f3')
def f3(t,d,T):
    b=rel('f3','closed'); S.bg('scot',z=1.06+.05*t/d); x,y=X(960,540),X(960,1420); w,h=X(760,760),X(700,900); shp(rr(x-w/2,y-h,w,h,4),(150,140,150),9,.05); r=rng(4); [G.c.drawRect(R(x+a*w/2,y-b_*h,34,14),P((124,114,126))) for a,b_ in zip(r.uniform(-.94,.86,50),r.uniform(.05,.95,50))]; shp(poly((x-w/2-40,y-h),(x,y-h-X(150,170)),(x+w/2+40,y-h)),(96,90,112),9,.1); shp(rr(x-w*.44,y-h+50,w*.88,110,8),(60,90,84),8,.05); text('EDINBURGH JOURNAL',x,y-h+98,46,(250,236,190),'serif'); text('OF SCIENCE',x,y-h+144,40,(250,236,190),'serif'); shp(rr(x-110,y-X(400,440),220,X(400,440),4),(110,74,70),8,.1); [shp(rr(x+q*w*.33-80,y-X(400,460),160,190,4),(70,76,100),8,0) for q in(-1,1)]; [line([(x+q*w*.33-90,y-X(400,460)+a),(x+q*w*.33+90,y-X(400,460)+a+c_)],24,(170,120,80)) for q in(-1,1) for a,c_ in((40,90),(140,-80))]
    k=pop(t,b-.05); k and (line([(x-70,y-X(330,370)),(x,y-X(400,440)),(x+70,y-X(330,370))],6),stick('CLOSED',x,y-X(290,330),-6+5*math.sin(T*3)*math.exp(-t*.6),k*1.15,(255,96,84),WH,z=70)); S.title('TWO YEARS AGO',t,rel('f3','two')-.05,99,YEL,z=X(140,112)); u=(t*X(900,620))-200; shp(ell(u,y+X(40,30)-20*abs(math.sin(T*6)),44,40),(190,160,100),6,.1); [line([(u-40+i*20,y+10+(i%2)*30),(u+30-i*16,y+40-(i%3)*24)],5,(140,110,70)) for i in range(4)]
@shot('f4')
def f4(t,d,T):
    b=rel('f4','Yeah')-.1; h=rel('f4','He'); S.bg('news',z=1.14); x,y=X(960,540),X(530,960); u=eo((t-b)/.45) if t>b else 0
    with at(x,y,X(.88,1.05),-2): shp(rr(-330,-380,660,800,10),(214,160,76),10,.08); shp(rr(-280,-330,560,640,4),(176,206,180),8,.05); G.c.save(); G.c.clipRect(R(-280,-330,560,640)); u<1 and G.c.drawPath(skia.Path(sm([(-250,330),(-210,170),(-70,110),(-60,60),(-120,-40),(-90,-190),(0,-230),(90,-190),(120,-40),(60,60),(70,110),(210,170),(250,330)])),P((60,56,80),255*(1-u))); [G.c.drawCircle(math.cos(a)*300*u,math.sin(a)*300*u,(70*(1-u)+4),P((250,250,255),255*(1-u))) for a in np.arange(0,6.28,.6)] if 0<u<1 else 0; u<1 and text('?',0,30,220,(250,246,230),'head') if u<.3 else 0; G.c.restore(); ink(rr(-280,-330,560,640,4),8); shp(rr(-240,336,480,66,8),(255,236,170),6,.05); text('DR. ANDREW GRANT',0,385,46,IN,'head',mw=440)
    S.title('DOESN\'T EXIST',t,h,99,RED); 
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T):
    b=rel('g1',"He's"); S.bg('office',z=1.05+.05*t/d); e=.0; writer('locke',860,480,T,22 if t>b else 0,14,yaw=lerp(-.2,.15,eio(t/1.)),look=(0,0) if t<b else (.2,.8),mth='smirk',eyes=1. if t<b else .85); paper(X(1000,560),X(1000,1540),X(250,250),1,4,'DEAR|MOON') if False else None; [stick('RICHARD LOCKE',X(400,540),X(300,440),-4,pop(t,rel('g1','Richard')),(255,226,90),z=X(70,84))]; shp(rr(X(1290,900),X(800,1350),56,60,8),(40,50,110),7,.1); 
@shot('g1','really',-.1)
def g1b(t,d,T):
    S.bg('office',z=1.3,blur=4); cu('locke',X(560,540),540,60,40,yaw=.3,look=(.5,-.9),mth='grin',hr=(170,-90),pr='fist',ar=-90,hl=(-120,120),eyes=1.1,up=.5); L=[(X(1160,250),X(330,560),.1),(X(1560,560),X(260,430),.35),(X(1420,860),X(720,570),.6)]
    [G.c.drawCircle(X(860+i*70,620+i*60),X(470-i*40,760-i*30),14+8*i,P((255,252,244))) or G.c.drawCircle(X(860+i*70,620+i*60),X(470-i*40,760-i*30),14+8*i,LN(6)) for i in range(2)]
    for i,(x,y,a) in enumerate(L):
        k=pop(t,a)*X(1.15,.92); k and (cloud(x,y+90*k,1.05*k,seed=i+4),(goat(x-10,y+90*k,.36*k,T),beaver(x,y+100*k,.42*k,T,mth='grin'),bat(x,y+104*k,.20*k,T,fly=True,mth='grin'))[i] if False else None); 
        if k:
            shp(ell(x,y,150*k,128*k),(255,252,244),7,.05); [goat(x-14*k,y+84*k,.42*k,T),beaver(x,y+96*k,.42*k,T,mth='grin'),bat(x,y+96*k,.19*k,T,fly=True,mth='grin')] [i:i+1] if False else (goat(x-14*k,y+84*k,.42*k,T) if i==0 else beaver(x,y+96*k,.42*k,T,mth='grin') if i==1 else bat(x,y+96*k,.19*k,T,fly=True,mth='grin'))
@shot('g2',cap=False)
def g2(t,d,T):
    b=rel('g2','chimney')-.1; S.bg('office',z=1.34,blur=4); cu('locke',600,540,40,100,yaw=.25,look=(.6,-.5),mth='smirk',talk=tp(),eyes=1.15,up=1,hr=(245,-215),pr='point',ar=-80,hl=(-120,120)); x,y=X(1440,540),X(560,600); k=X(1.35,.95); shp(ell(x,y,300*k,230*k),(196,226,240),9,.05); hut(x,y+150*k,.80*k,T,chim=t>b); say('What if the beaver|had a CHIMNEY?' if t>b else 'What if|the beaver...',X(1440,540),X(960,1450),t,0,z=X(84,88),tail=X((-330,-60),(0,-190)))
@shot('g3')
def g3(t,d,T):
    b=rel('g3','writer'); S.bg('parlor',z=1.1); x,y,w,h=X((820,130,960,640),(130,480,820,520)); shp(rr(x-22,y-22,w+44,h+44,8),(190,130,84),9,.06); shp(rr(x,y,w,h,4),(54,96,84),8,0); mooncraters(x+w*.22,y+h*.5,X(120,110),lw=6); a=rel('g3','four'); n=int(4.2e9*eo((t-b)/max(.3,a-b+.5))) if t>b else 0; text(f'{n:,}'.replace('4,200,000,000','4,200,000,000'),x+w*.67,y+h*.46,X(84,70),(255,252,240),'head',mw=w*.60); text('PEOPLE',x+w*.67,y+h*.66,X(76,64),(255,226,120),'head'); u=.5+.5*math.sin(T*12); ff('dick',440,260,.94,.66,1050,1590,yaw=.5,look=(.7,-.2),mth='flat',hr=(300,-150+30*u) if G.W>G.H else (190,-320+20*u),pr='fist',ar=-30,brow=-.3); S.title('MOON MATH',t,rel('g3','math')-.1,a,WH,y=X(110,410),z=X(110,112)); S.title('4 BILLION',t,a,99,YEL,y=X(110,410),z=X(120,130))
@shot('g3','He',.0)
def g3b(t,d,T): S.bg('parlor',z=1.4,blur=4); cu('dick',960,540,20,60,yaw=0,look=(0,0),mth='flat',brow=-.4,eyes=.95,blink=(.5<t<.62)); S.title('SERIOUS.',t,.2,99,WH)
@shot('g4')
def g4(t,d,T): b=rel('g4',"I'll"); S.bg('office',z=1.1); writer('locke',960,540,T,44,24,yaw=.05,look=(0,.7),mth='grin',brow=-.8,eyes=.9,nod=.3); r=rng(5); [paper(X(960,540)+r.uniform(-1,1)*X(860,460),X(860,1380)-((T*500+i*170)%X(900,1300)),90,1,T*200+i*50) for i in range(6)]; S.title('BIGGER.',t,b,99,YEL,z=X(180,170))
@shot('g4','But',-.05)
def g4b(t,d,T):
    b=rel('g4','They'); S.bg('street',z=1.12); [ff(q,xw,xt,.78,.72,1000+i%2*30,1470+i%2*50,yaw=f*.4,look=(f*.4,-.9),mth='gasp' if i%2 else 'o',eyes=1.35,up=1,hl=(-210,0),hr=(210,0),al=-110,ar=-70) for i,(q,xw,xt,f) in enumerate((('dandy',280,130,1),('lady',680,360,1),('gent',1240,740,-1),('rival',1650,950,-1)))]; ff('locke',960,545,.76,.80,1060,1570,yaw=.3*math.sin(T*3)*(t>b),look=(math.sin(T*3),0) if t>b else (0,0),mth='grin' if t<b else 'wobble',sweat=t>b,eyes=1.25,brow=.8*(t>b)); S.title('NOBODY LAUGHS',t,.2,b,WH,z=X(140,112)); S.title('THEY BELIEVE HIM',t,b,99,RED,z=X(140,104))
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T):
    S.bg('street',z=1.3,blur=4); cu('locke',960,540,50,-20,s=X(1.,.86),yaw=.5*math.sin(T*4),look=(math.sin(T*4),.2),mth='teeth',sweat=True,eyes=1.3,brow=.9,hl=(-230,-40),hr=(230,-40),al=-100,ar=-80); L=[(160,10,1),(400,170,1),(1520,910,-1),(1780,1060,-1)]; [ (tube([(X(xw,xt),G.H+60),(X(xw,xt)+f*X(60,30),X(900,1400)+20*math.sin(T*8+i)),(X(xw,xt)+f*X(130,60),X(700,1190)+30*math.sin(T*9+i))],X(100,90),((150,84,120),(96,170,180),(74,84,140),(120,100,76))[i],10),hand(X(xw,xt)+f*X(130,60),X(680,1170)+30*math.sin(T*9+i),X(1.9,1.7),(248,204,170),'open',-90+f*12)) for i,(xw,xt,f) in enumerate(L)]; S.title('MORE MOON!',t,rel('h1','everybody')-.1,99,YEL,z=X(160,150))
def sunray(x,y,r,T): glow(x,y,r*3.4,(255,226,120),230); [line([(x+a*math.cos(q),y+a*math.sin(q)) for a in(r*1.25,r*1.7)],16,(255,190,50)) for q in np.arange(0,6.28,.52)+T*.4]; shp(ell(x,y,r,r),(255,214,70),9,.1)
@shot('h2')
def h2(t,d,T):
    S.bg('capeday',z=1.08); sx,sy=X(1560,830),X(230,560); sunray(sx,sy,X(100,90),T); b=rel('h2','facing'); scope(X(1000,470),X(1000,1450),X(1.25,1.05),-40,T); t>b and (lambda u:(line([(sx-60,sy+50),(lerp(sx,X(1390,790),u),lerp(sy,X(330,890),u))],60,(255,240,150),a=150)))(eo((t-b)/.3)); x=X(lerp(500,60,eio(t/2.4)),lerp(260,60,eio(t/2.4))); man('john',X(420,220)-X(200,140)*t,X(1020,1500),X(.62,.62),T,yaw=-.6,walk=T*1.4,look=(-.6,0),mth='smile',eyes=.5); S.title('LAST DAY',t,.1,rel('h2','somebody'),WH); S.title('OOPS',t,rel('h2','facing'),99,RED,z=X(180,180),x=X(480,540))
@shot('h2','giant',-.3)
def h2b(t,d,T):
    b=rel('h2','burns'); S.bg('observ',z=1.08); shp(rr(G.W*.545,-40,G.W*.275,G.H*.42+30,4),(130,204,244),12,0); cloud(G.W*.68,G.H*.2,X(.7,.5)); lx,ly=X(560,300),X(560,820); wx,wy=X(1420,790),X(620,1080); u=eo(t/.4); G.c.drawPath(poly((X(-20,-20),X(60,520)),(lx,ly-X(230,200)),(lerp(lx,wx,u),lerp(ly,wy,u)-14),(lerp(lx,wx,u),lerp(ly,wy,u)+14),(lx,ly+X(230,200)),(X(-20,-20),X(420,800))),P((255,238,150),170)); q=eo((t-b)/1.4) if t>b else .04; R_=X(250,220)*q; pts=[(wx+R_*(1+.10*math.sin(a*5))*math.cos(a),wy+R_*(1+.10*math.sin(a*5))*math.sin(a)) for a in np.linspace(0,6.28,17)[:-1]]; glow(wx,wy,R_*2+120,(255,170,70),220); shp(sm(pts),(130,200,240),12,0); G.c.drawPath(sm(pts),LN(26,(255,130,50))); ink(sm(pts),8)
    t>b and [flame(wx+R_*math.cos(a),wy+R_*math.sin(a)+10,X(.62,.55)*(.6+.4*math.sin(i*3+T*4)**2),T,i) for i,a in enumerate(np.linspace(.2,6.0,9))]; lens(lx,ly,X(230,200),ang=8,kx=.42); tube([(lx,ly+X(250,220)),(lx,X(1000,1460))],30,(176,120,76),9); t>b+.5 and man('john',X(980,560),X(1050,1520),X(.62,.62),T,yaw=.5,look=(.9,-.4),mth='big',eyes=1.45,up=1.2,brow=.9,hl=(-220,-60),hr=(220,-60),al=-110,ar=-70); 0 and man('john',X(980,300),X(1050,1560),X(.80,.72),T,yaw=.5,look=(.9,-.2),mth='big',eyes=1.45,up=1.2,brow=.9,hl=(-110,-200),hr=(110,-200),al=-70,ar=-110); S.title('THE LENS IS A LASER',t,99,99); say('NOT GOOD.',X(980,330),X(330,560),t,b+.8,z=X(100,96),tail=(0,60))
@shot('h3',None,-.05)
def h2c(t,d,T): b=rel('h3','No'); S.bg('moon',z=1.12); r=lerp(X(560,560),X(150,150),eio((t-b)/.7)) if t>b else X(560,560); beaver(X(960,540),X(1010,1420) if t<b else X(1010,1420),X(1.5,1.4),T,(0,0),'smile' if t<b else 'o',hr=(170,-250+30*math.sin(T*10)),up=.4,eyes=1.1); iris(1,r,X(960,540),X(690,980)); say('Bye!',X(1480,250),X(260,560),t,.3,b,z=X(110,96),tail=X((-170,60),(60,60))); S.title('NO MORE MOON',t,b,99,WH,z=X(150,116))
# ------------------------------------------------------------ I
@shot('i1')
def i1(t,d,T): b=rel('i1','Just'); S.bg('street',z=1.12,x=-40); crowd((('lady',240,120,1),('gent',560,300,1),('rival',900,520,1)),30,look=(.9,0),mth=['flat','flat','sad'],brow=-.8,hl=(-70,60),hr=[(70,60),(70,60),(300,-60)],pr=['open','open','point'],ar=[None,None,-10]); ff('locke',1500,890,.80,.76,1010,1520,yaw=-.4,look=(-.8,0),mth='wobble',sweat=True,eyes=1.25,up=.5); say('Admit it.',X(840,460),X(270,560),t,b,z=X(110,100),tail=(0,60))
@shot('i1','And',-.05)
def i1b(t,d,T):
    b=rel('i1','until'); S.bg('office',z=1.34,blur=4); cu('locke',960,540,30,60,yaw=.2,look=(0,0) if t<b else (.6,-.6),mth='flat' if t<b else 'smirk',eyes=1. if t<b else .8,brow=-.3,hl=(-120,120),hr=(110,120),up=.6*(t>b)); S.title("CAN'T CONFESS",t,rel('i1',"can't"),b,RED,z=X(140,112)); say(X('Not till|Scotland|writes back.','Not till Scotland|writes back.'),X(1540,540),X(400,520),t,b+.15,z=X(100,88),tail=X((-190,40),(0,50)))
@shot('i2')
def i2(t,d,T):
    b=rel('i2','Still'); S.bg('office',z=1.08); K=CAST['locke']; h0=K['hair']; K['hair']=(236,232,226); K['beard']='full'; writer('locke',900,520,T,0,1,pen=False,yaw=0,look=(0,0) if t>b else (.8*math.sin(T*1.2),0),mth='flat',eyes=.6,hr=(170,205-14*(int(T*5)%2)),pr='open',ar=30,breath=.4); K['hair']=h0; K.pop('beard'); W_=lambda x,y,q:[line([(x,y),(x+q*220*math.cos(a),y+220*math.sin(a))],4,(240,240,250)) for a in(.05,.5,1.0,1.5)]+[line([(x+q*r_*math.cos(a),y+r_*math.sin(a)) for a in(.05,.5,1.0,1.5)],3.5,(240,240,250)) for r_ in(70,130,190)]; W_(0,0,1); W_(G.W,0,-1); W_(X(1560,820),X(900,1420),-1); line([(X(1300,250),0),(X(1300,250),X(300,640)+20*math.sin(T*2))],4,(240,240,250)); x,y=X(1300,250),X(320,660)+20*math.sin(T*2); [line([(x,y),(x+q*50,y-20+i*22),(x+q*66,y+14+i*22)],7) for q in(-1,1) for i in range(3)]; shp(ell(x,y,34,30),(80,66,100),7,.1); [(G.c.drawCircle(x+q*11,y-4,9,P(WH)),G.c.drawCircle(x+q*11,y-4,4,P(IN))) for q in(-1,1)]
    S.title('191 YEARS AGO',t,.3,b,YEL,z=X(140,112)); S.title('STILL WAITING',t,b,99,WH,z=X(140,112))
# ------------------------------------------------------------ J
@shot('j1')
def j1(t,d,T): e=eio((t-.6)/(d-.7)); M=mp()[0]; a=M.xy(*CT); mapshot(T,lerp(.35,1.,e),lerp(1.05,X(2.2,1.9),e),lerp(G.W/2,a[0]-X(100,60),e),lerp(G.H/2,a[1]+X(130,60),e)); S.title('MONTHS LATER',t,rel('j1','Months')-.05,99,YEL,z=X(140,116))
@shot('j1','somebody',-.35)
def j1b(t,d,T): u=eo(t/.8); S.bg('capeday',z=1.08); ff('john',1330,790,.90,.88,1040,1540,yaw=-.5,look=(-.8,.2),mth='smile',hl=(-240,40) if t>.7 else (-130,240),pl='open',al=180); ff('dandy',lerp(100,620,u),lerp(20,330,u),.90,.88,1040,1540,yaw=.6,walk=T*1.8 if t<.8 else None,look=(.8,0),mth='grin',hr=(270,20),pr='fist',ar=0,hold_r=lambda a,b,c_:paper(a+60,b-40,200,1,6,pic=pbat)); say(X('You are a genius, sir!','You are|a genius, sir!'),X(960,360),X(170,440),t,.9,z=X(96,86),tail=X((-240,70),(0,40)))
@shot('j2',cap=False)
def j2(t,d,T): b=rel('j2','what'); S.bg('capeday',z=1.3,blur=5); cu('john',960,540,20,80,yaw=0,look=(0,.8) if t<b else (0,0),mth='o',talk=tp(),eyes=1.2 if t<b else 1.5,up=1.2,brow=.8,hl=(-170,60),hr=(170,60),pl='fist',pr='fist',held=lambda a,p:paper(0,-400,330,1,0,pic=pbat),nod=.2 if t<b else -.2); say('I saw...' if t<b else 'I saw WHAT?',X(1530,540),X(420,440),t,0,z=X(110,126),tail=X((-180,40),(0,60)))
@shot('j3')
def j3(t,d,T): S.bg('capeday',z=1.14); ff('john',960,540,1.0,.98,1080,1590,yaw=.15,mth='grin',talk=.9*abs(math.sin(T*11)),eyes=.1,lean=-9+4*math.sin(T*11),tilt=-6,hl=(-60,60),hr=(60,60),up=.6); say('Ha ha ha!',X(1480,540),X(420,460),t,.2,z=X(120,112),tail=X((-190,60),(0,60)))
@shot('j3','But',-.05)
def j3b(t,d,T):
    W_=[('English','BAT PEOPLE?',(214,60,70),330,300,300,400),('French','DES CASTORS?',(50,90,190),1560,700,330,520),('Italian','CAPRE BLU?',(40,140,90),380,300,760,640),('German','MOND-BIBER?',(180,120,20),1540,720,800,760)]; n=sum(t>rel('j3b',w[0]) for w in W_); S.bg('observ',z=1.1); r=rng(6); [envl(X(960,540)+r.uniform(-1,1)*X(900,520),((T*r.uniform(420,700)+i*211)%(G.H+200))-100,X(.55,.5),T*60*(1 if i%2 else -1)+i*31) for i in range(6+n*7)]; ff('john',960,540,.94,.72,1060,1560,yaw=.35*math.sin(T*3),look=(math.sin(T*5),-.4),mth=('flat','flat','sad','teeth','wobble')[n],eyes=1.05+.09*n,brow=.2*n,up=.5,sweat=n>2,hl=(-150,-20*n+60),hr=(150,-20*n+60)); [stick(q,X(xw,xt),X(yw,yt),(-5,4,5,-4)[i],pop(t,rel('j3b',w)),PAP,c_,z=X(74,62)) for i,(w,q,c_,xw,xt,yw,yt) in enumerate(W_)]
def envl(x,y,k,r):
    with at(x,y,k,r): shp(rr(-110,-70,220,140,6),(255,248,228),7,.05); line([(-104,-64),(0,20),(104,-64)],6); shp(ell(0,14,22,20),(206,50,60),5,.1)
@shot('j4')
def j4(t,d,T):
    b=rel('j4','pestered')-.05; h=rel('j4','ridiculous')-.05; S.bg('parlor',z=1.1); ff('aunt',860,480,.88,.94,1080,1580,yaw=.1,look=(0,.7) if t<h else (0,0),mth='o' if t<h else 'smirk',eyes=1.1,up=.6,hl=(-120,40),hr=(150,40),pl='fist',pr='fist',held=lambda a,p:(shp(rr(-120,-600,250,210,4),(255,250,234),7,.04),[line([(-96,-566+i*30),(100-(i%3)*24,-566+i*30)],5,(120,110,140)) for i in range(6)])); S.title('DEAR AUNT CAROLINE,',t,.2,b,WH,z=X(120,92)); S.title('PESTERED!',t,b,h,RED); S.title('"RIDICULOUS HOAX"',t,h,99,YEL,z=X(140,104)); say('Oh, John.',X(1430,540),X(420,1300) if False else X(420,620),t,h+.9,z=X(92,80),tail=X((-200,40),(0,50)))
@shot('j5',cap=False)
def j5(t,d,T):
    b=rel('j5','Just'); S.bg('cape',z=1.14+.05*t/d); scope(X(1330,820),X(980,1440),X(.95,.80),-40,T); ff('john',760,380,.96,.92,1060,1520,yaw=.1,look=(0,0),talk=tp(),mth='flat',eyes=.8 if t<b else .95,brow=.4,hl=(-190,-10) if t>b else None,hr=(190,-10) if t>b else None,al=-110 if t>b else None,ar=-70 if t>b else None,up=.7*(t>b)); say('I look at stars.' if t<b else 'Just stars.',X(340,470),X(290,500),t,0,z=X(88,96),tail=(X(210,-20),X(50,60)))
# ------------------------------------------------------------ K
@shot('k1')
def k1(t,d,T):
    b=rel('k1','keeps'); S.bg('street',z=1.12+.06*t/d,y=20); ff('boy',X(960,540),540,.76,.78,1030,1510,yaw=0,look=(0,0),mth='smile' if t<b else 'grin',hl=(-190,-20),hr=(190,-20),al=-110,ar=-70,up=.8,eyes=1. if t<b else 1.1); say('Sorry? Nope.',X(1440,540),X(500,620),t,rel('k1','sorry')-.1,b,z=X(92,86),tail=X((-280,60),(0,60)))
    if t>b: y=int(lerp(1835,1950,eo((t-b)/(d-b-.4)))); S.title(str(y),t,b,99,YEL,z=X(220,220)); [paper(X(960,540)+q*X(330+i*170,200+i*110),X(930,1420)-abs(math.sin(T*5+i))*X(150,140),150,1,q*(10+i*9)) for q in(-1,1) for i in range(3)]
@shot('k2')
def k2(t,d,T): S.bg('rayb',z=1.1); scope(X(960,540),X(970,1360),X(1.12,1.12),-42,T); xout(X(960,540),X(560,960),X(300,300),eo((t-rel('k2','telescope'))/.2)); S.title("DON'T NEED THIS",t,.3,99,WH,z=X(140,108))
@shot('k2','just',-.35)
def k2b(t,d,T): b=rel('k2','penny'); S.bg('rayy',z=1.1); e=spring(t-.05,1.6,4); penny(X(960,540),X(590,960),X(2.7,2.7)*max(.02,e),lerp(-90,0,eo(t/.5))+3*math.sin(T*3)); S.title('JUST A PENNY',t,b-.4,99,WH,z=X(150,122),y=X(170,430))
@shot('k3')
def k3(t,d,T):
    b=rel('k3','opens'); S.bg('moon',z=1.2-.12*eio(t/d)); hut(X(1250,650),X(950,1400),X(1.5,1.2),T); x=X(lerp(1100,560,eo(t/1.5)),lerp(560,330,eo(t/1.5))); beaver(x,X(1010,1470),X(1.3,1.2),T,(0,.4) if t<b else (0,.7),'smile',walk=T*1.8 if t<1.3 else None,specs=True,hl=(-116,-190) if t>b-.2 else (-96,-120),hr=(116,-190) if t>b-.2 else (96,-120),held=(lambda a,p:paper(0,-120,lerp(90,250,eo((t-b+.2)/.35)),1,0,'PEOPLE|ON EARTH?!',None,'THE EARTH')) if t>b-.2 else (lambda a,p:shp(rr(p[0]-14,p[1]-70,30,130,14),PAP,6,.1)))
@shot('k4',cap=False)
def k4(t,d,T):
    b=rel('k4','On'); h=rel('k4','Come')-.05; S.bg('moon',z=1.36,blur=2,x=X(-130,-60)); x,y=X(960,540),X(1130,1600); s=X(2.1,1.95); shp(sm([(x-X(420,400),y+60),(x-X(400,380),y-X(480,470)),(x,y-X(560,540)),(x+X(400,380),y-X(480,470)),(x+X(420,400),y+60)]),(206,84,96),10,.10); beaver(x,y,s,T,(0,.6) if t<b else (0,0) if t<h else (.7,-.6),'smile' if t<h else 'smile',talk=tp(),specs=True,eyes=1.15 if t<h else .7,up=1. if t<h else .1,brow=.5 if t<h else -.5,hl=(-128,-150),hr=(128,-150),held=lambda a,p:paper(0,-70,236,1,1.5*math.sin(T*3),'PEOPLE|ON EARTH?!',lambda:(G.c.drawRect(R(-160,-96,320,196),P((130,190,240))),man('gent',0,250,.42,.3,yaw=0,mth='gasp',legs=False)),'THE EARTH')); say('People?' if t<b else 'On Earth?' if t<h else 'Come on.',X(1520,540),X(330,430),t,0 if t<b else b if t<h else h,z=X(126,136),tail=X((-190,60),(0,50)))
# ------------------------------------------------------------ reel hooks
@shot('m1')
def m1(t,d,T): h=rel('m1','And'); moonface(t,d); hut(X(1430,770),X(930,1330),X(1.25,1.0),T); beaver(X(700,400),X(1010,1460),X(1.55,1.4),T,(0,0),'grin',hr=(166,-250+24*math.sin(T*9)) if t<h else (170,-160),eyes=1.1,up=.5); S.title('MOON BEAVER',t,-.3,h,YEL,z=X(170,140)); S.title('HE OWNS A HOUSE',t,h,99,WH,z=X(150,106))
@shot('m2')
def m2(t,d,T): b=rel('m2','You'); S.bg('capeday',z=1.12); ff('locke',420,240,.86,.86,1040,1540,yaw=.5,look=(.8,0),mth='wobble' if t<b else 'grin',sweat=t<b,eyes=1.2,up=.5,hr=(120,-110) if t<b else (280,-20),pr='open',ar=-90 if t<b else 0,hold_r=None if t<b else lambda a,c_,e:(line([(a+30,c_),(a+100,c_-30)],10,(200,150,90)),flame(a+108,c_-26,.32,T))); scope(X(1230,740),X(1010,1480),X(1.15,.95),-42,T); t>b and [flame(X(1230,740)+a*X(1.15,.95),X(1010,1480)+q*X(1.15,.95),X(1.,.85)*eo((t-b-i*.1)/.3),T,i) for i,(a,q) in enumerate(((-200,-120),(-60,-320),(110,-440),(230,-540),(40,-20))) if t>b+i*.1]; S.title('HOW DO YOU END IT?',t,.1,b,WH,z=X(140,98)); S.title('LIKE THIS.',t,b+.2,99,RED)
@shot('m3')
def m3(t,d,T): b=rel('m3','And'); S.bg('cape',z=1.12+.05*t/d); u=t/d; [bat(X(lerp(2100,-200,(u*1.1+i*.33)%1.15),lerp(1250,-150,(u*1.1+i*.33)%1.15)),X((520,620,570)[i],(860,900,880)[i])+20*math.sin(T*3+i),X(.36,.32),T,fly=True,seed=i,flip=True,mth='grin') for i in range(3)]; cu('john',960,540,60,90,s=X(.94,.86),yaw=.1,look=(0,0),mth='smile',eyes=1. if t<b else 1.1,blink=1.0<t<1.1,hl=(-130,120),hr=(200,-120+20*math.sin(T*8)) if t>b else (130,120),ar=-80 if t>b else None); S.title('HE FOUND ALIENS',t,-.3,b,YEL,z=X(150,112)); S.title('NOBODY TOLD HIM',t,b,99,WH,z=X(150,108))
S.ready(); S.end=S.L['k4'][1]+1.1
REELS=dict(r1='a1 a2 a3 a4 b2 f2 f3 f4 g1 g2 m2 h2 h3 i1 i2',r2='m1 b2 c2 c3 c4 c5 d1 d2 d3 e1 e2 e3 e4 k3 k4',r3='m3 a1 a4 b2 b3 b4 b5 f1 j1 j2 j3 j3b j4 j5')
CUES=[('a1',None,.1,'steps',.25),('a1','one',0,'bell',.3),('a1','page',0,'papr',.4),('a2','germs',.1,'stampy',.35),('a2','Blue',0,'boing',.3),('a3','lives',0,'ding',.3),('a4',None,.2,'whoosh',.5),('a4','With',0,'whoosh',.4),('a5','And',.35,'boing',.25),('b1',None,.3,'papr',.4),('b1','cheap',0,'bell',.25),('b2','Sir',0,'ding',.25),('b3','telescope',-.1,'creak',.25),('b4',None,.3,'whoosh',.3),('b4','phone',0,'stampy',.35),('b4','just',.1,'splash',.35),('b5','weird',.2,'whoosh',.35),('c1','monster',0,'boom',.35),('c1','lens',.15,'clang',.3),('c1','weighs',.1,'stampy',.5),('c2','And',0,'click',.35),('c2','flowers',0,'ding',.25),('c3',None,0,'click',.35),('c3','flap',0,'boing',.3),('c3','Like',.4,'click',.4),('c4',None,.2,'engine2',.2),('c4','Nobody',.35,'boing',.35),('c5',None,0,'click',.35),('c5','And',0,'steps',.5),('d1','beaver',0,'pop',.4),('d1','It',.2,'boing',.25),('d1','smoke',0,'exhale',.4),('d2','fire',0,'chop',.35),('d3',None,-.1,'bell',.3),('d3',None,.5,'steps',.35),('e1','big',0,'drumm',.4),('e2',None,.1,'whoosh',.5),('e2','Bat',0,'thunder',.4),('e3','talk',.6,'splash',.5),('e3','shake',0,'splash',.5),('e3','shake',.4,'splash',.4),('e4','things',0,'stampy',.45),('e4','twice',0,'papr',.4),('f1',None,0,'cheer',.4),('f1','The',.2,'papr',.4),('f1','Other',.2,'brush',.35),('f1','Other',1.,'brush',.35),('f3','closed',0,'stampy',.5),('f3',None,.2,'creak',.25),('f4','Yeah',0,'pop',.5),('f4','He',.0,'stampy',.35),('g1',None,.6,'brush',.3),('g1','really',.1,'pop',.35),('g2','chimney',0,'ding',.3),('g3','math',0,'chop',.3),('g3','four',0,'drumm',.35),('g4',"I'll",0,'brush',.4),('g4','They',0,'gasp',.35),('h1',None,.4,'cheer',.4),('h2','facing',0,'shing',.3),('h2','burns',0,'boom',.45),('h2','burns',.3,'exhale',.35),('h3','No',.2,'click',.4),('i1','Just',0,'drumm',.35),('i1',"can't",0,'boing',.2),('i2',None,.3,'creak',.35),('i2','Still',.4,'click',.35),('j1',None,.3,'splash',.3),('j1','hands',0,'papr',.4),('j2','what',0,'boing',.3),('j3b','English',0,'papr',.4),('j3b','French',0,'papr',.4),('j3b','Italian',0,'papr',.4),('j3b','German',0,'papr',.4),('j4','ridiculous',0,'boing',.2),('k1','sorry',0,'boing',.2),('k1','keeps',.1,'papr',.4),('k1','keeps',.7,'papr',.4),('k2','telescope',.05,'stampy',.4),('k2','penny',0,'bell',.4),('k3','opens',-.1,'papr',.5),('k4','Come',-.1,'papr',.3),('m1',None,.0,'pop',.5),('m1','house',0,'ding',.3),('m2','You',.1,'boom',.4),('m3',None,.1,'whoosh',.4),('m3','And',0,'boing',.25)]
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('moon',z=1.06); bat(1600,1010,.55,1.3,fly=True,mth='grin',flip=True); hut(1080,960,1.0,1.3); beaver(560,1120,2.05,1.3,(0,0),'grin',specs=True,eyes=1.1,up=.6,hl=(-128,-150),hr=(128,-150),held=lambda a,p:paper(0,-74,236,1,-2,'LIFE ON|THE MOON!',None)); return lambda:(big('THIS WAS',1290,190,150,WH,None,-2),big('ON PAGE ONE',1290,350,170,YEL,None,-2,1.,1120))
    def c1():
        S.bg('street',z=1.06); man('gent',540,1720,1.22,1.3,yaw=0,mth='gasp',eyes=1.4,up=1.1,hl=(-190,70),hr=(190,70),pl='fist',pr='fist',held=lambda a,p:paper(0,-372,400,1,-2,'LIFE ON|THE MOON!',pbeav)); return lambda:(big('A ONE-CENT',540,330,140,WH,None,-2),big('MOON LIE',540,490,190,YEL,None,-2,1.,960))
    def c2():
        S.bg('moon',z=1.06); hut(780,1330,.95,1.3); beaver(400,1500,1.75,1.3,(0,0),'grin',hr=(170,-250),eyes=1.1,up=.6); return lambda:(big('THIS BEAVER',540,400,140,WH,None,-2),big('LIVES ON THE MOON',540,560,150,YEL,None,-2,1.,960))
    def c3():
        S.bg('cape',z=1.06); [bat(x,y,.34,1.3+i,fly=True,mth='grin',flip=i==1) for i,(x,y) in enumerate(((230,900),(880,960)))]; man('john',540,1980,1.30,1.3,yaw=.1,mth='smile',hr=(230,-130),ar=-80,look=(0,0)); return lambda:(big('HE FOUND ALIENS',540,400,150,WH,None,-2,1.,960),big('NOBODY TOLD HIM',540,560,150,YEL,None,-2,1.,960))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg'); art(1080,1920,c3,f'{D}/cover_r3.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
