"""world.py : painted places and props"""
from cast import *
def X(a,b): return b if G.H>G.W else a
def rng(s): return np.random.default_rng(s)
def cloud(x,y,k,col=(255,254,248),sh=(196,214,236),seed=1):
    r=rng(seed); pts=[(x+(i-3)*62*k,y-(34 if i in(2,3,4) else 6)*k*r.uniform(.7,1.3),(48+22*(3-abs(i-3)))*k) for i in range(7)]; c=G.c
    p=skia.Path(); [p.addCircle(a,b,q) for a,b,q in pts]; p.addRect(R(x-200*k,y-10*k,400*k,58*k)); p=skia.Simplify(p); c.save(); c.clipRect(R(x-400*k,y-400*k,800*k,446*k)); c.drawPath(p,P(col)); q=skia.Path(p); q.offset(-14*k,-26*k); d=skia.Op(p,q,skia.PathOp.kDifference_PathOp); c.drawPath(d,P(sh)); c.drawPath(p,LN(5,mix(sh,IN,.35),150)); c.restore()
def swell(y,col,seed=1,amp=12,t=0.,lw=6,n=11,w=None):
    r=rng(seed); W=w or G.W; pts=[(-140,G.H+200),(-140,y)]+[(W*(i+.5)/n+18*math.sin(t*1.3+i*1.7+seed),y+amp*math.sin(t*1.7+i*2.3+seed)*r.uniform(.6,1.2)) for i in range(-1,n+1)]+[(W+140,y),(W+140,G.H+200)]; p=sm(pts); G.c.drawPath(p,P(col)); line(pts[1:-1],lw,mix(col,(255,255,255),.62))
def ripple(y0,y1,n,seed=4,col=(255,255,255),a=170,t=0.):
    r=rng(seed)
    for i in range(n): y=lerp(y0,y1,(i+r.random())/n); k=.5+1.1*(y-y0)/(y1-y0+1); x=(r.uniform(0,G.W+200)+t*16*k)%(G.W+200)-100; line([(x-34*k,y),(x-10*k,y-7*k),(x+12*k,y),(x+36*k,y-6*k)],5*k,col,a=a)
def bush(x,y,k,col=(70,150,74),seed=1,lw=7,w=1.):
    """round leafy bush"""
    r=rng(seed); p=skia.Path(); p.addRect(R(x-92*k*w,y-46*k,184*k*w,46*k)); n=7
    for i in range(n): a=math.pi*(1-i/(n-1)); p.addCircle(x+math.cos(a)*84*k*w,y-34*k-math.sin(a)*74*k,(38+r.uniform(-4,12))*k)
    p.addCircle(x,y-60*k,70*k); p=skia.Simplify(p); G.c.save(); G.c.clipRect(R(x-300*k,y-400*k,600*k,402*k)); shp(p,col,lw,.14,True); G.c.restore(); line([(x-104*k*w,y),(x+104*k*w,y)],lw*.8)
    for i in range(5): a,b=x+r.uniform(-74,74)*k*w,y-r.uniform(22,112)*k; line([(a-11*k,b),(a-4*k,b-11*k),(a+4*k,b-1*k),(a+11*k,b-10*k)],4.5*min(1,k+.3),dk(col,.62))
