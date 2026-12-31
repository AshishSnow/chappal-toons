"""everything drawn new for the Mona Lisa theft, Paris 1911 - Florence 1913: people, the painting itself (she reacts), door, trunk, camera, places"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
_s=importlib.util.spec_from_file_location('norprops','/home/claude/ink/norton/props.py'); NP=importlib.util.module_from_spec(_s); _s.loader.exec_module(NP); BP=NP.BP
lash,fringe,bun,gown,h_bowler,h_boater,h_top,d_coat,glasses,paper,window,floor,confetti,d_uni,d_robe,h_side,star,sackr=NP.lash,NP.fringe,NP.bun,NP.gown,NP.h_bowler,NP.h_boater,NP.h_top,NP.d_coat,NP.glasses,NP.paper,NP.window,NP.floor,NP.confetti,NP.d_uni,NP.d_robe,NP.h_side,NP.star,NP.sackr
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PAP=(250,240,212); GOLD=(255,204,70); GD=(214,150,40); SMK=(250,247,238)
# ------------------------------------------------------------ hair, hats, clothes
def h_slick(rx,ry,cy,hy,fx,yaw,hc,t):
    """black hair with a parting, combed flat"""
    shp(sm([(-rx*1.03,cy-6),(-rx*1.06,cy-ry*.60),(-rx*.60,cy-ry*1.10),(0,cy-ry*1.16),(rx*.62,cy-ry*1.08),(rx*1.06,cy-ry*.60),(rx*1.03,cy-6),(rx*.88,cy-ry*.36),(fx*.6+rx*.50,cy-ry*.66),(fx*.6+rx*.10,cy-ry*.80),(fx*.6-rx*.40,cy-ry*.60),(-rx*.88,cy-ry*.34)]),hc,7.5,.12); line([(fx*.6+rx*.10,cy-ry*.80),(fx*.5+rx*.16,cy-ry*1.12)],5,mix(hc,WH,.35)); [line([(fx*.5+a*rx,cy-ry*(1.0-.10*abs(a))),(fx*.6+a*1.25*rx,cy-ry*.74)],4,mix(hc,WH,.25)) for a in(-.46,-.24,.36,.56)]
def curl(fx,ey,ex0,rx,ry,yaw,t):
    """a proud curled mustache"""
    y=ey+84; x=fx*1.2; c=(46,32,38)
    for q in(-1,1): shp(sm([(x+q*2,y-8),(x+q*34,y-14),(x+q*70,y+4),(x+q*96,y-10),(x+q*100,y-36),(x+q*112,y-14),(x+q*98,y+14),(x+q*60,y+20),(x+q*24,y+10)]),c,5,.0)
def h_guard(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.80,cy-50),(q*rx*1.05,cy-ry*.5),(q*rx*1.16,cy),(q*rx*.98,cy+34),(q*rx*.86,cy+8)]),hc,6.5,.12) for q in(-1,1)]; shp(sm([(-rx*.90,hy+8),(-rx*.98,hy-78),(0,hy-104),(rx*.98,hy-78),(rx*.90,hy+8),(0,hy+18)]),(40,56,100),7.5,.14); line([(-rx*.90,hy-14),(0,hy-4),(rx*.90,hy-14)],18,(196,50,58)); shp(ell(fx*.5,hy-56,24,22),GOLD,5.5,.1); shp(sm([(fx-rx*.80,hy+8),(fx,hy+18),(fx+rx*.80,hy+8),(fx+rx*.64,hy+46),(fx,hy+58),(fx-rx*.64,hy+46)]),(30,30,44),7,.1)
def h_beret(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.78,cy-58),(q*rx*1.08,cy-ry*.60),(q*rx*1.26,cy-20),(q*rx*1.18,cy+50),(q*rx*.98,cy+56),(q*rx*.86,cy+8)]),hc,7,.12) for q in(-1,1)]; shp(sm([(-rx*.98,hy+10),(-rx*1.30,hy-40),(-rx*1.0,hy-100),(0,hy-118),(rx*1.10,hy-84),(rx*1.20,hy-30),(rx*.96,hy+10),(0,hy+22)]),(96,60,110),7.5,.16); line([(-rx*.10,hy-116),(-rx*.06,hy-140)],10,(66,40,80))
def h_flat(col): return lambda rx,ry,cy,hy,fx,yaw,hc,t:([shp(sm([(q*rx*.86,cy-54),(q*rx*1.05,cy-ry*.55),(q*rx*1.08,cy-10),(q*rx*.94,cy+14)]),hc,6.5,.1) for q in(-1,1)],shp(sm([(-rx*1.02,hy+10),(-rx*1.16,hy-44),(-rx*.6,hy-96),(rx*.4,hy-96),(rx*1.16,hy-40),(rx*1.02,hy+10)]),col,7.5,.16),shp(sm([(fx-rx*.76,hy+8),(fx,hy+16),(fx+rx*.76,hy+8),(fx*1.2+rx*.70,hy+42),(fx*1.2,hy+54),(fx*1.2-rx*.70,hy+42)]),dk(col,.8),7,.1))
def h_pab(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.04,cy+4),(-rx*1.08,cy-ry*.64),(-rx*.5,cy-ry*1.12),(rx*.5,cy-ry*1.14),(rx*1.08,cy-ry*.64),(rx*1.04,cy+4),(rx*.88,cy-ry*.30),(rx*.66,cy-ry*.62),(fx*.6+rx*.42,cy-ry*.34),(fx*.6+rx*.10,cy-ry*.24),(fx*.6-rx*.20,cy-ry*.52),(-rx*.72,cy-ry*.62),(-rx*.88,cy-ry*.28)]),hc,7.5,.12)
def h_leo(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.80,cy-60),(q*rx*1.14,cy-ry*.5),(q*rx*1.34,cy+20),(q*rx*1.24,cy+ry*.9),(q*rx*.90,cy+ry*.8),(q*rx*.90,cy+10)]),hc,7,.12) for q in(-1,1)]; shp(sm([(-rx*1.02,hy+12),(-rx*1.20,hy-50),(-rx*.7,hy-104),(rx*.6,hy-112),(rx*1.24,hy-50),(rx*1.02,hy+12),(0,hy+24)]),(150,50,66),7.5,.16)
def h_king(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.80,cy-60),(q*rx*1.12,cy-ry*.5),(q*rx*1.24,cy+20),(q*rx*1.10,cy+74),(q*rx*.90,cy+50),(q*rx*.88,cy)]),hc,7,.12) for q in(-1,1)]; shp(ell(0,hy-30,rx*1.32,46),(50,44,74),7.5,.14); [shp(sm([(-rx*1.0+i*rx*.40,hy-50),(-rx*1.12+i*rx*.40,hy-96-8*math.sin(t*3+i)),(-rx*.76+i*rx*.40,hy-104),(-rx*.62+i*rx*.40,hy-56)]),(255,248,236),5.5,.1) for i in range(6)]; [G.c.drawCircle(-rx*.8+i*rx*.4,hy-22,9,P(GOLD)) for i in range(5)]
def h_nap(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.02,cy),(-rx*1.05,cy-ry*.6),(rx*1.05,cy-ry*.6),(rx*1.02,cy),(rx*.86,cy-ry*.3),(0,cy-ry*.42),(-rx*.86,cy-ry*.3)]),hc,7,.1); shp(sm([(-rx*1.62,hy+16),(-rx*1.30,hy-60),(-rx*.6,hy-150),(0,hy-176),(rx*.6,hy-150),(rx*1.30,hy-60),(rx*1.62,hy+16),(rx*.8,hy-4),(0,hy+10),(-rx*.8,hy-4)]),(44,40,60),8,.14); shp(ell(rx*.36,hy-84,24,24),(214,54,60),5,.1); shp(ell(rx*.36,hy-84,12,12),WH,4,0)
def h_wide(col,fl=(250,150,170)): return lambda rx,ry,cy,hy,fx,yaw,hc,t:(bun(rx,ry,cy,yaw,hc),fringe(rx,ry,cy,hy,fx,hc),shp(sm([(-rx*.8,hy),(-rx*.74,hy-70),(0,hy-92),(rx*.74,hy-70),(rx*.8,hy)]),col,7.5,.14),shp(sm([(-rx*1.80,hy-30),(-rx*.9,hy-2),(0,hy+2),(rx*.9,hy-2),(rx*1.80,hy-30),(rx*1.2,hy+30),(0,hy+42),(-rx*1.2,hy+30)]),col,7.5,.14),[shp(ell(-rx*.4+a,hy-34+b,26,24),q,5,.12) for a,b,q in((-40,6,fl),(0,-10,WH),(38,8,fl))])
def h_ball(col): return lambda rx,ry,cy,hy,fx,yaw,hc,t:([shp(sm([(q*rx*.86,cy-54),(q*rx*1.05,cy-ry*.55),(q*rx*1.08,cy+20),(q*rx*.92,cy+30)]),hc,6.5,.1) for q in(-1,1)],shp(sm([(-rx*1.0,hy+8),(-rx*1.0,hy-60),(-rx*.5,hy-116),(rx*.5,hy-116),(rx*1.0,hy-60),(rx*1.0,hy+8),(0,hy+18)]),col,7.5,.14),shp(sm([(fx-rx*.74,hy+6),(fx,hy+14),(fx+rx*.74,hy+6),(fx*1.3+rx*.80,hy+50),(fx*1.3,hy+66),(fx*1.3-rx*.80,hy+50)]),dk(col,.82),7,.1))
def h_long(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.80,cy-60),(q*rx*1.12,cy-ry*.5),(q*rx*1.22,cy+30),(q*rx*1.16,cy+ry*.98),(q*rx*.86,cy+ry*.92),(q*rx*.88,cy)]),hc,7,.12) for q in(-1,1)]; fringe(rx,ry,cy,hy,fx,hc)
def d_smock(mx,sy,tw,hy,wd,yaw,t):
    """long white workman's smock"""
    sw=5*math.sin(t*2.2); shp(sm([(mx-tw*.90,sy+40),(mx-tw*1.02,sy+170),(mx-tw*1.04,hy+10),(mx-tw*1.22+sw,hy+176),(mx+sw,hy+188),(mx+tw*1.22+sw,hy+176),(mx+tw*1.04,hy+10),(mx+tw*1.02,sy+170),(mx+tw*.90,sy+40),(mx,sy+4)]),SMK,7.5,.11); line([(mx,sy+36),(mx+3+sw,hy+180)],5,(150,146,160)); [shp(ell(mx+20,sy+76+i*66,9,9),(206,200,196),4.5,0) for i in range(5)]; [line([(mx+q*tw*.62,hy+30),(mx+q*tw*.80+sw,hy+160)],4.5,(176,172,186)) for q in(-1,1)]; [shp(sm([(mx+q*4,sy+22),(mx+q*52,sy-10),(mx+q*66,sy+32),(mx+q*22,sy+58)]),SMK,6,.06) for q in(-1,1)]; [line([(mx+q*tw*.26,hy-2),(mx+q*tw*.76,hy-6)],6,(150,146,160)) for q in(-1,1)]
