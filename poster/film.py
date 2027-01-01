import sys,json,subprocess,re,soundfile as sf
import pk; from pk import *
SRC='/home/claude/ink/coat/'; _T={k:(a,b,x) for k,a,b,x in json.load(open(SRC+'vo.json'))}; _W=json.load(open(SRC+'words.json')); FPS=30
SEQ=[('m1',.28),('a5',.34),('b4',.24),('b5',.30),('c2',.14),('c3',.22),('c4',.38),('c5',.26),('c6',.42),('d2',.14),('d3',.22),('d4',.26),('d6',.22),('d7',.34),('e7',.34),('f1',.45),('h2',1.5)]
K={}; WD={}; t=.12
for k,p in SEQ:
    a,b,x=_T[k]; K[k]=(t,t+b-a,x); WD[k]=[(re.sub(r'\W','',w[0].lower()),t+w[1]-a) for w in _W if w[3]==k]; t+=b-a+p
END=t; ORD=[k for k,_ in SEQ]
def at_(k,w=None,o=0.,n=0):
    if w is None: return K[k][0]+o
    return [u for q,u in WD[k] if q.startswith(w)][n]+o
_v,_sr=sf.read(SRC+'vo.wav'); VO=np.zeros(int(END*_sr)+_sr//2)
for k,_ in SEQ: a,b,_x=_T[k]; s=_v[int(a*_sr):int(b*_sr)]; i=int(K[k][0]*_sr); VO[i:i+len(s)]+=s
_e=np.sqrt(np.convolve(VO**2,np.ones(960)/960,'same')[::480]); talk=lambda t:float(np.clip(_e[min(len(_e)-1,int(t*50))]/.13,0,1))
# ---- captions: a small paper label
def caps():
    o=[]
    for k,_ in SEQ:
        a,b,x=K[k]; A=x.split(); L=np.cumsum([0]+[len(q)+1 for q in A]); ws=WD[k]; T=[]; j=0
        for i,q in enumerate(A):
            z=re.sub(r'\W','',q.lower()); hit=[m for m in range(j,min(j+4,len(ws))) if ws[m][0]==z]
            if hit: j=hit[0]+1; T.append(ws[hit[0]][1])
            else: T.append(None)
        T[0]=T[0] or a; kn=[(i,u) for i,u in enumerate(T) if u is not None]+[(len(A),b)]
        for i in range(len(A)):
            if T[i] is None: p=[q for q in kn if q[0]<i][-1]; n=[q for q in kn if q[0]>i][0]; T[i]=p[1]+(n[1]-p[1])*(L[i]-L[p[0]])/max(1,L[n[0]]-L[p[0]])
        cur=[]
        for i,q in enumerate(A):
            cur.append(i)
            if sum(len(A[m])+1 for m in cur)>20 or (q[-1] in '.?!,' and sum(len(A[m])+1 for m in cur)>8) or i==len(A)-1: o.append([T[cur[0]],0,' '.join(A[m] for m in cur)]); cur=[]
        o[-1][1]=b+.14
    for i in range(len(o)-1): o[i][1]=o[i][1] or o[i+1][0]
    return o
CAP=caps()
def caption(T):
    for a,b,x in CAP:
        if a<=T<b and x!='fake.':
            z=46; m=tw(x,z,'leagueb'); u=eo((T-a)/.14); y=1452; 
            with at(W/2,y,1,0,.9+.1*u,1): fill(rr(-m/2-26,-44,m+52,66,4),DEEP,.94); tx(x,0,5,z,CREAM,'leagueb')
            return
SC=[]
def sc(a): 
    def d(f): SC.append((a,f)); return f
    return d
bg=lambda q:c_().drawPaint(P(q))
def c_(): return pk.c
# ============================================================ 1 the square
@sc(0)
def s1(t,T):
    """ten soldiers, a red sun, and the man in front"""
    bg(RED); z=1.0+.07*t/3; y0=1330
    with at(W/2,y0,z):
        c_().drawCircle(0,-370,395,P(OCH)); shade(el(0,-370,395),RED,(0,0),(0,-640),.9); rath(0,0,.70,NAVY,OCH)
        gr=R_(-1200,0,2400,1400); fill(gr,CREAM); shade(gr,OCH,(0,900),(0,120),.9)
        for i in range(10): 
            x=(i-4.5)*112; fx=x*1.0; c_().drawPath(pg((fx-26,196),(fx+26,196),(fx*2.3+70,900),(fx*2.3-70,900)),P(NAVY,.26))
        for i in range(10): x=(i-4.5)*112; soldier(x,200,.40,NAVY,BLUE,OCH,face=True,rifle=True)
    u=sp((T-.12)/1.,1.3,6); yy=lerp(2000,1740,cl(u) if u<1 else u); 
    with at(W/2,0): c_().drawPath(pg((-150,1690),(150,1690),(420,2000),(-420,2000)),P(NAVY,.3)); captain(0,yy,1.02,NAVY,BLUE,OCH,RED)
    tx('ONE OF THESE MEN',540,330,fit('ONE OF THESE MEN',900),CREAM); tx('IS A FAKE',540,436,fit('IS A FAKE',640),OCH)
@sc(at_('m1','and',-.06))
def s2(t,T):
    """low angle: the cap hides the face. then the light comes"""
    f=at_('m1','fake',-.12)-at_('m1','and',-.06); on=t>=f; bg(OCH if on else NAVY); z=1+.05*t; sh=0 if not on else 26*math.exp(-9*(t-f))*math.sin((t-f)*70)
    if on:
        u=min(1,(t-f)/.18); [c_().drawPath(pg((540,900),(540+2200*math.cos(a),900+2200*math.sin(a)),(540+2200*math.cos(a+.13),900+2200*math.sin(a+.13))),P(RED)) for a in np.arange(0,6.28,.2618)]
        tx('FAKE',540,500,fit('FAKE',900),CREAM)
    else: fill(R_(0,0,W,H),NAVY); shade(R_(0,0,W,H),BLUE,(0,0),(700,1300),.8); tx('CAPTAIN',540,500,fit('CAPTAIN',940),BLUE) if t>at_('m1','captain',-.1)-at_('m1','and',-.06) else None
    with at(540+sh,1330 if on else 1250,(3.5 if on else 3.7)*z):
        fill(cv((-64,92,1),(-170,128),(-190,300,1),(190,300,1),(170,128),(64,92,1)),NAVY); shade(cv((-64,92,1),(-170,128),(-190,300,1),(190,300,1),(170,128),(64,92,1)),BLUE,(-190,160),(20,200),.9); [fill(rr(q*112-46,112,92,18,9),OCH) for q in(-1,1)]; [c_().drawCircle(q*36,190+i*46,9,P(OCH)) for q in(-1,1) for i in range(3)]; fill(cv((-62,80,1),(62,80,1),(70,122),(0,138),(-70,122)),RED)
        head(0,0,1,'lit' if on else 'dark',look=0 if not on else (1.4 if (t-f)%.9<.45 else -1.4),lid=.1 if on else .3,brow=-1.6 if on else 0,hat=not on)
        if on:
            with at(8,-30-16*min(1,(t-f)/.12),1,-7): cap()
# ============================================================ 2 the coat is real
@sc(at_('a5',None,-.10))
def s3(t,T):
    bg(CREAM); shade(R_(0,0,W,H),OCH,(0,1900),(0,500),.9); c_().drawCircle(540,760,430,P(RED)); a=at_('a5','the',-.1)-SCt()
    with at(540,900,3.0+.05*t):
        fill(cv((-62,92,1),(-165,130),(-196,420,1),(196,420,1),(165,130),(62,92,1)),NAVY); shade(cv((-62,92,1),(-165,130),(-196,420,1),(196,420,1),(165,130),(62,92,1)),BLUE,(-190,160),(20,230),.9); [fill(rr(q*112-46,114,92,18,9),OCH) for q in(-1,1)]; [c_().drawCircle(q*36,196+i*46,9,P(OCH)) for q in(-1,1) for i in range(4)]; fill(cv((-62,82,1),(62,82,1),(70,124),(0,140),(-70,124)),RED)
        head(0,-4,1,'lit',look=-1 if t<a else .9,hat=False,talk=talk(T),brow=.2 if t<a else -1.2,lid=.30)
    u=sp(t-a,1.6,3.2); r=-58*(1-u)
    if t>a:
        with at(900,1195,.84,r+4*math.sin(T*3)): c_().drawLine(0,-150,0,0,ST(NAVY,5)); fill(pg((-96,40),(0,-20),(96,40),(96,230),(-96,230)),OCH); c_().drawCircle(0,26,13,P(NAVY)); tx('REAL',0,130,62,NAVY); tx('USED',0,196,50,RED)
def SCt(): return max(a for a,_ in SC if a<=NOW[0]+1e-6)
NOW=[0]
# ============================================================ 3 nobody looks at the face
def citizen(x,y,s,i,bow):
    col=(RED,BLUE,OCH,NAVY)[i%4]; 
    with at(x,y,s):
        fill(cv((-50,-560,1),(-96,-520),(-110,-20,1),(110,-20,1),(96,-520),(50,-560,1)),col); shade(cv((-50,-560,1),(-96,-520),(-110,-20,1),(110,-20,1),(96,-520),(50,-560,1)),mix(col,DEEP,.55),(120,-200),(0,-240),.9)
        with at(0,-540,1,bow*24): fill(rr(-20,-40,40,60),SKD); fill(cv((-52,-130),(0,-164),(52,-130),(46,-60),(0,-30),(-46,-60)),SKN); fill(skia.Op(cv((-52,-130),(0,-164),(52,-130),(46,-60),(0,-30),(-46,-60)),R_(6,-200,100,200),skia.PathOp.kIntersect_PathOp),SKD)
        h=-44*bow
        with at(70*bow,-690-70*bow+40*bow*bow,1,24*bow): (fill(rr(-44,-96,88,92,6),DEEP),fill(rr(-74,-14,148,16,8),DEEP),fill(rr(-44,-34,88,16),col if col!=NAVY else RED)) if i%2==0 else (fill(cv((-50,0,1),(-48,-56),(0,-80),(48,-56),(50,0,1)),DEEP),fill(rr(-76,-8,152,14,7),DEEP))
        if bow>.02: fill(cv((70,-500),(96,-490),(lerp(110,150,bow),-600-100*bow),(lerp(90,126,bow),-610-110*bow)),col)
@sc(at_('b4',None,-.10))
def s4(t,T):
    b=at_('b4','when',-.1)-SCt(); q=at_('b4','stop',-.15)-SCt(); fz=io(seg(t,q,q+.9)); z=lerp(1,3.1,fz)
    bg(BLUE); x=540+lerp(-620,0,eo(seg(t,b-.35,b+.8)))
    c_().save(); c_().translate(540,760); c_().scale(z,z); c_().translate(-540,-lerp(760,505,fz))
    [fill(R_(-200+i*230,200+60*((i*3)%4),222,1400),mix(BLUE,NAVY,(.35,.6,.45,.7)[i%4])) for i in range(7)]; [fill(R_(-170+i*230+j*66,280+60*((i*3)%4)+k_*130,34,64),mix(BLUE,OCH,.75) if (i*5+j*3+k_)%4==0 else mix(BLUE,NAVY,.2)) for i in range(7) for j in range(3) for k_ in range(6)]
    fill(R_(-400,1380,1900,900),CREAM); shade(R_(-400,1380,1900,900),BLUE,(0,1380),(0,1800),.5)
    for i,cx in enumerate((90,290,790,990)): citizen(cx,1470+40*(i%2),.92,i,io(seg(t,b+.35+.12*i,b+.75+.12*i)))
    hole=t>q-.3
    with at(x,1560-8*abs(math.sin(t*9))*(t<b+.8),1.02):
        captain(0,0,1,NAVY,mix(BLUE,WHT,.25),OCH,RED,leg=math.sin(t*9)*(t<b+.8),face='dark',stash=CREAM if t<q-.05 else None)
    if t>q-.05:
        # the face is a hole: you can see the street through it
        u=eo(seg(t,q,q+.3)); hx,hy=540,1560-968*1.02+22
        with clip(cv(*[(hx+a*1.02*u,hy+d*1.02*u) for a,d in((-70,-26),(0,-34),(70,-26),(74,20),(60,70),(0,96),(-60,70),(-74,20))])): fill(R_(0,0,W,H),SKYB); [c_().drawCircle(hx+a,hy+d,r,P(WHT)) for a,d,r in((-34,10,20),(-10,2,26),(20,12,18))]; c_().drawPath(cv((hx+20,hy+52),(hx+32,hy+44),(hx+40,hy+52),(hx+48,hy+44),(hx+60,hy+52),close=False),ST(NAVY,3.5))
        fill(cv((540-82,1560-1000,1),(540,1560-1010),(540+82,1560-1000,1),(540+66,1560-960),(540+4,1560-952),(540-66,1560-962)),(9,11,26))
    c_().restore()
    if t>q+.45: u=eo(seg(t,q+.45,q+.75)); tx('NO FACE',540,400,fit('NO FACE',840)*1.,CREAM,a=u)
# ============================================================ 4 building a captain
@sc(at_('b5',None,-.10))
def s5(t,T):
    S=SCt(); ca=at_('b5','coat',-.12)-S; cp=at_('b5','cap',-.12)-S; pc=at_('b5','and',-.12,1)-S; bt=at_('b5','himself',-.1)-S; cc=at_('b5','captain',-.12)-S
    k=0 if t<ca else 1 if t<pc else 2; bg((OCH,CREAM,RED)[k])
    if k==0:
        for r in range(4):
            y=200+r*360; c_().drawLine(-20,y,1100,y,ST(NAVY,12)); o=(-1)**r*(60*t)
            for i in range(-1,9): x=i*150+o+60*(r%2); q=(NAVY,RED,BLUE,CREAM,SKYB)[(i*2+r*3)%5]; p=cv((x-22,y+26,1),(x-62,y+56),(x-66,y+290,1),(x+66,y+290,1),(x+62,y+56),(x+22,y+26,1)); c_().drawLine(x,y,x,y+30,ST(NAVY,6)); fill(p,q); shade(p,mix(q,DEEP,.6),(x+70,y+200),(x-10,y+180),.9)
        u=eo(seg(t,.15,.7)); fill(R_(0,600,W*u,420),NAVY); tx('SECOND',540,790,fit('SECOND',820),CREAM,a=u); tx('HAND',540,985,fit('HAND',560),OCH,a=u)
    elif k==1:
        fill(R_(0,0,W,H),CREAM); c_().drawCircle(540,900,470,P(OCH)); u=sp(t-ca,1.5,5); y=lerp(-900,1760,min(u,1.03))
        captain_body(540,y,1.25,t)
        if t>cp: v=sp(t-cp,1.7,5); 
        if t>cp:
            with at(540,lerp(-400,1760-968*1.25-10,v),1.25): cap()
        fill(R_(0,1560,W,400),RED) if False else None
    else:
        v=seg(t,pc,cc); pcs=[pc+.15,pc+.5,pc+.85]; beams=0
        [c_().drawPath(pg((540,820),(540+2200*math.cos(a+t*.15),820+2200*math.sin(a+t*.15)),(540+2200*math.cos(a+t*.15+.2),820+2200*math.sin(a+t*.15+.2))),P(mix(RED,DEEP,.16))) for a in np.arange(0,6.28,.4)]
        if t>cc: u=sp(t-cc,2,6); tx('CAPTAIN',540,420,fit('CAPTAIN',960)*min(1.05,u),CREAM)
        done=t>cc; captain(540,1800+(0 if not done else 24*math.exp(-8*(t-cc))*math.sin(40*(t-cc))),1.22,NAVY,BLUE,OCH if t>pcs[1] else NAVY,RED if t>pcs[0] else NAVY,face='dark' if done else 'lit',hat=t>pcs[2],arm='salute' if done else 'down',look=.6*math.sin(t*4))
        for q in pcs:
            if 0<t-q<.22: r=(t-q)/.22; c_().drawCircle(540,1800-(1020,800,1150)[pcs.index(q)]*1.22,60+420*r,ST(CREAM,26*(1-r)))
def captain_body(x,y,s,t):
    c_().save(); c_().clipPath(R_(-50,y-880*s,1200,2000)); captain(x,y,s,NAVY,BLUE,OCH,RED,hem=t*6); c_().restore()
# ============================================================ 5 the order
def row(t,hit,x0=520,n=3):
    for i in range(n): a=hit+.05*i; u=sp(t-a,2.4,8) if t>a else 0; x=x0+(i-(n-1)/2)*330; soldier(x,1800+(1-cl(u))*26,1.14,NAVY,BLUE,OCH,rifle=False,salute=1. if t>a else 0,lean=(1-cl(u))*(4 if i%2 else -3))
@sc(at_('c2',None,-.10))
def s6(t,T):
    S=SCt(); b=at_('c3',None,-.08)-S; bg(CREAM)
    if t<b:
        shade(R_(0,0,W,H),OCH,(0,1900),(0,300),1.); u=sp(t-.05,1.5,6); y=lerp(-500,0,min(u,1.04))
        # one huge arm
        c_().save(); c_().translate(1120,500); c_().rotate(-14+6*(1-min(u,1))); c_().translate(lerp(900,0,min(u,1.03)),0); p=cv((200,-190),(-330,-118,1),(-330,118,1),(200,230)); fill(p,NAVY); shade(p,BLUE,(0,-200),(0,90),.9); fill(rr(-400,-128,86,256,8),OCH); fill(cv((-400,-100,1),(-520,-112),(-580,-60),(-580,90),(-520,110),(-400,100,1)),SKN); fill(rr(-900,-98,400,72,36),SKN); shade(cv((-400,-100,1),(-520,-112),(-580,-60),(-580,90),(-520,110),(-400,100,1)),SKD,(-480,120),(-480,-40),.9); [c_().drawLine(-574,-10+i*40,-490,-10+i*40,ST(SKD,7)) for i in range(3)]; c_().restore()
        [soldier(170+i*250,1720,.86,NAVY,BLUE,OCH,rifle=False) for i in range(4)]
    else: bg(OCH); shade(R_(0,0,W,H),RED,(0,0),(0,1000),1.); row(t,b); u=sp(t-b,2,7); tx('YES, SIR!',540,470,fit('YES, SIR!',940)*min(1.06,u),CREAM)
@sc(at_('c4',None,-.10))
def s7(t,T):
    S=SCt(); z=at_('c4','zero',-.1)-S; nx=K['c5'][0]-.1-S; bg(NAVY)
    if t<z:
        shade(R_(0,0,W,H),BLUE,(540,1900),(540,500),.9); n=7
        for i in range(n): 
            u=sp(t-.1-i*.09,1.8,6)
            if u>0: a=(i*77)%40-20; tx('?',(200,560,880,330,760,190,900)[i],(560,420,640,900,1010,1250,1320)[i],lerp(0,300+60*(i%3),min(1.1,u)) or 1,(RED,OCH,CREAM,BLUE)[i%4]) if t<z-.28-.02*i else None
    else:
        bg(RED); u=sp(t-z,1.5,7); k=min(1.08,u); out=ei(seg(t,nx-.30,nx)); k*=1+14*out
        with at(540,860,k): fill(skia.Op(el(0,0,400,520),el(0,0,190,300),skia.PathOp.kDifference_PathOp),CREAM); shade(skia.Op(el(0,0,400,520),el(0,0,190,300),skia.PathOp.kDifference_PathOp),OCH,(420,300),(-60,100),.9)
        if out>0:
            with clip(el(540,860,190*k,300*k)): N_=NOW[0]; NOW[0]=K['c5'][0]-.1+1e-4; s8(0,T); NOW[0]=N_
        if out<.02: tx('QUESTIONS',540,1620 if False else 1590,76,CREAM)
# ============================================================ 6 from above
def helmtop(x,y,s,col=NAVY,cap_=False,a=0):
    with at(x,y,s): 
        c_().drawPath(pg((0,-40),(40,0),(330,250),(250,330),(0,60)),P(DEEP,.35))
        with at(0,0,1,a): [fill(el(q*62,6,36,26),col) for q in(-1,1)]; fill(el(0,0,80,66),mix(col,DEEP,.35)); [fill(el(q*74,52+10*math.sin(a+q),15,17),SKN) for q in(-1,1)]; 
        if cap_: c_().drawCircle(0,0,66,P(RED)); c_().drawCircle(0,0,54,P(col)); shade(el(0,0,54),BLUE,(-60,-60),(20,20),.9); c_().drawCircle(0,0,9,P(OCH))
        else: c_().drawCircle(0,0,50,P(DEEP)); shade(el(0,0,50),BLUE,(-60,-60),(20,20),1.); c_().drawCircle(0,0,16,P(OCH)); c_().drawCircle(-3,-3,6,P(CREAM))
@sc(at_('c5',None,-.10))
def s8(t,T):
    S=SCt(); a=at_('c5','six',-.15)-S; b=at_('c5','so',-.1)-S; m=at_('c5','army',-.15)-S; bg(CREAM); o=(t*210)%150
    [c_().drawPath(cv((x+(j%2)*75+10,y+o+10),(x+(j%2)*75+140,y+o+10),(x+(j%2)*75+140,y+o+140),(x+(j%2)*75+10,y+o+140)),P(mix(CREAM,OCH,.22))) for j,y in enumerate(range(-300,2000,150)) for x in range(-150,1100,150)] if False else [c_().drawLine(0,y+o,W,y+o,ST(mix(CREAM,OCH,.45),5)) for y in range(-150,2000,150)]
    st=math.sin(t*9)*6; helmtop(730,420,1.35,NAVY,True,st)
    for i in range(10):
        r,q=divmod(i,2); x=620+q*220; y=650+r*178; x0,y0=(1400 if i%2 else -320),y+200
        u=1 if i<4 else eo((t-a-(i-4)*.13)/.5)
        if u>0: helmtop(lerp(x0,x,u),lerp(y0,y,u),1.12,NAVY,False,math.sin(t*9+i%2*3.14)*6)
    if t>m: u=sp(t-m,1.8,6); tx('10',275,1010,330*min(1.06,u),RED)
@sc(at_('c6',None,-.10))
def s9(t,T):
    S=SCt(); b=at_('c6','so',-.1)-S; tr=at_('c6','takes',-.35)-S
    if t<b:
        bg(OCH); fill(R_(0,1180,W,800),CREAM); u=seg(t,.1,.9); 
        # dotted outline of a car that is not there
        p=cv((130,1060,1),(150,800),(270,760,1),(300,900,1),(440,900,1),(470,780),(590,770,1),(600,930,1),(660,930,1),(700,820,1),(930,820,1),(950,1060,1)); d=ST(NAVY,13); d.setPathEffect(skia.DashPathEffect.Make([34,26],t*60)); c_().drawPath(p,d); [c_().drawCircle(x,1080,118,d) for x in(300,790)]; c_().drawLine(640,930,580,690,d); c_().drawPath(el(576,682,70,20),d)
        tx('NO CAR',540,520,fit('NO CAR',900)*min(1.05,sp(t-(at_('c6','car',-.1)-S),2,6)) or 1,NAVY) if t>at_('c6','car',-.1)-S else None
    elif t<tr:
        bg(NAVY); shade(R_(0,0,W,H),RED,(0,1900),(0,700),1.); g=math.sin((t-b)*8.4)
        for r,(y,s,n) in enumerate(((1180,.52,7),(1380,.70,6),(1700,1.0,4))): [soldier(540+(i-(n-1)/2)*s*330,y+10*abs(g),s,mix(NAVY,BLUE,.55-.25*r),SKYB,OCH,leg=g*(1 if i%2 else 1),arm=g,face=True) for i in range(n)]
        u=eo(seg(t,b+.1,b+.4)); tx('TERRIFYING',540,420,fit('TERRIFYING',960),CREAM,a=u)
    else:
        v=t-tr; bg(SKYB); shade(R_(0,0,W,H),CREAM,(0,1300),(0,300),.9); c_().drawCircle(230,690,120,P(CREAM)); fill(R_(0,1290,W,700),NAVY); shade(R_(0,1290,W,700),BLUE,(0,1290),(0,1600),.8); fill(R_(0,1284,W,14),OCH)
        x=lerp(60,1900,1-(1-cl(v/2.6))**1.5); 
        for i in range(9): u=((T*.9+i/9)%1); c_().drawCircle(x-130-620*u,640-300*u+30*math.sin(i*2),46+150*u,P(CREAM,.95*(1-u)))
        for q in range(2):
            o=x-560-q*880; fill(rr(o-760,830,840,330,16),(RED,OCH)[q]); shade(rr(o-760,830,840,330,16),DEEP,(0,1200),(0,950),.8); fill(rr(o-790,800,900,44,10),DEEP)
            for i in range(5): 
                w=rr(o-730+i*160,876,126,150,8); fill(w,CREAM)
                with clip(w): soldier(o-667+i*160,1690-4*abs(math.sin(T*12+i)),.78,NAVY,BLUE,OCH,rifle=False,side=0) if not(q==0 and i==4) else captain(o-667+i*160,1735,.78,NAVY,BLUE,OCH,RED)
            [wheel(o-640+i*600,1212,76,T) for i in(0,1)]
        fill(rr(x-470,790,250,400,10),NAVY); fill(rr(x-500,760,310,40,8),DEEP); fill(rr(x-430,840,160,130,6),OCH); b_=rr(x-240,900,420,250,60); fill(b_,NAVY); shade(b_,BLUE,(0,880),(0,1060),1.); fill(pg((x+30,905),(x+10,720),(x-26,680),(x+134,680),(x+98,720),(x+78,905)),DEEP); c_().drawCircle(x+186,1020,34,P(OCH)); c_().drawPath(pg((x+186,1000),(x+900,860),(x+900,1260),(x+186,1040)),P(CREAM,.35)); fill(rr(x-490,1146,690,30),RED); fill(pg((x+190,1170),(x+280,1284),(x+130,1284)),RED)
        [wheel(x-370+i*190,1196,92,T,RED) for i in range(3)]; 
        u=eo(seg(v,at_('c6','train',-.1)-S-tr,at_('c6','train',.15)-S-tr)); tx('BY TRAIN',540,440,fit('BY TRAIN',940),NAVY,a=u)
def wheel(x,y,r,T,col=NAVY): c_().drawCircle(x,y,r,P(DEEP)); c_().drawCircle(x,y,r*.8,P(col if col!=NAVY else BLUE)); [c_().drawLine(x,y,x+r*.8*math.cos(T*7+i*1.047),y+r*.8*math.sin(T*7+i*1.047),ST(DEEP,r*.13)) for i in range(6)]; c_().drawCircle(x,y,r*.2,P(OCH))
# ============================================================ 7 the mayor
@sc(at_('d2',None,-.10))
def s10(t,T):
    """the door opens, and the shadow arrives first"""
    S=SCt(); ar=at_('d3',None,-.1)-S; me=at_('d4',None,-.08)-S; bg(NAVY); shade(R_(0,0,W,H),BLUE,(1080,0),(300,900),.5)
    op=eo(seg(t,.15,.8)); fl=R_(0,1120,W,900); fill(fl,mix(NAVY,DEEP,.5))
    wd=560*op; fill(pg((540-150*op,1120),(540+150*op,1120),(540+wd*1.25,2000),(540-wd*1.25,2000)),OCH); shade(pg((540-150*op,1120),(540+150*op,1120),(540+wd*1.25,2000),(540-wd*1.25,2000)),RED,(540,2000),(540,1250),.9)
    fill(R_(380,470,320,650),DEEP); fill(R_(540-150*op,484,300*op,636),OCH)
    if op>.05:
        with clip(R_(540-150*op,484,300*op,636)): captain(540,1128,.53+.03*min(t,1.6),NAVY,BLUE,OCH,RED,arm='point' if t>ar else 'down',point=min(1.03,sp(t-ar,1.6,7)) if t>ar else 0)
        # his shadow on the floor, upside down, growing
        g=eo(seg(t,.3,1.4)); c_().save(); c_().clipPath(fl,True); c_().translate(540,1120); c_().scale(1+.9*g,-1.25*g); p=skia.Paint(); lay=skia.Paint(Color=skia.Color(11,16,38,215),ColorFilter=skia.ColorFilters.Blend(skia.Color(11,16,38),skia.BlendMode.kSrcIn)); c_().saveLayer(None,lay); captain(0,0,.56,DEEP,DEEP,DEEP,DEEP,stash=DEEP); c_().restore(); c_().restore()
    md=t>me; fill(pg((120,1720),(960,1720),(1040,1960),(40,1960)),(120,62,44)) if False else None
    mayor(820,1660,.62 if not md else .62,t,hands=eo(seg(t,ar+.1,ar+.5)),talk=talk(T) if md else 0,eyes=1.6 if t>ar else 1.)
    if t>ar and not md: u=sp(t-ar,2,7); tx('UNDER',540,290,fit('UNDER',700)*min(1.05,u),RED); tx('ARREST',540,440,fit('ARREST',820)*min(1.05,u),CREAM)
    w=at_('d4','what',-.1)-S
    if md: u=sp(t-(me if t<w else w),2.2,7); q='ME?' if t<w else 'WHAT FOR?'; tx(q,540,410,(230 if t<w else fit(q,900))*min(1.06,u),OCH)
# ============================================================ 8 bayonets
@sc(at_('d6',None,-.10))
def s11(t,T):
    S=SCt(); b=at_('d6','captain',-.12)-S; y=at_('d6','bayonets',-.12)-S; ok=at_('d7','very',-.1)-S; dd=K['d7'][0]-S
    hit=t>b; bg(RED if hit else CREAM); shade(R_(0,0,W,H),mix(RED,DEEP,.55) if hit else OCH,(0,1900),(0,500),1.)
    if not hit:
        u=sp(t-(at_('d6','papers',-.1)-S),1.8,6)
        mayor(540,1760,1.28,t,hands=0,eyes=1.); 
        if u>0: 
            with at(840,720,min(1.06,u),8): fill(rr(-150,-200,300,400,4),WHT); shade(rr(-150,-200,300,400,4),SKYB,(160,220),(-40,0),.7); tx('PAPERS',0,-120,62,NAVY,mw=250); [fill(R_(-110,-70+i*42,220-60*(i%2),12),mix(WHT,NAVY,.3)) for i in range(5)]; tx('?',0,180,120,RED)
    else:
        k=1; mayor(540,1690,1.14*k,t,hands=eo(seg(t,b+.3,b+.7)),talk=talk(T) if t>dd else 0,eyes=(1.9 if t<ok else .9))
        n=9
        for i in range(n):
            a=math.radians(lerp(-200,20,i/(n-1))); u=sp(t-b-.25-abs(i-4)*.10,1.7,6)
            if u<=0: continue
            R1=lerp(1900,470+46*(i%2),min(1.03,u)); cx,cy=540,1690-620*1.14
            with at(cx+R1*math.cos(a),cy+R1*math.sin(a),1.15,math.degrees(a)+90): fill(pg((-17,-170),(0,0),(17,-170)) if False else pg((-15,0),(0,210),(15,0)),CREAM); fill(pg((0,0),(0,210),(15,0)),SKYB); fill(R_(-22,-34,44,36),OCH); fill(R_(-15,-1400,30,1370),NAVY); fill(R_(-34,-1400,68,1100),(104,56,40))
        if ok<t: u=sp(t-ok,2,7); fill(R_(0,0,W,540*min(1,eo((t-ok)/.2))),DEEP); tx('VERY GOOD',540,330,fit('VERY GOOD',900)*min(1.05,u),CREAM); tx('PAPERS',540,480,fit('PAPERS',720)*min(1.05,u),OCH)
# ============================================================ 9 one take: he walks out of the uniform
@sc(at_('e7',None,-.10))
def s12(t,T):
    S=SCt(); wt=at_('e7','wait',-.1)-S; hf=at_('e7','half',-.1)-S; wk=K['f1'][0]-.05-S; st=at_('f1','he',-.1)-S; ch=at_('f1','changes',-.15)-S; gn=at_('f1','gone',-.12)-S; e=K['h2'][0]-.1-S
    bg(OCH); shade(R_(0,0,W,H),RED,(0,0),(0,1000),1.)
    if t<wk:
        z=1; c_().drawCircle(540,760,380,P(CREAM)); ang=-math.pi/2+eo(seg(t,hf,hf+.7))*math.pi; 
        if t>hf: c_().drawPath(cv_arc(540,760,380,-90,180*eo(seg(t,hf,hf+.7))),P(RED))
        [c_().drawLine(540+330*math.cos(i*.5236),760+330*math.sin(i*.5236),540+362*math.cos(i*.5236),760+362*math.sin(i*.5236),ST(NAVY,16,1,0)) for i in range(12)]; c_().drawLine(540,760,540+290*math.cos(ang),760+290*math.sin(ang),ST(NAVY,20)); c_().drawLine(540,760,540+190*math.cos(-.6),760+190*math.sin(-.6),ST(NAVY,26)); c_().drawCircle(540,760,26,P(NAVY)); c_().drawPath(el(540,760,394),ST(NAVY,28))
        fill(R_(0,1560,W,400),NAVY); [soldier(150+i*260,1780,.80,NAVY if False else mix(NAVY,BLUE,.35),SKYB,OCH) for i in range(4)]; tx('WAIT HERE',540,300,fit('WAIT HERE',860),CREAM) if t>wt else None
        return
    # side-on street, camera follows
    v=t-wk; xs=v*400; pl=(560+400*(ch-wk+.1),560+400*(gn-wk+.12)); cam=lerp(0,xs-260,io(seg(v,.3,1.5))) if v<1.5 else xs-260; stop=pl[1]-440; cam=min(cam,stop)
    fill(R_(0,1560,W,500),CREAM); shade(R_(0,1560,W,500),OCH,(0,1950),(0,1600),.9); c_().drawCircle(800-cam*.05,690,170,P(CREAM))
    for i in range(18): x=-200+i*250-cam*.45; h=(520,660,440,590)[i%4]; fill(R_(x,1560-h,244,h),mix(RED,NAVY,.45+.12*(i%3))); [fill(R_(x+34+a*70,1560-h+60+b*120,36,62),OCH if (i+a*2+b)%5==0 else mix(RED,NAVY,.75)) for a in range(3) for b in range(int((h-80)//120))]
    [soldier(-60+i*205-cam,1700,.86,mix(NAVY,BLUE,.2),SKYB,OCH) for i in range(4)]
    sx=1180-cam; fill(R_(sx-330,1560-760,660,760),mix(NAVY,DEEP,.3)); shade(R_(sx-330,800,660,760),BLUE,(sx-340,1500),(sx+200,1400),.8); fill(pg((sx-370,806),(sx,620),(sx+370,806)),RED); fill(cv((sx-200,1560,1),(sx-200,1230),(sx,1050),(sx+200,1230),(sx+200,1560,1)),OCH); shade(cv((sx-200,1560,1),(sx-200,1230),(sx,1050),(sx+200,1230),(sx+200,1560,1)),RED,(sx,1560),(sx,1150),.8); fill(R_(sx-290,850,580,120),CREAM); tx('STATION',sx,940,84,NAVY,mw=520)
    w=math.sin(v*9.5); px=700 if False else 620+xs-cam+0; px=xs+560-cam
    wx=xs+560; A=wx<pl[0]; B=pl[0]<=wx<pl[1]+40
    with at(px,1740-10*abs(w),.0 if False else 1.): 
        if A: captain(0,0,1.02,NAVY,BLUE,OCH,RED,leg=w,side=1,bag=True,hem=v*8)
        elif B: civ(0,0,1.02,w)
    for i,x in enumerate(pl): pillar(x-cam,1790,i)
    if v>gn-wk: 
        u=seg(v,gn-wk,gn-wk+.8); cx=pl[1]-cam+120+120*eo(u); 
        with at(cx,1740-60-170*abs(math.cos(u*6.2))*(1-u),.9,300*eo(u)): cap()
        q=sp(v-(gn-wk),2,6); tx('GONE',540,430,fit('GONE',820)*min(1.05,q),CREAM)
def cv_arc(x,y,r,a,s): p=skia.Path(); p.moveTo(x,y); p.arcTo(R(x-r,y-r,2*r,2*r),a,s,False); p.close(); return p
def civ(x,y,s,leg,bag=True,back=False,look=1.):
    """just a man"""
    with at(x,y,s):
        for q,f in((-1,0),(1,1)):
            with at(q*8,-430,1,-leg*q*24): fill(pg((-46,0),(44,0),(28,390),(-28,390)),(92,58,48) if f else (66,42,42)); fill(cv((-32,376,1),(30,376,1),(44,404),(84,430,1),(-36,430,1)),DEEP)
        b=cv((-56,-826,1),(-116,-790),(-122,-640),(-112,-380,1),(112,-380,1),(122,-640),(116,-790),(56,-826,1)); fill(b,(150,92,58)); shade(b,(84,48,40),(140,-500),(-20,-560),.9); fill(pg((-34,-826),(34,-826),(0,-640)),CREAM)
        for q in(-1,1):
            with at(q*104,-780,1,leg*q*20): fill(cv((-28,0),(28,0),(20,210),(16,320,1),(-16,320,1),(-22,210)),(150,92,58) if q<0 else (116,68,50)); fill(el(0,338,18,22),SKN); bag and q>0 and money(0,420,.74)
        head(0,-948,1.,'lit',look=look,hat=False,lid=.25,back=back)
def pillar(x,y,i):
    """advertising column"""
    fill(R_(x-165,y-1130,330,1130),(NAVY,NAVY)[i]); shade(R_(x-165,y-1130,330,1130),BLUE,(x-170,y-500),(x+60,y-500),.9); fill(rr(x-195,y-1170,390,56,8),RED); fill(cv((x-170,y-1168,1),(x-140,y-1250),(x,y-1300),(x+140,y-1250),(x+170,y-1168,1)),NAVY); c_().drawCircle(x,y-1312,20,P(OCH)); fill(R_(x-185,y-60,370,60),DEEP)
    fill(R_(x-120,y-1040,240,330),CREAM); fill(el(x,y-900,84),RED); tx(('HUT','BIER')[i],x,y-740,64,NAVY); fill(R_(x-120,y-660,240,250),OCH); [fill(R_(x-90,y-620+k*52,180-50*(k%2),22),NAVY) for k in range(4)]; fill(R_(x-120,y-370,240,240),SKYB); fill(pg((x-90,y-160),(x,y-340),(x+90,y-160)),NAVY)
# ============================================================ 10 why
@sc(at_('h2',None,-.10))
def s13(t,T):
    S=SCt(); b=at_('h2','because',-.12)-S; n=at_('h2','nobody',-.15)-S; m=at_('h2','man',-.1)-S
    if t<b: bg(NAVY); shade(R_(0,0,W,H),BLUE,(540,1900),(540,600),.9); u=sp(t-.05,1.8,6); tx('WHY',540,820,fit('WHY',900)*min(1.05,u),OCH); tx('?',540,1290,480*min(1.05,sp(t-.45,1.8,6)) if t>.45 else 1,RED); return
    pan=io(seg(t,n,n+.9)); bg(RED); shade(R_(0,0,W,H),mix(RED,DEEP,.5),(0,1900),(0,700),.9)
    c_().save(); c_().translate(0,-1330*pan)
    beam(540,-250,60,1020,1560,CREAM,.6); c_().drawOval(R(150,1480,780,120),P(CREAM,.9)); captain_body(540,1530,1.12,t*.4)
    with at(540,1530-968*1.12-6,1.12): cap()
    for i,(x,y,r) in enumerate(((230,760,0),(850,700,0),(250,1130,0),(840,1120,0))):
        u=sp(t-b-.1-i*.12,1.7,6)
        if u>0: q=-1 if x<540 else 1; xx=lerp(x+q*700,x+14*math.sin(t*3+i),min(1.03,u)); c_().drawLine(xx+q*70,y+70,xx+q*330,y+330,ST(DEEP,44)); c_().drawCircle(xx,y,118,P(WHT,.35)); c_().drawPath(el(xx,y,118),ST(OCH,24)); c_().drawPath(cv((xx-60,y-40),(xx-30,y-72),(xx+10,y-80),close=False),ST(WHT,12))
    fill(R_(-10,1700,1100,2000),CREAM); shade(R_(-10,1700,1100,2000),OCH,(0,2900),(0,1900),.9)
    if t>n-.1:
        x=540; w=math.sin(t*8.5)*(t<m); civ(x+lerp(-260,0,eo(seg(t,n,m))),3090-8*abs(w),.96,w if t<m else .32,look=1. if t<m+.35 else 0.)
        if t>m: u=sp(t-m,2,6); tx('JUST A MAN',540,1890,fit('JUST A MAN',900)*min(1.05,u),NAVY)
    c_().restore()
SC.sort(key=lambda q:q[0])
def raw(T,A,su,cc):
    NOW[0]=T; pk.setc(cc); i=max(j for j,q in enumerate(SC) if q[0]<=T+1e-6); cc.save(); z_=1+.07*(1-eo((T-SC[i][0])/.34)); cc.translate(W/2,H/2); cc.scale(z_,z_); cc.translate(-W/2,-H/2); SC[i][1](T-SC[i][0],T); cc.restore(); caption(T); su.flushAndSubmit()
def frame(T):
    A=np.zeros((H,W,4),np.uint8); su=skia.Surface(A); raw(T,A,su,su.getCanvas()); return finish(A)
def render(part,n,out):
    N=int(END*FPS); a,b=N*part//n,N*(part+1)//n; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait()
def sheet(ts,out,cols=8,w=230):
    I=[]
    for q in ts:
        try: im=frame(q)
        except Exception: import traceback; traceback.print_exc(); im=np.zeros((H,W,3),np.uint8)
        im=cv2.resize(im,(w,int(w*H/W)),interpolation=cv2.INTER_AREA).copy(); cv2.putText(im,f'{q:.1f}',(4,16),0,.5,(0,0,0),3); cv2.putText(im,f'{q:.1f}',(4,16),0,.5,(255,255,255),1); I.append(im)
    while len(I)%cols: I.append(I[0]*0)
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]),cv2.COLOR_RGB2BGR),[1,92])
def mix_(out):
    sys.path.insert(0,'/home/claude/ink'); import importlib.util,scipy.signal as sg
    sp_=importlib.util.spec_from_file_location('cf','/home/claude/ink/coat/film.py'); m=importlib.util.module_from_spec(sp_); sp_.loader.exec_module(m); FX=m.FXS; SR=m.SR; import synth as Y
    v=sg.resample_poly(VO,SR,_sr); N=int(END*SR); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; fx=np.zeros((N,2))
    def put(t,n,g,pan=0.): x=FX[n](); i=max(0,int(t*SR)); x=x[:N-i]*g; fx[i:i+len(x),0]+=x*(1-max(0,pan)); fx[i:i+len(x),1]+=x*(1+min(0,pan))
    Q=[(.0,'boom',.55),(.15,'march',.45),(at_('m1','captain'),'drumm',.5),(at_('m1','fake',-.12),'stampy',.9),(at_('m1','fake',-.1),'shing',.35),(at_('a5','the'),'papr',.5),(at_('b4','when',-.3),'march',.5),(at_('b4','uniform'),'whoosh',.3),(at_('b4','stop'),'whoosh',.5),(at_('b4','stop',.45),'boing',.18),(at_('b5','second'),'whoosh',.45),(at_('b5','coat'),'whoosh',.5),(at_('b5','cap'),'pop',.6),(at_('b5','and',0,1)+.15,'heel',.6),(at_('b5','and',0,1)+.5,'heel',.6),(at_('b5','and',0,1)+.85,'heel',.6),(at_('b5','captain'),'boom',.5),(at_('b5','captain'),'shing',.35),(at_('c2'),'whoosh',.6),(at_('c3'),'heel',.8),(at_('c3',None,.1),'heel',.7),(at_('c4',None,.1),'thuds',.35),(at_('c4','zero'),'boom',.6),(K['c5'][0]-.4,'whoosh',.5),(at_('c5'),'march',.6),(at_('c5','six'),'thuds',.6),(at_('c5','so'),'march',.55),(at_('c5','army'),'drumm',.5),(at_('c6','car'),'stampy',.5),(at_('c6','so'),'march',.7),(at_('c6','takes',-.3),'choo',.8),(at_('c6','train'),'chug',.5),(at_('d2',None,.1),'creak',.5),(at_('d2',None,.5),'boom',.4),(at_('d3'),'drumm',.6),(at_('d4','what'),'boing',.2),(at_('d6','papers'),'papr',.5),(at_('d6','captain',.1),'shing',.5),(at_('d6','captain',.4),'shing',.35),(at_('d6','bayonets'),'heel',.5),(at_('d7','very'),'boing',.18),(at_('e7',None,.2),'ticks',.5),(at_('e7','half'),'ticks',.6),(at_('f1',None,.05),'steps',.5),(at_('f1',None,1.9),'steps',.5),(at_('f1','changes'),'whoosh',.5),(at_('f1','changes',.3),'steps',.4),(at_('f1','gone'),'pop',.7),(at_('f1','gone',.1),'tipx',.3),(at_('h2'),'boom',.45),(at_('h2','because'),'shing',.35),(at_('h2','nobody'),'whoosh',.6),(at_('h2','man'),'heel',.5)]
    [put(t,n,g*.60,(.25,-.25,0)[i%3]) for i,(t,n,g) in enumerate(Q)]; [put(a-.06,'whoosh',.12) for a,_ in SC[1:]]
    e=np.sqrt(sg.sosfiltfilt(sg.butter(1,5,'low',fs=SR,output='sos'),v**2).clip(0)); o=v[:,None]+fx*(1-.5*np.clip(e/.06,0,1))[:,None]; f=np.minimum(1,np.arange(N)[::-1]/(SR*.15))[:,None]; sf.write('/tmp/pm.wav',np.tanh(o*.95)*f,SR); subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/pm.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',out],check=True)
if __name__=='__main__':
    if sys.argv[1]=='sheet': a,b,s=map(float,sys.argv[2:5]); sheet(np.arange(a,min(b,END-.05),s),sys.argv[5])
    elif sys.argv[1]=='mix': mix_('mix.wav')
    elif sys.argv[1]=='len': print(END,[(round(a,1),f.__name__) for a,f in SC])
    else: render(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
