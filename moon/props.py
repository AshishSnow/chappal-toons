"""everything drawn new for the Moon Hoax: people, moon animals, places, newspaper, telescope"""
import sys; sys.path.insert(0,'/home/claude/ink')
from show import *
import world,cut
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PAP=(250,240,212)
# ------------------------------------------------------------ hats, hair, clothes (called by cast.man)
def h_top(rx,ry,cy,hy,fx,yaw,hc,t,col=(52,46,66),band=(170,60,70)):
    shp(sm([(-rx*.80,hy+4),(-rx*.84,hy-90),(-rx*.92,hy-186),(-rx*.4,hy-204),(rx*.4,hy-204),(rx*.92,hy-186),(rx*.84,hy-90),(rx*.80,hy+4)]),col,7.5,.14); c=G.c; shp(sm([(-rx*.82,hy+2),(-rx*.83,hy-40),(0,hy-30),(rx*.83,hy-40),(rx*.82,hy+2),(0,hy+12)]),band,6,.1); shp(sm([(-rx*1.34,hy-20),(-rx*.8,hy+0),(0,hy+4),(rx*.8,hy+0),(rx*1.34,hy-20),(rx*1.05,hy+26),(0,hy+36),(-rx*1.05,hy+26)]),col,7.5,.14)
def h_cap(rx,ry,cy,hy,fx,yaw,hc,t):
    shp(sm([(-rx*1.02,hy+12),(-rx*1.24,hy-54),(-rx*.7,hy-112),(rx*.1,hy-120),(rx*.86,hy-100),(rx*1.26,hy-44),(rx*1.02,hy+12),(0,hy+20)]),(120,132,150),7.5,.16); [line([(fx*.4,hy-116),(fx*.4+q*rx*.5,hy-60),(fx*.4+q*rx*.7,hy+4)],4,(80,88,108)) for q in(-1,1)]; shp(ell(fx*.4,hy-118,14,11),(150,160,176),5,.1); shp(sm([(fx-rx*.80,hy+10),(fx,hy+14),(fx+rx*.80,hy+10),(fx+rx*.66,hy+46),(fx,hy+58),(fx-rx*.66,hy+46)]),(96,106,126),7,.1)
def h_bonnet(rx,ry,cy,hy,fx,yaw,hc,t):
    q=(232,120,150); shp(sm([(-rx*1.06,cy+20),(-rx*1.22,cy-ry*.6),(-rx*.7,cy-ry*1.34),(rx*.7,cy-ry*1.34),(rx*1.22,cy-ry*.6),(rx*1.06,cy+20),(rx*.90,cy-10),(fx*.6+rx*.78,cy-ry*.46),(fx*.6,cy-ry*.74),(fx*.6-rx*.78,cy-ry*.46),(-rx*.90,cy-10)]),q,7.5,.12); line([(-rx*.94,cy-ry*.3),(fx*.6-rx*.6,cy-ry*.78),(fx*.6,cy-ry*.92),(fx*.6+rx*.6,cy-ry*.78),(rx*.94,cy-ry*.3)],10,(255,236,226)); shp(sm([(-rx*1.02,cy+26),(-rx*1.44,cy-ry*.5),(-rx*.9,cy-ry*1.28),(fx*.6,cy-ry*1.50),(rx*.9,cy-ry*1.28),(rx*1.44,cy-ry*.5),(rx*1.02,cy+26),(rx*1.02,cy-ry*.5),(fx*.6+rx*.62,cy-ry*.86),(fx*.6,cy-ry*.98),(fx*.6-rx*.62,cy-ry*.86),(-rx*1.02,cy-ry*.5)]),(250,226,170),7.5,.12); [line([(q*rx*1.0,cy+20),(q*rx*.6,cy+ry*.9),(q*16,cy+ry*1.12)],15,q_) for q in(-1,1) for q_ in(q,)] if False else 0; [shp(ell(rx*.62+a,cy-ry*1.12+b,20,20),(255,206,80),5,.1) for a,b in((-20,0),(16,10),(0,-24))]
def h_lace(rx,ry,cy,hy,fx,yaw,hc,t):
    shp(sm([(-rx*1.02,cy+36),(-rx*1.16,cy-ry*.5),(-rx*.6,cy-ry*1.22),(rx*.6,cy-ry*1.22),(rx*1.16,cy-ry*.5),(rx*1.02,cy+36),(rx*.86,cy),(fx*.6+rx*.76,cy-ry*.44),(fx*.6,cy-ry*.66),(fx*.6-rx*.76,cy-ry*.44),(-rx*.86,cy)]),(255,252,246),7,.12); [G.c.drawCircle(fx*.6+rx*.86*math.cos(a),cy-ry*.18+ry*.56*math.sin(a),15,P((255,252,246))) or G.c.drawCircle(fx*.6+rx*.86*math.cos(a),cy-ry*.18+ry*.56*math.sin(a),15,LN(4)) for a in np.linspace(-3.1,-.04,11)]
def h_fluff(rx,ry,cy,hy,fx,yaw,hc,t):
    """Herschel's flyaway hair"""
    r=rng(4); p=skia.Path(); [p.addCircle(rx*1.02*math.cos(a)*(1+.05*math.sin(a*9)),cy-ry*.40+ry*.72*math.sin(a),rx*(.27+.05*math.sin(i*2.1))) for i,a in enumerate(np.linspace(-3.30,.16,12))]; p.addPath(sm([(-rx*.98,cy-ry*.40),(-rx*.5,cy-ry*1.02),(rx*.5,cy-ry*1.02),(rx*.98,cy-ry*.40),(fx+rx*.40,cy-ry*.66),(fx-rx*.2,cy-ry*.56)])); shp(skia.Simplify(p),hc,7.5,.10); [line([(q*rx*.9,cy-ry*(.55+.2*i)),(q*rx*(.60-.12*i),cy-ry*(.86+.12*i))],4.5,dk(hc,.7)) for q in(-1,1) for i in range(2)]
def h_messy(rx,ry,cy,hy,fx,yaw,hc,t):
    pts=[(-rx*1.04,cy-6),(-rx*1.10,cy-ry*.62),(-rx*1.22,cy-ry*.98),(-rx*.80,cy-ry*.96),(-rx*.62,cy-ry*1.36),(-rx*.30,cy-ry*1.08),(rx*.06,cy-ry*1.46),(rx*.26,cy-ry*1.08),(rx*.74,cy-ry*1.30),(rx*.80,cy-ry*.94),(rx*1.22,cy-ry*.86),(rx*1.08,cy-ry*.50),(rx*1.04,cy-6),(rx*.86,cy-ry*.44),(fx+rx*.50,cy-ry*.44),(fx+rx*.22,cy-ry*.66),(fx-rx*.10,cy-ry*.42),(fx-rx*.36,cy-ry*.68),(-rx*.84,cy-ry*.42)]; shp(sm(pts),hc,7.5,.10)
    with at(rx*.98,cy-26,1,52): shp(sm([(-8,30),(-34,-60),(-24,-170),(14,-210),(30,-120),(14,-30)]),(255,254,248),6,.1); line([(0,40),(6,-190)],4)
