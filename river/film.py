"""Chicago turns its river around, 1900. every shot = function of local time t and length d."""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/river'); from kit import *; import kit
V='/home/claude/ink/river/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92)
END=K['i2'][1]+1.05
def at_(k,w=None,o=0.,n=0):
    if w is None: return K[k][0]+o
    q=[z[1] for z in WD_ if z[3]==k and re.sub(r'\W','',z[0].lower()).startswith(w)]; len(q)>n or print('MISSING',k,w,file=sys.stderr); return (q[n] if len(q)>n else K[k][0]+.5*(K[k][1]-K[k][0]))+o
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
M=mouth
def title(s,y,t,col=LIM,z0=230,edge=INK,rot=-4,x=540,w=960):
    if t<=0: return
    z=min(z0,fit(s,w,'bowl')); m=tw(s,z,'bowl'); k=pk.c
    with at(x,y+z*.35,over(t),rot): f=F('bowl',z); k.drawString(s,-m/2+9,13,f,ST(edge,z*.17)); k.drawString(s,-m/2,0,f,ST(edge,z*.17)); k.drawString(s,-m/2,0,f,P(col))

def puffs(x,y,T,n=4,d=1,q=CRE): [ci(x+d*(40+i*78),y-10-i*12-16*math.sin(T*20+i),46*(1-i*.2),q,.9) for i in range(n)]
def cu(who,x,fy,s,**k):
    """close-up: face centre at fy"""
    guy(who,x,fy+s*(570-(190-CAST[who].get('lg',190))-(0)),s,**k)
def plain(a,b): flat(a); fi(pg((640,-300),(1400,-300),(1400,2300),(440,2300)),b)

def rcu(t,T,k_=DIRTY,who='r',z=2.05,y=1400,x=520,a=None,b=None,T_=0,**k):
    """close-up of the river"""
    if a: burst(540,900,a,b,14,T*.12)
    riv(x,y,z,k_,talk=M(who,T) if 'talk' not in k else k.pop('talk'),**k); water(y+40,T,k_,1.)
def men(x,y,s,T,who=('bos','tr3','tr4'),gap=250,tip=1,**k):
    for i,w in enumerate(who):
        h=abs(math.sin(T*9+i*1.1))*26*tip; guy(w,x+i*gap,y-h*s,s,rot=5*math.sin(T*9+i*1.1)*tip,**{**dict(look=(.8,0),hx=.4,L=(-90,-330),R_=(100,-330),step=math.sin(T*9+i)*tip),**k})
# ================================================================= hook
@shot(0)
def s1(t,d,T):
    """they tiptoe. he watches"""
    with cam(540,980,1.03+.05*t/d):
        dawn(T,.15,760); snow(T,26); ground_(930); k=pk.c
        men(110+300*t/d,960,.78,T+.3); x=110+300*t/d+500+130; fi(el(x+30,690,120,120),LIM,.22); fi(rr(x+8,650,44,64,8),LIM); fi(rr(x+4,640,52,12),INK)
        riv(620,1560,1.12,lid=.42,look=(lerp(-.8,.1,t/d),-.85),brow=.3,T=T); water(1520,T)
@shot(at_('a1','turn',-.05))
def s2(t,d,T):
    """like moving a piano"""
    p=abs(math.sin(t*9)); burst(540,900,VI,VI2,14,T*.2)
    with cam(540,980,1.04,0,5,T):
        riv(740+24*p,1440,1.25,lid=.45,look=(-.9,0),hx=-.3,lean=110*p,rot=3*p,brow=-.3); guy('bos',160+20*p,1440,1.05,rot=24,look=(.8,0),hx=.4,lid=.1,brow=-1,grin=.3,sad=.7,L=(210,-330),R_=(240,-270),step=.9); guy('tr4',-20+20*p,1560,.95,rot=20,look=(.8,0),hx=.4,brow=-1,sad=.6,L=(200,-350),R_=(230,-290),step=.9); water(1430,T)
@shot(at_('a2',None,-.08))
def s3(t,d,T):
    """the judge, asleep with his hammer"""
    b=.5+.5*math.sin(T*3.2)
    with cam(540,1000,1.06+.06*t/d):
        flat(NI); [fi(rr(-900+i*150,-900,74,2500),(46,46,108)) for i in range(20)]; fi(rr(620,300,330,460,14),WOD3); fi(rr(642,322,286,416,8),VI); ci(830,440,56,CRE); ci(806,430,52,VI); fi(rr(776,322,16,416),WOD3)
        fi(rr(80,760,920,560,60),WOD2); fi(rr(150,880,780,330,80),CRE); guy('jud',540,1330,1.45,lid=1.,talk=.3*b,brow=.3,legs=False,arms=False,tilt=-7,grin=0); fi(cv((20,1230,1),(200,1130-20*b),(540,1100-34*b),(880,1130-20*b),(1060,1230,1),(1100,1990,1),(-20,1990,1)),ROS); fi(cv((10,1250,1),(200,1150-20*b),(540,1120-34*b),(880,1150-20*b),(1070,1250,1),(1080,1330,1),(880,1230-20*b),(540,1200-34*b),(200,1230-20*b),(0,1330,1)),CRE); gavel(330,1290-26*b,1.3,-14)
        for i in range(3): u=(T*.6+i/3)%1; tx('Z',720+120*u+30*math.sin(u*6),800-330*u,60+70*u,LIM,'bowl',a=min(1,3*(1-u)))
@shot(at_('a3',None,-.10))
def s4(t,d,T):
    flat(NI); fi(el(540,1000,620,760),VI,.55); fi(el(540,1000,440,560),VI2,.4)
    with cam(540,960,1+.10*over(t),0,3,T): cu('bos',540,880,2.1,look=(-.4,.3),hx=-.1,lid=.05,brow=-1,talk=M('b',T)*.6,L=(-150,-190),R_=(26,-455),br=70); fi(rr(540-10,900,34,0),SKIN)
@shot(at_('a4',None,-.09))
def s5(t,d,T):
    with cam(540,960,1+.09*over(t)): rcu(t,T,a=NI,b=(48,48,112),lid=.38,look=(0,-.1),brow=.7)
# ================================================================= the problem
@shot(at_('b1',None,-.09))
def s6(t,d,T):
    """everybody's pipes"""
    with cam(540,1000,1.05,0,4,T):
        grad((120,160,220),PEA,100,1100); city(900,VI2,T,3); fi(rr(-900,860,3000,420),(150,110,130)); [[fi(rr(-100+i*120+(j%2)*60,870+j*66,112,58,5),(164,122,140)) for i in range(11)] for j in range(6)]
        for i,x in enumerate((130,500,900)):
            fi(rr(x-80,930,160,110,12),INK); ci(x,985,62,(70,60,90)); ci(x,985,44,INK); g=over(t*2.2-i*.14)*1; g>0 and fi(cv((x-40,990,1),(x+40,990,1),(x+56+9*math.sin(T*20),1180),(x+66,1180+330*g,1),(x-66,1180+330*g,1),(x-56+9*math.sin(T*18),1180)),SLG2)
        riv(690,1590,1.1,lid=.30,look=(-.5,-.8),brow=-.7,sad=.8,hx=-.2,sq=.05*math.sin(T*14)); water(1540,T); stink(220,1330,T,2); stink(900,1320,T,1)
