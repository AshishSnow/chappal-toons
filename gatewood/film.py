"""Grandma Gatewood goes for a walk. every shot = function of local time t and length d."""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/gatewood'); from kit import *; import kit
V='/home/claude/ink/gatewood/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92)
END=K['j7'][1]+1.30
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
    s*=1.07; fy-=34; guy(who,x,fy+s*(570-(190-CAST[who].get('lg',190))-(0)),s,**k)
def plain(a,b): flat(a); fi(pg((640,-300),(1400,-300),(1400,2300),(440,2300)),b)



def puffsy(x,y,t,n=5,q=CRE): [ci(x+(i-n/2)*60*(1+t*2),y-20-60*t*(1+i%2),50*max(0,1-t*2.2),q,.9) for i in range(n)]
def route(k,M,u,pts,w=16,c=PK):
    p=skia.Path(); q=[M.xy(*z) for z in pts]; p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; m=skia.PathMeasure(p,False); o=skia.Path(); m.getSegment(0,m.getLength()*cl(u),o,True); k.drawPath(o,ST(WHT,w+14)); k.drawPath(o,ST(c,w)); return m.getPosTan(m.getLength()*cl(u))[0]
AT=[(-84.3,34.5),(-83.5,35.5),(-82,36.3),(-80.4,37.3),(-79,38.2),(-77.7,39.4),(-76,40.6),(-74,41.4),(-73.1,42.8),(-72,43.9),(-70.4,44.9),(-68.9,45.9)]
def eastmap(k,z=1.):
    M,u,c,m=usa(-77.6,38.3,23); flat((120,196,226)); fi(c,(206,196,236)); fi(u,CRE); return M
# ================================================================= 1954, lost
def beamz(x,y,ang,T):
    with at(x,y,1,ang): fi(pg((0,-16),(0,16),(2600,560),(2600,-560)),YEL,.22)
def searchers(T,cx,n=4):
    woods(T,-cx*.6,1,1420,bz=False); [ci((i*211)%1080,140+(i*97)%420,4,CRE) for i in range(26)]; cx>850 and ci(820,300,76,CRE); [(fi(rr(a-cx*.8+1200*0,b,26,18,9),YEL),fi(rr(a+40-cx*.8,b,26,18,9),YEL)) for a,b in((190,1210),(760,1180),(1290,1220),(1500,1190)) if (T*1.3+a*.01)%1.4>.14]
    for i,(w,s_) in enumerate((('r1',1.02),('r2',.98),('r3',1.0),('r4',1.06))): x=240+i*400-cx; y=1600; beamz(x+120*s_,y-300*s_,-8+16*math.sin(T*3+i*1.3),T); guy(w,x,y,s_,look=(.9,0),hx=.4,lid=.05,brow=.9,talk=.7*max(0,math.sin(T*8+i*1.9)),step=.5*math.sin(T*9+i),L=(-90,-250),R_=(150,-300),sq=.015*math.sin(T*9+i),hold=lambda:(fi(rr(110,-318,90,38,8),INK),fi(rr(190,-328,30,58,8),YEL)))
@shot(0)
def s1(t,d,T):
    """a search party. count them"""
    with cam(540,1010,1.06,0): searchers(T,-70+930*(t/d)**1.1)
    tag('MAINE, 1954',t+.3)
@shot(at_('a1','lost',-.12))
def s2(t,d,T):
    """the last one in the line is her, helping"""
    u=eo(t/.5)
    with cam(540,1020,1.10+.05*t/d):
        cx=870+330*u; searchers(T,cx); x=240+4*400-cx; guy('gg',x,1610,1.02,look=(.9,0),hx=.4,brow=.5,step=.5*math.sin(T*9+5),leaf=1,brk=1,talk=.7*max(0,math.sin(T*8+7)),L=(-90,-240),R_=(150,-300),hold=lambda:(fi(rr(110,-318,90,38,8),INK),fi(rr(190,-328,30,58,8),YEL)),back=lambda:sack(-120,-300,.95))
@shot(at_('a2',None,-.09))
def s3(t,d,T):
    burst(540,900,NIG,(66,56,130),14,T*.1)
    with cam(540,960,1+.08*over(t),0,5*math.exp(-6*t),T): cu('r1',540,900,2.25,look=(0,0),lid=0,brow=1.4,pup=7,talk=M('r',T),L=(-170,-300),R_=(170,-300),sq=-.1*wob(t,4,6))
@shot(at_('a3',None,-.10))
def s4(t,d,T):
    """not impressed"""
    flat(YEL); burst(540,900,YEL,(255,234,130),14,0); z=at_('a3','just',-.05)-T+t
    with cam(540,960,1+.05*t/d+.07*over(t-z)*(t>z)): cu('gg',540,930,2.3,look=(0,0) if t<z or t>z+.35 else (.8,0),lid=.3,brow=.1 if t<z else .9,talk=M('g',T),leaf=1,brk=1,L=(-120,-190),R_=(120,-190),grin=.6*(t>d-.16))
@shot(at_('a4',None,-.10))
def s5(t,d,T):
    burst(540,900,NIG,(66,56,130),14,-T*.1)
    with cam(540,960,1+.05*t/d,0,7*math.exp(-6*t),T): 
        for i,(w,x,y,s_) in enumerate((('r2',200,760,1.35),('r3',880,780,1.35),('r4',250,1180,1.5),('r1',800,1170,1.55))): cu(w,x,y,s_,look=(0,.1),lid=.1,brow=-.9,talk=M('r',T)*(1-.15*i),L=(-130,-200),R_=(150,-420-20*math.sin(T*14+i)) if i%2 else (130,-200),br=40)
    title('GO HOME',330,t-.04,YEL,220)