def h_bald(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.80,cy-54),(q*rx*1.05,cy-ry*.62),(q*rx*1.32,cy-ry*.42),(q*rx*1.30,cy+6),(q*rx*1.12,cy+40),(q*rx*.86,cy+18)]),hc,7,.12) for q in(-1,1)]; line([(fx*.5-26,cy-ry*.90),(fx*.5,cy-ry*1.08),(fx*.5+10,cy-ry*.92)],6,hc)
def h_bat(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.12,cy-ry*.80),(q*rx*.20,cy-ry*1.18),(q*rx*.74,cy-ry*1.30),(q*rx*1.12,cy-ry*.86),(q*rx*1.05,cy-ry*.30),(q*rx*.84,cy-ry*.44),(q*rx*.52,cy-ry*.58)]),hc,7.5,.14) for q in(-1,1)]
def glasses(fx,ey,ex0,rx,ry,yaw,t): [(G.c.drawPath(ell(fx+q*ex0*(1-.34*max(0,q*yaw)),ey+2,52,50),LN(9,(70,60,80)))) for q in(-1,1)]; line([(fx-16,ey-4),(fx+16,ey-4)],8,(70,60,80))
def d_coat(col,vest=(236,206,120),tie=(255,252,246),lap=None):
    def f(mx,sy,tw,hy,wd,yaw,t):
        shp(sm([(mx-54,sy+6),(mx+54,sy+6),(mx+46,sy+150),(mx+56,hy+26),(mx-56,hy+26),(mx-46,sy+150)]),vest,6,.08); [G.c.drawCircle(mx,sy+120+i*48,7,P(IN)) for i in range(3)]; [shp(sm([(mx+q*22,sy-6),(mx+q*92,sy+24),(mx+q*72,sy+110),(mx+q*42,sy+170),(mx+q*36,sy+80)]),lap or dk(col,.82),6,.1) for q in(-1,1)]; shp(sm([(mx-44,sy-14),(mx+44,sy-14),(mx+38,sy+26),(mx,sy+40),(mx-38,sy+26)]),tie,6,.1); [shp(sm([(mx,sy+24),(mx+q*50,sy+4),(mx+q*56,sy+44)]),tie,5.5,.1) for q in(-1,1)]
    return f
def d_vest(mx,sy,tw,hy,wd,yaw,t): [shp(sm([(mx+q*8,sy+118),(mx+q*50,sy+2),(mx+q*tw*.74,sy+16),(mx+q*tw*.80,sy+150),(mx+q*tw*.74,hy+16),(mx+q*8,hy+26)]),(150,72,84),6.5,.1) for q in(-1,1)]; [G.c.drawCircle(mx+18,sy+150+i*44,7,P((255,214,90))) for i in range(3)]; shp(sm([(mx-30,sy-10),(mx+30,sy-10),(mx+12,sy+30),(mx+26,sy+84),(mx-10,sy+92),(mx-12,sy+30)]),(60,64,90),5.5,.1)
def d_dress(col):
    def f(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.86,sy+190),(mx+tw*.86,sy+190),(mx+tw*1.5,hy+200),(mx+tw*1.7,hy+300),(mx,hy+314),(mx-tw*1.7,hy+300),(mx-tw*1.5,hy+200)]),col,7.5,.10); [line([(mx+q*tw*.4,sy+230),(mx+q*tw*.9,hy+290)],5,dk(col,.7)) for q in(-1,0,1)]; shp(sm([(mx-tw*.8,sy+20),(mx,sy+70),(mx+tw*.8,sy+20),(mx+tw*.5,sy+4),(mx,sy+22),(mx-tw*.5,sy+4)]),(255,250,240),6,.1)
    return f
CAST.update(
 john=dict(sk=(248,204,170),top=(58,104,96),leg=(196,180,146),hair=(150,128,112),hat=h_fluff,nose='long',face=(.94,1.10),wide=.94,dress=d_coat((58,104,96))),
 locke=dict(sk=(250,206,172),top=(250,246,234),leg=(96,88,112),hair=(206,96,52),hat=h_messy,nose='button',face=(.98,1.04),wide=.92,dress=d_vest),
 boy=dict(sk=(238,184,142),top=(206,96,70),leg=(110,92,78),hair=(92,58,44),hat=h_cap,nose='button',face=(1.12,.96),wide=.84),
 gent=dict(sk=(246,194,156),top=(74,84,140),leg=(120,116,130),hair=(66,48,48),hat=h_top,beard='tache',nose='round',face=(1.06,1.02),wide=1.16,dress=d_coat((74,84,140),(222,110,90))),
 dandy=dict(sk=(222,164,124),top=(150,84,120),leg=(226,206,160),hair=(44,34,40),hat=lambda *a:h_top(*a,col=(120,92,70),band=(250,214,120)),nose='long',face=(.86,1.16),wide=.84,dress=d_coat((150,84,120),(150,200,170))),
 lady=dict(sk=(252,212,182),top=(96,170,180),leg=(96,170,180),hair=(220,160,84),hat=h_bonnet,nose='button',face=(1.0,1.0),wide=.84,dress=d_dress((96,170,180))),
 aunt=dict(sk=(248,208,178),top=(130,104,160),leg=(130,104,160),hair=(230,226,222),hat=h_lace,nose='round',face=(.98,.96),wide=.90,dress=d_dress((130,104,160)),facefn=glasses),
 dick=dict(sk=(246,196,162),top=(66,62,80),leg=(66,62,80),hair=(214,208,202),hat=h_bald,nose='big',face=(1.06,1.08),wide=1.12,dress=d_coat((66,62,80),(66,62,80)),facefn=glasses),
 rival=dict(sk=(240,176,140),top=(120,100,76),leg=(80,74,84),hair=(90,60,46),hat=h_bald,beard='stubble',nose='big',face=(1.18,.94),wide=1.34,dress=d_coat((120,100,76),(170,190,120)),facefn=glasses),
 bat=dict(sk=(244,206,140),top=(206,120,66),leg=(206,120,66),hair=(150,76,44),hat=h_bat,beard='full',nose='round',face=(1.04,.98),wide=.92,shoe=(150,84,52)),
)
def bat(x,y,s,t,fl=0.,seed=0,fly=False,flip=False,yaw=.3,wg=1.,**k):
    """bat person. fl = wing flap -1..1, wg 0..1 how open"""
    c=G.c; f=(-1 if flip else 1); hh=560*s
    if fly: fl=math.sin(t*9+seed*1.7)
    for q in(-1,1):
        w=lerp(.42,1.,wg); a=lambda u,v:(x+q*(60+u*w)*s,y-hh+v*s)
        tip=(470,-250+fl*150); m1=(300,-190+fl*70); low=[(430,20+fl*110),(330,60+fl*60),(300,170+fl*60),(190,170+fl*20),(150,260),(40,250)]
        shp(sm([a(-30,-80),a(120,-190+fl*20),a(*m1),a(*tip),*[a(*p) for p in low]]),(240,170,120),8*min(1,s+.35),.10); [line([a(-10,-60),a(*(m1 if i<2 else (200,-60))),a(*p)],5*min(1,s+.3),(176,100,66)) for i,p in enumerate((tip,low[0],low[2],low[4]))]
    man('bat',x,y,s,t+seed,yaw=yaw,flip=flip,**k)
