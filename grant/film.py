"""President Grant and the speeding ticket. every shot = function of local time t and length d."""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/grant'); from kit import *; import kit
V='/home/claude/ink/grant/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92)
END=K['h3'][1]+1.75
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


def road(T,v=900,**k): town(T,-T*v,**k)
def mcap(c,x,y,t): pass
# ================================================================= hook
@shot(0)
def s1(t,d,T):
    """a carriage comes at a man who does not move"""
    u=t/d
    with cam(540,1020,1.04,0,5,T):
        town(T,-200-T*60); buggy(lerp(-560,330,u),1470,.70,T,grin=1,talk=.6,lid=0,brow=1,h1=dict(grin=1,look=(.8,0)),h2=dict(grin=1,tongue=1,look=(.5,.2))); puffs(lerp(-700,190,u),1470,T,4,-1); guy('wes',850,1610,1.22,look=(-.9,-.05),hx=-.45,lid=.28,brow=-.3,L=(-170,-590),R_=(130,-210),bl=40)
@shot(at_('a1','arrest',-.08))
def s2(t,d,T):
    burst(540,900,APR,(255,188,130),16,T*.2)
    with cam(540,960,1+.09*t/d): cu('wes',540,900,2.2,look=(lerp(-.5,0,eo(t/.25)),0),hx=lerp(-.25,0,eo(t/.3)),lid=.34,brow=-.4,L=(-130,-210),R_=(130,-210))
@shot(at_('a2',None,-.09))
def s3(t,d,T):
    """the happiest man in America"""
    f=math.sin(T*40); grad(SKC,PEA,0,1500); [cloud((a-T*1500)%1900-400,b,s_,CRE,.95) for a,b,s_ in((200,420,1.3),(900,800,1.7),(1500,1250,1.5))]
    with cam(540,960,1.03,-3+2*math.sin(t*9),7,T): cu('gra',540,880+12*f,2.3,look=(.2,0),lid=0,brow=1.2,grin=1,talk=.8,pup=9,tilt=5*f,L=(-120,-250+10*f),R_=(140,-260-10*f)); noodle((880,1560),(1300,1300),40,20,BRN2)
    lines(0,T,CRE,16,.8,12,600,5600)
@shot(at_('a3',None,-.09))
def s4(t,d,T):
    with cam(540,1000,1.05+.05*t/d): 
        town(T,-500); guy('wes',560,1690,1.5,look=(-.5,0),hx=-.2,lid=.36,brow=-.2,talk=M('w',T),L=(-70,-250),R_=(100,-250),hold=lambda:(fi(rr(-70,-300,110,140,8),CRE),[fi(rr(-56,-280+i*26,80,8),GRY) for i in range(4)],fi(pg((100,-270),(40,-216),(112,-250)),YEL)))
@shot(at_('a4',None,-.09))
def s5(t,d,T):
    burst(540,900,SKC,(176,228,234),14,-T*.2)
    with cam(540,960,1+.08*over(t)): cu('gra',540,880,2.25,look=(-.3,-.1),lid=0,brow=1.5,pup=11,talk=M('g',T),L=(-170,-210),R_=(30,-250),tilt=-4)
# ================================================================= the weakness
@shot(at_('b1',None,-.09))
def s6(t,d,T):
    """a statue of himself"""
    grad((255,206,120),(255,236,190),0,1500); burst(540,760,(255,206,120),(255,220,150),18,T*.1); [star(a,b,34,CRE,T+a) for a,b in((140,480),(940,520),(200,900),(900,950))]
    with cam(540,1040,1.12-.06*t/d):
        fi(rr(250,1330,580,700,10),(206,200,196)); fi(rr(210,1300,660,60,10),(230,226,220)); guy('gen',540,1310,1.12,look=(.3,-.4),hx=.1,lid=.25,brow=-.3,L=(-120,-230),R_=(150,-640),br=30,hold=lambda:(pk.c.drawLine(150,-700,190,-980,ST(GRY,16)),fi(rr(116,-706,76,18,6),YEL)))