# ================================================================= the plan
@shot(at_('b1',None,-.09))
def s6(t,d,T):
    """a chair, a magazine, an idea"""
    with cam(540,lerp(1100,1010,eo(t/.5)),lerp(1.3,1.08,eo(t/.5))):
        flat(LV); [fi(rr(-900+i*140,-300,64,1700),(200,188,248)) for i in range(22)]; fi(rr(-900,1390,3000,1400),LV2); fi(rr(120,420,240,290,8),WOOD); fi(rr(144,444,192,242,4),SKY1); ridges(T,1700,((0,0,0),)) if 0 else None; fi(cv((150,640),(210,560),(270,620),(330,540),(334,686,1),(146,686,1)),LM2); fi(rr(770,640,26,640),BRN); fi(pg((680,720),(890,720),(840,540),(730,540)),YEL)
        fi(rr(200,900,680,560,90),TG); fi(rr(250,1260,580,160,40),TG2); guy('gh',540,1500,1.25,sit=True,look=(0,.5),hy=.3,lid=.3,brow=.5,L=(-100,-300),R_=(100,-300),bl=-10,br=10,props=lambda:(fi(pg((-130,-360),(0,-330),(130,-360),(130,-180),(0,-150),(-130,-180)),PK2),fi(pg((-112,-340),(-8,-314),(-8,-172),(-112,-196)),(255,140,170)),ci(0,0,0,CRE))); [fi(rr(q,1150,150,290,50),TG2) for q in(150,780)]
    tag('EMMA, 66',t-.1)
@shot(at_('b1','magazine',-.16))
def s7(t,d,T):
    """the magazine"""
    flat(TG); 
    with at(540,880,lerp(.66,.93,over(t)),lerp(-14,-4,over(t))):
        fi(rr(-460,-640,920,1280,16),INK,.25); fi(rr(-480,-660,920,1280,16),CRE); fi(rr(-440,-620,840,760,10),SKY1); pk.c.save(); pk.c.clipPath(rr(-440,-620,840,760,10),True); pk.c.translate(-540,-900); ridges(T,760,((176,214,150),(140,196,130),(110,170,110)),0,.7,None,90); pk.c.restore(); 
        for i,(w,x,s_) in enumerate((('s1',-250,.78),('da',0,.74),('s2',240,.76))): guy(w,x,130,s_,look=(0,0),lid=.1,grin=1,brow=.8,step=.5*math.sin(T*10+i),R_=(150,-560+30*math.sin(T*12+i)),br=30)
        tx('FOR ANYONE',-20,270,120,INK,'bowl',mw=760); tx('IN GOOD HEALTH!',-20,390,120,PK2,'bowl',mw=800); [fi(rr(-420,440+i*42,800-(i==3)*300,16,8),GRY,.6) for i in range(4)]
@shot(at_('b1','hike',-.14))
def s8(t,d,T):
    """fourteen states"""
    k=pk.c
    with cam(540,960,1.05+.06*t/d): M_=eastmap(k); q=route(k,M_,t/(d*.8),AT,20); a=M_.xy(*AT[0]); ci(*a,24,PK); a_=M_.xy(*AT[-1]); u=over(t-d*.5); tx('GEORGIA',a[0]+150,a[1]+110,90,INK,'bowl'); u>0 and star(a_[0],a_[1],60*u,YEL,T); u>0 and tx('MAINE',a_[0]-230,a_[1]-60,100*max(.01,u),INK,'bowl')
@shot(at_('b2',None,-.09))
def s9(t,d,T):
    """mountains behind mountains, one small person"""
    grad(PC,(255,236,200),0,1200); ci(800,560,120,YEL); 
    with cam(540,lerp(1250,960,eo(t/d*1.3)),lerp(1.5,1.,eo(t/d*1.3))): ridges(T,900,pop=t+.25,amp=1.5); guy('gg',300,1400,.66,look=(.5,-.8),hx=.3,hy=-.5,lid=0,brow=1.3,step=0,back=lambda:sack(-120,-300,.95))
    title('2,000 MILES',330,t-.15,PK,210,w=840)
@shot(at_('b3',None,-.09))
def s10(t,d,T):
    """a train window going the wrong way"""
    flat(TG2); fi(rr(-50,1380,1200,800),PK2); fi(rr(90,420,900,820,90),INK); k=pk.c; k.save(); k.clipPath(rr(120,450,840,760,70),True); grad(SKY1,CRE,400,1100); ridges(T,980,((170,214,170),(130,186,140)),0,1.); [tree((i*330-T*1500)%2300-500,1240,.75,LM,LM2) for i in range(7)]; k.restore()
    with cam(540,960,1.03,1.2*math.sin(T*9),3,T): cu('gh',540,980,1.95,look=(.7,.5),hx=.2,lid=.45,brow=.9,sad=1,brk=1,leaf=1,L=(-120,-180),R_=(120,-180))
@shot(at_('b3','tells',-.16))
def s11(t,d,T):
    """a secret"""
    burst(540,900,LV,(204,192,250),14,T*.15); z=d*.3; u=eo((t-z)/.25) if t>z else 0
    with cam(540,960,1+.09*over(t)): cu('gh',540,900,2.35,look=(lerp(-.9,0,u) if t<z else 0,0) if t>.0 else (0,0),lid=.25,brow=-.2+.9*u,grin=0,L=(-120,-190),R_=(14,-470) if t>z-.1 else (130,-200),br=70,props=lambda:t>z-.1 and fi(rr(0,-552,22,80,11),SKIN)); u>0 and [pk.c.drawLine(640+i*40,1010-i*50,680+i*50,990-i*60,ST(WHT,12)) for i in range(0)]
# ================================================================= the kids
def table(x=540,y=1450):
    fi(rr(x-420,y-20,840,44,16),WOOD); [fi(rr(x+q*360-20,y,40,500),WOD2) for q in(-1,1)]
@shot(at_('c1',None,-.09))
def s12(t,d,T):
    """three grown kids and one pie. she is already at the door"""
    with cam(540,1020,1.07+.03*t/d):
        kitchen(T); fi(rr(700,470,320,960,8),BRN2); fi(rr(724,494,272,936,4),(255,240,190)); guy('gh',860,1420,1.0,look=(-.9,0),hx=-.3,lid=.1,grin=.5,brow=.8,L=(-130,-215),R_=(120,-215),back=lambda:sack(100,-330,.9))
        for i,(w,x) in enumerate((('s1',170),('da',400),('s2',620))): m=abs(math.sin(T*15+i*2)); guy(w,x,1640,.98,legs=False,look=(0,.8),hy=.3,lid=.3,talk=.45*m,L=(-90,-240),R_=(40,-330-120*m),br=40)
        table(420,1440); fi(el(420,1420,190,40),CRE); fi(cv((260,1410),(420,1340),(580,1410)),WOOD)