# ------------------------------------------------------------ moon animals
BV=(172,108,66); CRM=(250,220,176)
def beaver(x,y,s,t,look=(0,0),mth='smile',hl=(-96,-120),hr=(96,-120),flip=False,eyes=1.,talk=0.,walk=None,brow=0.,up=0.,seed=0,small=False,front=None,specs=False,apron=False,tilt=0.,held=None,arms=True):
    """stands on two feet, no tail (that is what the paper said). y = feet, about 470 tall"""
    c=G.c; ph=t*2.4+seed*1.9; br=3*math.sin(ph); c.save(); c.translate(x,y-(0 if walk is None else 12*s*abs(math.sin(walk*2*math.pi)))); c.scale(s*(-1 if flip else 1),s); lw=8
    for q in(-1,1):
        dx=0 if walk is None else 30*math.sin(walk*2*math.pi+(0 if q>0 else math.pi)); shp(sm([(q*54-46+dx,0),(q*54-44+dx,-24),(q*54+dx,-36),(q*54+44+dx,-24),(q*54+50+dx,0)]),(236,160,96),lw*.9,.12); [line([(q*54+i*18+dx,-2),(q*54+i*16+dx,-18)],4) for i in(-1,1)]
    shp(sm([(-116,-40),(-132,-140),(-84,-250),(84,-250),(132,-140),(116,-40),(60,-14),(-60,-14)]),BV,lw,.12); shp(sm([(-72,-44),(-84,-130),(-50,-210),(50,-210),(84,-130),(72,-44),(0,-26)]),CRM,0,.06)
    if apron: shp(sm([(-78,-190),(78,-190),(110,-40),(0,-24),(-110,-40)]),(250,250,246),6.5,.1); [G.c.drawCircle(a,b,11,P((226,70,64))) for a,b in((-46,-140),(0,-90),(48,-140),(-60,-66),(62,-70))]
    front and front()
    def arm(q,H): a0=(q*92,-216); e=ik(*a0,*H,74,72,q if H[1]<-215 else -q); tube([a0,e,H],44,BV,lw*.85); shp(ell(*H,25,23),CRM if False else dk(BV,.92),6.5,.12)
    HL=(hl[0],hl[1]); HR=(hr[0],hr[1])
    c.save(); c.translate(0,-250+br); c.rotate(tilt+2*math.sin(ph*.5))
    [shp(ell(q*92,-168,30,32),BV,lw*.85,.12) for q in(-1,1)]; [c.drawOval(R(q*92-15,-184,30,32),P((236,160,130))) for q in(-1,1)]
    shp(sm([(-124,-74),(-104,-168),(-44,-206),(44,-206),(104,-168),(124,-74),(100,8),(0,30),(-100,8)]),BV,lw,.12); [line([(-14+i*14,-204),(-20+i*18,-228)],6,dk(BV,.7)) for i in range(3)]
    # teeth, muzzle
    if talk>.08 or mth in('big','o','grin'):
        o=(34*(.4+.8*talk)) if talk>.08 else (30 if mth!='grin' else 18); m=sm([(-40,-20),(0,-14),(40,-20),(30,o*.6),(0,o),(-30,o*.6)]); shp(m,(128,34,46),7,0)
    shp(rr(-22,-26,21,36,6),(255,254,246),5,0); shp(rr(1,-26,21,36,6),(255,254,246),5,0)
    shp(sm([(-70,-46),(-46,-76),(0,-70),(46,-76),(70,-46),(44,-14),(0,-24),(-44,-14)]),CRM,6.5,.08); [c.drawCircle(q*36+i*13-6*q,-40+(i%2)*9,3.6,P((150,100,70))) for q in(-1,1) for i in range(3)]
    shp(sm([(-30,-84),(0,-94),(30,-84),(18,-60),(0,-52),(-18,-60)]),(74,46,48),6,.2,True)
    bl=(ph*.33+seed*.4)%1.9<.07
    for q in(-1,1):
        if bl or eyes<.12: line([(q*50-22,-116),(q*50,-106),(q*50+22,-116)],8)
        else:
            p=ell(q*50,-118,27,32*eyes); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); px,py=q*50+look[0]*13,-118+look[1]*15; c.drawCircle(px,py,14 if eyes<=1.15 else 11,P((40,26,34))); c.drawCircle(px-4,py-5,4.6,P(WH)); eyes<.75 and c.drawRect(R(q*50-40,-170,80,52-32*eyes*.35),P(dk(BV,.9))); c.restore(); ink(p,7)
        line([(q*50-24,-166-up*16+brow*14*q*1),(q*50,-172-up*16),(q*50+24,-166-up*16-brow*14*q*1)],10,(104,62,44))
        if specs: c.drawPath(ell(q*50,-116,38,40),LN(8,(210,160,60)))
    specs and line([(-12,-120),(12,-120)],7,(210,160,60))
    c.restore(); arms and (arm(-1,HL),arm(1,HR)); held and held(HL,HR); c.restore()
def baby(x,y,k,t,seed=0,r=0):
    with at(x,y,k,r+5*math.sin(t*3+seed)):
        [shp(ell(q*34,-60,13,14),BV,6,.1) for q in(-1,1)]; shp(sm([(-52,-20),(-40,-70),(0,-86),(40,-70),(52,-20),(30,14),(-30,14)]),BV,7,.12); shp(sm([(-26,-14),(0,-30),(26,-14),(0,2)]),CRM,4.5,0); shp(rr(-7,-6,14,14,4),(255,254,246),4,0); shp(ell(0,-26,8,6),(74,46,48),0,0); [G.c.drawCircle(q*19,-42,7,P(IN)) for q in(-1,1)]; shp(sm([(-58,4),(0,-8),(58,4),(50,66),(0,84),(-50,66)]),((250,196,206),(176,220,240))[seed%2],7,.12)
