"""cartoon-modern kit: flat shapes, no outlines, rubber bodies"""
import sys; sys.path[:0]=['/home/claude/ink/poster']
import pk; from pk import *
INK=(30,24,44); CR=(255,243,218); MUS=(247,186,54); TEAL=(36,160,156); COR=(243,98,74); SKY=(134,210,236); PINE=(24,98,84); PIN2=(40,134,102); BR=(160,88,48); BRD=(112,56,36); BEL=(232,172,112); TAIL=(74,42,50); PINK=(248,158,178); GRASS=(150,196,84); WD=(222,160,90); WDD=(178,112,58); SKIN=(250,194,150); GRN=(58,122,84); PUR=(104,84,160); NIGHT=(40,44,92)
C=lambda:pk.c
CLK=[0.]; SHD=[0]
fi=lambda p,q,a=1.:pk.c.drawPath(p,P(q,a))
ci=lambda x,y,r,q,a=1.:pk.c.drawCircle(x,y,r,P(q,a))
def line(q,col,w,close=False): pk.c.drawPath(cv(*q,close=close) if len(q)>2 else _ln(q),ST(col,w))
def _ln(q): p=skia.Path(); p.moveTo(*q[0]); p.lineTo(*q[1]); return p
def noodle(a,b,bend,w,col,w2=None):
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; p=skia.Path(); p.moveTo(*a); p.quadTo(mx-dy/L*bend,my+dx/L*bend,*b); pk.c.drawPath(p,ST(col,w))
def wob(t,f=3.,d=6.): return math.exp(-d*t)*math.sin(2*math.pi*f*t) if t>0 else 0.
def over(x): return sp(x,1.5,7) # spring 0->1 in seconds
def beaver(x,y,s=1.,rot=0.,sq=0.,look=(0,0),lid=.35,lidb=0.,talk=0.,brow=0.,L=(-120,-120),R_=(120,-120),run=None,tail=0.,gog=None,col=BR,dark=BRD,hx=0.,hy=0.,fx=1,old=True,lash=False,cheek=0.,feet=True,bow=None,belly=True,arms=True,pup=13,ew=33,bendL=26,bendR=-26,smile=0.,sx=1.):
    """feet at x,y ; 430 tall. sq>0 squash, <0 stretch. look -1..1, hx/hy head turn -1..1, run = time for wheel legs"""
    u=(CLK[0]+.37*(int(x)%7))%2.6
    if u<.13 and lid<.8 and talk<.5: lid=max(lid,1-abs(u-.065)/.065*.35)
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot); k.scale(s*fx*(1+sq*.8)*sx,s*(1-sq)*(1+.007*math.sin(CLK[0]*5+x)))
    if SHD[0] and feet and run is None and abs(rot)<12: fi(el(0,4,150,20),INK,.20)
    with at(-60,-70,1,-38+tail): # tail
        p=cv((-26,20),(-70,-40),(-150,-62),(-212,-30),(-212,34),(-150,66),(-66,44)); fi(p,TAIL); k.save(); k.clipPath(p,True); [k.drawLine(-230+i*30,-80,-170+i*30,90,ST((120,76,84),4)) for i in range(8)]; [k.drawLine(-170+i*30,-80,-230+i*30,90,ST((120,76,84),4)) for i in range(8)]; k.restore()
    if run is not None:
        for q in(-1,1):
            for i in range(4): a=run*46+i*1.57+q; ex,ey=q*58+math.cos(a)*44,-14+math.sin(a)*30; fi(el(ex,ey,34,16),dark,.95)
            k.drawPath(el(q*58,-14,52,36),ST(dark,9,.5))
    elif feet: [fi(cv((q*26,-20),(q*70,-28),(q*112,-4),(q*100,14),(q*40,14)),dark) for q in(-1,1)]
    [(ci(q*74,-392,28,col),ci(q*74+hx*6,-390,15,PINK)) for q in(-1,1)]
    b=cv((-72,-402),(0,-430),(72,-402),(104,-300),(126,-130),(98,-18),(0,2),(-98,-18),(-126,-130),(-104,-300)); fi(b,col)
    k.save(); k.clipPath(b,True); belly and fi(el(hx*18,-92,80,104),BEL); [line([(-118+hx*0,-180+i*40),(-96,-168+i*40),(-112,-160+i*40)],dark,6) for i in range(3)]; k.restore()
    ox,oy=hx*34,hy*20
    for q in(-1,1): # eyes
        cx,cy=q*37+ox,-346+oy; w=ew; fi(el(cx,cy,w,w*1.08),CR); k.save(); k.clipPath(el(cx,cy,w,w*1.08),True); ci(cx+look[0]*15,cy+look[1]*15,pup,INK); ci(cx+look[0]*15+4,cy+look[1]*15-5,pup*.3,CR); lv=max(0,min(1,lid)); fi(rr(cx-50,cy-w*1.1-60,100,60+w*2.2*lv),mix(col,dark,.55)); lidb and fi(rr(cx-50,cy+w*1.1-w*2.2*lidb,100,90),mix(col,dark,.4)); k.restore()
        lash and [k.drawLine(cx+q*(w-6),cy-10-i*9,cx+q*(w+16),cy-20-i*15,ST(INK,5)) for i in range(2)]
        bx=(178,160,150) if old else dark; h=-400+oy-max(0,brow)*16; k.drawLine(cx-q*22,h+(-brow*-14 if brow<0 else -brow*10)*1.,cx+q*26,h+(brow*-0)+(8 if brow>=0 else -4),ST(bx,15 if old else 9))
    my=-268+oy; mo=talk
    if mo>.04: fi(cv((ox-34,my+14),(ox+34,my+14),(ox+30,my+40+52*mo),(ox,my+50+62*mo),(ox-30,my+40+52*mo)),(96,24,40)); fi(el(ox,my+40+48*mo,18,9+8*mo),COR)
    if mo<=.04 or smile: 0
    fi(rr(ox-20,my+18,19,46,5),WHT); fi(rr(ox+1,my+18,19,46,5),WHT)
    ch=1+cheek; [fi(el(ox+q*36*ch,my+cheek*q*6,46*ch,36),BEL) for q in(-1,1)]; [[ci(ox+q*(40+i*13),my+4+(i%2)*10,3.2,dark) for i in range(3)] for q in(-1,1)]
    fi(cv((ox-36,my-38),(ox,my-48),(ox+36,my-38),(ox+14,my-12),(ox-14,my-12)),INK); fi(el(ox-10,my-36,9,5),(120,110,140))
    if smile>0: [line([(ox+q*58,my+26),(ox+q*78,my+14),(ox+q*88,my-4)],dark,6*smile) for q in(-1,1)]
    if gog is not None: # 0 up on the forehead, 1 on the eyes
        gy=lerp(-404,-346,gog)+oy; k.drawPath(cv((-88,gy+6),(ox,gy-4),(88,gy+6),close=False),ST(INK,15))
        for q in(-1,1): ci(q*38+ox,gy,37,INK); ci(q*38+ox,gy,28,MUS if gog<.5 else (90,190,210),1 if gog<.5 else .92); fi(el(q*38+ox-9,gy-10,9,6),WHT)
    if bow: [fi(pg((70,-420),(70+q*44,-452),(70+q*44,-392)),bow) for q in(-1,1)]; ci(70,-421,13,CR)
    if arms:
        for h,q,bd in((L,-1,bendL),(R_,1,bendR)): noodle((q*94,-216),h,bd,34,dark); ci(h[0],h[1],24,dark)
    k.restore()