def palm(x,y,k,lean=.2,seed=1,t=0.,col=(66,160,84),trunk=(176,120,76)):
    r=rng(seed); sw=.05*math.sin(t*1.6+seed); tx,ty=x+(lean+sw)*300*k,y-330*k; tube([(x,y),(x+(lean+sw)*110*k,y-170*k),(tx,ty)],30*k,trunk,6*min(1,k+.2)); [line([(lerp(x,tx,u*u*.4+u*.6)-13*k,y-330*k*u),(lerp(x,tx,u*u*.4+u*.6)+13*k,y-330*k*u-4*k)],4*k,dk(trunk,.66)) for u in(.2,.36,.52,.68,.84)]
    for i,a in enumerate((-2.95,-.2,-2.5,-.65,-2.0,-1.1,-1.55)):
        a+=.10*math.sin(t*2+i+seed); L=(190+r.uniform(-20,30))*k; ex,ey=tx+math.cos(a)*L,ty+math.sin(a)*L*.62+70*k*abs(math.cos(a)); mxx,myy=tx+math.cos(a)*L*.52,ty+math.sin(a)*L*.72-44*k; nx,ny=-math.sin(a)*26*k,math.cos(a)*26*k; q=col if i%2 else mix(col,(170,214,90),.25); shp(sm([(tx,ty),(mxx+nx,myy+ny-22*k),(ex,ey),(mxx-nx*.5,myy-ny+22*k)]),q,5.5*min(1,k+.25),.2); line([(tx,ty),(mxx,myy),(ex,ey)],3.5*k,dk(q,.6))
    [shp(ell(tx+q*17*k,ty+18*k,15*k,16*k),(150,96,56),4.5*min(1,k+.2),.2) for q in(-1,1)]
def isle(x,y,k,seed=1,t=0.,n=3,hill=True,far=0.):
    r=rng(seed); f=lambda q:mix(q,(170,206,226),far); shp(sm([(x-300*k,y+10*k),(x-250*k,y-34*k),(x-90*k,y-56*k),(x+110*k,y-54*k),(x+260*k,y-30*k),(x+310*k,y+10*k),(x,y+34*k)]),f((250,218,150)),6*min(1,k+.2),.1)
    if hill: shp(sm([(x-190*k,y-44*k),(x-130*k,y-150*k),(x-10*k,y-206*k),(x+120*k,y-140*k),(x+200*k,y-44*k)]),f((92,164,86)),6*min(1,k+.2),.16,True)
    for i in range(n): palm(x+(-170+340*(i+.5)/n+r.uniform(-20,20))*k,y-44*k,.52*k*r.uniform(.8,1.15),r.uniform(-.35,.35),seed+i,t,f((66,160,84)),f((176,120,76)))
    [bush(x+a*k,y-34*k,.52*k,f((78,154,78)),seed+j,6*min(1,k+.2)) for j,a in enumerate((-190,-60,90,200))]
def axe(x,y,a,k=1.):
    with at(x,y,k,a): tube([(0,60),(0,-190)],20,(196,134,80),6.5); shp(sm([(-6,-200),(-64,-226),(-84,-160),(-58,-108),(-6,-140)]),(196,208,220),7,.2)