def goat(x,y,s,t,run=None,flip=False,look=(0,0),mth='flat',eyes=1.,chew=False,up=0.,rear=0.):
    """blue-grey, one horn, beard. faces right. y = feet, 430 tall"""
    B=(108,156,216); c=G.c; bob=0 if run is None else -46*abs(math.sin(run*math.pi*2)); c.save(); c.translate(x,y+bob*s); c.scale(s*(-1 if flip else 1),s); rear and c.rotate(-rear); lw=8
    for i,(lx,far) in enumerate(((-110,1),(70,1),(-140,0),(100,0))):
        a=0 if run is None else math.sin(run*2*math.pi+(0 if lx>0 else 2.4)+far*.5)*62; k=(lx+a*.45,-74-(0 if run is None else 14)); tube([(lx,-160),k,(lx+a,-14)],30,dk(B,.80) if far else B,lw*.85); shp(sm([(lx+a-20,0),(lx+a-16,-26),(lx+a+16,-26),(lx+a+24,0)]),(64,60,84),6,.1)
    shp(sm([(-186,-220),(-232,-262),(-214,-280),(-170,-246)]),B,7,.1)
    shp(sm([(-184,-190),(-160,-258),(-40,-272),(90,-276),(150,-230),(130,-150),(40,-128),(-120,-130)]),B,lw,.14,True); cb=8*math.sin(t*9)*(chew)
    c.save(); c.translate(150,-270); c.rotate(6*math.sin(t*1.6)-(14 if run is not None else 0)); shp(sm([(-74,40),(-40,-70),(10,-104),(40,-60),(10,46)]),B,lw,.1)
    shp(sm([(2,-128),(26,-250),(52,-282),(58,-250),(46,-124)]),(255,226,150),7,.16); [line([(10+i*4,-150-i*30),(48+i*2,-158-i*30)],5,(190,140,70)) for i in range(4)]
    shp(sm([(-24,-118),(-84,-150),(-104,-122),(-60,-94),(-18,-92)]),B,7,.12)
    shp(sm([(-34,-84),(-10,-138),(60,-144),(100,-96),(150,-58),(148,-18),(100,-6),(30,-26),(-20,-44)]),B,lw,.12); shp(sm([(100,-60),(150,-58),(150,-20+cb),(104,-6+cb),(84,-30)]),(206,226,246),6,.08); line([(98,-22+cb),(126,-18+cb*.4),(146,-30)],6); c.drawCircle(134,-46,5,P(IN))
    shp(sm([(60,-14+cb*.4),(104,-6+cb),(84,44+cb),(64,84+6*math.sin(t*4))]),(240,246,252),6.5,.12)
    p=ell(44,-92,25,28*eyes); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); c.drawCircle(44+look[0]*11,-92+look[1]*13,12,P(IN)); c.drawCircle(40+look[0]*11,-97+look[1]*13,4,P(WH)); eyes<.75 and c.drawRect(R(0,-130,90,32),P(dk(B,.9))); c.restore(); ink(p,7); line([(18,-130-up*14),(66,-132-up*18)],9,(60,86,140))
    c.restore(); c.restore()
def buffalo(x,y,s,t,flap=1.,flip=False,look=(.4,0),run=None,mth=0,seed=0):
    """little bison. flap 1 = sun visor down, 0 = up"""
    B=(150,98,70); H=(98,62,56); c=G.c; bob=0 if run is None else -26*abs(math.sin(run*2*math.pi)); c.save(); c.translate(x,y+bob*s); c.scale(s*(-1 if flip else 1),s); lw=8
    for i,(lx,far) in enumerate(((-116,1),(60,1),(-146,0),(90,0))): a=0 if run is None else 44*math.sin(run*2*math.pi+i*1.5); tube([(lx,-120),(lx+a*.4,-60),(lx+a,-16)],36,dk(B,.8) if far else B,lw*.85); shp(sm([(lx+a-24,0),(lx+a-20,-26),(lx+a+20,-26),(lx+a+26,0)]),(60,48,58),6,.1)
    tube([(-184,-190),(-222,-150),(-214,-104+8*math.sin(t*4))],12,B,6); shp(ell(-214,-94+8*math.sin(t*4),15,20),H,5.5,.1)
    shp(sm([(-190,-150),(-170,-226),(-60,-250),(40,-318),(130,-286),(160,-180),(120,-90),(0,-74),(-140,-84)]),B,lw,.14,True); shp(sm([(-30,-250),(40,-324),(136,-292),(170,-180),(130,-80),(50,-70),(0,-120),(-40,-180)]),H,lw,.10); [line([(10+i*34,-110-(i%2)*30),(24+i*34,-92-(i%2)*30),(38+i*34,-112-(i%2)*30)],5,(70,42,44)) for i in range(3)]
    c.save(); c.translate(150,-170); c.rotate(3*math.sin(t*2+seed)); [shp(sm([(q*66+30,-58),(q*118+30,-74),(q*126+30,-124),(q*96+30,-98),(q*52+30,-86)]),(252,236,200),6.5,.14) for q in(-1,1)]; shp(sm([(-60,-20),(-46,-88),(30,-112),(106,-88),(120,-20),(94,60),(30,84),(-34,60)]),H,lw,.12); shp(sm([(-24,20),(30,4),(84,20),(80,60),(30,78),(-20,60)]),(214,160,130),6.5,.1); [c.drawCircle(30+q*20,34,6,P(IN)) for q in(-1,1)]; line([(6,56),(30,62),(54,56)],6)
    for q in(-1,1):
        p=ell(30+q*36,-28,23,26); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); c.drawCircle(30+q*36+look[0]*10,-28+look[1]*10,11,P(IN)); c.drawCircle(26+q*36+look[0]*10,-32+look[1]*10,3.8,P(WH)); c.restore(); ink(p,7)
    fy=lerp(-116,-22,flap); shp(sm([(-52,-66),(30,-88),(112,-66),(108,fy-8 if flap>.4 else -96),(30,fy+8 if flap>.4 else -130),(-48,fy-8 if flap>.4 else -96)]),(206,142,108),7.5,.12); c.restore(); c.restore()
def roller(x,y,r,a,t,eyes=1.2):
    """the round thing nobody explains"""
    with at(x,y,1,a):
        shp(ell(0,0,r,r),(126,196,120),8,.16,True); [G.c.drawCircle(r*.72*math.cos(q),r*.72*math.sin(q),r*.12,P((86,156,96))) for q in(1.2,2.4,3.6,5.2)]; [shp(sm([(r*.94*math.cos(q-.14),r*.94*math.sin(q-.14)),(r*1.22*math.cos(q),r*1.22*math.sin(q)),(r*.94*math.cos(q+.14),r*.94*math.sin(q+.14))]),(240,170,90),6,.1) for q in(1.57,3.14+1.0,.2,2.7)]
        for q in(-1,1): p=ell(q*r*.30,-r*.22,r*.21,r*.25); G.c.drawPath(p,P((255,254,248))); G.c.drawCircle(q*r*.30+3,-r*.20,r*.10,P(IN)); ink(p,7)
        shp(ell(0,r*.26,r*.15,r*.19),(128,34,46),6.5,0)
