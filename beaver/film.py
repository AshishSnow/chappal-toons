"""Geronimo. every shot = function of local time t and length d."""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/beaver'); from kit import *
V='/home/claude/ink/beaver/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92)
END=K['k3'][1]+1.85
def at_(k,w=None,o=0.,n=0):
    if w is None: return K[k][0]+o
    q=[z[1] for z in WD_ if z[3]==k and re.sub(r'\W','',z[0].lower()).startswith(w)]; return (q[n] if len(q)>n else K[k][0]+.5*(K[k][1]-K[k][0]))+o
def e_(k,o=0.): return K[k][1]+o
def mouth(who,T):
    for k,(a,b,x) in K.items():
        if WHO[k]==who and a-.02<=T<=b: return float(min(1,max(0,_e[min(len(_e)-1,int(T*_sr))]-.12)*1.15))
    return 0.
SH=[]
def shot(t0):
    def d(f): SH.append((t0,f)); return f
    return d
class cam:
    def __init__(s,x=540,y=960,z=1.,r=0.,sh=0.,T=0.): s.a=(x,y,z,r,sh,T)
    def __enter__(s): x,y,z,r,sh,T=s.a; k=pk.c; k.save(); k.translate(540+sh*math.sin(T*71),960+sh*math.cos(T*57)); k.rotate(r+sh*.04*math.sin(T*43)); k.scale(z,z); k.translate(-x,-y)
    def __exit__(s,*a): pk.c.restore()
GT=dict(gog=0)
LAD=[dict(col=(208,126,86),dark=(150,76,56),bow=COR),dict(col=(186,112,96),dark=(128,64,64),bow=TEAL),dict(col=(222,150,92),dark=(160,92,56),bow=PUR)]
def lady(i,x,y,s,**k): beaver(x,y,s,old=False,lash=True,**{**LAD[i],**k})
def sky(T,a=SKY,b=(214,242,240),v=0.,n=5,seed=4,z=1.):
    grad(a,b); r=np.random.default_rng(seed)
    for i in range(n): y=(r.uniform(-300,2200)-T*v)%2600-300; cloud(r.uniform(-100,1180),y,r.uniform(.8,1.7)*z,CR,.95)
def inside(T,dx=0.): # plane cabin, big open door with rushing sky
    flat((196,86,70)); [fi(rr(-400+i*190+dx,-400,16,3000),(168,68,60)) for i in range(12)]
    k=pk.c; d=rr(300+dx,210,620,1120,120); fi(rr(270+dx,180,680,1180,140),(140,54,54)); k.save(); k.clipPath(d,True); grad(SKY,(214,242,240)); r=np.random.default_rng(2)
    for i in range(7): x=(r.uniform(0,1900)-T*2600*r.uniform(.7,1.2))%1900-400; fi(el(x,r.uniform(260,1280),r.uniform(150,300),r.uniform(20,50)),CR)
    k.restore(); fi(rr(-900,1330,3000,1200),(120,46,50)); fi(rr(-900,1330,3000,26),(150,60,56))
# ======================================================= 1 hook
@shot(0)
def s1(t,d,T):
    u=t/d; p=eo(seg(t,.9,1.2)); 
    with cam(560,900,1.02+.10*u,sh=3,T=T):
        inside(T); x=430+150*u+30*math.sin(t*18)*0; flap=math.sin(T*40)
        box(x+70,1335,1.45,0,front=False); beaver(x+70,1310,1.45,lid=.5,look=(.9*(t>.5),.3 if t>.5 else 0),hx=.3*over(t-.5),L=(-90,-150),R_=(90,-150),gog=0,cheek=.05*flap,tail=8*flap,sq=.04*math.sin(T*9)); box(x+70,1335,1.45,0,back=False)
        elmo(-60+150*u,1700,1.25,8,L=(300,-430),R_=(330,-560),look=(1,.2),hx=.8,brow=.6,grin=1,bL=-60,bR=-60,talk=.2)
@shot(at_('a1','thrown',-.1))
def s2(t,d,T):
    sky(T*.3,v=0); mounts(1960,PUR,3,500,-t*200); x=-700+eo(t/.85)*1150+t*120; k=seg(t,.30,d); 
    with cam(sh=5,T=T): plane(x,620,1.15,-6,T); by=720+1700*max(0,t-.34)**1.5; bx=x+120-160*max(0,t-.3)
    if t>.3: 
        with at(bx,by,.62+.5*k,t*560): box(0,80,1.3,0)
        [fi(rr(bx-70+i*60,by-330-i*50,9,210,4),CR,.9) for i in range(3)]
@shot(at_('a2',None,-.06))
def s3(t,d,T):
    sky(T,v=-3400,n=7); lines(-90,T,CR,16,.7,10); f=math.sin(T*46)
    with cam(540,900,1.05+.10*t,-4+3*math.sin(t*6),4,T): beaver(540,1520,2.55,lid=.55,talk=mouth('g',T),cheek=.16+.07*f,look=(0,0),gog=0,brow=-.3,L=(-210,-330+14*f),R_=(210,-330-14*f),tail=30*f*.3,sq=-.04)
# ======================================================= 2 problem
def lake(T,z=0):
    grad((250,206,120),(252,232,180),0,1000); mounts(860,PUR,5,420); ground(850,PIN2,20); fi(R_2(-900,900,2900,360),TEAL); [fi(rr(-200+i*240+20*math.sin(T*2+i),950+(i%3)*80,150,8,4),(120,206,200)) for i in range(7)]; ground(1230,GRASS,20)
R_2=lambda x,y,w,h:rr(x,y,w,h)
@shot(at_('b1',None,-.12))
def s4(t,d,T):
    with cam(540,960-40*t,1.12-.06*over(t),0):
        lake(T); [house(x,1290,1.0*min(1.1,over(t-i*.09)),q) for i,(x,q) in enumerate(((170,COR),(560,TEAL),(930,MUS)))]; [pine(x,1420,1.15*over(t-.2-i*.06)) for i,x in enumerate((60,360,760,1020))]
@shot(at_('b1','beavers',-.12))
def s5(t,d,T):
    """a proud man, his tree, and a buzz saw with a tail"""
    cut_=.62*d; f=ei(seg(t,cut_,cut_+.36)); r=-88*f; sh=10*math.exp(-9*(t-cut_-.36))*(t>cut_+.36)
    with cam(540,1000,1.06+.06*t,0,sh,T):
        grad((250,206,120),(252,232,180)); ground(1330,GRASS,20); house(250,1360,1.55,COR)
        elmo_m=dict(look=(1,-.5 if f==0 else .6)); man(250,1500,.8,T,f,t)
        with at(800,1400,1,r): fi(rr(-34,-560,68,540),BRD); [ci(a,b,c_,PIN2 if i%2 else PINE) for i,(a,b,c_) in enumerate(((0,-690,190),(-130,-600,130),(130,-600,130),(0,-560,150)))]
        fi(pg((766,1400),(834,1400),(834,1372),(800,1350),(766,1372)),WD)
        if t<cut_+.05: [ci(800+(i*37%90)-45+120*((t*4+i*.13)%1),1370-160*math.sin(math.pi*((t*4+i*.13)%1)),11,WD) for i in range(10)]
        v=math.sin(t*95); beaver(900-60*math.sin(seg(t,cut_,cut_+.2)*1.5)+v*9*(t<cut_),1440,.78,rot=-16,hx=-.9,look=(-.8,0) if t<cut_ else (.3,-.9),lid=.2,talk=.5+.5*v if t<cut_ else 0,L=(-170,-190),R_=(-120,-130),old=False,run=None,tail=20*v,smile=1)