def elmo(x,y,s=1.,rot=0.,sq=0.,look=(0,0),talk=0.,brow=0.,L=(-230,-420),R_=(230,-420),lid=.1,fx=1,hat=0.,hx=0.,step=None,legs=True,ew=26,grin=0.,bL=40,bR=-40,pup=9):
    """feet at x,y ; 1000 tall"""
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot); k.scale(s*fx*(1+sq*.7),s*(1-sq))
    if legs:
        for q in(-1,1): a=(step*q if step is not None else 0); noodle((q*48,-400),(q*62+a*90,-26-abs(a)*20),-q*10,58,(196,160,104)); fi(rr(q*62+a*90-34+q*18-8,-40,84,44,20),BRD)
    t=cv((-96,-720),(0,-742),(96,-720),(112,-560),(92,-370),(0,-358),(-92,-370),(-112,-560)); fi(t,GRN); fi(pg((-34,-735),(34,-735),(0,-610)),CR); fi(pg((-12,-720),(12,-720),(18,-560),(0,-530),(-18,-560)),COR); fi(rr(-98,-420,196,30),BRD); fi(rr(-22,-426,44,42,6),MUS); fi(rr(40,-640,46,50,6),mix(GRN,INK,.25)); ci(-62,-640,18,MUS)
    with at(0,-742,1,0):
        fi(rr(-26,-40,52,60),mix(SKIN,COR,.3)); f=cv((-66,-240),(0,-256),(66,-240),(74,-130),(56,-34),(0,-8),(-56,-34),(-74,-130)); fi(f,SKIN); [ci(q*74,-136,17,mix(SKIN,COR,.25)) for q in(-1,1)]; o=hx*26
        for q in(-1,1):
            cx,cy=q*30+o,-170; fi(el(cx,cy,ew,ew*1.15),WHT); k.save(); k.clipPath(el(cx,cy,ew,ew*1.15),True); ci(cx+look[0]*12,cy+look[1]*12,pup,INK); fi(rr(cx-40,cy-ew*1.2-50,80,50+ew*2.4*lid),mix(SKIN,COR,.35)); k.restore(); k.drawLine(cx-q*20,-206-brow*10+(-brow*6),cx+q*24,-206-brow*12+4,ST((150,66,34),12))
        if talk>.04 or grin: m=max(talk,grin*.5); fi(cv((o-38-16*grin,-82),(o,-88),(o+38+16*grin,-82),(o+26,-62+44*m),(o,-54+54*m),(o-26,-62+44*m)),(96,24,40)); fi(rr(o-30-8*grin,-84,60+16*grin,13,4),WHT)
        fi(cv((o-4,-104),(o+42,-112),(o+78,-76),(o+40,-78),(o,-86),(o-40,-78),(o-78,-76),(o-42,-112)),(150,66,34)); fi(el(o+4+hx*14,-128,27,34),mix(SKIN,COR,.42))
        with at(0,-226-hat,1,-hat*.12): fi(el(0,0,142,24),(150,104,62)); fi(cv((-74,-6),(-64,-86),(-26,-122),(0,-104),(26,-122),(64,-86),(74,-6)),(176,126,76)); fi(rr(-72,-26,144,20),BRD)
    for h,q,bd in((L,-1,bL),(R_,1,bR)): noodle((q*92,-690),h,bd,44,mix(GRN,INK,.14)); ci(h[0],h[1],31,SKIN)
    k.restore()