@shot(at_('b1','river',-.28,1))
def s7(t,d,T):
    with cam(600,660,1.12,0): umap(T); u=(T*1.1)%1; [fi(pg((620+(i+u)*62,585-10*i),(660+(i+u)*62,610-10*i),(620+(i+u)*62,635-10*i)),CRE) for i in range(3)]
    with cam(600,660,1.12): fi(cv((740,560),(900,500),(1000,600),(930,700),(760,650)),SLG,.95*eo(t/.6)); v=eo(t/(d*.9)); riv(lerp(650,850,v),lerp(660,690,v),.30,lid=.35,look=(.9,0),hx=.3,brow=-.2,ew=70,pup=20)
@shot(at_('b2',None,-.09))
def s8(t,d,T):
    """the same water, out of the tap"""
    flat((180,222,250)); [[fi(rr(-60+i*130,200+j*130,122,122,6),(196,232,254)) for i in range(10)] for j in range(13)]; u=seg(t,.1,d*.9)
    with cam(540,980,1.08): fi(rr(380,430,330,70,30),GRY); fi(rr(600,470,80,170,20),GRY); fi(rr(470,350,40,90),GRY); fi(rr(410,330,160,34,16),ROS); fi(rr(-900,430,1300,70),GRY); fi(cv((612,640,1),(668,640,1),(662+6*math.sin(T*30),1000),(654,1360,1),(626,1360,1),(618+6*math.sin(T*26),1000)),SLG); glass(640,1420,2.5,T,SLG,.12+.72*u); fi(rr(-900,1420,3000,900),VI2); riv(0,0,.01) if 0 else None
@shot(at_('b3',None,-.14))
def s9(t,d,T):
    c=math.sin(t*26)
    flat(LIM); burst(540,900,LIM,(222,248,124),14,T*.1)
    with cam(540,960,1+.06*t/d): cu('cit',500,880,2.25,look=(0,-.1),lid=.30,brow=.6,talk=max(M('c',T),.18+.14*c),L=(-120,-210),R_=(180,-330),hold=lambda:glass(196,-250,.9,T,SLG,.5)); [ci(560+i*40,1000-90*math.sin(math.pi*((t*3+i*.3)%1)),9,SLG2) for i in range(3) if t>.15]
# ================================================================= the plan
@shot(at_('c1',None,-.09))
def s10(t,d,T):
    """dig dig dig"""
    with cam(540,1000,1.05,0,5,T):
        grad((120,190,236),PEA,100,900); cloud(200+T*20,330,.8,WHT); fi(rr(-900,800,3000,2000),DIR); [fi(rr(-900,860+i*150,3000,26),DIR2,.6) for i in range(8)]; fi(cv((-100,780,1),(300,820,1),(330,1560,1),(-100,1560,1)),DIR); fi(rr(60,800,980,800,30),DIR2); fi(rr(-900,1540,3000,800),DIR)
        for i,(w,x,y) in enumerate((('wrk',200,1570),('wr2',530,1570),('wrk',820,1570))):
            p=math.sin(T*17+i*2); guy(w,x,y,1.12,rot=10*p,look=(.5,.6),hx=.3,brow=-.7,L=(60,-260-60*p),R_=(150,-170-100*p),step=.5,hold=lambda p=p:shovel(190,-150-110*p,.9,60+40*p)); u=(T*2.7+i*.3)%1; [ci(x+60+(260+40*q)*u,y-240-620*u+900*u*u+q*16,30-q*4,(168,120,110)) for q in range(5)]
@shot(at_('c1','make',-.06))
def s11(t,d,T):
    """the line goes the wrong way on purpose"""
    with cam(lerp(590,540,t/d),lerp(700,860,t/d),1.10): umap(T,canal=eo(t/(d*.8))); pin_=0
@shot(at_('c2',None,-.09))
def s12(t,d,T):
    with cam(540,960,1+.07*t/d): rcu(t,T,a=(255,150,160),b=(255,166,172),lid=.2,look=(lerp(.8,-.8,eo((t-.2)/.35)),0),hx=lerp(.5,-.5,eo((t-.2)/.4)),brow=1.)
@shot(at_('c3',None,-.10))
def s13(t,d,T):
    with cam(lerp(560,530,eo(t/.3)),lerp(760,960,eo(t/.3)),1.25,0,9*math.exp(-6*t),T): umap(T,canal=1,stl=1.1*over(t-.08))
@shot(at_('c4',None,-.10))
def s14(t,d,T):
    """coffee"""
    burst(540,900,ORG,(255,166,96),16,T*.5)
    with cam(540,960,1+.12*over(t),0,7,T):
        cu('stl',520,880,2.2,look=(.1,0),lid=0,brow=1.3,pup=8,talk=max(.3,M('s',T)),L=(-150,-210),R_=(190,-300)); fi(rr(900,1000,130,110,16),CRE); pk.c.drawPath(el(1040,1052,26,30),ST(CRE,14)); [ci(600+70*i+300*t,1010-60*math.sin(i+t*9)+180*t*i*.3,16-i,BRN) for i in range(6)]
@shot(at_('c5',None,-.09))
def s15(t,d,T):
    """a man and a lot of paper"""
    with cam(540,1000,1.08,0,4,T):
        grad((255,196,120),(255,232,190),100,1300); fi(rr(-900,1100,3000,300),AQ2); [fi(rr((i*260-T*500)%2000-400,1160+(i%3)*60,140,10,5),AQ) for i in range(8)]; x=(-T*300)%700; fi(rr(300+x-200,900,520,210,14),CRE); [fi(rr(330+x-200+i*90,940,54,60,6),AQ2) for i in range(5)]; [fi(rr(420+x-200+i*160,720,54,190),INK) for i in range(2)]; fi(rr(-900,1400,3000,900),(214,150,100))
        guy('stl',430+120*t/d,1560,1.35,run=T*2.5,d=1,rot=8,look=(.9,0),hx=.5,brow=-.9,L=(60,-250),R_=(180,-250),hold=lambda:[fi(rr(40+6*math.sin(T*20+i),-290-i*24,200,22,4),CRE if i%2 else (222,214,236)) for i in range(13)]); [fi(rr(300-i*130-60*math.sin(T*9+i),820+i*110+40*math.sin(T*7+i),90,70,4),CRE) for i in range(3)]