def man(x,y,s,T,f,t):
    """a home owner in a vest; not a real person"""
    with at(x,y,s):
        [noodle((q*40,-330),(q*52,-20),0,54,(70,84,140)) for q in(-1,1)]; [fi(rr(q*52-40,-26,86,30,12),INK) for q in(-1,1)]; fi(cv((-100,-600),(100,-600),(120,-420),(96,-310),(-96,-310),(-120,-420)),CR); [fi(rr(-118,-570+i*64,236,22),TEAL) for i in range(4)]; fi(cv((-70,-800),(0,-830),(70,-800),(80,-690),(0,-590),(-80,-690)),SKIN)
        u=seg(t,.0,.1); hh=(-.4,0) if f<.05 else (1,.8); [(fi(el(q*30,-730,24,28),WHT),ci(q*30+12*(1 if f<.9 else 1),-730+(0 if f<.05 else 10),10,INK)) for q in(-1,1)]; fi(el(8,-690,26,24),COR); (pk.c.drawPath(cv((-34,-648),(0,-632),(34,-648),close=False),ST(INK,8)) if f<.05 else fi(el(0,-640,22,28),INK)); fi(cv((-96,-800),(0,-826),(96,-800),(60,-880),(-60,-880)),MUS); fi(rr(-120,-812,240,18,9),MUS)
        noodle((-96,-570),(-190,-400) if f<.05 else (-170,-800),40,40,SKIN); noodle((96,-570),(210,-520+14*math.sin(T*9)) if f<.05 else (180,-800),-30,40,SKIN)
@shot(at_('b3',None,-.05))
def s6(t,d,T):
    """evicted, with suitcases"""
    burst(540,800,MUS,(250,202,92),16,T*.15); ground(1350,COR,14)
    with cam(540,960,1.0+.05*t):
        for i,x in enumerate((180,420,660,900)):
            u=over(t-i*.05); h=abs(math.sin(t*12+i))*34
            beaver(x,1420-h,.72*min(1.15,u),rot=6*math.sin(t*12+i),old=i==1,lid=.45,brow=-.8,look=(.7,0),hx=.5,R_=(150,-60),col=[BR,(178,104,64),(150,80,52),(196,120,76)][i])
            fi(rr(x+62,1370-h,110,80,10),TEAL if i%2 else PUR); pk.c.drawPath(el(x+117,1368-h,22,18),ST(INK,7))
        noodle((1250,520),(900-60*(1-over(t-.15)),640),-90,110,GRN); ci(890,645,70,SKIN); fi(rr(700+60*(1-over(t-.15)),622,180,46,23),SKIN)
@shot(at_('b3','to',-.02,1) if len([1 for z in WD_ if z[3]=='b3' and z[0].lower().startswith('to')])>1 else at_('b3','valley',-.2))
def s7(t,d,T):
    u=io(t/d*1.1); 
    with cam(540,1250-420*u,1.25-.25*u):
        sky(T*.2); mounts(900,PUR,7,620); mounts(1040,(74,118,150),9,420,120); ground(1040,PIN2,10); [pine(60+i*135+(i%2)*30,1180+(i*53%90),.62+.1*(i%3)) for i in range(9)]; ground(1330,GRASS,16)
        fi(pg((430,1900),(650,1900),(570,1460),(510,1460)),(92,84,104)); [fi(rr(534,1500+i*90,12+i*3,46+i*6),CR) for i in range(5)]; z=over(t-.25)
        with at(540,1330,1.1*z,4*math.sin(t*9)*math.exp(-3*t)): fi(rr(-12,-120,24,250),BRD); fi(rr(-210,-270,420,160,14),MUS); tx('ROAD ENDS',0,-168,66,INK,'bowl')
# ======================================================= 3 plan A
@shot(at_('c1',None,-.1))
def s8(t,d,T):
    burst(540,900,TEAL,(56,178,172),18,T*.3); j=over(t-.35)
    with cam(540,960,1.,0,8*math.exp(-8*max(0,t-.42))*(t>.42),T): horse(540,2400-650*j,1.38,look=(.0,0),lid=.45,brow=-.5,hx=0,ear=.1*math.sin(t*20))
    big('PLAN A',330,t,CR)
@shot(at_('c2',None,-.08))
def s9(t,d,T):
    """the horse smells the cargo; the cargo bites"""
    grad((252,222,160),(252,236,200)); ground(1330,GRASS,20); b=d*.42; k=seg(t,b,b+.10); j=abs(math.sin((t-b)*15))*130*(t>b)*math.exp(-1.0*(t-b)); r=math.sin((t-b)*15)*9*(t>b)
    with cam(540,1000,1.05,0,9*(t>b),T):
        horse(540,1560-j,1.12,r,look=(-.9 if t<b else math.sin(t*40),.1),lid=.4 if t<b else 0,brow=.6 if t<b else -1,talk=0 if t<b else 1,leg=math.sin(t*24)*(t>b),ear=.9*k)
        for q,i in((-1,0),(1,1)):
            u=max(0,t-b-.06*i-.05); x=540+q*(250+900*u); y=1180-j*.9-950*u+1900*u*u; a=q*u*520
            with at(x,y,1,a): beaver(0,70,.72,lid=.5 if u==0 else 0,brow=-1,look=(-q*.9,0) if u==0 else (0,0),hx=-q*.6,L=(-120,-120) if u==0 else (-170,-330),R_=(120,-120) if u==0 else (170,-330),talk=0 if u==0 else .9,old=False); box(0,90,.95,0,back=False) if u<.02 else 0
        if t<b: pk.c.drawPath(cv((540-250,1030),(540,1090),(540+250,1030),close=False),ST(BRD,16)) 
@shot(at_('c2','the',-.06,1) if len([1 for z in WD_ if z[3]=='c2' and z[0].lower()=='the'])>1 else at_('c2','hate',-.5,1))
def s10(t,d,T):
    z=at_('c2','everybody')-T+t; flat(COR); burst(540,1000,COR,(232,84,64),14,0)
    with cam(540,980,1.0+.28*eo((t-z)/.25)*(t>z),0):
        for i,(x,y,s) in enumerate(((200,1560,1.25),(880,1560,1.25),(540,1720,1.6))): beaver(x,y+700*(1-over(t-i*.07)),s,lid=.5+.06*(t>z),lidb=.18,brow=-1.,look=(0 if t>z else (-.6,.6,0)[i],0),L=(60,-170),R_=(-60,-150),bendL=-50,bendR=50,old=i==2,smile=0,sq=.05*math.sin(t*7+i),col=[(178,104,64),(196,120,76),BR][i])