@shot(at_('c2',None,-.10))
def s13(t,d,T):
    """too innocent"""
    burst(540,900,PC,(255,212,180),14,T*.1); z=at_('c2','walk',-.05)-T+t
    with cam(540,960,1+.09*t/d): cu('gh',540,900,2.3,look=(0,0) if t<z else (.9,-.5),lid=.1,brow=1.1,talk=M('g',T),grin=.7*(t>d-.2),L=(-60,-235),R_=(60,-235),tilt=3*math.sin(t*5))
@shot(at_('c3',None,-.10))
def s14(t,d,T):
    """nobody looks up"""
    with cam(540,1050,1.18,0):
        kitchen(T,-400); 
        for i,(w,x) in enumerate((('s1',200),('da',540),('s2',880))): guy(w,x,1600,1.28,legs=False,look=(0,.9),hy=.35,lid=.42,talk=M('k',T) if i==1 else .3*abs(math.sin(T*15+i)),L=(-90,-240) if i!=1 else (-60,-250),R_=(130,-560+40*math.sin(T*22+i)),br=40)
        table(540,1420); fi(el(540,1400,210,42),CRE); fi(cv((380,1392),(540,1320),(700,1392)),WOOD)
@shot(at_('c3',None,.62))
def s14b(t,d,T):
    """the door is already swinging"""
    with cam(540,1000,1.12): kitchen(T,-520); fi(rr(330,420,420,1000,8),BRN2); fi(rr(356,446,368,974,4),SKY1); fi(rr(356,1180,368,240),LM); a=max(.06,abs(math.cos(t*9))*math.exp(-1.2*t)); fi(pg((356,446),(356+368*a,446+50*a),(356+368*a,1420+50*a),(356,1420)),TG); ci(356+330*a,960,16,YEL); puffsy(560,1420,t,6)
# ================================================================= Georgia
@shot(at_('d1',None,-.09))
def s15(t,d,T):
    with cam(540,1010,1.06,0):
        woods(T,-t*260,3); z=over(t-.02)
        with at(800,1450,1.05*z,4*math.exp(-4*t)*math.sin(t*14)): fi(rr(-14,-420,28,420),BRN2); fi(pg((-250,-600),(150,-600),(230,-500),(150,-400),(-250,-400)),YEL); tx('MAINE',-30,-466,110,INK,'bowl',mw=300)
        guy('gg',lerp(-120,380,eo(t/d)),1590,1.25,run=T*2.2,d=1,look=(.7,0),hx=.45,lid=.15,brow=.3,grin=.5,back=lambda:sack(-130,-300,1.0,0))
    tag('GEORGIA, 1955',t-.05)
@shot(at_('d1','tent',-.22))
def s16(t,d,T):
    burst(540,900,AQ,(146,224,230),14,0); z=at_('d1','map',-.06)-T+t
    with cam(540,960,1.02): 
        with at(540,780,over(t),0): tent(0,40,1.5)
        xout(540,620,1.35,t-.16)
        if t>z:
            with at(540,1140,over(t-z),0): mapp(0,0,1.25,-4)
            xout(540,1140,1.1,t-z-.14)
@shot(at_('d1','just',-.08))
def s17(t,d,T):
    """everything she owns for five months"""
    flat(LM); burst(540,960,LM,(192,228,112),16,T*.1); a=[at_('d1',w,-.08)-T+t for w in('sneakers','sack','shower')]
    with cam(540,960,1.0+.02*t):
        if t>a[2]: curt(700,760+(1-over(t-a[2]))*-300,1.35,T,420,560)
        if t>a[0]: 
            with at(0,0): sneak(300,520,1.5*over(t-a[0]),-14,PK); sneak(380,760,1.5*over(t-a[0]-.06),-4,PK)
        if t>a[1]: sack(290,1160,1.7*over(t-a[1]),-6)
def porch(T):
    flat((140,206,190)); [fi(rr(-900,-300+i*74,3000,66),(156,216,200)) for i in range(26)]; fi(rr(620,420,330,900,6),PK2); fi(rr(650,450,270,870,4),(120,26,74)); fi(rr(90,520,300,360,6),CRE); fi(rr(112,542,256,316,4),YEL); fi(rr(230,542,18,316),CRE); fi(rr(-900,1320,3000,60),WOOD); [fi(rr(-900+i*170,1380,160,700),WOD2) for i in range(18)]; [fi(rr(x,-100,60,1500),CRE) for x in(-20,1030)]; fi(rr(-900,200,3000,70),CRE)
def rocker(x,y,s,a,**k):
    with at(x,y,s,a): [pk.c.drawLine(q*150,-20,q*130,-560,ST(WOD2,26)) for q in(-1,1)]; fi(rr(-160,-620,320,90,24),WOOD); [fi(rr(-110+i*64,-540,30,330),WOOD) for i in range(4)]; fi(rr(-180,-230,360,40,12),WOD2); guy('po',0,-10,1.0,sit=True,**k); pk.c.drawPath(cv((-230,-30),(0,24),(230,-30),close=False),ST(WOD2,26))
@shot(at_('d2',None,-.09))
def s18(t,d,T):
    with cam(560,1030,1.08+.04*t/d):
        porch(T); rocker(380,1560,1.28,5*math.sin(T*4),look=(.9,0),hx=.3,lid=.35,brow=.3,talk=M('m',T),L=(-130,-240),R_=(130,-240)); guy('gg',880,1700,1.2,look=(-.9,0),hx=-.35,lid=.15,brow=.3,L=(-110,-210),R_=(110,-210),back=lambda:sack(130,-310,1.))
@shot(at_('d3',None,-.10))
def s19(t,d,T):
    flat(YEL); burst(540,900,YEL,(255,234,130),14,0); cut_=.62
    with cam(540,960,1+.10*over(t)): cu('gg',540,930,2.4,look=(0,0),lid=.28,brow=.1,talk=M('g',T),grin=.7*(t>.5),L=(-120,-190),R_=(120,-190))