def box(x,y,s=1.,o=0.,front=True,back=True,rot=0.,w=300,h=190,label=True):
    """crate, y = floor. o 0 closed .. 1 flat open"""
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot); k.scale(s,s)
    if back:
        fi(rr(-w/2,-h*(1-o)-4*o-6,w,h*(1-o)+10,6),WDD)
        for q in(-1,1):
            with at(q*w/2,0,1,q*92*o): fi(rr(-10 if q<0 else -8,-h,18,h,4),WDD)
    if front:
        with at(0,0):
            hh=h*(1-o)+26*o; [fi(rr(-w/2,-hh+i*hh/3+2,w,hh/3-5,5),mix(WD,WDD,.15*(i%2))) for i in range(3)]; [fi(rr(q*(w/2-22)-9,-hh,18,hh,3),WDD) for q in(-1,1)]; label and o<.3 and tx('IDAHO',0,-h*.38,46,BRD,'bowl')
    k.restore()
def chute(x,y,s=1.,o=1.,rot=0.,cols=(COR,CR),anchor=(0,300),tt=0.):
    """canopy; anchor = where cords meet relative"""
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot); k.scale(s,s); w=250*o; h=190*(1.25-.25*o); n=6
    [k.drawLine(-w+2*w*i/n,0,anchor[0],anchor[1],ST(INK,4,.75)) for i in range(n+1)]
    for i in range(n):
        a,b=-w+2*w*i/n,-w+2*w*(i+1)/n; p=skia.Path(); p.moveTo(a,0); p.cubicTo(a*1.02,-h*.72,a*.55,-h*1.15,0,-h*1.2); p.cubicTo(b*.55,-h*1.15,b*1.02,-h*.72,b,0); p.quadTo((a+b)/2,-34-6*math.sin(tt*9+i),a,0); fi(p,cols[i%2])
    k.restore()