@shot(at_('c3',None,-.10))
def s11(t,d,T):
    burst(540,960,MUS,(255,214,110),18,T*.5); u=over(t)
    with cam(540,960,1,0,5,T):
        elmo(540,2560-560*u,1.6,look=(0,0),talk=mouth('h',T),brow=1,lid=0,ew=30,L=(-330,-1000+30*math.sin(t*30)),R_=(330,-1000-30*math.sin(t*30)),hat=60*abs(math.sin(t*9))*math.exp(-3*t),grin=1)
    big('PLAN B',300,t-.05,INK,CR)
# ======================================================= 4 elmo
def shed(T): 
    flat((92,62,70)); [fi(rr(-900+i*150,-300,142,2200),(104,72,78) if i%2 else (98,67,74)) for i in range(20)]; fi(rr(-900,1420,3000,1200),(64,44,56)); fi(pg((380,-200),(700,-200),(1000,1420),(80,1420)),MUS,.12)
@shot(at_('d1',None,-.08))
def s12(t,d,T):
    shed(T)
    with cam(540,1000,1.0+.06*t):
        h=max(0,1-over(t-.1)); 
        for i,(x,y,r_) in enumerate(((240,1470,150),(840,1470,150),(540,1480,190),(380,1330,140),(700,1330,140),(540,1220,130))): 
            dy=-900*max(0,1-eo((t-i*.05)/.3)); fi(el(x,y+dy,r_*1.15,r_*.75),[CR,COR,CR,COR,CR,COR][i]); [line([(x-r_*.8,y+dy+q*34-10),(x,y+dy+q*40+14),(x+r_*.8,y+dy+q*34-10)],mix(CR if i%2 else COR,INK,.1),7) for q in(-1,0,1)]
        elmo(540,1560-420*over(t-.25)+390,1.0,look=(0,.0),talk=0,grin=1,lid=.0,brow=.8,L=(-300,-830),R_=(300,-830),legs=False)
    [fi(el(x,1580,260,120),q) for x,q in((120,CR),(540,COR),(960,CR))]
    tag('ELMO',t-.15)
@shot(at_('d1','and',-.03))
def s13(t,d,T):
    """a very fast whip to a beaver who was having a nice day"""
    w=1-eo(t/.16); grad((170,220,190),(226,240,190)); ground(1400,GRASS,18); pine(150,1440,2.1); pine(960,1420,1.7); ch=t<d-.30
    with cam(540-900*w,1010,1.04+.04*t): fi(rr(400,1400,280,190,20),WDD); fi(el(540,1402,140,36),WD); m=abs(math.sin(t*26))*ch; beaver(540,1410,1.35,lid=.3 if ch else .0,look=(0,.5) if ch else (-.9,0),talk=.35*m,L=(-20,-210),R_=(30,-212),bendL=-46,bendR=40,cheek=.12*m,hx=0); noodle((470,1110),(660,1096),0,16,BRD); [fi(el(660+i*22,1090-i*16,26,12),PIN2) for i in range(3)]
    w>.02 and lines(0,T,CR,18,.6,16,900)
@shot(at_('d2',None,-.06))
def s14(t,d,T):
    flat((206,232,190)); z=1+.10*over(t)
    with cam(540,960,z): beaver(540,1720,2.9,lid=.52,look=(-.0,0),talk=mouth('g',T),brow=-.6,L=(-110,-60),R_=(110,-60))
@shot(at_('d3',None,-.06))
def s15(t,d,T):
    burst(540,800,(98,190,150),(120,206,166),14,T)
    with cam(540,960,1+.12*over(t),0,4,T): elmo(540,2860,2.5,look=(0,0),lid=0,ew=33,pup=6,talk=mouth('h',T),grin=1,brow=1.2,L=(-130,-560),R_=(130,-560))
# ======================================================= 5 the box
@shot(at_('e1',None,-.05))
def s16(t,d,T):
    shed(T); n=int(t*7); h=abs(math.sin(t*22))
    with cam(540,1060,1.08+.05*t,0,5*(h<.3),T):
        fi(rr(130,1400,820,50,8),WDD); [fi(rr(x,1440,50,400),mix(WDD,INK,.2)) for x in(190,840)]; o=1-over(t-.05)
        for i in range(3): y=1390-i*72-700*max(0,1-eo((t-.1-i*.16)/.14)); fi(rr(360,y-66,360,64,6),mix(WD,WDD,.2*(i%2)))
        elmo(240,1640,1.0,6,look=(.9,.5),hx=.7,lid=.15,R_=(330,-470-330*h),L=(150,-470),bR=-20,bL=-80,brow=-.3)
        with at(240+330,1640-500-330*h,1,-40+70*h): fi(rr(-10,-170,20,200,6),BRD); fi(rr(-60,-200,120,60,8),(120,120,140))
        h<.25 and hit(560,1180,.35,.55,MUS,7)
@shot(at_('e1','pops',-.28))
def s17(t,d,T):
    """drop it: it opens like a suitcase"""
    flat(TEAL); fi(rr(-900,1420,3000,1200),mix(TEAL,INK,.25)); l=.24; f=ei(seg(t,0,l)); o=over((t-l)*1.0) if t>l else 0; b=abs(math.sin((t-l)*13))*90*math.exp(-6*(t-l)) if t>l else 0
    with cam(540,1060,1.1,0,16*math.exp(-9*max(0,t-l))*(t>l),T):
        fi(el(540,1426,330*(.5+.5*f),26),INK,.3); box(540,-260+1680*f-b,1.9,min(1.08,o)); dust(540,1430,(t-l)/.5,1.7)
        if t>l+.05: 
            g=seg(t,l+.05,l+.4); fi(el(540,1330-210*math.sin(math.pi*g*.9)-0,56,46),COR); fi(rr(532,1262-210*math.sin(math.pi*g*.9),16,30),PINE)
@shot(at_('e1','all',-.10) if any(z[3]=='e1' and z[0].lower().startswith('all') for z in WD_) else at_('e1','needs',-.3))
def s18(t,d,T):
    """tiptoe"""
    shed(T); x=720+360*t/d; st=t*9; s=at_('e1','test')-T+t; u=over(t-s)
    with cam(600,1060,1.06):
        elmo(250,1640,1.15,0,look=(-.3,0) if t<s-.3 else (1,.35),hx=lerp(-.3,1,cl((t-s+.3)/.08)),lid=.1 if t<s else 0,brow=1,grin=1 if t>s else 0,L=(-40,-470),R_=(70,-460)); beaver(x,1500-abs(math.sin(st))*46,.95,rot=8*math.sin(st),hx=.9 if t<s else -.8,look=(.9,0) if t<s else (-.9,0),lid=.1,L=(-60,-250),R_=(70,-250),bendL=-40,bendR=40,sq=-.08+.10*abs(math.sin(st)))
@shot(at_('e2',None,-.06))
def s19(t,d,T):
    flat((206,232,190)); z=1+.10*over(t)
    with cam(540,960,z): beaver(540,1760,3.1,lid=.58,look=(0,0),talk=mouth('g',T),brow=-.9,L=(-110,-60),R_=(110,-60))
