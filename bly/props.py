"""everything drawn new for Nellie Bly, 1889: people, monkey, bag, cold cream, steamships, train, places"""
import sys,inspect,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
_s=importlib.util.spec_from_file_location('moonprops','/home/claude/ink/moon/props.py'); MP=importlib.util.module_from_spec(_s); _s.loader.exec_module(MP)
h_cap,h_top,h_bald,d_coat,d_vest,glasses,paper,flame,bld,hills=MP.h_cap,MP.h_top,MP.h_bald,MP.d_coat,MP.d_vest,MP.glasses,MP.paper,MP.flame,MP.bld,MP.hills
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PK=(255,150,190); PAP=(250,240,212)
COAT=(246,232,200); CK=(70,58,72); BLUE=(58,92,176)
# ------------------------------------------------------------ hair, hats, clothes
def lash(fx,ey,ex0,rx,ry,yaw,t):
    for q in(-1,1): ex=fx+q*ex0*(1-.34*max(0,q*yaw)); [line([(ex+q*(24+i*7),ey-24+i*13),(ex+q*(44+i*7),ey-36+i*14)],7) for i in range(2)]
def fringe(rx,ry,cy,hy,fx,hc):
    shp(sm([(-rx*1.02,cy+30),(-rx*1.08,cy-ry*.55),(-rx*.5,cy-ry*1.02),(rx*.5,cy-ry*1.02),(rx*1.08,cy-ry*.55),(rx*1.02,cy+30),(rx*.86,cy-4),(rx*.84,cy-ry*.40),(fx*.6+rx*.46,cy-ry*.36),(fx*.6+rx*.20,cy-ry*.50),(fx*.6-rx*.06,cy-ry*.34),(fx*.6-rx*.34,cy-ry*.50),(-rx*.80,cy-ry*.36),(-rx*.86,cy-4)]),hc,7,.10)
def bun(rx,ry,cy,yaw,hc,k=1.): q=-1 if yaw>=0 else 1; shp(ell(q*rx*1.02,cy+44,46*k,50*k),hc,7,.14); line([(q*rx*.86,cy+30),(q*rx*1.05,cy+20),(q*rx*1.16,cy+50)],4.5,dk(hc,.6))
def plaid(p,x0,x1,y0,y1,st=46,col=CK,w=5):
    c=G.c; c.save(); c.clipPath(p,True); [c.drawLine(x,y0,x+(x-(x0+x1)/2)*.35,y1,LN(w,col,170)) for x in np.arange(x0,x1,st)]; [c.drawLine(x0-60,y,x1+60,y,LN(w,col,170)) for y in np.arange(y0,y1,st)]; [c.drawLine(x+12,y0,x+12+(x-(x0+x1)/2)*.35,y1,LN(2.5,(206,90,80),190)) for x in np.arange(x0,x1,st)]; c.restore()
def h_nellie(rx,ry,cy,hy,fx,yaw,hc,t):
    bun(rx,ry,cy,yaw,hc); fringe(rx,ry,cy,hy,fx,hc); d=1 if yaw>=0 else -1
    p=sm([(-rx*.98,hy+10),(-rx*1.0,hy-50),(-rx*.55,hy-116),(0,hy-130),(rx*.55,hy-116),(rx*1.0,hy-50),(rx*.98,hy+10),(0,hy+22)]); G.c.drawPath(p,P(COAT)); plaid(p,-rx*1.1,rx*1.1,hy-140,hy+30,38); shp(p,COAT,7.5,0) if False else ink(p,7.5); [shp(sm([(fx*.7+q*rx*.20-rx*.5*(1 if q*d>0 else .7),hy+6),(fx*.7+q*rx*.2,hy+16),(fx*.7+q*rx*.20+rx*.5,hy+6),(fx*.9+q*rx*.3+rx*.42,hy+44),(fx*.9+q*rx*.3,hy+56),(fx*.9+q*rx*.3-rx*.42,hy+44)]),COAT,7,.12) for q in(0,)]; shp(ell(0,hy-128,16,12),(206,90,80),6,.1)
def h_liz(rx,ry,cy,hy,fx,yaw,hc,t):
    bun(rx,ry,cy,yaw,hc,1.2); fringe(rx,ry,cy,hy,fx,hc); q=(150,70,130)
    shp(sm([(-rx*.76,hy),(-rx*.7,hy-96),(0,hy-120),(rx*.7,hy-96),(rx*.76,hy)]),q,7.5,.14); shp(sm([(-rx*.78,hy+2),(-rx*.76,hy-36),(0,hy-28),(rx*.76,hy-36),(rx*.78,hy+2),(0,hy+12)]),(255,206,120),6,.1); shp(sm([(-rx*1.62,hy-34),(-rx*.9,hy-8),(0,hy-6),(rx*.9,hy-8),(rx*1.62,hy-34),(rx*1.2,hy+26),(0,hy+38),(-rx*1.2,hy+26)]),q,7.5,.14)
    w=10*math.sin(t*2.2); [shp(sm([(rx*.5,hy-30),(rx*(.6+.25*i),hy-150-20*i),(rx*(1.0+.35*i)+w,hy-210+34*i),(rx*(1.1+.3*i)+w,hy-150+40*i),(rx*.8,hy-60)]),((255,250,240),(255,190,206),(120,200,200))[i],6,.1) for i in range(3)]
