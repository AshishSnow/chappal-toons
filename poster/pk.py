"""pk.py : poster kit. Flat Berlin 'Plakat' art: no outlines, five inks, hard light, grain-shaded volumes."""
import skia,numpy as np,cv2,math,functools
W,H=1080,1920
NAVY=(20,30,62); BLUE=(44,78,138); SKYB=(112,158,186); RED=(226,58,40); CREAM=(245,230,198); OCH=(243,170,52); SKN=(238,178,134); SKD=(190,98,72); DEEP=(11,16,38); WHT=(255,250,236)
R=skia.Rect.MakeXYWH; c=None
def setc(x): global c; c=x
def P(q,a=1.): return skia.Paint(AntiAlias=True,Color=skia.Color(int(q[0]),int(q[1]),int(q[2]),int(255*max(0,min(1,a)))))
def ST(q,w,a=1.,cap=1): p=P(q,a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); lerp=lambda a,b,u:a+(b-a)*u
mix=lambda a,b,u:tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def io(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def eo(x): x=cl(x); return 1-(1-x)**4
def ei(x): x=cl(x); return x**3
def sp(x,f=2.1,d=6.5): return 0. if x<=0 else 1-math.exp(-d*x)*math.cos(2*math.pi*f*x)
def seg(t,a,b): return cl((t-a)/(b-a))
def pg(*q): p=skia.Path(); p.addPoly([skia.Point(*z) for z in q],True); return p
def el(x,y,a,b=None): b=b or a; return skia.Path().addOval(R(x-a,y-b,2*a,2*b))
def rr(x,y,w,h,r=0): return skia.Path().addRRect(skia.RRect.MakeRectXY(R(x,y,w,h),r,r))
def cv(*q,close=True):
    """q: points; 3-tuples (x,y,'s') = sharp corner, others smooth"""
    n=len(q); p=skia.Path(); S=[len(z)>2 for z in q]; Q=[(z[0],z[1]) for z in q]; p.moveTo(*Q[0])
    for i in range(n if close else n-1):
        a,b,d,e=Q[(i-1)%n],Q[i],Q[(i+1)%n],Q[(i+2)%n]; k=.17; h1=b if S[i] else (b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k); h2=d if S[(i+1)%n] else (d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k); p.cubicTo(*h1,*h2,*d)
    if close: p.close()
    return p
# ---- grain shading: a gradient made of dots, like airbrush / lithograph stone
_r=np.random.default_rng(3); _N=1024
def _bake():
    n=_r.random((_N,_N)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.7); n=(n-n.mean())/n.std(); n=np.clip(.5+n*.28,0,1); y=np.linspace(0,1,_N)[:,None].astype(np.float32); ramp=np.clip(1-y,0,1)**1.35; m=np.clip((ramp-n)*6+.5,0,1)*.92; A=np.zeros((_N,_N,4),np.uint8); v=(m*255).astype(np.uint8); A[...]=v[...,None]; return skia.Image.fromarray(A,colorType=skia.kRGBA_8888_ColorType)
GR=_bake()
def shade(path,col,a0,a1,a=1.,w=None):
    """grain gradient inside path: full at point a0, gone at point a1"""
    dx,dy=a1[0]-a0[0],a1[1]-a0[1]; L=math.hypot(dx,dy); w=w or 2600; c.save(); c.clipPath(path,True); c.translate(*a0); c.rotate(math.degrees(math.atan2(dy,dx))-90); p=skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*a)),ColorFilter=skia.ColorFilters.Blend(skia.Color(*map(int,col)),skia.BlendMode.kSrcIn)); n=max(1,int(math.ceil(w/max(L,500)))); tw=max(L,500)
    [c.drawImageRect(GR,R(0,0,_N,_N),R(-n*tw/2+i*tw,0,tw+1,L),skia.SamplingOptions(skia.FilterMode.kLinear),p) for i in range(n)]
    c.drawRect(R(-w,-3000,2*w,3001),P(col,a*.92)); c.restore()
def fill(p,q,a=1.): c.drawPath(p,P(q,a))
class at:
    def __init__(s,x=0,y=0,k=1.,r=0,kx=None,ky=None): s.a=(x,y,k,r,kx,ky)
    def __enter__(s): x,y,k,r,kx,ky=s.a; c.save(); c.translate(x,y); r and c.rotate(r); c.scale(kx if kx is not None else k,ky if ky is not None else k)
    def __exit__(s,*a): c.restore()