def d_overall(mx,sy,tw,hy,wd,yaw,t): BP.d_over(mx,sy,tw,hy,wd,yaw,t); tube([(mx-tw*.3,sy+176),(mx-tw*.26,sy+96)],13,(170,176,190),5); shp(rr(mx-tw*.3-20,sy+74,42,30,6),(170,176,190),5,.1)
def d_trench(col): return lambda mx,sy,tw,hy,wd,yaw,t:(shp(sm([(mx-tw*.88,sy+40),(mx-tw*1.0,sy+170),(mx-tw*.98,hy),(mx-tw*1.18,hy+170),(mx,hy+182),(mx+tw*1.18,hy+170),(mx+tw*.98,hy),(mx+tw*1.0,sy+170),(mx+tw*.88,sy+40),(mx,sy+4)]),col,7.5,.12),line([(mx,sy+60),(mx+3,hy+176)],5.5),[shp(ell(mx+q*30,sy+110+i*70,9,9),(60,46,50),4,0) for q in(-1,1) for i in range(3)],shp(rr(mx-tw*.97,hy-32,tw*1.94,28,6),dk(col,.76),6,.06),[shp(sm([(mx+q*4,sy+40),(mx+q*40,sy-10),(mx+q*88,sy+22),(mx+q*66,sy+80),(mx+q*20,sy+96)]),dk(col,.88),6,.08) for q in(-1,1)])
def d_tee(col,mark=None): return lambda mx,sy,tw,hy,wd,yaw,t:(mark and mark(mx,sy+140),line([(mx-46,sy+4),(mx,sy+28),(mx+46,sy+4)],8,dk(col,.7)))
def d_velv(mx,sy,tw,hy,wd,yaw,t): d_coat((96,72,60),(214,190,140),(200,60,80))(mx,sy,tw,hy,wd,yaw,t); q=6*math.sin(t*2); [shp(sm([(mx,sy+30),(mx+s_*60,sy+0),(mx+s_*72,sy+60)]),(200,60,80),6,.12) for s_ in(-1,1)]; [shp(sm([(mx-4+s_*8,sy+36),(mx+s_*24,sy+44),(mx+s_*34+q,sy+120),(mx+s_*8+q,sy+124)]),(200,60,80),6,.1) for s_ in(-1,1)]
def shades(fx,ey,ex0,rx,ry,yaw,t): [shp(ell(fx+q*ex0,ey+2,50,42),(40,40,60),7,.2,True) for q in(-1,1)]; line([(fx-16,ey-6),(fx+16,ey-6)],9)
CAST.update(
 vin=dict(sk=(240,190,150),top=SMK,leg=(84,78,100),hair=(46,32,38),hat=h_slick,nose='long',face=(.94,1.04),wide=.92,dress=d_smock,facefn=curl),
 vinc=dict(sk=(240,190,150),top=(120,86,66),leg=(84,78,100),hair=(46,32,38),hat=h_slick,nose='long',face=(.94,1.04),wide=.92,dress=d_coat((120,86,66),(170,180,150),(60,110,96)),facefn=curl),
 w1=dict(sk=(250,204,170),top=SMK,leg=(110,96,90),hair=(206,120,60),hat=h_flat((130,120,110)),beard='tache',nose='round',face=(1.12,.98),wide=1.2,dress=d_smock),
 w2=dict(sk=(206,146,106),top=SMK,leg=(80,90,120),hair=(50,38,40),hat=h_flat((90,110,130)),nose='big',face=(.94,1.08),wide=.94,dress=d_smock),
 gard=dict(sk=(248,194,158),top=(40,56,100),leg=(40,56,100),hair=(196,190,188),hat=h_guard,beard='tache',nose='round',face=(1.18,1.0),wide=1.34,dress=d_uni((40,56,100))),
 gardp=dict(sk=(222,228,214),top=(40,56,100),leg=(40,56,100),hair=(196,190,188),hat=h_guard,beard='tache',nose='round',face=(1.18,1.0),wide=1.34,dress=d_uni((40,56,100))),
 bero=dict(sk=(250,206,172),top=(96,72,60),leg=(110,100,120),hair=(150,96,60),hat=h_beret,beard='full',nose='long',face=(.96,1.06),wide=.98,dress=d_velv),
 plum=dict(sk=(238,170,132),top=(206,90,76),leg=(70,84,120),hair=(170,96,52),hat=h_flat((110,120,96)),beard='stubble',nose='big',face=(1.20,.96),wide=1.36,dress=d_overall),
 shad=dict(sk=(44,28,54),top=(40,24,50),leg=(40,24,50),hair=(40,24,50),hat=h_flat((44,28,54)),nose='big',face=(1.20,.96),wide=1.36,shoe=(40,24,50)),
 det1=dict(sk=(244,190,150),top=(176,146,100),leg=(90,80,96),hair=(80,54,44),hat=lambda *a:h_bowler(*a,col=(96,74,60)),beard='tache',nose='long',face=(.90,1.12),wide=.98,dress=d_trench((176,146,100))),
 det2=dict(sk=(214,154,114),top=(100,112,130),leg=(80,80,100),hair=(46,36,42),hat=lambda *a:h_bowler(*a,col=(60,64,84)),beard='tache',nose='big',face=(1.14,.98),wide=1.24,dress=d_trench((100,112,130))),
 det3=dict(sk=(250,204,172),top=(120,96,110),leg=(80,76,96),hair=(206,120,60),hat=lambda *a:h_bowler(*a,col=(84,60,76)),nose='button',face=(1.04,1.0),wide=1.04,dress=d_trench((120,96,110))),
 pab=dict(sk=(236,180,140),top=(60,84,110),leg=(70,66,90),hair=(38,28,36),hat=h_pab,nose='round',face=(1.06,.98),wide=1.0,dress=d_coat((60,84,110),(236,226,206),(206,60,60))),
 geri=dict(sk=(248,198,164),top=(110,70,96),leg=(80,70,90),hair=(206,200,198),hat=h_side,beard='full',nose='round',face=(1.14,.98),wide=1.30,dress=d_coat((110,70,96),(230,180,90),(250,246,236)),facefn=glasses),
 pogg=dict(sk=(238,186,146),top=(64,100,100),leg=(70,80,96),hair=(214,170,110),hat=lambda *a:h_bowler(*a,col=(120,130,126)),nose='long',face=(.86,1.14),wide=.88,dress=d_coat((64,100,100),(230,220,190),(170,60,70)),facefn=glasses),
 carb=dict(sk=(240,186,146),top=(44,46,78),leg=(44,46,78),hair=(60,44,46),hat=h_nap,beard='tache',nose='big',face=(1.02,1.04),wide=1.10,dress=d_uni((44,46,78))),
 carb2=dict(sk=(222,164,124),top=(44,46,78),leg=(44,46,78),hair=(60,44,46),hat=h_nap,beard='tache',nose='long',face=(.88,1.12),wide=.94,dress=d_uni((44,46,78))),
 nap=dict(sk=(250,206,174),top=(60,80,140),leg=(250,246,236),hair=(80,56,46),hat=h_nap,nose='long',face=(1.02,.98),wide=1.04,dress=d_uni((60,80,140)),shoe=(40,34,44)),
 leo=dict(sk=(246,200,166),top=(176,80,84),leg=(110,60,76),hair=(244,240,232),hat=h_leo,beard='full',nose='big',face=(1.0,1.06),wide=1.04,dress=gown((176,80,84),(240,210,140))),
 king=dict(sk=(250,204,168),top=(210,160,60),leg=(240,232,220),hair=(120,72,46),hat=h_king,beard='full',nose='long',face=(1.04,1.04),wide=1.26,dress=d_coat((210,160,60),(170,50,70),(255,250,240))),
 judm=dict(sk=(250,200,168),top=(150,40,56),leg=(52,46,64),hair=(240,238,232),hat=h_side,beard='tache',nose='big',face=(1.12,1.02),wide=1.24,dress=lambda mx,sy,tw,hy,wd,yaw,t:(shp(sm([(mx-tw*.9,sy+30),(mx-tw*1.2,hy+20),(mx+tw*1.2,hy+20),(mx+tw*.9,sy+30),(mx,sy+4)]),(150,40,56),7.5,.12),shp(sm([(mx-60,sy),(mx+60,sy),(mx+44,sy+90),(mx,sy+130),(mx-44,sy+90)]),WH,6,.06))),
 v1=dict(sk=(252,212,182),top=(230,150,60),leg=(58,44,60),hair=(150,80,46),hat=h_wide((250,226,170)),nose='button',face=(1.0,1.0),wide=.84,dress=gown((230,150,60)),facefn=lash),
 v2=dict(sk=(196,134,98),top=(120,90,160),leg=(58,44,60),hair=(48,36,42),hat=h_wide((150,110,180),(255,214,110)),nose='button',face=(1.04,.98),wide=.88,dress=gown((120,90,160)),facefn=lash),
 v3=dict(sk=(246,192,156),top=(90,130,100),leg=(96,88,104),hair=(110,70,50),hat=lambda *a:h_top(*a,col=(60,56,76),band=(90,150,120)),beard='tache',nose='round',face=(1.10,1.0),wide=1.16,dress=d_coat((90,130,100),(236,206,130))),
 v4=dict(sk=(238,184,146),top=(80,110,160),leg=(210,196,160),hair=(214,150,80),hat=h_boater,nose='long',face=(.88,1.12),wide=.90,dress=d_coat((80,110,160),(250,240,220),(214,80,80))),
 v5=dict(sk=(250,206,170),top=(214,84,80),leg=(80,90,130),hair=(120,72,46),hat=h_flat((130,150,170)),nose='button',face=(1.12,.96),wide=.84),
 t1=dict(sk=(250,206,176),top=(80,190,200),leg=(90,120,180),hair=(230,170,90),hat=h_long,nose='button',face=(1.0,1.0),wide=.86,dress=d_tee((80,190,200),lambda x,y:star(x,y,40,YEL)),facefn=lash),
 t2=dict(sk=(150,98,74),top=(250,170,70),leg=(70,80,110),hair=(40,30,36),hat=h_ball((214,60,70)),beard='stubble',nose='round',face=(1.06,1.0),wide=1.14,dress=d_tee((250,170,70))),
 t3=dict(sk=(246,198,160),top=(170,120,210),leg=(196,180,140),hair=(60,44,46),hat='none',nose='long',face=(.92,1.08),wide=.94,dress=d_tee((170,120,210)),facefn=shades),
 t4=dict(sk=(226,168,128),top=(120,200,120),leg=(80,90,130),hair=(44,32,38),hat=h_long,nose='button',face=(1.02,1.0),wide=.90,dress=d_tee((120,200,120)),facefn=lash),
 pho=dict(sk=(248,200,164),top=(250,246,236),leg=(90,84,104),hair=(190,120,60),hat=h_flat((96,90,110)),beard='tache',nose='round',face=(1.0,1.0),wide=.98,dress=NP.MP.d_vest),
)
# ------------------------------------------------------------ the painting. She reacts, but only with her face
def mona(x,y,k,r=0,look=(0,0),mood='smile',fr=2,talk=0.,t=0,glass=False,eyes=1.):
    """board 300 x 430, centre at x,y. fr 2 = gold frame, 0 = bare board. moods: smile flat o mad grin"""
    c=G.c
    with at(x,y,k,r):
        if fr:
            c.drawRect(R(-196,-262,416,550),P((40,20,40),70)); shp(rr(-206,-272,412,544,8),(226,166,60),10,.10,True); shp(rr(-186,-252,372,504,5),(196,132,44),5,.0); shp(rr(-170,-236,340,472,4),(246,200,96),6,.06); [shp(ell(q*188,z*254,20,20),(255,214,110),6,.14) for q in(-1,1) for z in(-1,1)]; [shp(ell(q*188,a,9,14),(255,220,130),4,0) for q in(-1,1) for a in range(-180,200,60)]
        else: c.drawRect(R(-142,-204,300,430),P((40,20,40),70))
        b=rr(-150,-215,300,430,3); c.save(); c.clipPath(b,True)
        c.drawRect(R(-160,-220,330,450),P((206,206,150))); c.drawPath(sm([(-170,-96),(-120,-150),(-86,-120),(-60,-168),(-20,-130),(30,-160),(70,-128),(110,-172),(170,-110),(170,60),(-170,60)]),P((130,168,160))); c.drawPath(sm([(-170,-40),(-110,-80),(-40,-50),(60,-70),(120,-90),(170,-50),(170,90),(-170,90)]),P((110,140,104))); line([(-150,30),(-96,14),(-120,-10),(-86,-30),(-104,-50)],13,(206,164,100)); line([(150,10),(104,-4),(92,-26)],12,(150,190,196)); line([(90,-22),(112,-34),(140,-26)],6,(120,90,70)); c.drawRect(R(-160,58,330,190),P((150,104,70)))
        HR_=(70,42,40); shp(sm([(-70,-66),(-66,-136),(-34,-176),(0,-184),(36,-176),(68,-134),(74,-60),(86,10),(66,56),(-66,56),(-84,8)]),HR_,6,.0)
        shp(sm([(-150,232),(-146,120),(-112,50),(-60,22),(60,22),(114,50),(148,120),(152,232)]),(78,86,70),6.5,.10); shp(sm([(-52,22),(-56,48),(0,82),(56,48),(52,22),(28,2),(-28,2)]),(246,206,150),5.5,.0); line([(-58,46),(0,86),(58,46)],6,(190,140,70)); [line([(a,70+abs(a)*.1),(a*1.5,150)],4,(54,60,52)) for a in(-50,-24,4,30,54)]
        shp(sm([(-148,196),(-120,140),(-40,150),(30,158),(40,186),(-30,204)]),(190,132,64),6,.12); shp(sm([(148,200),(124,142),(60,150),(10,166),(16,192),(80,208)]),(176,118,58),6,.12); shp(sm([(-34,160),(20,150),(66,164),(70,178),(20,180),(-30,186)]),(246,206,150),5.5,.06); [line([(24+i*2,160+i*7),(62,164+i*7)],3.5,(160,100,70)) for i in range(3)]
        shp(sm([(-52,-92),(-46,-142),(0,-162),(46,-142),(52,-92),(42,-44),(0,-18),(-42,-44)]),(250,214,158),6,.10); shp(sm([(-54,-70),(-62,-120),(-40,-160),(0,-172),(-4,-156),(-38,-134),(-50,-96)]),HR_,0,0); shp(sm([(54,-70),(62,-120),(40,-160),(0,-172),(4,-156),(38,-134),(50,-96)]),HR_,0,0); line([(-4,-158),(-38,-134),(-52,-88)],4.5); line([(4,-158),(38,-134),(52,-88)],4.5)
        [c.drawOval(R(q*30-13,-78,26,14),P((240,130,100),90)) for q in(-1,1)]
        bl=(t*.36+.3)%1.7<.06
        for q in(-1,1):
            ex,ey=q*20,-98
            if bl or eyes<.1: line([(ex-13,ey),(ex,ey+6),(ex+13,ey)],5); continue
            p=ell(ex,ey,14,12*eyes+(3 if mood=='o' else 0)); c.drawPath(p,P((255,252,240))); c.save(); c.clipPath(p,True); c.drawCircle(ex+look[0]*7,ey+look[1]*6,7.5,P(IN)); c.drawCircle(ex+look[0]*7-2.5,ey-3+look[1]*6,2.4,P(WH)); mood in('flat','mad') and c.drawRect(R(ex-20,ey-20,40,13),P((226,184,132))); c.restore(); ink(p,4.5)
            mood in('flat','mad') and line([(ex-14,ey-(3 if mood=='flat' else 3-q*4)),(ex+14,ey-(3 if mood=='flat' else 3+q*4))],5)
        line([(0,-92),(5,-72),(-3,-68)],4,(150,96,66))
        if talk>.08: q=ell(0,-50,11+3*math.sin(t*20),4+13*talk); c.drawPath(q,P((128,34,46))); ink(q,4.5)
        elif mood=='smile': line([(-19,-52),(-3,-47),(20,-55)],5,(150,60,56)); line([(20,-60),(23,-52)],3.5,(150,60,56))
        elif mood=='grin': line([(-24,-56),(0,-42),(24,-58)],6,(150,60,56))
        elif mood=='o': shp(ell(0,-49,8,10),(128,34,46),4.5,0)
        elif mood=='mad': line([(-16,-46),(0,-52),(16,-46)],5,(150,60,56))
        else: line([(-17,-50),(17,-50)],5,(150,60,56))
        c.restore(); ink(b,7)
        if glass: c.drawPath(rr(-170,-236,340,472,4),P((210,240,250),60)); [line([(a,-200),(a-120,-20)],16,WH,a=110) for a in(-40,10)]
