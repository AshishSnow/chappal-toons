"""Roy Riegels. every shot = function of local time t and length d."""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/riegels'); from kit import *; import kit
V='/home/claude/ink/riegels/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92)
END=K['i3'][1]+1.2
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
def title(s,y,t,col=GOLD,z0=230,edge=INK,rot=-4,x=540,w=960):
    if t<=0: return
    z=min(z0,fit(s,w,'bowl')); m=tw(s,z,'bowl'); k=pk.c
    with at(x,y+z*.35,over(t),rot): f=F('bowl',z); k.drawString(s,-m/2+9,13,f,ST(edge,z*.17)); k.drawString(s,-m/2,0,f,ST(edge,z*.17)); k.drawString(s,-m/2,0,f,P(col))
def puffs(x,y,T,n=4,d=1): [ci(x+d*(40+i*78),y-10-i*12-16*math.sin(T*20+i),46*(1-i*.2),CRE,.9) for i in range(n)]
def roy_run(x,y,s,T,hz=2.9,**k):
    def b(): ball(-64,-268,.92,-58)
    a=dict(run=T*hz,rot=-9,look=(-.7,-.1),hx=-.75,grin=1,brow=1,L=(-96,-236),R_=(150+40*math.sin(T*hz*6.28),-300-60*math.cos(T*hz*6.28)),hold=b); a.update(k); guy('roy',x,y,s,**a)
def ben_run(x,y,s,T,hz=3.1,**k):
    a=dict(run=T*hz+.4,rot=-15,look=(-1,.0),hx=-.8,talk=max(.45,M('b',T)),brow=1.1,L=(-250,-400+26*math.sin(T*30)),R_=(-150,-470+26*math.cos(T*27))); a.update(k); guy('ben',x,y,s,**a)
def sweat(x,y,T,n=5): [fi(el(x+40+((T*900+i*70)%330),y-120*math.sin((T*3+i*.21)%1*3.14)+i*9,10,15),(150,222,255)) for i in range(n)]
# ================================================================= hook
@shot(0)
def s1(t,d,T):
    u=t/d
    with cam(540,1000,1.02+.05*u,-1.5,4,T): stad(T,T*1700,1.); puffs(780-60*u,1500,T); roy_run(560-60*u,1500,1.42,T)
@shot(at_('a1','touchdown',-.14))
def s2(t,d,T):
    burst(540,800,GOLD,(255,210,92),18,T*.5); lines(180,T,CRE,12,.7,14,500)
    with cam(540,1085,1.13*(1+.10*over(t)),0,5,T): roy_run(560,2300,2.5,T,rot=-7,L=(-90,-250),hx=-.4,look=(-.4,0),talk=.5)
@shot(at_('a2',None,-.05))
def s3(t,d,T):
    u=t/d
    with cam(540,1000,1.0,1.5,5,T): stad(T,T*1800,1.,y=960); puffs(480,1430,T,3); roy_run(300+30*u,1450,.98,T); ben_run(1130-270*eo(u*1.2),1500,1.02,T); sweat(900,820,T)
@shot(at_('a2','tackle',-.16))
def s4(t,d,T):
    """a flying dive, and a miss"""
    u=t/d; f=eo(u)
    with cam(540,1040,1.06,0,6,T):
        stad(T,T*1500,1.); roy_run(430-70*u,1470-170*math.sin(math.pi*min(1,u*1.15)),1.02,T,hx=-.5)
        guy('ben',lerp(1250,820,f),lerp(1260,1560,u*u),1.05,rot=-78,look=(-.6,-.5),talk=1,brow=1.2,hx=-.3,L=(-160,-640),R_=(70,-700),step=1)
        u>.75 and [ci(360+i*70,1560-30*(i%2),44,(150,110,66),.9) for i in range(5)]
@shot(at_('a3',None,-.07))
def s5(t,d,T):
    burst(540,900,RED,(244,100,82),16,-T*.5)
    with cam(540,1085,1.13*(1+.14*over(t)),0,9*math.exp(-3*t),T): guy('ben',540,2270,2.35,look=(0,0),talk=max(.7,M('b',T)),brow=1.3,lid=0,L=(-300,-470),R_=(300,-470),pup=8,ew=42)
@shot(at_('a4',None,-.07))
def s6(t,d,T):
    burst(540,900,NAVY,(48,80,176),16,T*.5); lines(180,T,GOLD,12,.6,12,500)
    with cam(540,1085,1.13*(1+.12*over(t)),0,4,T): guy('roy',540,2250,2.4,look=(.3,0),talk=max(.5,M('r',T)),grin=1,brow=-.9,lid=.12,hx=-.3,tilt=-5,L=(-80,-250),R_=(190,-330),hold=lambda:ball(-20,-250,1.1,-30))
# ================================================================= rose bowl
@shot(at_('b1',None,-.09))
def s7(t,d,T):
    """the bowl from above, mountains, a blimp-free sky"""
    u=eo(t/1.1)
    with cam(540,1060-60*u,1.45-.42*u):
        grad(SKYT,PNK,100,800); [cloud(a+t*40,b,s,CRE,.9) for a,b,s in((120,420,1.0),(880,330,1.3),(560,560,.7))]; mounts(900,VIO,6,420); mounts(960,(150,126,188),9,260,90); fi(rr(-900,950,3000,1600),(120,186,110)); [tr(60+i*190,1010+(i%2)*30,.5) for i in range(7)]
        fi(el(540,1240,520,230),INK,.2); fi(el(540,1210,520,230),CRE); fi(el(540,1205,490,206),(66,44,84)); r=np.random.default_rng(3)
        for i in range(330): a=r.uniform(0,6.28); q=r.uniform(.70,.97); ci(540+490*q*math.cos(a),1205+206*q*math.sin(a),8,HATS[i%7])
        fi(el(540,1210,330,128),TURF); [pk.c.drawLine(300+i*60,1120+abs(i-4)*8,300+i*60,1300-abs(i-4)*8,ST(CRE,4)) for i in range(9)]
        [(fi(pg((x,1000-60),(x,930-60),(x+60,950-60+6*math.sin(T*9+i))),(GOLD,RED,NAVY)[i%3]),pk.c.drawLine(x,1010,x,868,ST(INK,5))) for i,x in enumerate((150,330,540,750,930))]
    tag('JAN 1, 1929',t-.12)
def tr(x,y,s):
    with at(x,y,s): fi(rr(-10,-230,20,230),BRN); [fi(cv((0,-230),(math.cos(a)*70,-230-math.sin(a)*70-20),(math.cos(a)*130,-215-math.sin(a)*60)),TUR2 if i%2 else (60,140,86)) for i,a in enumerate((.1,.8,1.57,2.3,3.0))]
@shot(at_('b1','the',-.06))
def s8(t,d,T):
    """face to face"""
    flat(NAVY); fi(pg((640,-200),(1300,-200),(1300,2200),(440,2200)),OLDG); w=1-eo(t/.16)
    with cam(540,960,1+.05*t/d,0,8*math.exp(-7*t),T):
        guy('ben',250-600*w,2010,1.95,look=(1,0),hx=.75,brow=-1,lid=.15); guy('tch',850+600*w,2010,1.85,look=(-1,0),hx=-.75,brow=-1,lid=.2)
    title('CAL',330,t-.10,GOLD,190,x=260,w=420); title('TECH',330,t-.20,CRE,190,x=800,w=440)