def h_bowler(rx,ry,cy,hy,fx,yaw,hc,t,col=(92,62,58)): shp(sm([(-rx*.84,hy+4),(-rx*.86,hy-70),(-rx*.46,hy-128),(rx*.46,hy-128),(rx*.86,hy-70),(rx*.84,hy+4)]),col,7.5,.14); shp(sm([(-rx*.85,hy+2),(-rx*.86,hy-34),(0,hy-24),(rx*.86,hy-34),(rx*.85,hy+2),(0,hy+12)]),(40,34,44),6,.1); shp(sm([(-rx*1.26,hy-26),(-rx*.8,hy+0),(0,hy+4),(rx*.8,hy+0),(rx*1.26,hy-26),(rx*1.02,hy+24),(0,hy+34),(-rx*1.02,hy+24)]),col,7.5,.14)
def h_boater(rx,ry,cy,hy,fx,yaw,hc,t): shp(rr(-rx*.78,hy-90,rx*1.56,96,10),(252,226,150),7.5,.12); shp(rr(-rx*.79,hy-44,rx*1.58,40,4),(206,60,66),6,.1); shp(ell(0,hy+6,rx*1.34,24),(252,226,150),7.5,.14)
def h_cow(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*.74,hy),(-rx*.7,hy-120),(-rx*.3,hy-150),(0,hy-120),(rx*.3,hy-150),(rx*.7,hy-120),(rx*.74,hy)]),(178,120,74),7.5,.14); shp(sm([(-rx*1.9,hy-70),(-rx*1.0,hy-14),(0,hy-8),(rx*1.0,hy-14),(rx*1.9,hy-70),(rx*1.3,hy+22),(0,hy+32),(-rx*1.3,hy+22)]),(196,138,86),7.5,.14)
def h_verne(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.03,cy+10),(-rx*1.14,cy-ry*.60),(-rx*.66,cy-ry*1.22),(0,cy-ry*1.16),(rx*.66,cy-ry*1.26),(rx*1.14,cy-ry*.62),(rx*1.03,cy+10),(rx*.84,cy-ry*.40),(fx*.7+rx*.40,cy-ry*.72),(fx*.7-rx*.10,cy-ry*.66),(fx*.7-rx*.5,cy-ry*.70),(-rx*.84,cy-ry*.40)]),hc,7.5,.12); [line([(q*rx*.9,cy-ry*.7),(q*rx*.5,cy-ry*1.02)],5,dk(hc,.74)) for q in(-1,1)]
def h_visor(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.03,cy-14),(-rx*1.05,cy-ry*.7),(-rx*.5,cy-ry*1.12),(rx*.5,cy-ry*1.12),(rx*1.05,cy-ry*.7),(rx*1.03,cy-14),(rx*.86,cy-ry*.44),(-rx*.86,cy-ry*.44)]),hc,7,.12); line([(-rx*1.0,hy+16),(0,hy+26),(rx*1.0,hy+16)],22,(40,96,80)); shp(sm([(fx-rx*.86,hy+14),(fx,hy+24),(fx+rx*.86,hy+14),(fx*1.2+rx*.80,hy+62),(fx*1.2,hy+82),(fx*1.2-rx*.80,hy+62)]),(80,176,130),7,.1)
def h_sou(rx,ry,cy,hy,fx,yaw,hc,t): q=(250,196,60); shp(sm([(-rx*.92,hy+6),(-rx*.88,hy-90),(-rx*.3,hy-142),(rx*.3,hy-142),(rx*.88,hy-90),(rx*.92,hy+6)]),q,7.5,.14); [line([(a*rx*.4,hy-130),(a*rx*.62,hy)],4.5,dk(q,.7)) for a in(-1,0,1)]; shp(sm([(-rx*1.5,cy-ry*.10),(-rx*1.02,hy-8),(0,hy-2),(rx*1.02,hy-8),(rx*1.5,cy-ry*.10),(rx*1.05,hy+30),(0,hy+44),(-rx*1.05,hy+30)]),q,7.5,.14)
def h_eng(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.0,hy+8),(-rx*1.1,hy-80),(0,hy-104),(rx*1.1,hy-80),(rx*1.0,hy+8),(0,hy+18)]),(70,84,110),7.5,.14); shp(ell(fx*.5,hy-40,20,20),(255,206,80),5.5,.1); shp(sm([(fx-rx*.8,hy+8),(fx,hy+16),(fx+rx*.8,hy+8),(fx+rx*.66,hy+46),(fx,hy+56),(fx-rx*.66,hy+46)]),(44,50,70),7,.1)
def soot(fx,ey,ex0,rx,ry,yaw,t): [G.c.drawOval(R(fx+a*rx-w,ey+b-h,2*w,2*h),P((60,50,66),130)) for a,b,w,h in((-.55,60,30,14),(.5,44,24,12),(.1,-74,34,10))]
def d_nellie(mx,sy,tw,hy,wd,yaw,t):
    sw=8*math.sin(t*2.4); shp(sm([(mx-tw*.9,hy+100),(mx+tw*.9,hy+100),(mx+tw*1.36+sw,hy+296),(mx+sw,hy+308),(mx-tw*1.36+sw,hy+296)]),BLUE,7.5,.10); [line([(mx+q*tw*.5,hy+230),(mx+q*tw*.8+sw,hy+296)],5,dk(BLUE,.7)) for q in(-1,0,1)]
    p=sm([(mx-tw*.86,sy+60),(mx-tw*.95,sy+180),(mx-tw*1.02,hy+40),(mx-tw*1.24+sw*.6,hy+236),(mx+sw*.6,hy+246),(mx+tw*1.24+sw*.6,hy+236),(mx+tw*1.02,hy+40),(mx+tw*.95,sy+180),(mx+tw*.86,sy+60),(mx,sy+20)]); shp(p,COAT,0,.10); plaid(p,mx-tw*1.3,mx+tw*1.3,sy+20,hy+250,52); ink(p,7.5); line([(mx,sy+60),(mx+4,hy+244)],6); [shp(ell(mx+22,sy+170+i*66,10,10),(206,90,80),5,.1) for i in range(4)]; shp(rr(mx-tw*.98,hy-34,tw*1.96,34,8),(150,92,62),6.5,.1); shp(rr(mx-18,hy-40,40,46,6),(255,210,90),5.5,.1)
    q=sm([(mx-tw*1.02,sy+50),(mx-tw*1.10,sy+130),(mx,sy+172),(mx+tw*1.10,sy+130),(mx+tw*1.02,sy+50),(mx+tw*.5,sy+0),(mx,sy+14),(mx-tw*.5,sy+0)]); shp(q,COAT,0,.1); plaid(q,mx-tw*1.2,mx+tw*1.2,sy-10,sy+180,44); ink(q,7); [shp(sm([(mx,sy+14),(mx+k*56,sy-8),(mx+k*70,sy+40),(mx+k*20,sy+56)]),BLUE,6,.1) for k in(-1,1)]
def gown(col,trim=(255,236,220),puff=True):
    def f(mx,sy,tw,hy,wd,yaw,t):
        sw=8*math.sin(t*2.2); shp(sm([(mx-tw*.62,hy-30),(mx+tw*.62,hy-30),(mx+tw*1.3,hy+130),(mx+tw*1.6+sw,hy+298),(mx+sw,hy+310),(mx-tw*1.6+sw,hy+298),(mx-tw*1.3,hy+130)]),col,7.5,.10); [line([(mx+q*tw*.4,hy+40),(mx+q*tw*1.0+sw,hy+290)],5,dk(col,.7)) for q in(-1,0,1)]; line([(mx-tw*1.46+sw,hy+262),(mx+sw,hy+276),(mx+tw*1.46+sw,hy+262)],13,trim); shp(rr(mx-tw*.7,hy-46,tw*1.4,30,8),trim,6,.1); [G.c.drawCircle(mx,sy+80+i*44,7,P(trim)) for i in range(4)]; shp(sm([(mx-40,sy-12),(mx+40,sy-12),(mx+46,sy+26),(mx,sy+48),(mx-46,sy+26)]),trim,6,.1); shp(ell(mx,sy+30,14,16),(255,206,90),5,.1)
    return f