# ------------------------------------------------------------ things
def paper(x,y,w,k=1.,r=0,head='LIFE ON|THE MOON!',pic=None,name='THE SUN',t=0,fold=False):
    """front page. pic = function drawn in a 300x200 box"""
    h=w*1.28
    with at(x,y,k,r):
        c=G.c; c.drawRect(R(-w/2+10,-h/2+14,w,h),P((40,20,40),70)); shp(sm([(-w/2,-h/2),(0,-h/2+5),(w/2,-h/2),(w/2+4,0),(w/2,h/2),(0,h/2-5),(-w/2,h/2),(-w/2-3,0)]) if False else rr(-w/2,-h/2,w,h,5),PAP,8,.03); u=w/400; line([(-w*.45,-h*.47),(w*.45,-h*.47)],3); text(name,0,-h*.345,74*u,IN,'serif',mw=w*.88); line([(-w*.45,-h*.315),(w*.45,-h*.315)],5*u); line([(-w*.45,-h*.30),(w*.45,-h*.30)],2.5*u)
        L=head.split('|'); q=62*u; [text(l,0,-h*.30+(i+1)*q*.98,q,(190,44,48) if i==len(L)-1 else IN,'head',mw=w*.88) for i,l in enumerate(L)]; y0=-h*.30+len(L)*q+24*u
        if pic: c.save(); c.translate(0,y0+100*u); c.scale(u,u); c.save(); c.clipRect(R(-160,-96,320,196)); c.drawRect(R(-160,-96,320,196),P((190,214,226))); pic(); c.restore(); ink(rr(-160,-96,320,196,3),5); c.restore(); y0+=212*u
        z=y0+14*u; i=0
        while z<h*.46: [line([(q0*w*.45+(4 if q0>0 else 0)*u*0,z),((q0*w*.45-(-1 if q0<0 else 1)*w*.40),z)],4.5*u,(150,136,130)) for q0 in(-1,1)]; z+=15*u
def mooncraters(x,y,r,col=(255,246,214),seed=2,lw=9):
    q=rng(seed); c=G.c; shp(ell(x,y,r,r),col,lw,.10); c.save(); c.clipPath(ell(x,y,r,r),True); [(c.drawCircle(x+a*r,y+b*r,s*r,P(dk(col,.86))),c.drawCircle(x+a*r+s*r*.14,y+b*r+s*r*.16,s*r*.80,P(dk(col,.92)))) for a,b,s in((-.4,-.35,.20),(.35,-.5,.12),(.45,.1,.24),(-.15,.35,.17),(-.62,.2,.11),(.1,-.12,.09),(.2,.68,.13),(-.4,.7,.09),(.75,-.25,.08))]; c.restore()
def lens(x,y,r,t=0,ang=0,kx=.34):
    with at(x,y,1,ang): shp(ell(0,0,r*kx+22,r+22),(206,150,70),9,.14,True); shp(ell(0,0,r*kx,r),(186,232,246),8,.12,True); [line([(-r*kx*.5+i*r*.10,-r*.62+i*r*.1),(-r*kx*.5+i*r*.10,-r*.1+i*r*.1)],10,WH,a=190) for i in range(2)]
def scope(x,y,k,ang=-42,t=0,big_=False,fire=0.):
    """brass telescope on a timber frame"""
    c=G.c
    with at(x,y,k):
        W_=(176,120,76); [tube([(q*210,0),(q*40,-330)],26,W_,8) for q in(-1,1)]; tube([(-150,-96),(150,-96)],20,W_,7); tube([(-100,-200),(100,-200)],18,W_,7); [shp(ell(q*210,2,36,36),dk(W_,.8),8,.1) for q in(-1,1)]
        with at(0,-350,1,ang): shp(rr(-330,-62,660,124,20),(214,158,76),9,.18,True); shp(rr(230,-86,170,172,22),(230,176,92),9,.18,True); [shp(rr(a,-70,26,140,8),(176,116,60),7,.1) for a in(-200,20)]; shp(rr(-420,-34,100,68,12),(120,96,110),8,.16); shp(ell(400,0,26,84),(186,232,246),8,.1); 
        shp(ell(0,-350,40,40),(176,116,60),8,.14)
def flame(x,y,k,t,seed=0):
    r=rng(seed); w=lambda i:12*math.sin(t*11+i*2+seed)
    with at(x,y,k): shp(sm([(-70,0),(-90+w(1),-90),(-46+w(2),-150),(-30,-96),(6+w(3),-230),(40,-110),(66+w(4),-160),(92+w(5),-70),(66,0),(0,16)]),(255,120,60),8,0); shp(sm([(-40,0),(-46+w(2),-60),(-8+w(3),-140),(20,-70),(46+w(1),-60),(38,0),(0,8)]),(255,216,90),0,0)
def hut(x,y,k,t,smoke=True,seed=0,chim=True,lit=True):
    """beaver house"""
    r=rng(seed); W_=(196,140,90)
    if chim:
        shp(rr(x+54*k,y-400*k,64*k,160*k,6),(190,96,84),8*min(1,k+.2),.14); [line([(x+54*k,y-(300+i*36)*k),(x+118*k,y-(300+i*36)*k)],4*k) for i in range(3)]
        if smoke: [G.c.drawCircle(x+86*k+26*k*math.sin(i*1.3+t)+30*u*k,y-(410+230*u)*k,(16+40*u)*k,P((250,246,250),230*(1-u))) for i in range(6) for u in [(t*.32+i/6)%1]]
    p=sm([(x-230*k,y),(x-214*k,y-120*k),(x-130*k,y-260*k),(x,y-310*k),(x+130*k,y-260*k),(x+214*k,y-120*k),(x+230*k,y)]); shp(p,W_,9*min(1,k+.2),.10); G.c.save(); G.c.clipPath(p,True)
    for i in range(26): a,b=x+r.uniform(-210,210)*k,y-r.uniform(10,290)*k; q=r.uniform(-.35,.35); line([(a-60*k,b+60*k*q),(a+60*k,b-60*k*q)],14*k,(120,74,56)); line([(a-60*k,b+60*k*q),(a+60*k,b-60*k*q)],8*k,mix(W_,((226,180,120),(160,108,74))[i%2],.7))
    G.c.restore(); ink(p,9*min(1,k+.2)); shp(sm([(x-60*k,y),(x-60*k,y-110*k),(x,y-160*k),(x+60*k,y-110*k),(x+60*k,y)]),(130,76,60),8*min(1,k+.2),.1); G.c.drawCircle(x+34*k,y-66*k,7*k,P((255,214,90))); shp(ell(x+128*k,y-130*k,34*k,34*k),(255,226,120) if lit else (110,150,180),7*min(1,k+.2),0); line([(x+94*k,y-130*k),(x+162*k,y-130*k)],5*k); line([(x+128*k,y-164*k),(x+128*k,y-96*k)],5*k)