@shot(at_('b1','weakness',-.52))
def s7(t,d,T):
    """then a horse walks by"""
    u=over(t-.12) if t>.12 else 0; flat((255,170,160)); burst(540,900,(255,170,160),(255,186,176),14,0)
    with cam(540,980,1.02+.05*t/d):
        cu('gen',330,920,1.85,look=(lerp(0,.9,eo(t/.15)),0),hx=.4,lid=0,brow=1.3,grin=1,pup=17,L=(-100,-250),R_=(60,-270),bl=-30,br=30); hhead(lerp(1300,800,eo(t/.3)),1010,1.45,H1,look=(-.3,0),lid=.4,brow=-.3,grin=.5,T=T) if 0 else None
        with at(lerp(1400,860,eo(t/.3)),1020,1,0,kx=-1.5,ky=1.5): hhead(0,0,1,H2,look=(.4,0),lid=.42,grin=.6,T=T); fi(cv((-60,20),(-130,900,1),(150,900,1),(60,60)),H2['c'])
        [ (lambda X,Y,z:(ci(X-22*z,Y,26*z,BUR),ci(X+22*z,Y,26*z,BUR),fi(pg((X-45*z,Y+12*z),(X+45*z,Y+12*z),(X,Y+66*z)),BUR)))(430+i*70+20*math.sin(T*5+i),620-i*60-90*((t*1.4+i*.3)%1),u*(1+.3*(i%2))) for i in range(4)]
@shot(at_('b2',None,-.09))
def s8(t,d,T):
    with cam(540,1020,1.05,-2,8,T): road(T,1700); buggy(lerp(110,200,t/d),1500,.78,T,'gen',grin=1,talk=max(.5,M('g',T)),lid=0,brow=1,h1=dict(grin=1,tongue=1),h2=dict(grin=1)); puffs(-60,1500,T,4,-1); lines(0,T,CRE,10,.7,12,600,5600)
# ================================================================= 1866, twice
@shot(at_('b3',None,-.09))
def s9(t,d,T):
    """whistle"""
    z=at_('b3','cop',-.08)-T+t; a=t>z
    with cam(540,1040,1.10+.03*t/d,0,3+5*a,T):
        town(T,-900 if a else -900-200*(z-t)); x=lerp(-900,20,eo(t/(z+.25))) if 1 else 0; buggy(x,1480,.74,T,'gen',run=0 if a else 1,grin=1,lid=0,brow=.8,h1=dict(look=(.8,0))) ; u=over(t-z+.05); u>0 and guy('cop',900,1620+900*(1-min(1,u)),1.2,look=(-.9,0),hx=-.4,lid=0,brow=1.2,L=(-150,-560),R_=(40,-440),br=60,hold=lambda:fi(rr(-30,-462,60,22,8),YEL)); a and [pk.c.drawLine(780-i*24,870-i*60,740-i*30,850-i*66,ST(YEL,12)) for i in range(3)]
    tag('1866',t-.08)
@shot(at_('b3','middle',-.06))
def s9b(t,d,T):
    """he has to look up at a general"""
    with cam(560,1000,1.10+.05*t/d): town(T,-900); buggy(230,1560,1.12,T,'gen',run=0,look=(.8,.1),hx=.4,brow=.9,lid=.1,grin=.5); guy('cop',880,1690,1.3,look=(-.9,-.1),hx=-.45,lid=0,brow=1.3,pup=8,L=(-60,-250),R_=(60,-250),rot=2*math.sin(T*20))
@shot(at_('b4',None,-.09))
def s10(t,d,T):
    burst(540,900,SG,(184,224,176),14,T*.15)
    with cam(540,960,1+.06*t/d): cu('cop',540,880,2.2,look=(.3,-.2),lid=0,brow=1.3,sad=.3,talk=M('c',T),L=(-50,-250),R_=(50,-250),tilt=3*math.sin(T*16)); [fi(el(700+i*46,720-i*50,12,20),WHT) for i in range(2)]
@shot(at_('b5',None,-.10))
def s11(t,d,T):
    flat(YEL); burst(540,900,YEL,(255,228,120),14,0)
    with cam(540,960,1+.07*over(t)): cu('gen',540,880,2.3,look=(.0,-.1),lid=.12,brow=1.4,talk=M('g',T),L=(-190,-330),R_=(190,-330))
@shot(at_('b6',None,-.10))
def s12(t,d,T):
    """gone. the whistle man spins"""
    u=eo(t/(d*.8))
    with cam(540,1040,1.08,0,8,T):
        town(T,-900); guy('cop',330,1600,1.25,rot=14*math.sin(t*22),fl=math.cos(t*16) if abs(math.cos(t*16))>.2 else .2,look=(.6,0),lid=0,brow=1.5,pup=6,talk=.5,L=(-170,-430),R_=(170,-430)); buggy(lerp(300,1900,u*u),1480,.74,T,'gen',grin=1,lid=0); [ci(lerp(200,900,(i/9))+40*math.sin(T*9+i),1480-(i%3)*46,(90-6*i)*(1-.5*t/d),CRE,.95) for i in range(10)]