def d_susp(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.80,sy+30),(mx-tw*.3,sy+4),(mx,sy+80),(mx+tw*.3,sy+4),(mx+tw*.80,sy+30),(mx+tw*.86,hy+18),(mx,hy+34),(mx-tw*.86,hy+18)]),(206,150,70),6.5,.1); line([(mx,sy+84),(mx+2,hy+30)],5); [G.c.drawCircle(mx+16,sy+120+i*46,7,P(IN)) for i in range(3)]; line([(mx+16,sy+212),(mx+tw*.4,sy+240),(mx+tw*.66,sy+200)],6,(255,226,110)); [shp(sm([(mx,sy+18),(mx+q*44,sy-6),(mx+q*50,sy+42)]),(190,50,60),5.5,.1) for q in(-1,1)]
def d_garter(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.70,sy+24),(mx-tw*.26,sy+4),(mx,sy+90),(mx+tw*.26,sy+4),(mx+tw*.70,sy+24),(mx+tw*.74,hy+16),(mx,hy+30),(mx-tw*.74,hy+16)]),(120,80,110),6.5,.1); shp(poly((mx-10,sy+8),(mx+10,sy+8),(mx+16,sy+110),(mx,sy+130),(mx-16,sy+110)),(40,96,120),5.5,.1)
def d_oil(mx,sy,tw,hy,wd,yaw,t): q=(250,196,60); shp(sm([(mx-tw*.94,sy+50),(mx-tw*1.0,hy),(mx-tw*1.16,hy+150),(mx,hy+162),(mx+tw*1.16,hy+150),(mx+tw*1.0,hy),(mx+tw*.94,sy+50),(mx,sy+10)]),q,7.5,.12); line([(mx,sy+30),(mx+3,hy+156)],6); [shp(rr(mx-34,sy+80+i*76,68,16,8),(110,80,60),5,.1) for i in range(5)]
def d_over(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.58,sy+110),(mx+tw*.58,sy+110),(mx+tw*.94,hy-20),(mx+tw*.9,hy+30),(mx-tw*.9,hy+30),(mx-tw*.94,hy-20)]),(70,84,120),7,.12); [line([(mx+q*tw*.5,sy+116),(mx+q*tw*.62,sy+14)],22,(70,84,120)) for q in(-1,1)]; [G.c.drawCircle(mx+q*tw*.5,sy+126,9,P((255,206,80))) for q in(-1,1)]; shp(rr(mx-34,sy+150,68,60,6),(56,68,100),5.5,.1)
def d_collar(mx,sy,tw,hy,wd,yaw,t): line([(mx,sy+50),(mx+2,hy+28)],5,(90,88,110)); shp(rr(mx-58,sy-6,116,40,12),WH,6,.05); [shp(poly((mx+q*4,sy+30),(mx+q*30,sy+30),(mx+q*40,sy+100),(mx+q*8,sy+100)),WH,5.5,.05) for q in(-1,1)]
CAST.update(
 nellie=dict(sk=(252,212,180),top=COAT,leg=(58,44,60),hair=(92,54,44),hat=h_nellie,nose='button',face=(.98,1.0),wide=.80,dress=d_nellie,facefn=lash,shoe=(70,44,50)),
 liz=dict(sk=(254,216,190),top=(206,92,130),leg=(58,44,60),hair=(170,78,40),hat=h_liz,nose='button',face=(.92,1.06),wide=.76,dress=gown((206,92,130)),facefn=lash),
 boss=dict(sk=(244,178,142),top=(250,244,232),leg=(96,84,100),hair=(120,70,50),hat=h_bowler,beard='tache',nose='big',face=(1.24,.96),wide=1.40,dress=d_susp),
 verne=dict(sk=(248,204,172),top=(70,72,104),leg=(70,72,104),hair=(244,240,234),hat=h_verne,beard='full',nose='round',face=(1.04,1.0),wide=1.12,dress=d_coat((70,72,104),(170,70,80))),
 clerk=dict(sk=(246,200,160),top=(250,246,234),leg=(84,80,104),hair=(190,140,70),hat=h_visor,nose='long',face=(.88,1.14),wide=.82,dress=d_garter,facefn=glasses),
 salt=dict(sk=(222,150,116),top=(250,196,60),leg=(110,90,84),hair=(210,204,198),hat=h_sou,beard='full',nose='big',face=(1.06,1.0),wide=1.12,dress=d_oil),
 salt2=dict(sk=(238,180,140),top=(250,196,60),leg=(110,90,84),hair=(180,90,50),hat=h_sou,beard='stubble',nose='long',face=(.88,1.12),wide=.88,dress=d_oil),
 chief=dict(sk=(232,170,130),top=(226,96,70),leg=(70,84,120),hair=(60,44,48),hat=h_eng,beard='tache',nose='round',face=(1.12,.98),wide=1.24,dress=d_over,facefn=soot),
 joe=dict(sk=(246,196,158),top=(84,140,150),leg=(220,206,170),hair=(120,76,48),hat=h_boater,beard='tache',nose='round',face=(1.0,1.02),wide=1.0,dress=d_coat((84,140,150),(250,226,150))),
 may=dict(sk=(250,206,176),top=(110,160,90),leg=(58,44,60),hair=(230,176,90),hat=lambda rx,ry,cy,hy,fx,yaw,hc,t:(bun(rx,ry,cy,yaw,hc),fringe(rx,ry,cy,hy,fx,hc),h_boater(rx,ry,cy,hy,fx,yaw,hc,t)),nose='button',face=(1.02,.98),wide=.80,dress=gown((110,160,90)),facefn=lash),
 tex=dict(sk=(236,172,128),top=(206,96,70),leg=(80,100,150),hair=(150,90,54),hat=h_cow,beard='tache',nose='big',face=(1.08,1.0),wide=1.10),
 fogg=dict(sk=(246,206,176),top=(54,50,74),leg=(120,112,130),hair=(70,50,50),hat=h_top,beard='tache',nose='long',face=(.86,1.16),wide=.90,dress=d_coat((54,50,74),(250,246,236),(170,60,80))),
 butler=dict(sk=(250,204,170),top=(230,120,60),leg=(70,84,130),hair=(210,120,50),hat='none',nose='round',face=(1.14,.98),wide=1.02),
 mag=dict(sk=(238,184,144),top=(64,116,90),leg=(86,80,96),hair=(196,190,186),hat=h_bald,beard='tache',nose='round',face=(1.02,1.10),wide=1.10,dress=d_coat((64,116,90),(250,214,120))),
 rev=dict(sk=(250,206,176),top=(48,46,62),leg=(48,46,62),hair=(200,180,150),hat=h_bald,nose='round',face=(1.08,1.0),wide=1.14,dress=d_collar),
 rev2=dict(sk=(226,164,126),top=(48,46,62),leg=(48,46,62),hair=(60,46,48),hat='none',nose='long',face=(.86,1.16),wide=.82,dress=d_collar),
 shady=dict(sk=(196,160,150),top=(96,96,120),leg=(70,68,88),hair=(60,50,60),hat=lambda *a:h_bowler(*a,col=(60,58,80)),beard='tache',nose='long',face=(.94,1.10),wide=1.0,dress=d_coat((96,96,120),(96,96,120))),
 newsie=dict(sk=(214,156,116),top=(90,120,170),leg=(120,96,76),hair=(50,38,40),hat=h_cap,nose='button',face=(1.12,.96),wide=.82),
 seam=dict(sk=(240,190,156),top=(120,110,170),leg=(58,44,60),hair=(226,222,218),hat=lambda rx,ry,cy,hy,fx,yaw,hc,t:(bun(rx,ry,cy,yaw,hc),fringe(rx,ry,cy,hy,fx,hc),shp(ell(0,cy-ry*1.12,52,44),hc,7,.14)),nose='long',face=(.94,1.06),wide=.86,dress=gown((120,110,170),(250,240,220)),facefn=glasses),
)
# ------------------------------------------------------------ the monkey: grey, pink face, red bandana
_src=inspect.getsource(cast.monkey).replace('B=(150,96,62)','B=(150,146,160)').replace('C=(246,206,160)','C=(255,198,180)').replace('(96,56,40)','(80,72,90)').replace('def monkey','def mk')
exec(_src)
_mk=mk
def mk(x,y,s,t,*a,scarf=True,**k):
    _mk(x,y,s,t,*a,**k)
    if scarf and k.get('pose','sit') not in('hang','cover') and not(len(a)>2 and a[2] in('hang','cover')):
        with at(x,y,s): shp(sm([(-58,-128),(0,-112),(58,-128),(50,-104),(0,-82),(-50,-104)]),(226,60,66),6,.1); shp(sm([(-8,-94),(20,-96),(34,-54),(6,-60)]),(226,60,66),6,.1)
# ------------------------------------------------------------ things
def jar(x,y,k,r=0,mood=None,t=0,look=(0,0)):
    """the cold cream. y = bottom, 150 tall"""
    with at(x,y,k,r):
        shp(rr(-62,-112,124,112,18),(255,252,246),8,.14); shp(rr(-68,-146,136,40,10),(120,196,206),8,.16); shp(rr(-52,-52,104,40,4),(250,196,206),5,0); text('COLD CREAM',0,-23,20,(150,40,70),'head',mw=92)
        if mood:
            for q in(-1,1): G.c.drawCircle(q*22,-78,14,P(WH)); G.c.drawCircle(q*22,-78,14,LN(4.5)); G.c.drawCircle(q*22+look[0]*5,-78+look[1]*5,6,P(IN)); line([(q*36,-104 if mood=='mad' else -98),(q*10,-94 if mood=='mad' else -100)],6)
def bag(x,y,k,r=0,open_=0.,stuff=0.,t=0,sq=0.):
    """leather gripsack. y = bottom, about 300 wide, 210 tall"""
    BR=(176,104,62)
    with at(x,y,k,r):
        G.c.scale(1+sq*.4,1-sq)
        if open_>.02:
            shp(sm([(-140,-170),(-150,-190-50*open_),(150,-190-50*open_),(140,-170)]),dk(BR,.6),8,0)
            if stuff>.02: [shp(sm([(-120+i*46,-150),(-128+i*46+6*math.sin(t*3+i),-200-60*stuff-18*(i%2)),(-84+i*46,-214-60*stuff-18*((i+1)%2)),(-74+i*46,-150)]),((255,250,240),(250,190,206),(120,196,206),(255,226,130),(190,170,230))[i%5],6,.1) for i in range(5)]
        for q in((-1,) if open_>.3 else (0,)): line([(-60,-196-40*open_),(-50,-262-40*open_),(50,-262-40*open_),(60,-196-40*open_)],22,IN); line([(-60,-196-40*open_),(-50,-262-40*open_),(50,-262-40*open_),(60,-196-40*open_)],12,(120,66,46))
        shp(sm([(-150,-4),(-166,-90),(-140,-184),(0,-196),(140,-184),(166,-90),(150,-4),(0,6)]),BR,9,.16,True); line([(-140,-168),(0,-178),(140,-168)],16,(214,168,90)); line([(-150,-50),(0,-40),(150,-50)],5,dk(BR,.66)); shp(rr(-24,-192,48,40,6),(255,210,90),6,.1); text('N.B.',0,-84,54,(255,226,170),'serif')