@shot(at_('d4',None,-.34))
def s20(t,d,T):
    """his pipe falls out"""
    flat((140,206,190)); burst(540,900,(140,206,190),(160,218,204),14,0); z=.28; 
    with cam(540,960,1+.08*over(t-z)*(t>z),0,6*(t>z)*math.exp(-3*(t-z)) if t>z else 0,T): cu('po',540,900,2.35,look=(0,0),lid=0,pup=6 if t<z else 9,brow=1.6 if t<z else -1.1,talk=.7 if t<z-.05 else M('m',T),L=(-170,-260) if t<z else (-180,-430),R_=(170,-260) if t<z else (190,-420-30*math.sin(T*16)),br=40,bl=-40)
    t>z and title('GO HOME',320,t-z,YEL,220)
@shot(at_('d4',None,.72))
def s21(t,d,T):
    """she is already gone"""
    with cam(540,1030,1.08): 
        porch(T); rocker(300,1560,1.2,3*math.sin(T*4),look=(.95,0),hx=.5,lid=0,brow=1.4,talk=.25); guy('gg',lerp(700,1300,t/d),1730,1.25,run=T*2.2,d=1,look=(.7,0),hx=.45,lid=.2,grin=.6,back=lambda:sack(-130,-300,1.0))
# ================================================================= the trail
def stars_(T,n=40): [ci((i*223)%1080,120+(i*131)%760,3+2*abs(math.sin(T*3+i)),CRE) for i in range(n)]
@shot(at_('e1',None,-.09))
def s22(t,d,T):
    """a bed with a view"""
    woods(T,200,1,1380,bz=False); stars_(T); ci(820,360,110,CRE); ci(862,334,100,(66,56,130)); b=10*math.sin(T*3)
    with cam(455,1060,1.0+.05*t/d):
        [fi(pg((540+q*330,1660),(540+q*380,1660),(540+q*250,1290),(540+q*200,1290)),WOD2) for q in(-1,1)]
        with at(0,0): 
            with at(300,1240,1.0,-90): cu('gh',0,0,1.0,top=True,look=(0,0),lid=1.,brow=.3,grin=0,talk=.25*max(0,math.sin(T*3)),L=(-60,-260),R_=(60,-260),legs=False) if 0 else None
            fi(cv((350,1270),(400,1150-b),(620,1120-b),(820,1170-b*.5),(860,1270)),PK); [fi(rr(420+i*90,1150,26,120),(255,206,222),.5) for i in range(5)]; [sneak(880+q*34,1230-q*12,.5,-92) for q in(1,0)]
            with at(310,1180,1.25,-78): w=86; bunhair()(w,0,0); fi(jaw(w,.9,216),SKIN); [pk.c.drawPath(cv((q*38-26,-140),(q*38,-126),(q*38+26,-140),close=False),ST(INK,9)) for q in(-1,1)]; mouth_(0,0,26,.35+.3*math.sin(T*3),0,0); fi(el(0,-92,18,20),mix(SKIN,SKD,.7))
        fi(rr(110,1265,860,46,10),WOOD); fi(rr(60,1440,960,36,10),WOD2)
        [tx('Z',380+i*70+20*math.sin(T*3+i),1010-i*90-60*((t*.8)%1),60+i*26,YEL,'bowl') for i in range(3)]
        with at(840,1262,.55): fi(el(0,-70,90,76),GRY); ci(0,-170,66,GRY); [fi(pg((q*50-20,-210),(q*50+20,-214),(q*56,-270)),GRY) for q in(-1,1)]; fi(rr(-62,-192,124,40,18),INK); [ci(q*28,-172,13,WHT) for q in(-1,1)]; [ci(q*28-5,-172,6,INK) for q in(-1,1)]; ci(0,-140,10,INK)
@shot(at_('e3',None,-.09))
def s24(t,d,T):
    """it goes up, and up"""
    u=over(t-.15)
    with cam(540,1040,1.06,0,5*(t>.2)*math.exp(-3*t),T): woods(T,-300,0); guy('gg',250,1620,1.12,look=(.8,lerp(.5,-.5,min(1,u))),hx=.4,lid=.02,brow=1.3,L=(-110,-210),R_=(110,-210),back=lambda:sack(-130,-300,1.)); snake(800,1660,1.25,T,look=(-.7,.3),lid=.25,brow=-1,talk=.8*(t>.4),h=260+560*max(0,u),lean=-60,tong=.6+.4*math.sin(T*30))
@shot(at_('e4',None,-.10))
def s25(t,d,T):
    """nose to nose"""
    flat(LM); fi(pg((540,-300),(1400,-300),(1400,2300),(540,2300)),PK); 
    with cam(540,960,1+.05*over(t)): cu('gg',275,960,1.75,look=(.9,0),hx=.25,lid=.3,brow=.5,talk=M('g',T),L=(-100,-190),R_=(100,-190)); snake(830,1900,1.7,T,look=(-.8,0),lid=.25 if t<.5 else .0,brow=-1 if t<.5 else .8,pup=10 if t<.5 else 6,h=600,tong=0 if t>.5 else .8)
@shot(at_('e4',None,.66))
def s26(t,d,T):
    """good manners work on everybody"""
    u=eo(t/.3)
    with cam(540,1040,1.06): woods(T,-300-t*200,0); snake(840,1540,1.0,T,look=(-.2,.6),lid=.4,brow=.9,h=300,sad=1); guy('gg',lerp(330,620,t/d),1680,1.25,run=T*2.0,d=1,look=(.7,0),hx=.45,lid=.25,grin=.7,back=lambda:sack(-130,-300,1.))
# ================================================================= the hurricane
def storm(T,dx=0.):
    grad((70,78,150),(150,170,214),0,1500); [cloud(((a+T*900*(1+.2*i))%1900)-400,b,s_,(92,98,172)) for i,(a,b,s_) in enumerate(((0,260,2.1),(600,420,1.7),(1200,200,2.3),(900,560,1.5)))]; ridges(T,1120,((110,122,190),(88,100,168)),0,.8); fi(rr(-900,1420,3000,1400),(72,112,120)); fi(rr(-900,1420,3000,24),(104,150,150))