def back_(x,y,k,r=0):
    """the bare back of the board"""
    with at(x,y,k,r): shp(rr(-150,-215,300,430,3),(190,140,90),8,.05); [line([(-150+i*60,-210),(-146+i*60,210)],4,(150,104,66)) for i in range(1,5)]; [shp(rr(-140,a,280,26,3),(160,112,72),5,.06) for a in(-130,100)]
def empty_frame(x,y,k,r=0,glass=True):
    with at(x,y,k,r):
        p=skia.Path(); p.addRect(R(-206,-272,412,544)); p.addRect(R(-152,-218,304,436)); p.setFillType(skia.PathFillType.kEvenOdd); shp(p,(226,166,60),0,0); q=skia.Path(); q.addRect(R(-190,-256,380,512)); q.addRect(R(-166,-232,332,464)); q.setFillType(skia.PathFillType.kEvenOdd); G.c.drawPath(q,P((250,206,110))); ink(rr(-206,-272,412,544,4),9); ink(rr(-152,-218,304,436,2),7); glass and (G.c.drawRect(R(-150,-216,300,432),P((210,240,250),70)),[line([(a,-180),(a-100,-10)],14,WH,a=120) for a in(-10,40)]); [shp(ell(q*188,z*254,20,20),(255,214,110),6,.14) for q in(-1,1) for z in(-1,1)]