@shot(at_('e3',None,-.02))
def s20(t,d,T):
    """goggles on"""
    g=at_('e3','geronimo')-T+t; burst(540,960,COR,(250,126,92),20,T*.4); q=seg(t,g-.24,g); w=wob(t-g,7,7)
    with cam(540,960,1+.10*over(t-g)*(t>g),0,10*math.exp(-9*max(0,t-g))*(t>g),T):
        beaver(540,1700,2.5,lid=.5,look=(0,-.9*(t<g)),sq=.16*w,gog=0 if t>=g else None,brow=-.6,rot=0); 
        if t<g: y=lerp(-300,690,ei(q)); [(ci(540+a*95,y,92,INK),ci(540+a*95,y,70,MUS)) for a in(-1,1)]
    if t>g: big('GERONIMO',330,t-g,MUS)
# ======================================================= 6 drops
def drop(t,d,T,i=0,no=True):
    """kicked out; shouting"""
    sky(T,v=-3000,n=7,seed=4+i); lines(-90,T,CR,14,.6,12); r=14*math.sin(t*13)
    with cam(540,960,1,0,7,T):
        with at(540+50*math.sin(t*9),1000+60*math.sin(t*6),1.25,r): box(0,230,1.3,0,front=False); beaver(0,190,1.3,lid=0,look=(math.sin(t*30)*.6,.7),talk=mouth('g',T) if no else .8,brow=1,gog=0,L=(-210,-390+30*math.sin(t*44)),R_=(210,-390-30*math.sin(t*41)),hx=.5*math.sin(t*12),old=True); box(0,230,1.3,0,back=False)
def kick(t,d,T,seed=0):
    sky(T*.3); x=300+t*500; u=max(0,t-.12)
    with cam(sh=4,T=T): plane(x,700,1.25,-5,T); 
    with at(x+110-60*u,800+1900*u,.75,u*600): box(0,80,1.3,0)
def land(t,d,T,l=.5,x=540,bg=0,seat=False,mood=0,y0=-400):
    """parachute down, THUD, pops open. after l the beaver is out on the floor"""
    sky(T*.1,(134,210,236) if bg==0 else ((250,190,140) if bg==1 else (190,180,230))); mounts(1180,PUR,3+bg,520); ground(1180,PIN2,16); [pine(70+i*190,1300,.8) for i in range(6) if i not in(2,3)]; ground(1400,GRASS,16)
    f=seg(t,0,l); y=lerp(y0,1500,f); o=min(1.06,over(t-l)) if t>l else 0; sh=14*math.exp(-9*max(0,t-l))*(t>l)
    return y,o,sh,f
@shot(at_('f1',None,-.16))
def s21(t,d,T): kick(t,d,T)
@shot(at_('f1',None,.16))
def s22(t,d,T): drop(t,d,T)
@shot(e_('f1',-.10))
def s23(t,d,T):
    l=.52; y,o,sh,f=land(t,d,T,l,y0=250); 
    with cam(540,1060,1.05,0,sh,T):
        a=18*math.sin(t*7)*(t<l); 
        if t<l+.5: chute(540+(0 if t<l else 260*(t-l)),y-620+ (t>l)*(t-l)*700,1.35,1 if t<l else max(.5,1-(t-l)),a*.3+(t>l)*50*(t-l),anchor=(0,330),tt=T)
        box(540,y,1.35,o,front=False); q=over(t-l) if t>l else 0; beaver(540,y-16,1.1,lid=.0,gog=0,look=(0,.8) if t<l else (0,-.3),sq=.35*wob(t-l,4,7) if t>l else -.05,brow=1,L=(-130,-330),R_=(130,-330)); box(540,y,1.35,o,back=False); dust(540,1510,(t-l)/.5,1.6)
@shot(at_('f2',None,-.04))
def s24(t,d,T):
    burst(540,960,MUS,(255,214,110),16,T*.6)
    with cam(540,960,1,0,3,T): elmo(540,1900-abs(math.sin(t*11))*130,1.5,rot=5*math.sin(t*11),look=(0,0),lid=0,grin=1,talk=.5,brow=1,L=(-330,-1010),R_=(330,-1010),step=math.sin(t*11))
def meadow(t,T,v=2600,bg=0):
    grad(((134,210,236),(250,190,140),(190,180,230))[bg],CR); x=-(t*v*.25)%700; mounts(1130,PUR,5,480,x-350); ground(1130,PIN2,12); [pine((i*260-t*v*.6)%1820-300,1260,1.0) for i in range(7)]; ground(1360,GRASS,10); [fi(el((i*310-t*v)%1900-300,1480+(i*97%260),90,14),(126,176,70)) for i in range(7)]
def free(t,d,T,bg=0,x=None,dis=None,**k):
    u=t/d; xx=(260+420*u) if x is None else x
    with cam(540,1010,1.06,-3,4,T):
        meadow(t,T,bg=bg); lines(0,T,CR,8,.5,10,600); b=abs(math.sin(t*26))*40; [ci(xx-150-i*80,1560-i*14,50*(1-i*.22),CR,.9) for i in range(4)]
        beaver(xx,1570-b,1.35,rot=16,run=t,lid=0,look=(.5,-.3),hx=.45,talk=max(.55,mouth('g',T)),brow=1,gog=0,L=(-190,-400+50*math.sin(t*30)),R_=(190,-400-50*math.sin(t*30)),smile=1,sq=-.10,**k)
@shot(at_('f3',None,-.05))
def s25(t,d,T): free(t,d,T)
def grab(t,d,T,bg=0,tool='hand'):
    """one long arm"""
    g=.13; u=eo(t/g); pull=eo((t-g-.06)/.22) if t>g+.06 else 0
    with cam(540,1010,1.06,0,9*(t>g)*math.exp(-6*max(0,t-g)),T):
        meadow(0,T,bg=bg); x=620-60*seg(t,0,g)*-1-900*pull; st=.20*(t>g)*math.exp(-8*(t-g))
        beaver(x,1540-260*math.sin(math.pi*min(1,pull)),1.35,rot=16-60*pull,run=t if pull==0 else None,lid=0,look=(-.9,0) if t>g else (.5,0),talk=1,brow=1,gog=0,L=(190 if t>g else -190,-300),R_=(260,-280),hx=.4,sq=-.25*(t>g)*(1-pull),sx=1.)
        hx,hy=lerp(-200,x-170,u),lerp(1100,1430-260*math.sin(math.pi*min(1,pull)),u)
        noodle((-260,700),(hx,hy),150*(1-u)+20,92,GRN)
        if tool=='hand': ci(hx,hy,76,SKIN); [fi(rr(hx+20,hy-56+i*38,78,32,16),SKIN) for i in range(3)]
        else: fi(rr(hx-20,hy-20,120,26,12),BRD); pk.c.drawPath(el(hx+190,hy-60,150,170),ST(INK,16)); [pk.c.drawLine(hx+60+i*44,hy-210,hx+60+i*44,hy+90,ST(CR,5,.9)) for i in range(7)]; [pk.c.drawLine(hx+50,hy-180+i*44,hx+330,hy-180+i*44,ST(CR,5,.9)) for i in range(6)]