def steamer(x,y,k,t=0,flip=1,fun=(250,200,110),hull=(48,50,74),name=None,smoke=1.,seed=0,roll=1.,n=2,crew=None):
    """ocean liner of 1889. y = waterline, 1000 long, bow right"""
    c=G.c
    with at(x,y,k,1.4*roll*math.sin(t*1.1+seed),k*flip):
        c.translate(0,6*roll*math.sin(t*1.5+seed)); fx=[-120,90] if n==2 else [0]
        for f in fx:
            if smoke>0: [c.drawCircle(f-30-170*u-20*math.sin(i+t),-370-90*u,(22+50*u),P((96,92,112),170*(1-u)*smoke)) for i in range(6) for u in [(t*.35+i/6+f*.003)%1]]
            shp(poly((f-34,-170),(f-46,-350),(f+22,-350),(f+34,-170)),fun,8,.18); shp(poly((f-45,-316),(f-46,-352),(f+22,-352),(f+24,-316)),(40,38,54),7,0)
        for m,h in((-330,430),(300,450)): tube([(m,-130),(m-14,-h)],11,(170,120,80),5); line([(m-14,-h),(m+130,-120)],3); line([(m-14,-h),(m-150,-120)],3); [line([(m-60,-h+110+i*70),(m+44,-h+104+i*70)],9) for i in range(2)]
        fl=[(-344+i*18,-424+5*math.sin(t*7-i)) for i in range(6)]; shp(sm([(a,b) for a,b in fl]+[(a,b+44) for a,b in fl[::-1]]),(214,50,60),4,0)
        shp(rr(-250,-176,470,70,8),(250,246,234),7.5,.10); [shp(rr(-226+i*56,-156,30,30,5),(255,226,130),4.5,0) for i in range(8)]; crew and crew()
        p=sm([(-500,-120),(-300,-96),(200,-98),(420,-122),(540,-150),(486,-50),(456,46),(200,58),(-300,56),(-450,40)]); shp(p,hull,9,.14); c.save(); c.clipPath(p,True); c.drawRect(R(-560,16,1160,60),P((190,62,58))); line([(-560,-84),(100,-74),(560,-120)],9,(250,226,160)); [c.drawCircle(-400+i*66,-36,12,P((255,226,130))) or c.drawCircle(-400+i*66,-36,12,LN(4)) for i in range(13)]; c.restore(); ink(p,9); name and text(name,250,-2,34,(250,240,210),'serif')
        wv=[(-540+i*54,54+7*math.sin(t*4+i*1.2)) for i in range(21)]; line(wv,12,(236,250,252))
def wheel(x,y,r,a):
    G.c.drawCircle(x,y,r,LN(r*.30+8)); G.c.drawCircle(x,y,r,LN(r*.22,(206,66,60))); [line([(x,y),(x+r*math.cos(a+q),y+r*math.sin(a+q))],6,(240,200,110)) for q in np.arange(0,6.2,1.047)]; shp(ell(x,y,r*.22,r*.22),(255,210,90),5,0)
def train(x,y,k,t,flip=1,win=None,snow=False,steam=1.,sp=7.,wave=None):
    """locomotive + tender + one car. y = rail, x = middle, about 1500 long, nose right. win(c) draws somebody in the car window"""
    c=G.c; a=t*sp; j=5*math.sin(t*22)*(sp>0)
    with at(x,y,k,0,k*flip):
        for i in range(8):
            u=(t*.8+i/8)%1; steam and c.drawCircle(560-620*u,-470-120*u+16*math.sin(i*3),(36+90*u),P((252,250,250),235*(1-u)*steam)); 
        # car
        shp(rr(-780,-330+j,620,240,14),(196,60,64),9,.10); shp(rr(-800,-366+j,660,46,18),(110,60,70),9,.1); shp(rr(-770,-300+j,600,30,6),(255,226,140),5,0); text('NELLIE BLY SPECIAL',-470,-275+j,27,(110,40,50),'serif')
        for i in range(5): 
            q=rr(-752+i*118,-250+j,92,104,8); shp(q,(255,238,180),7,0)
            if win and i==wave: c.save(); c.clipPath(q,True); win(-706+i*118,-146+j); c.restore(); ink(q,7)
        [wheel(q,-40,38,a*1.8) for q in(-700,-600,-340,-240)]; line([(-160,-70),(-110,-70)],18)
        # tender, engine
        shp(rr(-110,-230-j*.6,190,150,8),(44,84,96),9,.14); shp(sm([(-100,-226),(-70,-262),(-10,-278),(50,-256),(74,-226)]),(48,40,54),8,.1); [wheel(q,-40,38,a*1.8) for q in(-60,40)]; line([(80,-70),(120,-70)],18)
        shp(rr(110,-380-j,170,290,8),(44,110,104),9,.12); shp(rr(94,-404-j,206,34,12),(196,60,64),8,.1); shp(rr(140,-340-j,104,96,8),(255,238,180),7,0); shp(rr(270,-270-j,400,150,40),(44,110,104),9,.18,True); [shp(rr(b,-274-j,20,158,5),(255,210,90),6,.1) for b in(330,460,590)]
        shp(poly((560,-268-j),(536,-430-j),(520,-470-j),(630,-470-j),(614,-430-j),(590,-268-j)),(48,40,54),8,.16); shp(sm([(400,-268-j),(400,-316-j),(430,-336-j),(460,-316-j),(460,-268-j)]),(255,210,90),7,.16); shp(rr(660,-260-j,46,56,8),(255,210,90),7,.1); glow(720,-232,120,(255,240,170),160); shp(rr(120,-124,560,34,6),(60,50,64),8,.1)
        shp(poly((680,-120),(800,-10),(660,-10)),(206,66,60),8,.1); [line([(684,-110),(690+i*34,-14)],5) for i in range(4)]; [wheel(q,-72,68,a) for q in(200,370)]; [wheel(q,-40,36,a*1.8) for q in(520,610)]
        q=(34*math.cos(a),34*math.sin(a)); line([(200+q[0],-72+q[1]),(370+q[0],-72+q[1]),(560,-80)],17); line([(200+q[0],-72+q[1]),(370+q[0],-72+q[1]),(560,-80)],8,(214,220,226))
        if snow: r=rng(3); [c.drawCircle(780-300*u*(.4+r.random()),-20-150*math.sin(u*3.1)*r.uniform(.4,1.2),r.uniform(12,34)*(1.2-u),P((255,255,255),230)) for i in range(24) for u in [(t*1.5+i/24)%1]]
def rails(y,sl=1.):
    c=G.c; [shp(rr(a,y+8,X(70,54),X(24,22),4),(150,100,74),5,0) for a in np.arange(-40,G.W+80,X(120,96))]; line([(-20,y+6),(G.W+20,y+6)],14); line([(-20,y+4),(G.W+20,y+4)],7,(210,214,224))
def book(x,y,k,r=0):
    with at(x,y,k,r): G.c.drawPath(rr(-196,-266,420,560,14),P((40,20,40),70)); shp(rr(-190,-262,392,540,8),(250,240,214),8,.05); shp(rr(-210,-280,400,540,12),(196,52,58),10,.06); shp(rr(-184,-254,348,488,8),(196,52,58),5,0,line=(255,214,110)); [text(q,-10,b,z,(255,226,130),'serif',mw=310) for q,b,z in(('AROUND',-176,72),('THE WORLD',-104,60),('IN',-52,40),('80',94,170),('DAYS',164,72))]; text('JULES VERNE',-10,216,34,(255,240,200),'serif')
def balloon(x,y,k,t=0):
    with at(x,y,k,3*math.sin(t)): [line([(q*60,-120),(q*34,10)],4) for q in(-1,-.3,.3,1)]; shp(sm([(0,-100),(-120,-190),(-150,-320),(0,-440),(150,-320),(120,-190)]),(236,96,80),9,.12,True); [shp(sm([(q*20,-104),(q*78,-200),(q*92,-320),(0,-438),(q*30,-320),(q*26,-200)]),(255,226,130),6,0) for q in(-1,1)]; shp(rr(-42,6,84,60,8),(176,120,76),7,.14)
