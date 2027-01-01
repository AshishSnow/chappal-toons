"""everything drawn new for the Captain of Koepenick (1906): people, the suspicious dachshund, the question counter, uniforms, train, carriage, Berlin places"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
def _load(n): s=importlib.util.spec_from_file_location(n+'props',f'/home/claude/ink/{n}/props.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
CB=_load('norton'); TN=_load('town'); MT,BR,PG,NP,BP,MP=TN.MT,TN.BR,TN.PG,TN.NP,TN.BP,TN.MP
glasses,d_coat,star,paper,window,floor,rub,both,confetti,tree,lash,gown,h_slk,p_spt,walrus,grass=MT.glasses,MT.d_coat,MT.star,MT.paper,MT.window,MT.floor,MT.rub,MT.both,MT.confetti,PG.tree,MT.lash,MT.gown,TN.h_slk,TN.p_spt,BR.walrus,PG.grass
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PAP=(250,240,212); GOLD=(255,204,70); BLU=(54,74,136); CR=(214,56,60); BRI=(196,92,70); SIL=(206,214,226); WOOD=(176,112,70)
# ------------------------------------------------------------ hair, hats
def h_thin(rx,ry,cy,hy,fx,yaw,hc,t): MP.h_bald(rx,ry,cy,hy,fx,yaw,hc,t); [line([(-rx*.5+i*40,cy-ry*(.86+.03*i)),(-rx*.1+i*36,cy-ry*(1.06-.02*i)),(rx*.42+i*12,cy-ry*(.98-.06*i))],6,hc) for i in range(3)]
def h_cptn(rx,ry,cy,hy,fx,yaw,hc,t,col=BLU):
    """the officer's peaked cap: blue, red band, black visor"""
    [shp(sm([(q*rx*1.0,cy-44),(q*rx*1.03,cy+20),(q*rx*.86,cy+6),(q*rx*.80,cy-52)]),hc,6,.1) for q in(-1,1)]; shp(sm([(-rx*1.02,hy-14),(-rx*1.28,hy-70),(-rx*.74,hy-118),(0,hy-128),(rx*.74,hy-118),(rx*1.28,hy-70),(rx*1.02,hy-14)]),col,7.5,.16); line([(-rx*1.2,hy-78),(-rx*.7,hy-106),(0,hy-116),(rx*.7,hy-106),(rx*1.2,hy-78)],6,CR)
    shp(sm([(-rx*1.02,hy+14),(-rx*1.03,hy-32),(0,hy-20),(rx*1.03,hy-32),(rx*1.02,hy+14),(0,hy+26)]),CR,7,.1); shp(ell(fx*.8,hy-4,17,17),WH,5,0); G.c.drawCircle(fx*.8,hy-4,8,P(IN)); shp(ell(fx*.7,hy-76,15,15),GOLD,5,.1); shp(sm([(fx*.8-rx*.76,hy+14),(fx*.8,hy+24),(fx*.8+rx*.76,hy+14),(fx*.95+rx*.62,hy+48),(fx,hy+60),(fx*.95-rx*.62,hy+48)]),(34,34,48),7,.1); line([(fx-rx*.44,hy+38),(fx-rx*.1,hy+46)],5,(120,124,150))
def h_helm(col=(52,50,70),sp=1.):
    """spiked helmet, a little lower than the general's"""
    def f(rx,ry,cy,hy,fx,yaw,hc,t):
        [shp(sm([(q*rx*1.0,cy-44),(q*rx*.99,cy+18),(q*rx*.84,cy+6),(q*rx*.80,cy-52)]),hc,6,.1) for q in(-1,1)]; shp(poly((-14,hy-112),(0,hy-112-92*sp),(14,hy-112)),GOLD,6,.14); shp(ell(0,hy-112,38,15),GOLD,6,.1); shp(sm([(-rx*.97,hy+12),(-rx*.95,hy-56),(-rx*.52,hy-110),(rx*.52,hy-110),(rx*.95,hy-56),(rx*.97,hy+12),(0,hy+20)]),col,7.5,.14,True); star(fx*.6,hy-44,40,GOLD); shp(sm([(fx-rx*.80,hy+8),(fx,hy+18),(fx+rx*.80,hy+8),(fx+rx*.62,hy+42),(fx,hy+52),(fx-rx*.62,hy+42)]),(36,34,50),6.5,.1); line([(-rx*.96,cy-20),(-rx*.78,cy+ry*.62),(fx*.4,cy+ry*1.02),(rx*.78,cy+ry*.62),(rx*.96,cy-20)],8,(60,50,56))
    return f
def h_neat(rx,ry,cy,hy,fx,yaw,hc,t): h_slk(rx,ry,cy,hy,fx,yaw,hc,t); line([(fx*.5-10,cy-ry*1.20),(fx*.5-4,cy-ry*.72)],6,dk(hc,1.5))
def h_bunb(rx,ry,cy,hy,fx,yaw,hc,t): shp(ell(0,cy-ry*1.16,58,50),hc,7.5,.14); h_slk(rx,ry,cy,hy,fx,yaw,hc,t)
def h_shag(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.06,cy),(-rx*1.14,cy-ry*.5),(-rx*.9,cy-ry*1.02),(-rx*.5,cy-ry*.96),(-rx*.3,cy-ry*1.26),(rx*.1,cy-ry*1.02),(rx*.5,cy-ry*1.22),(rx*.72,cy-ry*.94),(rx*1.12,cy-ry*.6),(rx*1.05,cy),(rx*.86,cy-ry*.44),(rx*.3,cy-ry*.66),(-rx*.2,cy-ry*.5),(-rx*.84,cy-ry*.4)]),hc,7.5,.12)
def tach(col,up=0.,w=1.): 
    """big moustache. up = tips go up (the Kaiser), else they droop"""
    def f(fx,ey,ex0,rx,ry,yaw,t): x,y=fx*1.2,ey+70; k=-64*up+34*(1-up); shp(sm([(x,y-12),(x+44*w,y-16),(x+84*w,y+4),(x+(112 if up else 96)*w,y+k),(x+70*w,y+(6 if up else 44)+10),(x+34*w,y+30),(x,y+22),(x-34*w,y+30),(x-70*w,y+(6 if up else 44)+10),(x-(112 if up else 96)*w,y+k),(x-84*w,y+4),(x-44*w,y-16)]),col,6.5,.14); [line([(x+a*w,y+2),(x+a*w*1.35,y+22)],4,dk(col,.74)) for a in(-46,-20,20,46)]
    return f