def ship(x,y,k,t=0.,camo=0.,rock=0.,flip=1,gun=0.,smoke=1.,crew=False,brown=0.,lights=False,anchor=False,seed=0,monk=False):
    """side view, y = waterline, 1000 units long, bow to the right"""
    c=G.c; GR=(150,166,184); hull=mix(GR,(132,126,116),rock); GN=lambda q:mix(q,(168,118,58),brown); lw=7.
    with at(x,y,k,1.1*math.sin(t*1.1+seed),k*flip):
        c.translate(0,6*math.sin(t*1.5+seed)); up=(206,216,226) if rock<.5 else (176,176,166)
        if anchor: [line([(430,10+i*26),(436+3*math.sin(t+i),30+i*26)],6,(90,90,104)) for i in range(12)]
        if smoke*(1-camo)>.05: [c.drawCircle(-60-150*u-20*math.sin(i+t),-380-70*u,(20+44*u),P((104,104,120),150*(1-u)*smoke)) for i in range(6) for u in [(t*.35+i/6)%1]]
        tube([(60,-250),(60,-470)],10,(110,116,130),5); line([(60,-460),(-430,-100)],3); line([(60,-460),(470,-120)],3); fl=[(66+i*21,-464+5*math.sin(t*7-i)) for i in range(6)]; [shp(sm([(a,b+j*20) for a,b in fl]+[(a,b+20+j*20) for a,b in fl[::-1]]),q,3,0) for j,q in enumerate(((206,50,60),(250,250,250),(50,90,170)))]
        shp(rr(-300,-190,240,110,10),up,lw,.14); shp(rr(-116,-330,92,150,8),mix((96,110,132),(132,126,116),rock),lw,.2); c.drawRect(R(-112,-318,84,22),P((44,52,72)))
        shp(rr(0,-250,210,170,10),up,lw,.14); shp(rr(18,-330,170,92,8),up,lw,.14); [shp(rr(32+i*50,-314,38,36,6),(255,226,120) if lights else (120,190,220),5,.1) for i in range(3)]; [shp(ell(40+i*62,-160,16,16),(120,190,220),5,0) for i in range(3)]; shp(rr(4,-346,198,18,5),(110,124,146),6,0)
        shp(rr(300,-128,60,46,8),(120,134,154),6,.1)
        with at(330,-138,1,-6-20*gun): tube([(0,0),(120,-10)],16,(110,122,142),6); shp(sm([(-40,16),(-36,-26),(20,-32),(34,16)]),(134,148,168),6,.16)
        [line([(a,-92),(a,-126)],4) for a in range(-430,-300,34)]; line([(-440,-126),(-300,-126)],4)
        if crew: [(shp(ell(a,-142,15,16),(246,196,156),4.5,.1),shp(sm([(a-19,-148),(a-14,-166),(a+14,-166),(a+19,-148)]),(252,250,244),4.5,.1),shp(rr(a-16,-128,32,38,6),(250,248,240),4.5,.1)) for a in(-400,-352,240,400)]
        shp(sm([(-480,-90),(-300,-84),(200,-88),(420,-120),(520,-150),(476,-60),(440,46),(200,58),(-300,56),(-440,46)]),hull,lw+1,.16); c.save(); c.clipPath(sm([(-480,-90),(-300,-84),(200,-88),(420,-120),(520,-150),(476,-60),(440,46),(200,58),(-300,56),(-440,46)]),True); c.drawRect(R(-520,22,1060,60),P(mix((168,66,62),(96,92,86),rock)))
        if rock>.02:
            r=rng(5)
            for i in range(30): a,b,q=r.uniform(-470,480),r.uniform(-90,50),r.uniform(30,70); i/30<rock and shp(sm([(a-q,b+q*.3),(a-q*.6,b-q*.4),(a+q*.2,b-q*.5),(a+q,b-q*.05),(a+q*.5,b+q*.45)]),((156,148,134),(112,108,104),(128,136,112))[i%3],4.5,.2)
        else: text('A.C.',356,-30,46,(250,250,246),'head')
        c.restore()
        if monk: monkey(-40,-352,.52,t,(.6,0),'grin','wave',seed=1); monkey(152,-346,.46,t,(-.6,.2),'smile','hold',flip=True,item='banana',seed=2)
        if camo>.01:
            J=[('b',-420,-84,1.0),('p',-380,-90,.72),('b',-300,-150,1.1),('p',-250,-170,.92),('b',-190,-180,1.2),('b',-70,-310,.95),('p',-90,-300,.80),('b',60,-326,1.05),('b',160,-322,.95),('p',120,-330,.74),('b',10,-176,1.1),('b',130,-176,1.15),('b',240,-116,1.05),('p',262,-100,.95),('b',340,-120,1.15),('p',420,-116,.70),('b',440,-104,.8),('b',-360,-82,1.),('b',-240,-84,1.),('b',-110,-82,1.),('b',60,-84,1.),('b',190,-84,1.)]
            for i,(q,a,b,z) in enumerate(J):
                u=cl(camo*len(J)-i); 
                if u<=0: continue
                z*=back(u) if u<1 else 1
                bush(a,b,z*.92,GN([(70,150,74),(96,170,80),(58,132,76)][i%3]),i+3,6) if q=='b' else palm(a,b,z,(-.3,.1,.3)[i%3],i,t,GN((66,160,84)))
        wv=[(-520+i*52,58+7*math.sin(t*4+i*1.2)) for i in range(21)]; line(wv,12,(236,250,252)); line([(a,b+20) for a,b in wv[3:-3]],7,(236,250,252),a=150)