@shot(at_('c5','so',-.07))
def s16(t,d,T):
    """already dressed"""
    u=over(t-.22) if t>.22 else 0; r=7*math.sin(T*60)
    with cam(540,1000,1.05,0,5,T):
        flat(NI); [fi(rr(-900+i*150,-900,74,2500),(46,46,108)) for i in range(20)]; fi(rr(-40,780,800,620,50),WOD2); guy('bos',330,lerp(1900,1520,u),1.35,look=(.6,0),hx=.3,lid=0,brow=-.6,grin=1,legs=False,L=(-170,-330),R_=(170,-480)); fi(rr(-900,1290,1700,800,60),ROS); fi(rr(-900,1270,1680,80,40),CRE)
        fi(rr(790,1290,400,60,8),WOD2); fi(rr(820,1340,340,700),WOD3)
        with at(920,1180,1.25,r): ci(0,0,98,LIM); ci(0,0,78,CRE); pk.c.drawLine(0,0,0,-52,ST(INK,12)); pk.c.drawLine(0,0,24,34,ST(INK,14)); [ci(q*56,-98,32,LIM2) for q in(-1,1)]; [fi(rr(q*60-8,76,16,36),INK) for q in(-1,1)]
        [pk.c.drawLine(920+math.cos(a)*190,1150+math.sin(a)*190,920+math.cos(a)*(230+14*math.sin(T*50)),1150+math.sin(a)*(230+14*math.sin(T*50)),ST(LIM,14)) for a in(-2.6,-2.1,-1.55,-1.0,-.5)]
# ================================================================= the morning
def site(T,cut_=0.,dx=0.,men_=True,q=.5,ry=1240,river=True,rk=None,**k):
    """river on the right, dry canal on the left, the wall between"""
    dawn(T,q,900); ground_(1000,(226,236,250),ICE2); fi(rr(-900,1180,1440,2000),DIR2); fi(rr(-900,1180,1440,40),DIR); fi(cv((-900,1000,1),(330,1000,1),(300,1480,1),(-900,1480,1)),DIR2); fi(rr(-900,1000,1240,50),DIR); fi(rr(-900,1480,3000,900),DIR2)
    if river: water(ry,T,rk or DIRTY,x0=660)
    with at(0,0): ridge(600,1560,1.45,cut_,T=T)
@shot(at_('d1',None,-.09))
def s17(t,d,T):
    with cam(650,1030,1.10-.06*eo(t/d)):
        site(T,q=.35); riv(1010,1400,.80,lid=.45,look=(-.8,-.3),brow=.3); water(1390,T,x0=840); snow(T,26); men(210,1500,.72,T,gap=150,tip=0,look=(.6,-.2))
    tag('JANUARY 2, 1900',t-.10)
@shot(at_('d1','one',-.07))
def s17b(t,d,T):
    """the wall, and how big it is"""
    with cam(660,lerp(1350,1180,eo(t/.5)),1.5-.3*eo(t/.5),0,5*math.exp(-4*t),T): site(T,q=.45); guy('bos',350,1540,.66,look=(.7,-1),hx=.3,hy=-.5,brow=1.3,lid=0); riv(950,1400,.8,lid=.4,look=(-.9,-.2)); water(1390,T,x0=880)
@shot(at_('d1','one',-.10,1))
def s18(t,d,T):
    flat(VI2); fi(rr(-900,1300,3000,1200),ICE); snow(T,30)
    with cam(540,980,1.05+.04*t/d):
        for w,x,y,s in(('tr3',210,1620,1.35),('tr4',880,1640,1.45),('bos',545,1700,1.6)): guy(w,x,y,s,look=(0,.9),hy=.4,lid=.35,brow=-.7,L=(-110,-210),R_=(30,-300),br=-50,hold=lambda:(ci(30,-340,42,LIM),ci(30,-340,31,CRE),pk.c.drawLine(30,-340,30,-362,ST(INK,6)),pk.c.drawLine(30,-340,46,-334,ST(INK,6))))
def bundle(x,y,s=1.,r=0.,T=0.):
    with at(x,y,s,r): [shovel(-40+i*28,0+(i%2)*26,.95,-20+i*13+4*math.sin(T*22+i)) for i in range(4)]
@shot(at_('d2',None,-.10))
def s19(t,d,T):
    """late"""
    with cam(540,1020,1.10,0,5,T):
        dawn(T,.5,900); city(1000,VI2,T,9); ground_(1150); x=250+330*t/d; snow(T,24)
        guy('eck',x,1540,1.42,run=T*2.9,d=1,rot=10,look=(.9,0),hx=.5,brow=1.3,lid=0,talk=M('e',T),L=(-120,-330),R_=(150,-330),hold=lambda:bundle(190,-250,1.0,34,T)); puffs(x-170,1540,T,4,-1)
@shot(at_('d2','getting',-.06))
def s20(t,d,T):
    flat((255,150,160)); burst(540,900,(255,150,160),(255,168,176),14,T*.1)
    with cam(540,960,1+.07*over(t)): bundle(880,1180,1.9,10,0); cu('eck',430,900,2.1,look=(.3,0),hx=.1,lid=0,brow=1.4,talk=M('e',T),L=(-140,-210),R_=(180,-300),tilt=-4); [fi(el(700+i*40,760-i*70,12,20),ICE) for i in range(3)]
@shot(at_('d3',None,-.08))
def s21(t,d,T):
    """tink, tink, tink"""
    with cam(600,1120,1.16,0,5,T):
        site(T,q=.6,river=False); 
        for i,(w,x) in enumerate((('tr4',90),('tr3',250),('bos',400))): p=max(0,math.sin(T*19+i*2)); guy(w,x,1570,.82,rot=6+10*p,look=(.9,0),hx=.5,brow=-1,L=(90,-290),R_=(150,-250),hold=lambda p=p:shovel(170,-250,.8,-120+30*p)); hit(530,1230+i*80,(T*3+i*.3)%1,.45,LIM,7)
@shot(at_('d3','ground',-.07))
def s22(t,d,T):
    """a shovel folds"""
    h=.24; a=t>h; u=ei(seg(t,0,h)); b=-78*over(t-h) if a else 0
    flat(VI); fi(rr(-900,1230,3000,1400),ICE); fi(rr(-900,1230,3000,40),WHT); [line([(x,1290),(x+60,1350),(x+30,1420)],ICE2,12) for x in(120,420,800)]
    with cam(540,1030,1.08,0,16*math.exp(-6*max(0,t-h))*a,T): shovel(540,lerp(600,1130,u)-(30*abs(wob(t-h,4,6)) if a else 0),2.1,0,b); a and hit(540,1230,(t-h)/.3,1.5,LIM)
