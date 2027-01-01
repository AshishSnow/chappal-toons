"""The mailed bank, Vernal 1916. every shot = function of local time t and length d."""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/brick'); from kit import *; import kit
V='/home/claude/ink/brick/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92)
END=K['i4'][1]+1.1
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

def puffs(x,y,T,n=4,d=1,q=CRE): [ci(x+d*(40+i*78),y-10-i*12-16*math.sin(T*20+i),46*(1-i*.2),q,.9) for i in range(n)]
def cu(who,x,fy,s,**k):
    """close-up: face centre at fy"""
    guy(who,x,fy+s*(570-(190-CAST[who].get('lg',190))-(0)),s,**k)
def plain(a,b): flat(a); fi(pg((640,-300),(1400,-300),(1400,2300),(440,2300)),b)
# ================================================================= hook
@shot(0)
def s1(t,d,T):
    """he sticks a stamp on a building"""
    h=.22; a=t>h; u=eo(seg(t,0,h))
    with cam(560,1000,1.04+.05*t/d,0,20*math.exp(-6*max(0,t-h))*a,T):
        street(T); k=pk.c; bankf(690,1500,1.0*(1+.03*wob(t-h,4,6)),1.,1.,T=T)
        sx,sy=lerp(420,660,u),lerp(560,800,u); a and hit(660,800,(t-h)/.25,2.2,WHT)
        
        with at(sx,sy,lerp(1.5,1.15,u),lerp(-30,-6,u)): [ci(-120+i*40,q*150,18,CRE) for i in range(7) for q in(-1,1)]; [ci(q*130,-130+i*43,18,CRE) for i in range(7) for q in(-1,1)]; fi(rr(-130,-150,260,300),CRE); fi(rr(-104,-124,208,248),RED); tx('U.S.',0,-30,80,CRE,'bowl'); tx('MAIL',0,60,80,CRE,'bowl',mw=180)
        guy('wil',215,1600,1.12,rot=5*u,look=(.8,-.5),hx=.5,grin=1,brow=.8,lid=0,L=(-150,-240),R_=((sx-215)/1.12-110,(sy-1600)/1.12+110+90),br=-20,step=.8)
@shot(at_('a1','mailing',.05))
def s2(t,d,T):
    burst(540,900,BRK,(238,112,74),16,T*.5)
    with cam(540,960,1+.10*over(t),0,4,T): cu('wil',470,860,2.2,look=(.2,0),hx=.15,grin=1,brow=1,tilt=-4,L=(-150,-240),R_=(190,-330)); crate(770,1500,1.6,5)
@shot(at_('a2',None,-.22))
def s3(t,d,T):
    """a box lands on the counter"""
    h=.16; a=t>h; u=ei(seg(t,0,h))
    with cam(540,1020,1.08,0,18*math.exp(-7*max(0,t-h))*a,T):
        office(T); guy('pm',400,1590-60*abs(wob(t-h,3,7))*a,1.35,look=(.7,.4) if a else (.4,-.9),hx=.4,brow=1.1 if a else .2,talk=M('p',T),L=(-150,-250),R_=(150,-250)); counter(1310); bell(120,1276,1.,wob(t-h,8,5)); crate(740,lerp(300,1278,u),1.5,0,sq=.18*wob(t-h,5,8) if a else 0); a and dust(740,1280,(t-h)/.5,1.5)
@shot(at_('a3',None,-.08))
def s4(t,d,T):
    """William leans on it"""
    z=at_('a3','this',-.05)-T+t; u=over(t-z) if t>z else 0
    with cam(540,1000,1.06+.04*t/d): 
        office(T,clock=False); cu('wil',380,820,1.75,look=(.5,0),hx=.3,tilt=4,rot=3,talk=M('w',T),grin=.8,brow=.5+.5*u,lid=.18,L=(-120,-200),R_=(205,-245-26*u),br=-20); counter(1400); crate(800,1368,1.55,0,sq=.10*wob(t-z,5,8)); bell(110,1366)
@shot(at_('a4',None,-.07))
def s5(t,d,T):
    flat(PLUM); burst(540,900,PLUM,(100,50,92),14,T*.1)
    with cam(540,960,1+.07*t/d): cu('pm',540,850,2.25,look=(lerp(-.6,.5,io(t/.4)),0),hx=lerp(-.3,.2,io(t/.45)),lid=.35,brow=.2 if t<.5 else .9,talk=M('p',T),L=(-130,-220),R_=(130,-220))
@shot(at_('a5',None,-.08))
def s6(t,d,T):
    """the door behind him opens: boxes to the sky"""
    u=over(t)
    with cam(540,1000,1.18-.16*eo(t/.5),0,7*math.exp(-4*t),T):
        grad(SKYT,PNK,100,1500); mounts(1400,(236,140,104),5,500); fi(rr(-900,1400,3000,900),SAND); wall(540,1430,6,9,.84,2,T); guy('wil',540,1660,1.15,look=(0,0),grin=1,talk=M('w',T),brow=1,L=(-310,-470),R_=(310,-470),bl=-20,br=20,sq=-.05*wob(t,4,6))
    title('1,500',330,t-.06,BUT,250)
# ================================================================= Vernal
@shot(at_('b1',None,-.09))
def s7(t,d,T):
    u=t/d
    with cam(lerp(420,600,eo(u)),1110,1.42-.16*eo(u)):
        street(T); guy('pm',790-120*u,1500,.95,run=T*1.6,d=-1,hx=-.5,look=(-1,0),brow=.3); guy('frt',330,1490,.9,lid=.4,hx=.4,look=(.8,0))
    tag('VERNAL, UTAH',t-.10)