def lantern(x,y,k,t=0,s=0): 
    with at(x,y,k,5*math.sin(t*1.4+s)): line([(0,-60),(0,0)],5); shp(ell(0,46,52,44),(230,60,56),7,.12,True); [line([(q*24,8),(q*30,46),(q*24,84)],4,(255,190,90)) for q in(-1,0,1)]; [shp(rr(-22,b,44,14,3),(255,210,90),5,0) for b in(-6,84)]; line([(0,98),(0,132)],6,(255,190,90))
def junk(x,y,k,t=0,s=0):
    with at(x,y,k,2*math.sin(t+s)): tube([(20,-40),(20,-330)],12,(120,80,60),6); shp(sm([(20,-330),(150,-280),(166,-160),(130,-70),(20,-80),(-60,-90),(-70,-200)]),(214,90,60),8,.12); [line([(-66,-130-i*50),(154,-140-i*50)],5,(130,50,46)) for i in range(4)]; shp(sm([(-190,-70),(-150,-30),(120,-30),(190,-80),(150,24),(-140,24)]),(140,84,60),8,.14); line([(-220+i*44,26+6*math.sin(t*4+i)) for i in range(11)],10,(236,250,252))
def cannon(x,y,k,t,fire=0.,flip=1):
    with at(x,y,k,0,k*flip):
        with at(0,-90,1,-24): shp(sm([(-120,-44),(-140,0),(-120,44),(180,30),(200,34),(200,-34),(180,-30)]),(70,76,100),9,.18,True); fire>0 and [G.c.drawCircle(230+220*fire*u+30*math.sin(u*9),-60*fire*math.sin(u*7),(40+80*fire)*(1.1-u*.4),P((255,246,230),235*(1.2-fire))) for u in(.1,.3,.5,.7,.9)]
        wheel(0,-60,60,0)
def confetti(t,n=70,seed=3,a=1.):
    r=rng(seed); [G.c.drawPath(poly((x,y),(x+16,y+5+6*math.sin(t*6+i)),(x+12,y+20),(x-4,y+14)),P(((255,214,60),(226,60,66),(120,196,206),WH,(250,150,180))[i%5],255*a)) for i in range(n) for x,y in [(r.uniform(0,G.W)+30*math.sin(t*2+i),(r.uniform(0,G.H)+t*r.uniform(160,320))%G.H)]]
def snowfall(t,n=90,v=1.,wind=60): r=rng(5); [G.c.drawCircle((r.uniform(0,G.W)-t*wind*r.uniform(.6,1.4))%G.W,(r.uniform(0,G.H)+t*v*r.uniform(120,260))%G.H,r.uniform(4,11),P(WH,230)) for i in range(n)]
def rain_(t,n=90,sl=.35): r=rng(6); [line([(x,y),(x-34*sl,y+44)],5,(200,226,246),a=170) for i in range(n) for x,y in [((r.uniform(0,G.W*1.2)-t*260)%(G.W*1.1),(r.uniform(0,G.H)+t*r.uniform(1300,1700))%G.H)]]
def bwave(y,col,t,amp,seed,ln=None):
    """storm wave with a curl line"""
    pts=[(-200,G.H+200),(-200,y)]+[(G.W*i/8,y+amp*math.sin(i*1.3+t*1.6+seed)+amp*.3*math.sin(i*2.9-t*2.3)) for i in range(-1,10)]+[(G.W+260,y),(G.W+260,G.H+200)]; G.c.drawPath(sm(pts),P(col)); line(pts[1:-1],13,(226,240,250)); line([(a,b+34) for a,b in pts[2:-2]],6,mix(col,WH,.35))
def globe(x,y,r,a):
    """spinning cartoon earth"""
    c=G.c; p=ell(x,y,r,r); shp(p,(70,170,220),12,.10); c.save(); c.clipPath(p,True)
    L=[(0,[(-.5,-.5),(-.1,-.72),(.35,-.6),(.42,-.35),(.16,-.12),(.02,.06),(-.12,-.1),(-.4,-.2)]),(.35,[(-.1,.1),(.22,.12),(.34,.34),(.12,.74),(0,.6),(-.12,.34)]),(1.7,[(-.3,-.62),(.2,-.7),(.4,-.5),(.3,-.3),(-.2,-.34)]),(1.9,[(-.34,-.18),(.2,-.2),(.42,.05),(.2,.5),(.02,.66),(-.12,.3),(-.36,.1)]),(2.9,[(-.5,-.6),(.3,-.74),(.7,-.5),(.5,-.1),(.2,.06),(0,-.1),(-.4,-.2)]),(3.6,[(-.2,.3),(.24,.26),(.32,.5),(0,.62),(-.26,.5)])]
    for o,q in L:
        u=((o+a+2.4)%4.8)-2.4; shp(sm([(x+(u+px)*r*.86,y+py*r) for px,py in q]),(120,196,110),8,.08)
    [line([(x-r*math.sqrt(max(0,1-b*b)),y+b*r),(x,y+b*r+r*.05),(x+r*math.sqrt(max(0,1-b*b)),y+b*r)],4,WH,a=90) for b in(-.6,0,.6)]; c.restore(); ink(p,12)
def trunk(x,y,k,col=(170,96,70),r=0):
    with at(x,y,k,r): shp(rr(-150,-170,300,170,14),col,9,.12); [shp(rr(a,-174,30,178,4),(226,170,90),6,.05) for a in(-110,80)]; shp(rr(-22,-110,44,50,6),(255,210,90),6,.1); line([(-150,-120),(150,-120)],6)
def clock(x,y,r,h,m):
    shp(ell(x,y,r,r),(206,96,80),10,.12); shp(ell(x,y,r*.82,r*.82),(255,250,232),7,.04); [line([(x+r*.68*math.sin(a),y-r*.68*math.cos(a)),(x+r*.76*math.sin(a),y-r*.76*math.cos(a))],8) for a in np.arange(0,6.2,.5236)]; [line([(x,y),(x+r*l*math.sin(q),y-r*l*math.cos(q))],w) for q,l,w in((h,.42,18),(m,.62,12))]; G.c.drawCircle(x,y,r*.07,P(IN))
def calen(x,y,k,a,b,r=0):
    with at(x,y,k,r): G.c.drawRect(R(-110,-122,240,270),P((40,20,40),70)); shp(rr(-120,-130,240,270,10),(255,252,240),8,.04); shp(rr(-120,-130,240,70,10),(214,60,60),7,.05); text(a,0,-80,46,WH,'head',mw=210); text(b,0,82,130 if len(b)<3 else 84,IN,'head',mw=214)
def bottle(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-40,0),(-46,-90),(-20,-130),(-16,-180),(16,-180),(20,-130),(46,-90),(40,0)]),(230,170,60),7,.2,True); shp(rr(-18,-204,36,28,5),(120,80,60),6,.1); shp(rr(-38,-84,76,50,3),PAP,5,0); text('LAMP',0,-62,22,IN,'head'); text('OIL',0,-41,20,IN,'head')
def sack(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-100,0),(-116,-120),(-84,-210),(-96,-240),(0,-222),(96,-240),(84,-210),(116,-120),(100,0),(0,8)]),(206,196,186),8,.14); text('CEMENT',0,-96,50,(90,84,100),'head'); text('100 LB',0,-50,36,(190,60,60),'head')
def shadowlady(x,y,s,col=(66,44,96)):
    with at(x,y,s): c=G.c; [c.drawPath(p,P(col)) for p in(sm([(-60,-560),(60,-560),(90,-420),(56,-330),(190,-20),(0,0),(-190,-20),(-56,-330),(-90,-420)]),ell(0,-690,120,136),sm([(-240,-800),(-110,-790),(-96,-890),(0,-910),(96,-890),(110,-790),(240,-800),(160,-756),(0,-744),(-160,-756)]),sm([(60,-880),(90,-1010),(190,-1060),(210,-980),(110,-860)]))]; text('?',0,-620,190,(255,226,130),'head')