def plane_side(x,y,k,t=0,flip=1,r=0,pilot=True):
    GN=(98,128,84); c=G.c
    with at(x,y,k,r,k*flip):
        shp(sm([(-330,-30),(-400,-130),(-350,-136),(-250,-40)]),GN,8,.2); shp(sm([(-360,-10),(-200,-62),(60,-84),(230,-66),(300,-16),(270,46),(120,66),(-140,44),(-350,16)]),GN,9,.18,True); shp(sm([(-60,-74),(-20,-142),(60,-152),(130,-128),(160,-70)]),(170,222,238),8,.2)
        if pilot: c.save(); c.clipPath(sm([(-60,-74),(-20,-142),(60,-152),(130,-128),(160,-70)]),True); shp(ell(54,-94,30,34),(240,194,150),6,.1); shp(sm([(20,-92),(26,-134),(82,-136),(90,-96),(54,-114)]),(134,84,50),6,.1); c.restore()
        ink(sm([(-60,-74),(-20,-142),(60,-152),(130,-128),(160,-70)]),8); shp(rr(236,-70,56,122,20),(60,66,78),8,.2); shp(ell(-150,-8,40,38),(214,44,50),6,.0); shp(sm([(-40,20),(160,14),(110,62),(-120,96),(-160,80)]),dk(GN,.86),8,.2)
        c.drawOval(R(296,-190*abs(math.sin(t*40)),14,380*abs(math.sin(t*40))+4),P((230,236,240),150)); c.drawOval(R(290,-190,24,380),P((236,240,244),70)); shp(sm([(288,-24),(330,-8),(288,8)]),(230,190,70),6,.1)
def plane_top(x,y,k,r=0,shadow=True,t=0):
    if shadow:
        with at(x+70*k,y+110*k,k*.9,r): G.c.drawPath(sm([(-26,-190),(26,-190),(30,-60),(290,-30),(290,40),(30,50),(20,190),(90,220),(-90,220),(-20,190),(-30,50),(-290,40),(-290,-30),(-30,-60)]),P((20,50,90),80))
    with at(x,y,k,r): GN=(98,128,84); shp(sm([(-300,-34),(0,-76),(300,-34),(300,34),(0,56),(-300,34)]),GN,9,.14); [shp(ell(q*210,0,34,34),(214,44,50),6,0) for q in(-1,1)]; shp(sm([(-96,190),(0,166),(96,190),(90,226),(-90,226)]),GN,8,.14); shp(sm([(-34,-170),(34,-170),(46,-40),(22,200),(-22,200),(-46,-40)]),GN,9,.2,True); shp(rr(-22,-60,44,86,18),(170,222,238),7,.1); G.c.drawOval(R(-120,-196,240,22),P((240,244,248),110))
def destroyer(x,y,k,t=0,flip=1,col=(64,70,92)):
    with at(x,y,k,.6*math.sin(t),k*flip): shp(sm([(-520,-60),(-100,-56),(300,-66),(540,-110),(490,30),(-470,30)]),col,8,.14); [shp(q,col,7,.14) for q in(rr(-60,-190,170,130,6),rr(-20,-270,100,90,6),rr(-250,-190,70,130,6),rr(-150,-170,60,110,6),rr(180,-104,80,44,8),rr(-420,-100,80,44,8))]; tube([(250,-90),(350,-104)],14,col,6); tube([(-350,-86),(-450,-100)],14,col,6); tube([(30,-260),(30,-400)],10,col,5); line([(-520+i*52+8*math.sin(t*3),34+6*math.sin(t*4+i)) for i in range(21)],11,(230,240,250))