@shot(at_('b1','william',-.10))
def s8(t,d,T):
    """a dream over an empty lot"""
    z=at_('b1','bank',-.10)-T+t; u=over(t-z) if t>z else 0
    with cam(540,1000,1.05+.04*t/d):
        street(T,-300); fi(rr(280,1230,900,40),SAN2); guy('wil',230,1560,1.2,look=(.7,-.8),hx=.4,hy=-.4,grin=.6+.4*u,brow=1,L=(-70,-330) if u else (-120,-210),R_=(70,-330) if u else (120,-210))
        if u>0: 
            [ci(a,b,r*u,WHT) for a,b,r in((390,820,26),(450,750,38))]
            with at(690,640,u,0): [fi(el(a,b,r,r*.8),WHT) for a,b,r in((-230,-60,170),(-90,-190,190),(130,-190,190),(250,-40,170),(150,130,190),(-120,140,200),(0,0,260))]; bankf(0,205,.46,1.,1.,T=T); [star(a,b,30,BUT,T*2) for a,b in((-280,-130),(290,-120),(270,120))]
@shot(at_('b2',None,-.07))
def s9(t,d,T):
    """the brick, like jewelry"""
    burst(540,830,BUT,(255,222,130),18,T*.6)
    with cam(540,960,1+.08*over(t)): fi(cv((230,1400,1),(280,1120),(800,1120),(850,1400,1)),PLUM); fi(el(540,1120,262,54),(112,58,104)); brick(540,950+14*math.sin(T*5),3.0,-6+4*math.sin(T*4)); [star(a,b,60*abs(math.sin(T*5+i)),WHT,T) for i,(a,b) in enumerate(((260,740),(830,700),(790,1050),(330,1060)))]
def umap(T,mt=1.,route=0.,direct=0.):
    flat((140,206,190)); k=pk.c; fi(pg((40,360),(640,360),(640,560),(900,560),(900,1380),(40,1380)),INK,.18); fi(pg((20,340),(620,340),(620,540),(880,540),(880,1360),(20,1360)),SAND); fi(pg((888,540),(1300,540),(1300,1360),(888,1360)),(240,170,140)); tx('UTAH',210,1300,92,mix(SAND,WOD3,.35),'bowl'); tx('COLO.',990,1310,62,mix((240,170,140),WOD3,.35),'bowl',mw=170)
    if direct>0: k.drawLine(220,690,lerp(220,770,direct),lerp(690,790,direct),ST(CRE,16))
    for i,(x,y,s) in enumerate(((400,790,1.05),(560,860,1.3),(500,700,.9),(650,720,.85),(340,930,.9))):
        u=over(T*0+mt-i*.07) if mt<9 else 1
        if u>0: 
            with at(x,y,1,0,kx=s,ky=s*u): fi(pg((-120,0),(0,-230),(120,0)),(206,104,84)); fi(pg((0,-230),(120,0),(20,0)),(170,76,70)); fi(pg((0,-230),(-40,-152),(-8,-170),(14,-148),(44,-146)),CRE)
    if route>0:
        P_=[(220,690),(300,900),(420,1060),(640,1150),(850,1180),(960,1130),(930,980),(850,900),(770,790)]; S_=[math.dist(a,b) for a,b in zip(P_,P_[1:])]; q=route*sum(S_); pts=[P_[0]]
        for (a,b),l in zip(zip(P_,P_[1:]),S_):
            if q<=0: break
            u=min(1,q/l); pts.append((lerp(a[0],b[0],u),lerp(a[1],b[1],u))); q-=l
        len(pts)>1 and k.drawPath(cv(*pts,close=False) if len(pts)>2 else pg(*pts),ST(CRE,30)); len(pts)>1 and k.drawPath(cv(*pts,close=False) if len(pts)>2 else pg(*pts),ST(RED,16)); crate(pts[-1][0],pts[-1][1]+46,.5,8*math.sin(T*24))
    for x,y,n,dx,dy in((220,690,'SALT LAKE',44,-64),(770,790,'VERNAL',24,-60)):
        ci(x,y,30,PLUM); ci(x,y,16,BUT); m=tw(n,58,'bowl'); k.drawString(n,x+dx-m/2+20,y+dy,F('bowl',58),ST(CRE,16)); k.drawString(n,x+dx-m/2+20,y+dy,F('bowl',58),P(PLUM))
@shot(at_('b2','salt',-.10))
def s10(t,d,T):
    z=at_('b2','behind',-.10)-T+t
    with cam(520,900,.98+.04*t/d,0,12*math.exp(-5*max(0,t-z))*(t>z),T): umap(T,t-z if t>z else -1); brick(220,560-20*abs(math.sin(T*7)),.9,-8)
@shot(at_('b3',None,-.09))
def s11(t,d,T):
    grad((255,190,120),(255,226,170),200,1500); mounts(1500,(206,104,84),4,600)
    with cam(540,960,1+.06*over(t)): cu('frt',540,850,1.95,look=(0,0),hx=.1,lid=.35,brow=-.5,talk=M('f',T),L=(-150,-230),R_=(230,-330),hold=lambda:None)