def hooks(x,y,k,t=0,mark=True):
    """what is left: a clean patch and four hooks"""
    with at(x,y,k):
        mark and (G.c.drawRect(R(-206,-272,412,544),P((255,220,190),62)),G.c.drawRect(R(-206,-272,412,544),LN(5,(90,20,30),110)))
        for a in(-1,1):
            for b in(-1,1): shp(ell(a*120,b*150-22,15,15),(190,196,210),6,.14); line([(a*120,b*150-10),(a*120,b*150+20),(a*120+18,b*150+34),(a*120+34,b*150+18)],15); line([(a*120,b*150-10),(a*120,b*150+20),(a*120+18,b*150+34),(a*120+34,b*150+18)],7,(200,206,220))
def pic(x,y,w,h,seed=1):
    """any other painting"""
    r=rng(seed); shp(rr(x,y,w,h,5),((214,154,58),(190,126,50),(232,180,80))[seed%3],8,.08); m=min(w,h)*.10; a,b,ww,hh=x+m,y+m,w-2*m,h-2*m; p=rr(a,b,ww,hh,2); c=G.c; c.save(); c.clipPath(p,True); K=seed%4
    if K==0: c.drawRect(R(a,b,ww,hh),P((170,206,216))); c.drawPath(sm([(a-20,b+hh*.6),(a+ww*.3,b+hh*.42),(a+ww*.6,b+hh*.62),(a+ww+20,b+hh*.46),(a+ww+20,b+hh+30),(a-20,b+hh+30)]),P((110,150,96))); c.drawCircle(a+ww*.72,b+hh*.24,min(ww,hh)*.10,P((255,236,170)))
    elif K==1: c.drawRect(R(a,b,ww,hh),P((86,66,72))); c.drawPath(sm([(a+ww*.1,b+hh+20),(a+ww*.2,b+hh*.66),(a+ww*.5,b+hh*.56),(a+ww*.8,b+hh*.66),(a+ww*.9,b+hh+20)]),P(((150,60,66),(60,96,120),(170,130,60))[seed%3])); c.drawOval(R(a+ww*.5-min(ww,hh)*.16,b+hh*.20,min(ww,hh)*.32,min(ww,hh)*.42),P((240,196,150)))
    elif K==2: c.drawRect(R(a,b,ww,hh),P((214,176,120))); c.drawRect(R(a,b+hh*.66,ww,hh),P((130,80,60))); [c.drawCircle(a+ww*q,b+hh*.62,min(ww,hh)*.13,P(z)) for q,z in((.3,(206,70,60)),(.48,(230,170,60)),(.66,(120,150,80)))]
    else: c.drawRect(R(a,b,ww,hh),P((120,160,190))); c.drawRect(R(a,b+hh*.62,ww,hh),P((50,100,140))); c.drawPath(poly((a+ww*.3,b+hh*.6),(a+ww*.5,b+hh*.18),(a+ww*.56,b+hh*.6)),P((250,240,220))); c.drawPath(sm([(a+ww*.24,b+hh*.62),(a+ww*.7,b+hh*.62),(a+ww*.6,b+hh*.74),(a+ww*.32,b+hh*.74)]),P((120,74,60)))
    c.restore(); ink(p,6)