@shot(at_('d4',None,-.16))
def s23(t,d,T):
    v=math.exp(-2.2*t); flat(ICE2); burst(540,900,ICE2,ICE,14,0)
    with cam(540,960,1.04): cu('bos',520+20*v*math.sin(t*90),880,2.1,rot=4*v*math.sin(t*84),look=(0,0),lid=.32,brow=.3,talk=M('b',T),sad=.7,L=(-160,-400+10*v*math.sin(t*95)),R_=(165,-400-10*v*math.sin(t*95)),hold=lambda:shovel(160,-420,1.0,170,60))
@shot(at_('d5a',None,-.09))
def s24(t,d,T):
    """the machine bites"""
    h=.62; u=ei(seg(t,.28,h)); a=t>h
    with cam(640,1060,1.0,0,5+18*math.exp(-5*max(0,t-h))*a,T):
        site(T,q=.7,river=False); dredge(1040,1640,1.12,arm=lerp(-.4,.45,u)-(.12*abs(wob(t-h,4,5)) if a else 0),T=T,look=(-.9,-.1),lid=.15,brow=-1); a and hit(430,1080,(t-h)/.35,1.5,LIM); guy('eck',250,1620,.85,look=(.8,-.4),hx=.4,brow=1.2,grin=.8)
@shot(at_('d5a','nope',-.10))
def s25(t,d,T):
    flat(ROS2); burst(540,900,ROS2,(228,78,118),14,T*.1)
    with cam(540,960,1+.05*t/d): dredge(660,1640,2.0,arm=.1,T=T,look=(-.6,.5),lid=.35,brow=1,sad=1); [fi(pg((90+i*110,lerp(1000,1480,min(1,(t*1.9)**2))),(180+i*110,lerp(1000,1480,min(1,(t*1.9)**2))-20+i*16),(125+i*110,lerp(1000,1480,min(1,(t*1.9)**2))-110)),CRE) for i in range(3)]
@shot(at_('d5',None,-.09))
def s26(t,d,T):
    """the plunger"""
    p=seg(t,.22,d-.03); burst(540,900,(255,226,90),(255,238,140),16,T*.6)
    with cam(540,960,1.02+.06*t/d,0,6,T):
        guy('eck',500,1500,1.75,look=(0,.0),lid=0,brow=-.6,grin=1,talk=.3,L=(-70,lerp(-470,-220,ei(p))),R_=(70,lerp(-470,-220,ei(p))),bl=-60,br=60,hold=lambda:None); y=lerp(-470,-220,ei(p))*1.75+1500+60; fi(rr(484,y,32,1450-y+60),INK); fi(rr(360,y-20,280,40,16),INK); fi(rr(330,1400,340,240,16),ROS); tx('DYNAMITE',500,1545,70,CRE,'bowl',mw=300)
BM=e_('d5',-.02)
@shot(BM)
def s27(t,d,T):
    u=t/d; burst(540,1000,LIM,WHT,14,t*3) 
    with cam(540,960,1,0,26,T): [ci(540+math.cos(a)*420*eo(u),1000+math.sin(a)*420*eo(u),230*(1-.3*u),q) for a,q in[(i*.78,(ROS,ORG,CRE)[i%3]) for i in range(8)]]; ci(540,1000,330*(1-.5*u),WHT)
    title('BOOM',820,t+.1,ROS,330)
@shot(BM+.30)
def s28(t,d,T):
    """one crumb"""
    h=.50; u=cl(t/h); a=t>h
    with cam(450,1130,1.30):
        site(0,q=.7,river=False); [ci(560+i*90,1500-i%3*80,(140-20*(i%3))*max(0,1-t/.45),CRE,.9) for i in range(6)]; guy('eck',610,1600,.95,look=(-.7,-.8),hx=-.3,lid=.05,brow=1.2,L=(-120,-210),R_=(120,-210)) if 0 else None
        guy('bos',360,1640,1.05,look=(lerp(.7,0,u),-.95),hx=lerp(.3,0,u),hy=-.3,lid=.05,brow=1.1,sq=.05*wob(t-h,5,8) if a else 0); ci(lerp(640,360,u),lerp(1000,802,u)-330*4*u*(1-u)*.6,24,DIR); ci(lerp(640,360,u)-6,lerp(1000,802,u)-330*4*u*(1-u)*.6-8,7,mix(DIR,WHT,.4)); a and hit(360,800,(t-h)/.25,.35,LIM,6)
@shot(at_('d6',None,-.10))
def s29(t,d,T):
    with cam(540,960,1+.06*t/d): rcu(t,T,a=VI,b=(104,94,180),lid=.50,look=(0,0),brow=.2,z=1.72,y=1590,x=540)
    title('WAS THAT',275,t+.10,CRE,180,w=800); title('IT?',445,t+.04,LIM,250)
# ================================================================= the crowd
@shot(at_('d7',None,-.09))
def s30(t,d,T):
    """people pop up like mushrooms"""
    with cam(540,1030,1.05+.05*t/d):
        grad((140,196,240),PEA,100,1100); ci(200,420,80,(255,240,190)); city(1000,VI2,T,9); ground_(1100); r=np.random.default_rng(6); W_=('cit','kid','wrk','mem','wr2','tr4','cit','kid')
        for j in range(3):
            for i in range(5):
                u=over(t*1.4-.04*((i*3+j*5)%11)); x=90+i*225+(j%2)*90-40; y=1420+j*190
                guy(W_[(i*3+j)%8],x,y+560*(1-u),.80+.10*j,look=(-.3,.1),brow=.9,lid=0,grin=.7,talk=.3*abs(math.sin(T*7+i*2+j)),L=(-130,-240),R_=(150,-440+30*math.sin(T*12+i)) if (i+j)%3==0 else (120,-240),legs=j<1)
@shot(at_('d7','so',-.08))
def s31(t,d,T):
    """sneaky man notices"""
    flat((140,196,240)); fi(rr(-900,1240,3000,1200),ICE); [guy(w,x,1420,.95,look=(.1,0),lid=0,brow=.8,grin=1,R_=(150,-480+30*math.sin(T*13+x))) for w,x in(('kid',130),('cit',930),('wr2',760),('mem',330))]
    u=eo((t-.35)/.2)
    with cam(540,960,1+.05*t/d): cu('bos',540,960,1.9,look=(lerp(0,-.9,u),0),hx=lerp(0,-.35,u),lid=lerp(.3,0,u),brow=lerp(-.5,1.3,u),L=(-130,-200),R_=(lerp(26,110,u),lerp(-450,-230,u)),br=60)
    title('SO SECRET.',330,t-.40,LIM,210,w=880)
@shot(at_('d8',None,-.10))
def s32(t,d,T):
    burst(540,900,ROS,(255,130,150),18,T*.9)
    with cam(540,960,1+.12*over(t),0,8,T): cu('bos',500,880,2.25,look=(.5,0),hx=.2,lid=0,brow=-1.3,talk=max(.3,M('b',T)),L=(-160,-210),R_=(190,-470+20*math.sin(T*24)),tilt=4)
