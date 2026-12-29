import sys; sys.path.insert(0,'/home/claude/ink')
from show import *; import geo
S=Show('/home/claude/ink/island'); at_=S.at; shot=S.shot; YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); WH=(255,255,255)
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    """a character's line, floating over the head"""
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(74,72); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(40,64),G.W-w/2-X(40,64)); 
        line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def cu(kind,xw,xt,dyw=0,dyt=0,s=1.,**k): man(kind,X(xw,xt),X(1660+dyw,2140+dyt),X(1.5,1.62)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.72,st=.86,yw=930,yt=1560,sh=True,**k):
    x,y,s=X(xw,xt),X(yw,yt),X(sw,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def sea_front(y,cols=((40,170,206),(26,140,192)),seed=11,n=2,dy=70): [swell(y+i*dy,cols[i%len(cols)],seed+i,9,S.now+i) for i in range(n)]
def drift(t,d,x=30,y=0): return dict(x=lerp(-x,x,t/d),y=lerp(-y,y,t/d))
def tp(t): return S.talk(S.now)
# islands seen from above: (x,y,scale) in wide / tall
IS=lambda:X([(330,300,1.0),(840,700,.95),(1500,330,1.2),(1640,860,.8),(180,900,.8)],[(270,330,.95),(760,800,.95),(300,1180,1.05),(880,1330,.7),(850,400,.7)])
def fake(x,y,k,t,wake=0.,seed=3,r=0):
    """our ship from above, under leaves"""
    if wake>0: [line([(x-(170+j*70)*k,y+q*(40+j*34)*k),(x-(330+j*110)*k,y+q*(80+j*64)*k)],12*k,(230,250,252),a=220*wake) for q in(-1,1) for j in range(3)]; [G.c.drawCircle(x-(210+60*i+(t*160)%60)*k,y+18*math.sin(i*2+t*5)*k,(26-3*i)*k,P((240,252,252),200*wake)) for i in range(6)]
    with at(x,y,k,r): shp(sm([(-230,-20),(-200,-66),(100,-72),(230,0),(100,72),(-200,66),(-230,20)]),(146,140,126),8,.1); [bush(a,b+34,.62,q,i+seed,6) for i,(a,b,q) in enumerate(((-150,-10,(70,150,74)),(-60,-26,(96,170,80)),(40,-22,(58,132,76)),(120,-6,(96,170,80)),(-110,34,(58,132,76)),(-10,36,(70,150,74)),(80,30,(66,144,78))))]; [palmtop(a,b,.60,i,t) for i,(a,b) in enumerate(((-120,-20),(0,-14),(110,4)))]
@shot(None)
def s0(t,d,T):
    S.bg('top',**drift(t,d,24,14)); L=IS(); [itop(x,y,k,i+3) if i!=1 else fake(x,y,k*.95,T) for i,(x,y,k) in enumerate(L)]; u=t/d; plane_top(X(lerp(-250,2150,u),lerp(-150,1200,u)),X(lerp(760,320,u),lerp(1230,560,u)),X(.62,.66),X(80,64),t=T); b=at_('a1','one',-.1)-S.T0
    S.title('1942',t,at_('a1',"1942",-.1)-S.T0,b,YEL,r=-3); S.title('FIND THE WARSHIP',t,-.3,at_('a1','1942',-.12)-S.T0,WH,r=-2)
@shot('a1','find',-.25)
def s1(t,d,T):
    S.bg('cock',x=30*math.sin(T*.7),y=14*math.sin(T)); lk=math.sin(t*3.2); cu('pilot',960,540,60,-120,s=X(1,.80),yaw=.45*lk,look=(.8*lk,.7),mth='flat',eyes=1.05,brow=-.5,nod=.5,hl=(-120,120),hr=(120,120),pl='fist',pr='fist'); cockpit()
    k=back((t-.15)/.25)
    if t>.15:
        with at(X(1500,790),X(330,440),X(1.,.84)*k,6+2*math.sin(T*2)): card(0,0,430,400); text('WANTED',0,-130,82,(206,46,50),'head'); ship(0,96,.36,T,smoke=0); text('one tiny Dutch ship',0,168,34,IN,'body')
def cockpit():
    c=G.c; c.drawPath(poly((-20,G.H+20),(-20,X(860,1300)),(G.W*.2,X(800,1230)),(G.W*.8,X(800,1230)),(G.W+20,X(860,1300)),(G.W+20,G.H+20)),P((62,66,82))); ink(poly((-20,X(860,1300)),(G.W*.2,X(800,1230)),(G.W*.8,X(800,1230)),(G.W+20,X(860,1300)),close=False),10)
    for i,x in enumerate((.2,.36,.5,.64,.8)): y=X(930,1350); shp(ell(G.W*x,y,X(66,60),X(66,60)),(250,246,230),8,.08); a=-2.4+i*.8+.25*math.sin(S.now*3+i*2); line([(G.W*x,y),(G.W*x+44*math.cos(a),y+44*math.sin(a))],7,(214,50,50))
    for q in(0,1): x=G.W*q; tube([(x,X(860,1300)),(x+(1-2*q)*X(230,120),-30)],34,(86,92,110),9)
@shot('a2',None)
def s2(t,d,T):
    u=t/d; S.bg('top',x=lerp(-60,60,u),z=1.1); L=IS(); W_=[('a2',"there's",'WATER',(120,230,255)),('a2','An','ISLAND',GRN),('a2','More','MORE WATER',(120,230,255)),('a2','another','ANOTHER ISLAND',GRN)]
    [itop(x+30*(1-u),y,k,i+3) if i!=1 else fake(x+30*(1-u),y,k*.95,T) for i,(x,y,k) in enumerate(L)]
    for i,(k,w,tx,col) in enumerate(W_): a=at_(k,w)-S.T0; b=at_(*W_[i+1][:2])-S.T0 if i<3 else 99; S.title(tx,t,a,b,col)
    P_=X([(545,880),(330,300),(1170,930),(840,700)],[(540,560),(270,330),(620,1050),(760,800)]); i=max([j for j,(k,w,*_) in enumerate(W_) if T>=at_(k,w)]+[0]); p0=P_[max(0,i-1)]; e=eio((T-at_(*W_[i][:2]))/.3); x,y=lerp(p0[0],P_[i][0],e),lerp(p0[1],P_[i][1],e); r=X(190,180); c=G.c
    c.drawCircle(x,y,r,LN(30)); c.drawCircle(x,y,r,LN(16,WH)); tube([(x+r*.74,y+r*.74),(x+r*1.4,y+r*1.4)],34,(190,110,70),9); c.drawCircle(x,y,r-10,P((255,255,255),36))
@shot('a3',None,cap=False)
def s3(t,d,T):
    S.bg('cock',x=60*t); cu('pilot',960,540,60,-120,s=X(1,.80),yaw=-.35,look=(-.3,0),mth='flat',talk=tp(T),eyes=.62,tilt=-6*eio(t/.4),hl=(-215,-20),hr=(150,120),pl='open',al=-100,pr='fist',up=.4); cockpit(); say('Just trees.|Heading home.',X(1460,540),X(380,500),t,.05,z=X(96,92),tail=X((-120,60),(20,90)))
@shot('a4',None)
def s4(t,d,T):
    b=at_('a4',"It's",-.1)-S.T0; g=at_('a4','And')-S.T0; e=spring(t-g,2.6,5) if t>g else 0
    S.bg('day',z=1.06+.05*t/d,x=30*t/d); k=X(1.45,.98)*(1+.03*t); x,y=X(960,540),X(850,1130); swell(y-20,(40,170,206),2,6,T); ship(x,y,k,T,1.,1.,smoke=0)
    if t>b:
        H=[('pip',-360,-60,.9),('bosun',-190,-190,-.6),('lanky',250,-120,.5),('cook',60,-330,0)]
        for i,(q,a,h,yw) in enumerate(H):
            u=spring(t-b-i*.14,2.,5); c=G.c; c.save(); c.clipRect(R(x+a*k-200,y+h*k-420*k,420,392*k)); u>0 and man(q,x+a*k,y+h*k+(640-360*u)*k*.55,.42*k,T,yaw=yw*.6,mth=('grin','teeth','flat','grin')[i],eyes=1.15,look=(yw,0),legs=False,blink=False); c.restore(); bush(x+a*k,y+(h+30)*k,.95*k,(96,170,80),i+31,7)
    if e>0:
        with at(x+(360+30*e)*k,y-150*k,k*1.25,-10): tube([(-40,0),(170*e,-16*e)],34,(110,122,142),9); shp(rr(-90,-46,110,90,18),(134,148,168),8,.2)
        bush(x+350*k,y-70*k,.9*k,(70,150,74),77,7)
    say('Hi.',X(170,150),X(420,660),t,b+.55,z=X(90,84),tail=(70,50)); S.title('45 GUYS',t,at_('a4','forty')-S.T0,g,YEL,y=X(160,400)); S.title('+ A CANNON',t,g+.25,99,RED,y=X(160,400))
@shot('b1',None)
def s5(t,d,T):
    S.bg('day',**drift(t,d,30)); x,y,k=X(960,540),X(800,1130),X(1.25,.94); swell(y-24,(40,170,206),2,6,T); b=at_('b1','having')-S.T0; e=eo((t-b)/.5) if t>b else 0; ship(x,y,k,T,crew=True,smoke=.8); sea_front(y+90)
    if e>0:
        r=rng(3); [line([(x+a*k,y-420*k+q),(x+a*k-8,y-420*k+q+34)],7,(190,230,250)) for a,q0 in zip(r.uniform(-260,260,46),r.uniform(0,340*k,46)) for q in [(q0+T*700)%(350*k)]]; cloud(x-20,y-430*k-300*(1-e),1.35*k,(120,122,146),(84,86,112),4); int(T*7)%9==0 and shp(poly((x+60*k,y-400*k),(x+10*k,y-300*k),(x+50*k,y-306*k),(x+16*k,y-220*k),(x+110*k,y-330*k),(x+66*k,y-326*k)),(255,226,80),7,0)
    S.title('ABRAHAM CRIJNSSEN',t,at_('b1','Abraham')-S.T0,b,WH,z=X(130,104)); S.title('WORST. WEEK. EVER.',t,b+.3,99,RED,z=X(120,104))
@shot('b2',None)
def s6(t,d,T):
    b=at_('b2','Now')-S.T0; S.bg('smoke',z=1.06+.05*t/d,**drift(t,d,40)); x,y=X(620,430),X(930,1330); [plane_side(X(2200,1300)-(X(620,460))*max(0,t-at_('b2','sky')+S.T0+1.2)*1. -i*X(-330,-300),X(210,700)+i*X(110,150)+8*math.sin(T*4+i),X(.52,.46),T+i,-1) for i in range(3)]
    man('captain',X(1440,770),X(1680,2150),X(1.42,1.5),T,yaw=-.55,look=(-.8,-.5 if t>b else 0),mth='sad',brow=.8,eyes=1.05,legs=False,tilt=-3,nod=-.3); ship(x,y,X(.62,.60),T,smoke=.6); sea_front(y+40,((150,70,76),(110,54,78)),n=2)
    say('Oh, come on.',X(960,620),X(400,560),t,b+1.9,z=X(80,80),tail=X((130,30),(60,60)))
@shot('b3',None,grade=None)
def s7(t,d,T):
    S.bg('open',**drift(t,d,60)); y=X(800,1180); swell(y-26,(40,170,206),2,6,T); ship(X(760,470)-20*t,y,X(1.0,.78),T,crew=True,smoke=.7); u=t/d; bx,by=X(lerp(300,1650,u),lerp(80,900,u)),X(985,1390); sea_front(y+80,n=1); bike(bx,by,X(.70,.76),T); sea_front(by+18,((26,140,192),),seed=19,n=1); say('Beep beep.',bx,by-X(790,860),t,.9,z=X(76,74),tail=(0,40)); S.title('TOP SPEED: BICYCLE',t,.25,99,YEL,z=X(110,96),y=X(130,420))
def bike(x,y,k,T):
    a=T*7; f=lambda q:(20+62*math.cos(a+q),-92+62*math.sin(a+q))
    with at(x,y,k):
        [(G.c.drawCircle(q*190,-110,104,LN(22)),G.c.drawCircle(q*190,-110,104,LN(8,(210,214,224))),[line([(q*190,-110),(q*190+100*math.cos(T*8+i*.785),-110+100*math.sin(T*8+i*.785))],3,(120,120,136)) for i in range(8)]) for q in(-1,1)]; tube([(-190,-110),(-90,-300),(130,-310),(20,-92),(-190,-110)],18,(226,60,60),7); tube([(190,-110),(130,-310),(110,-390),(180,-400)],16,(226,60,60),7); [line([(20,-92),f(q)],12) for q in(0,3.14)]; shp(rr(-150,-330,110,24,12),(60,50,60),6,.1)
        hip=(-90,-340); [tube([hip,(lerp(hip[0],f(q)[0],.5)+78,lerp(hip[1],f(q)[1],.5)-30),f(q)],52,(70,110,180),7.5) for q in(3.14,0)]; man('kid',-60,-20,.92,T,yaw=.6,lean=12,mth='grin',legs=False,hl=(170,90),hr=(210,80),pl='fist',pr='fist',eyes=1.1,look=(.6,0))
@shot('b4',None)
def s8(t,d,T):
    b=at_('b4','Get')-S.T0; g=at_('b4','Or')-S.T0; S.bg('deck',z=1.08,x=-30+10*t,blur=5); h=.0 if t<g else 1.; cu('captain',960,540,30,260,yaw=.0 if t<b else (-.4 if t<g else .4),look=((-.6,.5) if t<b else (-.9,-.4) if t<g else (.9,-.4)),mth='flat' if t<g else 'wobble',eyes=1. if t<g else 1.3,brow=.2 if t<g else 1.,up=.3+h*.5,hl=(-130,60) if t<b else None,hr=(130,60) if t<b else None,sweat=t>g)
    if t<b:
        with at(X(960,540),X(960,1330),X(1.1,1.0),-3+2*math.sin(T*9)): card(0,0,470,230); text('ORDERS',0,-30,90,(206,46,50),'head'); [line([(-180,20+i*34),(180-60*i,20+i*34)],8,(150,130,130)) for i in range(2)]
    [[(card(X(xw,xt),X(300,470),X(470,440),X(330,300),back((t-a)/.25),r),text(l1,X(xw,xt),X(290,460),X(66,60),IN,'head'),text(l2,X(xw,xt),X(390,550),X(92,82),q,'head')) if t>a else None] for xw,xt,yt,a,r,l1,l2,q in((340,290,560,b,-4,'OPTION A','AUSTRALIA',(40,130,90)),(1580,780,830,g,4,'OPTION B','SINK IT',(206,46,50)))]
@shot('c1',None)
def s9(t,d,T):
    b=at_('c1','If')-S.T0; S.bg('deck',**drift(t,d,20),z=1.06); ff('captain',430,300,.80,.86,980,1500,yaw=.55,look=(.8,.1),talk=tp(T),brow=-.4,mth='flat',hr=(330,-70) if t<b else (240,60),pr='point' if t<b else 'open',ar=-12 if t<b else -30,lean=3)
    for i,(q,xw,xt,s) in enumerate((('lanky',1000,560,.70),('stoker',1210,700,.68),('bosun',1430,850,.70),('pip',1660,985,.70))): ff(q,xw,xt,s,s*.92,960+i%2*30,1440+i%2*50,yaw=-.5 if t<b else (-.5,.4,-.4,.6)[i],look=(-.7,0) if t<b else ((-.7,0),(.9,0),(-.9,0),(.8,0))[i],mth=('flat','sad','flat','gasp')[i],eyes=(1,1,1,1.25)[i],up=.5*(t>b),brow=.5)
    say('1,000+ miles.|Who\'s in?',X(860,420),X(200,570),t,.5,b,tail=X((-170,50),(-20,60))); say('Um...',X(1660,900),X(160,640),t,b+.6,tail=(0,60),z=X(70,70))
@shot('c2',None)
def s10(t,d,T):
    S.bg('deck',z=1.06); ff('captain',360,250,.78,.84,980,1520,yaw=.5,look=(.9,0),mth='flat',eyes=1.,up=.3)
    for i,(q,xw,xt) in enumerate((('lanky',760,430),('stoker',1000,620),('bosun',1240,800),('pip',1480,980))):
        x=X(xw,xt)+X(430,300)*t; y=X(960+i%2*24,1450+i%2*40); s=X(.70,.66); man(q,x,y,s,T,yaw=.65,walk=T*1.5+i*.3,lean=5,look=(.7,0),mth='flat',hl=(40,150),hr=(70,150),pl='fist',pr='fist',hold_r=lambda a,b_,c_:shp(rr(a-50,b_-10,130,92,24),(150,120,84),7,.2))
    say('Bye!',X(1250,740)+X(300,200)*t,X(230,700),t,.35,z=X(80,80),tail=(0,60)); S.title('HALF THE CREW',t,.2,99,RED,y=X(140,430),z=X(110,104))
@shot('c3',None,cap=False)
def s11(t,d,T): S.bg('deck',z=1.35,blur=5); b=at_('c3','Fair')-S.T0; cu('captain',960,540,0,130,yaw=0,look=(0,0),mth='flat',eyes=.8 if t<b else 1.,blink=(.55<t<.7),hl=(-230,-10-20*eio((t-b)/.2)) if t>b else None,hr=(230,-10-20*eio((t-b)/.2)) if t>b else None,al=-110 if t>b else None,ar=-70 if t>b else None,up=.8*(t>b)); say('Fair.',X(1480,540),X(420,430),t,b,z=X(130,120),tail=X((-120,40),(0,60))); say('Honestly?',X(1480,540),X(420,430),t,.0,b-.05,z=X(110,110),tail=X((-120,40),(0,60)))
@shot('d1',None)
def s12(t,d,T):
    b=at_('d1','He')-S.T0; g=at_('d1','He',0)-S.T0+1.6; S.bg('deck',z=1.06+.04*t/d); u=(T*.9)%1.4; plane_top(X(-200+2300*u/1.2,-200+1600*u/1.2),X(200,620),X(.5,.5),90,False); 
    if u<1.2: xs=X(-200+2300*u/1.2,-200+1600*u/1.2); shadow(xs,X(990,1540),X(230,190),60)
    dn=math.exp(-((u-.6)/.18)**2); ff('captain',960,540,.70,.94,1010,1540,yaw=.35*math.sin(T*2.2),look=(math.sin(T*4),-.8),mth='teeth',eyes=1.25,brow=.9,sweat=True,crouch=.55*dn,hl=lerpt((-150,232),(-90,-330),dn),hr=lerpt((150,232),(90,-330),dn),sq=.08*dn)
    s=at_('d1','sky')-S.T0; L=[('SLOW SHIP',at_('d1','slow')-S.T0),('NEW CREW',at_('d1','brand')-S.T0),('PLANES EVERYWHERE',at_('d1','sky')-S.T0)]
    for i,(q,a) in enumerate(L): t>a and t<b and stick(q,X((300,1600,1560)[i],(260,820,540)[i]),X((420,420,760)[i],(620,620,1250)[i]),(-5,4,-3)[i],back((t-a)/.22))
    S.title("CAN'T RUN",t,b,at_('d1','outshoot',-.35)-S.T0,RED); S.title("CAN'T FIGHT",t,at_('d1','outshoot',-.35)-S.T0,99,RED)
def lerpt(a,b,u): return tuple(lerp(p,q,u) for p,q in zip(a,b))
def stick(q,x,y,r,k,col=(255,250,234),tc=IN,z=None): z=z or X(62,60); m=F('head',z).measureText(q); card(x,y,m+70,z*1.75,k,r,col); (lambda:None)(); 
def stick(q,x,y,r,k,col=(255,250,234),tc=IN,z=None):
    z=z or X(62,60); m=F('head',z).measureText(q)
    with at(x,y,k,r): card(0,0,m+70,z*1.75,1,0,col); text(q,0,z*.36,z,tc,'head')
@shot('d2',None)
def s13(t,d,T):
    b=at_('d2','there')-S.T0-.1
    if t<b: S.bg('deck',z=1.3,blur=5); cu('captain',960,540,0,-60,yaw=lerp(-.7,.7,eio(t/b)),look=(lerp(-.8,.8,eio(t/b)),-.2),mth='flat',eyes=1.1,hl=(-70,-190),hr=(70,-190),pl='fist',pr='fist',held=lambda a,b_:[shp(rr(q*46-36+42*yaw_(t,b),-752,72,120,18),(70,76,96),8,.2) for q in(-1,1)])
    else:
        v=t-b; S.bg('open',x=0,z=1.06); w=X(520,380); off=v*X(520,420); [isle(X(300,150)+i*w-off,X(570,1010)+(i%2)*18,X(.95,.80)*(.8+.35*((i*7)%3)/2),i+2,T) for i in range(9)]; sea_front(X(640,1080),n=2); c=G.c; m=skia.Path(); m.setFillType(skia.PathFillType.kInverseWinding); [m.addCircle(G.W/2+q*X(330,230),X(540,960),X(430,400)) for q in(-1,1)]; S.over.insert(0,lambda:(G.c.drawPath(m,P((14,12,24))))); S.title('THOUSANDS!',t,at_('d2','Thousands')-S.T0,99,YEL,y=X(150,430))
yaw_=lambda t,b:lerp(-.7,.7,eio(t/b))
@shot('d3',None,cap=False)
def s14(t,d,T):
    b=at_('d3',"What's")-S.T0; e=eio((t-b+.3)/.4); S.bg('deck',z=1.35+.10*eio(t/d),blur=5); cu('captain',960,540,-20*e,120-20*e,yaw=lerp(-.35,.15,e),look=(lerp(-.7,.1,e),lerp(-.7,0,e)),mth='flat' if t<b else 'smirk',talk=tp(T)*.8,eyes=lerp(1.05,.8,e),brow=-.7*e,hr=(235,-215) if t>b-.1 else (110,60),pr='point',ar=-80,hl=(-120,130)); lx=lerp(X(760,360),X(960,540),t/1.); ly=min(X(110,520),X(-80,300)+t*X(260,280)); leaf(lx+40*math.sin(t*4),ly,X(1.2,1.2),40*math.sin(t*4)); say(X("What's|one more?","What's one more?"),X(1560,540),X(420,420),t,b,z=X(120,104),tail=X((-150,40),(0,50)))
@shot('e1',None)
def s15(t,d,T):
    b=at_('e1','They')-S.T0; r=rng(4)
    if t<b:
        S.bg('jungle',z=1.08,x=-60+60*t); [man(q,X(x-300,xt-260)+X(520,360)*t,X(960+i%2*30,1500+i%2*50),X(.72,.74),T,yaw=.65,run=True,walk=T*2.1+i*.3,lean=10,mth='grin',eyes=1.1,look=(.8,0),hr=(150,-60+20*math.sin(T*13+i)),pr='fist',ar=-70,hl=(-60,130),pl='fist',hold_r=lambda a,b_,c_:axe(a+6,b_-30,14)) for i,(q,x,xt) in enumerate((('bosun',260,150),('pip',640,430),('stoker',1010,700)))]; say('CHAAARGE!',X(1300,540),X(170,560),t,.15,z=X(100,100),tail=(-60,60))
    else:
        v=t-b; S.bg('jungle',z=1.16+.03*v,x=40); 
        for i,(q,x,xt,f) in enumerate((('bosun',420,260,1),('stoker',1500,820,-1))):
            ph=(v*1.7+i*.45)%1; sw=math.sin(min(1,ph/.35)*math.pi/2) if ph<.35 else 1-eio((ph-.35)/.65); px,py=X(x,xt)+f*X(300,190),X(960,1500); hit=math.exp(-8*max(0,ph-.35))*(ph>.35); palm(px,py,X(1.5,1.4),.12*f+.05*hit*math.sin(T*50),i+3,T); man(q,X(x,xt),py+8,X(.78,.76),T,yaw=.6*f,look=(.8*f,0),mth='teeth',brow=-.8,lean=f*lerp(-8,14,sw),hr=lerpt((120*f,-200),(190*f,30),sw),hl=lerpt((90*f,-150),(150*f,60),sw),pl='fist',pr='fist',ar=lerp(-110,20,sw) if f>0 else lerp(-70,160,sw),hold_r=lambda a,b_,c_,sw=sw,f=f:axe(a,b_,f*lerp(-40,80,sw)))
        [leaf(X(960,540)+r.uniform(-1,1)*X(800,460)+40*math.sin(T*3+i),(r.uniform(0,G.H)+v*r.uniform(300,620))%(G.H+100)-50,r.uniform(.5,1.1),T*200+i*40,((80,164,84),(140,200,90))[i%2]) for i in range(22)]
        px=X(-260,-260)+X(420,300)*max(0,v-.8); v>.8 and man('pip',px,X(1040,1640),X(.80,.90),T,yaw=.65,walk=T*2,lean=8,mth='wobble',eyes=1.2,sweat=True,hl=(110,-60),hr=(130,-40),held=lambda a,b_:(bush(120,-430,1.7,(96,170,80),9,8),palm(120,-560,.9,.2,3,T)))
@shot('e2',None)
def s16(t,d,T):
    b=at_('e2','paint',-.5)-S.T0; S.bg('day',**drift(t,d,20)); x,y,k=X(960,540),X(850,1180),X(1.42,.97); swell(y-24,(40,170,206),2,6,T); ship(x,y,k,T,cl(t/(b*.92)),eio((t-b)/(d-b-.5)),smoke=max(0,1-t),anchor=True,flip=1); sea_front(y+90)
    if t>b:
        w=math.sin(T*9); px,py=X(1560,850),X(1160,1500); man('bosun',px,py,X(.80,.72),T,yaw=-.6,look=(-.8,0),mth='smile',hl=(-210,-70+70*w),pl='fist',al=-160,hr=(110,120),hold_l=lambda a,b_,c_:(tube([(a-10,b_),(a-90,b_-20)],16,(196,134,80),6),shp(rr(a-150,b_-60,66,80,10),(130,124,116),7,.1)),hold_r=lambda a,b_,c_:(shp(rr(a-50,b_+10,110,110,12),(120,130,150),7,.2),shp(ell(a+5,b_+12,54,14),(130,124,116),6,0)),legs=False); shp(rr(px-X(260,230),py-X(230,200),X(560,460),X(120,110),14),(176,126,80),9,.1)
    S.title('BYE BYE, DECK',t,at_('e2','deck')-S.T0-.2,at_('e2','They',0)-S.T0+1.3,GRN,z=X(110,104)); S.title('BYE BYE, GUNS',t,at_('e2','guns')-S.T0-.1,at_('e2','And')-S.T0,GRN,z=X(110,104)); S.title('HELLO, ROCKS',t,b+.6,99,YEL,z=X(110,104))
@shot('e3',None)
def s17(t,d,T):
    b=at_('e3','noise')-S.T0; S.bg('deck',z=1.1+.05*t/d); sh=8*math.sin(T*46)*(t>b)*(math.sin(T*5)>-.2); x,y=X(1330,760),X(1010,1560); bush(x-X(210,170)+sh,y,X(2.2,1.7),(58,132,76),4,9); bush(x+X(190,150)-sh,y+6,X(2.1,1.6),(96,170,80),6,9); bush(x+sh,y+20,X(2.6,2.1),(70,150,74),8,9)
    if t>b+.35:
        bl=(t*1.3)%1<.12; S.over.append(lambda:[(G.c.drawOval(R(x+a+q*30-20,yy-(4 if bl else 24),40,8 if bl else 48),P((255,250,200))),(not bl) and G.c.drawCircle(x+a+q*30-5,yy,9,P(IN))) for a,yy in((-90,y-X(180,150)),(110,y-X(140,110))) for q in(-1,1)])
    ff('pip',560,280,.90,.94,1010,1560,yaw=.6,look=(.9,.3),mth='flat' if t<b else 'gasp',eyes=1.05 if t<b else 1.35,up=.9*(t>b),brow=.7,lean=lerp(0,12,eio((t-.5)/.8))-14*spring(t-b-.1,2,4)*(t>b+.1),hl=(-110,60),hr=(150,40)); say('...hello?',X(960,400),X(210,480),t,.9,z=X(84,84),tail=X((-140,50),(-20,60))); 
@shot('e4',None,cap=False)
def s18(t,d,T):
    b=at_('e4',"we've")-S.T0; S.bg('deck',z=1.16); x,y=X(1330,760),X(1010,1560); u=spring(t-.1,1.9,4.5); bush(x-X(210,170),y,X(2.2,1.7),(58,132,76),4,9); monkey(x-X(150,130),y-X(130,130)-X(150,120)*u,X(1.2,1.15),T,(-.6,0),'grin','wave',seed=1); monkey(x+X(170,130),y-X(130,90)-X(150,120)*spring(t-.3,1.9,4.5),X(1.25,1.05),T,(-.7,.1),'o' if t<b else 'smile','hold',item='banana',seed=2); bush(x+X(190,150),y+6,X(2.1,1.6),(96,170,80),6,9); bush(x,y+20,X(2.6,2.0),(70,150,74),8,9)
    ff('pip',560,280,.90,.94,1010,1560,yaw=.0 if t<b else .3,look=(0,0) if t<b else (.8,0),mth='flat',talk=tp(T),eyes=1.3,up=1,brow=.9,sweat=True,hr=X((330,30),(225,-70)),pr='point',ar=X(4,-20),hl=(-150,120)); say("Uh, sir?" if t<b else "We've got|MONKEYS.",X(1000,540),X(190,460),t,0,z=X(110,100),tail=X((-170,60),(-60,60)),col=WH)
@shot('e5',None)
def s19(t,d,T):
    S.bg('deck',z=1.08); ff('captain',470,290,.86,.90,1000,1540,yaw=.5,look=(.8,.1),mth='flat',eyes=.8,hat=False,hl=(-70,120),hr=(90,110),up=.2); x,y=X(1300,770),X(1000,1540); shp(rr(x-X(190,170),y-X(250,240),X(380,340),X(250,240),12),(190,136,86),9,.12); [line([(x-X(190,170),y-X(250,240)*q),(x+X(190,170),y-X(250,240)*q)],6) for q in(.33,.66)]; monkey(x,y-X(250,240),X(1.45,1.45),T,(-.7,0),'grin','wave' if (T*.5)%1<.6 else 'sit',hat='officer',seed=1); S.title('TRUE STORY',t,.1,at_('e5','Two')-S.T0+1.2,YEL,z=X(110,116),x=X(880,540),y=X(150,430)); say('My hat.',X(860,380),X(250,520),t,at_('e5','Two')-S.T0+1.3,z=X(100,92),tail=X((-150,60),(-20,60)))
@shot('e5','And')
def s20(t,d,T):
    b=at_('e5','I')-S.T0; S.bg('deck',z=1.05,x=-30); ff('cook',420,280,.74,.84,1000,1540,yaw=.55,look=(.8,0),mth='grin',hr=(320,20),pr='open',ar=-10,hold_r=lambda a,b_,c_:None); [monkey(X(1000+i*330,620+i*270),X(1000,1540-i*60),X(1.5,1.2),T,(-.8 if t<b else (0,.4)[i],0),'grin','hold' if t<b else 'shrug',seed=i,item='banana' if t<b else None) for i in range(2)]; palm(X(1640,960),X(1010,1540),X(1.7,1.3),-.3,4,T); say('Welcome|to the navy.',X(980,470),X(230,540),t,.2,b,z=X(92,84),tail=X((-190,50),(-20,60))); S.title(X('ISLAND + MONKEYS = REAL ISLAND','MONKEYS = REAL ISLAND'),t,b+.3,99,GRN,z=X(100,96),y=X(130,430))
@shot('f1',None)
def s21(t,d,T):
    b=at_('f1',"There's")-S.T0; S.bg('top',z=1.06+.06*t/d); L=IS(); [itop(x,y,k,i+3) if i!=1 else fake(x,y,k*.95,T) for i,(x,y,k) in enumerate(L)]; x,y,_=L[1]; 
    if t<b: k=back((t-at_('f1',"it's")+S.T0)/.25) if T>at_('f1',"it's") else 0; k>0 and [line([(x-70*k,y-30),(x-20*k,y+40*k),(x+90*k,y-90*k)],w,q) for w,q in((58,IN),(36,GRN))]; S.title('PERFECT.',t,at_('f1','perfect')-S.T0-.1,b,GRN)
    else: S.title('ONE LITTLE PROBLEM...',t,b,99,RED,z=X(120,96))
@shot('f2',None)
def s22(t,d,T):
    S.bg('top',z=1.12); L=IS(); [itop(x,y,k,i+3) for i,(x,y,k) in enumerate(L) if i!=1]; u=eio(t/(d*.9)); x,y,_=L[1]; fake(lerp(x-X(100,300),x+X(560,200),u),y,X(1.05,.95),T,1.); S.title("ISLANDS DON'T MOVE.",t,.02,99,WH,z=X(150,104))
@shot('f3',None)
def s23(t,d,T):
    b=at_('f3',"it's")-S.T0; S.bg('cock',x=20*math.sin(T*9)); cu('pilot',960,540,60,-120,s=X(1,.80),yaw=.5 if t<b-.8 else 0,look=(.6,.8) if t<b-.8 else (0,.6),mth='flat' if t<.9 else 'big',eyes=1. if t<.9 else 1.5,up=1.2*(t>.9),brow=.6,nod=.4,hl=(-120,120),hr=(120,120),pl='fist',pr='fist',shiver=4*(t>.9)); cockpit()
    with at(X(1530,800),X(330,420),X(1,.84)*back((t-.2)/.25) if t>.2 else .001,4): card(0,0,440,360); G.c.save(); G.c.clipPath(rr(-200,-160,400,320,16),True); G.c.drawRect(R(-200,-160,400,320),P((30,150,196))); fake(-40+60*math.sin(t*2),20,.62,T,1.); G.c.restore(); ink(rr(-200,-160,400,320,16),7)
    say('Is that island|SPEEDING?!',X(480,330),X(330,440),t,.9,z=X(90,70),tail=X((190,60),(60,60))); S.title('12 KNOTS',t,at_('f3','twelve')-S.T0,99,YEL,y=X(590,660),x=X(1530,800),z=X(80,76))
@shot('f4',None)
def s24(t,d,T):
    b=at_('f4',"Sun's")-S.T0; S.bg('deck',z=1.3,blur=5); cu('captain',960,540,20,130,yaw=.0,talk=tp(T)*.9,mth='flat',brow=-.8,look=(0,0),hr=(240,-215),pr='point',ar=-80,hl=(-120,120),tilt=2*math.sin(T*3)); S.title('THE RULE',t,.1,99,YEL,x=X(400,540),y=X(360,410),z=X(130,132))
@shot('f4',"Sun's",-.05)
def s25(t,d,T):
    b=at_('f4','Drop')-S.T0; g=at_('f4','and')-S.T0; S.bg('day',z=1.08); c=G.c; x,y,k=X(1000,560),X(820,1160),X(1.15,.92); glow(X(300,240),X(200,640),X(330,280),(255,226,120),230); shp(ell(X(300,240),X(200,640),X(96,84),X(96,84)),(255,214,70),9,.1); [line([(X(300,240)+a*math.cos(q),X(200,640)+a*math.sin(q)) for a in(X(118,102),X(158,138))],13,(255,190,50)) for q in np.arange(0,6.28,.628)+T*.4]
    isle(X(1680,960),y-10,X(1.5,1.15),5,T,4); swell(y-24,(40,170,206),2,6,T); ship(x,y,k,0 if t>g+.4 else T,1,1,smoke=0); sea_front(y+90)
    if t<g: ay=lerp(X(-300,300),X(930,1390),eo((t-b)/.35)) if t>b else -999; t>b and ([line([(X(560,300),ay-200*X(1,.9)-i*40),(X(560,300)+4,ay-222-i*40)],12,(90,90,104)) for i in range(22)],anchor(X(560,300),ay,X(1,.9),4))
    if t>g+.3:
        for i,(q,xw,xt) in enumerate((('pip',470,230),('bosun',760,520),('lanky',1060,830))): man(q,X(xw,xt),X(1330,1790),X(.80,.90),0.,yaw=0,legs=G.H>G.W,mth='teeth',eyes=1.35,look=(.9*math.sin(T*1.7+i),-.6),hl=(-190,-120),hr=(190,-120),al=-90,ar=-90,blink=False,breath=0,front=None,held=lambda a,b_:[bush(q_,-900+0*q_,.55,(96,170,80),7+i,7) for q_ in(0,)]); 
        S.title('NOBODY. MOVE.',t,g+.5,99,WH)
@shot('f5',None,grade='night')
def s26(t,d,T):
    S.bg('night',**drift(t,d,50)); u=t/d; x=X(lerp(500,1400,u),lerp(330,760,u)); y=X(800,1150); k=X(.95,.80); ph=T*1.5; hop=-X(26,24)*abs(math.sin(ph*2*math.pi)); swell(X(900,1290),(24,50,108),4,8,T)
    for q in(-1,1):
        p=2*math.pi*ph+(0 if q>0 else math.pi); fx=x+q*70*k+100*k*math.cos(p); fy=X(930,1330)-90*k*max(0,-math.sin(p)); tube([(x+q*90*k,y-20+hop),((x+q*90*k+fx)/2+40*k,(y+fy)/2+10),(fx,fy-20)],50*k,(246,196,156),8); shp(sm([(fx-34*k,fy),(fx-36*k,fy-40*k),(fx+20*k,fy-40*k),(fx+76*k,fy-10*k),(fx+76*k,fy)]),(58,42,50),7,.2)
    ship(x,y+hop,k,T,1,1,smoke=0,monk=True); swell(X(960,1360),(18,38,90),6,8,T); say('tip toe, tip toe',x,X(230,600),t,.5,z=X(80,72),tail=(0,60)); S.title('SUNSET',t,0,.45,YEL)
@shot('g1',None)
def s27(t,d,T):
    b=at_('g1','And')-S.T0; S.bg('dusk',z=1.05,**drift(t,d,20)); y=X(700,1000); k=X(.62,.52); swell(y-16,(198,104,122),2,5,T); 
    for i,xx in enumerate(X((380,960),(300,760))): ship(xx,y+i*X(30,-100),k,T+i,0,0,smoke=.5,seed=i); bush(xx+40*k,y+i*X(30,-100)-330*k,.7*k*1.4,(96,170,80),i+4,6); palm(xx+300*k,y+i*X(30,-100)-110*k,.6*k,.2,i,T)
    xx=X(lerp(2250,1690,eo(t/1.2)),lerp(1350,760,eo(t/1.2))); yy=X(930,1370); swell(X(790,1180),(124,78,136),4,7,T); ship(xx,yy,X(.95,.62),T,1,1,smoke=0,flip=-1,monk=True); swell(yy+30,(74,62,126),6,8,T); say('We added a bush!',X(480,400),X(250,560),t,b+.2,z=X(80,72),tail=(0,60))
@shot('g2',None,cap=False)
def s28(t,d,T): S.bg('dusk',z=1.3,blur=4); cu('captain',960,540,0,130,yaw=.45*math.sin(t*8)*math.exp(-t*.8),look=(0,0),talk=tp(T),mth='flat',brow=-.8,eyes=.9,hr=(270,-120+24*math.sin(t*14)),pr='open',ar=-75,hl=(-130,120)); say('Nope.',X(440,540),X(400,420),t,.02,z=X(150,130),tail=X((150,50),(0,50)))
@shot('g3',None,grade=None)
def s29(t,d,T):
    b=at_('g3','plane')-S.T0; S.bg('top',z=1.08+.04*t); P_=X(((620,640),(1120,520)),((360,860),(740,1120)))
    for i,(x,y) in enumerate(P_):
        with at(x,y,X(1.15,1.),-14): shp(sm([(-230,-30),(-190,-62),(110,-64),(240,0),(110,64),(-190,62),(-230,30)]),(150,166,184),8,.12); shp(rr(-60,-40,120,80,10),(206,216,226),7,.1); shp(ell(-110,0,28,28),(96,110,132),7,.1); shp(rr(110,-20,50,40,8),(120,134,154),6,.1); bush(10,30,.5,(96,170,80),i+4,6)
    [itop(x,y,k,i+3) for i,(x,y,k) in enumerate(IS()) if i in(2,3,4)] if G.H<G.W else [itop(x,y,k,i+3) for i,(x,y,k) in enumerate(IS()) if i in(0,4)]
    if t>b-.3: u=(t-b+.3)/1.2; plane_top(X(lerp(-300,1500,u),lerp(-250,900,u)),X(lerp(1100,250,u),lerp(1500,500,u)),X(.8,.74),62,t=T); [S.over.append(lambda x=x,y=y:(G.c.drawCircle(x,y,X(270,220)*(2-back((t-b)/.3)),LN(22)),G.c.drawCircle(x,y,X(270,220)*(2-back((t-b)/.3)),LN(13,RED)))) for x,y in P_ if t>b]
    S.title('SPOTTED.',t,b+.25,99,RED)
@shot('g4',None,grade='sad')
def s30(t,d,T):
    b=at_('g4','The')-S.T0; S.bg('smoke',z=1.08+.05*t/d,**drift(t,d,30))
    if t<b: x,y=X(960,540),X(820,1140); u=t/b; k=X(1.05,.86); G.c.save(); G.c.clipRect(R(0,0,G.W,y+10)); 
    if t<b:
        with at(x,y,1,lerp(4,20,u)): ship(0,lerp(20,190,eio(u))*k,k,T,0,0,smoke=1.)
        G.c.restore(); sea_front(y,((150,70,76),(110,54,78)),n=3)
    else: y=X(860,1200); destroyer(X(lerp(1700,1100,(t-b)/(d-b)),lerp(1000,640,(t-b)/(d-b))),y,X(1.05,.82),T,-1,(40,38,56)); sea_front(y+16,((130,62,76),(96,50,78)),n=3)
@shot('g4','Twenty-three',-.25,grade='sad')
def s31(t,d,T):
    S.bg('dusk',z=1.1+.04*t/d); y=X(820,1200); swell(y-60,(124,78,136),4,8,T); r=rng(5)
    for i in range(23): x=X(250,150)+(i%X(8,6))*X(205,156)+r.uniform(-24,24); yy=X(700,960)+(i//X(8,6))*X(120,130)+9*math.sin(T*1.6+i); swim_cap(x,yy,X(.52,.46),8*math.sin(T*1.3+i*2)) if t>i*.02 else None
    S.title('23',t,.1,99,WH,z=X(240,240),r=0,y=X(330,640))
def swim_cap(x,y,k,r):
    with at(x,y,k,r): shp(sm([(-120,0),(-130,-50),(-80,-92),(0,-104),(80,-92),(130,-50),(120,0)]),(253,251,245),9,.16); shp(sm([(-116,14),(-118,-20),(0,-8),(118,-20),(116,14),(0,28)]),(44,58,104),8,.1); line([(-170,34),(-80,24),(0,36),(80,24),(170,34)],10,(240,220,236))
@shot('h1',None,grade='night')
def s32(t,d,T): S.bg('night',z=1.18-.10*eio(t/d)); y=X(790,1180); swell(y-10,(30,58,118),2,5,T); ship(X(960,540),y,X(.42,.40),T,1,1,smoke=0); [swell(y+X(90,110)+i*90,((24,50,108),(18,38,90))[i%2],7+i,8,T) for i in range(3)]; S.title('ALL ALONE',t,at_('h1','all')-S.T0,99,WH,z=X(110,110),r=0,y=X(330,640))
@shot('h2',None)
def s33(t,d,T):
    b=at_('h2','So')-S.T0; g=at_('h2',"'Cause")-S.T0; S.bg('day',z=1.06); x,y,k=X(800,540),X(800,1130),X(1.12,.92); swell(y-24,(40,170,206),2,6,T); br=eio(t/1.2) if t<b else 1-eio((t-b)/2.2)
    if t>g: br=1
    ship(x,y,k,T,1,1,smoke=0,brown=br); sea_front(y+90)
    r=rng(8); t<b and [leaf(x+r.uniform(-420,420)*k+30*math.sin(T*3+i),y-420*k+((r.uniform(0,400)+T*120)%400)*k,.55,T*90+i*50,(176,120,60)) for i in range(16)]
    if b<t<g:
        for i,q in enumerate(('pip','stoker')): u=(t-b); px=X(1980,1200)-X(330,240)*u+i*X(260,240); man(q,px,X(1060,1600),X(.74,.76),T,yaw=-.65,walk=T*1.9+i*.4,lean=-7,mth='flat',sweat=True,hl=(-110,-50),hr=(-90,-40),held=lambda a,b_:bush(-120,-430,1.6,(96,190,90),9,8))
    if t>g: plane_side(X(1560,800),X(260,640)+10*math.sin(T*5),X(.8,.62),T,-1,-4); say('Is that island|...okay?',X(1080,560),X(230,430),t,g+1.2,z=X(84,80),tail=(110,40))
    S.title('LEAVES TURN BROWN',t,.5,b,(240,180,90),z=X(110,100)); S.title('FRESH LEAVES. DAILY.',t,b+.2,g,GRN,z=X(110,96))
_M={}
def mp():
    k=(G.W,G.H)
    if k not in _M:
        M=geo.Map(*X((116.5,-17.5,50),(115.4,-18.4,17.5)),G.W,G.H); f=f'cache/geo_{G.W}.npy'; f='/home/claude/ink/'+f
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType),M.path('Indonesia'),M.path('Australia'))
    return _M[k]