@shot(at_('b2',None,-.06))
def s9(t,d,T):
    """center: he hands the ball back and everybody runs over him"""
    h=.42*d; f=seg(t,h-.12,h+.02)
    with cam(540,1060,1.10,0,10*math.exp(-5*max(0,t-h))*(t>h),T):
        stad(T,0,.3); [guy(('cb1','cb2')[i],x,1330,.72,lid=.3,look=(0,.4)) for i,x in enumerate((170,910))]
        if t<h: guy('roy',540,1560-60*0,1.35,look=(.0,.15),sq=.26,brow=.3,grin=.3,L=(-60,-110),R_=(60,-110),hold=lambda:ball(0,-72,1.,0))
        else: guy('roy',540,1540,1.35,sq=.72,look=(math.sin(t*20),math.cos(t*20)),brow=1,sad=1,L=(-260,-160),R_=(260,-160),mud=1)
        for i in range(3):
            x=1500-2300*seg(t,h-.16+i*.10,h+.42+i*.10); -700<x<1400 and guy('tch' if i%2==0 else 'tc2',x,1500-90*math.sin(math.pi*seg(x,1000,80)) if 0 else 1440-130*math.exp(-((x-540)/220)**2),1.15,run=T*3+i*.3,rot=-12,brow=-1,hx=-.7,look=(-1,0),talk=.4)
    tag('CENTER',t-.05) if t<h else None
@shot(at_('b2','centers',-.06))
def s10(t,d,T):
    """somebody else gets carried off. Roy gets footprints"""
    with cam(540,1020,1.08):
        stad(T,0,1.); x=640+150*t/d; b=abs(math.sin(t*12))*30
        [guy(('cb1','cb2')[i],x+q*130,1420-b*(i%2),.85,talk=.8,grin=1,L=(-90,-560),R_=(90,-560),step=math.sin(t*12)) for i,q in enumerate((-1,1))]; guy('tie' if 0 else 'ben',x,1090-b,.95,talk=1,grin=1,brow=1,L=(-200,-640),R_=(200,-640),sit=True)
        [fi(rr(140+i*110,660+((t*700+i*190)%560),22,34,4),(GOLD,RED,CRE)[i%3]) for i in range(9)]
        with at(290,1530,1,0): guy('roy',0,0,1.02,rot=-90 if 0 else 0,sq=.22,lid=.5,look=(.8,-.5),hx=.5,sad=.8,mud=1,brow=.6,L=(-150,-70),R_=(150,-70))
@shot(at_('b2',"thats",-.06))
def s11(t,d,T):
    """the club"""
    flat((84,58,104)); [fi(rr(-100+i*120,-10,60,2000),(94,66,114)) for i in range(12)]; fi(rr(-900,1440,3000,1200),(58,40,76)); z=at_('b2','not',-.05)-T+t
    with cam(540,1020,1.04+.10*over(t-z)*(t>z),0,12*math.exp(-9*max(0,t-z))*(t>z),T):
        door(655,1450,1.12,1-eo((t-z+.10)/.12) if t>z-.10 else 1,inside=lambda:(fi(el(0,-420,150,150),(255,240,190)),[star(a,b,40,GOLD) for a,b in((-140,-720),(140,-760),(0,-840))],guy('ben',30,0,.9,grin=1,brow=-.3,lid=.3)))
        guy('roy',225,1540,1.15,hx=.6,look=(1,-.3),grin=.5 if t<z else 0,sad=0 if t<z else 1,brow=1,sq=0 if t<z else .2*wob(t-z,4,7),L=(-130,-250),R_=(230,-430) if t<z else (130,-230),mud=1)
@shot(at_('b3',None,-.10))
def s12(t,d,T):
    grad(VIO,PNK,200,1500); [star(160+i*190,420+(i*137%300),22+6*math.sin(T*6+i),CRE,T) for i in range(5)]
    with cam(540,1085,1.13*(1+.06*t/d)): guy('roy',540,2330,2.45,look=(.3,-.8),hy=-.5,tilt=7,grin=.35,brow=1,talk=M('r',T)*.6,lid=.1,mud=1)
# ================================================================= the fumble
@shot(at_('c1',None,-.10))
def s13(t,d,T):
    """tackled, the ball pops out"""
    h=at_('c1','fumbles',-.08)-T+t; a=t>h
    with cam(540,1020,1.08,0,14*math.exp(-7*max(0,t-h))*a,T):
        stad(T,-T*900*(not a),.5+.5*a)
        if not a: guy('tc2',380+230*t/max(h,.1),1480,1.1,run=T*3,d=1,rot=10,hx=.7,look=(.9,0),grin=1,brow=.5,R_=(70,-280),hold=lambda:ball(50,-270,.9,50))
        else: guy('tc2',610,1480,1.1,rot=-34*eo((t-h)/.2),look=(.6,-.8),talk=1,brow=1.2,L=(-220,-600),R_=(190,-640),step=1)
        x=1200-460*seg(t,h-.3,h)+0; guy('ben',x,1510,1.1,rot=-24,look=(-1,0),hx=-.7,brow=-1,talk=.5,L=(-190,-330),R_=(-150,-250),run=T*3)
        if a: u=t-h; ball(640-420*u,1160-1150*u+1500*u*u,1.35,u*900); hit(620,1180,u/.25,1.2,GOLD)
@shot(at_('c1','right',-.12))
def s14(t,d,T):
    """a falling ball meets two hands"""
    burst(540,760,SKYT,(150,214,240),16,T*.2); c_=.5*d; u=seg(t,0,c_)
    with cam(540,980,1.0,0,12*math.exp(-8*max(0,t-c_))*(t>c_),T):
        guy('roy',540,2130,1.9,look=(0,lerp(-1,.7,u)) ,hy=lerp(-.6,.4,u),brow=1.2,lid=0,talk=.5,pup=9,L=(-90,-300),R_=(90,-300),sq=.12*wob(t-c_,5,7) if t>c_ else 0,hold=lambda:t>c_ and ball(0,-318,1.0,12))
        t<=c_ and ball(540,lerp(120,1480,u*u),1.8,u*500)
        t>c_ and hit(540,1510,(t-c_)/.25,1.4,GOLD)
@shot(at_('c3',None,-.10))
def s15(t,d,T):
    burst(540,1000,GOLD,(255,224,130),20,T*1.2)
    with cam(540,1020,1+.10*over(t),0,3,T): guy('roy',540,2230,2.0,look=(0,0),lid=0,talk=max(.5,M('r',T)),grin=1,brow=1.3,ew=42,pup=15,L=(-165,-800),R_=(165,-800),hold=lambda:ball(0,-815,1.95,8*math.sin(t*20)),bl=-70,br=70)