def pince(fx,ey,ex0,rx,ry,yaw,t): [G.c.drawPath(ell(fx*1.02+q*ex0*(1-.3*max(0,q*yaw)),ey+2,46,46),LN(6,(150,110,60))) for q in(-1,1)]; line([(fx*1.02-20,ey-4),(fx*1.02,ey-14),(fx*1.02+20,ey-4)],6,(150,110,60))
def wrink(fx,ey,ex0,rx,ry,yaw,t): [line([(fx+q*(ex0+20),ey+34),(fx+q*(ex0-2),ey+44)],5,(196,138,110)) for q in(-1,1)]; [line([(fx+q*rx*.72,ey+70),(fx+q*rx*.60,ey+108)],5,(196,138,110)) for q in(-1,1)]
# ------------------------------------------------------------ clothes
def d_capt(mx,sy,tw,hy,wd,yaw,t,col=(92,112,164)):
    """the officer's long coat: red collar, two rows of gold buttons, flat shoulder boards, belt"""
    shp(sm([(mx-tw*.84,sy+40),(mx-tw*.98,sy+170),(mx-tw*.94,hy+0),(mx-tw*1.16,hy+170),(mx,hy+182),(mx+tw*1.16,hy+170),(mx+tw*.94,hy+0),(mx+tw*.98,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),col,7.5,.12); line([(mx,sy+40),(mx+3,hy+174)],5); [shp(ell(mx+q*(40-i*3),sy+76+i*50,11,11),GOLD,5,.1) for q in(-1,1) for i in range(4)]; shp(rr(mx-tw*.95,hy-30,tw*1.9,28,6),(52,44,54),6,.1); shp(rr(mx-20,hy-36,40,40,5),GOLD,5.5,.1)
    [shp(sm([(mx+q*6,sy-14),(mx+q*56,sy-18),(mx+q*64,sy+16),(mx+q*8,sy+42)]),CR,6,.1) for q in(-1,1)]; [shp(rr(mx+q*(tw*.66)-36,sy+6,72,24,8),GOLD,6,.1) for q in(-1,1)]; [G.c.drawCircle(mx+q*(tw*.66),sy+18,5,P(IN)) for q in(-1,1)]
def patch(mx,sy,tw,hy,wd,yaw,t): shp(rr(mx-tw*.72,hy+54,50,44,3),(126,138,160),5,0); [line([(mx-tw*.72+a,hy+46),(mx-tw*.72+a,hy+60)],4,(60,60,80)) for a in(8,24,40)]
def d_sold(col=BLU):
    def f(mx,sy,tw,hy,wd,yaw,t):
        shp(sm([(mx-tw*.86,sy+40),(mx-tw*.98,sy+170),(mx-tw*.94,hy+0),(mx-tw*1.02,hy+60),(mx,hy+68),(mx+tw*1.02,hy+60),(mx+tw*.94,hy+0),(mx+tw*.98,sy+170),(mx+tw*.86,sy+40),(mx,sy+6)]),col,7,.1); line([(mx,sy+36),(mx+2,hy+62)],5); [shp(ell(mx,sy+66+i*46,9,9),GOLD,4.5,.1) for i in range(4)]; shp(rr(mx-tw*.95,hy-30,tw*1.9,26,5),WH,6,.1); shp(rr(mx-18,hy-34,36,34,4),GOLD,5,.1); [shp(rr(mx+q*tw*.56-26,hy-34,52,44,5),(44,40,54),6,.1) for q in(-1,1)]
        shp(sm([(mx-52,sy-14),(mx+52,sy-14),(mx+44,sy+20),(mx,sy+28),(mx-44,sy+20)]),CR,6,.1); [shp(rr(mx+q*tw*.66-30,sy+8,60,20,7),WH,5.5,.1) for q in(-1,1)]
    return f
def d_shab(mx,sy,tw,hy,wd,yaw,t): d_coat((140,104,80),(120,110,104),(170,150,120))(mx,sy,tw,hy,wd,yaw,t); shp(rr(mx+tw*.40,sy+150,50,46,3),(168,140,96),5,0); [line([(mx+tw*.40+a,sy+142),(mx+tw*.40+a,sy+158)],4) for a in(8,24,40)]
def d_strip(mx,sy,tw,hy,wd,yaw,t): [line([(mx-tw*.94,sy+70+i*56),(mx,sy+84+i*56),(mx+tw*.94,sy+70+i*56)],20,(90,100,130)) for i in range(4)]
def d_towel(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*1.0,hy-70),(mx+tw*1.0,hy-70),(mx+tw*1.1,hy+150),(mx,hy+164),(mx-tw*1.1,hy+150)]),(250,250,255),7.5,.1); [line([(mx-tw*1.0,hy+a),(mx,hy+a+8),(mx+tw*1.0,hy+a)],8,(110,170,220)) for a in(100,122)]
def d_apr(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.5,sy+70),(mx+tw*.5,sy+70),(mx+tw*.9,hy+40),(mx-tw*.9,hy+40)]),(250,246,232),6.5,.08); [line([(mx+q*tw*.5,sy+76),(mx+q*tw*.56,sy+14)],16,(250,246,232)) for q in(-1,1)]
BZ=(178,122,64); BZD=(140,94,54)
SU=dict(hair=(150,100,60),wide=1.0,top=BLU,leg=(54,54,76),shoe=(40,36,44),dress=d_sold(),hat=h_helm())
CAST=cast.CAST; CAST.update(
 voi=dict(sk=(238,190,156),top=(140,104,80),leg=(98,92,96),hair=(206,200,192),hat=h_thin,nose='long',face=(.90,1.12),wide=.92,dress=d_shab,facefn=both(wrink,tach((206,200,192))),shoe=(96,70,54)),
 hpt=dict(sk=(238,190,156),top=(92,112,164),leg=(54,54,76),hair=(206,200,192),hat=h_cptn,nose='long',face=(.90,1.12),wide=.98,dress=d_capt,facefn=both(wrink,tach((206,200,192))),shoe=(36,34,44)),
 half=dict(sk=(238,190,156),top=(92,112,164),leg=(98,92,96),hair=(206,200,192),hat=h_thin,nose='long',face=(.90,1.12),wide=.98,dress=d_capt,facefn=both(wrink,tach((206,200,192))),shoe=(96,70,54)),
 dandy=dict(sk=(238,190,156),top=(96,70,130),leg=(70,58,96),hair=(206,200,192),hat=lambda *a:MP.h_top(*a) if hasattr(MP,'h_top') else h_thin(*a),nose='long',face=(.90,1.12),wide=.94,dress=d_coat((96,70,130),(246,196,90),(240,90,100)),facefn=both(wrink,tach((206,200,192))),shoe=(40,34,44)),
 con=dict(sk=(238,190,156),top=(206,206,210),leg=(150,154,170),hair=(206,200,192),hat=h_thin,nose='long',face=(.90,1.12),wide=.92,dress=d_strip,facefn=both(wrink,tach((206,200,192)))),
 brz=dict(sk=BZ,top=BZD,leg=BZD,hair=BZD,hat=lambda *a:h_brz(*a),nose='long',face=(.90,1.12),wide=.98,dress=lambda *a:d_brz(*a),facefn=tach(BZD),shoe=(110,74,46)),
 may=dict(sk=(250,204,170),top=(50,120,100),leg=(84,84,104),hair=(112,66,44),hat=h_neat,nose='round',face=(1.10,.96),wide=1.12,dress=d_coat((50,120,100),(250,226,160),(250,250,250)),facefn=both(pince,tach((112,66,44),0,.66)),shoe=(50,40,44)),
 tre=dict(sk=(240,196,160),top=(250,246,234),leg=(110,96,90),hair=(150,146,150),hat=h_thin,nose='big',face=(.96,1.06),wide=.86,dress=TN.d_vest((166,92,70)),facefn=glasses,shoe=(70,54,50)),
 pol=dict(sk=(244,182,150),top=(44,104,120),leg=(50,54,80),hair=(170,110,60),hat=h_helm((44,60,84)),nose='round',face=(1.18,.98),wide=1.36,dress=d_sold((44,104,120)),facefn=tach((170,110,60),0,1.1),shoe=(40,36,44)),
 polb=dict(sk=(244,182,150),top=(244,182,150),leg=(244,182,150),hair=(170,110,60),hat=h_helm((44,60,84)),nose='round',face=(1.18,.98),wide=1.36,dress=d_towel,facefn=tach((170,110,60),0,1.1),shoe=(244,182,150)),
 g1=dict(SU,sk=(252,208,176),nose='button',face=(1.0,1.02),hair=(226,166,80)),
 g2=dict(SU,sk=(240,186,146),nose='big',face=(.90,1.14),wide=.86,hair=(80,54,46)),
 g3=dict(SU,sk=(246,190,156),nose='round',face=(1.16,.94),wide=1.24,hair=(196,96,50)),
 g4=dict(SU,sk=(232,176,138),nose='long',face=(.98,1.04),wide=1.04,hair=(60,44,44),facefn=tach((60,44,44),0,.6)),
 frau=dict(sk=(250,208,178),top=(190,80,110),leg=(190,80,110),hair=(130,80,50),hat=h_bunb,nose='button',face=(1.04,.98),wide=.98,dress=both(gown((190,80,110),(255,236,220)),d_apr),facefn=lash),
 tail_=dict(sk=(244,196,160),top=(250,246,236),leg=(70,70,90),hair=(50,40,46),hat=h_neat,nose='button',face=(.96,1.04),wide=.86,dress=TN.d_vest((70,80,120)),facefn=tach((50,40,46),1,.6),shoe=(40,36,44)),
 cel=dict(sk=(222,166,130),top=(206,206,210),leg=(150,154,170),hair=(86,62,50),hat=h_shag,beard='stubble',nose='big',face=(1.10,1.0),wide=1.14,dress=d_strip),
 det1=dict(sk=(244,190,156),top=(120,90,76),leg=(80,74,90),hair=(90,60,46),hat=lambda *a:NP.h_bowler(*a) if hasattr(NP,'h_bowler') else MP.h_bowler(*a),nose='big',face=(1.10,1.0),wide=1.16,dress=d_coat((120,90,76),(200,170,110),(70,110,150)),facefn=walrus((90,60,46))),
 det2=dict(sk=(250,206,172),top=(90,110,120),leg=(70,74,96),hair=(60,46,50),hat=lambda *a:NP.h_bowler(*a) if hasattr(NP,'h_bowler') else MP.h_bowler(*a),nose='long',face=(.88,1.10),wide=.88,dress=d_coat((90,110,120),(210,200,170),(190,70,70))),
 kai=dict(sk=(250,200,170),top=(250,250,252),leg=(240,240,246),hair=(120,82,56),hat=h_helm((52,50,70),1.1),nose='round',face=(1.02,1.04),wide=1.12,dress=PG.d_mil((250,250,252),GOLD,False,True,(240,150,70)),facefn=tach((120,82,56),1,.95),shoe=(36,34,44)),
 lad=dict(sk=(248,206,176),top=(240,150,70),leg=(240,150,70),hair=(90,56,46),hat=h_bunb,nose='button',face=(.96,1.0),wide=.84,dress=gown((240,150,70),(255,240,214)),facefn=lash),
 gent=dict(sk=(206,150,112),top=(70,130,120),leg=(80,84,104),hair=(50,38,42),hat=h_neat,nose='round',face=(1.0,1.02),wide=1.0,dress=d_coat((70,130,120),(240,214,150),(220,80,80)),shoe=(60,46,46)),
)
def h_brz(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.02,hy-14),(-rx*1.28,hy-70),(-rx*.74,hy-118),(0,hy-128),(rx*.74,hy-118),(rx*1.28,hy-70),(rx*1.02,hy-14)]),BZ,7.5,.16,True); shp(sm([(-rx*1.02,hy+14),(-rx*1.03,hy-32),(0,hy-20),(rx*1.03,hy-32),(rx*1.02,hy+14),(0,hy+26)]),BZD,7,.1); shp(sm([(fx*.8-rx*.76,hy+14),(fx*.8,hy+24),(fx*.8+rx*.76,hy+14),(fx*.95+rx*.62,hy+48),(fx,hy+60),(fx*.95-rx*.62,hy+48)]),(110,74,46),7,.1)
def d_brz(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.84,sy+40),(mx-tw*.98,sy+170),(mx-tw*.94,hy+0),(mx-tw*1.16,hy+170),(mx,hy+182),(mx+tw*1.16,hy+170),(mx+tw*.94,hy+0),(mx+tw*.98,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),BZ,7.5,.14,True); line([(mx,sy+40),(mx+3,hy+174)],5); [shp(ell(mx+q*(40-i*3),sy+76+i*50,11,11),(224,170,100),5,.1) for q in(-1,1) for i in range(4)]; shp(rr(mx-tw*.95,hy-30,tw*1.9,28,6),BZD,6,.1)
def man(kind,x,y,s,t,**k): cast.man(kind,x,y,s,t,**k)
# ------------------------------------------------------------ the dachshund: the only one who suspects anything
def dax(x,y,s,t,look=(0,0),eyes=1.,mth='flat',brow=0.,up=0.,walk=None,flip=False,nod=0.,tilt=0.,wag=.3,hat=False,seed=0,sniff=0.,blink=None,sit=False,tag=True):
    """y = feet, faces right, face turned to us; about 560 long and 330 tall. sit = body upright"""
    c=G.c; B=(150,82,50); T_=(232,160,92); ph=t*2.3+seed; br=3*math.sin(ph); c.save(); c.translate(x,y); c.scale(s*(-1 if flip else 1),s); sun0=G.sun; G.sun=sun0*(-1 if flip else 1)
    def leg(lx,o,far):
        p=2*math.pi*((walk or 0)+o); fx=0 if walk is None else 30*math.cos(p); fy=0 if walk is None else -18*max(0,-math.sin(p)); q=dk(B,.78) if far else B; tube([(lx,-86),(lx+fx,-16+fy)],44,q,7); shp(sm([(lx+fx-26,0+fy),(lx+fx-24,-24+fy),(lx+fx+8,-32+fy),(lx+fx+38,-16+fy),(lx+fx+36,0+fy)]),T_,6,.1)
    w=26*math.sin(t*12)*wag
    if sit:
        tube([(-96,-26),(-170,-30),(-214+w*.4,-70+w)],20,B,6); shp(sm([(-120,-4),(-128,-70),(-70,-180),(-20,-300),(60,-310),(96,-220),(92,-80),(70,-4)]),B,8,.14,True); shp(sm([(20,-60),(10,-170),(36,-260),(84,-230),(86,-90),(64,-40)]),T_,0,.06); [tube([(a,-130),(a+6,-16)],40,B,7) for a in(28,74)]; [shp(sm([(a-20,0),(a-18,-24),(a+10,-32),(a+40,-16),(a+38,0)]),T_,6,.1) for a in(28,74)]; shp(sm([(-130,0),(-124,-46),(-60,-62),(-10,-30),(6,0)]),B,7.5,.1); hx,hy=44,-330
    else:
        tube([(-246,-150),(-290,-190),(-306+w,-256)],20,B,6); leg(-196,.5,True); leg(150,0.,True); shp(sm([(-258,-110),(-250,-176-br),(-120,-196-br),(60,-194-br),(190,-210),(214,-130),(160,-70),(0,-64),(-180,-58)]),B,8.5,.14,True); leg(-228,0.,False); leg(114,.5,False); hx,hy=226,-236+sniff*120
        shp(sm([(150,-200),(hx-50,hy-10),(hx+30,hy+40),(200,-120)]),B,7,.08)
    tag and shp(sm([(hx-62,hy+44),(hx+4,hy+66),(hx+60,hy+40),(hx+62,hy+66),(hx+4,hy+92),(hx-60,hy+70)]),CR,6.5,.1); tag and shp(ell(hx+4,hy+98,17,17),GOLD,5,.1)
    with at(hx,hy,1,tilt+1.4*math.sin(ph*.7)+sniff*16):
        shp(sm([(-84,-30),(-70,-94),(0,-118),(70,-94),(84,-30),(64,34),(0,56),(-64,34)]),B,8,.14,True)
        for q in(-1,1): shp(sm([(q*58,-92),(q*112,-76),(q*(134+4*math.sin(ph)),10),(q*112,62),(q*80,40),(q*74,-30)]),dk(B,.76),7.5,.12)
        ny=nod*16; shp(sm([(-50,0+ny),(-44,-28+ny),(0,-40+ny),(44,-28+ny),(50,0+ny),(40,44+ny),(0,60+ny),(-40,44+ny)]),T_,7,.1,True); shp(sm([(-24,-28+ny),(0,-40+ny),(24,-28+ny),(16,-4+ny),(0,4+ny),(-16,-4+ny)]),(44,32,40),6,0); c.drawCircle(-7,-26+ny,5,P(WH)); line([(0,6+ny),(0,18+ny)],6)
        if mth=='o': shp(ell(0,36+ny,16,18),(128,34,46),6,0)
        elif mth=='bark': shp(sm([(-28,16+ny),(28,16+ny),(22,52+ny),(0,62+ny),(-22,52+ny)]),(128,34,46),6,0); shp(sm([(-12,40+ny),(12,40+ny),(8,56+ny),(-8,56+ny)]),(240,120,120),0,0)
        elif mth=='smile': line([(-32,16+ny),(-16,34+ny),(0,20+ny),(16,34+ny),(32,16+ny)],6)
        else: line([(-26,30+ny),(0,20+ny),(26,30+ny)],6)
        bl=(ph*.35+seed*.3)%1.9<.08 if blink is None else blink
        for q in(-1,1):
            ex,ey=q*36,-60+ny*.6
            if bl or eyes<.12: line([(ex-22,ey),(ex,ey+8),(ex+22,ey)],8)
            else:
                p=ell(ex,ey,26,30*min(1.3,max(.5,eyes))); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); px,py=ex+look[0]*11,ey+look[1]*13; c.drawCircle(px,py,14,P((40,26,34))); c.drawCircle(px-4,py-5,4.6,P(WH)); eyes<.75 and c.drawRect(R(ex-40,ey-50,80,50-30*eyes*.3),P(dk(B,.84))); c.restore(); ink(p,6.5)
            shp(ell(ex,ey-44-up*12,15,8),T_,0,0); line([(ex-20,ey-40-up*12+brow*q*10),(ex+20,ey-40-up*12-brow*q*10)],9,(96,50,36))
        if hat: 
            with at(0,-100,.44): shp(poly((-16,-112),(0,-220),(16,-112)),GOLD,10,.14); shp(sm([(-150,14),(-146,-60),(-80,-116),(80,-116),(146,-60),(150,14),(0,28)]),(52,50,70),12,.14,True); star(0,-46,44,GOLD,8)
    c.restore(); G.sun=sun0