@shot(at_('f4',None,-.14))
def s26(t,d,T): grab(t,d,T)
@shot(at_('f4',None,.09))
def s27(t,d,T): again(t,d,T,0)
def again(t,d,T,i):
    burst(540,900,(COR,TEAL,PUR)[i],((250,126,92),(56,178,172),(124,104,182))[i],14,T)
    with cam(540,960,1+.10*over(t),0,5,T): 
        elmo(380,2330,1.75,look=(0,0),lid=0,talk=max(.3,mouth('h',T)),grin=1,brow=1,hx=.2,L=(-150,-520),R_=(250,-900)); beaver(820,1180,.95,rot=10+8*math.sin(t*9),lid=.25,look=(-.8,0),brow=-.6,gog=0,L=(-110,-60),R_=(110,-60),sq=-.16,tail=-60)
B1=e_('f4',-.02); G1=at_('g1',None,-.06)
@shot(B1)
def s28(t,d,T): kick(t+.04,d,T)
@shot(B1+.21)
def s29(t,d,T): quick(t,d,T,1)
def quick(t,d,T,bg):
    l=.16; y,o,sh,f=land(t,d,T,l,bg=bg,y0=500)
    with cam(540,1060,1.12,0,sh*1.3,T): t<l and chute(540,y-560,1.2,1,0,anchor=(0,330),tt=T); box(540,y,1.35,o,front=False); beaver(540,y-16,1.1,lid=.1,gog=0,look=(.9,0),sq=.30*wob(t-l,4,7) if t>l else -.1,brow=-.4,L=(-130,-330),R_=(130,-330)); box(540,y,1.35,o,back=False); dust(540,1510,(t-l)/.4,1.6)
@shot(G1)
def s30(t,d,T): free(t,d,T,1)
@shot(at_('g2',None,-.16))
def s31(t,d,T): grab(t,d,T,1,'net')
@shot(at_('g2',None,.07))
def s32(t,d,T): again(t,d,T,1)
B2=e_('g2',-.02); G3=at_('g3',None,-.08)
@shot(B2)
def s33(t,d,T): kick(t+.05,d,T)
@shot(B2+.15)
def s34(t,d,T): quick(t+.06,d,T,2)
@shot(G3)
def s35(t,d,T):
    """in disguise"""
    k=e_('g3')-T+t
    with cam(540,1010,1.06,0,3,T):
        meadow(t*.5,T,1500,2); b=abs(math.sin(t*26))*30; x=560; 
        with at(x,1560-b,1,6*math.sin(t*26)): beaver(0,0,1.2,run=t,lid=.1,look=(.9 if math.sin(t*16)>0 else -.9,0),gog=0,talk=mouth('g',T),arms=False); [ci(a,c_,r,PINE if i%2 else PIN2) for i,(a,c_,r) in enumerate(((-120,-110,110),(120,-110,110),(0,-70,130),(-110,-230,80),(110,-230,80)))]
@shot(at_('g4',None,-.10))
def s36(t,d,T):
    """he was inside the stump"""
    u=over(t)
    with cam(540,1010,1.08,0,9*math.exp(-6*t),T): meadow(0,T,bg=2); beaver(900,1560,1.1,rot=14*u,lid=0,look=(-1,-.5),talk=1,brow=1,gog=0,L=(-170,-400),R_=(170,-400),sq=-.2*u); elmo(400,1560+760*(1-u)+330,1.35,look=(.7,.3),hx=.6,lid=0,talk=max(.2,mouth('h',T)),grin=1,brow=1,L=(-300,-980),R_=(330,-760),legs=False); fi(rr(210,1400,380,420,26),WDD); [ci(400,1404+i*0,1,WDD) for i in(0,)]; fi(rr(196,1380,408,46,23),WD)
B3=e_('g4',-.04); H1=at_('h1',None,-.06)
for _i in range(4):
    def _f(t,d,T,i=_i): (kick(t+.08,d,T) if i%2==0 else quick(t+.10,d,T,i%3))
    _f.__name__=f's37_{_i}'; SH.append((B3+_i*(H1-B3)/4,_f))
# ======================================================= 7 he gives up
@shot(H1)
def s38(t,d,T):
    l=.34; y,o,sh,f=land(t,d,T,l,y0=100); z=at_('h1','stops')-T+t; u=eo((t-z)/.25)
    with cam(540,1060,1.05+.10*t/d,0,sh*.7,T):
        t<l+.4 and chute(540,y-620+(t>l)*(t-l)*900,1.35,1,0,anchor=(0,330),tt=T); box(540,y,1.35,o,front=False); beaver(540,y-16,1.1,lid=.55,lidb=.1,gog=0,look=(0,0),sq=.2*wob(t-l,4,7) if t>l else 0,brow=-.2,L=(-110,-70),R_=(110,-70)); box(540,y,1.35,o,back=False); dust(540,1510,(t-l)/.5,1.4)
@shot(at_('h1','lands',-.18))
def s39(t,d,T):
    """walks a small circle, gets in, closes the lid himself"""
    b=at_('h1','back',-.1)-T+t; e=at_('h1','box',-.05)-T+t
    land(9,9,T,.1); 
    with cam(540,1120,1.12):
        u=seg(t,0,b); w=t<b; x=540+(300*math.sin(math.pi*u) if w else 0); h=150*math.sin(math.pi*seg(t,b,b+.22)); o=1-eo((t-e)/.14) if t>e else 1
        box(540,1510,1.45,o,front=False); beaver(x,1540-h-abs(math.sin(t*14))*18*w if w else 1500-h,1.1,rot=5*math.sin(t*14)*w,lid=.6,gog=0,look=(.5 if u<.5 else -.5,0) if w else (0,0),hx=(.6 if u<.5 else -.6) if w else 0,brow=-.2,L=(-110,-60),R_=(110,-60),sq=.15*wob(t-b-.22,4,8)); box(540,1510,1.45,o,back=False)
@shot(at_('h2',None,-.06))
def s40(t,d,T):
    flat((226,240,200)); 
    with cam(540,1000,1+.08*t/d): box(540,1760,3.3,0,front=False); beaver(540,1700,2.5,lid=.62,lidb=.08,gog=0,look=(0,0),talk=mouth('g',T)*.8,brow=-.2,L=(-110,-60),R_=(110,-60)); box(540,1900,3.3,0,back=False)
# ======================================================= 8 real flight
@shot(at_('i1',None,-.10))
def s41(t,d,T):
    grad((250,206,120),(252,232,180)); mounts(1000,PUR,5,360); fi(rr(-900,1000,3000,1500),(214,168,120)); u=eo(t/.5)
    with cam(540,980,1.02): 
        plane(560,760,1.25,0,T); fi(pg((380,900),(560,900),(760,1900),(180,1900)),COR); elmo(900,1560,.95,look=(-.7,.4),hx=-.6,grin=1,L=(-250,-620),R_=(120,-1010),rot=-4); p=t/d; x,y=lerp(460,480,p),lerp(1720,1330,p); beaver(x,y-abs(math.sin(t*13))*36,lerp(1.15,.85,p),rot=5*math.sin(t*13),lid=.55,gog=0,look=(0,0),brow=-.3,L=(-120,-120),R_=(70,-170)) 