@shot(at_('b7',None,-.09))
def s13(t,d,T):
    """again, in the sun"""
    with cam(540,1030,1.06,2,7,T):
        road(T,1500,sky=((255,190,110),(255,236,180))); ci(840,430,130,YEL); [fi(rr(840+math.cos(a+T)*170-9,430+math.sin(a+T)*170-9,18,18),YEL) for a in np.arange(0,6.28,.52)]; buggy(lerp(40,210,t/d),1500,.78,T,'gen',grin=1,talk=.5,lid=0,h1=dict(grin=1),h2=dict(tongue=1,grin=1)); puffs(-90,1500,T,4,-1)
    title('AGAIN.',330,t-.35,YEL,210) if 0 else None
@shot(at_('b8',None,-.09))
def s14(t,d,T):
    burst(540,900,SG,(184,224,176),14,-T*.4)
    with cam(540,960,1+.10*over(t),0,5,T): cu('cop',540,880,2.35,look=(.4,0),lid=.05,brow=-1.2,talk=max(.3,M('c',T)),L=(-150,-210),R_=(190,-440))
@shot(at_('b9',None,-.11))
def s15(t,d,T):
    flat(YEL); burst(540,900,YEL,(255,228,120),14,0); z=seg(t,d-.34,d-.24)
    with cam(540,960,1+.09*over(t)): cu('gen',540,880,2.45,look=(lerp(0,.8,z),-.1),lid=lerp(.12,.25,z),brow=1.4*(1-z)+.3,grin=.8*z,talk=M('g',T),L=(-190,-330),R_=(190,-330))
# ================================================================= the White House
def wh(T):
    grad(SKC,CRE,100,1200); cloud(200+T*12,360,.9,WHT); fi(rr(-100,720,1280,470),CRE); fi(pg((300,720),(780,720),(540,560)),CRE); fi(pg((350,706),(730,706),(540,590)),(226,222,214)); [fi(rr(320+i*112,720,44,470),WHT) for i in range(5)]; [fi(rr(x,820+j*170,90,120,4),(150,180,196)) for x in(-20,110,830,960) for j in range(2)]; fi(rr(290,720,500,22),(226,222,214)); fi(rr(-900,1180,3000,1400),MG); fi(pg((420,1180),(660,1180),(900,1920),(180,1920)),SAN); fi(rr(530,440,12,130),INK); fi(rr(542,446,120,70),BUR); [fi(rr(542,458+i*20,120,9),CRE) for i in range(3)]; fi(rr(542,446,50,36),NAV)
@shot(at_('c1',None,-.09))
def s16(t,d,T):
    """poof: new job"""
    z=.55; a=t>z; 
    with cam(540,1060,1.05+.05*t/d): wh(T); guy('gra' if a else 'gen',540,1600,1.30,look=(0,0),grin=1 if a else .2,brow=.8 if a else 0,lid=.1,L=(-130,-210),R_=(170,-600) if a else (130,-210),sq=-.12*wob(t-z,4,6) if a else 0); a and dust(540,1500,(t-z)/.4,1.7); r=np.random.default_rng(3); a and [fi(rr(r.uniform(0,1080)+30*math.sin(T*6+i),300+(r.uniform(0,900)+(t-z)*900)%1300,20,30),(BUR,YEL,NAV,CRE)[i%4]) for i in range(34)]
    title('PRESIDENT',320,t-z,YEL,170)
@shot(at_('c2',None,-.09))
def s17(t,d,T):
    with cam(540,1040,1.06,-3,9,T): wh(T); fi(rr(-900,1380,3000,200),SAN); buggy(lerp(-60,330,t/d),1540,.78,T,grin=1,talk=max(.5,M('g',T)),lid=0,brow=1,h1=dict(grin=1,tongue=1),h2=dict(grin=1)); puffs(lerp(-180,380,t/d),1540,T,4,-1); lines(0,T,CRE,10,.7,12,600,5600)
# ================================================================= 1872
@shot(at_('d1',None,-.09))
def s18(t,d,T):
    """a man on a corner"""
    with cam(540,lerp(1300,1020,eo(t/.6)),lerp(1.4,1.04,eo(t/.6))): town(T,-1300,sky=((244,170,130),(255,230,190))); guy('wes',540,1720,1.5,look=(0,0),lid=.3,brow=-.2,L=(-60,-235),R_=(60,-235),bl=-20,br=20); star(700,880,20+14*abs(math.sin(T*6)),WHT,T)
    tag('1872',t-.08)