# ------------------------------------------------------------ painted places
def floor(y,col,n=16,ln=None): G.c.drawRect(R(-10,y,G.W+20,G.H),P(col)); line([(-10,y),(G.W+10,y)],8); [line([(G.W/2+(i-n/2)*X(150,110),y),(G.W/2+(i-n/2)*X(330,250),G.H+10)],5,ln or dk(col,.7)) for i in range(n+1)]
def window(x,y,w,h,f,fr=(110,70,60)): 
    c=G.c; shp(rr(x-24,y-24,w+48,h+48,6),fr,9,.08); c.save(); c.clipRect(R(x,y,w,h)); f(x,y,w,h); c.restore(); ink(rr(x,y,w,h,3),8); line([(x+w/2,y),(x+w/2,y+h)],14,fr); line([(x,y+h*.45),(x+w,y+h*.45)],14,fr); shp(rr(x-46,y+h+16,w+92,28,6),dk(fr,1.2),8,.1)
def skyl(x,y,w,h): G.c.drawRect(R(x,y,w,h),P((150,214,240))); [shp(rr(x+a*w,y+h*(1-b),w*.24,h,2),q,5,.1) for a,b,q in((-.04,.5,(206,110,86)),(.18,.36,(240,196,140)),(.40,.60,(150,120,140)),(.62,.42,(222,140,96)),(.82,.55,(196,92,80)))]
def p_press():
    grad([(120,170,170),(150,196,186)],0,G.H); y=G.H*.74; [G.c.drawRect(R(a,0,X(60,50),y),P((138,186,180))) for a in np.arange(0,G.W,X(120,100))]; x,yy,w,h=X((1240,120,440,430),(560,330,400,480)); window(x,yy,w,h,skyl); floor(y,(186,124,86)); a,b,w2,h2=X((160,150,560,330),(50,420,420,330)); shp(rr(a,b,w2,h2,8),(150,92,70),9,.06); shp(rr(a+18,b+18,w2-36,h2-36,4),(250,240,214),6,0); text('THE WORLD',a+w2/2,b+100,X(72,56),IN,'serif',mw=w2-70); [line([(a+50,b+140+i*34),(a+w2-50-(i%3)*40,b+140+i*34)],7,(170,150,140)) for i in range(5)]
    for i in range(3): q=X(60+i*640,30+i*380); shp(rr(q,y-X(120,130),X(330,270),26,4),(130,80,62),7,.1); [line([(q+d,y-X(94,104)),(q+d,y+20)],14) for d in(20,X(310,250))]; [shp(rr(q+40+j*4,y-X(140,150)-j*14,X(120,100),14,2),PAP,4,0) for j in range(4+i)]
def p_room():
    grad([(250,206,170),(252,220,184)],0,G.H); r=rng(3); [shp(sm([(x+(j%2)*70,yy-16),(x+(j%2)*70+14,yy),(x+(j%2)*70,yy+16),(x+(j%2)*70-14,yy)]),(240,170,140),0,0) for j,yy in enumerate(np.arange(40,G.H*.7,100)) for x in np.arange(30,G.W,140)]; y=G.H*.74; x,yy,w,h=X((220,130,360,420),(90,330,330,460)); window(x,yy,w,h,skyl,(196,130,90)); [shp(sm([(x+q*(w/2)+w/2-40*q-60,yy-50),(x+q*(w/2)+w/2+60,yy-50),(x+q*(w/2)+w/2+50,yy+h+30),(x+q*(w/2)+w/2-50,yy+h+30)]),(226,96,100),7,.12) for q in(-1,1)]; a,b=X(1560,880),X(170,420); shp(rr(a-110,b,220,300,10),(214,160,76),9,.08); shp(rr(a-84,b+26,168,248,4),(176,220,224),6,0); [line([(a-50,b+150+i*50),(a+30,b+70+i*50)],10,WH,a=160) for i in range(2)]; shp(rr(-20,y-30,G.W+40,34,0),(250,240,224),7,0); floor(y+4,(196,130,96)); shp(ell(G.W/2,G.H*.90,G.W*.42,G.H*.07),(90,150,170),8,0); shp(ell(G.W/2,G.H*.90,G.W*.35,G.H*.05),(250,226,170),6,0)
def p_pier():
    sky([(92,170,226),(190,226,236),(255,230,196)],((.14,.12,1.1),(.52,.08,.9),(.88,.16,1.1))); y=G.H*.58; r=rng(4); [shp(rr(G.W*a,y-h,G.W*w,h,2),q,5,.08) for a,w,h,q in[(i/13,1/12,r.uniform(60,190)*X(1,1.2),((190,150,150),(206,170,140),(160,150,170))[i%3]) for i in range(13)]]; swell(y,(66,150,176),2,5); swell(y+G.H*.08,(44,126,160),4,8); ripple(y+10,y+G.H*.2,20,5); yy=G.H*.80; G.c.drawRect(R(-10,yy,G.W+20,G.H),P((196,144,98))); line([(-10,yy),(G.W+10,yy)],9); [line([(-10,yy+i*X(44,60)),(G.W+10,yy+i*X(44,60))],5,(140,96,70)) for i in range(1,7)]; [shp(rr(G.W*a-26,yy-54,52,80,10),(110,80,70),8,.16) for a in(.08,.36,.64,.92)]
def p_liner():
    """on deck of a steamship"""
    sky([(70,166,226),(160,220,240),(240,240,214)],((.2,.12,1.1),(.7,.07,1.2))); y=G.H*.46; swell(y,(40,150,180),2,5); swell(y+G.H*.07,(30,126,166),4,8); ripple(y+10,y+G.H*.2,20,5); yy=G.H*.66; floor(yy,(222,176,124)); [tube([(x,yy+6),(x,yy-X(170,190))],13,(250,248,240),6) for x in np.arange(30,G.W+90,X(210,190))]; [tube([(-20,yy-q),(G.W+20,yy-q)],12,(250,248,240) if q<150 else (186,120,76),5.5) for q in(X(60,66),X(114,126),X(170,190))]; x=X(1620,900); shp(sm([(x-170,yy-X(330,360)),(x+190,yy-X(330,360)),(x+150,yy-X(240,270)),(x-130,yy-X(240,270))]),(250,248,240),8,.16); [line([(x+q,yy-X(330,360)),(x+q,0)],7) for q in(-120,140)]
def p_atl():
    sky([(66,150,214),(150,210,232),(250,236,206)],((.12,.14,1.2),(.45,.08,1.),(.82,.17,1.4))); y=G.H*.50; swell(y,(44,150,170),2,6); swell(y+G.H*.10,(30,126,156),4,9); swell(y+G.H*.24,(24,104,142),6,12); ripple(y+14,G.H,40,5)
def p_england():
    sky([(130,150,170),(180,194,204),(214,214,206)],((.15,.10,1.4,(224,228,232),(160,174,190)),(.6,.14,1.7,(216,222,228),(150,166,184)),(.95,.07,1.2,(224,228,232),(160,174,190)))); y=G.H*.60; swell(y-20,(104,140,150),2,5); shp(sm([(-80,y+30),(-60,y-130),(G.W*.22,y-150),(G.W*.34,y-60),(G.W*.40,y+30)]),(150,160,140),8,.08); tx=G.W*.20; shp(poly((tx-34,y-140),(tx-22,y-330),(tx+22,y-330),(tx+34,y-140)),(246,244,238),7,.14); shp(rr(tx-26,y-380,52,54,5),(255,230,130),7,0); shp(poly((tx-34,y-380),(tx,y-416),(tx+34,y-380)),(206,70,64),7,0); swell(y+10,(90,128,142),7,6); yy=G.H*.76; G.c.drawRect(R(-10,yy,G.W+20,G.H),P((150,142,146))); line([(-10,yy),(G.W+10,yy)],9); [line([(x+(j%2)*50,yy+20+j*X(44,62)),(x+70+(j%2)*50,yy+16+j*X(44,62))],5,(114,106,116)) for j in range(7) for x in np.arange(-30,G.W,120)]