def anchor(x,y,k,r=0):
    with at(x,y,k,r): col=(96,104,126); shp(ell(0,-190,36,36),col,8,.1); G.c.drawCircle(0,-190,16,P((230,240,246))); tube([(0,-150),(0,110)],34,col,8); tube([(-90,-110),(90,-110)],28,col,8); tube([(-150,10),(-110,100),(0,130),(110,100),(150,10)],34,col,8); [shp(poly((q*150,-50),(q*196,30),(q*108,24)),col,7,.1) for q in(-1,1)]
def compass(x,y,k,a):
    with at(x,y,k): shp(ell(0,0,200,200),(214,162,74),10,.1,True); shp(ell(0,0,160,160),(255,248,226),7,.05); [text(q,150*.76*math.sin(math.radians(i*90)),-150*.76*math.cos(math.radians(i*90))+17,48,(200,50,50) if q=='N' else IN,'head') for i,q in enumerate('NESW')]
    with at(x,y,k,a): shp(poly((-20,0),(0,-120),(20,0)),(220,56,56),6,.1); shp(poly((-20,0),(0,120),(20,0)),(90,110,150),6,.1); G.c.drawCircle(0,0,13,P(IN))
def leaf(x,y,k,r,col=(80,164,84)):
    with at(x,y,k,r): shp(sm([(0,-60),(28,-10),(0,60),(-28,-10)]),col,5,.2); line([(0,-50),(0,70)],4,dk(col,.6))
def card(x,y,w,h,k=1.,r=0,col=(255,250,234)):
    with at(x,y,k,r): G.c.drawRRect(skia.RRect.MakeRectXY(R(-w/2+10,-h/2+14,w,h),22,22),P((40,20,40),70)); shp(rr(-w/2,-h/2,w,h,22),col,8,.04)
# ---------------------------------------------------------------- plates (drawn once, painted, cached)
def sky(L,cl_=(),sun=None,pos=None):
    grad(L,0,G.H*.62,pos); sun and (glow(sun[0]*G.W,sun[1]*G.H,X(620,560),sun[3],210),G.c.drawCircle(sun[0]*G.W,sun[1]*G.H,sun[2],P(sun[4])))
    [cloud(x*G.W,y*G.H,k*X(1,.8),*(q or ()),seed=i+2) for i,(x,y,k,*q) in enumerate(cl_)]
DAYC=((.12,.16,1.25),(.46,.09,.85),(.80,.19,1.4),(.97,.08,.8))
def p_day(h=.52,isl=True):
    sky([(58,160,232),(140,214,246),(255,240,208)],DAYC); y=G.H*h
    if isl: [isle(x*G.W,y+8,k*X(1,.8),i+3,0,3,True,.35) for i,(x,k) in enumerate(((.08,.42),(.36,.30),(.70,.36),(.96,.5)))]
    swell(y,(40,170,206),2,5); swell(y+G.H*.10,(28,146,196),4,9); swell(y+G.H*.24,(22,120,180),6,12); ripple(y+14,G.H,40,5)
def p_open(): p_day(.50,False)
def p_dusk():
    sky([(60,58,132),(214,98,122),(255,190,104)],((.16,.14,1.2,(246,170,150),(170,94,140)),(.60,.10,1.0,(246,160,150),(160,88,140)),(.90,.22,1.3,(252,186,150),(180,100,140))),(.62,.50,64,(255,214,120),(255,240,190))); y=G.H*.52; [isle(x*G.W,y+8,k*X(1,.8),i+3,0,3,True,.0) for i,(x,k) in enumerate(((.05,.46),(.93,.5)))]; swell(y,(198,104,122),2,5); swell(y+G.H*.10,(124,78,136),4,9); swell(y+G.H*.25,(74,62,126),6,12); ripple(y+14,G.H,40,5,(255,214,150),170)