@shot(at_('c4',None,-.08))
def s16(t,d,T):
    """runs the RIGHT way for one second"""
    h=at_('c4','hits',-.02)-T+t; a=t>h
    with cam(540,1020,1.06,0,18*math.exp(-7*max(0,t-h))*a,T):
        stad(T,-T*1500*(not a),.8); sign(840,830,.62,'GOAL',True,0,GOLD)
        x=360+130*seg(t,0,h)
        if not a: guy('roy',x,1490,1.1,run=T*3,d=1,rot=9,hx=.75,look=(1,0),grin=1,brow=1,R_=(80,-250),hold=lambda:ball(50,-262,.9,58))
        else: guy('roy',x-90*eo((t-h)/.2),1470,1.1,rot=-22*eo((t-h)/.1),look=(.3,-1),hx=-.3,talk=1,sq=-.1,brow=1.3,L=(-60,-260),R_=(200,-560),hold=lambda:ball(-20,-262,.9,20),step=1)
        guy('tch',lerp(1420,770,ei(seg(t,h-.34,h))),1510,1.2,rot=-26,look=(-1,0),hx=-.8,brow=-1.1,talk=.6,L=(-220,-330),R_=(-170,-240),run=T*3)
        a and hit(600,1130,(t-h)/.25,1.5,CRE)
@shot(at_('c4','spins',-.12))
def s17(t,d,T):
    """spin: the whole world turns"""
    k=pk.c; a=t*1500; flat(TURF); k.save(); k.translate(540,980); k.rotate(-a*.35); [fi(pg((0,0),(2400*math.cos(u),2400*math.sin(u)),(2400*math.cos(u+.3),2400*math.sin(u+.3))),TUR2) for u in[i*.628 for i in range(10)]]; k.restore()
    w=math.cos(math.radians(a)); 
    with at(540,1420,1,0): k.scale(max(.16,abs(w)),1); guy('roy',0,0,1.35,look=(math.cos(T*40),math.sin(T*40)),talk=.7,brow=1,hx=.0,L=(-240,-330),R_=(240,-330),fl=1,hold=lambda:ball(0,-262,.95,0))
    [star(540+330*math.cos(T*9+i*1.25),640+80*math.sin(T*9+i*1.25),42,GOLD if i%2 else CRE,T*6) for i in range(5)]
@shot(at_('c5',None,-.05))
def s18(t,d,T):
    """wind up, and gone. to the left"""
    w=.26; 
    with cam(540,1020,1.06,0,8*(t>w),T):
        stad(T,0 if t<w else (t-w)*2200,.6); sign(880,830,.62,'GOAL',True,0,GOLD)
        if t<w: u=eo(t/w); guy('roy',560+70*u,1490,1.15,rot=12*u,sq=.16*u,hx=-.7,look=(-1,0),brow=-.8,lid=.15,grin=1,L=(-70,-250),R_=(190,-470),hold=lambda:ball(-40,-262,.95,-40),step=.6)
        else: x=620-400*((t-w)/max(.1,d-w))**2; roy_run(x,1490,1.15,T,rot=-18,hz=4); puffs(x+170,1480,T,5); dust(640,1500,(t-w)/.5,1.3)
def fieldmap(t,T,u,lab=True,who='roy'):
    flat((66,132,78)); k=pk.c; k.save(); k.translate(540,960); k.rotate(-3); k.scale(.94,1.25)
    fi(rr(-500+10,-330+16,1000,660,20),INK,.3); fi(rr(-500,-330,1000,660,20),TURF); fi(rr(-500,-330,170,660,20),RED); fi(rr(330,-330,170,660,20),(40,150,110)); [fi(rr(-330+i*66-3,-330,6,660),CRE,.9) for i in range(11)]; [fi(rr(-330+i*132,-330,66,660),TUR2,.5) for i in range(5)]
    for q,tt,z in((-1,'OOPS',110),(1,'GOAL',110)):
        with at(q*415,0,1,-90*-q): tx(tt,0,z*.36,z*1.1,CRE,'bowl')
    k.restore()
    x0,x1=700,lerp(700,190,u); [fi(rr(x0-i*44-28,925,30,18,4),GOLD) for i in range(int((x0-x1)/44))]
    with at(x1,960-abs(math.sin(T*22))*18,.55): guy(who,0,120,1.,run=T*3,rot=-10,hx=-.7,look=(-1,0),grin=1,brow=1)
@shot(at_('c5','that',-.10))
def s19(t,d,T):
    with cam(540,960,1.05+.04*t/d,0): fieldmap(t,T,eo(t/.55)*.72)
    title('THAT WAY',390,t-.03,GOLD,210)
# ================================================================= everybody sees it
@shot(at_('d1',None,-.06))
def s20(t,d,T):
    u=over(t)
    with cam(540,1000,1.25-.15*t/d,0,7,T): flat((66,44,84)); crowd(T,120,2100,1.,0,5,2.1)
@shot(at_('d1','people',-.05))
def s21(t,d,T):
    """three fans up close"""
    flat((96,60,110)); crowd(T,-100,1200,.9,40,8,1.3,(86,54,102))
    with cam(540,1230,1.10*(1+.08*t/d),0,8,T):
        for i,(w,x,q) in enumerate((('tie',180,-1),('old',900,1),('mcn',540,0))): guy('old' if w=='mcn' else w,x,2250+(0 if i<2 else 60),1.75 if i<2 else 2.05,talk=1,brow=1.3,lid=0,look=(-.9,.1),hx=-.3,pup=8,L=(-330,-520+20*math.sin(T*24+i)) if i!=2 else (-120,-470),R_=(210,-720) if i!=2 else (120,-470),bl=-40) if i!=2 else fan(x,2290,1.95,T)
def fan(x,y,s,T):
    """a lady with a big hat and a pennant"""
    kit.CAST['fan']=dict(w=76,j=.7,skin=(255,206,172),body=b_coat((240,120,140),CRE,None,1.),slv=(240,120,140),pants=NAVY,sock=NAVY,top=lambda w,o,v:(fi(cv((-w-20,-60),(-w-22,-180),(0,-262),(w+22,-180),(w+20,-60),(w*.8,-170),(0,-200),(-w*.8,-170)),(96,52,40)),fi(el(0,-196,w*1.9,26),GOLD),fi(cv((-w*.9,-200),(-w*.7,-276),(w*.7,-276),(w*.9,-200)),GOLD),fi(rr(-w*.9,-226,w*1.8,26),RED)),W=96,ew=35,pup=8,nose=(16,18),mw=36,brow=(96,52,40))
    guy('fan',x,y,s,talk=1,brow=1.3,look=(-.8,.1),hx=-.2,L=(-130,-170),R_=(125,-170),props=lambda:None)
@shot(at_('d2',None,-.06))
def s22(t,d,T):
    with cam(540,1060,1.12,0,3,T):
        stad(T,T*1500,1.); roy_run(520,1520,1.5,T,hz=2.4,look=(0,-.1),hx=.05,rot=-5,talk=max(.35,M('r',T)),lid=.25,R_=(250+50*math.sin(t*22),-640),br=-60)
        [fi(rr(120+i*100,500+((t*600+i*170)%700),20,30,4),(GOLD,RED,CRE)[i%3]) for i in range(9)]
def mic(x,y,s=1.):
    with at(x,y,s): fi(rr(-12,0,24,900),INK); ci(0,-70,92,INK); ci(0,-70,74,GOLD); ci(0,-70,52,INK); [pk.c.drawLine(math.cos(a)*52,-70+math.sin(a)*52,math.cos(a)*78,-70+math.sin(a)*78,ST(INK,7)) for a in(.78,2.36,3.93,5.5)]