def p_verne():
    """Jules Verne's study"""
    grad([(120,60,80),(150,80,90)],0,G.H); y=G.H*.74; [line([(x,0),(x,y)],6,(136,68,84)) for x in np.arange(20,G.W,X(90,80))]; a,b,w2,h2=X((640,90,620,400),(230,330,620,420)); shp(rr(a-20,b-20,w2+40,h2+40,8),(214,160,76),9,.06); shp(rr(a,b,w2,h2,3),(170,214,220),7,0); G.c.save(); G.c.clipRect(R(a,b,w2,h2)); [shp(sm([(a+px*w2,b+py*h2) for px,py in q]),(236,206,130),6,.06) for q in([(.05,.2),(.28,.12),(.34,.3),(.22,.48),(.10,.36)],[(.22,.52),(.36,.60),(.30,.92),(.24,.80)],[(.46,.18),(.62,.10),(.92,.16),(.90,.40),(.74,.52),(.60,.40),(.48,.36)],[(.48,.46),(.62,.48),(.62,.70),(.54,.88),(.48,.62)],[(.80,.66),(.94,.68),(.92,.84),(.80,.82)])]; line([(a+px*w2,b+py*h2) for px,py in((.24,.30),(.46,.26),(.58,.44),(.70,.54),(.84,.34),(.97,.30))],9,(206,46,56)); G.c.restore(); ink(rr(a,b,w2,h2,3),7); floor(y,(130,84,70))
    for j in range(3):
        for x0,x1 in(X((0,480),(0,190)),X((1420,1920),(890,1080))): yy=y-60-j*X(210,260); shp(rr(x0-10,yy,x1-x0+20,24,3),(90,54,52),7,.1); r=rng(j+int(x0)); q=x0+10; 
        for x0,x1 in(X((0,480),(0,190)),X((1420,1920),(890,1080))):
            yy=y-60-j*X(210,260); r=rng(j+int(x0)+4); q=x0+10
            while q<x1-50: ww,hh=r.uniform(28,50),r.uniform(90,150); shp(rr(q,yy-hh,ww,hh,4),((226,170,70),(84,140,150),(206,86,76),(120,150,96),(190,180,200))[int(r.integers(5))],6,.1); q+=ww+3
def p_sing():
    """market street in Singapore"""
    sky([(70,186,216),(180,232,220),(255,236,180)],((.2,.08,1.),(.8,.12,1.1))); y=G.H*.70; r=rng(8); [palm(G.W*a,y-X(180,240),X(1.3,1.3),l,i) for i,(a,l) in enumerate(((.10,.2),(.52,-.2),(.95,-.3)))]
    for i in range(X(5,3)):
        w=G.W/X(5,3); x=i*w; h=X(430,640)+(i%2)*60; q=((250,206,120),(130,206,190),(250,170,150),(176,206,140),(250,226,170))[i%5]; shp(rr(x+4,y-h,w-8,h,3),q,8,.05); [shp(rr(x+w*(.14+.28*j),y-h+60,w*.18,X(130,200),5),(60,130,130),6,.06) for j in range(3)]; [line([(x+w*(.14+.28*j)+8,y-h+80+m*22),(x+w*(.32+.28*j)-8,y-h+80+m*22)],4,(30,90,94)) for j in range(3) for m in range(X(5,8))]; shp(poly((x-6,y-h),(x+20,y-h-60),(x+w-20,y-h-60),(x+w+6,y-h)),(214,100,70),8,.12); shp(rr(x+w*.10,y-X(190,220),w*.8,X(190,220),4),(110,70,70),7,0); shp(poly((x+6,y-X(230,270)),(x+w-6,y-X(230,270)),(x+w+16,y-X(170,200)),(x-16,y-X(170,200))),((226,70,64),(60,140,160),(250,190,70))[i%3],7,.06)
    G.c.drawRect(R(-10,y,G.W+20,G.H),P((232,194,140))); line([(-10,y),(G.W+10,y)],8); [shp(ell(a,b,r.uniform(12,26),8),(206,164,116),0,0) for a,b in zip(r.uniform(0,G.W,30),r.uniform(y+30,G.H,30))]
def p_hk():
    sky([(96,110,176),(220,150,160),(255,214,160)],((.2,.12,1.1,(250,196,190),(196,140,170)),(.7,.08,1.2,(250,206,190),(200,140,170)))); y=G.H*.56; shp(sm([(-80,y+30),(G.W*.06,y-90),(G.W*.24,y-X(220,300)),(G.W*.42,y-X(330,420)),(G.W*.56,y-X(250,330)),(G.W*.74,y-X(300,380)),(G.W*.92,y-120),(G.W+80,y+30)]),(96,140,130),9,.12); r=rng(4); [shp(rr(G.W*i/16+4,y-h,G.W/18,h,2),((250,236,206),(250,206,170),(214,226,220))[i%3],5,.08) for i in range(16) for h in[r.uniform(40,110)]]; swell(y,(150,140,176),2,5); swell(y+G.H*.10,(110,120,166),4,8); swell(y+G.H*.24,(84,104,154),6,11); ripple(y+14,G.H,36,5,(255,220,190),170); [junk(G.W*a,y+G.H*b,k,0,i) for i,(a,b,k) in enumerate(((.13,.06,.62),(.86,.09,.70)))]
def p_ofc():
    """ship office, Hong Kong"""
    grad([(70,140,140),(96,168,160)],0,G.H); y=G.H*.74; [shp(rr(x,y-X(190,220),X(150,130),X(180,210),4),(60,120,122),6,0) for x in np.arange(10,G.W,X(170,148))]; x,yy,w,h=X((110,110,400,400),(60,350,340,430)); window(x,yy,w,h,lambda a,b,c_,d:(G.c.drawRect(R(a,b,c_,d),P((250,190,160))),shp(sm([(a-30,b+d*.72),(a+c_*.3,b+d*.36),(a+c_*.6,b+d*.46),(a+c_+30,b+d*.70)]),(96,140,130),6,.1),G.c.drawRect(R(a,b+d*.70,c_,d),P((110,130,170))),junk(a+c_*.6,b+d*.86,.42)),(150,80,60)); a,b,w2,h2=X((1330,130,460,330),(600,120,390,290)); shp(rr(a,b,w2,h2,6),(150,80,60),9,.06); shp(rr(a+16,b+16,w2-32,h2-32,3),(250,240,214),6,0); text('NEXT SHIP',a+w2/2,b+84,54,(190,50,56),'serif'); text('YOKOHAMA',a+w2/2,b+166,62,IN,'serif'); text('DEC. 28',a+w2/2,b+X(250,240),66,(190,50,56),'serif'); [lantern(G.W*q,X(90,300),X(1.,.9),0,i) for i,q in enumerate(X((.36,.62),(.46,)))]; floor(y,(150,96,76))
def p_eng():
    grad([(70,44,60),(130,62,56),(90,46,54)],0,G.H); y=G.H*.78
    for i in range(X(4,2)): x=G.W*(i+.5)/X(4,2); r_=X(210,240); shp(ell(x,y-r_*1.1,r_,r_),(110,96,110),10,.12,True); shp(ell(x,y-r_*1.1,r_*.80,r_*.80),(140,120,128),7,.06); [G.c.drawCircle(x+r_*.9*math.cos(a),y-r_*1.1+r_*.9*math.sin(a),8,P(IN)) for a in np.arange(0,6.28,.4)]; [shp(rr(x+q*r_*.40-r_*.26,y-r_*.86,r_*.52,r_*.42,20),(255,170,70),8,0) for q in(-1,1)]; [glow(x+q*r_*.40,y-r_*.66,r_*.7,(255,180,80),170) for q in(-1,1)]
    [tube([(-20,b),(G.W+20,b)],q,c_,8) for b,q,c_ in((X(80,300),46,(196,120,70)),(X(150,390),26,(120,130,150)))]; [tube([(x,X(80,300)),(x,y-X(420,520))],30,(196,120,70),8) for x in np.arange(G.W*.125,G.W,G.W/4)]; floor(y,(80,70,86))
def p_storm():
    grad([(74,84,140),(110,130,176),(166,190,204)],0,G.H*.62); [cloud(G.W*a,G.H*b,k*X(1.3,1.1),(126,134,176),(88,94,142),i+2) for i,(a,b,k) in enumerate(((.1,.12,1.6),(.4,.07,1.9),(.72,.14,1.8),(.97,.08,1.5)))]; swell(G.H*.52,(74,130,160),2,22); swell(G.H*.64,(54,104,146),4,26); swell(G.H*.80,(42,84,130),6,30)