# ------------------------------------------------------------ things
def door(x,y,k,op=0.,knob=True,col=(120,150,130),light=(255,246,200),out=True):
    """service door. y = floor, 400 x 880. op 0..1 swings it open (hinge on the right)"""
    with at(x,y,k):
        shp(rr(-236,-930,472,940,6),(214,196,170),9,.06); G.c.drawRect(R(-200,-890,400,890),P(light if op>.02 else (60,50,66))); op>.02 and out and [G.c.drawRect(R(-200,-890,400,520),P((150,214,240))),shp(sm([(-210,-370),(-60,-430),(80,-380),(210,-420),(210,-300),(-210,-300)]),(130,180,120),5,.08)]; ink(rr(-200,-890,400,890,2),7); w=400*(1-.80*op); L=200-w; d=46*op
        p=poly((200,-890),(L,-890-d),(L,0+d),(200,0)); shp(p,col,9,.05); z=lambda a,b:(200-w*a,-890*b-d*a*(1 if b>.5 else -1)*(abs(b-.5)*2)); [shp(poly(z(.16,b0),z(.84,b0),z(.84,b1),z(.16,b1)),dk(col,.86),6,.05) for b0,b1 in((.92,.56),(.44,.08))]
        kx,ky=z(.90,.50); (shp(ell(kx,ky,22 if op<.3 else 12,22),GOLD,7,.16,True)) if knob else (shp(ell(kx,ky,15,15),(40,30,40),5,0))
def knob_(x,y,k,r=0):
    with at(x,y,k,r): tube([(0,0),(80,0)],18,(190,170,120),6); shp(ell(-14,0,40,44),GOLD,8,.18,True); shp(ell(70,0,10,30),(214,170,70),6,.1)
def driver(x,y,k,a):
    with at(x,y,k,a): tube([(60,0),(190,0)],14,(200,206,220),6); shp(rr(-60,-24,130,48,18),(206,76,60),7,.14)
def key_(x,y,k,a=0):
    with at(x,y,k,a): tube([(0,0),(150,0)],15,GOLD,7,False); shp(poly((110,6),(134,6),(134,46),(110,40)),GOLD,6,0); shp(poly((142,6),(160,6),(160,38),(142,38)),GOLD,6,0); G.c.drawCircle(-34,0,34,LN(30)); G.c.drawCircle(-34,0,34,LN(16,GOLD))
def camera(x,y,k,t=0,flash=0.,flip=1):
    """big wooden camera on legs. y = floor. lens to the right"""
    with at(x,y,k,0,k*flip): [tube([(0,-470),(q,0)],20,(170,110,70),7) for q in(-150,20,150)]; shp(sm([(-190,-690),(-60,-730),(-50,-480),(-150,-300),(-250,-420)]),(50,44,64),8,.12); shp(rr(-90,-720,170,250,8),(176,112,70),9,.10); [shp(poly((80+i*22,-700+i*14),(102+i*22,-694+i*14),(102+i*22,-496-i*14),(80+i*22,-490-i*14)),((70,56,70),(96,76,90))[i%2],5,0) for i in range(4)]; shp(rr(166,-650,30,110,4),(176,112,70),7,.1); shp(rr(196,-630,46,70,6),GOLD,7,.14); shp(ell(244,-595,10,30),(170,220,240),5,0); tube([(-10,-720),(-10,-800)],14,(120,110,120),5); shp(rr(-90,-830,170,34,6),(196,200,212),7,.1); flash>0 and (glow(0,-900,420,(255,250,210),250*flash),star(0,-900,150*flash,(255,250,220),6))
def smoke_(x,y,k,u): [G.c.drawCircle(x+k*60*math.sin(i*2.1)*(.4+u),y-k*(40+i*26+120*u),k*(30+34*u),P((250,248,246),220*(1-u))) for i in range(5)]
def chest(x,y,k,op=0.,inside=None,cut_=False,col=(150,92,62)):
    """his trunk. y = floor, 640 x 330. op = lid. inside() draws in it, origin at the floor middle"""
    c=G.c
    with at(x,y,k):
        if op>.02:
            h=250*op; shp(poly((-320,-300),(320,-300),(300,-300-h),(-300,-300-h)),dk(col,.76),9,.05); [shp(rr(a,-296-h,30,h-6,3),(110,80,70),5,0) for a in(-220,190)]; inside and not cut_ and inside()
        else: shp(sm([(-324,-300),(-320,-370),(-220,-400),(220,-400),(320,-370),(324,-300)]),col,9,.14); [shp(rr(a,-398,44,100,4),(110,80,70),6,.05) for a in(-226,184)]
        shp(rr(-326,-306,652,310,8),col,9,.10); [line([(-320,a),(320,a)],5,dk(col,.7)) for a in(-200,-100)]; [shp(rr(a,-306,44,310,3),(110,80,70),6,.05) for a in(-226,184)]; shp(rr(-34,-300,68,76,8),GOLD,7,.14); G.c.drawCircle(0,-262,9,P(IN)); [shp(poly((q*326,-6),(q*326,-70),(q*262,-6)),GOLD,6,.06) for q in(-1,1)]
        if cut_:
            shp(rr(-284,-276,568,256,8),(70,48,52),8,0); inside and inside()
def silk(x,y,k,r=0,u=0.,t=0,**m):
    """something flat, wrapped in red silk. u = how far it is unwrapped"""
    q=(206,40,58)
    with at(x,y,k,r):
        if u<.98: 
            u>.02 and mona(0,0,1.,0,fr=0,t=t,**m)
            f=1-u; shp(sm([(-172,236*1-0),(-170,-236+470*u),(-60,-250+470*u),(60,-232+470*u),(172,-240+470*u),(176,236),(60,250),(-60,240)]),q,9,.10); [line([(a,-200+440*u),(a+16,220)],6,dk(q,.7)) for a in(-110,-30,60,124)]; u<.1 and shp(sm([(-30,-30),(0,-60),(40,-40),(30,10),(-10,16)]),(230,70,84),7,.12)
        else: mona(0,0,1.,0,fr=0,t=t,**m); shp(sm([(-190,200),(-90,176),(0,206),(100,180),(196,204),(190,262),(0,280),(-186,260)]),q,8,.12)
def letter(x,y,k,r=0,sign=0.):
    with at(x,y,k,r): G.c.drawRect(R(-200,-240,420,510),P((40,20,40),70)); shp(rr(-210,-252,420,510,6),PAP,9,.03); [text(q,0,a,z,c_,'serif',mw=370) for q,a,z,c_ in(('I have',-150,76,IN),('the Mona Lisa.',-70,70,(190,44,48)))]; [line([(-160,-20+i*40),(160-(i%2)*70,-20+i*40)],6,(170,154,144)) for i in range(3)]; sign>0 and text('Leonardo',20,190,82*min(1,sign),(40,60,150),'serif',mw=340); sign>.9 and line([(-90,214),(60,206),(170,218)],6,(40,60,150))
def lens_(x,y,k,a=0,inside=None):
    with at(x,y,k,a): tube([(110,110),(230,230)],36,(120,74,56),9)
    c=G.c; p=ell(x,y,140*k,140*k); c.drawPath(p,P((226,244,250),235)); inside and (c.save(),c.clipPath(p,True),inside(),c.restore()); G.c.drawCircle(x,y,140*k,LN(40*k)); G.c.drawCircle(x,y,140*k,LN(22*k,GOLD))
def thumb(x,y,k,r=0,col=(60,50,80)):
    with at(x,y,k,r): [G.c.drawPath(sm([(-w,h*.9),(-w,-h*.2),(0,-h),(w,-h*.2),(w,h*.9)],False),LN(8,col,220)) for w,h in((74,110),(58,90),(42,70),(26,50),(10,30))]