class clip:
    def __init__(s,p,diff=False): s.p=p; s.d=diff
    def __enter__(s): c.save(); c.clipPath(s.p,skia.ClipOp.kDifference if s.d else skia.ClipOp.kIntersect,True)
    def __exit__(s,*a): c.restore()
@functools.lru_cache(None)
def F(n,z): return skia.Font(skia.Typeface.MakeFromFile(f'/home/claude/ink/poster/f/{n}.ttf'),z)
def tw(s,z,f='dela'): return F(f,z).measureText(s)
def tx(s,x,y,z,col,f='dela',al='c',a=1.,mw=None):
    m=tw(s,z,f)
    if mw: z=round(z*mw/m,1); m=tw(s,z,f)
    c.drawString(s,x-(m/2 if al=='c' else m if al=='r' else 0),y,F(f,z),P(col,a)); return m
def fit(s,w,f='dela'): return 100*w/tw(s,100,f)
# ---- light
def beam(x,y,x0,x1,y1,col,a=.3): 
    p=pg((x-10,y),(x+10,y),(x1,y1),(x0,y1)); sh=skia.GradientShader.MakeLinear([(x,y),((x0+x1)/2,y1)],[skia.Color(*map(int,col),int(255*a)),skia.Color(*map(int,col),0)]); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=sh))
# ------------------------------------------------------------ the uniform people: nobody has a face
def helm(k,u,band,lit=None,side=0):
    """spiked helmet, centre of the head at 0,0, head half width 62"""
    fill(pg((-9,-118),(0,-196),(9,-118)),band); fill(rr(-22,-124,44,12,6),band); d=cv((-74,-34,1),(-72,-84),(-34,-118),(34,-118),(72,-84),(74,-34,1)); fill(d,u); lit and shade(d,lit,(-80,-100),(20,-60),.8); fill(cv((-82,-38,1),(0,-50),(82+22*side,-38,1),(74+30*side,-22),(0,-30),(-80,-24)),band)
def soldier(x,y,s,u=NAVY,lit=BLUE,band=OCH,bg=None,leg=0.,arm=0.,side=0,rifle=True,salute=0.,skin=SKN,face=True,lean=0.):
    """front or side view, y = feet, about 1000 tall. leg = -1..1 stride"""
    with at(x,y,s,lean):
        pants=mix(u,(0,0,0),.28)
        def L(q,f):
            a=leg*q*(34 if side else 0); ky=1. if side else 1-.16*max(0,leg*q)
            with at(q*(0 if side else 40),-440,1,-a,1,ky): fill(pg((-46,0),(46,0),(26,392),(-26,392)),pants if f else mix(pants,(0,0,0),.3)); fill(cv((-30,380,1),(28,380,1),(34 if not side else 40,410),(36 if not side else 86,440,1),(-34,440,1)),DEEP)
        L(-1,0); L(1,1)
        if rifle and not salute: fill(rr(92,-1010,13,760,4),mix(u,(0,0,0),.45)); fill(pg((92,-1006),(99,-1190),(105,-1006)),band if u!=CREAM else NAVY); fill(pg((84,-420),(112,-420),(122,-230),(80,-230)),(120,66,44))
        b=cv((-58,-806,1),(-118,-780),(-124,-700),(-88,-540),(-104,-392,1),(104,-392,1),(88,-540),(124,-700),(118,-780),(58,-806,1)); fill(b,u); shade(b,lit,(-130,-700),(60,-560),.85)
        fill(rr(-90,-560,180,20),WHT); fill(rr(-14,-566,28,32),band); [c.drawCircle(0,-760+i*44,7,P(band)) for i in range(5)]
        for q in(-1,1):
            if q==1 and salute>0: fill(cv((96,-790),(132,-760),(206,-700),(196,-672),(100,-706)),u); fill(pg((196,-716),(212,-690),(96,-846),(72,-838)),u); fill(cv((66,-850),(90,-862),(104,-836),(84,-822)),skin); continue
            with at(q*108,-770,1,(-arm*q*30 if side else -q*3)): fill(cv((-24,0),(24,0),(18,230),(14,300,1),(-14,300,1),(-20,230)),mix(u,(0,0,0),.12 if q>0 else 0)); fill(rr(-16,292,32,12),band); fill(cv((-15,306),(15,306),(13,344),(-10,344)),skin)
        fill(rr(-30,-830,60,40),RED if u!=RED else CREAM)
        with at(0,-900):
            if face: fc=cv((-56,-40,1),(56,-40,1),(56,20),(36,66),(0,80),(-36,66),(-56,20)) if not side else cv((-54,-40,1),(56,-40,1),(66,4,1),(56,14,1),(52,52),(16,76),(-44,40)); fill(fc,skin); shade(fc,DEEP,(0,8),(0,46),1.)
            helm(0,u,band,lit,side)
