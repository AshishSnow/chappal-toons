"""everything drawn new for Emperor Norton, San Francisco 1852-1880 and 1936: people, pigeon, places, bridge"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
_s=importlib.util.spec_from_file_location('blyprops','/home/claude/ink/bly/props.py'); BP=importlib.util.module_from_spec(_s); _s.loader.exec_module(BP); MP=BP.MP
lash,fringe,bun,gown,h_bowler,h_boater,h_cow,h_top,h_bald,h_messy,d_coat,d_vest,glasses,paper,flame,bld,hills,quill,wheel,rain_,confetti,trunk,clock,window,floor,skyl,bunting,calen=BP.lash,BP.fringe,BP.bun,BP.gown,BP.h_bowler,BP.h_boater,BP.h_cow,BP.h_top,BP.h_bald,MP.h_messy,BP.d_coat,MP.d_vest,BP.glasses,BP.paper,BP.flame,BP.bld,BP.hills,MP.quill,BP.wheel,BP.rain_,BP.confetti,BP.trunk,BP.clock,BP.window,BP.floor,BP.skyl,BP.bunting,BP.calen
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PK=(255,150,190); PAP=(250,240,212)
NAVY=(44,62,128); GOLD=(255,204,70); GD=(214,150,40)
# ------------------------------------------------------------ hair, hats, clothes
def swirl(rx,ry,cy,hc,fx=0): [shp(sm([(q*rx*.78,cy-58),(q*rx*1.06,cy-ry*.66),(q*rx*1.26,cy-ry*.36),(q*rx*1.22,cy+16),(q*rx*1.02,cy+34),(q*rx*.86,cy+8)]),hc,7,.12) for q in(-1,1)]
def feather(x,y,k,a,t,col=(236,70,80)):
    w=7*math.sin(t*2.6)
    with at(x,y,k,a+w): shp(sm([(-6,0),(-50,-70),(-64,-170),(-30,-270),(40,-320),(90,-290),(74,-262),(110,-230),(74,-206),(96,-160),(54,-140),(66,-90),(26,-60),(12,0)]),col,7,.14); line([(2,10),(-6,-110),(14,-230),(52,-290)],6,(255,226,200)); [line([(-4,-70-i*56),(-34,-104-i*56)],4,dk(col,.7)) for i in range(4)]
def h_emp(rx,ry,cy,hy,fx,yaw,hc,t):
    """tall beaver hat, rosette, giant feather"""
    swirl(rx,ry,cy,hc); d=1 if yaw>=0 else -1; feather(-d*rx*.50,hy-70,.80,-d*20,t); q=(120,92,84)
    shp(sm([(-rx*.80,hy+4),(-rx*.80,hy-80),(-rx*.92,hy-170),(-rx*.4,hy-186),(rx*.4,hy-186),(rx*.92,hy-170),(rx*.80,hy-80),(rx*.80,hy+4)]),q,7.5,.14); [line([(a*rx,hy-150),(a*rx*.9,hy-56)],4,dk(q,.76)) for a in(-.6,-.2,.25,.62)]; shp(sm([(-rx*.82,hy+2),(-rx*.81,hy-46),(0,hy-36),(rx*.81,hy-46),(rx*.82,hy+2),(0,hy+12)]),GOLD,6,.1); shp(sm([(-rx*1.36,hy-24),(-rx*.8,hy+0),(0,hy+4),(rx*.8,hy+0),(rx*1.36,hy-24),(rx*1.05,hy+26),(0,hy+36),(-rx*1.05,hy+26)]),q,7.5,.14)
    x,y=-d*rx*.46,hy-34; [shp(ell(x+22*math.cos(a),y+22*math.sin(a),16,16),(226,60,70),5,.1) for a in np.arange(0,6.2,1.047)]; shp(ell(x,y,15,15),GOLD,5,.1)
def h_kepi(rx,ry,cy,hy,fx,yaw,hc,t): swirl(rx,ry,cy,hc); shp(sm([(-rx*.90,hy+8),(-rx*.84,hy-70),(-rx*.50,hy-104),(rx*.62,hy-84),(rx*.84,hy-50),(rx*.90,hy+8),(0,hy+18)]),(58,80,150),7.5,.14); line([(-rx*.86,hy-14),(0,hy-4),(rx*.86,hy-14)],12,GOLD); shp(sm([(fx-rx*.74,hy+8),(fx,hy+16),(fx+rx*.74,hy+8),(fx+rx*.60,hy+44),(fx,hy+54),(fx-rx*.60,hy+44)]),(40,40,56),7,.1)
def h_cop(rx,ry,cy,hy,fx,yaw,hc,t,col=(46,58,104)): swirl(rx,ry,cy,hc); shp(sm([(-rx*.94,hy+10),(-rx*1.02,hy-60),(-rx*.7,hy-96),(rx*.7,hy-96),(rx*1.02,hy-60),(rx*.94,hy+10),(0,hy+20)]),col,7.5,.14); line([(-rx*.94,hy-8),(0,hy+2),(rx*.94,hy-8)],14,(30,34,60)); star(fx*.6,hy-48,28,GOLD); shp(sm([(fx-rx*.78,hy+8),(fx,hy+18),(fx+rx*.78,hy+8),(fx+rx*.62,hy+46),(fx,hy+56),(fx-rx*.62,hy+46)]),(30,32,48),7,.1)
def star(x,y,r,col=GOLD,w=5): shp(poly(*[(x+r*(1 if i%2==0 else .46)*math.sin(i*math.pi/5),y-r*(1 if i%2==0 else .46)*math.cos(i*math.pi/5)) for i in range(10)]),col,w,.1)
def h_side(rx,ry,cy,hy,fx,yaw,hc,t): MP.h_bald(rx,ry,cy,hy,fx,yaw,hc,t); [shp(sm([(q*rx*.92,cy+0),(q*rx*1.16,cy+20),(q*rx*1.10,cy+ry*.62),(q*rx*.74,cy+ry*.74),(q*rx*.70,cy+ry*.36)]),hc,6.5,.12) for q in(-1,1)]
def h_pencil(rx,ry,cy,hy,fx,yaw,hc,t):
    h_messy(rx,ry,cy,hy,fx,yaw,hc,t)
def h_36(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*.86,hy+4),(-rx*.84,hy-70),(-rx*.4,hy-118),(0,hy-92),(rx*.4,hy-118),(rx*.84,hy-70),(rx*.86,hy+4)]),(150,120,90),7.5,.14); line([(-rx*.86,hy-16),(0,hy-6),(rx*.86,hy-16)],26,(80,58,60)); shp(sm([(-rx*1.34,hy-20),(0,hy+4),(rx*1.34,hy-20),(rx*1.0,hy+28),(0,hy+36),(-rx*1.0,hy+28)]),(150,120,90),7.5,.14)
def h_wave(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.08,cy+70),(-rx*1.24,cy-20),(-rx*1.12,cy-ry*.7),(-rx*.5,cy-ry*1.14),(rx*.5,cy-ry*1.14),(rx*1.12,cy-ry*.7),(rx*1.24,cy-20),(rx*1.08,cy+70),(rx*.88,cy+20),(rx*.84,cy-ry*.38),(fx*.6+rx*.2,cy-ry*.62),(-rx*.7,cy-ry*.34),(-rx*.88,cy+20)]),hc,7,.12)
def h_mrs(col): return lambda rx,ry,cy,hy,fx,yaw,hc,t:(bun(rx,ry,cy,yaw,hc),fringe(rx,ry,cy,hy,fx,hc),shp(sm([(-rx*.7,hy+2),(-rx*.62,hy-64),(0,hy-84),(rx*.62,hy-64),(rx*.7,hy+2)]),col,7.5,.14),shp(sm([(-rx*1.22,hy-14),(0,hy+2),(rx*1.22,hy-14),(rx*.9,hy+26),(0,hy+34),(-rx*.9,hy+26)]),col,7.5,.14),[shp(ell(rx*.4+a,hy-34+b,20,20),(255,236,220),5,.1) for a,b in((-18,0),(16,6),(0,-20))])
def d_emp(mx,sy,tw,hy,wd,yaw,t):
    sw=6*math.sin(t*2.1); shp(sm([(mx-tw*.84,sy+40),(mx-tw*.98,sy+170),(mx-tw*.90,hy-4),(mx-tw*1.16+sw,hy+170),(mx-10,hy+182),(mx-4,hy+20),(mx+4,hy+20),(mx+10,hy+182),(mx+tw*1.16+sw,hy+170),(mx+tw*.90,hy-4),(mx+tw*.98,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),NAVY,7.5,.12); line([(mx-tw*1.10+sw,hy+148),(mx-14,hy+160)],8,GOLD); line([(mx+tw*1.10+sw,hy+148),(mx+14,hy+160)],8,GOLD)
    [shp(sm([(mx+q*8,sy+10),(mx+q*70,sy+8),(mx+q*60,sy+90),(mx+q*34,hy-20),(mx+q*4,hy-10)]),(58,82,158),5.5,.06) for q in(-1,1)]; [shp(ell(mx+q*44-q*i*4,sy+54+i*54,11,11),GOLD,5,.1) for q in(-1,1) for i in range(4)]; [line([(mx-40+i*4,sy+54+i*54),(mx+40-i*4,sy+54+i*54)],6,GOLD) for i in range(4)]
    shp(rr(mx-tw*.92,hy-36,tw*1.84,34,8),(176,48,60),6.5,.1); shp(rr(mx-22,hy-42,44,46,6),GOLD,5.5,.1); shp(sm([(mx-50,sy-10),(mx+50,sy-10),(mx+46,sy+20),(mx,sy+30),(mx-46,sy+20)]),(176,48,60),6,.1)
def d_uni(col,star_=False,belt=True):
    def f(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.84,sy+40),(mx-tw*.98,sy+170),(mx-tw*.94,hy+0),(mx-tw*1.08,hy+90),(mx,hy+100),(mx+tw*1.08,hy+90),(mx+tw*.94,hy+0),(mx+tw*.98,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),col,7.5,.12); line([(mx,sy+40),(mx+3,hy+92)],5); [shp(ell(mx+20,sy+70+i*54,10,10),GOLD,5,.1) for i in range(4)]; belt and shp(rr(mx-tw*.95,hy-30,tw*1.9,30,6),(40,36,50),6,.1); belt and shp(rr(mx-20,hy-36,40,42,5),GOLD,5.5,.1); star_ and star(mx-tw*.46,sy+104,34); shp(sm([(mx-46,sy-10),(mx+46,sy-10),(mx+40,sy+22),(mx,sy+30),(mx-40,sy+22)]),dk(col,.8),6,.1)
    return f
def d_robe(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.9,sy+30),(mx-tw*1.1,hy),(mx-tw*1.4,hy+220),(mx,hy+234),(mx+tw*1.4,hy+220),(mx+tw*1.1,hy),(mx+tw*.9,sy+30),(mx,sy+4)]),(52,46,64),7.5,.12); [line([(mx+q*tw*.4,sy+120),(mx+q*tw*.7,hy+214)],5,(30,26,40)) for q in(-1,0,1)]; [shp(poly((mx+q*4,sy+20),(mx+q*34,sy+20),(mx+q*40,sy+100),(mx+q*8,sy+100)),WH,5.5,.05) for q in(-1,1)]
def d_susp(mx,sy,tw,hy,wd,yaw,t): [line([(mx+q*tw*.52,sy+20),(mx+q*tw*.44,hy+20)],20,(150,70,60)) for q in(-1,1)]; shp(poly((mx-10,sy+8),(mx+10,sy+8),(mx+18,sy+130),(mx,sy+152),(mx-18,sy+130)),(40,96,120),5.5,.1); [G.c.drawOval(R(mx+a-w,hy+b-w*.7,2*w,1.4*w),P((50,44,70),150)) for a,b,w in((-50,-80,16),(44,-40,12),(-30,-20,9))]
CAST.update(
 josh=dict(sk=(246,198,162),top=(110,130,90),leg=(110,96,90),hair=(84,54,44),hat=lambda *a:h_top(*a,col=(74,64,70),band=(214,150,60)),beard='full',nose='round',face=(1.04,1.0),wide=1.08,dress=d_coat((110,130,90),(240,206,120),(200,60,70))),
 joshb=dict(sk=(240,196,166),top=(140,132,120),leg=(110,96,90),hair=(84,54,44),hat='none',beard='full',nose='round',face=(1.04,1.0),wide=1.02,dress=d_coat((128,122,112),(180,170,150),(150,130,130))),
 emp=dict(sk=(246,198,162),top=NAVY,leg=(70,84,140),hair=(84,54,44),hat=h_emp,beard='full',nose='round',face=(1.04,1.0),wide=1.12,dress=d_emp,epau=1),
 empg=dict(sk=(242,198,168),top=NAVY,leg=(70,84,140),hair=(150,136,132),hat=h_emp,beard='full',nose='round',face=(1.04,1.0),wide=1.10,dress=d_emp,epau=1),
 editor=dict(sk=(250,206,170),top=(250,246,234),leg=(96,84,100),hair=(214,120,56),hat=h_pencil,beard='tache',nose='long',face=(.90,1.12),wide=.90,dress=d_susp),
 barb=dict(sk=(248,194,158),top=(64,84,120),leg=(56,62,90),hair=(206,96,48),hat=lambda *a:h_cop(*a,col=(84,104,136)),beard='tache',nose='big',face=(1.0,1.06),wide=1.0,dress=d_uni((64,84,120),True)),
 chief=dict(sk=(238,180,144),top=(46,58,104),leg=(46,58,104),hair=(214,208,204),hat=h_cop,beard='tache',nose='round',face=(1.20,.98),wide=1.38,dress=d_uni((46,58,104),True)),
 cop2=dict(sk=(206,146,106),top=(46,58,104),leg=(46,58,104),hair=(50,38,40),hat=h_cop,beard='tache',nose='button',face=(1.02,1.02),wide=1.0,dress=d_uni((46,58,104),True)),
 cop3=dict(sk=(250,208,176),top=(46,58,104),leg=(46,58,104),hair=(196,140,70),hat=h_cop,nose='long',face=(.86,1.14),wide=.84,dress=d_uni((46,58,104),True)),
 sold=dict(sk=(244,192,152),top=(58,80,150),leg=(130,160,206),hair=(110,70,48),hat=h_kepi,beard='tache',nose='button',face=(1.0,1.02),wide=1.0,dress=d_uni((58,80,150))),
 sold2=dict(sk=(226,164,124),top=(58,80,150),leg=(130,160,206),hair=(60,44,44),hat=h_kepi,beard='stubble',nose='long',face=(.88,1.12),wide=.90,dress=d_uni((58,80,150))),
 cong1=dict(sk=(248,190,156),top=(62,56,76),leg=(62,56,76),hair=(236,232,228),hat=h_side,nose='big',face=(1.20,1.0),wide=1.36,dress=d_coat((62,56,76),(206,160,90),(60,60,80))),
 cong2=dict(sk=(244,200,168),top=(96,70,76),leg=(80,70,80),hair=(110,80,60),hat=h_side,nose='long',face=(.88,1.14),wide=.90,dress=d_coat((96,70,76),(150,176,190),(90,40,60))),
 cong3=dict(sk=(236,176,138),top=(70,90,96),leg=(70,76,90),hair=(60,46,48),hat='none',beard='full',nose='round',face=(1.06,1.0),wide=1.12,dress=d_coat((70,90,96),(226,190,110),(50,50,70))),
 judge=dict(sk=(250,200,168),top=(52,46,64),leg=(52,46,64),hair=(240,238,232),hat=h_side,nose='long',face=(1.0,1.1),wide=1.1,dress=d_robe,facefn=glasses),
 miner=dict(sk=(232,170,128),top=(206,76,62),leg=(84,104,150),hair=(110,70,50),hat=h_cow,beard='full',nose='big',face=(1.08,1.0),wide=1.14),
 mrs=dict(sk=(252,212,182),top=(210,110,140),leg=(58,44,60),hair=(120,66,46),hat=h_mrs((150,60,100)),nose='button',face=(1.0,1.0),wide=.84,dress=gown((210,110,140)),facefn=lash),
 mrs2=dict(sk=(196,134,98),top=(70,150,150),leg=(58,44,60),hair=(48,36,42),hat=h_mrs((226,150,60)),nose='button',face=(1.04,.98),wide=.88,dress=gown((70,150,150)),facefn=lash),
 bkr=dict(sk=(246,196,160),top=(250,248,240),leg=(110,100,120),hair=(90,60,48),hat='chef',beard='tache',nose='big',face=(1.16,.96),apron=1,wide=1.30),
 cens=dict(sk=(248,204,172),top=(150,120,86),leg=(100,86,84),hair=(150,110,70),hat=h_bowler,nose='long',face=(.86,1.14),wide=.84,dress=d_coat((150,120,86),(230,210,170),(70,110,90)),facefn=glasses),
 club1=dict(sk=(246,192,156),top=(74,60,84),leg=(96,88,104),hair=(214,208,204),hat=h_top,beard='tache',nose='round',face=(1.12,1.0),wide=1.24,dress=d_coat((74,60,84),(220,180,110))),
 club2=dict(sk=(238,184,146),top=(60,84,96),leg=(96,88,104),hair=(90,60,50),hat=lambda *a:h_top(*a,col=(96,74,66),band=(60,100,110)),beard='full',nose='big',face=(1.0,1.06),wide=1.04,dress=d_coat((60,84,96),(210,150,120))),
 kid2=dict(sk=(250,206,170),top=(240,170,70),leg=(110,96,84),hair=(120,72,46),hat=MP.h_cap,nose='button',face=(1.12,.96),wide=.84),
 dad36=dict(sk=(246,196,158),top=(120,140,170),leg=(100,96,110),hair=(80,54,46),hat=h_36,nose='round',face=(1.02,1.02),wide=1.06,dress=d_coat((120,140,170),(240,236,226),(200,70,70))),
 mom36=dict(sk=(252,212,182),top=(220,90,80),leg=(58,44,60),hair=(196,110,60),hat=h_wave,nose='button',face=(1.0,1.0),wide=.84,dress=gown((220,90,80)),facefn=lash),
)
def epau(yaw,wd,oy=0,t=0):
    tw=128*wd*(1-.14*abs(yaw)); cx=14*yaw; sy=-610+oy
    for q in(-1,1):
        x=cx+q*(tw-22)*(1-.16*abs(yaw))-6*yaw; [line([(x+i*15,sy+52),(x+i*19+4*math.sin(t*5+i),sy+92)],12) for i in range(-4,5)]; [line([(x+i*15,sy+52),(x+i*19+4*math.sin(t*5+i),sy+90)],6.5,GOLD) for i in range(-4,5)]; shp(sm([(x-72,sy+52),(x-60,sy+18),(x,sy+6),(x+60,sy+18),(x+72,sy+52),(x,sy+66)]),GOLD,7,.16,True); star(x,sy+38,15,(226,60,70),4)
_man=cast.man
def man(kind,x,y,s,t,**k):
    K=CAST[kind]
    if K.get('epau'):
        h0=k.get('held'); w=k.get('walk'); oy=0 if w is None else -(34 if k.get('run') else 15)*abs(math.sin(w*2*math.pi)); oy+=k.get('crouch',0)*150; ya=k.get('yaw',0.)
        k['held']=lambda a,b:(epau(ya,K['wide'],oy,t),h0 and h0(a,b))
    _man(kind,x,y,s,t,**k)
# ------------------------------------------------------------ the pigeon: his most loyal subject
def pigeon(x,y,k,t,look=(0,0),mood='smile',flip=False,hat=None,salute=False,walk=False,seed=0,eyes=1.):
    """faces right, y = feet, about 200 tall"""
    B=(128,146,186); b=4*math.sin(t*3+seed); c=G.c
    with at(x,y-(10*abs(math.sin(t*9)) if walk else 0)*k,k,0,-k if flip else k):
        [tube([(q*18+(14*math.sin(t*9+q) if walk else 0),0),(q*14,-40)],9,(240,120,90),5) for q in(-1,1)]; [line([(q*18+a+(14*math.sin(t*9+q) if walk else 0),4),(q*18+(14*math.sin(t*9+q) if walk else 0),-4)],7,(200,80,70)) for q in(-1,1) for a in(-10,14)]
        shp(sm([(-70,-50),(-130,-60),(-138,-84),(-80,-96)]),dk(B,.8),6.5,.1); shp(sm([(-86,-70),(-50,-120),(10,-136),(56,-112),(60,-64),(20,-32),(-40,-32)]),B,7.5,.14,True)
        if salute: shp(sm([(10,-90),(54,-110),(92,-160+b),(70,-168+b),(30,-130),(0,-110)]),dk(B,.86),6.5,.1)
        else: shp(sm([(-90,-74),(-40,-108),(14,-96),(20,-70),(-30,-50)]),dk(B,.86),6.5,.1)
        [line([(-60,-70+i*9),(-6,-76+i*9)],5,dk(B,.55)) for i in(0,1)]
        with at(0,b): shp(sm([(22,-110),(14,-160),(36,-206),(76,-206),(94,-170),(80,-120),(50,-92)]),B,7.5,.1); shp(sm([(18,-122),(50,-134),(84,-124),(72,-100),(44,-92),(22,-100)]),(120,200,170),0,0); line([(20,-122),(50,-132),(84,-122)],5); ink(sm([(22,-110),(14,-160),(36,-206),(76,-206),(94,-170),(80,-120),(50,-92)]),7.5); shp(sm([(88,-172),(130,-156),(90,-146)]),(250,180,80),6,.1); shp(ell(92,-172,12,8),WH,5,0)
        with at(0,b):
            p=ell(60,-172,19,20*eyes); c.drawPath(p,P((255,250,230))); c.save(); c.clipPath(p,True); c.drawCircle(60+look[0]*8,-172+look[1]*8,9.5,P(IN)); c.drawCircle(57+look[0]*8,-176+look[1]*8,3,P(WH)); eyes<.7 and c.drawRect(R(30,-206,60,28),P(dk(B,.9))); c.restore(); ink(p,6)
            line([(42,-202 if mood!='mad' else -206),(78,-204 if mood!='mad' else -192)],7)
            if hat=='emp':
                with at(52,-204,.34,-6): feather(-60,-60,1.,-16,t); shp(rr(-110,-180,220,180,18),(120,92,84),14,.12); shp(rr(-114,-52,228,50,8),GOLD,12,.1); shp(ell(0,0,170,28),(120,92,84),14,.1)
# ------------------------------------------------------------ things
def note(x,y,k,r=0,L=('I AM THE','EMPEROR','OF THE U.S.'),seal=True):
    with at(x,y,k,r): G.c.drawRect(R(-140,-160,300,350),P((40,20,40),70)); shp(rr(-150,-172,300,350,6),PAP,8,.04); [text(q,0,-96+i*58,50 if i!=1 else 58,(190,44,48) if i==1 else IN,'head',mw=256) for i,q in enumerate(L)]; [line([(-104,76+i*26),(104-i*50,76+i*26)],6,(150,136,130)) for i in range(2)]; seal and (shp(ell(86,130,34,34),(206,50,56),6,.14),star(86,130,17,GOLD,3))
def order(x,y,k,r=0,a='FIRE CONGRESS',b=0.,done=False,z=62):
    """an imperial order. b = how far the stamp has come down 0..1"""
    with at(x,y,k,r):
        G.c.drawRect(R(-220,-252,470,540),P((40,20,40),70)); shp(rr(-236,-266,470,540,8),PAP,9,.04); [line([(-206,q),(204,q)],5,GD) for q in(-236,242)]; text('ORDER',0,-160,76,IN,'serif'); text('of the Emperor',0,-112,36,(120,90,90),'serif'); L=a.split('|'); [text(l,0,-92+z*.80+i*z*1.08,z,(40,60,140),'head',mw=410) for i,l in enumerate(L)]; text('Norton I.',70,206,54,IN,'serif'); shp(ell(-140,180,44,44),(206,50,56),7,.14); star(-140,180,22,GOLD,4)
        if b>0: stamp_(0,150,.92*(1+1.2*(1-b)),-13,'DONE' if done else 'IGNORED',(40,150,80) if done else (214,40,50))
def stamp_(x,y,k,r,q,col):
    with at(x,y,k,r): z=108; m=F('head',z).measureText(q)/2+34; p=rr(-m,-74,2*m,140,16); G.c.drawPath(p,P((255,250,236),225)); G.c.drawPath(p,LN(15,col)); text(q,0,38,z,col,'head')
def sackr(x,y,k,r=0,col=(240,226,190),flip=1):
    with at(x,y,k,r,k*flip): shp(sm([(-100,0),(-116,-110),(-84,-190),(-94,-220),(0,-204),(94,-220),(84,-190),(116,-110),(100,0),(0,8)]),col,8,.14); text('RICE',0,-78,74,(190,60,56),'head'); line([(-84,-190),(0,-180),(84,-190)],7,(170,120,80))
def tall(x,y,k,t=0,flip=1,sail=(255,250,236),seed=0,rice=False):
    """square-rigged cargo ship, 1852. y = waterline, about 900 long"""
    with at(x,y,k,1.6*math.sin(t*1.2+seed),k*flip):
        for m,h in((-230,470),(20,560),(250,480)):
            tube([(m,-90),(m,-h)],14,(140,92,66),6); hs=(h-130)/2
            for j in range(2): yy=-h+30+j*hs; w=88+j*34; shp(sm([(m-w,yy),(m+w,yy),(m+w+24,yy+hs*.45),(m+w+4,yy+hs*.86),(m-w+14,yy+hs*.86),(m-w+30,yy+hs*.45)]),sail,7.5,.10); line([(m-w-10,yy),(m+w+10,yy)],9)
            a=[(m+i*16,-h-24+4*math.sin(t*7-i)) for i in range(5)]; shp(sm(a+[(p,q+28) for p,q in a[::-1]]),(214,60,60),4.5,0)
        tube([(400,-120),(540,-190)],13,(140,92,66),6); line([(530,-186),(260,-440)],4); shp(sm([(-430,-150),(-380,-110),(300,-104),(440,-140),(380,30),(-340,34)]),(120,74,60),9,.16); line([(-404,-84),(406,-82)],14,(250,206,110)); [shp(rr(-300+i*110,-60,42,34,4),(60,44,50),5,0) for i in range(6)]; rice and [sackr(-180+i*110,-104,.62,(-5,4,-3,6)[i],flip=flip) for i in range(4)]
        line([(-450+i*56,42+7*math.sin(t*4+i*1.2)) for i in range(17)],12,(236,250,252))
def cablecar(x,y,k,t,flip=1,riders=True):
    """1870s street car. y = rail, 560 wide"""
    j=4*math.sin(t*18)
    with at(x,y,k,0,k*flip): shp(rr(-260,-90+j,520,56,8),(190,54,58),8,.1); [tube([(q,-90+j),(q,-300+j)],16,(230,190,110),6) for q in(-240,-90,60,240)]; shp(rr(-90,-270+j,330,180,8),(196,62,60),8,.08); [shp(rr(-66+i*102,-244+j,78,92,6),(255,240,190),6,0) for i in range(3)]; shp(sm([(-290,-296+j),(-270,-336+j),(0,-356+j),(270,-336+j),(290,-296+j)]),(70,110,110),8,.1); shp(rr(-60,-140+j,270,34,5),(255,226,140),5,0); text('MARKET ST.',74,-114+j,30,(110,40,50),'serif'); [wheel(q,-26,28,t*8) for q in(-150,150)]
def money(x,y,k,r=0,v='50'):
    with at(x,y,k,r): G.c.drawRect(R(-200,-92,420,206),P((40,20,40),60)); shp(rr(-210,-104,420,208,8),(206,232,190),8,.04); G.c.drawPath(rr(-192,-86,384,172,6),LN(5,(70,130,90))); [text(v+'¢',q*150,-40,44,(40,100,70),'head') for q in(-1,1)]; text('EMPEROR NORTON',0,64,36,(40,90,64),'serif',mw=330); shp(ell(0,-16,58,54),(250,246,226),5,0); shp(ell(0,-2,24,26),(246,198,162),4,0); shp(sm([(-24,4),(24,4),(16,34),(0,40),(-16,34)]),(84,54,44),4,0); shp(rr(-20,-56,40,34,4),(120,92,84),4,0); line([(-28,-22),(28,-22)],7); line([(12,-40),(34,-62)],8,(236,70,80))
def coins(x,y,k,n=5,seed=1): r=rng(seed); [shp(ell(x+(i-(n-1)/2)*58*k+r.uniform(-6,6),y+r.uniform(-8,8),30*k,24*k),((236,190,90),(210,214,224))[i%2],5,.16) for i in range(n)]
def capitol(x,y,k,built=True):
    W_=(250,246,238)
    with at(x,y,k):
        shp(rr(-420,-170,840,170,4),W_,8,.06); [shp(rr(-396+i*62,-150,30,140,3),(206,216,230),5,.0) for i in range(13)]; shp(rr(-160,-230,320,230,4),W_,8,.06); [shp(rr(-140+i*52,-206,24,196,3),(206,216,230),5,0) for i in range(6)]; shp(poly((-180,-230),(0,-300),(180,-230)),W_,8,.1); shp(rr(-96,-380,192,100,4),W_,8,.08); [shp(rr(-80+i*34,-366,16,76,3),(206,216,230),4.5,0) for i in range(5)]; 
        if built: shp(sm([(-104,-380),(-92,-470),(0,-530),(92,-470),(104,-380)]),W_,8,.12); shp(rr(-22,-570,44,46,6),W_,6,.1); tube([(0,-570),(0,-650)],8,(120,120,140),4); f=[(i*16,-648) for i in range(6)]; shp(sm([(a,b) for a,b in f]+[(a,b+44) for a,b in f[::-1]]),(214,54,60),5,0)
        else:   # the dome was a building site until 1863
            [line([(q*100,-380),(q*78,-440),(q*70,-470)],10,(120,110,120)) for q in(-1,-.5,0,.5,1)]; line([(-92,-420),(92,-420)],8,(120,110,120)); tube([(0,-380),(0,-640)],11,(150,100,70),5); tube([(0,-600),(150,-690)],11,(150,100,70),5); line([(150,-690),(0,-640),(-60,-400)],4); line([(150,-690),(150,-560)],5); shp(rr(126,-560,48,34,4),(206,200,196),6,.1)
def gavel(x,y,k,a):
    with at(x,y,k,a): tube([(0,0),(230,0)],26,(150,92,64),7); shp(rr(196,-80,96,160,14),(170,106,70),9,.16); [line([(196,q),(292,q)],8,GOLD) for q in(-46,46)]
def lamp(x,y,k,on=True):
    with at(x,y,k): tube([(0,0),(0,-470)],20,(60,66,84),7); shp(rr(-38,-30,76,30,6),(60,66,84),7,.1); on and glow(0,-540,300,(255,220,130),170); shp(poly((-34,-480),(-50,-590),(50,-590),(34,-480)),(255,232,150) if on else (180,210,220),8,0); shp(poly((-60,-590),(0,-640),(60,-590)),(60,66,84),7,.1)
def house(x,y,w,h,col,seed=1,trim=(255,250,238),lit=False):
    """painted San Francisco row house with a bay window"""
    g=(255,232,150) if lit else (170,214,230); shp(rr(x,y-h,w,h+300,3),col,7,.04); shp(poly((x-14,y-h),(x+w*.5,y-h-w*.46),(x+w+14,y-h)),dk(col,.82),7,.08); shp(ell(x+w*.5,y-h-w*.15,w*.08,w*.08),g,5,0); shp(rr(x-10,y-h-10,w+20,24,4),trim,6,.05)
    b=x+w*.12; bw=w*.44; [ (shp(poly((b,y-h*(.94-.44*j)),(b+bw,y-h*(.94-.44*j)),(b+bw+10,y-h*(.60-.44*j)),(b-10,y-h*(.60-.44*j))),mix(col,WH,.25),6,.05),[shp(rr(b+bw*(.06+.32*i),y-h*(.90-.44*j),bw*.25,h*.24,4),g,5,0) for i in range(3)],shp(rr(b-16,y-h*(.60-.44*j),bw+32,14,3),trim,5,0)) for j in range(2)]
    shp(rr(x+w*.66,y-h*.90,w*.22,h*.28,12),g,5,0); shp(rr(x+w*.66,y-h*.40,w*.22,h*.40,8),(130,70,64),6,.08); G.c.drawCircle(x+w*.84,y-h*.18,6,P(GOLD))
def susp(x0,x1,y,h,n=2,w=1.,col=(150,166,190),t=0,cars=False,build=1.):
    """suspension bridge from x0 to x1, deck height y. build 0..1 draws it from left to right"""
    c=G.c; L=x1-x0; c.save(); build<1 and c.clipRect(R(x0-60,-200,(L+120)*build,G.H+400)); T=[x0+L*(i+.5)/n for i in range(n)]; top=y-h; pts=[(x0,y)]
    f=lambda x:next(((top+(y-14*w-top)*(1-((x-(a+b)/2)/((b-a)/2))**2) if a!=x0 and b!=x1 else lerp(*((y,top) if a==x0 else (top,y)),(x-a)/(b-a))-(0 if a==x0 or b==x1 else 0)) for a,b in zip([x0]+T,T+[x1]) if a<=x<=b),y)
    for q in np.arange(x0+20*w,x1-10*w,34*w): line([(q,f(q)),(q,y)],3.4*w,mix(col,IN,.35))
    C=[(q,f(q)) for q in np.linspace(x0,x1,90)]; c.drawPath(poly(*C,close=False),LN(13*w)); c.drawPath(poly(*C,close=False),LN(6.5*w,mix(col,WH,.3)))
    for a in T: [shp(rr(a+q*20*w-8*w,top-12*w,16*w,h+170*w,3),col,6*w,.1) for q in(-1,1)]; [line([(a-20*w,b),(a+20*w,b+30*w)],5*w,dk(col,.8)) or line([(a+20*w,b),(a-20*w,b+30*w)],5*w,dk(col,.8)) for b in np.arange(top+10*w,y-20*w,52*w)]; shp(rr(a-46*w,y+130*w,92*w,60*w,6),(206,200,196),6*w,.12)
    shp(rr(x0-10,y-6*w,L+20,26*w,3),col,7*w,.1); c.restore()
    if cars: [car36(x0+((i*97*w+t*70*w)%(L)),y-6*w,.20*w*2.2,t,((214,70,64),(60,120,170),(240,190,80),(70,150,120),(250,246,236))[i%5]) for i in range(int(L/(150*w)))]
def car36(x,y,k,t=0,col=(214,70,64),flip=1,win=None):
    """1930s car. y = wheels, 460 long, faces right"""
    j=3*math.sin(t*16)
    with at(x,y,k,0,k*flip):
        shp(sm([(-190,-70+j),(-180,-150+j),(-130,-226+j),(20,-232+j),(76,-160+j),(190,-146+j),(214,-70+j)]),col,9,.12); q=sm([(-128,-154+j),(-108,-204+j),(8,-208+j),(48,-154+j)]); shp(q,(200,230,240),7,0)
        if win: G.c.save(); G.c.clipPath(q,True); win(); G.c.restore(); ink(q,7)
        line([(-40,-206+j),(-40,-156+j)],9); [shp(sm([(a-74,-44+j),(a-50,-108+j),(a+50,-108+j),(a+80,-44+j)]),dk(col,.84),8,.1) for a in(-130,130)]; shp(ell(216,-110+j,16,22),(255,240,170),6,.1); shp(rr(-226,-50+j,460,18,8),(214,218,228),6,.1); [ (shp(ell(a,-40,42,42),(50,44,56),7,0),shp(ell(a,-40,20,20),(236,236,240),5,0)) for a in(-130,130)]
def metro(x,y,k,t=0,n=3):
    """silver train in the tunnel. y = rail"""
    with at(x,y,k):
        for i in range(n): a=-i*470; shp(rr(a-450,-200,450,170,20),(206,214,226),9,.12); line([(a-446,-66),(a-6,-66)],20,(60,130,200)); [shp(rr(a-424+j*84,-176,62,76,8),(255,240,180),6,0) for j in range(5)]; [shp(ell(a-q,-24,22,22),(60,56,70),6,0) for q in(90,150,310,370)]
        shp(sm([(-20,-200),(40,-180),(86,-110),(90,-40),(-20,-32)]),(206,214,226),9,.12); shp(sm([(0,-176),(36,-160),(64,-110),(0,-108)]),(70,90,120),6,0); glow(100,-70,200,(255,244,190),170); shp(ell(76,-70,13,15),(255,244,190),5,0)
def candle(x,y,k,t,seed=0):
    with at(x,y,k): glow(0,-190,200,(255,206,120),120); shp(rr(-20,-140,40,140,8),(255,248,226),7,.14); shp(rr(-44,-10,88,26,8),GOLD,7,.12); w=5*math.sin(t*9+seed); shp(sm([(-14,-146),(w-4,-206),(14,-150),(0,-138)]),(255,196,80),5,0)
def rose(x,y,k,col=(226,70,90)): shp(ell(x,y,26*k,24*k),col,5.5*min(1,k+.2),.14); line([(x-12*k,y),(x,y-10*k),(x+10*k,y+2*k),(x,y+10*k)],4*k,dk(col,.6))
def hatstand(x,y,k,t=0):
    """his hat on a cushion"""
    with at(x,y,k): shp(rr(-150,-250,300,250,10),(150,92,80),9,.1); shp(rr(-130,-224,260,200,6),(176,112,92),6,.05); shp(sm([(-170,-250),(-150,-306),(0,-316),(150,-306),(170,-250),(0,-238)]),(120,60,110),8.5,.14); c=G.c; c.save(); c.translate(0,-316); h_emp(140,10,0,-20,0,.3,(0,0,0,0) if False else (84,54,44),t) if False else (feather(-70,-90,1.,-20,t),shp(rr(-112,-196,224,190,20),(120,92,84),8,.14),shp(rr(-114,-56,228,48,6),GOLD,6.5,.1),shp(sm([(-190,-28),(0,0),(190,-28),(150,20),(0,30),(-150,20)]),(120,92,84),8,.14),[shp(ell(-60+20*math.cos(a),-34+20*math.sin(a),15,15),(226,60,70),5,.1) for a in np.arange(0,6.2,1.047)],shp(ell(-60,-34,13,13),GOLD,5,.1)); c.restore()
def cane(a,b,c_=0,L=300): tube([(a+10,b-20),(a+16,b+L)],15,(110,66,50),6); shp(ell(a+10,b-34,24,22),GOLD,6,.16)
# ------------------------------------------------------------ painted places
def houses(y,k=1.,lit=False,n=None,slope=0.):
    Q=((240,170,150),(150,206,196),(250,214,130),(176,190,226),(236,140,130),(196,220,150),(250,196,170)); n=n or X(6,3); w=G.W/n*1.0; [house(i*w+6,y+slope*(i-n/2),w-12,X(430,620)*k+(i%2)*50,tuple(Q[i%7]) if not lit else mix(Q[i%7],(60,60,120),.55),i,lit=lit and i%2==0) for i in range(n)]
def cobble(y,col=(200,178,160),ln=(150,126,118)):
    G.c.drawRect(R(-20,y,G.W+40,G.H),P(col)); line([(-20,y),(G.W+20,y)],8)
    for j in range(14):
        yy=y+18+j*j*3.4+j*16
        if yy<G.H: [line([(x-26-j*2,yy),(x-10,yy-7-j*.5),(x+14,yy-6-j*.5),(x+28+j*2,yy+2)],4.5,ln) for x in np.arange(-40+(j%2)*50,G.W+60,100+j*9)]
def p_town():
    sky([(86,180,236),(176,226,244),(255,240,206)],((.16,.09,1.1),(.62,.06,.95),(.92,.13,1.1))); y=G.H*.66; hills(y-X(330,560),((150,200,150),(130,186,140)),7,60,.12); [shp(rr(G.W*a,y-X(420,700)-h+30,X(70,60),h,2),q,4.5,.06) for a,h,q in((.05,60,(250,230,210)),(.10,84,(230,180,160)),(.30,70,(250,240,220)),(.44,90,(220,200,170)),(.58,64,(250,220,200)),(.76,84,(240,200,170)),(.9,66,(250,236,214)))]; houses(y); shp(rr(-40,y-8,G.W+80,50,0),(222,208,194),7,0); cobble(y+42)
def p_nite():
    """rainy corner of California Street, 1880"""
    sky([(44,50,100),(76,84,140),(120,120,160)],((.2,.10,1.5,(98,102,150),(70,74,122)),(.7,.08,1.7,(104,106,154),(72,76,126)))); y=G.H*.66; houses(y,lit=True); shp(rr(-40,y-8,G.W+80,50,0),(120,118,150),7,0); cobble(y+42,(92,92,130),(66,66,104)); [G.c.drawOval(R(G.W*a,G.H*b,X(260,220),40),P((150,156,200),150)) for a,b in((.1,.86),(.55,.80),(.72,.93))]
def p_news():
    """newspaper office with the big press"""
    grad([(236,190,130),(250,214,156)],0,G.H); y=G.H*.74; [line([(a,0),(a,y)],5,(214,160,106)) for a in np.arange(10,G.W,X(130,110))]; x,yy,w,h=X((130,120,400,420),(70,330,330,440)); window(x,yy,w,h,lambda a,b,c_,d:(G.c.drawRect(R(a,b,c_,d),P((150,214,240))),[shp(rr(a+q*c_,b+d*(1-e),c_*.26,d,2),z,5,.1) for q,e,z in((-.04,.5,(240,170,150)),(.24,.62,(150,206,196)),(.52,.46,(250,214,130)),(.78,.6,(176,190,226)))])); floor(y,(176,112,80)); X0=X(1500,860); K=(74,84,104); shp(rr(X0-230,y-X(420,520),60,X(440,540),8),K,8,.12); shp(rr(X0+170,y-X(420,520),60,X(440,540),8),K,8,.12); shp(rr(X0-260,y-X(450,560),520,60,10),K,8,.12); [shp(ell(X0,y-q,150,70),(150,160,180),8,.16,True) for q in(X(330,410),)]; shp(rr(X0-170,y-X(230,280),340,40,5),(150,92,70),8,.1); shp(rr(X0-150,y-X(256,308),300,28,2),PAP,6,0); shp(rr(X0-190,y-40,380,60,6),(150,92,70),8,.1); G.W>G.H and line([(620,130),(1180,130)],5); [ (shp(rr(X(650,40)+i*X(130,130),X(134,304),100,136,2),PAP,5,.03),[line([(X(650,40)+i*130+16,X(134,304)+40+j*22),(X(650,40)+i*130+84,X(134,304)+40+j*22)],4,(160,146,140)) for j in range(4)],text('NEWS',X(650,40)+i*130+50,X(134,304)+28,26,IN,'serif')) for i in range(4 if G.W>G.H else 0)]
def p_bay():
    """San Francisco Bay before any bridge: Goat Island in the middle"""
    sky([(80,172,234),(170,222,242),(255,236,200)],((.14,.10,1.2),(.50,.07,.9),(.86,.13,1.2))); y=G.H*.54; shp(sm([(-80,y+20),(0,y-70),(G.W*.2,y-X(120,150)),(G.W*.45,y-80),(G.W*.7,y-X(140,170)),(G.W*.9,y-90),(G.W+80,y-60),(G.W+80,y+20)]),(150,190,190),7,.08); swell(y,(56,160,190),2,5); goat_i(G.W*.52,y+X(40,60),X(1.,.9)); swell(y+X(44,64),(42,142,180),4,7); swell(y+G.H*.17,(32,122,168),6,10); ripple(y+40,G.H,40,5)
def goat_i(x,y,k): shp(sm([(x-230*k,y+10),(x-190*k,y-50*k),(x-70*k,y-150*k),(x+60*k,y-160*k),(x+180*k,y-60*k),(x+240*k,y+10)]),(110,170,96),8*k,.14,True); [bush(x+a*k,y-b*k,.34*k,(70,140,84),i,5) for i,(a,b) in enumerate(((-120,60),(-30,120),(60,110),(130,50),(10,40)))]
def p_wharf():
    p_bay(); yy=G.H*.78; G.c.drawRect(R(-10,yy,G.W+20,G.H),P((190,140,98))); line([(-10,yy),(G.W+10,yy)],9); [line([(-10,yy+i*X(44,60)),(G.W+10,yy+i*X(44,60))],5,(134,92,70)) for i in range(1,8)]; [shp(rr(G.W*a-26,yy-54,52,80,10),(110,80,70),8,.16) for a in(.06,.35,.66,.94)]
def p_court():
    grad([(120,84,76),(156,108,86)],0,G.H); y=G.H*.74; [shp(rr(x,X(60,260),X(200,170),y-X(120,330),6),(140,96,78),7,.05) for x in np.arange(-20,G.W,X(230,196))]; floor(y,(110,70,64)); a=X(960,540); shp(rr(a-X(470,420),X(500,900),X(940,840),y-X(500,900)+40,8),(176,110,74),9,.08); [shp(rr(a-X(430,390)+i*X(300,268),X(560,980),X(260,234),y-X(590,1010),6),(156,94,66),6,.05) for i in range(3)]; shp(rr(a-X(500,450),X(470,866),X(1000,900),44,6),(206,136,90),8,.08)
def p_cong():
    """the hall of Congress"""
    grad([(214,170,120),(240,206,150)],0,G.H); y=G.H*.70; [shp(rr(x,X(30,250),X(70,60),y-X(30,250),6),(250,240,220),8,.12) for x in np.linspace(X(60,40),G.W-X(130,100),X(6,4))]; shp(rr(-20,X(10,230),G.W+40,60,0),(250,240,220),8,.06); a=X(960,540); [shp(sm([(a+q*20,X(110,340)),(a+q*250,X(120,350)),(a+q*230,X(300,560)),(a+q*150,X(420,700)),(a+q*70,X(260,480))]),((206,60,64),(70,96,170))[q>0],8,.12) for q in(-1,1)]; shp(ell(a,X(170,400),84,84),GOLD,8,.14); star(a,X(170,400),56,(255,248,230),6); floor(y,(170,70,76),12); 
    for r_ in range(2): yy=y+X(10,20)+r_*X(110,150); [shp(rr(x,yy,X(230,240),X(64,80),8),(150,96,66),8,.1) for x in np.arange(-60+r_*90,G.W,X(290,300))]
def p_fort():
    """the army post"""
    sky([(100,180,226),(190,228,236),(255,240,210)],((.2,.12,1.2),(.7,.09,1.2))); y=G.H*.62; swell(y-60,(96,170,196),3,4); hills(y,((150,190,120),(130,176,110)),5,30,.12); [ (shp(rr(G.W*a,y-X(170,200),X(330,250),X(190,220),4),(250,240,220),8,.06),shp(poly((G.W*a-26,y-X(166,196)),(G.W*a+X(165,125),y-X(280,320)),(G.W*a+X(356,276),y-X(166,196))),(196,96,80),8,.1),[shp(rr(G.W*a+X(40,30)+i*X(100,74),y-X(120,140),X(56,46),X(70,84),4),(120,170,200),6,0) for i in range(3)]) for a in X((.04,.30,.76),(-.04,.62))]; x=G.W*X(.60,.46); tube([(x,y+20),(x,y-X(420,640))],14,(240,236,226),6); [shp(sm([(x+8,y-X(416,636)+i*22),(x+90,y-X(424,644)+i*22),(x+190,y-X(412,632)+i*22),(x+190,y-X(390,610)+i*22),(x+90,y-X(402,622)+i*22),(x+8,y-X(394,614)+i*22)]),((214,54,60),(250,248,240))[i%2],4,0) for i in range(6)]; shp(rr(x+8,y-X(418,638),80,66,2),(50,70,150),5,0); G.c.drawRect(R(-10,y+G.H*.10,G.W+20,G.H),P((226,200,150))); line([(-10,y+G.H*.10),(G.W+10,y+G.H*.10)],7,(170,140,100))
def p_palace():
    """his rented room, nine feet by six"""
    grad([(110,96,120),(150,126,140)],0,G.H); a,b=X((520,1400),(120,960)); y=G.H*.72; G.c.drawRect(R(a,0,b-a,G.H),P((230,206,160))); r=rng(3); [shp(sm([(x,yy-14),(x+12,yy),(x,yy+14),(x-12,yy)]),(210,170,130),0,0) for yy in np.arange(40,y,90) for x in np.arange(a+40,b,100)]; G.c.drawPath(poly((a,y),(b,y),(b+X(160,110),G.H+20),(a-X(160,110),G.H+20)),P((170,116,84))); line([(a,y),(b,y)],8); [line([(a,0),(a,y),(a-X(160,110),G.H+20)],10) if False else (line([(q,0),(q,y)],10),line([(q,y),(q+e*X(160,110),G.H+20)],10)) for q,e in((a,-1),(b,1))]
    x=b-X(300,300); shp(rr(x,X(170,420),X(200,210),X(230,280),6),(110,76,66),8,.06); G.c.drawRect(R(x+18,X(170,420)+18,X(164,174),X(194,244)),P((70,90,150))); glow(x+X(100,105),X(260,520),90,(255,240,190),200); G.c.drawCircle(x+X(100,105),X(260,520),30,P((255,246,210))); [tube([(a+30+i*36,X(150,400)),(a+30+i*36,X(196,446))],10,(120,80,64),5) for i in range(1,5)]; line([(a+40,X(150,400)),(a+210,X(150,400))],14,(120,80,64))
def p_jail():
    grad([(120,124,146),(146,148,166)],0,G.H); y=G.H*.76; [line([((x+(j%2)*70),yy),((x+(j%2)*70),yy+62)],5,(96,98,122)) for j,yy in enumerate(np.arange(0,y,62)) for x in np.arange(0,G.W,140)]; [line([(0,yy),(G.W,yy)],5,(96,98,122)) for yy in np.arange(0,y,62)]; x,yy=X((1360,120),(620,330)); shp(rr(x,yy,260,200,6),(70,96,160),9,.05); glow(x+190,yy+60,90,(255,246,210),200); G.c.drawCircle(x+190,yy+60,26,P((255,246,214))); [tube([(x+40+i*60,yy-4),(x+40+i*60,yy+204)],14,(70,72,92),6) for i in range(4)]; floor(y,(110,106,126)); 
def p_shop():
    """a lunch counter"""
    grad([(110,60,64),(150,80,74)],0,G.H); y=G.H*.74; [ (shp(rr(X(120,60)+i*X(600,520),X(120,340)+j*X(150,190),X(480,440),22,4),(196,130,86),7,.1),[shp(rr(X(150,84)+i*X(600,520)+m*X(74,70),X(120,340)+j*X(150,190)-q,40,q,10),z,6,.12) for m,(q,z) in enumerate(((84,(110,160,110)),(64,(226,170,80)),(92,(130,170,190)),(70,(206,96,80)),(88,(240,220,170)),(60,(150,120,170))))]) for i in range(X(3,2)) for j in range(X(2,2))]; floor(y,(130,86,72)); shp(rr(-20,X(800,1330),G.W+40,60,6),(214,150,96),9,.06); shp(rr(-20,X(858,1388),G.W+40,G.H,0),(150,84,64),9,0); [shp(rr(G.W*i/X(5,3)+30,X(900,1440),G.W/X(5,3)-60,X(130,360),8),(130,70,58),7,.04) for i in range(X(5,3))]
def p_fare():
    """the farewell: a quiet hall with tall coloured windows"""
    grad([(84,72,120),(124,104,146),(160,132,150)],0,G.H); y=G.H*.74; w=X(210,230); Q=((120,150,220),(230,170,120),(130,190,170),(220,130,140),(240,210,140))
    for n,x in enumerate(np.linspace(X(70,50),G.W-w-X(70,50),X(5,3))):
        t0,b0=X(120,470),X(560,1010); p=skia.Path(); p.moveTo(x,b0); p.lineTo(x,t0+w*.6); p.quadTo(x+w*.06,t0+w*.18,x+w/2,t0-w*.2); p.quadTo(x+w*.94,t0+w*.18,x+w,t0+w*.6); p.lineTo(x+w,b0); p.close(); G.c.save(); G.c.clipPath(p,True)
        for j in range(8):
            for i in range(3): G.c.drawRect(R(x+i*w/3,t0-w*.2+j*(b0-t0+w*.2)/8,w/3+1,(b0-t0+w*.2)/8+1),P(mix(Q[(i*2+j*3+n)%5],(90,80,140),.25)))
        [line([(x+i*w/3,t0-w),(x+i*w/3,b0)],6) for i in(1,2)]; [line([(x,t0-w*.2+j*(b0-t0+w*.2)/8),(x+w,t0-w*.2+j*(b0-t0+w*.2)/8)],5) for j in range(1,8)]; G.c.restore(); ink(p,11); glow(x+w/2,(t0+b0)/2,w*1.0,(255,226,170),70); shp(rr(x-16,b0,w+32,22,4),(190,170,176),7,.1)
    floor(y,(110,82,104))
def p_mapb():
    """painted map: San Francisco, Goat Island, Oakland"""
    v=G.H>G.W; G.c.clear(skia.Color(64,156,190)); r=rng(4); [line([(x,y),(x+22,y-8),(x+44,y)],5,(120,196,214)) for x,y in zip(r.uniform(0,G.W,70),r.uniform(0,G.H,70))]; A=[(-80,-80),(G.W*X(.22,.60),-80),(G.W*X(.27,.54),G.H*X(.18,.10)),(G.W*X(.33,.66),G.H*X(.34,.20)),(G.W*X(.31,.52),G.H*X(.52,.25)),(G.W*X(.35,.30),G.H*X(.74,.27)),(G.W*X(.34,.0),G.H*X(1.0,.29)),(G.W*X(.35,-.1),G.H*X(1.1,.29)),(-80,G.H*X(1.1,.30))]
    if not v: shp(sm(A),(196,206,130),10,.05); shp(sm([(G.W*.66,-80),(G.W*.70,G.H*.16),(G.W*.66,G.H*.36),(G.W*.73,G.H*.50),(G.W*.70,G.H*.72),(G.W*.77,G.H*.88),(G.W*.76,G.H*1.1),(G.W+80,G.H*1.1),(G.W+80,-80)]),(206,196,120),10,.05)
    else: shp(sm([(-80,G.H*1.1),(-80,G.H*.72),(G.W*.12,G.H*.66),(G.W*.42,G.H*.695),(G.W*.70,G.H*.665),(G.W*1.1,G.H*.71),(G.W*1.1,G.H*1.1)]),(196,206,130),10,.05); shp(sm([(-80,-80),(-80,G.H*.35),(G.W*.24,G.H*.37),(G.W*.5,G.H*.345),(G.W*.76,G.H*.375),(G.W*1.1,G.H*.34),(G.W*1.1,-80)]),(206,196,120),10,.05)
    a,b=MB['isl'](); shp(sm([(a-70,b+20),(a-50,b-44),(a+10,b-66),(a+66,b-30),(a+70,b+30),(a,b+54)]),(120,176,96),9,.12)
MB=dict(sf=lambda:X((610,520),(540,1310)),isl=lambda:X((980,500),(500,1000)),oak=lambda:X((1330,500),(560,690)))
def p_br36():
    """1936: the bridge is real"""
    sky([(70,164,232),(160,220,244),(255,238,196)],((.12,.10,1.2),(.46,.06,.9),(.90,.12,1.2))); y=G.H*.58; shp(sm([(-80,y+20),(0,y-60),(G.W*.3,y-X(100,130)),(G.W*.6,y-70),(G.W*.85,y-X(130,150)),(G.W+80,y-60),(G.W+80,y+20)]),(150,190,190),7,.08); swell(y,(56,160,190),2,5); goat_i(G.W*X(.84,.88),y+X(50,60),X(1.2,.9)); r=rng(2); [shp(rr(G.W*X(.0,-.02)+i*X(52,36),y+X(60,70)-h,X(48,34),h,2),((240,214,180),(214,180,170),(180,196,214),(250,236,206))[i%4],5,.08) for i in range(X(6,5)) for h in[r.uniform(120,X(330,300))]]; swell(y+X(54,64),(42,142,180),4,7); swell(y+G.H*.18,(32,122,168),6,10); ripple(y+50,G.H,40,5)
def p_road36():
    """on the deck of the bridge"""
    sky([(70,164,232),(160,220,244),(255,238,196)],((.12,.10,1.2),(.86,.12,1.2))); y=G.H*.62; swell(y,(56,160,190),2,5); V=G.W/2; q=(150,166,190); [shp(poly((V+e*w0,y+6),(V+e*w0*1.0,y-h),(V+e*(w0+t_),y-h),(V+e*(w0+t_),y+6)),q,8,.08) for e in(-1,1) for w0,h,t_ in((X(210,150),X(560,900),34),)]; [shp(rr(V-X(240,184),y-b,X(480,368),30,3),q,7,.08) for b in(X(560,900),X(330,560))]; [line([(V+e*X(228,168),y-X(560,900)),(V+e*X(620,400),y-X(330,600)),(V+e*X(1100,700),y-X(20,120))],12,q) for e in(-1,1)]; [line([(V+e*(X(300,210)+i*X(90,60)),y-X(480,800)+i*X(56,90)),(V+e*(X(300,210)+i*X(90,60)),y+10+i*8)],5,(110,124,150)) for e in(-1,1) for i in range(X(8,7))]; G.c.drawPath(poly((V-X(190,130),y),(V+X(190,130),y),(V+X(1300,900),G.H+20),(V-X(1300,900),G.H+20)),P((150,150,164))); [line([(V+e*X(190,130),y),(V+e*X(1300,900),G.H+20)],14,(226,220,214)) for e in(-1,1)]; [shp(poly((V-w,a),(V+w,a),(V+w*1.8,a+h),(V-w*1.8,a+h)),(255,226,120),0,0) for a,w,h in((y+10,3,16),(y+44,5,30),(y+100,9,56),(y+200,16,100),(y+X(360,400),26,160))]
def p_tube():
    """tunnel under the bay, cut open"""
    grad([(120,206,226),(56,150,190),(30,100,150),(24,76,124)],0,G.H); y=G.H*X(.60,.56); line([(-10,G.H*.10),(G.W*.25,G.H*.09),(G.W*.5,G.H*.105),(G.W*.75,G.H*.09),(G.W+10,G.H*.10)],10,(226,246,250)); r=rng(5); [G.c.drawCircle(x,yy,q,LN(4,(190,230,244),150)) for x,yy,q in zip(r.uniform(0,G.W,26),r.uniform(G.H*.14,y-60,26),r.uniform(6,18,26))]; shp(sm([(-80,y-20),(G.W*.2,y-60),(G.W*.5,y-24),(G.W*.8,y-64),(G.W+80,y-20),(G.W+80,G.H+80),(-80,G.H+80)]),(196,160,116),9,.04); [shp(ell(a,b,q*1.4,q),(166,130,98),0,0) for a,b,q in zip(r.uniform(0,G.W,40),r.uniform(y,G.H,40),r.uniform(8,22,40))]; b=y+X(60,90); h=X(270,300); shp(rr(-60,b,G.W+120,h,0),(160,170,184),10,0); G.c.drawRect(R(-60,b+26,G.W+120,h-52),P((64,68,100))); [line([(x,b+30),(x,b+h-30)],6,(84,90,124)) for x in np.arange(20,G.W,X(120,110))]; [glow(x,b+60,80,(255,230,150),150) for x in np.arange(80,G.W,X(240,220))]; line([(-20,b+h-40),(G.W+20,b+h-40)],12,(200,206,220))
PL.update(town=p_town,nite=p_nite,news=p_news,bay=p_bay,wharf=p_wharf,court=p_court,cong=p_cong,fort=p_fort,palace=p_palace,jail=p_jail,shop=p_shop,fare=p_fare,mapb=p_mapb,br36=p_br36,road36=p_road36,tube=p_tube,rayp=PL['rayp'],rayg=PL['rayg'],rayo=PL['rayo'])
cut.BED.update(town=('jungle',.028),nite=('rain',.06),news=(None,0),bay=('sea',.05),wharf=('sea',.05),court=(None,0),cong=(None,0),fort=('wind',.035),palace=('night',.03),jail=(None,0),shop=(None,0),fare=(None,0),mapb=('sea',.03),br36=('sea',.045),road36=('sea',.03),tube=('sea',.03),rayp=(None,0),rayg=(None,0),rayo=(None,0),rayr=(None,0),rayy=(None,0),rayb=(None,0))
if __name__=='__main__':
    names=['town','nite','news','bay','wharf','court','cong','fort','palace','jail','shop','fare','mapb','br36','road36','tube']; import glob; [os.remove(f) for n in names for f in glob.glob(f'/home/claude/ink/cache/{n}_*')]
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in names: A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4 if W>H else 230,H//4 if W>H else 410),interpolation=cv2.INTER_AREA))
        n=4 if W>H else 8; cv2.imwrite(f'/tmp/npl_{W}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),cv2.COLOR_RGB2BGR))
    G.W,G.H=2600,2500; A,s,c=surf(2600,2500); G.c=c; c.clear(skia.Color(150,206,196)); t=1.3
    for i,k in enumerate('josh joshb emp empg editor barb chief cop2 cop3 sold sold2 cong1 cong2 cong3 judge miner mrs mrs2 bkr cens club1 club2 kid2 dad36 mom36'.split()): man(k,150+(i%10)*255,560+(i//10)*560,.50,t,yaw=(.4,-.4,0)[i%3],mth=('smile','grin','big')[i%3])
    pigeon(1500,1650,1.1,t); pigeon(1700,1650,1.1,t,mood='mad',hat='emp',salute=True); note(1900,1550,.6); order(2150,1530,.5,3,'FIRE|CONGRESS',1); order(2420,1530,.5,-3,'BUILD|A BRIDGE',1,True); sackr(120,2000,.8); tall(480,2080,.62,t,rice=True); cablecar(920,2020,.7,t); money(1330,1900,.7,-4); capitol(1700,2050,.55); gavel(2000,2000,.7,-30); lamp(2280,2100,.6); hatstand(2480,2120,.6,t); car36(200,2400,.8,t); metro(1400,2420,.6,t,2); susp(1500,2560,2300,130,3,.8); candle(560,2420,.8,t); coins(700,2400,1.); cv2.imwrite('/tmp/nprops.jpg',cv2.cvtColor(cv2.resize(wash(A[...,:3].copy()),(1690,1625),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