BR=at_('d9',None,-.12)
@shot(at_('d8','scoop',-.10))
def s33(t,d,T):
    """the bite that works"""
    u=ei(seg(t,0,d*.9))
    with cam(560,1060,1.10+.1*u,0,10,T): site(T,q=.9,river=False); dredge(1020,1640,1.05,arm=lerp(-.5,.55,u),T=T,look=(-.9,.1),lid=0,brow=-1.4)
@shot(BR)
def s34(t,d,T):
    """he comes through the wall, toward us, and does not want to"""
    u=eo(t/.34); g=lerp(.55,1.45,u)+.12*t
    with cam(560,1060,1.06,1.5*math.sin(T*30)*(1-u),20*math.exp(-2.5*t)+4,T):
        site(T,q=.9,river=False); 
        for q in(-1,1):
            with at(600+q*560*u,1560-160*math.sin(math.pi*u),1,q*46*u): k=pk.c; k.save(); k.translate(-600,-1560); k.clipRect(R(-200 if q<0 else 600,300,800,1500)); ridge(600,1560,1.45); k.restore()
        for i in range(12): a=-math.pi*(i+.5)/12; r=(260+640*eo(t/.6))*(1+.2*(i%3)); ci(560+math.cos(a)*r,1250+math.sin(a)*r*.8+300*t*t,(46-18*(i%3))*(1.1-t),(190,184,110) if i%2 else CRE)
        for i in range(8): a=-math.pi*(i+.5)/8; r=300+760*eo(t/.55); fi(pg(*[(560+math.cos(a)*r+34*math.cos(b+t*9+i),1180+math.sin(a)*r*.75+500*t*t+34*math.sin(b+t*9+i)) for b in(0,1.7,3.0,4.6)]),DIR if i%2 else DIR2)
        riv(560,lerp(1700,1500,u),g,lid=0,look=(0,.1),brow=1.7,talk=1,pup=10,sad=.3,sq=-.16*(1-u)+.05*math.sin(T*22),L=(-400,-430+40*math.sin(T*26)),R_=(400,-430-40*math.sin(T*26)),bl=60,br=-60); water(lerp(1750,1470,u),T,sp_=3)
@shot(at_('d9','its',-.07,1))
def s35(t,d,T):
    burst(540,900,AQ,(84,206,234),16,T*.8)
    with cam(540,960,1+.08*over(t),0,6,T): guy('tr3',130,1750-60*abs(math.sin(T*11)),1.3,look=(.2,0),grin=1,talk=.6,brow=1,L=(-120,-620),R_=(130,-620)); guy('tr4',960,1750-60*abs(math.sin(T*11+1)),1.45,look=(-.2,0),grin=1,talk=.6,brow=1,L=(-130,-620),R_=(120,-620)); cu('eck',540,900-40*abs(math.sin(T*12)),2.15,look=(0,0),lid=0,brow=1.2,grin=1,talk=max(.35,M('e',T)),L=(-210,-600),R_=(210,-600),bl=-70,br=70)
@shot(at_('e1',None,-.12))
def s36(t,d,T):
    """POSTER"""
    flat(ROS); fi(pg((-300,1250),(1400,760),(1400,2300),(-300,2300)),NI)
    with cam(540,960,1+.05*over(t)+.03*t/d): 
        riv(640,1610,1.72,DIRTY,lid=0,look=(-.6,.0),pup=12,ew=60,brow=1.6,talk=.95,lean=-120-16*math.sin(T*9),rot=-7,sad=.3,R_=(290,-500),br=-60); water(1650,T,x0=-900,sp_=-5); [fi(rr(820+i*30,700+i*130,420,18,9),CRE,.9) for i in range(4)]
    title('OTHER',290,t+.10,LIM,225,w=840); title('WAY!',490,t+.06,CRE,245,w=780)
@shot(at_('e1',None,.92))
def s37(t,d,T):
    """holding on to the only sign he likes"""
    u=t/d; br_=.62; a=u>br_; g=ei(seg(u,br_,1.)); x=430-1150*g; bend=-9-26*seg(u,0,br_)+3*math.sin(T*40); px,py=850,1420
    with cam(540,1050,1.06,0,7+10*a*(1-g),T):
        dawn(T,.9,900); ground_(1000,(226,236,250),ICE2); fi(rr(-900,1390,3000,900),SLG); water(1330,T,sp_=-7); 
        def post(X,Y,r,cut):
            with at(X,Y,1,r): fi(rr(-15,-560,30,560 if not cut else 470,6),WOD3); fi(pg((-170,-640),(130,-640),(220,-560),(130,-480),(-170,-480)),CRE); fi(pg((-150,-622),(122,-622),(194,-560),(122,-498),(-150,-498)),AQ2); tx('LAKE',10,-522,104,CRE,'bowl',mw=230)
        if a: fi(rr(px-15,py-90,30,120,6),WOD3); fi(pg((px-15,py-90),(px-4,py-122),(px+4,py-96),(px+15,py-118),(px+15,py-80),(px-15,py-80)),WOD3)
        else: post(px,py,bend,0)
        r_=math.radians(bend); hx,hy=px+math.sin(r_)*330,py-math.cos(r_)*330
        if a: post(x+430,1380-120*math.sin(math.pi*min(1,g*1.5)),bend-60*g,1); hx,hy=x+330,1100
        riv(x,1480,1.25,lid=0,look=(.9,-.3) if not a else (0,0),hx=.2,brow=1.6,talk=.55+.35*a,lean=lerp(-60,-150,min(1,u/br_)),rot=-8,pup=10,sad=.4,R_=((hx-x)/1.25+20,(hy-1480)/1.25+50),br=-20); water(1450,T,sp_=-7)
        if a: [fi(pg((px+math.cos(q)*240*g,py-140+math.sin(q)*240*g),(px+22+math.cos(q)*240*g,py-130+math.sin(q)*240*g),(px+6+math.cos(q)*240*g,py-170+math.sin(q)*240*g)),WOD3) for q in(-2.6,-2,-1.3,-.7)]