def captain(x,y,s,u=NAVY,lit=BLUE,band=OCH,coll=RED,leg=0.,side=0,face='dark',arm='down',point=0.,look=0.,stash=CREAM,hat=True,hem=0.,talk=0.,back=False,bag=False,mus=True):
    """the greatcoat. y = feet, 1060 tall"""
    with at(x,y,s):
        for q,f in((-1,0),(1,1)):
            a=leg*q*26
            with at(q*(8 if side else 44),-330,1,-a if side else 0,1,1 if side else 1-.14*max(0,leg*q)): fill(pg((-40,0),(40,0),(28,290),(-28,290)),mix(DEEP,(0,0,0),.2)); fill(cv((-32,270,1),(30,270,1),(36,300),(38 if not side else 88,330,1),(-36,330,1)),(8,10,24))
        w=10*math.sin(hem); b=cv((-64,-852,1),(-146,-820),(-150,-730),(-106,-560),(-150-w,-170,1),(150+w*.6,-170,1),(106,-560),(150,-730),(146,-820),(64,-852,1)); fill(b,u); shade(b,lit,(-170,-660),(70,-480),.9); shade(b,mix(u,(0,0,0),.6),(190,-300),(40,-360),.7)
        if not back: [c.drawCircle(q*(46-i*3),-780+i*62,11,P(band)) for q in(-1,1) for i in range(5)]; c.drawLine(0,-800,4,-176,ST(mix(u,(0,0,0),.5),5))
        fill(rr(-112,-556,224,26,3),mix(u,(0,0,0),.55)); not back and fill(rr(-22,-562,44,38,5),band)
        for q in(-1,1):
            sh=(q*132,-800)
            if q==1 and arm=='point': 
                with at(sh[0],sh[1]+20,1,-90*point): fill(cv((-34,0),(30,-6),(24,250),(20,330,1),(-20,330,1),(-28,240)),u); shade(cv((-34,0),(30,-6),(24,250),(20,330,1),(-20,330,1),(-28,240)),lit,(40,160),(-30,160),.8); fill(rr(-24,318,48,18),band); fill(cv((-18,336),(18,336),(22,372),(12,384),(-16,384),(-20,360)),SKN); fill(rr(-8,366,16,66,8),SKN)
                continue
            if q==1 and arm=='salute': fill(cv((116,-826),(160,-800),(250,-706),(232,-672),(112,-730)),u); fill(pg((228,-720),(252,-690),(112,-918),(82,-906)),u); fill(cv((74,-924),(104,-938),(118,-906),(94,-892)),SKN); continue
            with at(sh[0],sh[1],1,-q*4-(leg*q*16 if side else 0)): z=cv((-34,-4),(32,-4),(26,220),(20,316,1),(-20,316,1),(-28,220)); fill(z,u if q<0 else mix(u,(0,0,0),.16)); q<0 and shade(z,lit,(-40,100),(20,100),.8); fill(rr(-24,306,48,16),band); fill(cv((-18,322),(18,322),(16,366),(-12,368)),SKN); bag and q==1 and money(0,430,.8)
            fill(rr(q*104-46,-850,92,20,10),band)
        fill(cv((-66,-866,1),(66,-866,1),(76,-816),(0,-800),(-76,-816)),coll); head(0,-968,1.,face,look,stash,hat,u,band,side,talk,back)