def p_wetdeck(): 
    p_storm(); yy=G.H*.70; G.c.drawRect(R(-10,yy,G.W+20,G.H),P((130,104,104))); line([(-10,yy),(G.W+10,yy)],8); [line([(G.W/2+(i-8)*X(150,110),yy),(G.W/2+(i-8)*X(330,250),G.H+10)],5,(90,70,80)) for i in range(17)]; [tube([(x,yy+6),(x,yy-X(170,190))],13,(214,216,226),6) for x in np.arange(30,G.W+90,X(210,190))]; [tube([(-20,yy-q),(G.W+20,yy-q)],12,(214,216,226),5.5) for q in(X(60,66),X(114,126),X(170,190))]
def pine(x,y,k,sn=True): tube([(x,y),(x,y-40*k)],20*k,(120,80,64),5); [shp(poly((x-(100-22*i)*k,y-(30+70*i)*k),(x,y-(150+70*i)*k),(x+(100-22*i)*k,y-(30+70*i)*k)),(60,120,110),6*min(1,k+.2),.14) for i in range(3)]; sn and [shp(sm([(x-(54-14*i)*k,y-(86+70*i)*k),(x,y-(152+70*i)*k),(x+(54-14*i)*k,y-(86+70*i)*k),(x+14*k,y-(98+70*i)*k),(x-14*k,y-(84+70*i)*k)]),WH,0,0) for i in range(3)]
def p_snow():
    sky([(110,150,206),(180,206,232),(240,240,246)],((.2,.08,1.2,(236,240,248),(180,196,220)),(.75,.12,1.4,(236,240,248),(180,196,220)))); y=G.H*.58; [(shp(poly((G.W*a-w,y+40),(G.W*a-w*.2,y-h),(G.W*a+w*.1,y-h*.86),(G.W*a+w,y+40)),(120,140,186),8,.14),shp(sm([(G.W*a-w*.46,y-h*.60),(G.W*a-w*.2,y-h),(G.W*a+w*.1,y-h*.86),(G.W*a+w*.40,y-h*.50),(G.W*a+w*.14,y-h*.62),(G.W*a-w*.10,y-h*.50),(G.W*a-w*.26,y-h*.66)]),(252,252,255),6,.06)) for a,w,h in((.16,X(420,330),X(330,420)),(.86,X(440,340),X(300,390)),(.52,X(460,360),X(400,500)))]; hills(y+20,((236,242,250),(222,232,246),(246,250,255)),3,50,.11); [pine(G.W*a,y+G.H*b,k) for a,b,k in((.05,.12,1.1),(.14,.10,.8),(.95,.13,1.2),(.84,.10,.8),(.34,.07,.6),(.66,.07,.55))]
def p_mesa():
    sky([(66,160,226),(170,220,230),(255,226,176)],((.2,.10,1.1),(.7,.07,1.2))); y=G.H*.62; [shp(sm([(G.W*a-w,y+20),(G.W*a-w*.8,y-h*.5),(G.W*a-w*.6,y-h),(G.W*a+w*.6,y-h*1.02),(G.W*a+w*.8,y-h*.5),(G.W*a+w,y+20)]),q,9,.14) for a,w,h,q in((.18,X(250,190),X(300,360),(226,120,84)),(.62,X(330,240),X(230,290),(236,140,96)),(.94,X(200,150),X(320,390),(214,106,80)))]; hills(y,((244,190,126),(232,166,106)),3,30,.13); [ (tube([(x,y+70),(x,y-70)],34,(90,150,100),7),tube([(x,y+0),(x-50,y-6),(x-50,y-50)],24,(90,150,100),6),tube([(x,y+20),(x+48,y+14),(x+48,y-36)],24,(90,150,100),6)) for x in(G.W*.40,G.W*.80)]
def bunting(y,k=1.): n=X(7,4); w=G.W/n; [(shp(sm([(i*w,y),(i*w+w/2,y+110*k),(i*w+w,y),(i*w+w/2,y+18)]),q0,7,.06),shp(sm([(i*w+w*.14,y+8),(i*w+w/2,y+76*k),(i*w+w*.86,y+8),(i*w+w/2,y+18)]),WH,0,0),shp(sm([(i*w+w*.28,y+10),(i*w+w/2,y+46*k),(i*w+w*.72,y+10),(i*w+w/2,y+18)]),(50,90,170),0,0)) for i in range(n) for q0 in((214,54,60),)]
def p_stat():
    """Jersey City station"""
    grad([(170,214,232),(214,234,236),(250,236,206)],0,G.H*.8); y=G.H*.70; [line([(G.W*i/X(8,5),0),(G.W*(i+.5)/X(8,5),X(140,300)),(G.W*(i+1)/X(8,5),0)],14,(90,120,140)) for i in range(X(8,5))]; tube([(-20,X(150,310)),(G.W+20,X(150,310))],30,(90,120,140),8); bunting(X(170,330),X(1.,1.1)); [tube([(x,X(160,320)),(x,y+10)],34,(110,144,160),8) for x in(G.W*.10,G.W*.90)]; r=rng(3); [shp(rr(G.W*i/9,y-h,G.W/9.4,h,2),((206,130,110),(236,196,150),(170,150,160))[i%3],6,.08) for i in range(9) for h in[r.uniform(90,220)]]; floor(y,(206,180,150)); 
def p_nyhome():
    """street with a newspaper wall"""
    MP.p_street()
PL.update(press=p_press,room=p_room,pier=p_pier,liner=p_liner,atl=p_atl,england=p_england,verne=p_verne,sing=p_sing,hk=p_hk,ofc=p_ofc,eng=p_eng,storm=p_storm,wetdeck=p_wetdeck,snow=p_snow,mesa=p_mesa,stat=p_stat,rayp=lambda:p_ray((246,120,140),(252,154,168)),rayg=lambda:p_ray((70,180,150),(104,204,170)),rayo=lambda:p_ray((250,160,70),(255,190,100)))
cut.BED.update(press=('fire',.03),room=(None,0),pier=('sea',.045),liner=('sea',.05),atl=('sea',.055),england=('rain',.05),verne=('fire',.04),sing=('jungle',.05),hk=('sea',.045),ofc=(None,0),eng=('engine',.07),storm=('wind',.09),wetdeck=('wind',.08),snow=('wind',.07),mesa=('wind',.04),stat=(None,0),rayp=(None,0),rayg=(None,0),rayo=(None,0),rayr=(None,0),rayy=(None,0),street=('jungle',.02))
if __name__=='__main__':
    names=['press','room','pier','liner','atl','england','verne','sing','hk','ofc','eng','storm','wetdeck','snow','mesa','stat']
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in names: A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4 if W>H else 270,H//4 if W>H else 480),interpolation=cv2.INTER_AREA))
        n=4 if W>H else 6
        while len(T)%n: T.append(T[0]*0)
        cv2.imwrite(f'/tmp/bpl_{W}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),cv2.COLOR_RGB2BGR))
    G.W,G.H=2400,1900; A,s,c=surf(2400,1900); G.c=c; c.clear(skia.Color(150,206,196)); t=1.3
    for i,k in enumerate(('may','fogg','butler','mag','rev','rev2','shady','nellie','liz','boss','verne','clerk','salt','salt2','chief','joe','may','tex','newsie','seam','fogg','butler','mag','rev','rev2')): man(k,170+(i%9)*260,600+(i//9)*620,.56,t,yaw=(.4,-.4,0)[i%3],mth=('smile','grin','big')[i%3])
    mk(1330,1200,1.3,t,(.4,0),'grin','wave'); bag(1660,1210,.9,0,0); bag(2020,1210,.9,0,1,1,t); jar(1850,1210,.9,0,'mad'); steamer(600,1500,.75,t); train(1700,1560,.72,t); book(180,1720,.5,-6); balloon(420,1850,.6); cannon(700,1850,.7,t,.4); lantern(950,1700,1.); junk(1200,1850,.7); pine(1450,1860,1.); cv2.imwrite('/tmp/bprops.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