@shot(at_('d3',None,-.08))
def s23(t,d,T):
    """radio man"""
    flat((40,110,124)); [fi(rr(-40+i*170,-10,10,1950),(50,124,138)) for i in range(8)]
    with cam(540,1085,1.13*(1+.05*t/d),0,4,T):
        guy('mcn',540,2150,1.95,look=(-.5+.3*math.sin(t*16),0),hx=.5*math.sin(t*11),lid=0,talk=M('m',T),brow=1.2,L=(-150,-620),R_=(150,-620),bl=60,br=-60); fi(rr(-50,1560,1200,500),BRN); fi(rr(-50,1546,1200,30),mix(BRN,WHT,.2)); mic(840,1400,1.15)
    tag('NBC RADIO',t-.1)
@shot(at_('d3','am',-.07))
def s24(t,d,T):
    flat(RED); burst(540,900,RED,(244,96,80),14,-T)
    with cam(540,960,1+.10*over(t)+.1*t/d,3*math.sin(t*30),6,T): guy('mcn',540,2560,2.9,look=(.1*math.sin(T*60),0),lid=0,talk=max(.2,M('m',T)),brow=1.5,pup=6,ew=40,L=(-128,-615),R_=(128,-615),bl=-80,br=80)
def bench(T,c=(150,88,48)): fi(rr(-900,1380,3000,46,8),mix(c,WHT,.12)); [fi(rr(-60+i*330,1420,40,150),c) for i in range(5)]
def side(T,up=.8,dx=0): grad(SKYT,PNK,0,420); crowd(T,240,820,up,dx,4); fi(rr(-900,800,3000,70),NAVY); fi(rr(-900,860,3000,2000),TURF); fi(rr(-900,1180,3000,1800),TUR2)
@shot(at_('d4',None,-.07))
def s25(t,d,T):
    with cam(560,1040,1.06+.05*t/d,0,5,T):
        side(T,1.); bench(T)
        for i,x in enumerate((90,330,750,1000)): j=abs(math.sin(t*11+i*1.1))*150*eo(t/.15); guy('tch' if i%2 else 'tc2',x,1520-j,.98,talk=.9,grin=1,brow=1,look=(-1,0),hx=-.6,L=(-190,-620),R_=(170,-640),rot=6*math.sin(t*11+i))
        guy('ale',545,1560,1.02,lid=.45,sit=True,look=(0,0),brow=-.3,L=(-60,-190),R_=(60,-190),bl=-50,br=50)
@shot(at_('d5',None,-.10))
def s26(t,d,T):
    """coach. completely calm"""
    flat((214,186,132)); ground(1500,(196,166,112),0)
    with cam(540,1085,1.13*(1+.05*t/d)): guy('ale',540,2120,1.95,look=(0,0),lid=.48,talk=M('t',T)*.8,brow=-.3,L=(-70,-190),R_=(110,-470 if t<.5 else -190),bl=-60,br=60)
@shot(at_('d5','every',-.06))
def s27(t,d,T):
    """they sit down one by one. Roy runs past behind them"""
    with cam(540,1040,1.06):
        side(T,1.); x=1100-1500*t/d; roy_run(x,1130,.74,T); ben_run(x+440,1140,.74,T); bench(T)
        for i,x in enumerate((90,330,750,1000)): p=over(t-.15-i*.22) if t>.15+i*.22 else 0; guy('tch' if i%2 else 'tc2',x,1550-10*(1-p),.98,sit=p>.3,sq=.12*wob(t-.15-i*.22,5,8),grin=.6*p+.1,lid=.2*p,look=(lerp(.9,-.9,t/d),-.3),hx=lerp(.5,-.5,t/d),brow=.4,L=(-60,-180),R_=(60,-180),bl=-50,br=50)
        guy('ale',545,1560,1.02,lid=.45,sit=True,look=(lerp(.9,-.9,t/d),0),brow=-.3,talk=M('t',T)*.8,L=(-60,-190),R_=(60,-190),bl=-50,br=50)
@shot(at_('d5','is',-.04))
def s27b(t,d,T):
    """a player gets it. the coach almost smiles"""
    flat((214,186,132)); burst(540,900,(214,186,132),(226,200,150),14,T*.1); u=over(t-.12)
    with cam(540,1085,1.13*(1+.05*t/d)): guy('tch',925-60*u,2130,1.75,rot=-5*u,look=(-.5,-.2),hx=-.4,talk=.2+.5*u,grin=u,brow=1.2*u,lid=0,pup=8,ew=36,L=(-120,-200)); guy('ale',380,2130,1.9,look=(lerp(0,.8,u),0),lid=.45,talk=M('t',T)*.8,grin=.45*eo((t-.5)/.3),brow=-.2,L=(-60,-190),R_=(60,-190),bl=-50,br=50)
# ================================================================= the chase
@shot(at_('e1',None,-.07))
def s28(t,d,T):
    """Benny hits the gas"""
    w=.34; u=eo(t/w)
    with cam(540,1020,1.10,0,10*(t>w)*math.exp(-3*(t-w)),T):
        stad(T,0 if t<w else (t-w)*2600,1.)
        if t<w: guy('ben',600+110*u,1500,1.3,rot=14*u,sq=.16*u,hx=-.7,look=(-1,0),brow=-1.2,lid=.2,L=(-170,-430),R_=(190,-430),step=1)
        else: x=710-240*eo((t-w)/.5); ben_run(x,1500,1.3,T,hz=4.6,rot=-22,talk=.3,brow=-1,L=None,R_=None); puffs(x+190,1490,T,5); dust(760,1510,(t-w)/.5,1.4)
    tag('BENNY LOM',t-.1)
@shot(at_('e2',None,-.08))
def s29(t,d,T):
    u=t/d
    with cam(540,1000,1.06,-2,6,T): stad(T,T*2000,1.); roy_run(300,1470,1.0,T,look=(-.8,-.1)); ben_run(840-60*u,1500,1.15,T); sweat(880,760,T)
@shot(at_('e2','running',-.07))
def s30(t,d,T):
    """points the other way with both hands"""
    burst(540,860,RED,(244,100,82),16,-T*.6)
    with cam(540,960,1+.10*over(t),0,7,T): guy('ben',360,2090,2.15,look=(-.2,0),hx=-.2,talk=max(.4,M('b',T)),brow=1.3,lid=0,pup=8,ew=40,L=(-120,-220),R_=(250,-530),bl=-30,br=-10); p=18*math.sin(t*24); fi(pg((740+p,800),(860+p,800),(860+p,720),(1010+p,860),(860+p,1000),(860+p,920),(740+p,920)),GOLD)
@shot(at_('e3',None,-.08))
def s31(t,d,T):
    """a hand in the face"""
    f=over(t-.05); q=8*math.sin(T*40)
    with cam(540,980,1.12,0,7,T):
        stad(T,T*2000,1.); ben_run(760,1560,1.45,T,rot=8,look=(-.3,-.6),hx=.2,L=(-200,-300),R_=(190,-500),talk=.9,sq=.03)
        roy_run(330,1560,1.45,T,rot=-6,look=(.7,0),hx=.35,brow=-1,talk=M('r',T),R_=(lerp(150,255,f)+q*.4,-530),br=-20)