@shot(at_('d1','west',.22))
def s19(t,d,T):
    with cam(560,1000,1.12+.04*t/d):
        town(T,-1500,sky=((244,170,130),(255,230,190)),mon=False); buggy(210,1560,1.12,T,run=0,look=(.8,0),brow=1.2,lid=.02,sad=.3,L=(60,-230),R_=(120,-230)); guy('wes',880,1690,1.42,look=(-.9,.1),hx=-.45,lid=.3,brow=-.5,talk=.3*abs(math.sin(T*13)),L=(-170,-420-20*math.sin(T*12)),R_=(120,-215))
@shot(at_('d2',None,-.09))
def s20(t,d,T):
    """hand on heart. horses know better"""
    z=at_('d2','never',-.05)-T+t
    burst(540,900,SKC,(176,228,234),14,T*.1)
    with cam(540,960,1+.06*t/d): cu('gra',540,880,2.2,look=(0,-.4),hy=-.1,lid=.18,brow=1.5,sad=.3*(t<z),talk=M('g',T),L=(-150,-210),R_=(30,-262),tilt=-4)
@shot(at_('d3',None,-.09))
def s21(t,d,T):
    """sun, moon, sun"""
    a=-180*eo(t/(d*.7)); z=t>d*.35; c=mix(SKC,(36,40,90),math.sin(math.pi*min(1,t/(d*.7)))); flat(c); pk.c.save(); pk.c.translate(540,1350); pk.c.rotate(a*2); ci(0,-760,130,YEL); ci(0,760,110,CRE); ci(40,740,96,mix(c,CRE,.1)); pk.c.restore(); fi(rr(-900,1250,3000,1400),mix(DG,c,.2)); [house_(x,1290,200,h,mix(q,c,.35),T,i) for i,(x,h,q) in enumerate(((-20,300,(214,110,84)),(210,400,(240,196,120)),(660,360,(150,186,160)),(880,300,(196,138,150))))]
    title('1 DAY',820,t-.35,YEL,300)
def race(t,d,T,z=1.):
    with cam(540,1060,z,-2,9,T):
        road(T,1900,sky=((244,170,130),(255,230,190)))
        for i,(w,x,y,s_) in enumerate((('f2',420,1290,.50),('f1',190,1400,.60))): buggy(x+50*math.sin(T*3+i*2),y,s_,T+i*.3,w,K=(H3,H2) if i else (H2,H3),grin=1,talk=.5,lid=0,brow=1)
        puffs(20,1420,T,5,-1); buggy(lerp(120,200,t/d),1610,.82,T,grin=1,talk=max(.5,M('g',T)),lid=0,brow=1,h1=dict(grin=1,tongue=1),h2=dict(grin=1)); puffs(150,1590,T,4,-1); lines(0,T,CRE,12,.7,12,600,5600)
@shot(at_('d4',None,-.09))
def s22(t,d,T): race(t,d,T,1.05)
@shot(at_('d5',None,-.10))
def s23(t,d,T):
    """one calm hand"""
    u=over(t-.04); flat(BUR); burst(540,1000,BUR,(184,56,80),16,T*.1)
    with cam(540,980,1.02+.05*t/d): hand_(540,lerp(1900,1010,min(1,u)) if t<.5 else 1010,1.25,-4)
@shot(at_('d5','up',-.04))
def s24(t,d,T):
    """the horses read it"""
    burst(540,900,SKC,(176,228,234),14,T*.3)
    with cam(540,980,1.05,0,12,T): hhead(300,820,2.0,H2,look=(.8,0),lid=0,pup=7,ew=46,brow=1.2,talk=.9,T=T,rot=-8); hhead(330,1420,2.1,H1,look=(.8,0),lid=0,pup=7,ew=46,brow=1.2,talk=1,T=T,rot=-4)