@shot(at_('e2',None,-.09))
def s38(t,d,T):
    """backward, very fast"""
    u=t/d
    with cam(540,1020,1.08,0,7,T):
        grad((120,196,244),PEA,100,1100); ci(230,420,80,(255,240,190)); x=(T*900)%700; [fi(rr((i*350+T*700)%2100-500,760+(i%2)*60,240,500,6),(VI2,ROS,(255,196,120),AQ)[i%4]) for i in range(6)]; ground_(1180,(226,236,250)); men(0+(i:=0),0,.001,T) if 0 else None
        [guy(w,(300+j*700+T*1100)%2100-500,1230,.62,look=(-.9,.2),hx=-.5,brow=1.4,lid=0,L=(-130,-460),R_=(130,-460)) for j,w in enumerate(('cit','kid','wrk'))]; water(1300,T,sp_=-9); riv(385-20*math.sin(T*6),1470,1.3,lid=0,look=(-.9,-.1),hx=-.4,brow=1.5,talk=.6,lean=180,rot=6+4*math.sin(T*16),L=(-380,-330+40*math.sin(T*20)),R_=(350,-420),pup=10); [(c_:=pk.c,c_.save(),c_.translate(385+350*1.3,1470-440*1.3),c_.rotate(18+6*math.sin(T*15)),fi(rr(-13,-250,26,380,6),WOD3),fi(pg((-130,-330),(110,-330),(180,-262),(110,-194),(-130,-194)),CRE),fi(pg((-114,-316),(103,-316),(160,-262),(103,-208),(-114,-208)),AQ2),tx('LAKE',4,-228,84,CRE,'bowl',mw=190),c_.restore()) for _ in(0,)]; water(1430,T,sp_=-9); lines(0,T,CRE,9,.6,12,500,5200)
# ================================================================= liquid
@shot(at_('f1',None,-.09))
def s39(t,d,T):
    """a car wash for a river"""
    u=seg(t,.15,d*.75); x=lerp(-200,1250,u); grad((150,220,250),(232,246,255),100,1300); cloud(180,330,.8,WHT); cloud(900,450,.9,WHT); k=pk.c
    with cam(540,1000,1.05):
        riv(540,1450,1.6,DIRTY,lid=.1,look=(.5,0),brow=.8); water(1440,T); k.save(); k.clipRect(R(-900,-900,900+x,3800)); grad((150,220,250),(232,246,255),100,1300); riv(540,1450,1.6,CLEAN,lid=.05,look=(.5,0),brow=.9,grin=.9,shine=1); water(1440,T,CLEAN); k.restore(); [ci(x+20*math.sin(T*14+i),300+i*120,44+14*math.sin(T*9+i*2),WHT,.95) for i in range(13)]
@shot(at_('f1','real',-.20))
def s40(t,d,T):
    u=eo(t/.34); burst(540,900,VI,VI2,16,T*.5)
    with cam(540,960,1): paper_(540,900,lerp(.1,1.42,u),lerp(-700,-4,u))
@shot(at_('f2',None,-.08))
def s41(t,d,T):
    with cam(540,1000,1.06+.04*t/d,0,2,T):
        grad((255,206,140),PEA,100,1200); city(1120,(236,150,130),T,4,1.5); fi(rr(-900,1100,3000,1400),(190,150,170)); guy('kid',500,1660,1.95,look=(.0,0),lid=0,brow=1,grin=1,talk=M('k',T),tilt=5*math.sin(T*7),L=(-130,-230),R_=(170,-560+14*math.sin(T*16)),br=40,hold=lambda:[fi(rr(-190,-250+i*14,150,13,3),CRE if i%2 else (220,210,220)) for i in range(7)]); paper_(880,500+24*math.sin(T*16),.50,10+4*math.sin(T*16))
@shot(at_('f2','resembles',-.10))
def s42(t,d,T):
    flat((250,244,228)); u=over(t)
    with cam(540,960,1+.06*t/d,-3): [[fi(rr(-60+j*400,1180+i*56,350,18),(190,184,186)) for i in range(16)] for j in range(4)]; fi(rr(-900,380,3000,14),INK); tx('NOW RESEMBLES',540,640,130,INK,'bowl',mw=920); tx('LIQUID',540,960,320*max(.3,u),ROS2,'bowl',mw=900*max(.3,u)); fi(rr(-900,1080,3000,14),INK)
@shot(at_('f3',None,-.09))
def s43(t,d,T):
    """was that nice?"""
    with cam(540,960,1+.06*t/d): rcu(t,T,CLEAN,a=(255,214,120),b=(255,224,148),lid=.12,look=(lerp(0,.8,eo((t-.35)/.15)),0),brow=1.,grin=.3,shine=.8)
# ================================================================= too late
@shot(at_('g1',None,-.09))
def s44(t,d,T):
    u=t/d
    with cam(540,1050,1.06,0,4,T): steps_(0,T); guy('stl',lerp(330,560,u),lerp(1780,1330,u),lerp(1.35,.85,u),run=T*2.6,d=1,rot=8,look=(.3,-.5),hx=.3,brow=-.9,talk=.3,L=(-170,-300),R_=(120,-560),hold=lambda:(fi(rr(50,-760,190,230,6),WHT),fi(rr(50,-760,190,230,6),CRE),tx('STOP!',145,-640,70,ROS2,'bowl',mw=160),[fi(rr(72,-610+i*26,146,9),(190,184,200)) for i in range(3)])); tx('SUPREME COURT',540,598,62,NI,'bowl',mw=620)
@shot(at_('g1','the',-.07,1))
def s45(t,d,T):
    """the gate goes up"""
    g=eo((t-.35)/.4)
    with cam(540,1050,1.06,0,3+10*g,T):
        grad((150,210,245),PEA,100,1000); fi(rr(-900,820,3000,1600),(176,178,206)); [fi(rr(-120+i*230,840+(j*120),216,108,6),(190,194,220)) for i in range(7) for j in range(9)]; fi(rr(220,700,640,900),NI2); fi(rr(190,560,70,1100,8),WOD3); fi(rr(820,560,70,1100,8),WOD3); fi(rr(170,520,740,80,10),WOD3)
        y=1180-560*g; [fi(rr(262,y-380+i*96,556,88,8),ROS if i%2 else ROS2) for i in range(6)]; fi(rr(470,420,14,y-700),INK) if y>720 else None
        g>0 and (fi(cv((262,1040+60*(1-g),1),(818,1040+60*(1-g),1),(1000*1,1400),(1300,2000,1),(-220,2000,1),(90,1400)),AQ),[ci(150+i*110,1420+50*math.sin(T*14+i*2),70+16*math.sin(T*11+i),CRE) for i in range(8)],riv(540,1420,.85,CLEAN,lid=0,look=(0,0),brow=1.2,talk=.7,L=(-330,-470),R_=(330,-470),grin=.6)); fi(rr(-900,1560,3000,900),AQ)
        guy('eck',965,830,.62,look=(-.5,.6),grin=1,brow=1,L=(-120,-210),R_=(-90,-330)); pk.c.drawCircle(930,660,52,ST(INK,16)); [pk.c.drawLine(930,660,930+52*math.cos(a+T*9*(t>.3)),660+52*math.sin(a+T*9*(t>.3)),ST(INK,10)) for a in(0,1.57,3.14,4.71)]