def money(x,y,k): 
    with at(x,y,k): fill(cv((-34,-66,1),(34,-66,1),(84,20),(70,84),(-70,84),(-84,20)),OCH); fill(rr(-38,-84,76,20,8),RED); shade(cv((-34,-66,1),(34,-66,1),(84,20),(70,84),(-70,84),(-84,20)),(190,96,30),(90,60),(-20,0),.9); tx('M',0,54,84,NAVY)
def cap(u=NAVY,band=OCH,side=0,sh=True,r=RED):
    """peaked cap sitting on a head of half width 74; brow line at y = -34"""
    t=cv((-84,-52,1),(-122,-104),(-70,-150),(0,-160),(70,-150),(122,-104),(84,-52,1)); fill(t,u); sh and shade(t,mix(u,WHT,.34),(-130,-120),(30,-90),.8); fill(cv((-84,-56,1),(0,-66),(84,-56,1),(82,-22,1),(0,-32),(-82,-22,1)),r); c.drawCircle(18*side,-46,12,P(WHT)); c.drawCircle(18*side,-46,6,P(NAVY)); c.drawCircle(14*side,-108,9,P(band)); fill(cv((-80,-26,1),(0,-36),(80+20*side,-26,1),(64+34*side,8),(6+18*side,16),(-64,6)),(9,11,26)); c.drawPath(cv((-58,-8),(0,-2),(60+24*side,-8),close=False),ST(mix(DEEP,WHT,.28),4))
def head(x,y,k,face='dark',look=0.,stash=CREAM,hat=True,u=NAVY,band=OCH,side=0,talk=0.,back=False,brow=0.,lid=.32,tear=0,half=True):
    """the one man who gets a face, and only when the cap is off"""
    with at(x,y,k):
        fill(rr(-34,50,68,70),SKD)
        if back: f=cv((-72,-60),(0,-88),(72,-60),(74,10),(50,70),(0,86),(-50,70),(-74,10)); fill(f,SKN if not hat else SKD); fill(cv((-76,-20,1),(76,-20,1),(66,46),(0,60),(-66,46)),stash); hat and cap(u,band,0); return
        [fill(el(q*78,6,15,25),SKN if q<0 else SKD) for q in(-1,1)]
        f=cv((-72,-70),(-40,-104),(40,-104),(72,-70),(76,0),(62,66),(30,112),(-30,112),(-62,66),(-76,0)); fill(f,SKN)
        if face=='dark': shade(f,DEEP,(0,-10),(0,70),1.)
        elif half: fill(skia.Op(f,cv((8,-130,1),(120,-130,1),(120,140,1),(14,140,1),(20,40),(30,16,1),(10,8),(4,-40)),skia.PathOp.kIntersect_PathOp),SKD)
        if face!='dark':
            [fill(cv((q*58,-40,1),(q*88,-34),(q*84,34),(q*64,26,1)),stash) for q in(-1,1)]
            for q in(-1,1):
                ex=q*32+look*5; e=el(q*32,-14,17,13); fill(e,WHT); 
                with clip(e): c.drawCircle(ex,-13,8.5,P(DEEP)); fill(R_(q*32-22,-34,44,34*lid*1.0),SKN if q<0 else SKD)
                fill(cv((q*12,-34-brow*q*-0),(q*34,-48-6*brow),(q*58,-36+4*brow),(q*36,-38-6*brow)),stash)
            fill(pg((-2,-22),(20,26),(-14,28)),mix(SKN,SKD,.55)); [c.drawPath(cv((q*50,18),(q*56,34),(q*48,48),close=False),ST(mix(SKN,SKD,.8) if q<0 else mix(SKD,DEEP,.3),3.5)) for q in(-1,1)]
        if talk>.06: fill(el(0,76,20,5+17*talk),(70,18,26))
        if stash is None: cap(u,band,side); return
        m=cv((0,36),(28,32),(66,54),(92,88,1),(56,80),(20,66),(0,60),(-20,66),(-56,80),(-92,88,1),(-66,54),(-28,32)); fill(m,stash); shade(m,mix(stash,DEEP,.5),(70,80),(-10,50),.7)
        if hat: cap(u,band,side)
        elif not back: [fill(cv((q*40,-98),(q*74,-84),(q*92,-30),(q*74,-8),(q*68,-56)),stash) for q in(-1,1)]