def cow(x,y,s,rot):
    with at(x,y,s,rot): fi(rr(-170,-110,340,200,80),CRE); fi(el(-50,-40,60,44),INK); fi(el(90,20,50,40),INK); [fi(rr(-130+i*80,70,34,110,10),CRE) for i in range(4)]; fi(rr(140,-170,150,130,50),CRE); fi(rr(230,-120,90,80,34),(255,180,180)); [ci(a,-130,20,WHT) for a in(186,232)]; [ci(a,-130,9,INK) for a in(188,234)]; [fi(pg((a,-166),(a+26,-166),(a+10,-210)),YEL) for a in(160,230)]; noodle((-170,-40),(-280,-90),30,14,CRE)
@shot(at_('e5',None,-.09))
def s27(t,d,T):
    """everything leaves at once"""
    z=at_('e5','hurricane',-.10)-T+t; a=t>z
    with cam(540,1020,1.05,-2*a,12*a,T):
        storm(T) if a else woods(T,0,3); [tree(x,1450,s_,(70,140,120) if a else (110,178,128),(56,120,110) if a else (84,152,118),BRN2,T*9,(.95+.1*math.sin(T*16+x)) if a else 0) for x,s_ in((60,1.2),(330,.95),(940,1.1))]
        if a: u=t-z; cow(lerp(-300,1500,u/.8),600-160*math.sin(u*3),.75,u*300); 
        guy('gg',620,1640,1.25,rot=-16*a,look=(.2,0) if not a else (-.9,0),hx=-.3*a,lid=0 if a else .2,brow=1.2*a,L=(-110,-210),R_=(40,-600) if a else (110,-210),br=50,back=lambda:sack(-150-60*a,-320-30*a,1.,-60*a))
    a and rain(T,.7,60,4200,62)
@shot(at_('e6',None,-.16))
def s28(t,d,T):
    """POSTER: the calmest person in the storm"""
    flat((62,58,150)); burst(540,1000,(62,58,150),(84,80,182),16,.1); rain(T,.55,34,3400,38,(196,214,255),10,220)
    with cam(540,960,1.0+.05*t/d): cu('gs',540,985,2.55,look=(0,0),lid=.34,brow=-.15,talk=M('g',T),ew=32,pup=13,L=(-110,-170),R_=(110,-170))
    title('HURRICANE?',330,t+.3,YEL,250,w=900)
CAST['gs']['nb']=1
@shot(at_('e6','shower',.12))
def s29(t,d,T):
    """walking through it"""
    with cam(540,1020,1.05,-3,9,T):
        storm(T); [tree(x,1450,s_,(70,140,120),(56,120,110),BRN2,T*9,.95+.1*math.sin(T*16+x)) for x,s_ in((40,1.2),(960,1.1))]
        u=t/d; 
        with at(lerp(1300,-300,u),640+90*math.sin(u*5),.9,-t*420): fi(rr(-250,-30,500,40,8),WOOD); [fi(rr(q*150-20,0,40,190),WOD2) for q in(-1,1)]; fi(rr(-300,80,600,30,8),WOD2)
        guy('gs',lerp(430,600,u),1650,1.5,rot=14,run=T*2.4,d=1,look=(.6,0),hx=.35,lid=.35,brow=-.2,grin=.3)
        duck(lerp(1200,-200,(t*1.3)%1),1180,.5,t*300)
    rain(T,.75,70,4200,62)
# ================================================================= the creek
def creek(T,lv=1400):
    grad((196,206,244),(240,236,250),0,1200); ridges(T,900,((170,180,226),(140,156,206)),0,.8); [tree(i*210-60,1180,.85,(110,178,128),(84,152,118),BRN2,i) for i in range(7)]; fi(rr(-900,1160,3000,200),LM2)
def water(T,y,a=1.,sp_=900):
    fi(cv(*[(x,y+20*math.sin(x*.012+T*9),) for x in range(-700,1900,130)],(2000,y+1400,1),(-800,y+1400,1)),(60,140,190),a); [fi(rr((i*317+T*sp_)%1900-400,y+50+(i%6)*70,160,12,6),(150,210,236)) for i in range(16)]; [ci((i*191+T*sp_)%1800-300,y+4+14*math.sin(T*8+i),22,CRE) for i in range(12)]
@shot(at_('f1',None,-.09))
def s30(t,d,T):
    with cam(540,1040,1.08,0,3,T): creek(T); guy('gg',300,lerp(1420,1440,t/d),1.15,look=(.7,.8),hx=.3,hy=.3,lid=0,brow=1.2,L=(-110,-210),R_=(110,-210),back=lambda:sack(-130,-300,1.)); water(T,lerp(1560,1290,eo(t/d)))
@shot(at_('f1','guys',-.14))
def s31(t,d,T):
    """nobody smiles"""
    flat(DN2); fi(pg((540,-300),(1500,-300),(1500,2300),(420,2300)),PK2)
    with cam(540,lerp(1500,1010,eo(t/.45)),1.10):
        for i,(w,x,s_) in enumerate((('g2',230,1.42),('g3',870,1.42),('g1',550,1.6))): guy(w,x,1760,s_,look=(0,0),lid=.42,brow=-.9,L=(70,-300),R_=(-70,-280),bl=-60,br=60,tilt=(-4,4,0)[i])
@shot(at_('f1','gangs',.30) if at_('f1','carry')-at_('f1','gangs')>.5 else at_('f1','carry',-.30))
def s32(t,d,T):
    """and then"""
    u=eo(t/.3); flat(DN2); fi(pg((540,-300),(1500,-300),(1500,2300),(420,2300)),PK2)
    with cam(540,1010,1.10):
        for i,(w,x,s_) in enumerate((('g2',230,1.42),('g3',870,1.42),('g1',550,1.6))): guy(w,x,1760,s_,look=(0,0),lid=.05,brow=1.1,grin=1,L=(-130,-240),R_=(130,-600+30*math.sin(T*16+i)) if i!=2 else (150,-240),br=40,tilt=(5,-5,0)[i],sq=-.1*wob(t,4,6))