def pcard(x,y,k,r=0,name='V. PERUGGIA',ph=True):
    with at(x,y,k,r): G.c.drawRect(R(-230,-150,480,330),P((40,20,40),70)); shp(rr(-240,-160,480,330,8),(250,240,214),8,.03); shp(rr(-216,-136,170,206,4),(170,190,196),6,0); G.c.save(); G.c.clipRect(R(-214,-134,166,202)); man('vinc',-131,340,.52,.4,mth='flat',eyes=.8,legs=False,breath=0); G.c.restore(); ink(rr(-216,-136,170,206,4),6); text(name,-20 if False else 0,126,54,IN,'head',mw=430); thumb(100,-20,.86)
def statue(x,y,k,seed=0,r=0):
    """little old stone head"""
    q=((196,180,156),(180,170,160))[seed%2]
    with at(x,y,k,r): shp(rr(-46,-34,92,34,4),dk(q,.8),7,.1); shp(sm([(-30,-30),(-34,-70),(-62,-120),(-54,-190),(0,-216),(54,-190),(62,-120),(34,-70),(30,-30)]),q,8,.16); [shp(ell(a*24,-140,17,13),(236,226,206),5,0) for a in(-1,1)]; [G.c.drawCircle(a*24,-140,5,P(IN)) for a in(-1,1)]; line([(0,-140),(8,-108),(-6,-106)],5); line([(-18,-84),(18,-84)],6); [shp(ell(a*62,-138,12,24),q,5.5,.1) for a in(-1,1)]; line([(-50,-176),(0,-190),(50,-176)],5,dk(q,.7))
def phone(x,y,k,r=0,look=(0,0)):
    with at(x,y,k,r): shp(rr(-62,-116,124,232,18),(44,42,60),7,.06); G.c.save(); G.c.clipRect(R(-52,-98,104,190)); G.c.drawRect(R(-60,-110,130,230),P((206,176,130))); mona(0,-6,.30,0,fr=2,look=look); G.c.restore(); ink(rr(-52,-98,104,190,4),4)
def easel(x,y,k,done=False):
    with at(x,y,k): [tube([(0,-640),(q,0)],18,(186,128,80),7) for q in(-150,150)]; shp(rr(-190,-560,380,330,4),(255,252,240),8,.04); tube([(-200,-226),(200,-226)],20,(186,128,80),7); 
def lira(x,y,k,r=0,z='500,000'):
    with at(x,y,k,r): shp(sm([(-120,0),(-150,-100),(-70,-190),(-84,-240),(0,-222),(84,-240),(70,-190),(150,-100),(120,0),(0,10)]),(214,186,120),9,.14); line([(-72,-190),(0,-180),(72,-190)],10,(150,80,60)); text(z,0,-70,62,(110,60,50),'head',mw=220); text('LIRE',0,-22,44,(110,60,50),'head')
def bed(x,y,k):
    with at(x,y,k): shp(rr(-300,-300,40,300,6),(110,74,66),8,.1); shp(rr(260,-220,40,220,6),(110,74,66),8,.1); shp(rr(-270,-130,540,70,10),(250,246,236),8,.08); shp(rr(-270,-160,170,70,26),(255,252,246),7,.08); shp(sm([(-90,-150),(270,-146),(276,-40),(-96,-40)]),(96,140,170),8,.1)
def stove(x,y,k,t=0):
    with at(x,y,k): tube([(0,-260),(0,-900)],44,(80,80,100),8); shp(rr(-110,-280,220,250,12),(70,70,92),9,.12); shp(rr(-70,-210,140,100,8),(60,40,44),7,0); glow(0,-160,120,(255,170,80),180); [tube([(q*80,-30),(q*90,0)],18,(60,60,80),6) for q in(-1,1)]
# ------------------------------------------------------------ painted places
WL=(150,44,54)
def p_salon():
    """a gallery in the Louvre, 1911. The middle of the wall is left free for her"""
    grad([(168,52,60),(140,38,50)],0,G.H); y=G.H*X(.76,.74); shp(rr(-20,-20,G.W+40,X(44,190),0),(236,214,170),8,.08); line([(-20,X(40,184)),(G.W+20,X(40,184))],14,GD); [line([(x,X(44,196)),(x,y)],3,(130,34,46)) for x in np.arange(40,G.W,90)]
    if G.W>G.H: L=((40,80,250,190),(40,310,250,330),(330,70,300,250),(340,360,280,280),(1290,70,280,300),(1290,410,290,230),(1620,80,260,330),(1630,450,250,190))
    else: L=((-60,230,250,330),(-50,600,220,280),(-60,930,230,250),(900,230,240,300),(910,580,220,330),(900,950,240,240),(230,216,260,150),(560,216,280,150))
    [pic(*q,seed=i+1) for i,q in enumerate(L)]; shp(rr(-20,y-X(90,110),G.W+40,X(90,110),0),(110,60,56),8,.05); line([(-20,y-X(90,110)),(G.W+20,y-X(90,110))],12,GD); floor(y,(196,136,86))
def rope(y=None,a=None,b=None):
    """museum rope in front of the wall"""
    y=y or X(1000,1500); xs=np.linspace(a if a is not None else X(560,180),b if b is not None else X(1360,900),3); [line([(p,y-190),((p+q)/2,y-120),(q,y-190)],w,c_) for p,q in zip(xs[:-1],xs[1:]) for w,c_ in((30,IN),(17,(206,60,70)))]; [shp(rr(x-10,y-210,20,206,4),GOLD,6,.12) or shp(ell(x,y-216,22,20),GOLD,6,.16) or shp(ell(x,y,46,13),GOLD,6,.1) for x in xs]
def p_stair():
    grad([(150,150,170),(190,184,186)],0,G.H); y=G.H*.80; [line([(x+(j%2)*90,q),(x+(j%2)*90,q+90)],5,(140,138,160)) for j,q in enumerate(np.arange(0,y,90)) for x in np.arange(0,G.W,180)]; [line([(0,q),(G.W,q)],5,(140,138,160)) for q in np.arange(0,y,90)]
    n=9; x0,y0=X(1060,480),y; sw,sh=X(110,80),X(84,120); p=[(x0,y0)]; [p.extend([(x0+i*sw,y0-(i+1)*sh),(x0+(i+1)*sw,y0-(i+1)*sh)]) for i in range(n)]; shp(poly(*p,(G.W+300,p[-1][1]),(G.W+300,y0)),(214,204,196),9,.03); [line([(x0+i*sw,y0-(i+1)*sh),(x0+(i+1)*sw,y0-(i+1)*sh)],12,(240,232,220)) for i in range(n)]; [tube([(x0+i*sw+50,y0-(i+1)*sh),(x0+i*sw+50,y0-(i+1)*sh-190)],10,(60,60,80),5) for i in range(n)]; tube([(x0+40,y0-sh-190),(x0+n*sw,y0-n*sh-190)],22,(130,80,60),7); gx,gy=X((600,250),(270,560)); glow(gx,gy,X(420,420),(255,226,140),190); shp(ell(gx,gy,40,50),(255,244,190),7,0); tube([(gx-60,gy+90),(gx,gy+60)],12,GD,5); G.c.drawRect(R(-10,y,G.W+20,G.H),P((170,160,164))); line([(-10,y),(G.W+10,y)],8)
def p_hall():
    """the bottom of the service stairs: plain wall for the door"""
    grad([(196,176,150),(222,204,172)],0,G.H); y=G.H*.86; G.c.drawRect(R(-10,y-X(330,560),G.W+20,X(330,560)),P((130,150,140))); line([(-10,y-X(330,560)),(G.W+10,y-X(330,560))],14,(96,110,104)); r=rng(4); [line([(a,b),(a+30,b+10)],4,(176,154,130)) for a,b in zip(r.uniform(0,G.W,24),r.uniform(0,y-600 if y>900 else 300,24))]; [tube([(-20,q),(G.W+20,q)],20,(160,120,90),6) for q in X((60,104),(260,310))]; floor(y,(150,130,130),12)