@shot(at_('d5','takes',-.10))
def s25(t,d,T):
    """still stopping"""
    u=t/d; v=1-(1-u)**2; x0=-2100*v
    with cam(540,1040,1.06,1,9*(1-u),T):
        town(T,x0,sky=((244,170,130),(255,230,190))); X=560+x0*.0; 
        wx=lerp(1050,-520,io(u*1.15)); guy('wes',wx,1440,.95,look=(.9 if wx<420 else -.9,0),hx=.4 if wx<420 else -.4,lid=.3,brow=-.2,L=(-160,-600),R_=(120,-210),bl=40)
        buggy(170,1580,.80,T,run=0,bump=0,look=(-.3,0),lid=0,pup=8,brow=1.5,talk=.5*(1-u)+.1,sad=.3,rot=0,L=(-150,-330),R_=(80,-330),h1=dict(skid=1.,look=(-.5,0),lid=0,pup=8,brow=1,talk=.7*(1-u)),h2=dict(skid=1.,look=(-.5,0),lid=0,pup=8,talk=.7*(1-u))); [ci(980-i*120+30*math.sin(T*13+i),1585-(i%2)*30,(64+10*(i%3))*(1-.7*u),CRE,.95) for i in range(9)]
# ================================================================= the arrest
@shot(at_('d6',None,-.10))
def s26(t,d,T):
    burst(540,900,APR,(255,188,130),14,T*.05)
    with cam(540,960,1+.06*t/d): cu('wes',540,900,2.3,look=(0,-.02),lid=.34,brow=-.5,talk=M('w',T),L=(-130,-210),R_=(130,-210))
@shot(at_('d7',None,-.13))
def s27(t,d,T):
    """POSTER: innocence"""
    flat(YEL); fi(pg((-300,1350),(1400,1050),(1400,2300),(-300,2300)),APR2); CAST['grp']={**CAST['gra'],'nb':1}
    with cam(540,960,1+.05*over(t)+.03*t/d): cu('grp',540,1060,2.75,look=(0,-.12),lid=0,brow=1.5,ew=38,pup=12,talk=M('g',T)*.9,L=(-165,-300),R_=(165,-300),tilt=-3)
    title('DID I?',330,t+.07,CRE,270,w=900)
@shot(at_('d8',None,-.09))
def s28(t,d,T):
    """very proud horses"""
    burst(540,900,MG,(88,166,120),14,T*.2)
    with cam(540,980,1.03+.06*t/d): hhead(300,860,1.9,H2,look=(0,-.1),lid=.45,brow=-.4,grin=.9,T=T,rot=-14); hhead(330,1440,2.0,H1,look=(0,-.1),lid=.45,brow=-.4,grin=.9,T=T+1,rot=-12); [star(a,b,40*abs(math.sin(T*5+i)),WHT,T) for i,(a,b) in enumerate(((200,520),(880,620),(900,1180),(140,1180)))]
@shot(at_('d8','there',-.07))
def s29(t,d,T):
    with cam(540,1000,1.08+.05*t/d): town(T,-2700,sky=((244,170,130),(255,230,190)),mon=False); cu('gra',330,830,1.75,look=(.6,0),hx=.2,lid=.1,brow=1.1,grin=.6,talk=M('g',T),L=(-130,-230),R_=(230,-330),br=10); hhead(700,1180,1.35,H1,look=(-.3,0),lid=.35,grin=.8,T=T,rot=-6+4*math.sin(T*8)); fi(cv((640,1180),(560,1900,1),(960,1900,1),(770,1230)),H1['c'])
@shot(at_('d9',None,-.11))
def s30(t,d,T):
    flat(APR); burst(540,900,APR,(255,184,122),14,0); 
    with cam(540,960,1+.07*t/d): cu('wes',540,900,2.25,look=(0,0),lid=.3,brow=-.6,talk=M('w',T),L=(-130,-210),R_=(130,-210))
@shot(at_('d9','you',-.08))
def s30b(t,d,T):
    """two wrists, held out politely"""
    with cam(560,1000,1.14+.06*t/d): town(T,-2700,sky=((244,170,130),(255,230,190)),mon=False); buggy(210,1580,1.15,T,run=0,look=(.8,0),hx=.3,brow=1.4,lid=0,L=(150,-330),R_=(225,-330)); guy('wes',885,1690,1.42,look=(-.9,.1),hx=-.45,lid=.3,brow=-.5,talk=M('w',T),L=(-130,-215),R_=(120,-215))
@shot(at_('d9','arrest',.30))
def s31(t,d,T):
    """a horse faints a little"""
    flat(SKC)
    with cam(540,980,1.08): hhead(300,860,1.9,H2,look=(.3,0),lid=0,pup=6,brow=1.2,talk=.9,T=T); hhead(330,1440,2.0,H1,look=(.3,0),lid=0,pup=6,brow=1.2,talk=.9,T=T)