def piggy(x,y,s,T,who='g1',**k):
    """grandma rides"""
    with at(x,y,s): 
        guy('gg',20,-560,.95,legs=False,**{**dict(look=(.6,0),hx=.3,lid=.05,brow=.9,grin=.8,R_=(190,-420),br=30,L=(-60,-200)),**k}); 
        guy(who,0,0,1.2,look=(.7,0),hx=.3,lid=.05,brow=.9,grin=.0,talk=.5,step=.6*math.sin(T*10),L=(-80,-250),R_=(80,-250)); [(noodle((q*70,-470),(q*150,-390),-q*20,44,(250,214,186)),sneak(q*165,-376,.42,20*q,fx=q)) for q in(-1,1)]
@shot(at_('f1','carry',-.06))
def s33(t,d,T):
    with cam(540,1020,1.05,1.5*math.sin(T*8),3,T):
        creek(T); guy('g2',150,1720,1.1,look=(.8,-.2),hx=.3,lid=0,brow=1.2,L=(-150,-560),R_=(150,-580),props=lambda:sack(0,-700,1.,90)); piggy(lerp(440,620,t/d),1750-16*abs(math.sin(T*10)),1.12,T); guy('g3',990,1740,1.05,look=(-.8,-.2),hx=-.3,lid=0,brow=1.2,L=(-160,-460),R_=(140,-560)); water(T,1430)
@shot(at_('f2',None,-.09))
def s34(t,d,T):
    burst(540,900,DN,(104,132,206),14,T*.3)
    with cam(540,960,1+.06*t/d,2*math.sin(T*9),5,T): cu('gg',600,560,1.35,look=(.3,.2),lid=.0,brow=1.2,grin=1,L=(-110,-180),R_=(110,-180)); cu('g1',500,1040,2.0,look=(.1,-.7),hy=-.2,lid=0,brow=1.3,talk=M('q',T),L=(-150,-210),R_=(150,-210)); water(T,1560,.95)
@shot(at_('f3',None,-.10))
def s35(t,d,T):
    """the boss"""
    flat(YEL); burst(540,1000,YEL,(255,234,130),16,T*.3)
    with cam(540,960,1+.08*over(t),2*math.sin(T*11),6,T): noodle((700,1500),(900,820),40,120,(255,206,222)) if 0 else None; cu('gg',470,930,2.2,look=(.5,.1),hx=.15,lid=0,brow=-1.1,talk=max(.1,M('g',T)),L=(-120,-190),R_=(190,-520+40*math.sin(T*18)),br=40)
@shot(at_('f3',None,.72))
def s36(t,d,T):
    """knees up, all of them"""
    with cam(540,1020,1.05,2*math.sin(T*14),5,T):
        creek(T); q=T*3; [guy(w,x,1700-60*abs(math.sin(T*12+i)),1.0,look=(.8,0),hx=.4,lid=0,brow=1.2,talk=.5,run=q+i*.3,d=1) for i,(w,x) in enumerate((('g2',120),('g3',990)))]; piggy(560,1740-70*abs(math.sin(T*12)),1.1,T,talk=.8); water(T,1500); [ci(160+i*110,1480-120*abs(math.sin(T*13+i*1.7)),20,CRE) for i in range(8)]