def poster(t,T,z=1.):
    """the picture of the film: a happy man and a screaming one"""
    flat((255,190,40)); fi(pg((300,-200),(1400,-200),(1400,2200),(820,2200)),RED)
    with cam(540,960,z):
        guy('ben',815,2010,1.95,rot=5,look=(-.9,.15),hx=-.5,talk=1,brow=1.4,lid=0,ew=44,pup=8,L=(-170,-300),R_=(120,-690),br=50,bl=50)
        guy('roy',350,2345,2.3,rot=-6,look=(.15,0),hx=.0,talk=.75,grin=1,brow=1.1,lid=0,ew=43,pup=16,L=(-90,-260),R_=(150,-300),hold=lambda:ball(20,-262,1.15,-24))
@shot(at_('e3','this',-.05))
def s32(t,d,T):
    burst(540,900,NAVY,(48,80,176),16,-T*.6); lines(180,T,GOLD,12,.6,12,500)
    with cam(540,1085,1.13*(1+.16*t/d),0,5,T): guy('roy',520,2240,2.35,rot=-4,look=(.3,0),hx=.2,talk=max(.4,M('r',T)),grin=1,brow=-.8,lid=.05,L=(-60,-260),R_=(90,-330),hold=lambda:ball(20,-262,1.15,-24))
def faceoff(t,d,T,n):
    """a shouting match, closer every time; n 1 and 3 are the poster"""
    if n==1: poster(t,T,1.+.03*over(t)+.008*math.sin(T*9)); title('MY',330,t+.2,CRE,230,x=250,w=400); title('TOUCHDOWN!',520,t+.2,GOLD,230,w=930); return
    b=n%2==0; z=1+.16*n; flat(RED if b else NAVY); burst(540,900,*((RED,(244,100,82)) if b else (NAVY,(48,80,176))),16,T*(1 if b else -1))
    with cam(540,940,1+.12*over(t),(-3,3,-5,5)[n],6,T):
        if b: guy('ben',540,860+545*2.05*z,2.05*z,look=(-.5,0),hx=-.35,talk=max(.5,M('b',T)),brow=1.3,lid=0,pup=8,ew=40,L=(-150,-300),R_=(260,-520))
        else: guy('roy',540,850+545*2.1*z,2.1*z,look=(.5,0),hx=.35,talk=max(.45,M('r',T)),grin=.8,brow=-1,lid=.1,L=(-60,-250),R_=(110,-260),hold=lambda:ball(20,-262,1.1,-20))
for _n,_k in enumerate(('e4','e5','e6','e7')):
    def _f(t,d,T,n=_n): faceoff(t,d,T,n)
    _f.__name__=f's33_{_n}'; SH.append((at_(_k,None,-.06),_f))
# ================================================================= the line
@shot(at_('f1',None,-.05))
def s34(t,d,T):
    """Benny gets a hand on the shirt: it stretches"""
    h=at_('f1','benny',-.22)-T+t; a=t>h; u=seg(t,h,h+.22)
    with cam(540,1020,1.10,0,12*math.exp(-5*max(0,t-h))*a,T):
        stad(T,T*2000 if not a else h*0,1.); 
        x=480-60*t/d; 
        if a: k=pk.c; fi(pg((x-90,1030),(x-60,1270),(650,1160),(650,1085)),NAVY); fi(pg((x-62,1225),(x-60,1255),(650,1158),(650,1142)),GOLD)
        roy_run(x,1500,1.25,T,hz=3.6,rot=-20 if a else -10,brow=1.2 if a else 1,talk=.8 if a else .3,grin=0 if a else 1)
        if not a: ben_run(960-60*t/h,1510,1.25,T)
        else: guy('ben',870,1530,1.25,rot=10,look=(-1,0),hx=-.6,brow=-1.2,lid=.25,grin=1,L=(-235,-300),R_=(-215,-275),step=-1); puffs(640,1510,T,3,-1)
@shot(at_('f1','gets',.12))
def s35(t,d,T):
    """a hard stop"""
    with cam(540,1020,1.12+.05*t/d,0,20*math.exp(-8*t),T):
        stad(T,0,.9); guy('ben',690,1530,1.3,rot=9*wob(t,4,6),look=(-.9,0),hx=-.5,talk=.5,brow=1.2,L=(-250,-300),R_=(-210,-390),sad=.3); guy('roy',360,1530,1.35,rot=-16*wob(t+.02,4,6),sq=.2*wob(t,5,8),look=(.7,0),hx=.3,brow=-.9,lid=.1,sad=.5,L=(-70,-250),R_=(150,-240),hold=lambda:ball(-20,-262,.95,-30)); [ci(160+i*110,1530-20*(i%2),54*(1-min(1,t*2.2)),CRE) for i in range(8)]
@shot(at_('f2',None,-.05))
def s36(t,d,T):
    """eyes first, then the head"""
    flat((255,212,120)); u=eo((t-.38)/.16); v=eo((t-.50)/.2)
    with cam(540,1085,1.13*(1+.05*t/d)): guy('roy',560,2260,2.35,look=(lerp(.5,-.8,u),lerp(0,-.7,u)),hx=lerp(.3,-.5,v),hy=-.5*v,grin=.9*(1-v),brow=.3+.8*v,lid=.05,L=(-60,-250),R_=(110,-260),hold=lambda:ball(20,-262,1.1,-20))
@shot(e_('f2',.06))
def s37(t,d,T):
    """silence. the wrong goal"""
    with cam(540,lerp(1000,960,eo(t/1.2)),1.0+.03*t):
        grad((150,206,226),PNK,0,500); mounts(470,VIO,4,260); crowd(0,470,960,0,0,2,.9,(86,66,100)); fi(rr(-900,930,3000,60),NAVY); fi(rr(-900,980,3000,2000),TURF); fi(pg((-900,980),(470,980),(250,2200),(-900,2200)),(206,64,56)); fi(pg((462,980),(484,980),(268,2200),(236,2200)),CRE)
        fi(rr(50,330,26,900,8),CRE); fi(rr(430,330,26,760,8),CRE); fi(pg((60,780),(445,740),(445,766),(60,808)),CRE); fi(rr(70,500,370,130,10),NAVY); tx('OOPS',255,596,110,GOLD,'bowl')
        guy('roy',620,1420,.92,look=(-.9,-.9),hx=-.5,hy=-.5,brow=1.1,sad=.2,L=(-70,-250),R_=(100,-240),hold=lambda:ball(10,-262,.95,-20)); guy('ben',900,1450,.92,look=(-.9,0),hx=-.5,lid=.5,brow=-.2,L=(-110,-190),R_=(110,-190))
@shot(at_('f3',None,-.22))
def s38(t,d,T):
    flat((70,104,190)); z=at_('f3',None,0)-T+t
    with cam(540,1085,1.13*(1.0+.08*t/d)): guy('roy',540,2380,2.55,look=(0,0),lid=0,pup=7,ew=43,brow=1.5,sad=1,talk=M('r',T)*.5,L=(-60,-250),R_=(60,-250),hold=lambda:ball(0,-262,1.1,0))