# ------------------------------------------------------------ the running gag: a brass counter
def qcount(x,y,k,n='0',u=1.,prev=None,t=0):
    """QUESTIONS ASKED. y = bottom. u 0..1 = the card flips from prev to n"""
    with at(x,y,k):
        shp(rr(-250,-44,500,44,8),(120,74,52),8.5,.08); shp(sm([(-220,-44),(-226,-330),(-150,-410),(150,-410),(226,-330),(220,-44)]),(226,160,64),9.5,.10,True); shp(rr(-190,-346,380,66,10),(64,46,60),7,0); text('QUESTIONS ASKED',0,-298,44,(255,236,180),'head',mw=350)
        shp(rr(-112,-262,224,196,12),(44,36,52),8,0); q=str(n) if u>.5 else str(prev if prev is not None else n); h=abs(2*u-1)**.8 if prev is not None else 1
        with at(0,-164,1): G.c.scale(1,max(.04,h)); shp(rr(-96,-84,192,168,8),(255,250,236),6,0); text(q,0,58,168,CR if q=='0' else (60,160,80),'head')
        line([(-112,-164),(112,-164)],6); [shp(ell(e*172,-164,16,16),GOLD,5.5,.1) for e in(-1,1)]; shp(sm([(-44,-410),(-40,-446),(0,-466),(40,-446),(44,-410)]),GOLD,7,.14,True); shp(ell(0,-472,10,10),(226,160,64),5,0)
# ------------------------------------------------------------ props
def rifle(x,y,k,r=0,bay=True):
    """y = butt, points up"""
    with at(x,y,k,r): tube([(0,0),(0,-330)],22,(150,92,58),6.5); shp(sm([(-16,10),(-26,-90),(-10,-150),(12,-150),(20,10)]),(150,92,58),6.5,.1); tube([(4,-170),(4,-520)],11,(110,116,136),5); bay and shp(poly((-4,-516),(4,-690),(14,-516)),SIL,5.5,.1)