def p_smoke():
    sky([(86,46,70),(206,84,66),(255,176,92)],()); y=G.H*.55; r=rng(3)
    for x,k in((.14,1.1),(.34,.8),(.58,1.25),(.82,.95)):
        [G.c.drawCircle(G.W*x+i*22*k+r.uniform(-20,20),y-40-i*52*k,(38+15*i)*k,P(mix((52,38,50),(120,64,66),i/12),225)) for i in range(11)]; glow(G.W*x,y-20,180*k,(255,190,70),240)
        with at(G.W*x,y+6,.30*k,(-14,10,-9,16)[int(x*10)%4]): shp(sm([(-420,-60),(420,-90),(380,40),(-380,40)]),(50,40,56),12,0); shp(rr(-90,-200,170,130,6),(50,40,56),12,0); tube([(20,-190),(20,-340)],14,(50,40,56),6)
    swell(y,(170,78,76),2,6); swell(y+G.H*.11,(116,58,80),4,10); swell(y+G.H*.26,(76,46,78),6,13); ripple(y+14,G.H,40,5,(255,190,120),190)
def p_night():
    grad([(14,20,62),(30,52,112),(62,98,156)],0,G.H*.6); r=rng(2); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H*.46),r.uniform(1.6,4.6),P((255,250,220),r.uniform(120,255))) for i in range(130)]; mx,my=G.W*X(.74,.66),G.H*.17; glow(mx,my,X(420,360),(200,220,255),130); G.c.drawCircle(mx,my,X(84,76),P((255,248,220))); [G.c.drawCircle(mx+a,my+b,q,P((232,222,190))) for a,b,q in((-24,-14,16),(22,20,20),(16,-32,9))]; y=G.H*.52
    [isle(x*G.W,y+8,k*X(1,.8),i+3,0,3,True,0) for i,(x,k) in enumerate(((.04,.5),(.30,.30),(.94,.44)))]; swell(y,(34,66,126),2,5); [line([(mx-90+r.uniform(-60,150)*1,y+26+i*G.H*.022),(mx+r.uniform(30,120),y+26+i*G.H*.022)],7,(226,232,220),a=210-6*i) for i in range(16)]; swell(y+G.H*.14,(24,50,108),4,9); swell(y+G.H*.29,(18,38,90),6,12); ripple(y+14,G.H,34,5,(150,184,226),130)
def p_top():
    grad([(44,182,206),(26,150,196),(20,122,182)],0,G.H); r=rng(7); [G.c.drawPath(sm([(x+q*math.cos(a)*(1+.2*math.sin(a*3+x)),y+q*.8*math.sin(a)) for a in np.linspace(0,6.28,9)[:-1]]),P((90,214,214),70)) for x,y,q in zip(r.uniform(0,G.W,14),r.uniform(0,G.H,14),r.uniform(80,240,14))]; ripple(0,G.H,90,5,(210,246,250),130)
def itop(x,y,k,seed=1,tail=False):
    """island seen from above"""
    r=rng(seed); A_=np.linspace(0,2*math.pi,11)[:-1]; q=r.uniform(.82,1.18,10); G.c.drawPath(sm([(x+260*k*u*math.cos(a),y+200*k*u*math.sin(a)) for a,u in zip(A_,q)]),P((150,236,226),190)); shp(sm([(x+206*k*u*math.cos(a),y+154*k*u*math.sin(a)) for a,u in zip(A_,q)]),(252,222,156),7*min(1,k+.3),.05); [bush(x+110*k*r.uniform(-1,1),y+64*k*r.uniform(-1,1)+40*k,.6*k*r.uniform(.7,1.2),[(70,150,74),(96,170,80),(58,132,76)][i%3],seed+i,6*min(1,k+.3)) for i in range(7)]
    for i in range(3): palmtop(x+r.uniform(-90,90)*k,y+r.uniform(-60,50)*k,.62*k,seed+i)