@shot(at_('g1','last',-.10))
def s45b(t,d,T):
    """downhill, past St. Louis, and somebody else is next"""
    v=io(t/(d*1.0)); P_=[(600,640),(460,800),(330,1050),(300,1300),(330,1500)]; q=v*3.4; i=min(3,int(q)); x=lerp(P_[i][0],P_[i+1][0],q-i); y=lerp(P_[i][1],P_[i+1][1],q-i)
    with cam(540,lerp(880,1090,v),1.12,0,3,T): umap(T,1,1,1.05*over(t-.35),k_=CLEAN); riv(x,y+50,.34,CLEAN,lid=.05,look=(0,.8),brow=1,talk=.6,grin=.5,ew=70,pup=18,L=(-330,-420),R_=(330,-420))
@shot(at_('g2',None,-.11))
def s46(t,d,T):
    """they were at lunch"""
    flat((70,150,140)); burst(540,900,(64,146,136),(78,162,150),14,T*.06)
    with cam(540,960,1+.06*over(t)): cu('bos',540,860,2.0,look=(.55,-.1),hx=.15,lid=.28,brow=.9,grin=.85,talk=M('b',T),L=(-190,-330),R_=(190,-330),hold=lambda:(fi(cv((-70,-420),(70,-420),(90,-220),(0,-170),(-90,-220)),WHT),fi(rr(182,-470,16,160,6),GRY),[fi(rr(170+i*14,-520,8,60,3),GRY) for i in range(4)],fi(el(192,-530,40,26),BRN))); fi(rr(-900,1390,3000,1000),CRE); fi(el(540,1420,260,40),WHT); fi(el(540,1410,200,26),(224,222,236)); fi(el(540,1384,120,44),(196,110,70))
# ================================================================= the court
@shot(at_('h1',None,-.09))
def s47(t,d,T):
    with cam(540,1010,1.12-.06*eo(t/d)):
        court(T,0); guy('jud',540,1320,1.15,look=(-.3,.6),hy=.2,lid=.4,brow=-.3,L=(-170,-210),R_=(170,-210),legs=False); bench(1180); guy('stl',190,1690,1.05,look=(.5,-.6),hx=.3,brow=-.7,lid=.15); guy('bos',900,1690,1.1,look=(-.5,-.3),hx=-.3,lid=.3,brow=.3,grin=.5)
    tag('1906',t-.10)
@shot(at_('h2',None,-.09))
def s48(t,d,T):
    burst(540,900,ORG,(255,166,96),16,T*.5)
    with cam(540,960,1+.08*over(t),0,5,T): cu('stl',480,880,2.2,look=(.5,-.1),hx=.25,lid=0,brow=-1.3,pup=8,talk=max(.2,M('s',T)),L=(-140,-210),R_=(230,-400+26*math.sin(T*20)),tilt=3)
@shot(at_('h3',None,-.10))
def s49(t,d,T):
    u=eo(t/.5); flat((112,58,74)); burst(540,900,(112,58,74),(122,66,82),14,0)
    with cam(540,960,1+.10*t/d): cu('jud',540,860-10*u,2.5,look=(-.45,.35),hx=-.15,hy=.2*u,lid=.42,brow=lerp(-.2,.8,u),talk=M('j',T),L=(-120,-200),R_=(120,-200))
@shot(e_('h3',.04))
def s50(t,d,T):
    """the longest second of his life"""
    with cam(540,1040,1.10+.04*t/d):
        court(0); bench(1180); x=(0 if t<.3 else -.9 if t<.58 else .9 if t<.84 else 0); guy('stl',540,1660,1.5,look=(x,-.1),hx=.25*x,lid=.02,pup=7,brow=1.1,sad=.3,L=(-150,-215),R_=(150,-215)); fi(el(640,930+150*seg(t,.35,1.0),13,21),ICE)
@shot(at_('h4',None,-.10))
def s51(t,d,T):
    flat((150,180,214)); burst(540,900,(150,180,214),(160,190,222),14,0)
    with cam(540,960,1+.03*t/d): cu('stl',540,880,2.35,look=(.75,.35),hx=.15,lid=.25,brow=1,pup=8,talk=M('s',T)*.7,sad=.4,L=(-30,-250),R_=(30,-250),tilt=-3)
@shot(at_('h4b',None,-.12))
def s52(t,d,T):
    """she heard that"""
    burst(540,900,(255,214,70),(255,228,120),18,T*.9); u=over(t)
    with cam(540,960,1+.10*u,0,10*math.exp(-3*t)+2,T): cu('mem',500,900+500*(1-min(1,u)),2.2,look=(0,0),lid=0,brow=1.5,pup=9,talk=max(.35,M('m',T)),L=(-170,-230),R_=(165,-330),hold=lambda:glass(178,-250,.9,T,SLG,.6)); 
@shot(at_('h5',None,-.26))
def s53(t,d,T):
    h=.26; a=t>h; r=lerp(-62,4,ei(seg(t,.04,h)))
    with cam(540,1000,1.08,0,22*math.exp(-6*max(0,t-h))*a,T): court(0); cu('jud',470,830,1.75,look=(0,0),lid=.45,brow=-.5,talk=M('j',T),L=(-130,-200),R_=(210,-260)); bench(1320); gavel(905,1290,1.9,180-r*-1 if 0 else 180+r*-1*-1); a and hit(960,1270,(t-h)/.3,.7,LIM,8)