@shot(e_('f3',.02))
def s39(t,d,T):
    """and then Georgia Tech arrives"""
    with cam(540,1040,1.1,0,22*math.exp(-6*max(0,t-.10)),T):
        stad(T,0,1.); u=ei(seg(t,-.05,.10)); guy('roy',540,1540,1.3,sq=.6*u,look=(0,0),lid=0,brow=1.3,sad=1,pup=7); [guy(w,lerp(x0,x1,u),y,1.2,rot=r,brow=-1,grin=1,look=(-.5,0),hx=-.3,L=(-200,-200),R_=(200,-200)) for w,x0,x1,y,r in(('tch',1400,760,1290,-62),('tc2',-400,360,1260,58))]; dust(540,1560,(t-.08)/.5,2.)
# ================================================================= the price
@shot(at_('g1',None,-.07))
def s40(t,d,T):
    """the kick, the block, two points"""
    h=.5*d; a=t>h
    with cam(540,1030,1.08,0,14*math.exp(-7*max(0,t-h))*a,T):
        stad(T,0,.9); k_=seg(t,.05,.25); guy('ben',250,1510,1.15,rot=-10*k_,look=(.9,-.5),hx=.6,brow=.6 if not a else 1.3,talk=.8*a,L=(-190,-380),R_=(170,-430),step=1-k_*2)
        guy('tch',820,1490-170*math.sin(math.pi*seg(t,h-.3,h+.3)),1.25,look=(-.9,0),hx=-.5,brow=-.8,grin=1,L=(-170,-640),R_=(150,-650))
        u=seg(t,.2,h); p=(lerp(360,660,u),lerp(1420,800,u)) if not a else (660-900*(t-h),800-300*(t-h)+1700*(t-h)**2); ball(*p,1.25,t*900); a and hit(660,800,(t-h)/.25,1.5,GOLD)
@shot(at_('g1','two',-.06))
def s41(t,d,T):
    flat((66,44,84)); crowd(T,900,2100,.7,0,3,1.5)
    with cam(540,960,1+.04*t/d,0,8*math.exp(-8*t),T): board(540,690,1.12,2 if t>.12 else 0,0,-1)
def locker(T): flat((92,120,136)); [(fi(rr(-120+i*220,240,200,1180,8),(112,142,158)),[fi(rr(-70+i*220,300+j*34,100,12,4),(84,110,126)) for j in range(4)]) for i in range(7)]; fi(rr(-900,1420,3000,1000),(70,92,108)); fi(rr(60,1330,960,44,8),BRN); [fi(rr(x,1370,40,160),BRND) for x in(140,900)]
@shot(at_('g1','halftime',-.10))
def s42(t,d,T):
    """a lump under a blanket"""
    with cam(540,1040,1.12+.06*t/d):
        locker(T); j=6*math.sin(T*26); b=cv((230,1336),(260,1130),(380,960+j),(540,900-j),(700,960+j),(820,1130),(850,1336)); fi(b,(206,92,80)); k=pk.c; k.save(); k.clipPath(b,True); [fi(rr(100,1010+i*110,900,30),CRE) for i in range(4)]; k.restore(); fi(el(540,1120,120,96),INK); [(fi(el(540+q*48,1120,34,40),WHT),ci(540+q*48,1134,11,INK),fi(rr(540+q*48-40,1070,80,34),INK)) for q in(-1,1)]; [fi(el(470+q*140,1180+((T*200+q*50)%130),10,16),(150,222,255)) for q in(0,1)]
        [fi(rr(x,1470,90,40,18),INK) for x in(430,560)]; guy('ben',120,1590,.9,look=(.9,0),hx=.6,sad=.8,brow=1)
@shot(at_('g2',None,-.07))
def s43(t,d,T):
    flat((86,116,190))
    with cam(540,1085,1.13*(1+.05*t/d),0,2,T): guy('royh',350,2130,2.0,look=(.9,0),hx=.45,wet=1,sad=1,talk=M('r',T),brow=1.3,L=(-120,-200),R_=(310,-330)); guy('pri',880,2160,1.65,look=(-.8,0),hx=-.5,lid=.3,brow=.2)
@shot(at_('g2','ive',-.22,1))
def s44(t,d,T):
    """fountains"""
    flat((86,116,190)); [fi(cv((540+q*(70+i*60),900),(540+q*(190+i*120),620-i*40),(540+q*(330+i*150),900),(540+q*(360+i*160),2000,1),(540+q*(290+i*150),2000,1),(540+q*(250+i*130),900)),(150,214,250),.85) for q in(-1,1) for i in range(2)]
    with cam(540,1085,1.13*(1.04),0,5,T): guy('royh',540,2260,2.35,look=(0,-.6),hy=-.4,lid=.45,wet=1,sad=1,talk=max(.5,M('r',T)),brow=1.5,L=(-90,-420),R_=(90,-420))
CALI=[(-170,-420),(40,-420),(40,-180),(250,140),(262,250),(220,330),(70,330),(20,250),(-70,200),(-110,80),(-170,-40),(-210,-200)]
@shot(at_('g2','california',-.10))
def s45(t,d,T):
    """the whole state hears it"""
    burst(540,900,PNK,(255,222,206),16,T*.2); h=.42
    with cam(540,960,1+.05*t/d,0,12*(t>h)*math.exp(-6*max(0,t-h)),T):
        for q in((-1,1) if t>h else (0,)):
            k=pk.c; k.save(); k.translate(510+q*60*over(t-h),830); k.rotate(q*9*over(t-h)); k.scale(1.55,1.55)
            if q: k.clipPath(pg(*(((-600,-600),(20,-600),(-40,-200),(40,-40),(-60,120),(20,600),(-600,600)) if q<0 else ((20,-600),(600,-600),(600,600),(20,600),(-60,120),(40,-40),(-40,-200)))),True)
            fi(cv(*[(a+12,b+16) for a,b in CALI]),INK,.25); fi(cv(*CALI),GOLD); [(fi(el(-60+e*52,-170,38,44),WHT),ci(-60+e*52,-160,12,INK),k.drawLine(-60+e*30,-232-10,-60+e*84,-226+10,ST(INK,12))) for e in(-1,1)]; fi(el(-58,-62,26,34),(112,24,44)); k.restore()
@shot(at_('g3',None,-.09))
def s46(t,d,T):
    flat((206,222,214)); ground(1500,(184,204,196),0); z=at_('g3','the',-.05)-T+t
    with cam(540,1085,1.13*(1+.05*t/d)): guy('pri',540,2120,2.05,look=(0,.1),lid=.28,talk=M('p',T),brow=-.2 if t<z else .5,grin=.0,L=(-120,-220),R_=(160,-330+26*math.sin(t*12)) if t<z else (120,-220))
@shot(at_('g3','half',-.35))
def s47(t,d,T):
    """a hand, and a boy who looks up"""
    with cam(560,1030,1.14+.05*t/d):
        locker(T); guy('royh',400,1540,1.25,sit=True,look=(.8,-.7),hx=.4,hy=-.4,wet=1,brow=1.,sad=.2,L=(-90,-190),R_=(90,-190)); guy('pri',880,1590,1.3,look=(-.8,.3),hx=-.5,lid=.25,talk=M('p',T),L=(-190-30*eo(t/.2),-330),R_=(110,-210),brow=.5)