@shot(at_('e1',None,-.12))
def s32(t,d,T):
    """he pats the seat"""
    b=abs(math.sin(t*15))*(t>.35)
    with cam(470,1000,1.20+.04*t/d): town(T,-2700,sky=((244,170,130),(255,230,190)),mon=False); buggy(360,1690,1.5,T,run=0,look=(.7,0),hx=.3,lid=.15,brow=.9,grin=.7,talk=M('g',T),L=(-120,-230),R_=(190,-240-30*b),h1=dict(look=(-.4,0)))
def pair(x,y,s,T,run=.5,**k): buggy(x,y,s,T,run=run,pas=dict(who='wes',look=(.9,0),hx=.3,lid=.3,brow=-.3,L=(-40,-240),R_=(50,-240),bl=-20,br=20,talk=M('w',T)),bump=.5,**k)
@shot(at_('e2',None,-.09))
def s33(t,d,T):
    """the prisoner drives"""
    with cam(540,1040,1.05): road(T,420,sky=((244,170,130),(255,230,190))); pair(lerp(170,330,t/d),1520,.80,T,.45,look=(.6,0),grin=.6,lid=.15,h1=dict(lid=.3),h2=dict(lid=.3)); [guy(w,(300+i*560-T*420)%1800-360,1330,.62,look=(.2,.6),lid=0,brow=1.5,talk=.7,pup=7) for i,w in enumerate(('f2','his'))] if 0 else None
@shot(at_('e2','police',-.12))
def s34(t,d,T):
    """he cannot help it"""
    with cam(540,1040,1.10,0,2+6*t/d,T): road(T,lerp(600,900,t/d),sky=((244,170,130),(255,230,190)),mon=False); pair(330,1580,1.05,T,.8+.5*t/d,look=(.9,0),grin=1,lid=.0,brow=.9,h1=dict(grin=1),h2=dict(grin=1))
@shot(at_('e3',None,-.10))
def s35(t,d,T):
    burst(540,900,APR,(255,188,130),14,0); z=.5
    with cam(540,980,1.02+.03*t/d): cu('wes',760,900,1.95,look=(-.9,0),hx=-.3,lid=.4,brow=-.5,talk=M('w',T),L=(-120,-210),R_=(120,-210)); cu('gra',270,1010,1.75,look=(.2 if t<z else 0,.1),hx=.1,lid=.2,brow=.9,sad=.6*(t>.35),grin=.7*(t<.35),L=(-110,-240),R_=(110,-240))
# ================================================================= twenty dollars
@shot(at_('f1',None,-.09))
def s36(t,d,T):
    """his friends are not calm"""
    z=at_('f1','20',-.06)-T+t; u=over(t-z) if t>z else 0
    with cam(540,1010,1.06+.03*t/d,0,2,T):
        station(T); guy('f1',170,1640,1.25,rot=4*math.sin(T*13),look=(.6,0),hx=.3,lid=0,brow=-1.3,talk=.5+.4*math.sin(T*17),L=(-140,-560+40*math.sin(T*18)),R_=(150,-540-40*math.sin(T*18))); guy('f2',930,1640,1.2,rot=4*math.sin(T*11),look=(-.6,0),hx=-.3,lid=0,brow=-1.3,talk=.5+.4*math.cos(T*19),L=(-140,-560),R_=(150,-540+40*math.sin(T*16))); guy('gra',540,1560,1.35,look=(0,0),lid=.25,grin=.7,brow=.5,L=(-60,-230),R_=(60,-230),legs=False); desk(1330)
        if u>0: 
            with at(540,1290,1.1*u,-5): fi(rr(-190,-92,380,184,12),(214,232,200)); fi(rr(-176,-78,352,156,8),MG); tx('$20',0,44,130,CRE,'bowl')
@shot(at_('f1','next',-.09))
def s37(t,d,T):
    """court opens"""
    with cam(540,960,1.04+.06*t/d):
        courtr(T); guy('jud',540,1290,1.5,look=(-.2,.6),hy=.2,lid=.3,brow=.2,talk=0,L=(-60,-300),R_=(60,-300),legs=False,hold=lambda:(fi(rr(-120,-370,240,160,6),CRE),[fi(rr(-100,-350+i*30,200,9),GRY) for i in range(4)])); desk(1290,BRN)