@shot(at_('i1','geronimo',-.05))
def s42(t,d,T):
    cabin(T); w=at_('i1','with',-.12)-T+t; u=io((t-w)/.30); 
    with cam(lerp(300,900,u),1010,1.15):
        seat(300,1480); beaver(300,1400,1.1,lid=.55,gog=0,look=(0,0) if t<w else (.9,0),hx=0 if t<w else .6,brow=-.2,L=(-60,-130),R_=(60,-130),bendL=-20,bendR=20); [(seat(760+i*300,1480),lady(i,760+i*300,1400,.95,lid=0,look=(-.3+.5*math.sin(T*9+i),0),brow=1,sq=.03*math.sin(T*50+i),L=(-30,-200),R_=(30,-200),bendL=-46,bendR=46)) for i in range(3)]
def cabin(T): flat((196,86,70)); [fi(rr(-700+i*300,-400,20,3000),(168,68,60)) for i in range(14)]; [(ci(-550+i*300,620,92,(140,54,54)),ci(-550+i*300,620,72,SKY),) for i in range(12)]; [fi(el((-T*900+i*330)%3000-900,640+(i%3)*20,70,16),CR) for i in range(0)]; fi(rr(-900,1460,3600,900),(120,46,50))
def seat(x,y): fi(rr(x-150,y-560,300,560,60),TEAL); fi(rr(x-168,y-170,336,170,40),mix(TEAL,INK,.2)); fi(rr(x-130,y-150,260,26,8),MUS)
@shot(at_('i2',None,-.12))
def s43(t,d,T):
    """then the floor is gone"""
    g=e_('i2',.10)-T+t; f=max(0,t-g); cabin(T); dy=2600*max(0,f-.12)**1.6
    with cam(540,1010,1.12,0,7*(t>g),T):
        if t>g: w=420*over(f*1.5); fi(rr(540-w,1456,2*w,900),SKY)
        x1,x2=300,780; 
        if t<g: seat(x1,1480); seat(x2,1480)
        k_=1 if t<g else 0; beaver(x1,1400+dy,1.15,lid=.5,gog=0 if t<g else over(f*2),look=(.9,0) if t<g else (0,0),hx=.7*k_,talk=mouth('g',T),brow=.3,L=(-60,-130),R_=(150,-250) if t<g else (110,-60),smile=1); lady(0,x2,1400+dy,1.05,lid=0,look=(-.9,0) if t<g else (0,1),hx=-.5*k_,talk=0 if t<g else 1,brow=1,L=(-30,-200) if t<g else (-170,-420),R_=(30,-200) if t<g else (170,-420),bendL=-46,bendR=46,sq=.03*math.sin(T*50))
# ======================================================= 9 the valley
def valley(T,x=0):
    grad((255,196,130),(255,236,196),0,1100); ci(800,420,120,(255,246,220)); mounts(1000,(150,120,190),11,560,x*.2); mounts(1060,PUR,7,360,x*.4+90); ground(1060,PIN2,16); [pine(-60+i*150+x*.6,1180+(i*67%60),.66) for i in range(10)]; fi(rr(-900,1210,3000,90),TEAL); ground(1300,GRASS,14)
@shot(at_('j1',None,-.10))
def s44(t,d,T):
    l=.34; valley(T); f=seg(t,0,l); o=min(1.05,over(t-l)) if t>l else 0; r=at_('j1','ladies',-.1)-T+t
    with cam(540,1020,1.0,0,12*math.exp(-8*max(0,t-l))*(t>l),T):
        for i,(x,ys) in enumerate(((760,1400),(280,1500))):
            y=lerp(200-i*100,ys,f); t<l+.4 and chute(x,y-520+(t>l)*(t-l)*900,1.0,1,0,anchor=(0,330),tt=T,cols=(TEAL,CR) if i==0 else (COR,CR)); box(x,y,1.15,o,front=False)
            if i==1: beaver(x,y-14,.95,lid=.5,gog=0,look=(0,0),brow=-.2,sq=.2*wob(t-l,4,7) if t>l else 0,L=(-60,-120),R_=(60,-120),bendL=-20,bendR=20)
            else: 
                for n in range(3):
                    u=max(0,t-r-n*.13); xx=760+(n-1)*70-(-1)*2300*u**1.5; yy=1390-(150*math.sin(math.pi*min(1,u*4))); lady(n,xx,yy+(60 if u>0 else 0),.78,lid=.0,talk=.8 if u>0 else 0,smile=1,run=t if u>.05 else None,rot=18 if u>0 else 0,look=(.8,0),L=(-120,-330),R_=(120,-330),brow=1); u>0 and dust(760+(n-1)*70,1470,u/.4,.9)
            box(x,y,1.15,o,back=False); dust(x,y+8,(t-l)/.5,1.3)
@shot(at_('j1','geronimo',-.08))
def s45(t,d,T):
    valley(T,40)
    with cam(540,1160,1.25+.08*t/d): box(540,1560,1.7,1,front=False); beaver(540,1540,1.45,lid=.55,gog=0,look=(0,0),brow=-.2,L=(-50,-120),R_=(50,-120),bendL=-24,bendR=24,sq=.012*math.sin(T*3)); box(540,1560,1.7,1,back=False)
@shot(at_('j2',None,-.05))
def s46(t,d,T):
    """arms up, ready to be carried"""
    u=over(t-.30); tp=e_('j2',.28)-T+t
    valley(T,40); 
    with cam(540,1150,1.34): box(540,1560,1.7,1,front=False); beaver(540,1540,1.45,lid=.55 if t<tp else .35,gog=0,look=(0,-.5*u) if t<tp else (.95*(1 if t<tp+.22 else -1),0),brow=-.2,L=(lerp(-50,-150,u),lerp(-120,-470,u)),R_=(lerp(50,150,u),lerp(-120,-470,u)),bendL=-24,bendR=24); box(540,1560,1.7,1,back=False)
@shot(at_('j3',None,-.10))
def s47(t,d,T):
    """tiny box, very big valley"""
    with cam(540,1060,1.10-.10*io(t/d)):
        valley(T,80); k=pk.c
        with at(540,1480,.34): box(0,0,1.7,1,front=False); beaver(0,-10,1.45,lid=.4,gog=0,look=(0,-.4),brow=.4,L=(-150,-470),R_=(150,-470)); box(0,0,1.7,1,back=False)
        x=lerp(-140,1250,t/d); y=1400-abs(math.sin(t*7))*70; ci(x,y,36,(190,150,80)); [k.drawLine(x+34*math.cos(a+t*9),y+34*math.sin(a+t*9),x-34*math.cos(a+t*9+.6),y-34*math.sin(a+t*9+.6),ST((140,104,56),6)) for a in(0,.8,1.6,2.4)]