def poppy(x,y,k,t,seed=0,col=(230,60,58)):
    sw=16*math.sin(t*1.7+seed)*k; tx,ty=x+sw,y-210*k; line([(x,y),(x+sw*.3,y-110*k),(tx,ty)],15*k); line([(x,y),(x+sw*.3,y-110*k),(tx,ty)],8*k,(80,160,110)); shp(sm([(x,y-60*k),(x+70*k,y-110*k),(x+60*k,y-60*k)]),(90,170,116),6*min(1,k+.2),.1)
    [shp(ell(tx+44*k*math.cos(a),ty+36*k*math.sin(a),48*k,44*k),col if i%2 else mix(col,(255,140,110),.35),6.5*min(1,k+.2),.14) for i,a in enumerate(np.arange(0,6.2,1.2566)+.3)]; shp(ell(tx,ty,24*k,22*k),(60,40,60),5*min(1,k+.2),.1)
def boat(x,y,k,t=0,flip=1):
    with at(x,y,k,2.2*math.sin(t*1.4),k*flip):
        [ (tube([(a,-60),(a,-h)],14,(150,100,70),6),[shp(sm([(a-w,-h+q0),(a+w,-h+q0),(a+w+26,-h+q0+hh*.5),(a+w,-h+q0+hh),(a-w,-h+q0+hh),(a-w+22,-h+q0+hh*.5)]),(255,250,236),7,.12) for q0,w,hh in((24,70,96),(130,96,130))]) for a,h in((-170,360),(20,410),(200,350))]; tube([(300,-90),(420,-160)],12,(150,100,70),6); shp(sm([(-330,-110),(-280,-96),(240,-92),(340,-120),(290,20),(-270,24)]),(150,86,62),9,.16); line([(-316,-60),(300,-58)],10,(250,226,170)); wv=[(-360+i*48,30+7*math.sin(t*4+i*1.2)) for i in range(16)]; line(wv,12,(236,250,252))
def temple(x,y,k):
    B=(84,140,220); shp(poly((x-260*k,y),(x+260*k,y),(x+230*k,y-40*k),(x-230*k,y-40*k)),B,7,.1); [shp(rr(x+a*k-22*k,y-250*k,44*k,212*k,6),(110,170,240),6,.18,True) for a in(-190,-64,64,190)]; shp(poly((x-250*k,y-246*k),(x,y-400*k),(x+250*k,y-246*k)),(255,210,90),7,.14); shp(ell(x,y-410*k,40*k,40*k),(214,130,84),6,.16,True)
def quill(x,y,a,k=1.):
    with at(x,y,k,a): shp(sm([(0,0),(-26,-90),(-30,-210),(10,-280),(34,-190),(18,-80)]),(255,254,248),6.5,.12); line([(0,30),(4,-250)],5)
# ------------------------------------------------------------ painted places
def bld(x,y,w,h,col,seed=1,sign=None,win=(255,232,150),aw=None,rows=3,cols=3):
    c=G.c; shp(rr(x,y-h,w,h,3),col,7,.03); r=rng(seed); [line([(x+r.uniform(.04,.90)*w,y-r.uniform(.05,.96)*h+0)]*1+[(0,0)],0) if False else c.drawRect(R(x+a*w,y-b*h,22,10),P(dk(col,.86))) for a,b in zip(r.uniform(.03,.93,46),r.uniform(.05,.97,46))]; shp(rr(x-12,y-h-26,w+24,34,4),dk(col,.8),7,.1)
    ww=w/(cols*1.9); [ (shp(rr(x+w*(i+.5)/cols-ww/2,y-h+50+j*(h-240)/rows,ww,(h-240)/rows*.66,4),win if (i*3+j+seed)%4 else (110,150,186),6,.0),line([(x+w*(i+.5)/cols,y-h+50+j*(h-240)/rows),(x+w*(i+.5)/cols,y-h+50+j*(h-240)/rows+(h-240)/rows*.66)],4),shp(rr(x+w*(i+.5)/cols-ww/2-8,y-h+50+j*(h-240)/rows+(h-240)/rows*.66,ww+16,13,3),(250,240,220),5,0)) for i in range(cols) for j in range(rows)]
    if aw: shp(poly((x+8,y-190),(x+w-8,y-190),(x+w+24,y-130),(x-24,y-130)),aw,7,.05); [c.drawPath(poly((x+8+w*q/7,y-187),(x+8+w*(q+.5)/7,y-187),(x-20+(w+40)*(q+.5)/7,y-133),(x-20+(w+40)*q/7,y-133)),P((255,250,238))) for q in range(7)]; ink(poly((x+8,y-190),(x+w-8,y-190),(x+w+24,y-130),(x-24,y-130)),7)
    shp(rr(x+w*.40,y-120,w*.20,120,4),(120,70,60),6.5,.1); [shp(rr(x+w*q,y-112,w*.26,84,4),(170,214,226),6,.0) for q in(.07,.67)]
    if sign: shp(rr(x+w*.08,y-262,w*.84,68,8),(255,214,80),7,.06); text(sign,x+w/2,y-210,54,IN,'serif',mw=w*.74)
def p_street():
    sky([(92,180,238),(180,226,246),(255,240,206)],((.16,.10,1.1),(.60,.07,.95),(.90,.15,1.1))); y=G.H*.66; k=X(1.,1.05); xs=X([(-60,330,560,(206,110,86)),(290,300,450,(240,196,140)),(610,420,640,(196,92,80)),(1050,300,490,(150,176,190)),(1370,330,590,(222,140,96)),(1720,300,470,(240,206,160))],[(-80,300,760,(240,196,140)),(240,480,980,(196,92,80)),(740,420,720,(150,176,190))])
    shp(sm([(G.W*.0,y-300),(G.W*.2,y-X(520,820)),(G.W*.25,y-300)]),(170,196,220),0,0)
    for i,(x,w,h,q) in enumerate(xs): bld(x,y,w,h*k,q,i+2,'THE SUN' if q==(196,92,80) else None,aw=((90,150,120),(90,130,180))[i%2] if q!=(196,92,80) else None,rows=X(2,4) if h<600 or G.H>G.W else 3)
    shp(rr(-40,y-8,G.W+80,54,0),(214,200,186),7,.0); G.c.drawRect(R(-20,y+46,G.W+40,G.H),P((190,168,150))); line([(-20,y+46),(G.W+20,y+46)],8); r=rng(5)
    for j in range(16):
        yy=y+60+j*j*3.2+j*16; [line([(x-26-j*2,yy),(x-10,yy-7-j*.5),(x+14,yy-6-j*.5),(x+28+j*2,yy+2)],4.5,(140,116,108)) for x in np.arange(-40+(j%2)*50,G.W+60,100+j*9)] if yy<G.H else 0