# ================================================================= 146 days
@shot(at_('h1',None,-.09))
def s37(t,d,T):
    """one, two, three, four, five, six"""
    flat(LM); burst(540,960,LM,(192,228,112),16,0); z=min(6,1+int(t/(d*.78)*6)); C_=((232,70,70),DN,PK,(70,170,150),(150,100,210),TG)
    with cam(540,960,1.02,0,4,T):
        for i in range(z): u=t-i*d*.13; x,y=(300,780)[i%2],0; x=290+(i%2)*500; y=700+(i//2)*290; sneak(x+44,y-44,1.25*over(u-.02),-16+8*(i%3),mix(C_[i],INK,.28)); sneak(x-10,y+10,1.3*over(u+.03),-12+8*(i%3)+20*wob(u,5,6),C_[i],worn=1)
    title(str(z),360,t+.2,PK,280)
@shot(at_('h2',None,-.09))
def s38(t,d,T):
    with cam(540,1030,1.07,0): woods(T,-t*500,2); guy('gg',lerp(380,560,t/d),1610,1.3,run=T*1.8,d=1,look=(.7,0),hx=.45,lid=.45,brow=-.2,brk=1,back=lambda:sack(-130,-300,1.))
    tag('DAY 146',t-.05)
@shot(at_('h2','broken',-.10))
def s39(t,d,T):
    burst(540,900,PC,(255,212,180),14,0)
    with cam(540,960,1+.06*over(t),0,8*math.exp(-9*t),T): cu('gg',540,930,2.5,look=(.2,0),lid=.3,brow=-.5,brk=1,L=(-120,-190),R_=(120,-190),sad=.4)
@shot(at_('h2','bad',-.08))
def s40(t,d,T):
    flat(AQ); fi(rr(-900,1330,3000,1200),(86,170,180)); u=abs(math.sin(t*9))
    with cam(540,1000,1.1,0,6*(u<.3),T): 
        for q,c_ in((0,0),(1,1)): x=340+q*400; y=1330-(120*u if q else 0); noodle((x-40,200),(x-30,y-90),(-40 if q else 0),130,(250,214,186)); sneak(x,y-40,1.7,18*u if q else 0,worn=1); q and fi(rr(x-130,y-250,170,120,30),CRE); q and [pk.c.drawLine(x-124,y-230+i*36,x+34,y-214+i*36,ST(GRY,6)) for i in range(3)]; q and fi(el(x-46,y-180,104,80),(255,130,130),.35)
@shot(at_('h2','last',-.10))
def s41(t,d,T):
    """one more"""
    grad((255,160,140),(255,220,170),0,1500); u=over(t)
    with cam(540,lerp(1180,980,eo(t/d)),lerp(1.25,1.02,eo(t/d))):
        fi(pg((-300,1700),(300,760),(430,640),(560,520),(700,690),(860,780),(1500,1700)),(104,92,170)); fi(pg((560,520),(700,690),(860,780),(1500,1700),(700,1700),(620,900)),(84,74,150)); fi(pg((420,650),(560,520),(700,690),(610,720),(560,680),(500,740)),(160,148,222)); ridges(T,1380,((70,62,134),)); guy('gg',240,1640,.55,look=(.6,-.9),hx=.3,hy=-.5,lid=0,brow=.9,brk=1,back=lambda:sack(-120,-300,.95))
def top_(T,pal=0):
    grad(*(((196,206,238),(232,232,248)),((255,170,130),(255,236,180)))[pal],0,1400); pal and ci(540,820,210,YEL); [cloud((a+T*60)%1700-300,b,s_,CRE) for a,b,s_ in((0,1180,1.7),(500,1260,2.),(1000,1170,1.8),(1400,1250,1.9))]; fi(cv((-900,1700,1),(0,1470),(540,1400),(1100,1480),(2000,1700,1),(2000,3000,1),(-900,3000,1)),(112,104,160)); [fi(el((i*173)%1200-60,1500+(i*59)%380,70,26),(136,128,186)) for i in range(14)]
    fi(rr(790,1060,26,380),BRN2); fi(rr(700,1040,220,130,8),WOOD); tx('KATAHDIN',810,1122,60,INK,'bowl',mw=196)
@shot(e_('h2',-.02))
def s42(t,d,T):
    """nobody there. she signs the book"""
    with cam(540,lerp(1180,1120,t/d),lerp(1.34,1.10,io(t/d))): top_(T); guy('gg',470,1480,.95,look=(.2,.8),hx=.1,hy=.4,lid=.3,brow=.4,brk=1,L=(-60,-250),R_=(50+10*math.sin(T*16),-262),bl=-20,br=20,props=lambda:(fi(rr(-100,-240,170,60,6),YEL),fi(rr(-92,-250,154,16,4),CRE),pk.c.drawLine(44+10*math.sin(T*16),-262,74+10*math.sin(T*16),-330,ST(TG,12)))); [fi(rr((T*900+i*420)%1700-300,700+i*190,240,7,4),WHT,.7) for i in range(4)]
@shot(at_('h3',None,-.10))
def s43(t,d,T):
    burst(540,900,(255,186,140),(255,202,160),14,T*.05); z=at_('h3','done',-.05)-T+t
    with cam(540,960,1+.07*t/d): cu('gg',540,930,2.35,look=(.1,-.3),lid=.12,brow=1.,talk=M('g',T),grin=.5*(t>z),brk=1,wet=.7,L=(-60,-235),R_=(60,-235))
@shot(at_('h3','done',-.04))
def s44(t,d,T):
    u=over(t)
    with cam(540,1040,1.18-.06*u): top_(T,1); guy('gg',470,1480-40*abs(math.sin(t*9))*math.exp(-3*t),1.15,look=(0,-.2),lid=.05,brow=1.1,grin=1,talk=.4,brk=1,L=(-170,-640),R_=(170,-640),bl=30,br=-30); [star(200+i*170,620+(i%2)*130,30*u,CRE,T*2+i) for i in range(5)]
# ================================================================= the press
@shot(at_('i1',None,-.09))
def s45(t,d,T):
    burst(540,900,(150,120,200),(168,140,214),14,T*.1)
    with cam(540,990,1.06,0,4,T):
        for i,(w,x,y) in enumerate((('r_',180,900),('re',540,860),('r_',920,920))): cu(w,x,y-40,1.75 if i!=1 else 1.95,look=(0,.2),lid=.02,brow=1.2,talk=M('p',T) if i==1 else .3*abs(math.sin(T*13+i)),grin=.6*(i!=1),L=(-120,-200),R_=(100,-240))
        fi(rr(-900,1530,3000,900),INK)
        [(noodle((a,1900),(b,1250),0,50,c_),fi(rr(b-34,1130,68,140,30),INK),fi(rr(b-34,1180,68,16),GRY)) for a,b,c_ in((200,330,(96,150,170)),(560,540,(150,120,200)),(900,760,(96,150,170)))]
    [flash(x,y,t-a,.8) for x,y,a in((170,520,.05),(900,560,.4),(520,420,.8))]
@shot(at_('i2',None,-.10))
def s46(t,d,T):
    burst(540,900,PC,(255,212,180),14,0); z=at_('i2','nightmare',-.10)-T+t; a=t>z
    with cam(540,lerp(960,930,a),1.0+.04*t/d+(.22*over(t-z) if a else 0),0,9*a*math.exp(-4*(t-z)) if a else 0,T): cu('gg',540,900,2.2,look=(0,0),lid=.28 if not a else 0,brow=-.3 if not a else -1.2,talk=M('g',T),brk=1,L=(-120,-190),R_=(120,-190)); [(fi(rr(b-40,1290,80,170,36),INK),fi(rr(b-40,1350,80,18),GRY),fi(rr(b-16,1450,32,500),GRY)) for b in(230,540,850)]
@shot(at_('i3',None,-.09))
def s47(t,d,T):
    burst(540,900,(150,120,200),(168,140,214),14,0)
    with cam(540,960,1+.05*t/d): cu('re',540,900,2.2,look=(0,.2),lid=.15,brow=.9,talk=M('p',T),L=(-60,-230),R_=(50+14*math.sin(T*20),-250),bl=-20,br=20,props=lambda:fi(rr(-120,-250,170,120,8),YEL))
@shot(e_('i3',-.06))
def s47b(t,d,T):
    burst(540,900,PC,(255,212,180),14,0); z=.10
    with cam(540,960,1.06): cu('gg',540,930,2.3,look=(0 if t<z else .95,-.1),lid=.2,brow=.1 if t<z else .9,grin=.6*(t>z),brk=1,L=(-120,-190),R_=(120,-190))
@shot(at_('i4',None,-.09))
def s48(t,d,T):
    """same trail, new glasses, same people"""
    with cam(540,1030,1.06,0):
        woods(T,-t*700,0); rocker(lerp(1010,860,t/d),1480,.72,5*math.sin(T*5),look=(-.3,.3),lid=0,brow=1.5,talk=.6,L=(-170,-420),R_=(170,-420)); guy('gg',lerp(180,480,t/d),1680,1.35,run=T*2.6,d=1,look=(.7,0),hx=.45,lid=.12,grin=.8,R_=None,back=lambda:sack(-130,-300,1.))
    tag('1957',t-.05)
# ================================================================= the call
@shot(at_('j1',None,-.09))
def s49(t,d,T):
    z=at_('j1','phone',-.1)-T+t; a=t>z
    with cam(540,980,1.1+.12*over(t-z)*a): kitchen(T,-460); fi(rr(330,520,420,520,20),(255,232,190)); phone(540,820,1.25,(7*math.sin(T*50)) if a else 0,(26*abs(math.sin(T*25))) if a else 0); a and [pk.c.drawPath(cv((540+q*(230+i*56),640-i*20),(540+q*(276+i*60),800),(540+q*(230+i*56),960+i*20),close=False),ST(PK,14)) for q in(-1,1) for i in range(2)]
    tag('1959',t-.05)
@shot(at_('j2',None,-.10))
def s50(t,d,T):
    burst(540,900,(150,206,200),(170,218,212),14,T*.1)
    with cam(540,960,1+.06*t/d): cu('da',560,900,2.2,look=(-.3,-.1),lid=.1,brow=.8,talk=M('k',T),L=(-122,-440),R_=(130,-200),bl=60); handset(318,900,1.5,14)
def boothg(T,**k):
    def f(): guy('gg',0,-30,1.1,**{**dict(legs=False,look=(.2,0),lid=.2,brow=.6,L=(-130,-420),R_=(100,-200),bl=70),**k}); handset(-128,-470,.72,10)
    return f
def street(T):
    grad((255,150,120),(255,220,160),0,1400); [house_(x,1470,w,h,c_,T,i) for i,(x,w,h,c_) in enumerate(((-120,230,560,(150,110,190)),(120,200,420,(190,130,200)),(760,220,500,(170,110,180)),(960,240,640,(140,100,186))))]; fi(rr(-900,1470,3000,1400),(150,136,190)); fi(rr(-900,1470,3000,30),(190,178,222))
@shot(at_('j3',None,-.12))
def s51(t,d,T):
    """very far away"""
    with cam(540,lerp(1000,1020,t),1.16+.05*t): street(T); booth(T,540,1710,.92,boothg(T,talk=M('g',T)))
    title('OREGON',330,t-.10,YEL,230,w=800)
@shot(at_('j4',None,-.10))
def s52(t,d,T):
    """a dotted line across half a country"""
    k=pk.c; M_,u_,c_,m_=usa(-109.2,41.5,36)
    OT=[(-94.4,39.1),(-96.6,40.2),(-98.9,40.7),(-103.5,41.7),(-106.3,42.8),(-108.9,42.4),(-111.6,42.6),(-114.5,42.7),(-117,43.9),(-118.8,45.5),(-121.2,45.6),(-122.6,45.5)]
    with cam(540,960,1.03+.04*t/d): flat((120,196,226)); fi(c_,(206,196,236)); fi(m_,(206,196,236)); fi(u_,CRE); q=route(k,M_,t/(d*.72),OT,20); a=M_.xy(*OT[0]); b=M_.xy(*OT[-1]); ci(*a,24,PK); tx('MISSOURI',a[0]-215,a[1]+120,84,INK,'bowl'); guy('gg',q.x(),q.y()-8,.42,run=T*3,d=-1,look=(-.7,0),hx=-.45,lid=.1,grin=.6); z=over(t-d*.70); z>0 and tx('OREGON',b[0]+330,b[1]-190,104*z,PK2,'bowl')
@shot(at_('j5',None,-.10))
def s53(t,d,T):
    burst(540,900,TG,(255,146,88),16,T*.3)
    with cam(540,960,1+.09*over(t),0,7,T): cu('da',560,900,2.4,look=(0,-.1),lid=0,brow=1.5,pup=7,talk=max(.2,M('k',T)),L=(-122,-440),R_=(190,-470),bl=60,br=40); handset(296,900,1.6,14)
@shot(at_('j6',None,-.11))
def s54(t,d,T):
    flat(YEL); burst(540,900,YEL,(255,234,130),14,0)
    with cam(540,960,1+.05*over(t)): cu('gg',560,930,2.35,look=(0,0),lid=.3,brow=.1,talk=M('g',T),L=(-126,-440),R_=(120,-190),bl=60); handset(308,930,1.5,14)
@shot(at_('j7',None,-.10))
def s55(t,d,T):
    """click. and off she goes"""
    z=K['j7'][1]-K['j7'][0]+.18; a=t>z
    if not a:
        flat(YEL); burst(540,900,YEL,(255,234,130),14,0)
        with cam(540,960,1.05+.05*t/z): cu('gg',560,930,2.35,look=(0,0) if t<z-.5 else (.6,-.2),lid=.15,brow=.8,talk=M('g',T),grin=.9*(t>z-.25),L=(-126,-440),R_=(120,-190),bl=60); handset(308,930,1.5,14)
    else:
        u=t-z
        with cam(540,1020,1.06+.03*u):
            street(T); booth(T,370,1640,.94,lambda:handset(-60+40*math.sin(u*7),-380,.7,20*math.sin(u*7))); guy('gg',lerp(540,800,u/1.25),1740,1.3,run=T*2.0,d=1,look=(.7,0),hx=.45,lid=.15,grin=.8,back=lambda:sack(-130,-300,1.))
NOCAP=('j3',)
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
        x=x.replace('two thousand','2,000').replace('sixty-six','66').replace('one hundred forty-six','146'); A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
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
            n=sum(len(A[i])+1 for i in s); c_=max(1,math.ceil(n/19)); tgt=n/c_; g=[]; acc=0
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
CAP=caps(); CC=dict(n=WHT,g=(255,190,214),r=(255,224,130),k=(255,214,150),m=(200,236,140),q=(150,214,255),p=(214,200,255))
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