# ================================================================= second half
@shot(at_('h1',None,-.07))
def s48(t,d,T):
    burst(540,1000,GOLD,(255,212,96),18,T); u=over(t)
    with cam(540,960,1+.10*u,0,5,T): guy('roy',540,2200,2.35,look=(0,0),lid=.18,brow=-1.3,sad=.4,hb=0,L=(-122,-640),R_=(122,-640),bl=-110,br=110,sq=.1*wob(t,5,7))
@shot(at_('h1','and',-.10))
def s49(t,d,T):
    """jumps at the kicker. the ball hits him right in the face"""
    h=at_('h1','blocks',.06)-T+t; a=t>h; j=math.sin(math.pi*min(1,t/max(.1,h)*.62))
    with cam(540,1020,1.08+.06*a,0,20*math.exp(-6*max(0,t-h))*a,T):
        stad(T,0,1.); guy('tc2',870,1510,1.1,look=(-.9,-.5),hx=-.5,brow=.3 if not a else 1.3,talk=.9*a,step=-1,L=(-200,-430),R_=(180,-400),rot=6)
        guy('roy',360+50*t,1540-330*j,1.3,rot=8 if not a else -14,look=(.8,0) if not a else (math.sin(t*40),.3),hx=.3,brow=-1 if not a else .8,talk=.9 if not a else .2,L=(-170,-640),R_=(190,-650),step=1,sq=-.06 if not a else .12*wob(t-h,5,7))
        u=seg(t,h-.28,h); p=(lerp(800,500,u),lerp(1440,1030,u)) if not a else (520+700*(t-h),1000-500*(t-h)+900*(t-h)**2); ball(*p,1.2,t*1100); a and (hit(500,980,(t-h)/.3,1.7,GOLD))
    title('BLOCKED!',390,t-h,GOLD,230)
@shot(at_('h2',None,-.08))
def s50(t,d,T):
    """deadpan"""
    flat((66,44,84)); crowd(0,1000,2100,0,0,3,1.5)
    with cam(540,960,1+.03*t/d): board(540,690,1.12,8,7,-1); guy('roy',540,1950,1.25,lid=.45,look=(0,0),brow=.4,sad=.5,mud=1)
# ================================================================= the mail
def env(x,y,s=1.,rot=0.,heart=False,q=CRE):
    with at(x,y,s,rot): fi(rr(-110,-70,220,140,6),q); pk.c.drawPath(cv((-106,-66,1),(0,16,1),(106,-66,1),close=False),ST(mix(q,INK,.35),6)); heart and (ci(-15,4,20,RED),ci(15,4,20,RED),fi(pg((-33,12),(33,12),(0,50)),RED)) ; heart or fi(rr(66,-58,32,38,3),RED)
@shot(at_('h3',None,-.07))
def s51(t,d,T):
    """buried"""
    flat((240,214,170)); fi(rr(-900,1420,3000,1000),(206,172,126)); r=np.random.default_rng(6); u=seg(t,.1,.9)
    with cam(540,1020,1.08,0,5,T):
        guy('tie',540,1600,1.35,look=(math.sin(t*12),-.7),brow=1.2,talk=.5,L=(-190,-560),R_=(190,-560))
        for i in range(60):
            x=r.uniform(40,1040); y1=1620-r.uniform(0,420)*(1-((x-540)/620)**2); t0=r.uniform(-.1,.55); f=seg(t,t0,t0+.22); f>0 and env(x,lerp(200,y1,f*f),.95,r.uniform(-50,50)+(1-f)*200,i%9==0,(CRE,(255,222,190),(216,232,246))[i%3])
@shot(at_('h3','a',-.06))
def s52(t,d,T):
    """she means it"""
    burst(540,1000,(255,170,186),(255,190,202),16,T*.3); fan(790,2080,1.75,T) if 0 else None; fan(10,10,.01,T); kit.CAST['bri']={**kit.CAST['fan'],'body':b_coat(WHT,(246,236,240),None,1.05),'slv':WHT,'top':lambda w,o,v:(fi(cv((-w-60,120),(-w-40,-150),(0,-290),(w+40,-150),(w+60,120),(w*.9,-120),(0,-214),(-w*.9,-120)),WHT),fi(cv((-w-8,-60),(-w-10,-180),(0,-256),(w+10,-180),(w+8,-60),(w*.8,-170),(0,-204),(-w*.8,-170)),(96,52,40)),[ci(-60+i*30,-252+abs(i-2)*9,15,RED) for i in range(5)])}
    with cam(540,1085,1.13*(1+.05*t/d)): guy('bri',325,2060,1.75,look=(.9,0),hx=.55,grin=1,lid=.1,brow=.8,L=(-80,-250),R_=(140,-340)); guy('tie',790,2080,1.7,look=(-.3,0),hx=.0,lid=0,brow=1.2,pup=8,sad=.3)
    [(ci(x-15*s,y,20*s,RED),ci(x+15*s,y,20*s,RED),fi(pg((x-34*s,y+8*s),(x+34*s,y+8*s),(x,y+50*s)),RED)) for x,y,s in[(200+i*170,520-((t*260+i*90)%260),1.5+.4*(i%2)) for i in range(5)]]
@shot(at_('h3','and',-.06))
def s53(t,d,T):
    """a tie with a mind of its own"""
    flat((70,150,140)); [fi(rr(-40+i*200,-10,100,1950),(80,160,150)) for i in range(7)]; w=at_('h3','neckties',-.25)-T+t; u=over(t-w) if t>w else 0
    def tie():
        k=pk.c; k.save(); k.translate(0,-418); k.rotate(-96*u+6*math.sin(T*9)); p=pg((-20,0),(20,0),(44,250),(0,310),(-44,250)); fi(p,RED); k.save(); k.clipPath(p,True); [k.drawLine(-90,-20+i*52,90,-80+i*52,ST(GOLD,20)) for i in range(8)]; k.restore(); fi(pg((-28,-20),(28,-20),(18,26),(-18,26)),RED); k.restore()
    with cam(540,1085,1.13*(1+.05*t/d)): guy('tie',470,2030,1.85,look=(-.7*u,.9*(1-u)) ,hx=-.3*u,lid=.35,brow=-.3+.6*u,L=(-180,-200),R_=(150,-200),props=tie)
@shot(at_('h4',None,-.08))
def s54(t,d,T):
    """everybody takes one step back"""
    z=at_('h4','whos' if 0 else 'guess',-.05)-T+t; u=over(t-z) if t>z else 0
    with cam(540,1110,1.22):
        stad(T,0,.5); [guy('cb1' if x in(130,960) else 'cb2' if x==330 else 'ben',x,1400,.92,look=((.9 if x<540 else -.9)*u,0),hx=(.5 if x<540 else -.5)*u,grin=.6*u,R_=(230 if x<540 and u else 110,-400 if x<540 and u else -210),L=(-230 if x>540 and u else -110,-400 if x>540 and u else -210),sad=0) for x in(130,330,760,960)]
        guy('roy',545,1540,1.2,look=(.9*math.sin(t*9)*(u>0),0),hx=.3*math.sin(t*9)*(u>0),brow=1*u,lid=.1,L=(-120,-210),R_=(-10 if u else 120,-360 if u else -210),br=50 if u else -30)