def p_office():
    grad([(226,170,110),(240,190,124),(216,150,100)],0,G.H); [line([(x,0),(x,G.H*.74)],5,(190,128,84)) for x in np.arange(20,G.W,X(120,110))]; y=G.H*.74; G.c.drawRect(R(-10,y,G.W+20,G.H),P((170,104,78))); [line([(G.W/2+(i-8)*X(150,110),y),(G.W/2+(i-8)*X(330,250),G.H+10)],5,(124,72,58)) for i in range(17)]; shp(rr(-20,y-26,G.W+40,30,0),(86,54,56),7,.1)
    x,yy,w,h=X((1250,110,430,470),(560,330,400,520)); shp(rr(x-26,yy-26,w+52,h+52,6),(96,60,56),9,.1); G.c.save(); G.c.clipRect(R(x,yy,w,h)); G.c.drawRect(R(x,yy,w,h),P((38,58,116))); r=rng(3); [G.c.drawCircle(x+r.uniform(0,w),yy+r.uniform(0,h),r.uniform(2,5),P((255,250,220))) for _ in range(30)]; glow(x+w*.5,yy+h*.4,220,(200,220,255),140); mooncraters(x+w*.5,yy+h*.4,96,lw=5); [G.c.drawRect(R(x+a*w,yy+h*(1-b),w*.22,h),P((26,34,72))) for a,b in((0,.26),(.2,.18),(.45,.30),(.72,.22))]; G.c.restore(); ink(rr(x,yy,w,h,3),8); line([(x+w/2,yy),(x+w/2,yy+h)],14,(96,60,56)); line([(x,yy+h/2),(x+w,yy+h/2)],14,(96,60,56)); shp(rr(x-50,yy+h+18,w+100,30,6),(120,78,64),8,.1)
    for j in range(2):
        a,b,w2=X((110,250+j*210,560),(40,430+j*220,430)); shp(rr(a,b,w2,24,4),(86,54,56),7,.1); q=a+18; r=rng(j+6)
        while q<a+w2-70: ww,hh=r.uniform(30,54),r.uniform(90,140); shp(rr(q,b-hh,ww,hh,4),((206,86,76),(84,140,150),(230,180,90),(120,150,96),(150,100,140))[int(r.integers(5))],6,.1); q+=ww+3
def moonsky(top=(70,60,140),mid=(170,120,200),low=(255,206,196),ear=(.78,.20)):
    grad([top,mid,low],0,G.H*.66); r=rng(2); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H*.4),r.uniform(2,5),P((255,250,230),r.uniform(130,255))) for _ in range(90)]; x,y,q=ear[0]*G.W,ear[1]*G.H,X(104,100); glow(x,y,q*2.4,(180,220,255),130); shp(ell(x,y,q,q),(74,160,226),8,.14); G.c.save(); G.c.clipPath(ell(x,y,q,q),True); [shp(sm([(x+a*q+dx*q*s,y+b*q+dy*q*s) for dx,dy in((-.3,-.2),(.1,-.36),(.36,-.05),(.2,.3),(-.1,.42),(-.3,.12))]),(120,190,100),0,0) for a,b,s in((-.4,-.3,1.),(.35,.2,1.1),(-.2,.7,.7),(.5,-.6,.6))]; [line([(x-q,y+b*q),(x,y+b*q-14),(x+q,y+b*q)],13,WH,a=170) for b in(-.55,.1,.6)]; G.c.restore(); ink(ell(x,y,q,q),8)
def crystal(x,y,k,col=(226,120,190),seed=0): [shp(poly((x+a*k-26*w*k,y),(x+a*k-20*w*k+l*k,y-h*k*.8),(x+a*k+l*k,y-h*k),(x+a*k+24*w*k+l*k,y-h*k*.76),(x+a*k+26*w*k,y)),mix(col,(255,255,255),.12*i),7*min(1,k+.2),.22,True) for i,(a,h,w,l) in enumerate(((-60,170,1,-34),(56,140,1,30),(0,250,1.2,4)))]
def moontree(x,y,k,seed=0,col=(96,190,170)): tube([(x,y),(x+10*k,y-150*k),(x-8*k,y-280*k)],34*k,(214,150,120),7*min(1,k+.2)); [shp(ell(x+a*k,y+b*k,r_*k,r_*.62*k),mix(col,(240,250,180),.14*i),7*min(1,k+.2),.14,True) for i,(a,b,r_) in enumerate(((0,-270,190),(-20,-350,140),(10,-420,84)))]
def hills(y,cols,seed=3,amp=60,step=.10):
    r=rng(seed)
    for i,q in enumerate(cols): yy=y+i*G.H*step; pts=[(-160,G.H+200),(-160,yy)]+[(G.W*(j+.5)/7,yy-r.uniform(-.3,1)*amp*X(1.2,1.)) for j in range(-1,8)]+[(G.W+160,yy),(G.W+160,G.H+200)]; shp(sm(pts),q,7,.02)
def p_moon():
    moonsky(); y=G.H*.56; hills(y,((190,150,214),),4,150); [crystal(G.W*a,y+30,k*X(1.,.9),q) for a,k,q in((.07,1.2,(226,120,190)),(.93,1.1,(120,160,236)),(.55,.6,(250,170,120)))]; hills(y+G.H*.07,((130,206,190),(96,184,164),(74,160,148)),7,46,.11); [moontree(G.W*a,y+G.H*.10,k*X(.95,.8),i) for i,(a,k) in enumerate(((.17,.9),(.30,.62),(.84,.86)))]; r=rng(5); [G.c.drawOval(R(a,b,60,18),P((58,136,132),150)) for a,b in zip(r.uniform(0,G.W,16),r.uniform(y+G.H*.16,G.H,16))]
def p_beach():
    moonsky((60,90,170),(120,190,220),(255,226,206),(.20,.18)); y=G.H*.52; hills(y-6,((206,150,206),),9,120); [crystal(G.W*a,y+6,k,q) for a,k,q in((.72,1.0,(236,130,180)),(.88,.7,(160,150,240)))]; swell(y,(70,190,200),2,6); swell(y+G.H*.06,(54,170,190),4,8); ripple(y+10,y+G.H*.13,18,5); shp(sm([(-100,y+G.H*.17),(G.W*.3,y+G.H*.13),(G.W*.7,y+G.H*.16),(G.W+100,y+G.H*.12),(G.W+100,G.H+100),(-100,G.H+100)]),(255,232,190),7,0); r=rng(6); [shp(ell(a,b,r.uniform(8,24),r.uniform(6,14)),((206,180,190),(180,200,206))[i%2],4.5,.1) for i,(a,b) in enumerate(zip(r.uniform(0,G.W,40),r.uniform(y+G.H*.20,G.H,40)))]