def R_(x,y,w,h): return skia.Path().addRect(R(x,y,w,h))
def mayor(x,y,k,t,hands=0.,talk=0.,eyes=1.):
    """round little mayor, y = feet, 760 tall"""
    with at(x,y,k):
        [fill(pg((q*16,-240),(q*84,-240),(q*64,-14),(q*26,-14)),DEEP) for q in(-1,1)]; [fill(cv((q*18,-20),(q*70,-22),(q*92,0,1),(q*16,0,1)),(8,10,24)) for q in(-1,1)]
        b=cv((-50,-560,1),(-120,-520),(-156,-380),(-130,-220,1),(130,-220,1),(156,-380),(120,-520),(50,-560,1)); fill(b,BLUE); fill(pg((-46,-560),(46,-560),(34,-240),(-34,-240)),OCH); [c.drawCircle(0,-470+i*54,7,P(NAVY)) for i in range(4)]; shade(b,NAVY,(170,-320),(10,-380),.8)
        for q in(-1,1):
            with at(q*120,-500,1,-q*lerp(8,152,hands)): fill(cv((-26,0),(26,0),(18,190),(-18,190)),BLUE if q<0 else mix(BLUE,NAVY,.5)); fill(rr(-20,180,40,16),WHT); fill(el(0,214,20,24),SKN)
        fill(pg((0,-546),(-46,-574),(-46,-518)),RED); fill(pg((0,-546),(46,-574),(46,-518)),RED)
        f=cv((-84,-700),(0,-760),(84,-700),(92,-640),(60,-572),(0,-556),(-60,-572),(-92,-640)); fill(f,SKN); fill(skia.Op(f,R_(18,-800,200,300),skia.PathOp.kIntersect_PathOp),SKD); [fill(cv((q*70,-700),(q*98,-690),(q*104,-640),(q*84,-630)),(96,50,38)) for q in(-1,1)]; fill(cv((-12,-752),(10,-790),(24,-752)),(96,50,38))
        for q in(-1,1): c.drawCircle(q*36,-664,29,P(WHT)); c.drawCircle(q*36,-664,29,ST(OCH,6)); c.drawCircle(q*36,-662,6+2*eyes,P(DEEP))
        c.drawLine(-8,-666,8,-666,ST(OCH,6)); fill(cv((0,-628),(40,-618),(52,-600),(0,-608),(-52,-600),(-40,-618)),(96,50,38)); fill(el(0,-588,13,4+15*talk),(70,18,26))
def rath(x,y,k,col,win=None,sh=None):
    """city hall as a poster silhouette"""
    with at(x,y,k):
        p=skia.Path(); p.addRect(R(-560,-420,1120,420)); [p.addRect(R(gx-i_w/2,-420-i*58-60,i_w,62)) for gx in(-400,400) for i,i_w in enumerate((300,220,140,64))]; p.addRect(R(-96,-760,192,760)); p.addPoly([skia.Point(-116,-756),skia.Point(0,-1000),skia.Point(116,-756)],True); p.addRect(R(-3,-1060,6,80)); p=skia.Simplify(p); fill(p,col); sh and shade(p,sh,(-620,-300),(200,-300),.85)
        if win: [fill(cv((a-20,-b,1),(a-20,-b-70),(a,-b-96,1),(a+20,-b-70),(a+20,-b,1)),win) for a in(-490,-400,-310,-210,210,310,400,490) for b in(70,240)]; c.drawCircle(0,-650,52,P(win)); c.drawLine(0,-650,0,-690,ST(col,8)); c.drawLine(0,-650,24,-636,ST(col,8)); fill(cv((-50,0,1),(-50,-110),(0,-160,1),(50,-110),(50,0,1)),win)
# ---- paper
def _paper():
    r=np.random.default_rng(8); a=np.zeros((H,W),np.float32)
    for s,k in((90,.5),(18,.3),(1.1,1.)): n=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),s); a+=k*n/n.std()
    return np.clip(128*(1+.026*a),0,255).astype(np.uint8)
PAPER=cv2.merge([_paper()]*3)
def finish(A): return cv2.multiply(A[...,:3],PAPER,scale=1/128)