def hang(x,y,k,t=0,cap=False,sw=1.):
    """THE coat on a hanger"""
    with at(x,y,k,3*math.sin(t*2)*sw): 
        G.c.drawPath(sm([(0,-40),(16,-56),(10,-78),(-10,-74)],False),LN(9,(90,90,110))); line([(0,-40),(-120,0)],12,WOOD); line([(0,-40),(120,0)],12,WOOD); G.c.save(); G.c.translate(0,20); tube([(-118,10),(-168,130),(-172,290)],58,(92,112,164),7); tube([(118,10),(168,130),(172,290)],58,(92,112,164),7); G.c.translate(0,-0); d_capt(0,0,128,290,1,0,t); patch(0,0,128,290,1,0,t); G.c.restore()
        cap and capp(0,-96,.9)
def capp(x,y,k,r=0):
    with at(x,y,k,r): h_cptn(150,158,0,0,0,0,(0,0,0),0) if False else (shp(sm([(-150,-14),(-188,-70),(-110,-118),(0,-128),(110,-118),(188,-70),(150,-14)]),BLU,8,.16),shp(sm([(-150,14),(-152,-32),(0,-20),(152,-32),(150,14),(0,26)]),CR,7.5,.1),shp(ell(0,-4,17,17),WH,5,0),shp(ell(0,-76,15,15),GOLD,5,.1),shp(sm([(-112,14),(0,24),(112,14),(92,48),(0,60),(-92,48)]),(34,34,48),7.5,.1))
def tix(x,y,k,r=0,n=11):
    for i in range(n):
        with at(x+(i-(n-1)/2)*30*k,y+abs(i-(n-1)/2)*5*k,k,r+(i-(n-1)/2)*7): shp(rr(-34,-120,68,120,6),((255,226,150),(250,200,170))[i%2],6,.05); G.c.drawCircle(0,-96,8,P(IN)); [line([(-20,-70+j*16),(20,-70+j*16)],4,(150,110,90)) for j in range(3)]
def wurst(x,y,k,r=0,bite=0):
    with at(x,y,k,r): tube([(-120,10),(-50,26),(50,26),(120,6)],56,(206,100,66),8); [line([(a-10,8),(a+8,40)],6,(150,60,44)) for a in(-70,-20,30,76)]
def plate_(x,y,k): 
    with at(x,y,k): shp(ell(0,0,190,46),WH,8,.06); G.c.drawPath(ell(0,-4,140,30),LN(4,(200,206,220))); wurst(0,-34,1.)
def beer(x,y,k,r=0,fill=1.):
    with at(x,y,k,r): shp(rr(-52,-150,104,150,10),(255,246,226),8,0); shp(rr(-42,-10-120*fill,84,118*fill+2,6),(246,178,54),0,.1); ink(rr(-52,-150,104,150,10),8); [line([(a,-120),(a,-16)],5,(255,226,140)) for a in(-20,10)]; line([(52,-120),(98,-112),(96,-44),(52,-34)],13,IN); line([(52,-120),(98,-112),(96,-44),(52,-34)],5,(255,246,226)); fill>.5 and shp(sm([(-62,-138),(-50,-178),(-10,-190),(36,-182),(64,-146),(44,-124),(0,-132),(-40,-122)]),(255,254,246),7,.08)
def safe(x,y,k,op=0.,money=True):
    with at(x,y,k):
        shp(rr(-230,-470,460,470,14),(84,104,120),10,.08); shp(rr(-190,-430,380,390,8),(40,44,62) if op else (110,132,148),8,0)
        if op:
            [line([(-186,-430+i*130),(186,-430+i*130)],8,(110,132,148)) for i in(1,2)]; money and [coinst(a,b,.62,n) for a,b,n in((-110,-300,2),(70,-170,3))]; G.c.drawCircle(120,-310,0,P(IN)); shp(poly((190,-430),(190+190*op,-460),(190+190*op,-10),(190,-40)),(110,132,148),9,.06); shp(ell(190+100*op,-236,34*op,46),(206,214,226),7,.1)
        else: shp(ell(0,-236,74,74),(206,214,226),8,.1); [line([(0,-236),(62*math.cos(a),-236+62*math.sin(a))],10) for a in(.3,2.4,4.5)]; shp(ell(0,-236,18,18),GOLD,6,.1); shp(rr(-150,-262,40,60,6),GOLD,6,.1)
        [shp(rr(a-40,-4,70,24,4),(60,70,86),7,0) for a in(-150,160)]
def coinst(x,y,k,n=5,col=GOLD):
    with at(x,y,k): [shp(ell(0,-i*20,54,19),col if i%2 else mix(col,(255,240,170),.4),6,.1) for i in range(n)]
def note(x,y,k,r=0,v='100',col=(150,176,210)):
    with at(x,y,k,r): shp(rr(-130,-70,260,140,6),col,7,.04); G.c.drawPath(rr(-112,-54,224,108,4),LN(4,dk(col,.66))); shp(ell(62,0,38,44),mix(col,WH,.6),4.5,0); text(v,-44,24,64,dk(col,.45),'head'); text('MARK',-44,46,20,dk(col,.45),'head')
def receipt(x,y,k,r=0,u=1.):
    """u = how much of the signature is written"""
    with at(x,y,k,r): shp(rr(-230,-310,460,620,6),(255,250,232),9,.03); text('RECEIPT',0,-214,84,IN,'head'); line([(-170,-184),(170,-184)],6); text('One city treasury',0,-116,42,(90,80,100),'serif'); [line([(-170,-70+i*44),(170-60*(i%2),-70+i*44)],5,(196,186,180)) for i in range(4)]; text('Signed,',-118,142,38,(90,80,100),'serif'); line([(-170,232),(170,232)],5); m=F('serif',62).measureText('The Warden'); G.c.save(); G.c.clipRect(R(-180,140,(m+30)*u+1,110)); text('The Warden',-160,218,62,(50,70,170),'serif','l'); G.c.restore()
def passp(x,y,k,r=0,no=False):
    with at(x,y,k,r): shp(rr(-170,-230,340,460,12),(70,110,90),9,.06); G.c.drawPath(rr(-146,-206,292,412,8),LN(5,GOLD)); text('PASS',0,-110,84,GOLD,'head'); star(0,10,70,GOLD); [line([(-90,130+i*34),(90,130+i*34)],6,GOLD) for i in range(2)]; no and [line([(-e*190,-250),(e*190,250)],34,CR) for e in(-1,1)]
def horse(x,y,k,t,sp=1.):
    """faces right"""
    B=(160,104,74); D=(70,48,48); a=t*9*sp
    with at(x,y-7*abs(math.sin(a))*k*(sp>0),k):
        for lx,o,f in((-110,1.6,1),(90,4.7,1),(-140,0,0),(66,3.1,0)): q=dk(B,.78) if f else B; fx=34*math.cos(a+o)*(sp>0); fy=-22*max(0,-math.sin(a+o))*(sp>0); tube([(lx,-170),(lx+fx*.3-6,-90),(lx+fx,-14+fy)],32,q,6.5); shp(rr(lx+fx-20,-22+fy,44,22,5),D,5.5,0)
        tube([(-176,-230),(-216,-190),(-210+10*math.sin(t*3),-110)],26,D,6); shp(sm([(-180,-200),(-170,-264),(-60,-270),(60,-264),(130,-290),(140,-190),(90,-140),(-60,-136),(-150,-146)]),B,8,.14,True); shp(sm([(60,-250),(130,-390),(190,-420),(210,-370),(160,-280),(140,-190)]),B,8,.1); shp(sm([(140,-400),(196,-446),(250,-420),(316,-330),(296,-296),(250,-306),(190,-350)]),B,8,.14); shp(poly((176,-430),(182,-474),(206,-438)),B,6,0); G.c.drawCircle(222,-388,9,P(IN)); G.c.drawCircle(298,-322,5,P(IN)); shp(sm([(170,-440),(130,-420),(76,-300),(60,-250),(100,-300),(150,-390)]),D,6,.1); line([(196,-430),(236,-312)],7,(90,54,46)); line([(236,-312),(40,-250),(-170,-236)],6,(90,54,46))
def coach(x,y,k,t,win=None,sp=1.,horse_=True):
    """closed Berlin cab, rolls right. win(x,y) draws who sits inside, clipped. about 900 long with the horse"""
    a=t*5*sp; b=4*math.sin(t*17)*(sp>0)
    with at(x,y,k):
        if horse_: line([(60,-130),(420,-170)],14); line([(60,-130),(420,-170)],6,WOOD); horse(470,0,.92,t,sp)
        shp(rr(-330,-430+b,390,300,26),(40,60,90),9,.10); shp(rr(-350,-456+b,430,40,14),(30,40,64),8,.1); w=rr(-280,-396+b,200,170,10); G.c.drawPath(w,P((255,232,170))); G.c.save(); G.c.clipPath(w,True); win and win(-180,-226+b); G.c.restore(); ink(w,8); shp(rr(-60,-396+b,90,170,10),(170,206,220),7,0); shp(rr(-300,-200+b,330,20,6),GOLD,5,0); shp(ell(50,-330+b,20,28),(255,226,120),6,.1)
        tube([(70,-290+b),(150,-280+b),(160,-180+b)],26,(70,50,60),7)
        for wx,r in((-250,92),(110,70)): shp(ell(wx,-r,r,r),(196,70,60),9,0); shp(ell(wx,-r,r-20,r-20),(226,214,190),6,0); [line([(wx,-r),(wx+(r-16)*math.cos(a*90/r+i*math.pi/4),-r+(r-16)*math.sin(a*90/r+i*math.pi/4))],8,(196,70,60)) for i in range(8)]; shp(ell(wx,-r,16,16),GOLD,6,0)