RT=[(112.74,-7.2),(114.1,-7.15),(115.3,-6.85),(117.2,-8.1),(116.75,-8.9),(115.2,-12.5),(113.4,-18.5),(112.6,-24.),(113.6,-28.77),(114.6,-28.77)]
def route(u):
    M=mp()[0]; q=np.array([M.xy(a,b) for a,b in RT[:9]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; v=np.linspace(0,s[-1]*u,60); return np.c_[np.interp(v,s,q[:,0]),np.interp(v,s,q[:,1])]
def US(i): q=np.array([mp()[0].xy(a,b) for a,b in RT[:9]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; return s[i]/s[-1]
def mapshot(t,d,T,u,z,cx,cy,labels=True,ship_=True):
    M,im,I,A_=mp(); cx=cl(cx,G.W/2/z,G.W-G.W/2/z); cy=cl(cy,G.H/2/z,G.H-G.H/2/z); c=S.bgc; c.save(); c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-cx,-cy); c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell())); g0=G.c; G.c=c; geo.light(I,(226,64,40),.55,3); geo.light(A_,(240,170,40),.35,3); q=route(u); line([tuple(p) for p in q],22/z**.5,(40,20,30)); line([tuple(p) for p in q],11/z**.5,(255,236,120)); 
    [(c.drawCircle(*M.xy(*p),15/z**.5,P(IN)),c.drawCircle(*M.xy(*p),9/z**.5,P(WH))) for p in RT[:5]]; labels and (geo.label('Java',*M.xy(*X((109.8,-7.9),(111.6,-8.1))),X(54,60)/z**.5),geo.label('Bali',*M.xy(115.1,-9.7),X(40,50)/z**.5),geo.label('Australia',*M.xy(*X((126,-25),(119.0,-23.3))),X(100,110)/z**.5)); G.c=g0; c.restore(); 
    p=q[-1]; sx,sy=(p[0]-cx)*z+G.W/2,(p[1]-cy)*z+G.H/2; ship_ and ship(sx,sy+10,X(.24,.26),T,1,1,smoke=0); return sx,sy
@shot('h3',None,grade='lamp')
def s34(t,d,T):
    S.bg('night',z=1.3,blur=3); man('captain',X(700,540),X(1660,1960),X(1.45,1.5),T,yaw=.4,look=(.6,.8),nod=.8,mth='flat',eyes=.95,brow=-.2,legs=G.H>G.W,hl=(-60,130),hr=(150,110)); compass(X(1330,560),X(820,1270),X(1.35,1.15),14*math.sin(T*1.7)+30); S.title('NO LIGHTS. NO RADIO.',t,.1,at_('h3','Just')-S.T0,WH,z=X(120,96))
@shot('h3','Island',-.15)
def s35(t,d,T): M=mp()[0]; u=lerp(.02,US(4),eio(t/(d*.85))); a=M.xy(114.9,-7.8); mapshot(t,d,T,u,X(3.0,1.7),a[0],a[1]+X(0,60)); [S.title(w,t,q,q2,YEL,z=X(130,150),y=X(190,900)) for w,q,q2 in(('HOP.',.1,.7),('HOP.',.75,1.35),('HOP.',1.4,99))]
@shot('i1',None)
def s36(t,d,T): b=at_('i1','open')-S.T0; M=mp()[0]; a=M.xy(116.3,-8.7); e=eio((t-b+.4)/1.); w=(G.W/2,G.H/2); mapshot(t,d,T,lerp(US(4),US(5),max(0,e)),lerp(X(3.6,2.3),X(1.,1.),e),lerp(a[0],w[0],e),lerp(a[1],w[1],e)); S.title('THE LAST GAP',t,at_('i1','last')-S.T0-.1,b-.2,YEL,y=X(190,1080)); S.title('NOWHERE TO HIDE',t,b+.3,99,RED,z=X(120,104),y=X(190,960))
@shot('i2',None,grade='night')
def s37(t,d,T):
    S.bg('night',z=1.08); y=X(800,1150); [shp(sm([(X(960,540)+q*X(1100,800),y+40),(X(960,540)+q*X(1000,620),y-X(560,620)),(X(960,540)+q*X(700,440),y-X(480,520)),(X(960,540)+q*X(560,330),y-X(160,200)),(X(960,540)+q*X(500,280),y+40)]),(40,56,96),10,.14) for q in(-1,1)]; swell(y-14,(30,58,118),2,5,T); ship(X(960,540)-X(120,80)+X(60,44)*t,y,X(.62,.46),T,1,1,smoke=0); [swell(y+80+i*80,((24,50,108),(18,38,90))[i%2],7+i,7,T) for i in range(3)]; say('shhh.',X(960,540),X(330,680),t,.6,at_('i2','Nobody')-S.T0+.9,z=X(76,76),tail=(-20,60))
@shot('i2','Nobody',.9,grade='lamp')
def s38(t,d,T):
    S.bg('night',z=1.3,blur=4)
    for i,(q,xw,xt) in enumerate((('bosun',520,250),('captain',960,560),('pip',1400,880))): man(q,X(xw,xt),X(1560,1900+(i==1)*-140),X(1.12,1.06),0 if q!='captain' else T*.2,yaw=(.3,0,-.3)[i],look=(.8*math.sin(T*1.5+i),-.3),mth='wobble',eyes=1.35,brow=.8,up=.6,legs=G.H>G.W,sweat=True,hl=(-50,-150) if i!=1 else (-120,120),pl='open',al=-40,hr=(120,120),blink=False,breath=.2)
    monkey(X(1180,760),X(1020,1330),X(1.0,1.0),0,(math.sin(T*1.5),0),'flat','cover',eyes=1.2,seed=3); 
@shot('i3',None)
def s39(t,d,T): S.bg('dusk',z=1.06); y=X(800,1160); swell(y-14,(198,104,122),2,5,T); ship(X(960,540),y,X(1.05,.86),T,1,1,smoke=0,monk=True); [swell(y+80+i*90,((124,78,136),(74,62,126))[i%2],7+i,7,T) for i in range(3)]; S.title('NOTHING.',t,.15,99,YEL,z=X(180,160)); say('Phew.',X(960,540)-40*X(1,.86),X(330,640),t,.65,z=X(70,70),tail=(0,50))
@shot('j1',None)
def s40(t,d,T):
    S.bg('open',z=1.06); x,y,k=X(960,540),X(840,1170),X(1.3,.95); swell(y-24,(40,170,206),2,6,T); ship(x,y,k,T,1-eio((t-.2)/(d-.7)),0.,smoke=0,crew=t>.6,monk=t>1.6); r=rng(4)
    for i in range(20): a=r.uniform(.1,d*.7); u=t-a; X0=x+r.uniform(-420,420)*k; vx=r.uniform(-420,420); yy=y-200*k-620*u+760*u*u; u>0 and yy<y+60 and (bush if i%3 else leaf)(X0+vx*u,yy,.62*k if i%3 else 1.,*(((96,170,80),i,6) if i%3 else (u*300,)))
    sea_front(y+80); S.title('BYE, JUNGLE!',t,.3,99,GRN)
@shot('j2',None)
def s41(t,d,T):
    b=at_('j2','With')-S.T0; S.bg('port',z=1.05,**drift(t,d,20)); y=X(800,1150); swell(y-20,(40,176,206),2,5,T); e=eo(t/2.6); ship(X(lerp(-500,900,e),lerp(-400,560,e)),y,X(1.05,.80),T,.0,.25,crew=True,smoke=.7,monk=True); sea_front(y+80); S.title('MARCH 15, 1942',t,.05,at_('j2','rolls')-S.T0+.3,YEL,z=X(120,110)); S.title('GERALDTON, AUSTRALIA',t,at_('j2','Geraldton')-S.T0,b,WH,z=X(110,92))
@shot('j2','With',-.05)
def s42(t,d,T):
    b=at_('j2','two')-S.T0; S.bg('port',z=1.12,x=40,blur=2); shp(rr(-40,X(960,1490),G.W+80,X(200,480),0),(196,140,92),9,0); [line([(G.W*i/8,X(960,1490)),(G.W*i/8,G.H)],6,(140,92,62)) for i in range(1,8)]
    if t<b-.1: [man(q,X(xw,xt),X(970,1500),X(.80,.80),T,yaw=.2,legs=True,mth=m,eyes=.45,lean=l,tilt=l*1.5,hl=(-130,240),hr=(130,240)) for q,xw,xt,m,l in(('bosun',480,220,'flat',-4),('captain',960,540,'flat',3),('pip',1420,850,'o',5))]
    else: man('aussie',X(400,250),X(990,1500),X(.78,.88),T,yaw=.5,look=(.9,.2),mth='gasp',eyes=1.45,up=1,hl=(-120,230),hr=(290,60),pr='open',ar=-10); [monkey(X(1100+i*380,600+i*290),X(980,1500),X(1.5,1.32),T,((-.8,0),(.8,-.4))[i],('flat','o')[i],'shrug' if (T*1.1+i*.5)%1<.5 else 'sit',seed=i+1,hat='officer' if i==0 else None) for i in range(2)]; say('...mate?',X(800,430),X(200,560),t,b+.25,z=X(110,96),tail=X((-150,60),(-40,60)))
@shot('j3',None)
def s43(t,d,T):
    S.bg('dusk',z=1.08+.04*t/d); y=X(810,1180); G.c.save(); swell(y-14,(198,104,122),2,5,T); ship(X(960,540),y,X(1.1,.86),T,0,0,crew=True,smoke=.8,monk=True); G.c.restore(); [swell(y+80+i*90,((124,78,136),(74,62,126))[i%2],7+i,7,T) for i in range(3)]; S.title('THE LAST ONE OUT',t,.2,99,YEL,z=X(140,112))
@shot('k1',None)
def s44(t,d,T):
    S.bg('port',z=1.12,x=-60); y=X(760,1120); swell(y-16,(40,176,206),2,5,T); ship(X(1000,560),y,X(1.05,.80),0,0,0,smoke=0); shp(rr(-40,X(880,1300),G.W+80,X(300,700),0),(206,196,184),9,0); [tube([(x,X(900,1320)),(x,X(780,1210))],18,(214,164,74),7) for x in np.arange(80,G.W+100,X(300,230))]; line([(x,X(800,1226)+22*math.sin(math.pi*((x-80)%X(300,230))/X(300,230))) for x in np.arange(80,G.W+100,X(50,38))],13,(196,46,60)); ff('kid',430,270,.62,.70,1010,1530,yaw=.5,look=(.6,-.7),mth='grin',hr=(290,-150),pr='point',ar=-35,eyes=1.1); ff('lanky',760,560,.70,.76,1020,1550,yaw=.3,look=(.4,-.5),mth='smile'); say('Where are|the monkeys?',X(430,330),X(330,700),t,at_('k1','You')-S.T0-.9,z=X(76,74),tail=(0,60)); S.title('YOU CAN VISIT IT',t,.3,at_('k1','You')-S.T0-.95,YEL,z=X(130,112))
@shot('k2',None)
def s45(t,d,T):
    b=at_('k2','So')-S.T0; L=[('RUN',at_('k2','run')-S.T0-.1,-1),('FIGHT',at_('k2','fight')-S.T0-.1,1)]; S.bg('rayb',z=1.1)
    if t<b:
        for q,a,sd in L:
            if t<a: continue
            k=back((t-a)/.22); x,y=X(960+sd*430,540),X(560,900+sd*270)
            with at(x,y,X(1.2,1.1)*k,sd*3): card(0,0,560,330); text(q,0,58,170,IN,'head'); u=eo((t-a-.18)/.2); u>0 and [line([(-220*u,-110*u*s_),(220*u,110*u*s_)],w,c_) for s_ in(-1,) for w,c_ in((50,IN),(30,(226,56,56)))]
    else: S.bg('deck',z=1.3+.08*eio((t-b)/1.),blur=5); cu('captain',960,540,0,-60,yaw=.1,look=(.1,0),mth='smirk',eyes=.8,brow=-.6,hl=(-90,100),hr=(90,90)); monkey(X(1330,830),X(620,1010),X(1.,.9),T,(0,0),'grin','sit',seed=2)
@shot('k3',None,cap=True)
def s46(t,d,T):
    b=at_('k3','And')-S.T0; S.bg('day',z=1.10-.05*eio(t/d)); y=X(880,1300); x=X(1060,540); k=X(.98,.98); swell(y-24,(40,170,206),2,6,T); ship(x,y,k,T,1,1,smoke=0)
    if t>b-.2:
        e=back((t-b+.2)/.3); q=.60*k*e; px,py=x-X(20,10),y-395*k
        man('captain',px-70*q,py+250*q,q,T,yaw=.35,mth='grin',legs=False,lean=-10,hl=(-190,-215),al=-100,hr=(300,40),pr='thumb',ar=0,eyes=.55,brow=.2)
        with at(px,py,q): tube([(-10,-20),(150,-60),(300,-20)],70,(38,52,92),9); tube([(-10,-10),(120,-20),(270,20)],70,(50,68,116),9); [shp(sm([(a-26,b_+30),(a-20,b_-50),(a+20,b_-56),(a+34,b_+30)]),(58,42,50),7,.2) for a,b_ in((330,-20),(300,24))]
        monkey(px+300*k,py+60*k,.95*k*e,T,(-.6,0),'grin','wave',seed=1); bush(px-60*k,py+130*k,1.25*k,(70,150,74),5,7); bush(px+170*k,py+140*k,1.2*k,(96,170,80),8,7)
    sea_front(y+80); S.title('VACATION.',t,b+.45,99,YEL,z=X(130,130),x=X(330,540),y=X(250,400))
@shot('m1',None)
def s47(t,d,T):
    S.bg('deck',z=1.08); ff('captain',400,250,.74,.86,1000,1540,yaw=.45,look=(.8,.1),mth='flat',eyes=.8,hat=False,hl=(-70,120),hr=(90,110),up=.2); L=((960,560),(1450,850))
    for i,(xw,xt) in enumerate(L): monkey(X(xw,xt),X(1000,1540)-X(60,60)*abs(math.sin(T*6+i)),X(1.6,1.35),T,((.3,-.6)[i],-.2),('grin','o')[i],('wave','shrug')[i],hat='officer' if i==0 else None,seed=i+1)
    S.title('NEW RECRUITS',t,-.3,99,YEL,y=X(150,420),z=X(140,126))
@shot('m2',None)
def s48(t,d,T):
    b=at_('m2','So')-S.T0; S.bg('day',**drift(t,d,20)); x,y,k=X(960,540),X(840,1180),X(1.3,.97); plane_side(X(2100,1250)-X(620,420)*t,X(190,560)+10*math.sin(T*4),X(.6,.5),T,-1); swell(y-24,(40,170,206),2,6,T); ship(x,y,k,T,cl((t-b)/2.2),eio((t-b-1)/1.6),smoke=max(0,1-t),crew=t<b+.4); sea_front(y+90); S.title('HIDE!',t,.2,b,RED); S.title('INSTANT ISLAND',t,b+1.6,99,GRN)
@shot('m3',None)
def s49(t,d,T):
    b=at_('m3',"It's")-S.T0; g=at_('m3','And')-S.T0; S.bg('day',z=1.06+.04*t/d); x,y,k=X(960,540),X(840,1160),X(1.3,.97); swell(y-24,(40,170,206),2,6,T); q=eio((t-b)/.5)*(1-eio((t-g)/.6)); ship(x,y,k,T,1-.75*q,1-q,smoke=0,monk=True); sea_front(y+90)
    S.title('ISLAND',t,-.3,b,GRN,z=X(170,160)); S.title('WARSHIP',t,b+.1,g,RED,z=X(170,160)); S.title('1,000 MILES TO GO',t,g+.2,99,YEL,z=X(130,110))
S.ready()
S.end=S.L['k3'][1]+1.1
REELS=dict(r1='a1 a2 a3 a4 b1 b4 d2 d3 e1 e2 f1 f2 f3 f4 f5 j3 k3',r2='m1 m2 e3 e4 e5 f1 f2 f4 f5 j1 j2',r3='m3 f4 f5 h2 h3 i1 i2 i3 j1 j2 j3 k3')
CUES=[('a1',None,.1,'planeby',.5),('a4',"It's",0,'boing',.35),('a4','And',.1,'clang',.35),('b1','having',.1,'thunder',.5),('b1','having',.4,'rain3',.35),('b2',None,.2,'boom',.45),('b2','sky',-.6,'planeby',.45),('b3','guy',-.1,'bell',.45),('b4',None,0,'papr',.3),('b4','Or',0,'drumm',.5),('c2',None,.1,'steps',.4),('c3','Fair',0,'boing',.25),('d1',None,.3,'planeby',.5),('d1','sky',-.3,'planeby',.5),('d2','there',-.2,'click',.4),('d3',"What's",-.05,'shing',.30),('e1',None,.1,'cheer',.35),('e1','They',.35,'chop',.6),('e1','They',.95,'chop',.6),('e1','They',1.55,'chop',.6),('e1','They',2.15,'chop',.6),('e2',None,.1,'leaves',.5),('e2','They',1.4,'leaves',.5),('e2','paint',0,'brush',.45),('e2','paint',.8,'brush',.45),('e3','noise',.1,'leaves',.7),('e3','branches',0,'leaves',.6),('e4',None,.05,'monk',.6),('e4',"we've",.6,'monk',.5),('e5',None,.6,'monk',.4),('e5','what',.4,'monk',.45),('f1','perfect',0,'ding',.35),('f2',None,.1,'engine2',.5),('f3','spots',.2,'gasp',.3),('f4','Drop',.1,'chain',.5),('f4','Drop',.5,'splash',.6),('f5',None,.6,'tip',.5),('g3','plane',-.4,'planeby',.6),('g3','both',0,'drumm',.6),('g4',None,.1,'creak',.35),('g4','destroyer',-.6,'horn',.4),('g4','Twenty-three',0,'toll',.5),('h2',None,.6,'leaves',.5),('h2',"'Cause",.6,'planeby',.4),('h3','compass',0,'click',.35),('h3','Island',.1,'boing',.22),('h3','Island',.75,'boing',.22),('h3','Island',1.4,'boing',.22),('i2','Nobody',.5,'heart',.7),('i2','Nobody',1.5,'heart',.7),('i3',None,.6,'exhale',.4),('j1','dump',0,'splash',.6),('j1','dump',.5,'splash',.6),('j1','whole',.6,'leaves',.5),('j2',None,.5,'horn',.4),('j2','two',.2,'monk',.6),('j3',None,.2,'cheer',.4),('k1','You',.2,'gull',.35),('k2','run',.12,'stampy',.5),('k2','fight',.12,'stampy',.5),('k3','And',.25,'ding',.35),('k3','And',.7,'monk',.4),('m1',None,.1,'monk',.6),('m1','two',0,'monk',.5),('m2',None,.1,'planeby',.6),('m2','So',.2,'leaves',.6),('m2','So',1.4,'leaves',.5),('m3',"It's",0,'clang',.4),('m3','And',.1,'leaves',.5)]
def art(W,H,f,out,q=94):
    """one painted still for a cover"""
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('day',z=1.05); swell(830,(40,170,206),2,6,1); ship(1270,880,1.22,1.3,1,1,smoke=0,monk=True); sea_front(960); man('captain',400,1740,1.45,1.3,yaw=.35,look=(.9,-.1),mth='teeth',eyes=1.3,brow=.8,up=.6,legs=False,sweat=True,hl=(-200,-60),hr=(250,-190),pr='point',ar=-35); return lambda:(big("THAT'S NOT",1290,170,150,WH,None,-2),big('AN ISLAND',1290,330,186,YEL,None,-2))
    def c1():
        S.bg('day',z=1.05); swell(1090,(40,170,206),2,6,1); ship(540,1130,1.02,1.3,1,1,smoke=0,monk=True); sea_front(1220); plane_side(780,640,.62,1.,-1,-6); return lambda:(big('THIS IS A',540,390,130,WH,None,-2),big('WARSHIP',540,560,210,YEL,None,-2))
    def c2():
        S.bg('deck',z=1.06); man('captain',270,1540,.95,1.3,yaw=.5,look=(.9,.1),mth='flat',eyes=.8,hat=False,up=.3); monkey(660,1560,1.75,1.3,(-.5,0),'grin','wave',hat='officer',seed=1); monkey(930,1600,1.2,1.1,(-.5,-.2),'o','shrug',seed=2); return lambda:(big('THE NAVY',540,380,160,WH,None,-2),big('HIRED MONKEYS',540,530,128,YEL,None,-2,1.,960))
    def c3():
        S.bg('night',z=1.05); swell(1120,(30,58,118),2,6,1); ship(540,1160,1.0,1.3,1,1,smoke=0,monk=True); sea_front(1250,((24,50,108),(18,38,90))); return lambda:(big('ONE RULE:',540,420,150,WH,None,-2),big("DON'T MOVE",540,590,168,YEL,None,-2,1.,980))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg'); art(1080,1920,c3,f'{D}/cover_r3.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