def courtr(T=0.,by=0.):
    flat((126,86,74)); [fi(rr(-900+i*170,-900,150,2300),(138,96,82)) for i in range(18)]; fi(rr(560,340,420,520,12),CRE); k=pk.c; k.save(); k.clipRect(R(584,364,372,472)); grad(SKC,PEA,300,800); fi(rr(500,760,600,200),SAN); by and buggy(by,840,.42,T,grin=1,talk=.8,lid=0,h1=dict(grin=1,tongue=1),h2=dict(grin=1)); k.restore(); fi(rr(762,364,16,472),CRE); fi(rr(584,590,372,14),CRE); fi(rr(-900,1000,3000,20),BRN2)
@shot(at_('f2',None,-.09))
def s38(t,d,T):
    burst(540,900,(190,112,86),(202,126,98),14,T*.1)
    with cam(540,960,1+.08*over(t)): cu('jud',540,880,2.1,look=(0,0),lid=.1,brow=.6,talk=max(.1,M('j',T)),L=(-250,-330),R_=(130,-220))
@shot(e_('f2',.03))
def s39(t,d,T):
    """an empty chair. and, outside, somebody having a wonderful day"""
    with cam(540,1040,1.06+.02*t/d):
        courtr(T,lerp(260,1500,seg(t,.34,.92))); fi(rr(190,900,300,420,24),BUR); fi(rr(214,924,252,300,18),BUR2); fi(rr(170,1290,340,60,12),BUR); [fi(rr(a,1340,30,240,6),BRN2) for a in(190,460)]; fi(rr(-900,1560,3000,900),BRN2); ci(330+70*math.sin(T*3),1120+40*math.sin(T*5),9,INK); [fi(el(330+70*math.sin(T*3)+q*12,1112+40*math.sin(T*5),12,5),CRE,.8) for q in(-1,1)]
@shot(at_('f3',None,-.10))
def s40(t,d,T):
    burst(540,900,(190,112,86),(202,126,98),14,-T*.1); z=eo((t-.28)/.15)
    with cam(540,960,1.06+.06*t/d): cu('jud',540,880,2.2,look=(lerp(-.9,.9,z),0),hx=lerp(-.4,.4,z),lid=.05,brow=1.2,talk=M('j',T),L=(-130,-220),R_=(130,-220))
# ================================================================= the problem
@shot(at_('g1',None,-.09))
def s41(t,d,T):
    """an old man and a reporter"""
    CAST['wso']={**CAST['wes'],'mo':(226,222,226),'brow':(226,222,226),'top':sidehair((226,222,226)),'body':b_coat((90,96,120),CRE,BUR,1.02),'slv':(90,96,120),'pants':(70,74,96)}
    with cam(540,1020,1.10+.05*t/d):
        flat((214,164,120)); [fi(rr(-900+i*120,-900,60,2400),(222,174,130)) for i in range(26)]; fi(rr(130,420,300,360,10),WOD3); fi(rr(152,442,256,316,6),SG); star(280,600,80,YEL); fi(el(540,1640,760,120),BUR); guy('wso',380,1640,1.35,look=(.6,0),hx=.25,lid=.25,brow=.3,talk=.35+.35*math.sin(T*15),L=(-130,-215),R_=(170,-330-40*math.sin(T*6))); guy('f2',850,1660,1.15,look=(-.3,.7),hx=-.2,lid=.1,brow=.8,L=(-50,-260),R_=(70,-250+14*math.sin(T*26)),hold=lambda:(fi(rr(-90,-300,120,90,6),CRE),fi(pg((70,-250+14*math.sin(T*26)),(10,-240),(64,-280)),YEL)))
    tag('1908',t-.08)
@shot(at_('g1','but',-.08))
def s42(t,d,T):
    burst(540,900,(60,140,140),(72,156,154),14,T*.1)
    with cam(540,960,1+.08*t/d): cu('his',540,900,2.25,look=(0,0),lid=.16,brow=.9,sad=.3,L=(-110,-210),R_=(190,-440)); 
@shot(at_('g2',None,-.09))
def s43(t,d,T):
    """she has looked"""
    with cam(540,1040,1.05,0,2,T):
        archive(T,-t*120); guy('his',540,1560,1.45,look=(.5*math.sin(T*16),.5),hx=.3*math.sin(T*8),lid=0,brow=1.2,sad=.4,L=(-170,-430+60*math.sin(T*15)),R_=(170,-430-60*math.sin(T*15))); r=np.random.default_rng(4); [file_(r.uniform(0,1080),1620+r.uniform(-60,260),.8,r.uniform(-40,40),((244,206,130),APR,SG)[i%3]) for i in range(13)]; [file_(540+math.cos(i*1.3)*(260+500*((t*1.1+i*.2)%1)),1000-700*((t*1.1+i*.2)%1)+900*((t*1.1+i*.2)%1)**2,.55,T*300+i*60,((244,206,130),APR,SG)[i%3]) for i in range(5)]