def louvre(y,k=1.):
    """long pale palace front with slate roofs. No glass pyramid: that came in 1989"""
    S_=(246,226,186); w=G.W+80; h=X(330,430)*k; shp(rr(-40,y-h,w,h+20,0),S_,8,.02); line([(-40,y-h*.52),(G.W+40,y-h*.52)],12,(220,192,150)); n=X(11,6); [ (shp(rr(-40+w*(i+.30)/n,y-h*.92,w*.40/n,h*.32,14),(120,150,180),6,0),shp(rr(-40+w*(i+.26)/n,y-h*.42,w*.48/n,h*.42,30),(110,120,150),6,0),line([(-40+w*(i+.02)/n,y-h),(-40+w*(i+.02)/n,y)],9,(226,200,160))) for i in range(n)]; shp(poly((-60,y-h),(-60,y-h*1.30),(G.W+60,y-h*1.30),(G.W+60,y-h)),(110,126,156),8,.04); [shp(rr(-40+w*(i+.36)/n,y-h*1.24,w*.26/n,h*.18,20),(236,214,176),6,.05) for i in range(n)]
    for a in X((.5,),(.5,)): ww=X(420,360); shp(rr(G.W*a-ww/2,y-h*1.16,ww,h*1.18,0),S_,8,.04); shp(poly((G.W*a-ww/2-20,y-h*1.16),(G.W*a,y-h*1.42),(G.W*a+ww/2+20,y-h*1.16)),S_,8,.06); shp(sm([(G.W*a-ww*.42,y-h*1.38),(G.W*a-ww*.34,y-h*1.86),(G.W*a,y-h*2.0),(G.W*a+ww*.34,y-h*1.86),(G.W*a+ww*.42,y-h*1.38),(G.W*a,y-h*1.46)]) if False else rr(0,0,1,1,0),(110,126,156),0,0); shp(rr(G.W*a-60,y-h*.62,120,h*.64,58),(96,70,70),8,.05); [shp(rr(G.W*a+q*ww*.34-26,y-h*.98,52,h*.36,20),(120,150,180),6,0) for q in(-1,0,1)]
def p_court():
    sky([(86,170,232),(176,224,244),(255,238,204)],((.14,.10,1.2),(.52,.07,.9),(.88,.13,1.2))); y=G.H*.66; louvre(y); G.c.drawRect(R(-10,y,G.W+20,G.H),P((232,206,160))); line([(-10,y),(G.W+10,y)],8); r=rng(2); [line([(a,b),(a+26,b-3)],4,(204,172,128)) for a,b in zip(r.uniform(0,G.W,70),r.uniform(y+14,G.H,70))]; [bush(G.W*a,y+16,X(.7,.6),(96,156,90),i,6) for i,a in enumerate((.04,.20,.80,.96))]