@shot(at_('b3','four',-.08))
def s12(t,d,T):
    """one brick, four bags of money"""
    flat((255,190,120)); fi(rr(-900,1240,3000,1200),(236,150,96))
    with cam(540,960,1.02,0,5*math.exp(-5*t),T):
        brick(270,1180,1.9,0); [(lambda u:u>0 and bag(700+(i%2)*190-(20 if i>1 else 0),1230-(i//2)*210-260*(1-u),1.05))(over(t-.05-i*.10)) for i in range(4)]; tx('BRICKS',270,960,80,PLUM,'bowl'); tx('RIDE',790,690,80,PLUM,'bowl')
    title('4x',330,t-.10,RED,260)
def bag(x,y,s=1.):
    with at(x,y,s): fi(cv((-40,-170,1),(40,-170,1),(96,-60),(80,0),(-80,0),(-96,-60)),GRN2); fi(rr(-44,-182,88,24,10),BUT); tx('$',0,-30,110,CRE,'bowl')
@shot(at_('b4',None,-.08))
def s13(t,d,T):
    flat((34,118,122)); burst(540,900,(34,118,122),(44,134,136),14,-T*.2)
    with cam(540,960,1+.10*over(t)): cu('wil',540,870,2.2,look=(.6,0),hx=.3,brow=1.4,lid=0,pup=9,ew=38,talk=M('w',T),tilt=-5,L=(-200,-330),R_=(160,-330),hold=lambda:brick(-20,-330,1.3,-10))
@shot(at_('b5',None,-.10))
def s14(t,d,T):
    """thumb over the shoulder: that"""
    with cam(540,lerp(1020,900,eo(t/.5)),lerp(1.25,1.0,eo(t/.5)),0,6*math.exp(-4*t),T):
        grad(SKYT,PNK,0,1300); [cloud(a+T*20,b,s,CRE,.95) for a,b,s in((200,420,.9),(880,520,.8))]; mounts(1450,(206,104,84),4,980); mounts(1470,(170,76,70),12,560,90); fi(rr(-900,1450,3000,900),SAND)
        guy('frt',330,1660,1.15,look=(.1,0),lid=.45,brow=-.3,talk=M('f',T),L=(-150,-230),R_=(260,-470+14*math.sin(t*14)),br=20); guy('wil',800,1620,1.0,look=(-.1,-1),hx=0,hy=-.6,brow=1.4,lid=0,talk=.25,pup=8,L=(-110,-210),R_=(110,-210))
# ================================================================= the rule
def rules(x,y,s,rows,hl=-1,rot=0.,top='MAIL RULES'):
    with at(x,y,s,rot):
        fi(rr(-300+12,-380+16,600,760,8),INK,.25); fi(rr(-300,-380,600,760,8),CRE); fi(rr(-300,-380,600,130,8),BRK); tx(top,0,-286,90,CRE,'bowl',mw=500)
        for i,r in enumerate(rows):
            y_=-150+i*150; i==hl and fi(rr(-280,y_-92,560,126,12),BUT)
            tx(r,0,y_,80,PLUM,'bowl',mw=min(500,tw(r,80,'bowl')))
        [ci(q*270,-350,12,BUT) for q in(-1,1)]
@shot(at_('c1',None,-.07))
def s15(t,d,T):
    """nose against the rules"""
    with cam(540,1000,1.06+.05*t/d):
        office(T,clock=False); rules(745,780,.86,['50 LB A BOX','NO BEES','HOW MANY: ?'][:1]+['TIE IT WELL','NO CATS'],-1); guy('wil',190,1620,1.38,look=(.9,.2*math.sin(T*9)),hx=.55,rot=4,brow=-.4,lid=.1,L=(-120,-210),R_=(190,-395),br=40)
        with at(420,900,1.0,-30): pk.c.drawLine(0,60,0,190,ST(WOD3,26)); ci(0,0,86,(190,236,244),.55); pk.c.drawCircle(0,0,84,ST(BUT,18))
@shot(at_('c1','50',-.10))
def s16(t,d,T):
    flat(MINT); burst(540,900,MINT,(166,226,204),14,T*.1)
    with cam(540,960,1+.05*t/d,0,7*math.exp(-6*t),T): fi(rr(110,400,860,880,16),CRE); fi(rr(110,400,860,170,16),BRK); tx('MAIL RULES',540,525,120,CRE,'bowl',mw=720); tx('50 LB',540,880,300,PLUM,'bowl',mw=720); tx('PER BOX',540,1060,150,BRK,'bowl',mw=560)
    with at(880-120*eo(t/.25),1320-120*eo(t/.25),1.7,-36): fi(rr(-30,-120,60,160,30),SKIN); fi(rr(-70,10,150,140,46),SKIN); fi(rr(-76,130,164,500),(52,156,150)); fi(rr(-82,120,176,46,8),CRE)
@shot(at_('c2',None,-.08))
def s17(t,d,T):
    with cam(540,1000,1.06+.05*t/d):
        office(T); cu('wil',330,770,1.6,look=(.8,0),hx=.5,rot=7,lid=.38,brow=.5,grin=.4,talk=M('w',T),L=(-120,-200),R_=(210,-225+20*math.sin(t*9))); guy('pm',830,1570,1.4,look=(-.7,.1),hx=-.4,brow=.6,L=(-110,-225),R_=(110,-225),hold=lambda:(fi(pg((-130,-250),(0,-226),(0,-130),(-130,-154)),BRK),fi(pg((130,-250),(0,-226),(0,-130),(130,-154)),BRK2),fi(pg((-118,-262),(0,-236),(118,-262),(118,-246),(0,-220),(-118,-246)),CRE))); counter(1390)
@shot(at_('c3',None,-.08))
def s18(t,d,T):
    """an empty page and a moth"""
    flat(WOD2); fi(rr(-900,-900,3000,3000),WOD3,.3); u=seg(t,.1,d)
    with cam(540,940,1.0+.05*t/d): fi(pg((60,520),(530,470),(530,1300),(60,1350)),CRE); fi(pg((1020,520),(550,470),(550,1300),(1020,1350)),(246,230,202)); tx('BOXES',290,650,110,PLUM,'bowl',mw=330); tx('PER PERSON:',290,740,70,PLUM,'bowl',mw=360); [fi(rr(620,640+i*110,330,8),(226,206,176)) for i in range(6)]; [fi(rr(120,830+i*100,340,8),(226,206,176)) for i in range(4)]
    p=over(t-.05); tx('?',780,1120,560*max(.02,p),BRK,'bowl')
    mx,my=640+220*u+40*math.sin(T*9),900-460*u+40*math.sin(T*13); w=abs(math.sin(T*26)); [fi(el(mx+q*34*w,my,38*w+4,46),(150,120,130)) for q in(-1,1)]; fi(el(mx,my,10,40),INK)
@shot(at_('c3','wrote',-.05))
def s19(t,d,T):
    """the idea arrives"""
    u=eo((t-.15)/.3); burst(540,900,(34,118,122),(44,140,140),16,T*(.2+u)); 
    with cam(540,960,1+.12*t/d): cu('wil',540,870,2.35,look=(lerp(-.2,.7,u),lerp(.3,-.1,u)),hx=.2*u,lid=lerp(.4,.12,u),brow=lerp(0,1.1,u),grin=u,tilt=-5*u,L=(-60,-250),R_=(70,-262)); u>.5 and star(760,690,60*math.sin(math.pi*min(1,(t-.3)/.5)),WHT,T*3)
# ================================================================= the trip
@shot(at_('d1',None,-.08))
def s20(t,d,T):
    """ten bricks drop in"""
    flat(BUT); fi(rr(-900,1330,3000,1000),(240,176,60)); n=10*seg(t,0,d*.8); tx(str(min(10,int(n)+1)),540,720,420,(255,186,52),'bowl')
    with cam(540,980,1.04,0,6*(1-(n%1)),T):
        k=pk.c; fi(rr(210,900,660,440,14),WOD3); 
        for i in range(10):
            f=cl(n-i,0,1); x=290+(i%5)*125; y1=1000 if i>=5 else 1120
            if f>0: brick(x,lerp(250,y1,f*f),.95,90)
        [fi(rr(200,1060+i*96,680,88,8),WOOD) for i in range(3)]; [fi(rr(a,1050,50,296,8),WOD2) for a in(200,830)]; tx('BANK',540,1250,170,WOD3,'bowl'); stamp(770,1120,1.3)
@shot(at_('d1','every',-.08))
def s21(t,d,T):
    """a brick gets gift paper"""
    flat(MAU); burst(540,950,MAU,(190,142,190),14,-T*.2); u=io(seg(t,.05,d*.62)); b=over(t-d*.62) if t>d*.62 else 0
    with cam(540,960,1+.05*t/d): 
        brick(540,960,4.4,-5+5*wob(t-d*.62,4,6),u)
        for q in(-1,1): x=lerp(250,830,u) if q>0 else 180; noodle((540+q*620,1560),(x+(60 if q>0 else 0),1010),q*80,110,(52,156,150)); ci(x+(60 if q>0 else 0),1000,66,SKIN)
        b>0 and [fi(cv((540,820,1),(540+q*150*b,720),(540+q*170*b,860)),RED) for q in(-1,1)]; b>0 and ci(540,826,34,BRK2)
@shot(at_('d2',None,-.08))
def s22(t,d,T):
    with cam(540,1000,1.05,-2,5,T):
        grad(SKYT,PNK,0,1200); ci(840,420,90,BUT); mounts(1160,(236,140,104),8,420,-T*60%200); fi(rr(-900,1150,3000,1400),SAND); fi(rr(-900,1370,3000,26),INK); [fi(rr((i*120-T*900)%1680-300,1396,70,30),WOD3) for i in range(14)]; train(300+760*t/d,1370,1.25,T,4)
        for i in range(3): x=(i*600-T*1300)%1900-400; fi(rr(x,1180,18,520),WOD3); fi(rr(x-60,1220,138,14),WOD3)
@shot(at_('d2','then',-.08))
def s23(t,d,T):
    with cam(540,1000,1.06,3,8,T):
        grad((255,190,120),(255,226,170),100,1200); mounts(1250,(206,104,84),3,640,-T*80%150); fi(pg((-900,1560),(2000,1260),(2000,3000),(-900,3000)),SAN2); fi(pg((-900,1590),(2000,1290),(2000,3000),(-900,3000)),SAND)
        truck(380+160*t/d,1455-18*t/d-20*abs(math.sin(T*16)),1.05,T,-6+2*math.sin(T*16),T*12,grin=.8,brow=.5); puffs(60,1520,T,4,-1)
@shot(at_('d2','almost',-.10))
def s24(t,d,T):
    u=seg(t,0,d*.62)
    with cam(530,900,.97+.03*t/d): umap(T,99,eo(u)*.999)
    title('400 MILES',1560-1330,t-.2,BUT,190,w=800)
def hill(t,T,c=(206,104,84)): grad((255,190,120),(255,226,170),100,1200); mounts(1150,c,3,620); fi(pg((-900,1900),(2000,960),(2000,3000),(-900,3000)),SAN2); fi(pg((-900,1930),(2000,990),(2000,3000),(-900,3000)),SAND)
@shot(at_('d3',None,-.07))
def s25(t,d,T):
    """the brake comes off in his hand"""
    u=over(t-.35) if t>.35 else 0
    grad((255,190,120),(255,226,170),100,1500)
    with cam(540,960,1+.08*t/d,0,6,T): 
        mounts(1500,(206,104,84),3,620); cu('drv',500,850,2.0,look=(lerp(0,.8,u),lerp(0,-.3,u)),hx=.3*u,lid=0,brow=1.4*u,pup=lerp(11,7,u),grin=.5*(1-u),talk=.35*u,L=(-90,-160),R_=(200,lerp(-190,-420,u)),hold=lambda:(pk.c.drawLine(200,lerp(-190,-420,u)+50,200,lerp(-190,-420,u)-150,ST(INK,26)),ci(200,lerp(-190,-420,u)-160,32,RED)))
        pk.c.drawCircle(470,1560,230,ST(INK,36)); pk.c.drawLine(250,1560,690,1560,ST(INK,26))
@shot(at_('d3','rolls',-.08))
def s26(t,d,T):
    """backward, fast"""
    u=t/d
    with cam(540,1020,1.06,0,12,T):
        hill(t,T); x=820-620*u*u-40; y=1900-(x+900)*940/2900
        truck(x,y-20*abs(math.sin(T*20)),1.0,T,-18,-T*26,look=(-.8,0),hx=-.5,talk=1,brow=1.5,lid=0,pup=7,L=(-160,-620),R_=(150,-640)); puffs(x+360,y-60,T,4); lines(162,T,CRE,8,.5,10,400)
@shot(at_('d3','flips',-.08))
def s27(t,d,T):
    u=t/d
    with cam(540,1000,1.05,0,8,T):
        burst(540,900,BRK,(240,112,74),16,-T*2.); truck(540+0,1020-220*math.sin(math.pi*min(1,u)),1.0,T,-20-330*u,T*30,load=1,look=(0,0),talk=1,brow=1.5,lid=0,pup=7,L=(-200,-600),R_=(200,-600))
        for i in range(9): a=i*.7+T*1.2; r=300+340*u+30*(i%3); crate(540+r*math.cos(a),900+r*1.25*math.sin(a),.62,T*400+i*50)
@shot(at_('d3','catches',-.07))
def s28(t,d,T):
    a=t
    with cam(540,1020,1.08+.04*t/d,0,20*math.exp(-6*t),T):
        grad((90,50,90),(255,150,90),200,1300); mounts(1250,(120,60,80),3,520); fi(rr(-900,1380,3000,1400),(214,140,90)); flame(380,1420,2.2,T,1); flame(760,1420,2.0,T,2)
        truck(560,1260,.95,T,176,T*6,load=0,drv=False); [crate(160+i*210,1500+(i%2)*40,.7,(-20,8,160,-6,30)[i]) for i in range(5)]; flame(560,1470,2.5,T,3); flame(240,1560,1.1,T,4); flame(880,1560,1.2,T,5); [brick(90+i*190,1630+(i%3)*30,.8,i*37) for i in range(6)]; dust(540,1500,t/.5,2.4)
@shot(at_('d4',None,-.13))
def s29(t,d,T):
    """poster: a burnt man with a clipboard"""
    flat((255,150,50)); fi(pg((-300,1100),(1400,820),(1400,2300),(-300,2300)),RED); 
    with cam(540,960,1+.05*over(t)+.03*t/d):
        flame(150,1330,2.6,T,1); flame(940,1280,2.9,T,2); CAST['drs']={**CAST['drv'],'nb':1,'skin':(246,188,150),'body':b_coat((120,92,78),(200,180,160),None,1.02),'slv':(120,92,78)}
        cu('drs',470,985,2.5,look=(0,0) if t>.22 else (.5,.5),lid=.38,brow=.1,talk=M('d',T)*.8,mud=1,L=(-130,-200),R_=(150,-262),br=-30)
        [ci(250+i*26+30*math.sin(T*5+i),600-i*50-((T*140+i*40)%90),50-i*8,(110,90,110),.8) for i in range(3)]
        with at(850,1440,1.55,7): fi(rr(-120,-170,240,320,12),WOD3); fi(rr(-102,-140,204,270,4),CRE); fi(rr(-46,-190,92,44,8),GRY); [fi(rr(-80,-100+i*40,160,10),(206,186,166)) for i in range(4)]; tx('X ____',0,112,56,RED,'bowl',mw=160); ci(-120,40,40,(246,188,150))
    title('SIGN',300,t+.12,BUT,250,w=900); title('HERE.',520,t+.07,CRE,250,w=900)
# ================================================================= the postmaster's rule
@shot(at_('e1',None,-.08))
def s30(t,d,T):
    """he nails up a sign"""
    h=.5+.5*math.sin(t*22)
    with cam(540,1000,1.06+.05*t/d,0,4*(h<.2),T):
        office(T,clock=False)
        with at(290,760,.92,-2): fi(rr(-240,-170,480,330,14),PLUM); tx('PICK UP',0,-40,110,BUT,'bowl',mw=400); tx('HERE',0,100,130,CRE,'bowl')
        guy('pm',760,1600,1.55,look=(-.8,-.4),hx=-.5,lid=.25,brow=-.6,grin=.4,L=(-215,-440-20*h),R_=(150,-225),bl=10); counter(1420)
@shot(at_('e2',None,-.08))
def s31(t,d,T):
    b=abs(math.sin(t*13))
    with cam(540,1000,1.08,0,6*(b<.25),T): office(T); cu('pm',430,800,1.75,look=(.6,0),hx=.35,lid=.2,brow=-1,talk=M('p',T),L=(-140,-250),R_=(150,-190-80*b)); counter(1330); bell(820,1296,1.3,math.sin(T*40)*(b<.3)); guy('wil',1000,1750,1.2,look=(-.7,0),hx=-.5,lid=.3) if 0 else None
@shot(at_('e2','no',-.07))
def s32(t,d,T):
    burst(540,900,RED,(240,84,86),16,-T*.5)
    with cam(540,960,1+.13*over(t),0,6,T): cu('pm',520,900,2.35,look=(0,0),lid=.05,brow=-1.4,talk=max(.35,M('p',T)),L=(-130,-220),R_=(185,-420+20*math.sin(t*20)),tilt=3)
@shot(at_('e3',None,-.12))
def s33(t,d,T):
    flat((34,118,122)); fi(rr(-900,1500,3000,900),(26,98,104))
    with cam(540,960,1+.03*t/d): cu('wil',540,880,2.1,look=(0,0),lid=.42,brow=.2,talk=M('w',T)*.7,grin=.2,L=(-190,-280),R_=(190,-280))
@shot(at_('e4',None,-.08))
def s34(t,d,T):
    """smug. then a rumble"""
    z=at_('e4','comes',-.1)-T+t; a=t>z; 
    with cam(540,1000,1.08+.03*t/d,0,14*a+4,T): office(T); guy('pm',430,1580,1.6,look=(lerp(0,.9,a),0),hx=.4*a,lid=.4*(not a),brow=.1 if not a else 1.4,grin=.5*(not a),pup=7 if a else None,L=(-120,-215),R_=(120,-215)); counter(1400); bell(800,1366+(-20*abs(math.sin(T*30)) if a else 0),1.3,math.sin(T*50)*a)
@shot(e_('e4',-.04))
def s35(t,d,T):
    """the wave"""
    with cam(540,1000,1.06,0,18,T):
        office(T); u=seg(t,0,.45); guy('pm',330-60*u,1580,1.5,rot=-10*u,look=(.9,0),hx=.4,talk=1,brow=1.5,lid=0,pup=7,L=(-200,-480),R_=(200,-480)); counter(1420)
        r=np.random.default_rng(4)
        for i in range(30): x1=r.uniform(330,1120)-200*(i/30); y1=1720-(i//5)*170; f=seg(t,i*.011,i*.011+.24); f>0 and crate(lerp(1700,x1,eo(f)),lerp(y1-500,y1,f*f),1.0,lerp(200,r.uniform(-14,14),f))
@shot(at_('e5',None,-.12))
def s37(t,d,T):
    """only a face left"""
    flat(PLUM); 
    with cam(540,960,1.04+.05*t/d,0,2,T):
        wall(540,820,6,5,1.15,3,T); cu('pm',540,960,1.9,look=(lerp(-.5,.6,io(t/.5)),-.2),lid=.0,brow=1.4,talk=M('p',T),sad=.5,pup=8,arms=False); wall(120,1900,1,5,1.25,5,T); wall(970,1900,1,5,1.25,6,T); wall(540,1950,5,3,1.2,7,T); crate(560,600,.9,-9) if 0 else None
@shot(at_('e6',None,-.10))
def s38(t,d,T):
    """poster 2"""
    flat(BUT); fi(pg((500,-300),(1400,-300),(1400,2300),(640,2300)),BRK)
    with cam(540,960,1+.05*over(t)+.03*t/d):
        cu('pm',790,1030,1.85,look=(-.7,.0),hx=-.3,lid=0,brow=1.6,talk=.15,sad=.8,pup=7,ew=40,L=(-110,-240),R_=(125,-600),br=50); cu('wil',290,900,1.85,look=(.5,0),hx=.3,lid=.2,brow=.9,grin=1,talk=M('w',T),L=(-130,-210),R_=(110,-240)); wall(540,1800,5,2,1.05,8)
    title("THAT'S",320,t+.05,CRE,170,w=600); title('MONDAY.',500,t+.02,BUT,230,w=870)
# ================================================================= begging
@shot(at_('f1',None,-.10))
def s39(t,d,T):
    burst(540,1000,(112,66,120),(128,80,136),14,T*.2)
    with cam(540,960,1+.08*over(t),0,5,T): cu('pm',540,900,2.15,look=(0,-.6),hy=-.3,lid=0,brow=1.6,sad=.8,wet=1,talk=max(.3,M('p',T)),L=(-34,-250+12*math.sin(t*26)),R_=(34,-250+12*math.sin(t*26)))
@shot(at_('f1','ill',-.08))
def s40(t,d,T):
    """a tiny man pushes a mountain"""
    with cam(540,1020,1.05,0,4,T):
        street(T,-200-40*t); 
        with at(620+50*t,0,1,0): wall(0,1490,3,5,.72,9,T,1.); fi(rr(-330,1486,640,30,8),WOD3); [(ci(a,1530,44,INK),ci(a,1530,24,CRE)) for a in(-220,220)]
        guy('pm',170+50*t,1580,1.15,rot=18,look=(.6,-.5),hx=.3,brow=1.3,lid=.05,talk=M('p',T),wet=1,L=(130,-330),R_=(150,-280),run=T*2.2,d=1); guy('wil',970,1600,1.1,look=(-.8,.1),hx=-.5,lid=.35,L=(-60,-300),R_=(60,-300))
@shot(at_('f2',None,-.14))
def s41(t,d,T):
    flat((52,156,150)); fi(pg((-300,1300),(1400,1120),(1400,2300),(-300,2300)),(34,118,122))
    with cam(540,960,1+.06*t/d): cu('wil',540,890,2.3,look=(0,0),lid=.45,brow=-.1,talk=M('w',T)*.8,L=(-120,-200),R_=(200,-430+(10*math.sin(t*12) if t<.5 else 0)))
# ================================================================= Washington
@shot(at_('g1',None,-.07))
def s42(t,d,T):
    """the message runs along the wire"""
    with cam(540+60*t,900,1.3,2,3,T):
        grad((60,50,110),(240,130,120),0,1300); mounts(1350,(112,56,100),6,420); fi(rr(-900,1340,3000,1400),PLU2)
        xs=[-500+i*520-(T*700)%520 for i in range(5)]; [(fi(rr(x-12,640,24,1100),INK),fi(rr(x-110,690,220,20),INK),[fi(rr(x+q*80-8,664,16,30),MINT) for q in(-1,1)]) for x in xs]
        for a,b in zip(xs,xs[1:]): pk.c.drawPath(cv((a+80,664),((a+b)/2,760),(b-80,664),close=False),ST(INK,7))
        for i in range(5): x=200+i*90+600*t/d-200; y=664+90*math.sin(math.pi*(((x-xs[0]-80)%520)/360 if ((x-xs[0]-80)%520)<360 else 0)); star(x,y,(70,46,34,46,70)[i],BUT,T*8)
    tag('1916, BY WIRE',0) if 0 else None
@shot(at_('g1','washington',-.10))
def s42b(t,d,T):
    with cam(540,900,1.05+.10*t/d): wash(T); guy('bos',300,1720,1.35,look=(.5,-.3),hx=.3,lid=.4,L=(-120,-200),R_=(110,-260)); fi(rr(-900,1440,3000,900),WOD3); fi(rr(-900,1420,3000,40),WOD2); env(lerp(1200,700,eo(t/.3)),lerp(700,1390,ei(t/.3)),1.5,t*300 if t<.3 else -8)
    tag('WASHINGTON, D.C.',t-.08)
@shot(at_('g2',None,-.08))
def s43(t,d,T):
    """he taps like a madman"""
    b=abs(math.sin(t*24))
    with cam(540,980,1.08+.06*t/d,1.5*math.sin(t*20),7,T):
        flat(PLUM); wall(540,1000,6,5,1.05,11,T,1.,.45); cu('pm',500,850,1.85,look=(.2*math.sin(t*30),.1),hx=.1,lid=0,brow=1.5,pup=7,ew=38,talk=max(.25,M('p',T)),L=(-170,-520),R_=(150,-170-50*b),br=20,tilt=4*math.sin(t*15)); fi(rr(-900,1470,3000,900),WOD2); fi(rr(640,1420,260,40,8),INK); with_=at(770,1400,1,-8*b)
        with with_: fi(rr(-120,-20,240,22,8),BUT); ci(-90,-30,34,INK)
        hit(860,1380,(t*4)%1,.7,BUT)
@shot(e_('g2',.03))
def s44(t,d,T):
    """silence. two men and one telegram"""
    with cam(540,980,1.10+.05*t/d):
        wash(0); guy('bos',330,1660,1.5,look=(.2,.9) if t<.55 else (.9,0),hx=.1 if t<.6 else .4,lid=.3 if t<.55 else .05,brow=.2 if t<.55 else .9,L=(-60,-230),R_=(90,-230)); guy('aid',810,1690,1.45,look=(-.8,.5) if t<.7 else (-.9,0),hx=-.4,lid=.05,brow=.8,L=(-60,-230),R_=(60,-230)); fi(rr(-900,1480,3000,900),WOD3); fi(rr(-900,1460,3000,40),WOD2)
        with at(360,1330,1.2,-4): fi(rr(-130,-90,260,170,4),(255,232,150)); tx('BUILDING',0,-18,46,PLUM,'bowl',mw=220); tx('BY MAIL',0,46,46,BRK,'bowl',mw=180); [ci(q*130,10,34,CAST['bos']['skin']) for q in(-1,1)]
@shot(at_('g3',None,-.09))
def s45(t,d,T):
    flat((84,70,130)); burst(540,900,(84,70,130),(94,80,142),14,T*.05)
    with cam(540,960,1+.05*t/d): cu('bos',540,870,2.0,look=(.75,0),hx=.3,lid=.2,brow=.9,talk=M('b',T),L=(-130,-220),R_=(130,-220))
@shot(at_('g4',None,-.09))
def s46(t,d,T):
    flat((240,150,170)); burst(540,900,(240,150,170),(246,166,184),14,-T*.05)
    with cam(540,960,1+.05*t/d): cu('aid',540,780,2.0,look=(-.5,.0) if t>.3 else (.0,.8),hx=-.2,lid=.1,brow=1,talk=M('a',T),L=(-138,-300),R_=(138,-300),bl=-6,br=6,hold=lambda:(fi(rr(-130,-425,260,180,8),BRK),fi(rr(-114,-415,228,160,4),CRE),tx('50 LB',0,-318,58,PLUM,'bowl',mw=140)))
# ================================================================= new rule
@shot(at_('h1',None,-.08))
def s47(t,d,T):
    """the big stamp"""
    h=.42; a=t>h; u=ei(seg(t,.24,h))
    with cam(540,980,1.06,0,24*math.exp(-6*max(0,t-h))*a,T):
        flat((70,58,110)); cu('bos',540,720,1.6,look=(0,.8),hy=.3,lid=.2,brow=-1.3,talk=.3*a,grin=0,L=(-lerp(110,60,u),lerp(-690,-200,u)),R_=(lerp(110,60,u),lerp(-690,-200,u)),bl=-70,br=70); fi(rr(-900,1420,3000,900),WOD3); fi(rr(250,1390,580,60,8),CRE); y=lerp(560,1390,u); fi(rr(470,y-250,140,150,40),WOD2); fi(rr(370,y-120,340,110,14),BRK); a and hit(540,1400,(t-h)/.3,2.4,BUT)
    title('NEW RULE',330,t-h,BUT,220)
@shot(at_('h1','over',-.10))
def s48(t,d,T):
    flat(MINT); burst(540,900,MINT,(166,226,204),14,T*.1); z=at_('h1','ask',-.08)-T+t
    with cam(540,940,1+.05*t/d): fi(rr(130,410,840,960,16),INK,.2); fi(rr(110,390,860,960,16),CRE); fi(rr(110,390,860,170,16),RED); tx('NEW RULE',540,515,120,CRE,'bowl',mw=640); tx('200 LB',540,830,260,PLUM,'bowl',mw=740); tx('A DAY?',540,1000,150,PLUM,'bowl',mw=520)
    if t>z: 
        with at(540,1210,over(t-z),-4): fi(rr(-370,-92,740,170,18),BUT); tx('ASK FIRST',0,36,130,BRK,'bowl',mw=640)
@shot(at_('h3',None,-.09))
def s50(t,d,T):
    """he runs with the good news"""
    with cam(540,1020,1.10,0,5,T): street(T,-T*900); guy('pm',430+120*t/d,1560,1.45,run=T*2.8,d=1,rot=10,hx=.5,look=(.9,-.1),grin=1,talk=.6,brow=1,L=(-190,-300),R_=(190,-560+20*math.sin(T*20))); env(700+170*t/d,690+30*math.sin(T*20),1.3,-10); puffs(290,1550,T,4,-1)
@shot(at_('h3','the',-.10))
def s51(t,d,T):
    """up, up, up"""
    u=io(seg(t,.05,.75)); z=.9*d
    with cam(560,lerp(1260,930,u),lerp(1.5,1.0,u)):
        street(T,-500); bankf(600,1380,1.0,1.,over(t-.55) if t>.55 else 0,T=T); guy('pm',250,1600,1.15,look=(.5,-1),hx=.3,hy=-.6*u,brow=1.3,talk=.3*(1-u),lid=0,pup=7,L=(-130,-190),R_=(130,-190),sad=.6); guy('wil',880,1590,1.1,look=(-.8,.1),hx=-.5,grin=1,lid=.2,brow=.8,L=(-120,-210),R_=(40,-640) if t>.6 else (110,-300),br=70); env(330,1480+60*eo(t/.4),.9,20*eo(t/.3))
# ================================================================= today
@shot(at_('i1',None,-.09))
def s52(t,d,T):
    with cam(540,960,1.04+.05*t/d):
        grad((90,190,240),(210,240,250),100,1200); [cloud((a+T*30)%1500-200,b,s,WHT,.95) for a,b,s in((200,300,.7),(900,380,.6))]; fi(rr(-900,1380,3000,1000),(120,124,140)); fi(rr(-900,1380,3000,70),(206,206,212)); [fi(rr(-300+i*260-(0),1640,150,20),BUT) for i in range(8)]; [(fi(rr(x-9,1030,18,350),WOD3),ci(x,960,120,(80,176,110)),ci(x+50,1010,80,(64,150,96))) for x in(40,1060)]
        bankf(540,1390,1.02*(1+.03*wob(t,4,6)),1.,1.,T=T,modern=True)
        x=1500-1900*seg(t,0,d*.95); fi(cv((x-210,1600,1),(x-200,1510),(x-110,1490),(x-60,1410),(x+70,1410),(x+130,1490),(x+220,1520),(x+220,1600,1)),(64,120,220)); fi(pg((x-90,1490),(x-50,1426),(x+60,1426),(x+104,1490)),(190,236,246)); [(ci(x+q*120,1600,46,INK),ci(x+q*120,1600,22,GRY)) for q in(-1,1)]
    tag('TODAY',t-.10)
@shot(at_('i1','and',-.08))
def s53(t,d,T):
    with cam(540,1000,1.08,0,3,T):
        flat(BRK); [[fi(rr(-200+i*150+(j%2)*75,200+j*64,142,56,4),BRK2 if (i*7+j*3)%5==0 else (230,98,66)) for i in range(11)] for j in range(20)]; fi(rr(-900,1440,3000,1000),(190,190,200)); guy('car',380+190*t/d,1570,1.5,run=T*2.0,d=1,hx=.4,look=(.6,0),grin=1,brow=.6,R_=(120,-290),hold=lambda:(fi(rr(-150,-330,110,130,20),(60,76,130)),crate(120,-250,.36,0,None)))
def lobby(T,por=True,pk_=None,**k):
    flat((236,226,214)); [fi(rr(-900+i*190,-900,95,2400),(244,236,226)) for i in range(16)]; fi(rr(-900,1000,3000,24),BRK); fi(rr(-900,1024,3000,1000),(222,206,190))
    por and frame_(300,640,.86,0,lambda:cu('pm',0,30,.95,**k))
@shot(at_('i2',None,-.09))
def s54(t,d,T):
    u=over(t)
    with cam(540,980,1.06+.03*t/d):
        lobby(T,look=(0,0),lid=.4,arms=False); guy('car',760,1640,1.55,look=(-.3,0),hx=-.1,grin=1,brow=.1,talk=M('c',T),L=(-150,-290-20*u),R_=(150,-620),br=50,rot=-3); fi(rr(-900,1400,3000,1200),BRK); fi(rr(-900,1380,3000,36),CRE); crate(480,1382-300*max(0,1-t/.14),1.0,0,None,sq=.15*wob(t-.14,5,8))
@shot(at_('i3',None,-.10))
def s55(t,d,T):
    """the painting remembers"""
    flat((236,226,214)); burst(540,900,(255,190,180),(255,206,196),16,T*.5)
    with cam(540,960,1+.10*over(t),0,12*math.exp(-3*t)+2,T): frame_(540,930,2.0,3*math.sin(t*26)*math.exp(-2*t),lambda:cu('pm',0,-10,1.3,look=(0,0),lid=0,brow=1.7,pup=6,ew=42,talk=max(.25,M('p',T)),L=(-170,-560),R_=(170,-560),bl=-50,br=50))
@shot(e_('i3',.05))
def s56(t,d,T):
    """she looks at the wall"""
    with cam(480,900,1.12+.04*t): lobby(T,look=(.9,.2),hx=.4,lid=0,brow=1.6,pup=6,arms=False); guy('car',790,1640,1.55,look=(-.9,-.5),hx=-.6,brow=.3,lid=0,pup=8,L=(-130,-240),R_=(120,-210)); fi(rr(-900,1400,3000,1200),BRK); fi(rr(-900,1380,3000,36),CRE); crate(480,1382,1.0,0,None)
@shot(at_('i4',None,-.09))
def s57(t,d,T):
    burst(540,950,(90,170,230),(112,186,240),16,T*.2)
    with cam(540,960,1+.08*over(t)): cu('car',540,890,2.15,look=(-.3,0),hx=-.1,grin=.8,lid=0,brow=.1,talk=M('c',T),L=(-150,-210),R_=(120,-250-20*over(t)),hold=lambda:crate(70,-262-20*over(t),.55,4,None))
@shot(e_('i4',.02))
def s58(t,d,T):
    """relief"""
    u=eo((t-.08)/.35); f=sp(t-.5,1.2,3) if t>.5 else 0
    flat((236,226,214)); [fi(rr(-900+i*190,-900,95,3400),(244,236,226)) for i in range(16)]
    with cam(540,960,1.0+.03*t): frame_(540,930,1.95,14*f,lambda:cu('pm',0,0+26*u,1.3,look=(0,.2),lid=lerp(0,.75,u),brow=lerp(1.6,.5,u),grin=.64*u,pup=9,L=(-120,-200),R_=(lerp(150,66,u),lerp(-500,-640,u)),br=50,hold=None)); ci(540,300,16,WOD3)
NOCAP=('e6','d4','a5')
SH.sort(key=lambda q:q[0])
# ---------------------------------------------------------------- words on screen
def big(s,y,t,col,edge=INK,z0=190):
    if t<=0: return
    z=min(z0,fit(s,930,'bowl')); m=tw(s,z,'bowl'); u=over(t)
    with at(540,y+z*.35,u,-3): f=F('bowl',z); k=pk.c; k.drawString(s,-m/2+7,9,f,ST(edge,z*.16)); k.drawString(s,-m/2,0,f,ST(edge,z*.16)); k.drawString(s,-m/2,0,f,P(col))
def tag(s,t):
    if t>0:
        with at(520,310,over(t)*min(1,800/tw(s,110,'bowl')),-3): m=tw(s,110,'bowl'); fi(rr(-m/2-40,-96,m+80,140,20),BUT); tx(s,0,18,110,PLUM,'bowl')
def caps():
    o=[]
    for k,(a,b,x) in K.items():
        x=x.replace('nineteen sixteen','1916').replace('Fifteen hundred','1,500').replace('four hundred','400').replace('Fifty pounds','50 pounds').replace('fifty pounds','50 pounds').replace('two hundred','200'); A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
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
    for i,q in enumerate(o): nx=min([a for a,b,x in K.values() if a>q[0]+.01]+[99]); nx=min(nx,o[i+1][0]) if i+1<len(o) else nx; q[1]=min(nx-.07,q[4]+(.04 if q[2].startswith(('whole','building')) else .25))
    return [q for q in o if not q[2].startswith('400 m')]
CAP=caps(); CC=dict(n=WHT,p=(255,178,160),w=(150,240,216),f=(255,206,140),d=(255,214,120),b=(220,200,255),a=(255,196,224),c=(160,222,255))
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
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        front=cv2.imread(sys.argv[5]) if len(sys.argv)>5 else None # YouTube: the cover is the first 3 frames
        for i in range(a,min(b,int(END*24))): p.stdin.write((front if front is not None and i<3 else frame(i)).tobytes())
        p.stdin.close(); p.wait()