@shot(at_('j4',None,-.16))
def s48(t,d,T):
    flat((255,226,176)); h=at_('j4')-T+t; g=e_('j4',.18)-T+t; u=over(t-g) if t>g else 0
    with cam(540,1000,1+.05*t): mounts(1500,(250,206,150),7,700,0,(246,196,140)); beaver(540,1690,2.4,lid=.25 if t<g else 0,gog=0,look=((-.9 if t<h+.25 else .9) if t<g else 0,0),hx=(-.6 if t<h+.25 else .6) if t<g else 0,talk=mouth('g',T) if t<g else .55*u,smile=u,brow=.5+.5*u,L=(-110,-60),R_=(110,-60),sq=-.06*u)
# ======================================================= 10 payoff
@shot(at_('k1',None,-.12))
def s49(t,d,T):
    sky(T*.3,v=0,n=3); mounts(1960,PUR,3,620); r=np.random.default_rng(5); big('75 OF 76',330,t-.1,INK,CR)
    for i in range(13): x,y,s=90+(i*233%920),620+(i*347%1000),.42+.12*(i%3); y+=130*t-60*max(0,1-over(t-i*.03)); w=6*math.sin(T*2+i); chute(x,y,s*min(1.1,over(t-i*.04)),1,w,(TEAL,CR) if i%2 else (COR,CR),(0,330),T); box(x,y+s*420,s*.8,0,label=False); beaver(x,y+s*395,s*.62,lid=.2,old=False,look=(0,.5)); box(x,y+s*420,s*.8,0,back=False,label=False)
def dam(T,n,babies=0,kits=0.):
    valley(T,0); fi(rr(-900,1180,3000,420),TEAL); [fi(rr(-100+i*170+16*math.sin(T*2+i),1250+(i%4)*70,110,8,4),(120,206,200)) for i in range(8)]
    r=np.random.default_rng(8)
    for i in range(n): a=r.uniform(-30,30); x=r.uniform(-60,1140); y=1560+r.uniform(-70,90); 
    r=np.random.default_rng(8)
    for i in range(n):
        with at(-40+i*1160/26,1590+r.uniform(-60,60),1,r.uniform(-38,38)): fi(rr(-150,-17,300,34,17),[BRD,WDD,BR][i%3])
    ground(1690,GRASS,6)
def lodge(x,y,s):
    with at(x,y,s): fi(cv((-240,0,1),(-170,-150),(0,-230),(170,-150),(240,0,1)),BRD); r=np.random.default_rng(2); [line([(a:=r.uniform(-200,150),b:=-r.uniform(10,120)),(a+r.uniform(50,110),b-r.uniform(-20,60))],[WDD,BR][i%2],16) for i in range(12)]; fi(cv((-50,0,1),(-46,-70),(0,-96),(46,-70),(50,0,1)),INK)
@shot(at_('k1','a',-.05) if any(z[3]=='k1' and z[0].lower()=='a' for z in WD_) else at_('k1','year',-.15))
def s50(t,d,T):
    h,m,b=[at_('k1',w,-.06)-T+t for w in('houses','dams','babies')]
    with cam(540,1130,1.0+.05*t/d,0,6*max(0,*[math.exp(-9*(t-q))*(t>q) for q in(h,m,b)]),T):
        dam(T,int(26*eo((t-m)/.3)) if t>m else 0); 
        for i,x in enumerate((230,560,880)): 
            if t>h+i*.06: lodge(x,1380,.95*over(t-h-i*.06))
        if t>b: 
            for i in range(7): u=over(t-b-i*.04); beaver(100+i*146,1690,.42*u,old=False,lid=0,look=(0,-.2),talk=.3,smile=1,sq=.12*math.sin(t*24+i),col=LAD[i%3]['col'],dark=LAD[i%3]['dark'],ew=40,pup=17)
        t<h and beaver(540,1650,1.2,lid=.1,gog=0,smile=1,look=(0,0),L=(-170,-360),R_=(170,-360),sq=.08*math.sin(t*16))
def dusk(T): grad((246,120,96),(255,212,140),0,1300); ci(540,900,230,(255,236,180)); mounts(1120,(150,76,120),11,420,0,(130,62,110)); fi(rr(-900,1110,3000,500),(206,96,104)); [fi(rr(540-170+i*12+20*math.sin(T*2+i),1150+i*52,340-i*24,10,5),(255,220,160)) for i in range(7)]; [(pk.c.save(),pk.c.translate(-60+i*110,1630+(i%2)*26),pk.c.rotate((i*37%50)-25),fi(rr(-150,-20,300,40,20),[BRD,(140,74,60),(92,48,54)][i%3]),pk.c.restore()) for i in range(12)]; fi(rr(-900,1680,3000,900),(70,36,56))
@shot(at_('k2',None,-.14))
def s51(t,d,T):
    dusk(T); u=over(t)
    with cam(540,1130,1.10+.04*t/d): beaver(330,1620,1.25,lid=.5,gog=0,look=(.0,-.2) if t<.9 else (.9,0),hx=0 if t<.9 else .5,brow=-.1,L=(-80,-110),R_=(80,-110)); lady(0,780,1620,1.15,lid=.2,look=(-.9,0),hx=-.7,talk=mouth('f',T),brow=.6,R_=(70,-250),L=(-90,-110),bendR=40,rot=-4,sq=.03*math.sin(t*9))
@shot(at_('k3',None,-.26))
def s52(t,d,T):
    g=.10; v=e_('k3',.42)-T+t; f=max(0,t-v); hide=.34
    dusk(T); q=eo((t-g)/.12)
    with cam(540,1130 if t<v else 1130,1.22+.10*over(t-g),0,12*math.exp(-8*max(0,f-hide))*(f>hide),T):
        if f<hide-.10: 
            beaver(540,1680,1.75,lid=.45,gog=q if f<.10 else q,look=(0,0),hx=.0,hy=-.5*seg(f,.06,.14),talk=mouth('g',T),brow=.2,smile=1,L=(-90,-110),R_=(60,-345) if t<g+.25 else (100,-110),bendR=46)
        else: 
            z=seg(f,hide-.10,hide); o=1-z; x=540; box(x,1690,1.9,o,front=False); beaver(x,1680-170*math.sin(math.pi*z)*(z<1)+0,1.75*(1-.45*z),gog=1,lid=0,brow=1,sq=.3*z,L=(-90,-300),R_=(90,-300)) if z<1 else 0; box(x,1690,1.9,o,back=False); dust(x,1700,(f-hide)/.4,1.5)
            if z>=1:
                p=over(f-hide-.38) if f>hide+.38 else 0; q=90*p
                if p: [(ci(540+e*62,1322-q*.55,46,INK),ci(540+e*62,1322-q*.55,34,(90,190,210)),fi(el(540+e*62-11,1310-q*.55,11,7),WHT)) for e in(-1,1)]; box(540,1690,1.9,0,back=False)
                with at(247,1344,1,-7*p): fi(rr(0,-26-q*.9,586,26,8),WDD)
        if f>0: plane(lerp(-700,1900,f/.95),560,.8,0,T)