def plane(x,y,s=1.,rot=0.,T=0.,door=None,fx=1,sq=0.):
    """side view flying right, 900 wide"""
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot+1.2*math.sin(T*7)); k.scale(s*fx*(1+sq),s*(1-sq))
    fi(pg((-430,-60),(-500,-250),(-400,-250),(-290,-90)),COR); b=cv((-470,-50),(-250,-120),(60,-150),(260,-120),(390,-40),(400,40),(300,100),(0,120),(-260,60)); fi(b,MUS); k.save(); k.clipPath(b,True); fi(rr(-520,20,1000,120),COR); k.restore()
    fi(cv((180,-132),(250,-122),(310,-62),(190,-50)),SKY); [ci(-170+i*76,-50,24,SKY) for i in range(3)]; fi(rr(70,-90,104,176,16),INK)
    fi(cv((-90,40),(120,30),(150,66),(-60,210),(-160,210)),mix(COR,INK,.18)); fi(rr(-440,-76,170,30,12),mix(COR,INK,.18)); ci(408,0,34,INK)
    a=T*40; [fi(el(414,0,10+abs(math.cos(a+i*1.3))*12,170),CR,.32) for i in range(3)]; k.restore()
def pine(x,y,s=1.,q=PINE,lean=0.,t2=PIN2):
    with at(x,y,s,lean): fi(rr(-16,-90,32,92),BRD); [(fi(pg((-120+i*22,-70-i*95),(120-i*22,-70-i*95),(0,-250-i*95)),q),fi(pg((0,-70-i*95),(120-i*22,-70-i*95),(0,-250-i*95)),t2)) for i in range(3)]
def cloud(x,y,s=1.,q=CR,a=1.): 
    with at(x,y,s): [fi(el(u,v,r,r*.72),q,a) for u,v,r in((-90,10,70),(-10,-24,92),(86,6,76),(0,26,130))]
def grad(a,b,y0=0,y1=1920): pk.c.drawRect(R(-900,-900,2900,3800),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[skia.Color(*map(int,a)),skia.Color(*map(int,b))])))
def flat(q): pk.c.drawRect(R(-900,-900,2900,3800),P(q))
def burst(x,y,a,b,n=18,rot=0.):
    flat(a); [fi(pg((x,y),(x+2600*math.cos(u),y+2600*math.sin(u)),(x+2600*math.cos(u+math.pi/n),y+2600*math.sin(u+math.pi/n))),b) for u in[rot+i*2*math.pi/n for i in range(n)]]
def mounts(y,q,seed=1,h=420,x0=0.,q2=None):
    r=np.random.default_rng(seed); x=-700+x0
    while x<1900:
        w=r.uniform(380,620); hh=h*r.uniform(.6,1.1); fi(pg((x-w*.2,y),(x+w*.5,y-hh),(x+w*1.2,y)),q); fi(pg((x+w*.5,y-hh),(x+w*1.2,y),(x+w*.62,y)),q2 or mix(q,INK,.14)); fi(pg((x+w*.5,y-hh),(x+w*.5-.155*w,y-hh*.78),(x+w*.44,y-hh*.84),(x+w*.52,y-hh*.74),(x+w*.60,y-hh*.84),(x+w*.655,y-hh*.78)),CR); x+=w*.72