# ================================================================= today
def today(T,k_,gx=None):
    grad((70,176,244),(206,240,255),100,1000); cloud((200+T*30)%1400-150,300,.8,WHT); cloud(900,460,.6,WHT)
    for i,(x,w,h,c) in enumerate(((-60,170,520,(96,126,190)),(120,130,820,(54,78,140)),(260,170,440,(150,170,214)),(450,120,640,(84,110,176)),(590,190,520,(120,150,206)),(790,140,900,(60,86,150)),(950,200,600,(140,164,214)))): fi(rr(x,1080-h,w,h+40,4),c); [fi(rr(x+16+(j%4)*(w-32)/4,1080-h+26+(j//4)*50,(w-32)/4-9,30),mix(c,ICE,.55)) for j in range(4*int((h-30)//50))]; i in(1,5) and [fi(rr(x+w*q,1080-h-110,10,120),c) for q in(.3,.65)]
    fi(rr(-900,1070,3000,90),(206,206,222)); fi(rr(-900,1070,3000,16),WHT); [fi(rr(-60+i*84,1020,9,60),(120,126,160)) for i in range(16)]; fi(rr(-900,1018,3000,10),(120,126,160)); water(1150,T,k_,-3)
@shot(at_('i1',None,-.09))
def s54(t,d,T):
    with cam(540,1030,1.06+.04*t/d): today(T,CLEAN); riv(640-60*t/d,1480,1.15,CLEAN,lid=.3,look=(-.7,0),hx=-.3,brow=.3,grin=.5,lean=130,shine=.7); water(1440,T,CLEAN,-3); [fi(pg((330-i*100-(T*160)%100,1290),(390-i*100-(T*160)%100,1250),(390-i*100-(T*160)%100,1330)),CRE) for i in range(3)]
    tag('TODAY',t-.08)
@shot(at_('i1','and',-.06))
def s55(t,d,T):
    """a boat and a very large bag of dye"""
    u=eo((t-.25)/(d*.8)); x=lerp(900,330,t/d); k=pk.c
    with cam(540,1040,1.06,0,3,T):
        today(T,CLEAN); k.save(); k.clipRect(R(x+60,-900,3000,4000)); water(1150,T,GREEN,-3); k.restore(); [fi(el(x+90+(i*97%170)+20*math.sin(T*5+i),1190+i*52,70-(i%3)*14,20),(GREEN['foam'] if i%2 else GREEN['col'])) for i in range(14)]
        with at(x,1330+10*math.sin(T*8),1.3,2*math.sin(T*7)): guy('eck',-60,-50,.62,look=(.6,0),grin=1,legs=False,top=True) if 0 else None; guy('wrk',60,0,.72,look=(.8,.3),hx=.4,grin=1,legs=False,brow=.8,L=(60,-330),R_=(190,-330),hold=lambda:(fi(cv((120,-420,1),(230,-440,1),(260,-300),(200,-250),(120,-290)),ORG),fi(cv((240,-330,1),(262,-290,1),(330,-60,1),(270,-60,1)),LIM2))); fi(cv((-260,-90,1),(220,-90,1),(180,30,1),(-180,30,1)),ROS); fi(rr(-270,-106,500,26,8),CRE)
    title('GREEN',330,t-at_('i1','green',-.05)+T-t,LIM,230,w=800) if T>at_('i1','green',-.05) else None
@shot(at_('i2',None,-.14))
def s56(t,d,T):
    """again"""
    g=seg(t,K['i2'][1]-K['i2'][0]+.45,K['i2'][1]-K['i2'][0]+.60)
    with cam(540,960,1+.08*over(t)+.03*t/d): 
        rcu(t,T,GREEN,a=(255,120,144),b=(255,136,156),lid=lerp(.34,.49,g),look=(0,-.1),brow=.7*(1-g)); 
        with at(620,330+4*math.sin(T*5),1.5,10): fi(el(0,0,130,22),(20,110,64)); fi(cv((-78,0,1),(-70,-120,1),(70,-120,1),(78,0,1)),(28,140,78)); fi(rr(-76,-44,152,34),INK); fi(rr(-22,-50,44,44,4),(255,214,70)); fi(rr(-11,-39,22,22,2),INK)
NOCAP=('e1','d6')
SH.sort(key=lambda q:q[0])
# ---------------------------------------------------------------- words on screen
def big(s,y,t,col,edge=INK,z0=190):
    if t<=0: return
    z=min(z0,fit(s,930,'bowl')); m=tw(s,z,'bowl'); u=over(t)
    with at(540,y+z*.35,u,-3): f=F('bowl',z); k=pk.c; k.drawString(s,-m/2+7,9,f,ST(edge,z*.16)); k.drawString(s,-m/2,0,f,ST(edge,z*.16)); k.drawString(s,-m/2,0,f,P(col))
def tag(s,t):
    if t>0:
        with at(520,310,over(t)*min(1,800/tw(s,110,'bowl')),-3): m=tw(s,110,'bowl'); fi(rr(-m/2-40,-96,m+80,140,20),LIM); tx(s,0,18,110,NI,'bowl')
def caps():
    o=[]
    for k,(a,b,x) in K.items():
        x=x.replace('January second, nineteen hundred','January 2, 1900').replace('Saint Louis','St Louis'); A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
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
        o+=[] if k in NOCAP else [[T[g[0]],None,' '.join(A[i] for i in g),WHO[k],b] for g in mg]
    i=0
    while i<len(o)-1:
        if o[i][4]==o[i+1][4] and o[i][2][-1] not in '.?!' and o[i+1][0]-o[i][0]<.42 and len(o[i][2]+o[i+1][2])<=22: o[i][2]+=' '+o[i+1][2]; del o[i+1]
        else: i+=1
    for i,q in enumerate(o): nx=min([a for a,b,x in K.values() if a>q[0]+.01]+[99]); nx=min(nx,o[i+1][0]) if i+1<len(o) else nx; q[1]=min(nx-.07,q[4]+.25)
    return o
CAP=caps(); CC=dict(n=WHT,r=(206,240,110),b=(206,190,255),e=(255,170,186),s=(255,196,130),j=(208,234,252),k=(255,226,120),c=(255,186,210),m=(255,206,100))
def captions(T):
    for a,b,s,w,_ in CAP:
        if a-.03<=T<b-.03: 
            s=s.rstrip('.,').replace('St Louis','St. Louis').replace('nineteen twenty-nine','1929').replace('..','.') ; z=min(92,fit(s,900,'bowl')); m=tw(s,z,'bowl'); u=.8+.2*over((T-a+.03)*1.6); k=pk.c
            with at(520,1470,u): f=F('bowl',z); k.drawString(s,-m/2+4,6,f,ST(INK,20)); k.drawString(s,-m/2,0,f,ST(INK,19)); k.drawString(s,-m/2,0,f,P(CC[w]))
_n=np.random.default_rng(1); TEX=cv2.GaussianBlur(_n.normal(0,1,(1920,1080)).astype(np.float32),(0,0),1.1); TEX=1+TEX/TEX.std()*.016
TEX=np.clip(TEX[...,None]*250,0,256).astype(np.uint16)
BUF=np.zeros((1920,1080,4),np.uint8); SF=skia.Surface(BUF)
GROUND=set()
def at_shot(T):
    i=max(j for j,(a,f) in enumerate(SH) if a<=T+1e-6); return i
def raw(T,cap=True):
    i=at_shot(T); a,f=SH[i]; CLK[0]=T; SHD[0]=f.__name__ in GROUND; d=(SH[i+1][0] if i+1<len(SH) else END)-a; k=SF.getCanvas(); pk.setc(k); k.resetMatrix(); k.save(); k.clear(skia.Color(*map(int,CR))); f(T-a,d,T); k.restore(); cap and captions(T); SF.flushAndSubmit(); return np.minimum(255,(BUF[...,2::-1].astype(np.uint16)*TEX)>>8).astype(np.uint8)
def frame(i,fps=24): return raw(i/fps+1e-4)
if __name__=='__main__':
    import subprocess,time
    if sys.argv[1]=='len': print(END,len(SH)); [print(f.__name__,round(a,2),round((SH[i+1][0] if i+1<len(SH) else END)-a,2)) for i,(a,f) in enumerate(SH)]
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
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        front=cv2.imread(sys.argv[5]) if len(sys.argv)>5 else None # YouTube: the cover is the first 3 frames
        for i in range(a,min(b,int(END*24))): p.stdin.write((front if front is not None and i<3 else frame(i)).tobytes())
        p.stdin.close(); p.wait()