@shot(at_('g2','arrest',-.10))
def s44(t,d,T):
    """a drawer. a moth"""
    flat((120,164,150)); 
    with cam(540,980,1.02+.05*t/d): fi(rr(90,500,900,900,20),DG2); fi(rr(130,540,820,820,10),INK); fi(rr(60,1240,960,300,16),MG); fi(rr(360,1310,360,90,10),CRE); tx('GRANT',540,1380,76,DG,'bowl',mw=300); fi(rr(470,1440,140,34,16),YEL); mx,my=540+150*math.sin(T*3.4),900-200*t/d+50*math.sin(T*6); w=abs(math.sin(T*24)); [fi(el(mx+q*44*w,my,48*w+5,56),(222,200,180)) for q in(-1,1)]; fi(el(mx,my,12,48),BRN2)
# ================================================================= the fifty
def face(T,**k): cu('grb',0,10,1.35,arms=False,legs=False,**k)
CAST['grb']={**CAST['gra'],'nb':1}
@shot(at_('h1',None,-.09))
def s45(t,d,T):
    u=eo(t/.5); flat(DG); burst(540,900,DG,(32,88,74),16,T*.3)
    with cam(540,960,1.): bill(540,900,lerp(.1,1.0,u),lerp(-540,-4,u),lambda:face(T,look=(0,0),lid=.3,brow=-.2)); [star(a,b,44*abs(math.sin(T*4+i)),YEL,T) for i,(a,b) in enumerate(((180,520),(900,560),(150,1270),(930,1240)))]
@shot(at_('h2',None,-.09))
def s46(t,d,T):
    z=at_('h2','hide',-.1)-T+t
    with cam(540,980,1.04+.06*t/d): 
        archive(T,80); cu('his',350,830,1.75,look=(.6,.3),hx=.3,lid=lerp(.1,.35,eo((t-z)/.2)) if t>z else .1,brow=.6 if t<z else -.7,talk=M('f',T),L=(-130,-215),R_=(190,-230)); bill(740,1330,.62,-8,lambda:face(T,look=(-.5,-.4) if t<z else (.7,0),lid=.1,brow=.3 if t<z else 1.2,pup=9)); ci(560,1400,46,CAST['his']['skin']); [fi(rr(540,1370+i*34,76,28,14),CAST['his']['skin']) for i in range(3)]
@shot(at_('h3',None,-.13))
def s47(t,d,T):
    """the report is under the hat"""
    e=K['h3'][1]-K['h3'][0]+.13; p=eo((t-e-.22)/.18) if t>e+.22 else 0; q=eo((t-e-.85)/.10) if t>e+.85 else 0; h=p*(1-q)
    flat(DG); burst(540,960,DG,(32,88,74),14,0)
    with cam(540,960,1+.05*over(t)):
        k=pk.c; fi(rr(-800,120,2680,1500,40),(214,232,200)); fi(rr(-760,170,2600,1400,30),MG); fi(rr(-720,210,2520,1320,20),(226,240,212)); [tx('50',a,b,230,DG,'bowl') for a,b in((60,440),(1020,440))]; fi(el(540,920,508,600),DG); k.save(); k.clipPath(el(540,920,484,574),True); fi(rr(-300,0,2000,2000),SG2)
        if h>0.01:
            with at(610,790-400*h,1,8): fi(rr(-170,0,340,420,6),CRE); tx('ARREST',0,86,76,BUR,'bowl',mw=290); tx('REPORT',0,166,76,BUR,'bowl',mw=290)
        cu('grb',540,1120,2.1,look=(0,-.12) if t<e+.25 else ((.5,-.9) if q<.5 else (0,0)),lid=0 if t<e+.95 else .3,brow=1.5 if t<e+.95 else .6,talk=M('g',T),grin=.9*(t>e+.95),L=(-190,-300),R_=(190,-300) if q==0 else (70,-640),br=60,legs=False); k.restore()
NOCAP=('d7',)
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
        x=x.replace('Eighteen sixty-six','1866').replace('Eighteen seventy-two','1872').replace('twenty dollars','$20').replace('thirty-six','36').replace('fifty-dollar','$50'); A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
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
CAP=caps(); CC=dict(n=WHT,g=(255,226,120),w=(160,214,255),c=(208,222,244),j=(255,190,160),f=(255,190,186))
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