def tablemt(y,col): shp(sm([(-80,y+30),(G.W*.10,y-60),(G.W*.20,y-X(210,260)),(G.W*.25,y-X(290,340)),(G.W*.5,y-X(282,330)),(G.W*.72,y-X(294,345)),(G.W*.78,y-X(200,250)),(G.W*.88,y-X(110,120)),(G.W*.94,y-X(170,190)),(G.W+80,y+30)]),col,8,.10)
def p_cape():
    grad([(16,24,70),(40,64,130),(110,110,170)],0,G.H*.62); r=rng(8); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H*.5),r.uniform(1.6,5),P((255,250,224),r.uniform(130,255))) for _ in range(170)]; [line([(r.uniform(0,G.W),r.uniform(0,G.H*.4))]*1+[(0,0)],0) for _ in range(0)]; x,yy=G.W*X(.80,.76),G.H*.17; glow(x,yy,X(360,320),(210,226,255),120); mooncraters(x,yy,X(92,88),lw=6); y=G.H*.66; tablemt(y,(62,74,128)); hills(y,((48,92,104),(38,74,92)),5,30,.12)
def p_capeday():
    sky([(70,170,236),(170,224,246),(255,236,200)],((.14,.12,1.),(.86,.10,1.1))); y=G.H*.62; tablemt(y,(150,150,190)); [cloud(G.W*a,y-X(300,350),X(.8,.7),seed=i+3) for i,a in enumerate((.32,.48,.62))]; hills(y,((130,184,104),(236,206,130)),5,30,.12); [bush(G.W*a,y+G.H*.13,X(.7,.6),(96,160,80),i) for i,a in enumerate((.04,.94))]
def p_observ():
    grad([(56,52,92),(84,70,110),(60,48,78)],0,G.H); y=G.H*.76; c=G.c; s0=poly((G.W*.56,-20),(G.W*.80,-20),(G.W*.80,G.H*.42),(G.W*.56,G.H*.42)); shp(s0,(30,50,112),10,0); r=rng(9); c.save(); c.clipPath(s0,True); [c.drawCircle(r.uniform(G.W*.56,G.W*.8),r.uniform(0,G.H*.42),r.uniform(2,5),P((255,250,224))) for _ in range(40)]; c.restore(); [line([(x,0),(x,y)],5,(48,40,74)) for x in np.arange(40,G.W,X(150,120)) if not(G.W*.55<x<G.W*.81)]; c.drawRect(R(-10,y,G.W+20,G.H),P((92,64,74))); line([(-10,y),(G.W+10,y)],8); [line([(G.W/2+(i-8)*X(150,110),y),(G.W/2+(i-8)*X(330,250),G.H+10)],5,(64,44,58)) for i in range(17)]
def p_scot():
    sky([(150,170,190),(196,208,214),(226,226,214)],((.2,.10,1.4,(236,238,240),(176,188,204)),(.62,.16,1.6,(230,232,236),(170,182,200)),(.95,.08,1.2,(236,238,240),(176,188,204)))); y=G.H*.62; hills(y-X(60,60),((126,150,140),(108,146,104)),4,120,.06); G.c.drawRect(R(-10,y+G.H*.07,G.W+20,G.H),P((160,152,146))); line([(-10,y+G.H*.07),(G.W+10,y+G.H*.07)],7); [line([(x,y+G.H*(.10+.05*j)),(x+50,y+G.H*(.10+.05*j)-6)],4.5,(124,116,116)) for j in range(6) for x in np.arange(-20+j*37%90,G.W,130)]
def p_parlor():
    grad([(176,206,196),(196,220,206)],0,G.H); r=rng(3); [shp(ell(x+(j%2)*70,yy,12,16),(150,186,176),0,0) for j,yy in enumerate(np.arange(40,G.H*.7,110)) for x in np.arange(30,G.W,140)]; y=G.H*.72; shp(rr(-20,y-30,G.W+40,36,0),(246,240,226),7,.0); G.c.drawRect(R(-10,y+6,G.W+20,G.H),P((176,110,86))); shp(ell(G.W/2,G.H*.90,G.W*.44,G.H*.09),(206,84,90),8,0); shp(ell(G.W/2,G.H*.90,G.W*.36,G.H*.065),(240,190,130),6,0)
def p_news():
    """nothing but newsprint"""
    G.c.clear(skia.Color(240,228,198)); r=rng(4); w=X(330,260)
    for i in range(int(G.W/w)+2):
        x=i*w+14; y=-30+r.uniform(0,60); line([(x-10,0),(x-10,G.H)],3,(170,156,140))
        while y<G.H: 
            if r.random()<.10: G.c.drawRect(R(x,y,w-28,34),P((120,106,104))); y+=56
            else: line([(x,y),(x+w-30-(r.uniform(0,90) if r.random()<.2 else 0),y)],6,(186,172,154)); y+=20
PL.update(street=p_street,office=p_office,moon=p_moon,beach=p_beach,cape=p_cape,capeday=p_capeday,observ=p_observ,scot=p_scot,parlor=p_parlor,news=p_news,rayp=lambda:p_ray((150,110,220),(176,140,236)),rayg=lambda:p_ray((70,180,150),(104,204,170)))
cut.BED.update(street=('jungle',.022),office=('fire',.03),moon=('wind',.05),beach=('sea',.05),cape=('night',.05),capeday=('jungle',.03),observ=('night',.03),scot=('wind',.07),parlor=(None,0),news=(None,0),rayp=(None,0),rayg=(None,0),rayr=(None,0),rayy=(None,0),open=('sea',.055))
if __name__=='__main__':
    names=['street','office','moon','beach','cape','capeday','observ','scot','parlor','news']
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in names: A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4 if W>H else 300,H//4 if W>H else 533),interpolation=cv2.INTER_AREA))
        n=4 if W>H else 5
        while len(T)%n: T.append(T[0]*0)
        cv2.imwrite(f'/tmp/mpl_{W}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),cv2.COLOR_RGB2BGR))
    G.W,G.H=2200,1700; A,s,c=surf(2200,1700); G.c=c; c.clear(skia.Color(150,206,196)); t=1.3
    for i,k in enumerate(('john','locke','boy','gent','dandy','lady','aunt','dick','rival')): man(k,130+i*240,560,.5,t,yaw=(.4,-.4)[i%2],mth=('smile','grin','big')[i%3])
    bat(300,1100,.5,t,fl=.3,mth='grin'); bat(800,1080,.5,t,fly=True,yaw=.5,mth='smile'); beaver(1150,1100,1.,t,mth='grin'); beaver(1480,1100,.9,t,(.4,0),'smile',hl=(-40,-150),hr=(40,-150),apron=True,held=lambda a,b:baby(0,-130,.9,t)); goat(1850,1100,.95,t,chew=True)
    buffalo(260,1640,.95,t,1.); buffalo(700,1640,.8,t,0.,run=.2); roller(960,1540,100,20,t); hut(1280,1640,.9,t); scope(1660,1640,.62); temple(2010,1640,.5); poppy(1010,1330,.6,t); paper(2080,760,170); cv2.imwrite('/tmp/mprops.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