def palmtop(x,y,k,seed=0,t=0): [shp(sm([(x,y),(x+80*k*math.cos(a-.22),y+80*k*math.sin(a-.22)),(x+150*k*math.cos(a),y+150*k*math.sin(a)),(x+80*k*math.cos(a+.22),y+80*k*math.sin(a+.22))]),((80,172,88),(120,196,92))[i%2],5*min(1,k+.3),.2) for i,a in enumerate(np.arange(0,6.2,.785)+seed+.04*math.sin(t*2))]
def p_deck():
    p_day(.44); y=G.H*.62; G.c.drawRect(R(-10,y,G.W+20,G.H),P((214,152,98))); [line([(G.W/2+(i-8)*X(120,90),y),(G.W/2+(i-8)*X(300,240),G.H+10)],5,(150,96,64)) for i in range(17)]; [tube([(x,y+6),(x,y-150)],14,(236,240,240),6) for x in np.arange(40,G.W+80,X(230,210))]; [tube([(-20,y-q),(G.W+20,y-q)],11,(236,240,240),5) for q in(146,82)]; tube([(-20,y+4),(G.W+20,y+4)],18,(150,166,184),7)
def p_deckn(): p_deck()
def p_jungle():
    grad([(196,236,170),(120,200,130),(60,140,96)],0,G.H); r=rng(4); glow(G.W*.6,G.H*.2,X(700,620),(255,250,190),220); 
    for d,col in((0,(120,190,120)),(1,(84,166,96)),(2,(60,140,82))):
        for i in range(7): palm(G.W*(i+.5)/7+r.uniform(-60,60),G.H*(.62+.08*d),(1.0+.35*d)*X(1.25,1.5),r.uniform(-.4,.4),i+d*9,0,col,mix((150,110,80),col,.4-.15*d))
        [bush(G.W*(i+.5)/6+r.uniform(-60,60),G.H*(.64+.07*d),(1.2+.4*d),mix(col,(40,120,70),.2),i+d*7) for i in range(6)]
    shp(sm([(-100,G.H*.80),(G.W*.3,G.H*.77),(G.W*.7,G.H*.79),(G.W+100,G.H*.77),(G.W+100,G.H+100),(-100,G.H+100)]),(126,176,86),7,0); [line([(x,y),(x+8,y-26)],5,(70,130,70)) for x,y in zip(r.uniform(0,G.W,60),r.uniform(G.H*.81,G.H,60))]
def p_cock():
    sky([(58,160,232),(140,214,246),(214,240,240)],((.2,.18,1.2),(.7,.12,1.),(.92,.30,1.2),(.05,.42,.9))); y=G.H*.60; swell(y,(40,170,206),2,4); ripple(y+10,G.H,30,5); [itop(x*G.W,G.H*yy,k,i+2) for i,(x,yy,k) in enumerate(((.18,.70,.5),(.82,.68,.42)))]
def p_map():
    G.c.clear(skia.Color(98,196,214)); r=rng(3); ripple(0,G.H,60,5,(190,236,240),150); L=(250,214,138); GN=(150,200,110); U=X(1.,.86); ox,oy=X((0,0),(-300,260))
    def M(pts,col=GN): shp(sm([(ox+a*U,oy+b*U) for a,b in pts]),col,8,.08)
    M([(420,250),(520,214),(700,232),(860,250),(960,276),(940,306),(800,304),(600,290),(460,286)]); [M([(a-46,b),(a-20,b-24),(a+34,b-22),(a+52,b+6),(a+6,b+22)]) for a,b in((1010,300),(1112,296),(1226,306),(1350,292),(1460,316))]; M([(560,60),(700,-30),(900,-20),(960,80),(860,170),(680,170),(580,130)]); M([(1060,40),(1130,20),(1120,110),(1190,150),(1110,170),(1050,130)])
    M([(1010,1240),(960,1060),(880,940),(900,820),(1010,770),(1100,690),(1240,640),(1370,560),(1500,570),(1640,520),(1800,560),(2100,540),(2300,1300)],(244,190,110))