def ground(y,q,amp=30,ph=0.): fi(cv((-900,y,1),(-300,y-amp*math.sin(ph)),(300,y-amp),(900,y+amp*.4),(1900,y-amp*.3,1),(1900,3000,1),(-900,3000,1)),q)
def dust(x,y,u,s=1.,q=CR,n=9):
    if 0<u<1: [ci(x+math.cos(a)*260*s*eo(u),y-abs(math.sin(a))*120*s*eo(u)-10,58*s*(1-u)*(.7+.3*(i%3)),q,.95) for i,a in enumerate([math.pi*k/(n-1) for k in range(n)])]
def lines(ang,T,q=CR,n=16,a=.75,w=10,L=420,v=5200,seed=3):
    r=np.random.default_rng(seed); k=pk.c; k.save(); k.translate(540,960); k.rotate(ang); 
    for i in range(n): y=r.uniform(-1300,1300); x=(r.uniform(0,3200)+T*v*r.uniform(.8,1.2))%3200-1600; l=L*r.uniform(.5,1.2); fi(rr(x,y,l,w*r.uniform(.5,1.1),5),q,a)
    k.restore()
def hit(x,y,u,s=1.,q=WHT,n=10):
    if 0<=u<1: [pk.c.drawLine(x+math.cos(a)*s*(90+190*eo(u)),y+math.sin(a)*s*(90+190*eo(u)),x+math.cos(a)*s*(150+230*eo(u)),y+math.sin(a)*s*(150+230*eo(u)),ST(q,20*s*(1-u))) for a in[2*math.pi*i/n+.2 for i in range(n)]]
def house(x,y,s=1.,q=COR,rot=0.,roof=INK):
    with at(x,y,s,rot): fi(rr(-170,-230,340,230),q); fi(pg((-215,-220),(215,-220),(0,-400)),roof); fi(rr(-46,-150,92,150,40),CR); [fi(rr(a,-180,64,70,6),MUS) for a in(-142,78)]; fi(rr(80,-400,46,120),roof)
def horse(x,y,s=1.,rot=0.,look=(0,0),lid=.3,talk=0.,brow=0.,q=(196,120,84),hx=0,legs=True,leg=0.,ear=0.):
    """front view, feet at y, 900 tall"""
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot); k.scale(s,s); d=mix(q,INK,.3)
    if legs: [(noodle((a*86,-300),(a*100+leg*a*60,-20-leg*40*(a>0)),0,48,q if a>0 else d),fi(rr(a*100+leg*a*60-34,-30-leg*40*(a>0),68,32,8),INK)) for a in(-1,1)]
    fi(el(0,-380,170,160),q); fi(cv((-80,-760),(80,-760),(120,-440),(-120,-440)),q)
    [fi(pg((a*40,-880),(a*(108+ear*40),-990+abs(ear)*50),(a*100,-850)),q) for a in(-1,1)]
    fi(cv((-86,-860),(0,-900),(86,-860),(78,-700),(96,-560),(70,-470),(0,-450),(-70,-470),(-96,-560),(-78,-700)),q); fi(cv((-34,-920),(10,-940),(44,-890),(20,-760),(-4,-720),(-30,-780)),INK)
    m=-545; fi(el(0,m+20,104,86),mix(q,CR,.55)); [ci(a*36,m-12,14,INK) for a in(-1,1)]; (fi(el(0,m+62,54,12+30*talk),(96,24,40)),fi(rr(-36,m+46,72,18,5),WHT)) if talk>.03 else k.drawPath(cv((-46,m+62),(0,m+50),(46,m+62),close=False),ST(INK,8))
    for a in(-1,1):
        cx,cy=a*52,-740; fi(el(cx,cy,35,42),WHT); k.save(); k.clipPath(el(cx,cy,35,42),True); ci(cx+look[0]*18,cy+look[1]*22,15,INK); fi(rr(cx-50,cy-100,100,58+84*lid),d); k.restore(); k.drawLine(cx-a*26,cy-58+brow*-16,cx+a*30,cy-58+brow*8,ST(INK,13))
    k.restore()