def trn(x,y,k,t,sp=1.,n=2,heads=True,steam=1.):
    """little steam train, goes right. x = front of the engine"""
    c=G.c; a=t*8*sp; j=4*math.sin(t*20)*(sp>0)
    with at(x,y,k):
        for i in range(7): u=(t*.7+i/7)%1; c.drawCircle(-90-460*u,-400-130*u+14*math.sin(i*3),(28+84*u),P((252,250,250),235*(1-u)*steam))
        for q in range(n):
            o=-420-q*640-600; shp(rr(o,-300+j,600,220,12),((70,130,110),(206,150,70))[q%2],9,.10); shp(rr(o-18,-334+j,636,44,18),(90,70,84),8.5,.1); line([(o+600,-110),(o+640,-110)],14)
            for i in range(4): 
                w=rr(o+34+i*140,-270+j,112,104,8); c.drawPath(w,P((255,236,180))); c.save(); c.clipPath(w,True)
                if heads: k_=('hpt','g1','g2','g3','g4')[0 if (q==0 and i==3) else 1+(i+q*2)%4]; man(k_,o+90+i*140,-166+j+190,.30,t+i,legs=False,yaw=.3,look=(.6,0),mth=('smirk' if k_=='hpt' else 'smile'))
                c.restore(); ink(w,7)
            [ (shp(ell(o+e,-44,44,44),(70,66,86),8,0),shp(ell(o+e,-44,18,18),SIL,5,0)) for e in(110,490)]
        shp(rr(-400,-330+j,180,250,10),(190,54,54),9,.1); shp(rr(-420,-366+j,220,40,12),(70,60,76),8.5,.1); shp(rr(-370,-300+j,110,90,8),(255,236,180),7,0); shp(rr(-230,-250+j,230,150,26),(48,58,78),9,.14,True); shp(sm([(-120,-246+j),(-130,-350+j),(-150,-380+j),(-70,-380+j),(-90,-350+j),(-100,-246+j)]),(70,60,76),8,.1); shp(ell(-10,-176+j,20,26),(255,232,130),6,.1); shp(rr(-420,-104+j,430,30,6),(190,54,54),7,.05); shp(poly((0,-80),(50,-10),(-30,-10)),(70,60,76),8,.1)
        for wx,r in((-340,56),(-220,56),(-90,44)): shp(ell(wx,-r,r,r),(190,54,54),8.5,0); [line([(wx,-r),(wx+(r-12)*math.cos(a+i*math.pi/3),-r+(r-12)*math.sin(a+i*math.pi/3))],7,(120,34,40)) for i in range(6)]; shp(ell(wx,-r,12,12),GOLD,5,0)
        line([(-340+30*math.cos(a),-56+30*math.sin(a)),(-90+30*math.cos(a),-50+30*math.sin(a))],13,(150,160,176))
def tub(x,y,k,t=0):
    """front of a bathtub: draw the bather first"""
    with at(x,y,k): [shp(ell(e*250,-14,34,26),GOLD,7,.1) for e in(-1,1)]; shp(sm([(-380,-250),(380,-250),(350,-120),(270,-30),(-270,-30),(-350,-120)]),(252,252,255),9,.10); shp(rr(-410,-282,820,46,22),(252,252,255),9,.08); [shp(ell(-330+i*74,-288-10*math.sin(i*2.1+t*2)-14*(i%2),48,40),(240,250,255),6.5,.1) for i in range(10)]; [G.c.drawPath(ell((-340,-290,300,350)[i],-340-90*((t*.5+i*.27)%1),16+6*(i%2),16+6*(i%2)),LN(5,(120,190,226))) for i in range(4)]
def duck(x,y,k): 
    with at(x,y,k): shp(sm([(-60,0),(-74,-44),(-30,-40),(10,-46),(60,-30),(50,0)]),YEL,7,.14); shp(ell(36,-70,34,32),YEL,7,.14); shp(sm([(62,-76),(96,-70),(64,-58)]),(246,130,50),5.5,0); G.c.drawCircle(44,-78,5.5,P(IN))
def table_(x,y,w,h,col=(206,146,94)): [tube([(x+e*w*.42,y),(x+e*w*.42,y+h)],30,dk(col,.8),8) for e in(-1,1)]; shp(rr(x-w/2,y-20,w,44,8),col,9,.08)
def desk(x,y,w,h,col=(150,84,58)): shp(rr(x-w/2,y,w,h,8),col,9,.06); [shp(rr(x+e*w*.30-w*.15,y+50,w*.30,h-74,6),mix(col,WH,.10),7,.06) for e in(-1,1)]; [G.c.drawCircle(x+e*w*.30,y+50+(h-74)*.4,9,P(GOLD)) for e in(-1,1)]; shp(rr(x-w/2-26,y-26,w+52,44,8),dk(col,1.15),9,.08)
def cupp(x,y,k,t=0): 
    with at(x,y,k): shp(ell(0,4,90,20),WH,7,.06); shp(sm([(-54,-84),(54,-84),(44,-14),(20,0),(-20,0),(-44,-14)]),WH,7.5,.12); line([(52,-70),(84,-62),(74,-28),(44,-26)],9); shp(ell(0,-84,54,13),(110,66,48),6,0); [line([(a+6*math.sin(t*4+b+a),-110-b) for b in(0,26,52,78)],6,WH) for a in(-18,16)]
def sbox(x,y,k):
    """black and white striped sentry box"""
    with at(x,y,k): shp(rr(-120,-560,240,560,6),(250,248,240),9,.06); G.c.save(); G.c.clipPath(rr(-120,-560,240,560,6),True); [shp(poly((-130,-560+i*130),(130,-690+i*130),(130,-625+i*130),(-130,-495+i*130)),(44,42,58),0,0) for i in range(6)]; G.c.restore(); ink(rr(-120,-560,240,560,6),9); shp(rr(-72,-450,144,450,40),(70,60,80),8,0); shp(poly((-150,-556),(0,-690),(150,-556)),(44,42,58),9,.1); shp(ell(0,-700,16,16),GOLD,6,.1)
def sign_(x,y,k,q,r=0,col=(70,110,90)): 
    with at(x,y,k,r): tube([(0,0),(0,-380)],20,WOOD,7); m=F('head',76).measureText(q); shp(rr(-m/2-36,-470,m+72,130,10),col,9,.06); text(q,0,-378,76,WH,'head')
def roped(x,y,k): 
    with at(x,y,k): [(shp(ell(e*170,0,44,14),GOLD,6,.1),tube([(e*170,0),(e*170,-170)],14,GOLD,6),shp(ell(e*170,-182,20,20),GOLD,6,.1)) for e in(-1,1)]; line([(-170,-164),(-80,-104),(0,-90),(80,-104),(170,-164)],30,IN); line([(-170,-164),(-80,-104),(0,-90),(80,-104),(170,-164)],18,CR)
def pcardv(x,y,k,r=0,sg=1.):
    """a postcard of himself, signed"""
    with at(x,y,k,r): shp(rr(-170,-250,340,500,6),(255,250,234),8,.03); G.c.save(); G.c.clipRect(R(-146,-226,292,370)); G.c.drawRect(R(-146,-226,292,370),P((246,190,110))); man('hpt',0,420,.62,1.3,legs=False,mth='smirk',yaw=.15,blink=False); G.c.restore(); ink(rr(-146,-226,292,370,3),6); m=F('serif',74).measureText('W. Voigt'); G.c.save(); G.c.clipRect(R(-m/2-8,150,(m+20)*sg+1,90)); text('W. Voigt',0,210,74,(50,70,170),'serif'); G.c.restore()