SH.sort(key=lambda q:q[0])
# ---------------------------------------------------------------- words on screen
def big(s,y,t,col,edge=INK,z0=190):
    if t<=0: return
    z=min(z0,fit(s,930,'bowl')); m=tw(s,z,'bowl'); u=over(t)
    with at(540,y+z*.35,u,-3): f=F('bowl',z); k=pk.c; k.drawString(s,-m/2+7,9,f,ST(edge,z*.16)); k.drawString(s,-m/2,0,f,ST(edge,z*.16)); k.drawString(s,-m/2,0,f,P(col))
def tag(s,t):
    if t>0:
        with at(540,310,over(t),-3): m=tw(s,110,'bowl'); fi(rr(-m/2-40,-96,m+80,140,20),MUS); tx(s,0,18,110,INK,'bowl')
def caps():
    o=[]
    for k,(a,b,x) in K.items():
        A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
        for i,q in enumerate(A):
            z=re.sub(r'\W','',q.lower()); h=[m for m in range(j,min(j+4,len(ws))) if ws[m][0]==z]
            if h: T[i]=ws[h[0]][1]; j=h[0]+1
        T[0]=a; L=np.cumsum([0]+[len(q)+1 for q in A]); kn=[(i,u) for i,u in enumerate(T) if u is not None]+[(len(A),b)]
        for i in range(len(A)):
            if T[i] is None: p=[q for q in kn if q[0]<i][-1]; n=[q for q in kn if q[0]>i][0]; T[i]=p[1]+(n[1]-p[1])*(L[i]-L[p[0]])/max(1,L[n[0]]-L[p[0]])
        sent=[]; cur=[]
        for i,q in enumerate(A):
            cur.append(i)
            if q[-1] in '.?!,' or i==len(A)-1: sent.append(cur); cur=[]
        out=[]
        for s in sent:
            n=sum(len(A[i])+1 for i in s); c_=max(1,math.ceil(n/17)); tgt=n/c_; g=[]; acc=0
            for i in s:
                g.append(i); acc+=len(A[i])+1
                if acc>=tgt-2.5 and i!=s[-1]: out.append(g); g=[]; acc=0
            g and out.append(g)
        mg=[]
        for g in out:
            if mg and WHO[k]!='n' and sum(len(A[i])+1 for i in mg[-1]+g)<=17: mg[-1]=mg[-1]+g
            else: mg.append(g)
        o+=[[T[g[0]],None,' '.join(A[i] for i in g),WHO[k],b] for g in mg]
    for i,q in enumerate(o): nx=o[i+1][0] if i+1<len(o) else 99; q[1]=min(nx,q[4]+.25)
    return o
CAP=caps(); CC=dict(n=WHT,g=MUS,h=(150,240,190),f=(255,190,205))
def captions(T):
    for a,b,s,w,_ in CAP:
        if a-.03<=T<b-.03: 
            s=s.rstrip('.,') ; z=min(92,fit(s,900,'bowl')); m=tw(s,z,'bowl'); u=.8+.2*over((T-a+.03)*1.6); k=pk.c
            with at(520,1470,u): f=F('bowl',z); k.drawString(s,-m/2+4,6,f,ST(INK,20)); k.drawString(s,-m/2,0,f,ST(INK,19)); k.drawString(s,-m/2,0,f,P(CC[w]))
_n=np.random.default_rng(1); TEX=cv2.GaussianBlur(_n.normal(0,1,(1920,1080)).astype(np.float32),(0,0),1.1); TEX=1+TEX/TEX.std()*.016
TEX=np.clip(TEX[...,None]*250,0,256).astype(np.uint16)
BUF=np.zeros((1920,1080,4),np.uint8); SF=skia.Surface(BUF)
GROUND={'s6','s10','s13','s18','s39','s41','s50','s51','s52'}
def at_shot(T):
    i=max(j for j,(a,f) in enumerate(SH) if a<=T+1e-6); return i
def raw(T,cap=True):
    i=at_shot(T); a,f=SH[i]; CLK[0]=T; SHD[0]=f.__name__ in GROUND; d=(SH[i+1][0] if i+1<len(SH) else END)-a; k=SF.getCanvas(); pk.setc(k); k.resetMatrix(); k.save(); k.clear(skia.Color(*map(int,CR))); f(T-a,d,T); k.restore(); cap and captions(T); SF.flushAndSubmit(); return np.minimum(255,(BUF[...,2::-1].astype(np.uint16)*TEX)>>8).astype(np.uint8)
def cover(out,ig):
    k=SF.getCanvas(); pk.setc(k); k.resetMatrix(); CLK[0]=1.; burst(540,1050,*(((247,186,54),(255,206,96)) if ig else (SKY,(170,226,244))),18,.1)
    chute(540,900,1.9,1,0,(COR,CR),(0,300),0.); box(540,1690,2.0,0,front=False); beaver(540,1660,1.75,lid=.55,gog=0,look=(0,0),brow=-.3,L=(-150,-400),R_=(150,-400)); box(540,1690,2.0,0,back=False)
    for i,(q,c_) in enumerate((('THROWN OUT' if ig else 'THIS BEAVER',WHT),('OF A PLANE.' if ig else 'IS A PILOT',MUS if not ig else COR))): big(q,330+i*165,9,c_)
    SF.flushAndSubmit(); cv2.imwrite(out,BUF[...,2::-1],[cv2.IMWRITE_JPEG_QUALITY,94])
def frame(i,fps=24): return raw(i/fps+1e-4)
if __name__=='__main__':
    import subprocess,time
    if sys.argv[1]=='cover': cover('beaver_cover_ig.jpg',1); cover('beaver_cover_yt.jpg',0)
    elif sys.argv[1]=='len': print(END,len(SH)); [print(f.__name__,round(a,2),round((SH[i+1][0] if i+1<len(SH) else END)-a,2)) for i,(a,f) in enumerate(SH)]
    elif sys.argv[1]=='sheet': # out n [names]
        I=[]; n=int(sys.argv[3]); on=sys.argv[4:]
        for i,(a,f) in enumerate(SH):
            if on and f.__name__ not in on: continue
            d=(SH[i+1][0] if i+1<len(SH) else END)-a
            for q in range(n): im=cv2.resize(raw(a+d*(q+.5)/n),(216,384),interpolation=cv2.INTER_AREA); cv2.putText(im,f.__name__,(4,12),0,.4,(0,0,0),1); I.append(im)
        c_=9
        while len(I)%c_: I.append(I[0]*0)
        R__=[np.hstack(I[k:k+c_]) for k in range(0,len(I),c_)]; [cv2.imwrite(sys.argv[2].replace('.jpg',f'{k//4}.jpg'),np.vstack(R__[k:k+4])) for k in range(0,len(R__),4)]; print(len(I),len(R__))
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        front=cv2.imread(sys.argv[5]) if len(sys.argv)>5 else None # YouTube: the cover is the first 3 frames
        for i in range(a,min(b,int(END*24))): p.stdin.write((front if front is not None and i<3 else frame(i)).tobytes())
        p.stdin.close(); p.wait()