def roofs(y,cols,seed=3,h=(80,190)):
    r=rng(seed); x=-40
    while x<G.W+40:
        w=r.uniform(110,200); hh=r.uniform(*h); q=cols[int(r.integers(len(cols)))]; shp(rr(x,y-hh,w+6,hh+300,2),q,6,.05); shp(poly((x-6,y-hh),(x+14,y-hh-46),(x+w-10,y-hh-46),(x+w+12,y-hh)),(110,120,150),6,.06); [shp(rr(x+20+i*46,y-hh+24,22,34,3),(120,150,180) if (i+int(x))%3 else (255,232,150),4,0) for i in range(int((w-30)//46))]; [shp(rr(x+w*.6+i*20,y-hh-76,14,34,2),(200,110,80),4.5,.05) for i in range(2)]; x+=w
def eiffel(x,y,k,col=(130,112,120)):
    with at(x,y,k): shp(sm([(-130,0),(-60,-190),(-28,-380),(-9,-660),(9,-660),(28,-380),(60,-190),(130,0),(84,0),(0,-120),(-84,0)]),col,7,.08); [shp(rr(-w,-h,2*w,18,2),dk(col,.8),5,0) for w,h in((82,176),(40,350),(16,600))]; [line([(-w,-h),(w2,-h2)],3,dk(col,.6)) or line([(w,-h),(-w2,-h2)],3,dk(col,.6)) for w,h,w2,h2 in((56,196,38,300),(38,300,24,380),(24,390,12,560))]
def p_paris():
    """roofs of Paris at dusk"""
    sky([(70,72,150),(220,130,140),(255,206,140)],((.16,.12,1.2,(246,180,160),(176,110,150)),(.80,.10,1.3,(250,190,160),(180,116,150)))); y=G.H*.62; eiffel(G.W*X(.80,.76),y+20,X(.72,.95),(110,84,116)); roofs(y,((196,150,160),(214,170,160),(180,140,160)),3); roofs(y+G.H*.15,((226,180,150),(206,150,140),(236,200,160)),5,(90,210)); roofs(y+G.H*.32,((170,120,140),(150,104,130),(190,136,140)),8,(110,230))
def p_apt():
    """his one small room"""
    grad([(120,140,130),(160,176,150)],0,G.H); y=G.H*.76; r=rng(3); [shp(sm([(x,q-12),(x+10,q),(x,q+12),(x-10,q)]),(136,154,130),0,0) for q in np.arange(40,y,86) for x in np.arange(30,G.W,96)]; G.c.drawPath(poly((G.W+20,-20),(G.W+20,G.H*X(.52,.40)),(G.W*X(.66,.62),-20)),P((190,190,170))); line([(G.W*X(.66,.62),-20),(G.W+20,G.H*X(.52,.40))],12); x,q,w,h=X((250,130,300,330),(90,420,270,360)); window(x,q,w,h,lambda a,b,c_,d:(G.c.drawRect(R(a,b,c_,d),P((170,214,236))),eiffel(a+c_*.72,b+d*.8,.32),[shp(rr(a+i*c_*.26-10,b+d*(1-z),c_*.28,d,2),(214,170,150),5,.05) for i,z in enumerate((.36,.26,.32,.22))])); floor(y,(150,104,80),12); shp(rr(X(700,420),X(200,470),X(150,150),X(110,110),5),(150,104,80),7,.06); shp(rr(X(716,436),X(216,486),X(118,118),X(78,78),2),(226,206,160),4,0)
def p_hotel():
    """hotel room in Florence, the cathedral dome in the window"""
    grad([(236,190,120),(250,216,150)],0,G.H); y=G.H*.76; [G.c.drawRect(R(a,0,X(40,36),y),P((244,204,136))) for a in np.arange(0,G.W,X(90,80))]; x,q,w,h=X((1290,110,400,420),(600,400,390,430))
    def f(a,b,c_,d):
        G.c.drawRect(R(a,b,c_,d),P((150,210,240))); m=a+c_*.5; [shp(rr(a+i*c_*.2-6,b+d*(1-z),c_*.22,d,2),((250,220,170),(240,196,140))[i%2],5,.05) for i,z in enumerate((.34,.28,.40,.30,.36))]; shp(sm([(m-110,b+d*.62),(m-100,b+d*.40),(m-40,b+d*.20),(m,b+d*.16),(m+40,b+d*.20),(m+100,b+d*.40),(m+110,b+d*.62)]),(214,96,70),7,.14); [line([(m+e*20,b+d*.18),(m+e*62,b+d*.60)],5,(255,240,220)) for e in(-1.4,-.5,.5,1.4)]; shp(rr(m-15,b+d*.07,30,46,4),WH,5,.1); shp(rr(m-116,b+d*.62,232,60,2),(250,240,220),6,.05)
    window(x,q,w,h,f,(120,84,70)); floor(y,(186,110,84),12)
def p_shopg():
    """the dealer's gallery in Florence"""
    grad([(84,130,130),(116,164,154)],0,G.H); y=G.H*.76; L=X(((60,70,300,230),(80,360,250,220),(1500,80,320,260),(1540,400,260,200),(420,60,240,200)),((-40,260,280,300),(780,250,340,280),(300,250,420,200),(-50,640,240,260),(880,620,260,240))); [pic(*q,seed=i+11) for i,q in enumerate(L)]; [statue(a,y+6,X(1.0,1.0),i) for i,a in enumerate(X((760,),()))]; floor(y,(176,120,84),12)
def p_poli():
    """police records room"""
    grad([(170,150,120),(206,186,146)],0,G.H); y=G.H*.78; w,h=X(150,150),X(96,110)
    for i in range(int(G.W/w)+2):
        for j in range(int((y-X(30,240))/h)): shp(rr(-30+i*w,X(30,240)+j*h,w-8,h-8,4),((176,120,76),(164,108,70))[(i+j)%2],5,.05); shp(rr(-30+i*w+w*.28,X(30,240)+j*h+h*.20,w*.40,h*.26,2),PAP,4,0); G.c.drawCircle(-30+i*w+w*.47,X(30,240)+j*h+h*.66,7,P(GOLD))
    floor(y,(130,100,90),12)
def p_chat():
    """France, around 1516: a king's garden"""
    sky([(110,184,236),(196,230,244),(255,240,206)],((.2,.10,1.1),(.84,.12,1.2))); y=G.H*.60; a=G.W*X(.5,.5); W_=(250,236,206); shp(rr(a-X(420,330),y-X(230,300),X(840,660),X(240,310),2),W_,8,.05)
    for q in(-1,-.36,.36,1): c_=a+q*X(400,310); shp(rr(c_-X(60,50),y-X(290,380),X(120,100),X(300,390),4),W_,8,.10); shp(poly((c_-X(76,64),y-X(286,376)),(c_,y-X(450,570)),(c_+X(76,64),y-X(286,376))),(96,116,156),8,.12)
    [shp(rr(a-X(300,240)+i*X(110,90),y-X(170,220),44,70,20),(120,150,180),5,0) for i in range(6)]; G.c.drawRect(R(-10,y,G.W+20,G.H),P((130,184,100))); line([(-10,y),(G.W+10,y)],8); G.c.drawPath(poly((a-70,y),(a+70,y),(a+X(420,330),G.H+20),(a-X(420,330),G.H+20)),P((240,216,166))); [bush(G.W*q,y+z,k_,(80,150,84),i,6) for i,(q,z,k_) in enumerate(((.06,40,.9),(.22,20,.6),(.78,20,.6),(.94,40,.9)))]
def p_now():
    """the same room today: blue-grey wall, she hangs behind glass (drawn as a prop)"""
    grad([(60,78,112),(84,106,140)],0,G.H); y=G.H*X(.80,.76); shp(rr(X(620,190),X(40,230),X(680,700),y-X(40,230),4),(96,120,154),9,.03); [G.c.drawPath(poly((q-30,-10),(q+30,-10),(q+X(240,200),y),(q-X(240,200),y)),P((255,250,220),26)) for q in X((500,960,1420),(280,800))]; [shp(rr(q-40,X(-6,190),80,26,4),(230,234,240),6,.1) for q in X((500,960,1420),(280,800))]; floor(y,(170,150,136),12)
def p_studio():
    """photographers' room in the museum"""
    grad([(120,110,150),(160,146,176)],0,G.H); y=G.H*.78; shp(poly((X(700,300),X(60,300)),(X(1500,1000),X(60,300)),(X(1540,1040),y+60),(X(660,260),y+60)),(226,214,196),9,.03); line([(X(680,280),X(60,300)),(X(1520,1020),X(60,300))],18,(110,76,70)); [ (line([(X(60,30),X(150,420)+i*0),(X(620,1050),X(150,420))],4),shp(rr(X(80,40)+i*X(130,0),X(150,420),X(100,1),X(120,1),2),(240,236,226),5,.03)) for i in range(X(4,0))]; floor(y,(140,110,110),12)
def p_street2():
    """a Paris street with a news stand, 1911"""
    sky([(86,170,232),(176,224,244),(255,240,206)],((.2,.10,1.1),(.8,.08,1.1))); y=G.H*.70
    for i in range(X(5,3)): w=G.W/X(5,3); x=i*w; q=((250,226,186),(240,206,170),(246,234,210))[i%3]; h=X(560,860)+(i%2)*50; shp(rr(x,y-h,w-4,h,2),q,7,.03); shp(poly((x-4,y-h),(x+26,y-h-90),(x+w-30,y-h-90),(x+w,y-h)),(110,126,156),7,.05); [ (shp(rr(x+w*(a+.5)/3-24,y-h+50+b*X(130,190),48,X(80,120),3),(130,170,196),5,0),line([(x+w*(a+.5)/3-34,y-h+50+b*X(130,190)+X(80,120)),(x+w*(a+.5)/3+34,y-h+50+b*X(130,190)+X(80,120))],8,(70,70,90))) for a in range(3) for b in range(3)]; shp(poly((x+14,y-130),(x+w-18,y-130),(x+w+4,y-76),(x-8,y-76)),((206,70,70),(70,130,120),(230,170,70))[i%3],7,.06); shp(rr(x+30,y-78,w-64,80,2),(150,196,214),6,0)
    G.c.drawRect(R(-10,y,G.W+20,G.H),P((214,196,170))); line([(-10,y),(G.W+10,y)],9); [line([(a,y+30+j*50),(a+60,y+30+j*50)],5,(180,158,136)) for j in range(int((G.H-y)/50)) for a in np.arange(-30+(j%2)*60,G.W,130)]
PL.update(salon=p_salon,stair=p_stair,hall=p_hall,courty=p_court,paris=p_paris,apt=p_apt,hotel=p_hotel,shopg=p_shopg,poli=p_poli,chat=p_chat,nowr=p_now,studio=p_studio,street2=p_street2)
Q0=(None,0)
cut.BED.update(salon=Q0,stair=Q0,hall=Q0,courty=('jungle',.03),paris=('night',.03),apt=('fire',.03),hotel=Q0,shopg=Q0,poli=Q0,chat=('jungle',.04),nowr=Q0,studio=Q0,street2=('jungle',.028),court=Q0,rayp=Q0,rayg=Q0,rayo=Q0,rayr=Q0,rayy=Q0,rayb=Q0)
if __name__=='__main__':
    names='salon stair hall courty paris apt hotel shopg poli chat nowr studio street2'.split(); import glob; [os.remove(f) for n in names for f in glob.glob(f'/home/claude/ink/cache/{n}_*')]
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in names: A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4 if W>H else 230,H//4 if W>H else 410),interpolation=cv2.INTER_AREA))
        n=4 if W>H else 7
        while len(T)%n: T.append(T[0]*0)
        cv2.imwrite(f'/tmp/mpl_{W}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),cv2.COLOR_RGB2BGR))
    G.W,G.H=2600,3000; A,s,c=surf(2600,3000); G.c=c; c.clear(skia.Color(150,206,196)); t=1.3
    for i,k in enumerate('vin vinc gard bero plum det1 det2 det3 pab geri pogg carb nap leo king judm v1 v2 v3 v4 v5 t1 t2 t3 t4 pho'.split()): man(k,130+(i%10)*255,560+(i//10)*560,.50,t,yaw=(.4,-.4,0)[i%3],mth=('smile','grin','big')[i%3])
    [mona(1660+i*230,1480,.5,fr=(2,0,2,0)[i],mood=q,look=(l,0),t=t,glass=i==2) for i,(q,l) in enumerate((('smile',0),('o',1),('mad',-1),('flat',0)))]
    door(200,2300,.6); door(520,2300,.6,1.,False); knob_(760,1880,1.); driver(740,1990,1.,-20); key_(740,2100,1.); camera(1000,2300,.7,t,.5); chest(1450,2300,.6); chest(1900,2300,.6,1.,lambda:back_(0,-330,.8)); chest(2340,2300,.6,0,lambda:mona(0,-110,.6,90,fr=0),True)
    silk(150,2600,.6); silk(380,2600,.6,0,.5,t); letter(650,2600,.6,0,1.); lens_(900,2560,.8); pcard(1240,2580,.7); statue(1500,2700,1.1); statue(1640,2700,1.1,1); phone(1780,2600,.9); easel(1960,2760,.5); lira(2180,2760,.8); empty_frame(2420,2580,.5); hooks(150,2880,.4); bed(700,2980,.7); stove(1100,2980,.3); eiffel(1300,2980,.4); thumb(1450,2900,.8)
    cv2.imwrite('/tmp/mprops.jpg',cv2.cvtColor(cv2.resize(wash(A[...,:3].copy()),(1733,2000),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