# ------------------------------------------------------------ places
SKYB=((120,196,234),(214,238,236)); HC=((240,206,150),(226,150,120),(170,200,196),(246,186,120),(196,176,214),(214,210,160))
def town_(x,y,w,h,col,seed=1,shop=None):
    """Berlin apartment house, 1906: stucco, tall windows, dark mansard roof"""
    r=rng(seed); shp(poly((x-8,y-h),(x+18,y-h-90),(x+w-18,y-h-90),(x+w+8,y-h)),(104,92,118),8,.08); n=max(2,int(w//110)); ww=w/n; [ (shp(rr(x+(i+.5)*ww-26,y-h-76,52,66,20),col,6,.05),shp(rr(x+(i+.5)*ww-15,y-h-60,30,44,6),(90,130,160),4.5,0)) for i in range(n)]; shp(rr(x,y-h,w,h,2),col,8.5,.05); shp(rr(x-10,y-h-8,w+20,24,4),mix(col,WH,.5),6.5,.05)
    fl=max(1,int((h-170)//150))
    for j in range(fl):
        yy=y-h+40+j*150; line([(x,yy+128),(x+w,yy+128)],5,dk(col,.8))
        for i in range(n): cx=x+(i+.5)*ww; shp(rr(cx-30,yy+8,60,96,(4,30)[j==0]),(110,150,176),6,0); line([(cx,yy+10),(cx,yy+104)],4,WH); line([(cx-28,yy+46),(cx+28,yy+46)],4,WH); shp(rr(cx-38,yy+104,76,14,3),mix(col,WH,.5),5,0); r.random()<.3 and [G.c.drawCircle(cx-24+a*12,yy+98,8,P(((236,80,90),(255,200,70))[a%2])) for a in range(5)]
    if shop: shp(rr(x+20,y-136,w-40,136,4),(64,58,80),7,0); shp(rr(x+34,y-120,w*.5,106,3),(255,232,170),5.5,0); shp(rr(x+w-96,y-120,54,120,4),(150,84,58),6,.05); [shp(poly((x+10+a*(w-20)/6,y-166),(x+10+(a+1)*(w-20)/6,y-166),(x+(a+1)*w/6,y-116),(x+a*w/6,y-116)),(shop,WH)[a%2],5.5,0) for a in range(6)]
    else: shp(rr(x+w*.5-34,y-122,68,122,30),(130,76,56),7,.05); [shp(rr(x+w*.5+e*(w*.30)-28,y-118,56,74,4),(110,150,176),6,0) for e in(-1,1)]
def bcobb(y,col=(206,190,186)): CB.cobble(y,col,(160,142,150))
def litf(x,y,k):
    """advertising column"""
    with at(x,y,k): shp(rr(-90,-430,180,430,10),(70,120,110),8.5,.10); [shp(rr(-78+a,b,w,h,3),q,5,0) for a,b,w,h,q in((0,-400,80,120,(255,226,150)),(88,-390,68,90,(240,130,110)),(0,-266,70,110,(160,206,226)),(78,-280,78,150,(255,250,234)),(8,-140,140,80,(246,190,110)))]; [line([(-60,-370+i*24),(-20,-370+i*24)],5,CR) for i in range(3)]; shp(sm([(-110,-426),(-90,-470),(0,-510),(90,-470),(110,-426)]),(50,90,84),8.5,.12); shp(ell(0,-514,14,14),GOLD,6,0)
def p_ber():
    grad(SKYB,0,G.H*.6); y=G.H*X(.68,.62); cloud(G.W*.2,X(110,290),X(1.,.9),seed=3); cloud(G.W*.8,X(90,380),X(.8,.8),seed=6); w=X(330,370); [town_(-50+i*w,y,w-6,X(450,680)+40*((i*2)%3),HC[i%6],i+2,(None,(60,120,180),None,(214,70,70))[i%4]) for i in range(X(7,4))]; bcobb(y); shp(rr(-30,y-4,G.W+60,X(26,30),2),(226,216,206),7,0); [BR.lampp(x*G.W,y+X(50,70),X(1.05,1.1)) for x in X((.06,.94),(.05,.95))]
def p_shp():
    """second-hand clothes shop"""
    y=G.H*X(.76,.70); grad([(150,96,110),(190,126,110)],0,y); [G.c.drawRect(R(a,0,X(26,24),y),P((140,88,104),120)) for a in np.arange(0,G.W,X(90,80))]; floor(y,(176,120,80)); r=rng(5); K=((226,160,70),(90,150,140),(206,90,90),(110,120,180),(170,190,110),(236,206,150),(150,100,150))
    for yy in X((300,),(560,900)):
        line([(-20,yy),(G.W+20,yy)],18); line([(-20,yy),(G.W+20,yy)],9,GOLD)
        for i in range(X(17,9)): x=(i+.5)*G.W/X(17,9)+r.uniform(-10,10); h=r.uniform(260,360)*X(1,.8); q=K[int(r.integers(7))]; line([(x,yy),(x,yy+22)],6); shp(sm([(x-20,yy+20),(x-58,yy+56),(x-64,yy+h*.7),(x-52,yy+h),(x+52,yy+h),(x+64,yy+h*.7),(x+58,yy+56),(x+20,yy+20)]),q,7,.12); line([(x,yy+30),(x,yy+h-10)],4,dk(q,.7))
    shp(rr(-20,X(120,330),G.W+40,24,4),WOOD,8,.06); [shp(sm([(x-60,X(120,330)),(x-44,X(70,270)),(x+44,X(70,270)),(x+60,X(120,330))]),K[i%7],7,.14) or shp(rr(x-84,X(108,318),168,16,8),dk(K[i%7],.9),6,0) for i,x in enumerate(np.arange(140,G.W,X(250,230)))]
def p_cel():
    grad([(104,112,140),(140,144,166)],0,G.H); y=G.H*.76; [line([(0,yy),(G.W,yy)],5,(88,94,122)) for yy in np.arange(0,y,X(80,90))]; [line([(x+(j%2)*80,yy),(x+(j%2)*80,yy+X(80,90))],5,(88,94,122)) for j,yy in enumerate(np.arange(0,y,X(80,90))) for x in np.arange(0,G.W,160)]; x,yy=X((1380,110),(620,330)); shp(rr(x,yy,240,220,6),(150,206,236),10,0); cloud(x+110,yy+150,.4); [tube([(x+36+i*56,yy),(x+36+i*56,yy+220)],15,(70,72,92),6) for i in range(4)]; c=G.c; c.drawPath(poly((x,yy+220),(x+240,yy+220),(x-X(300,200),y+X(200,300)),(x-X(700,560),y+X(200,300))),P((255,246,200),60)); floor(y,(112,110,132)); shp(rr(X(70,30),y-70,X(520,330),60,6),(150,100,70),8.5,.06); shp(rr(X(80,40),y-104,X(500,310),44,14),(180,190,200),7.5,.08); [line([(a,y-10),(a,y+70)],12) for a in(X(110,60),X(560,330))]
def p_rod():
    """country road, all the towns say no"""
    grad([(170,190,206),(236,220,196)],0,G.H*.6); y=G.H*X(.60,.56); cloud(G.W*.24,X(150,420),X(1.3,1.),(224,228,236),seed=3); cloud(G.W*.78,X(110,520),X(1.2,.9),(224,228,236),seed=8); shp(sm([(-40,y+40),(-40,y-50),(G.W*.3,y-110),(G.W*.6,y-40),(G.W*.85,y-90),(G.W+40,y-40),(G.W+40,y+40)]),(150,170,140),7,.05); grass(y,(160,180,110)); shp(poly((G.W*.46,y),(G.W*.54,y),(G.W*X(.84,1.1),G.H+20),(G.W*X(.16,-.1),G.H+20)),(222,196,156),7.5,0); [line([(G.W*.5+e*X(60,40)*(1+j*1.5),y+40+j*X(90,140)),(G.W*.5+e*X(66,46)*(1+j*1.5)+30,y+44+j*X(90,140))],5,(190,160,126)) for j in range(4) for e in(-1,1)]; x,w=X(1420,760),X(.9,.72); [town_(x+a*w,y+14,b*w,h*w,q,i+3) for i,(a,b,h,q) in enumerate(((0,170,190,HC[0]),(180,150,170,HC[1]),(340,170,200,HC[2])))]
def p_sta():
    """platform"""
    grad([(140,200,226),(226,236,220)],0,G.H*.7); y=G.H*X(.70,.64); cloud(G.W*.7,X(330,620),X(.9,.8),seed=4); [PG.tree(x*G.W,y-6,X(.8,.8),fir=False) for x in X((.1,.34,.66,.92),(.1,.5,.9))]; shp(rr(-30,y-X(40,50),G.W+60,X(40,50),0),(150,130,126),7,0); line([(-20,y-X(52,64)),(G.W+20,y-X(52,64))],10,(110,116,136)); G.c.drawRect(R(-20,y,G.W+40,G.H),P((216,204,190))); line([(-20,y),(G.W+20,y)],9); line([(-20,y+X(40,50)),(G.W+20,y+X(40,50))],16,WH); [line([(G.W/2+i*X(220,160),y+X(40,50)),(G.W/2+i*X(460,340),G.H+10)],4.5,(186,170,160)) for i in range(-6,7)]
    for x in X((.10,.50,.90),(.10,.90)): tube([(x*G.W,y+X(70,100)),(x*G.W,X(150,380))],26,(60,120,100),8); [line([(x*G.W,X(250,500)),(x*G.W+e*110,X(150,380))],14,(60,120,100)) for e in(-1,1)]
    shp(rr(-40,X(96,310),G.W+80,X(64,76),0),(60,120,100),9,.06); [shp(poly((a,X(160,386)),(a+60,X(160,386)),(a+30,X(196,426))),WH if i%2 else (250,206,90),5.5,0) for i,a in enumerate(np.arange(-20,G.W+30,60))]
def p_bie():
    """beer garden"""
    grad([(130,204,236),(230,240,210)],0,G.H*.6); y=G.H*X(.66,.60); town_(X(1240,560),y+6,X(560,480),X(430,620),(246,206,140),4,(60,120,180)); [PG.tree(x*G.W,y+10,X(1.5,1.5),fir=False) for x in X((.08,.30,.53),(.08,.40))]; grass(y,(190,186,126)); pts=[(x,X(120,360)+50*math.sin(x/170)) for x in range(-40,G.W+80,60)]; line(pts,6); [(shp(ell(a,b+24,16,20),((255,214,90),(240,110,90),(130,206,226))[i%3],5.5,.1)) for i,(a,b) in enumerate(pts)]
def brick(x,y,w,h,col=BRI,seed=1,lw=8.5):
    shp(rr(x,y-h,w,h,0),col,lw,.04); r=rng(seed); G.c.save(); G.c.clipRect(R(x,y-h,w,h)); [line([(a,b),(a+22,b)],3.5,dk(col,.82)) for a,b in zip(r.uniform(x,x+w,int(w*h/5200)),r.uniform(y-h,y,int(w*h/5200)))]; G.c.restore()
def gothw(x,y,w,h): p=sm([(x-w/2,y),(x-w/2,y-h*.6),(x,y-h),(x+w/2,y-h*.6),(x+w/2,y)]); shp(p,(255,232,170),7,0); line([(x,y),(x,y-h*.9)],5); line([(x-w/2,y-h*.45),(x+w/2,y-h*.45)],5)
def rath(x,y,k,clockh=(3,35)):
    """red brick city hall with stepped gables and a tower, about 1200 wide, 900 tall. y = ground"""
    with at(x,y,k):
        brick(-600,0,1200,430,BRI,2); shp(poly((-620,-430),(-560,-540),(560,-540),(620,-430)),(96,84,110),9,.08)
        for gx,w in((-420,300),(420,300)):
            brick(gx-w/2,0,w,470,(206,100,76),3); [brick(gx-w/2+i*36,-470-i*52+2,w-i*72,54,(206,100,76),4+i,8) for i in range(4)]; shp(ell(gx,-540,30,30),(255,232,170),7,0); [gothw(gx+e*70,-250,76,150) for e in(-1,1)]; [gothw(gx+e*70,-50,76,140) for e in(-1,1)]
        brick(-110,0,220,720,(214,106,80),6); [gothw(e*44,-470,54,130) for e in(-1,1)]; shp(ell(0,-636,54,54),(255,250,234),8,0); h,m=clockh; line([(0,-636),(36*math.sin(m*math.pi/30),-636-36*math.cos(m*math.pi/30))],6); line([(0,-636),(24*math.sin((h+m/60)*math.pi/6),-636-24*math.cos((h+m/60)*math.pi/6))],8); shp(poly((-130,-718),(-90,-800),(0,-960),(90,-800),(130,-718)),(70,140,126),9,.12); shp(ell(0,-966,13,13),GOLD,5.5,0); [shp(poly((e*100-18,-718),(e*100,-790),(e*100+18,-718)),(70,140,126),7,.1) for e in(-1,1)]
        [gothw(a,-240,64,140) for a in(-210,-165+0,210) if a!=-165]; [gothw(a,-50,64,130) for a in(-210,210)]; shp(sm([(-74,0),(-74,-150),(0,-226),(74,-150),(74,0)]),(110,64,50),9,.05); line([(0,0),(0,-210)],6); [G.c.drawCircle(e*16,-92,8,P(GOLD)) for e in(-1,1)]; [shp(rr(-110-i*22,-14*(2-i)+14,220+i*44,16,3),(226,216,206),6.5,0) for i in range(3)]
def p_rat():
    grad([(120,186,230),(250,232,200)],0,G.H*.64); y=G.H*X(.78,.64); cloud(G.W*.14,X(240,520),X(1.1,.9),seed=3); cloud(G.W*.88,X(200,620),X(1.,.8),seed=6); [town_(a,y,w,h,q,i+3) for i,(a,w,h,q) in enumerate(X(((-60,250,420,HC[0]),(1700,260,440,HC[2])),((-90,200,420,HC[0]),(960,220,440,HC[2]))))]; rath(G.W/2,y,X(.84,.80)); bcobb(y+4)
def p_cor():
    """corridor, three doors"""
    y=G.H*X(.76,.70); grad([(226,206,160),(240,222,180)],0,y); G.c.drawRect(R(-20,y*X(.56,.62),G.W+40,y),P((120,150,120))); line([(-20,y*X(.56,.62)),(G.W+20,y*X(.56,.62))],9,(90,110,90)); floor(y,(196,150,110))
    for i,x in enumerate(X((.17,.5,.83),(.25,.75))): w,h=X(250,300),X(540,720); cx=x*G.W; shp(rr(cx-w/2-22,y-h-22,w+44,h+24,6),(110,70,54),9,.05); shp(rr(cx-w/2,y-h,w,h,4),(166,104,70),8,.05); [shp(rr(cx-w/2+28,y-h+30+j*h*.48,w-56,h*.40,5),(182,120,82),6.5,.06) for j in(0,1)]; G.c.drawCircle(cx+w/2-26,y-h*.46,13,P(GOLD)); shp(rr(cx-70,y-h-74,140,40,4),PAP,6,0); [line([(cx-48+a*24,y-h-54),(cx-34+a*24,y-h-54)],6) for a in range(4)]
    G.c.drawRect(R(-20,y+X(70,110),G.W+40,X(130,190)),P((196,60,70))); [line([(-20,y+a),(G.W+20,y+a)],6,GOLD) for a in(X(84,126),X(186,284))]
def p_may():
    """the mayor's office"""
    y=G.H*X(.76,.70); grad([(70,120,130),(110,160,156)],0,y); G.c.drawRect(R(-20,y*.66,G.W+40,y),P((130,80,58))); [shp(rr(a,y*.70,X(170,150),y*.24,5),(146,92,66),6.5,.06) for a in np.arange(-30,G.W,X(196,174))]; line([(-20,y*.66),(G.W+20,y*.66)],12,(90,56,48)); floor(y,(176,112,76)); window(X(180,90),X(90,400),X(260,250),X(320,360),lambda x,yy,w,h:(G.c.drawRect(R(x,yy,w,h),P((160,216,240))),town_(x-20,yy+h+60,w*.6,h*.72,HC[1],3),town_(x+w*.55,yy+h+60,w*.6,h*.6,HC[3],4)))
    a,b,w,h=X((1420,90,230,290),(680,390,240,300)); shp(rr(a-20,b-20,w+40,h+40,6),GOLD,9,.08); G.c.save(); G.c.clipRect(R(a,b,w,h)); G.c.drawRect(R(a,b,w,h),P((120,60,70))); man('kai',a+w/2,b+h+150,.48,1.3,legs=False,mth='flat',brow=-.4,blink=False); G.c.restore(); ink(rr(a,b,w,h,2),7)
    X(1,0) and (shp(rr(880,120,330,470,6),(110,68,54),8.5,.05),[BR.shelf(896,y_,298,int(y_)) if False else [shp(rr(900+i*34,y_-80-(i*7)%22,28,80+(i*7)%22,2),((206,90,80),(90,140,160),(236,190,90),(120,160,110))[(i+int(y_))%4],5,.06) for i in range(8)] for y_ in(260,410,560)],[line([(884,y_+2),(1206,y_+2)],10,(80,48,44)) for y_ in(260,410,560)])
def p_vau():
    """the treasury"""
    y=G.H*X(.76,.70); grad([(96,130,110),(150,176,130)],0,y); [line([(a,0),(a,y)],6,(84,114,100)) for a in np.arange(40,G.W,X(150,130))]; floor(y,(150,140,140)); glow(G.W*.5,G.H*.3,X(700,640),(255,240,170),120); line([(G.W/2,-10),(G.W/2,X(70,260))],7); shp(poly((G.W/2-90,X(130,330)),(G.W/2-34,X(70,260)),(G.W/2+34,X(70,260)),(G.W/2+90,X(130,330))),(60,120,100),8,.1)
    for yy in X((300,520),(520,760,980)): shp(rr(-20,yy,G.W*X(.24,.26),22,2),WOOD,7.5,.05); [shp(rr(4+i*52,yy-130,44,130,3),((206,90,80),(236,190,90),(90,140,160))[i%3],6,.06) for i in range(X(8,5))]
def p_wac():
    """the New Guardhouse in Berlin: a small stone temple"""
    grad([(110,160,206),(246,216,190)],0,G.H*.64); y=G.H*X(.74,.64); cloud(G.W*.18,X(190,480),X(1.1,.9),seed=3); [PG.tree(x*G.W,y,X(1.2,1.1),fir=False) for x in X((.05,.95),(.0,1.0))]; k=X(1.0,.76)
    with at(G.W/2,y,k):
        St=(232,220,200); shp(rr(-640,-420,1280,420,0),dk(St,.9),9,.04); shp(rr(-430,-60-360,860,420,0),(120,110,126),8,0); [shp(rr(a-30,-340,60,310,2),St,7.5,.14) for a in np.linspace(-390,390,6)]; [shp(rr(a-42,-360,84,26,4),St,6.5,.06) for a in np.linspace(-390,390,6)]; shp(rr(-450,-450,900,92,0),St,8.5,.05); shp(poly((-480,-450),(0,-590),(480,-450)),St,9,.06); star(0,-490,26,(206,180,140),5); shp(rr(-54,-250,108,220,4),(90,60,54),8,.05); [shp(rr(-460-i*30,-32+i*16,920+i*60,18,2),St,7,0) for i in range(3)]
    bcobb(y+14,(214,200,190))
def p_sui():
    """a fancy tailor"""
    y=G.H*X(.76,.70); grad([(90,70,130),(150,110,160)],0,y); wp=rng(3); [star(a+(j%2)*60,b,14,(170,130,180),0) for j,b in enumerate(np.arange(40,y,X(110,120))) for a in np.arange(20,G.W,X(150,140))]; floor(y,(216,170,110)); a,b,w,h=X((1290,110,330,620),(640,420,330,760)); shp(rr(a-26,b-26,w+52,h+52,40),GOLD,10,.1); shp(rr(a,b,w,h,24),(206,232,240),8,0); [line([(a+30+i*60,b+h*.5),(a+130+i*60,b+h*.2)],12,WH) for i in range(2)]
    x=X(150,60); [ (shp(rr(x,X(260,520)+j*X(130,150),X(360,300),22,3),WOOD,7,.05),[shp(rr(x+12+i*X(84,70),X(260,520)+j*X(130,150)-54,X(74,60),54,12),((226,90,90),(240,190,80),(110,170,190),(120,150,110))[(i+j)%4],6.5,.1) for i in range(4)]) for j in range(3)]
def p_bre():
    """his rented room, morning"""
    y=G.H*X(.74,.68); grad([(250,214,140),(255,232,180)],0,y); MP.room if False else None; [G.c.drawRect(R(a,0,X(40,36),y),P((246,196,120),130)) for a in np.arange(0,G.W,X(130,110))]; floor(y,(196,136,92)); window(X(820,380),X(90,380),X(320,320),X(330,400),lambda x,yy,w,h:(G.c.drawRect(R(x,yy,w,h),P((170,224,244))),G.c.drawCircle(x+w*.7,yy+h*.3,40,P((255,240,170))),town_(x-10,yy+h+40,w*.5,h*.6,HC[2],3))); w,h=X(230,250),X(520,700); cx=X(1560,860); shp(rr(cx-w/2-20,y-h-20,w+40,h+22,6),(120,76,56),9,.05); shp(rr(cx-w/2,y-h,w,h,4),(110,160,160),8,.05); G.c.drawCircle(cx-w/2+28,y-h*.45,12,P(GOLD))
def p_wax():
    """wax museum"""
    y=G.H*X(.74,.68); grad([(110,36,66),(170,60,84)],0,y); w=X(160,140); [shp(sm([(a,-20),(a+w*.5,0),(a+w,-20),(a+w,y),(a,y)]),((176,50,76),(154,42,68))[i%2],6,.10) for i,a in enumerate(np.arange(-30,G.W+20,w))]; floor(y,(120,80,90)); glow(G.W*.5,y*.5,X(620,620),(255,220,150),130); m=X(900,820); shp(rr(G.W/2-m/2,X(36,300),m,X(110,130),14),(255,236,180),9,.05); text('WAX MUSEUM',G.W/2,X(122,396),X(90,96),CR,'head'); [G.c.drawCircle(G.W/2-m/2+22+i*(m-44)/15,a,7,P(GOLD)) for i in range(16) for a in(X(50,316),X(132,414))]
    shp(rr(G.W/2-X(300,300),y-20,X(600,600),X(70,90),8),(90,60,76),9,.08)
def p_mapk():
    """painted map: Berlin on the left, Koepenick on the right, river and rail"""
    G.c.drawPaint(P((226,214,166))); r=rng(6); [PG.tree(x,y,.26+.1*(i%3),fir=i%2==0) for i,(x,y) in enumerate(sorted(zip(r.uniform(0,G.W,X(46,50)),r.uniform(X(180,520),G.H*X(.95,.80),X(46,50))),key=lambda q:q[1]))]; f=lambda L:[(x*G.W,y*G.H) for x,y in L]; R_=f(X(((-.05,.60),(.16,.54),(.32,.60),(.48,.74),(.62,.78),(.76,.70),(.90,.82),(1.05,.80)),((-.1,.44),(.2,.46),(.4,.52),(.5,.58),(.7,.60),(.84,.66),(1.1,.70)))); line(R_,64,(70,120,160)); line(R_,50,(120,190,220)); A_,B_=MPK(); q=[A_,(lerp(A_[0],B_[0],.4),lerp(A_[1],B_[1],.2)-X(30,40)),(lerp(A_[0],B_[0],.7),lerp(A_[1],B_[1],.75)-10),B_]; line(q,16); [line([(x,y)],0) for x,y in()]; line(q,6,WH)
    for (cx,cy),n,w in((A_,X(5,4),1.),(B_,2,.8)): [town_(cx-n*38*w+i*76*w,cy+((i*3)%2)*16+10,72*w,(200+((i*5)%3)*40)*w,HC[(i+1)%6],i+2) if False else shp(rr(cx-n*38*w+i*76*w,cy-(110+((i*5)%3)*34)*w,70*w,(110+((i*5)%3)*34)*w,2),HC[(i+1)%6],6.5,.06) or shp(poly((cx-n*38*w+i*76*w-6,cy-(110+((i*5)%3)*34)*w),(cx-n*38*w+i*76*w+35*w,cy-(160+((i*5)%3)*34)*w),(cx-n*38*w+i*76*w+76*w,cy-(110+((i*5)%3)*34)*w)),(190,84,70),6.5,.06) for i in range(n)]
MPK=lambda:((G.W*X(.20,.26),G.H*X(.44,.37)),(G.W*X(.80,.74),G.H*X(.62,.60)))
PL.update(kber=p_ber,kshp=p_shp,kcel=p_cel,krod=p_rod,ksta=p_sta,kbie=p_bie,krat=p_rat,kcor=p_cor,kmay=p_may,kvau=p_vau,kwac=p_wac,ksui=p_sui,kbre=p_bre,kwax=p_wax,kmap=p_mapk,kt=p_spt((36,140,150),(110,206,196)),ko=p_spt((240,140,70),(255,196,110)),kb=p_spt((60,100,180),(120,170,236)),kg=p_spt((96,160,90),(160,210,120)),kv=p_spt((120,84,164),(176,140,214)),kr=p_spt((206,70,76),(246,130,120)))
MYP=['kber','kshp','kcel','krod','ksta','kbie','krat','kcor','kmay','kvau','kwac','ksui','kbre','kwax','kmap','kt','ko','kb','kg','kv','kr']
if __name__=='__main__':
    what=sys.argv[1]
    if what=='pl':
        for W,H in((1920,1080),(1080,1920)):
            G.W,G.H=W,H; T=[]
            for n in (sys.argv[2:] or MYP[:15]): A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4,H//4) if W>H else (W//5,H//5),interpolation=cv2.INTER_AREA))
            n=4 if W>H else 8
            while len(T)%n: T.append(T[0]*0)
            cv2.imwrite(f'/tmp/pl_{"h" if W>H else "v"}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),cv2.COLOR_RGB2BGR))
    else:
        W,H=3400,3900; G.W,G.H=1920,1080; A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(250,240,216)); K=['voi','half','hpt','dandy','con','brz','may','tre','pol','polb','g1','g2','g3','g4','frau','tail_','cel','det1','det2','kai','lad','gent']
        [man(k,160+(i%10)*345,760+(i//10)*800,.66,1.3,mth=('smile','grin','flat','smirk')[i%4],yaw=(.3,0,-.3)[i%3]) for i,k in enumerate(K)]
        dax(1100,2340,1.,.3); dax(1700,2340,1.,.5,sit=True,eyes=.6,brow=-.5); dax(2100,2340,1.,.4,walk=.2,sniff=1.,look=(.5,.5)); dax(2700,2340,.8,.4,sit=True,hat=True,mth='bark',eyes=1.2); qcount(3100,2360,.9,'0')
        rifle(80,2900,.8); hang(300,2560,.8,0,True); tix(620,2700,1.1); plate_(620,2850,1.); beer(900,2880,1.3); safe(1250,2900,.9); safe(1800,2900,.9,1.); note(2250,2600,1.); coinst(2250,2860,1.); receipt(2640,2720,.75,4); passp(3000,2720,.7,0,True); sbox(3260,2940,.6)
        coach(420,3400,.9,.2,lambda x,y:man('may',x,y+190,.42,1.3,legs=False,mth='wobble')); trn(2500,3400,.75,.3); tub(2850,3400,.7); duck(3200,3380,1.)
        cupp(200,3750,1.3,.2); rath(800,3860,.42); litf(1200,3860,.7); roped(1500,3820,1.); pcardv(1850,3680,.7); table_(2200,3640,400,200); desk(2750,3600,500,220); capp(3200,3700,.9); wurst(3200,3820,.8)
        cv2.imwrite('/tmp/props.jpg',cv2.resize(cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR),(1870,2145),interpolation=cv2.INTER_AREA))