@shot(at_('h4','team',-.06))
def s55(t,d,T):
    burst(540,1000,RED,(244,100,82),18,T*.6)
    with cam(540,960,1+.08*over(t),0,4,T):
        guy('roy',540,2230,2.25,look=(0,0),grin=1,talk=.3,brow=1,lid=0,L=(-130,-230),R_=(185,-650),br=50); s_=over(t-.08); star(735,1660,105*s_,CRE); tx('C',735,1696,100*max(.05,s_),NAVY,'bowl')
    title('CAPTAIN',330,t-.02,GOLD,230); [fi(rr(70+i*105,560+((t*700+i*170)%900),22,32,4),(GOLD,RED,CRE)[i%3]) for i in range(10)]
# ================================================================= 1964
def stad2(T,dx,up=1.): grad((60,80,140),(244,150,120),0,500); crowd(T,330,940,up,dx*.45,12,1.,(44,40,84)); fi(rr(-900,924,3000,58),(244,246,250)); field(T,dx,980,c1=(70,150,96),c2=(84,164,106))
@shot(at_('i1',None,-.08))
def s56(t,d,T):
    u=t/d
    with cam(540,1000,1.08+.05*u,-1.5,4,T): stad2(T,T*1900); x=620-90*u; puffs(x+190,1500,T,4); guy('jim',x,1510,1.3,run=T*2.9,rot=-10,look=(-.7,-.1),hx=-.7,grin=1,brow=1,L=(-96,-236),hold=lambda:ball(-64,-268,.92,-58))
    tag('1964',t-.1)
@shot(at_('i1','of',-.06))
def s57(t,d,T):
    burst(540,800,(104,66,170),(126,86,192),18,T*.5); lines(180,T,GOLD,10,.5,12,500)
    with cam(540,1085,1.13*(1+.10*over(t)),0,4,T): guy('jim',540,2250,2.35,look=(-.3,0),hx=-.3,talk=.5,grin=1,brow=1,L=(-70,-250),R_=(150,-300),hold=lambda:ball(-20,-262,1.05,-30))
@shot(at_('i1','same',-.10))
def s58(t,d,T):
    with cam(540,960,1.05+.04*t/d): fieldmap(t,T,eo(t/.5)*.72,who='jim')
    title('THAT WAY',390,t-.03,GOLD,210)
@shot(at_('i2',None,-.08))
def s59(t,d,T):
    """a letter flies in"""
    grad((60,80,140),(244,150,120),0,1500); z=at_('i2','letter',-.1)-T+t; f=eo(seg(t,0,z))
    with cam(540,1085,1.13*(1+.05*t/d)):
        guy('jim',540,2100,1.9,look=(lerp(-.9,0,f),lerp(-.8,.9,f)),hx=-.4*(1-f),hy=.3*f,brow=1 if t<z else .5,sad=.3,L=(-120,-330),R_=(120,-330)); env(lerp(-200,540,f),lerp(1080,1450,f),1.5,-540*(1-f)+4*math.sin(T*6),False,CRE)
@shot(at_('i2','from',-.02))
def s60(t,d,T):
    """the letter is a door"""
    flat((60,80,140)); u=over(t)
    with cam(540,960,1+.06*t/d): 
        with at(540,960,.9+.1*u,-3): fi(rr(-400,-430,800,860,10),INK,.25); fi(rr(-410,-445,800,860,10),CRE); tx('Dear Jim,',-50,-270,120,NAVY,'bowl',mw=560); [fi(rr(-330,-170+i*92,(600,640,520)[i],20,8),(190,186,196)) for i in range(3)]; tx('ROY',170,330,150,RED,'bowl')
@shot(at_('i3',None,-.20))
def s61(t,d,T):
    """the same door, a new sign"""
    flat((84,58,104)); [fi(rr(-100+i*120,-10,60,2000),(94,66,114)) for i in range(12)]; fi(rr(-900,1440,3000,1200),(58,40,76)); e=e_('i3',.05)-T+t; h=over(t-e) if t>e else 0; sk=16*math.sin(T*13)
    with cam(540,1020,1.03+.03*io(t/d)):
        door(500,1450,1.1,1,('',''),RED,inside=lambda:(fi(el(0,-420,170,170),(255,240,190)),star(-130,-760,38,GOLD),star(130,-780,38,GOLD)))
        with at(510,430,1.0*over(t+.1),-2): fi(rr(-400,-88,812,166,14),INK,.3); fi(rr(-406,-98,812,166,14),GOLD); tx('WRONG WAY CLUB',0,26,110,INK,'bowl',mw=740)
        guy('jim',850,1560,1.2,look=(-.8,-.1),hx=-.55,lid=.1,brow=.9,grin=.2+.8*h,talk=0,L=(-158,-330+sk),R_=(140,-210),sq=.06*wob(t-e,4,6)); guy('old',420,1510,1.28,look=(.8,0) if t<e else (.0,0),hx=.4 if t<e else .1,grin=.5+.5*h,talk=M('o',T),brow=.8,L=(-170,-230),R_=(188,-352+sk*.94),lid=.1)
        t>e and [fi(rr(60+i*105,500+((t*520+i*170)%900),22,32,4),(GOLD,RED,CRE)[i%3]) for i in range(10)]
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
        x=x.replace('nineteen twenty-nine','1929').replace('N F L','NFL').replace('Sixty thousand','60,000').replace('Thirty-five','35'); A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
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
            n=sum(len(A[i])+1 for i in s); c_=max(1,math.ceil(n/(22 if k=='i3' else 17))); tgt=n/c_; g=[]; acc=0
            for i in s:
                g.append(i); acc+=len(A[i])+1
                if acc>=tgt-2.5 and i!=s[-1]: out.append(g); g=[]; acc=0
            g and out.append(g)
        mg=[]
        for g in out:
            if mg and WHO[k]!='n' and sum(len(A[i])+1 for i in mg[-1]+g)<=17: mg[-1]=mg[-1]+g
            else: mg.append(g)
        k!='e5' and 0; o+=[] if k=='e5' else [[T[g[0]],None,' '.join(A[i] for i in g),WHO[k],b] for g in mg]
    for i,q in enumerate(o): nx=min([a for a,b,x in K.values() if a>q[0]+.01]+[99]); nx=min(nx,o[i+1][0]) if i+1<len(o) else nx; q[1]=min(nx-.07,q[4]+.25)
    return o
CAP=caps(); CC=dict(n=WHT,r=GOLD,b=(150,222,255),m=(255,160,150),t=(240,206,150),p=(196,214,255),o=(190,240,200))
def captions(T):
    for a,b,s,w,_ in CAP:
        if a-.03<=T<b-.03: 
            s=s.rstrip('.,').replace('N F L','NFL').replace('nineteen twenty-nine','1929').replace('..','.') ; z=min(92,fit(s,900,'bowl')); m=tw(s,z,'bowl'); u=.8+.2*over((T-a+.03)*1.6); k=pk.c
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
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        front=cv2.imread(sys.argv[5]) if len(sys.argv)>5 else None # YouTube: the cover is the first 3 frames
        for i in range(a,min(b,int(END*24))): p.stdin.write((front if front is not None and i<3 else frame(i)).tobytes())
        p.stdin.close(); p.wait()