def p_port():
    sky([(70,170,236),(170,224,246),(255,238,196)],((.2,.14,1.1),(.7,.10,1.2))); y=G.H*.56; shp(sm([(-60,y+20),(-60,y-60),(G.W*.2,y-100),(G.W*.5,y-70),(G.W*.8,y-110),(G.W+60,y-70),(G.W+60,y+20)]),(240,206,130),7,.06); [ (shp(rr(G.W*x,y-150,170,110,4),q,7,.1),shp(poly((G.W*x-18,y-146),(G.W*x+85,y-220),(G.W*x+188,y-146)),(206,84,66),7,.1)) for x,q in((.06,(255,240,214)),(.30,(196,226,240)),(.78,(255,226,170)))]
    x=G.W*.62; shp(poly((x-44,y-70),(x-28,y-330),(x+28,y-330),(x+44,y-70)),(252,250,244),7,.16); [shp(poly((x-44+a,y-70-b),(x+44-a,y-70-b),(x+41-a,y-120-b),(x-41+a,y-120-b)),(224,64,62),0,0) for a,b in((3,50),(9,150))]; ink(poly((x-44,y-70),(x-28,y-330),(x+28,y-330),(x+44,y-70)),7); shp(rr(x-32,y-384,64,54,6),(255,230,130),7,.1); shp(poly((x-40,y-384),(x,y-424),(x+40,y-384)),(224,64,62),7,.1)
    swell(y,(40,176,206),2,5); swell(y+G.H*.12,(28,146,196),4,9); swell(y+G.H*.27,(22,120,180),6,12); ripple(y+14,G.H,36,5)
def p_ray(a=(255,196,70),b=(255,220,120)):
    G.c.clear(skia.Color(*a)); m=max(G.W,G.H); [G.c.drawPath(poly((G.W/2,G.H*.52),(G.W/2+1.4*m*math.cos(q),G.H*.52+1.4*m*math.sin(q)),(G.W/2+1.4*m*math.cos(q+.142),G.H*.52+1.4*m*math.sin(q+.142))),P(b)) for q in np.arange(0,6.28,.2856)]
PL=dict(day=p_day,open=p_open,dusk=p_dusk,smoke=p_smoke,night=p_night,top=p_top,deck=p_deck,jungle=p_jungle,cock=p_cock,map=p_map,port=p_port,rayy=p_ray,rayb=lambda:p_ray((60,160,226),(96,190,240)),rayr=lambda:p_ray((226,84,72),(240,120,92)))
CD='/home/claude/ink/cache/'; _P={}
def plate(n):
    k=(n,G.W,G.H)
    if k not in _P:
        f=f'{CD}{n}_{G.W}x{G.H}.npy'
        if not os.path.exists(f):
            M=1.12; c0,W0,H0=G.c,G.W,G.H; A,s,c=surf(int(W0*M),int(H0*M)); G.c=c; c.scale(M,M); PL[n](); G.c=c0; B=wash(A[...,:3].copy(),3,.8); q=wmap(*B.shape[:2],2.4,34,5); B=cv2.remap(B,*q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); np.save(f,np.dstack([B,np.full(B.shape[:2],255,np.uint8)]))
        _P[k]=skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType)
    return _P[k]
if __name__=='__main__':
    import sys
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in PL:
            A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4,H//4),interpolation=cv2.INTER_AREA))
        while len(T)%5: T.append(T[0]*0)
        cv2.imwrite(f'/tmp/pl_{W}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]),cv2.COLOR_RGB2BGR))
    G.W,G.H=2000,1500; A,s,c=surf(2000,1500); G.c=c; c.clear(skia.Color(60,170,206)); ship(560,460,.95,1); ship(1500,460,.85,1,1.,1.,monk=True); plane_side(420,820,.9,.3); plane_top(1100,840,.9,20); destroyer(1600,860,.6,1); anchor(200,1250,.8); compass(520,1250,.8,40); axe(800,1300,20); leaf(950,1250,1.2,30); isle(1350,1300,1.,3); itop(1780,1230,.8); cv2.imwrite('/tmp/props.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
