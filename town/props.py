"""everything drawn new for the fake town on Boeing Plant 2: people, the seagull critic, dummy houses, feather trees, flat cars, B-17s, film gear, places"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
def _load(n): s=importlib.util.spec_from_file_location(n+'props',f'/home/claude/ink/{n}/props.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
MT=_load('meat'); BR,PG,NP,BP,MP=MT.BR,MT.PG,MT.NP,MT.BP,MT.MP
fringe,bun,lash,glasses,gown,d_coat,star,paper,window,floor,rub,stache,both,d_over,swirl,confetti,football,tree,usflag,binoc,d_susp=MT.fringe,MT.bun,MT.lash,MT.glasses,MT.gown,MT.d_coat,MT.star,MT.paper,MT.window,MT.floor,MT.rub,MT.stache,MT.both,BP.d_over,NP.swirl,MT.confetti,MT.football,PG.tree,PG.usflag,PG.binoc,BP.d_susp
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PK=(255,170,190); PAP=(250,240,212); GOLD=(255,204,70); OL=(122,132,84); BUR=(128,168,84); TAN=(222,188,130); CANV=(246,234,206)
def heart(x,y,k,col=(226,70,80)): shp(sm([(x,y+40*k),(x-46*k,y-4*k),(x-40*k,y-38*k),(x-14*k,y-36*k),(x,y-16*k),(x+14*k,y-36*k),(x+40*k,y-38*k),(x+46*k,y-4*k)]),col,5,.1)
# ------------------------------------------------------------ hair, hats, clothes
def h_slk(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.02,cy+6),(-rx*1.08,cy-ry*.60),(-rx*.66,cy-ry*1.16),(rx*.10,cy-ry*1.34),(rx*.78,cy-ry*1.16),(rx*1.10,cy-ry*.60),(rx*1.02,cy+6),(rx*.90,cy-ry*.34),(rx*.66,cy-ry*.66),(fx+rx*.10,cy-ry*.72),(-rx*.60,cy-ry*.58),(-rx*.88,cy-ry*.34)]),hc,7.5,.14); [line([(-rx*.5+i*36,cy-ry*(.78+.05*i)),(-rx*.1+i*36,cy-ry*(1.04+.04*i)),(rx*.5+i*16,cy-ry*(1.02-.02*i))],5,mix(hc,(150,130,150),.45)) for i in range(3)]
def h_gar(rx,ry,cy,hy,fx,yaw,hc,t):
    """army side cap"""
    h_slk(rx,ry,cy,hy,fx,yaw,hc,t); q=(190,170,112); shp(sm([(-rx*.98,hy+2),(-rx*.70,hy-74),(rx*.16,hy-140),(rx*.92,hy-96),(rx*1.02,hy-8),(0,hy+12)]),q,7.5,.14); line([(-rx*.94,hy-20),(rx*.1,hy-44),(rx*.98,hy-34)],6,dk(q,.66)); shp(rr(rx*.36,hy-84,18,38,4),GOLD,5,.1); shp(rr(rx*.52,hy-86,18,38,4),GOLD,5,.1)
def h_vero(rx,ry,cy,hy,fx,yaw,hc,t):
    """the long wave over one eye"""
    sh_=mix(hc,(214,140,60),.5); shp(sm([(rx*.86,cy-ry*.70),(rx*1.22,cy-ry*.1),(rx*1.16,cy+ry*.7),(rx*1.30,cy+ry*1.36),(rx*.84,cy+ry*1.44),(rx*.86,cy+ry*.5)]),hc,7.5,.12)
    shp(sm([(-rx*.10,cy-ry*1.16),(rx*.70,cy-ry*1.12),(rx*1.10,cy-ry*.60),(rx*1.0,cy-ry*.1),(rx*.70,cy-ry*.62),(rx*.06,cy-ry*.80),(-rx*.10,cy-ry*.30),(-rx*.16,cy+ry*.36),(-rx*.34,cy+ry*.9),(-rx*.52,cy+ry*1.44),(-rx*1.14,cy+ry*1.46),(-rx*1.02,cy+ry*.9),(-rx*1.24,cy+ry*.3),(-rx*1.16,cy-ry*.5),(-rx*.76,cy-ry*1.08)]),hc,8,.13); [line([(-rx*(.2+.2*i),cy-ry*(.9-.1*i)),(-rx*(.42+.2*i),cy-ry*.1),(-rx*(.46+.16*i),cy+ry*.6),(-rx*(.62+.12*i),cy+ry*1.3)],5,sh_) for i in range(3)]
def h_army(col=(150,140,92)): 
    def f(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*1.0,cy-44),(q*rx*1.02,cy+22),(q*rx*.84,cy+6),(q*rx*.80,cy-52)]),hc,6,.1) for q in(-1,1)]; shp(sm([(-rx*1.02,hy-6),(-rx*1.34,hy-74),(-rx*.80,hy-130),(0,hy-148),(rx*.80,hy-130),(rx*1.34,hy-74),(rx*1.02,hy-6)]),col,7.5,.16); shp(sm([(-rx*1.02,hy+14),(-rx*1.03,hy-28),(0,hy-16),(rx*1.03,hy-28),(rx*1.02,hy+14),(0,hy+26)]),dk(col,.66),7,.1); shp(sm([(fx*.8-rx*.74,hy+14),(fx*.8,hy+24),(fx*.8+rx*.74,hy+14),(fx*.95+rx*.60,hy+46),(fx,hy+58),(fx*.95-rx*.60,hy+46)]),(96,60,44),7,.1); shp(ell(fx*.8,hy-50,26,28),GOLD,6,.2)
    return f
def h_band(col=(48,150,156),dots=True,hair=True):
    """work headscarf, knotted on top, a curl in front"""
    def f(rx,ry,cy,hy,fx,yaw,hc,t):
        [shp(sm([(q*rx*.84,cy-50),(q*rx*1.08,cy-40),(q*rx*1.12,cy+44),(q*rx*.98,cy+84),(q*rx*.84,cy+40)]),hc,6.5,.12) for q in(-1,1)]; w=6*math.sin(t*3)
        shp(sm([(-rx*1.06,cy-ry*.28),(-rx*1.10,cy-ry*.74),(-rx*.56,cy-ry*1.20),(0,cy-ry*1.28),(rx*.56,cy-ry*1.20),(rx*1.10,cy-ry*.74),(rx*1.06,cy-ry*.28),(rx*.80,cy-ry*.60),(0,cy-ry*.72),(-rx*.80,cy-ry*.60)]),col,7.5,.14); dots and [G.c.drawCircle(a*rx,cy+b*ry,10,P(WH)) for a,b in((-.8,-.66),(-.5,-.98),(-.12,-.88),(.2,-1.1),(.52,-.84),(.84,-.68))]
        [shp(sm([(0,cy-ry*1.2),(q*36,cy-ry*1.62+w*q),(q*84,cy-ry*1.56+w*q),(q*64,cy-ry*1.28)]),col,6.5,.14) for q in(-1,1)]; shp(ell(0,cy-ry*1.22,24,22),col,6.5,.14); hair and shp(sm([(fx*.6-50,cy-ry*.62),(fx*.6-10,cy-ry*.82),(fx*.6+52,cy-ry*.70),(fx*.6+40,cy-ry*.52),(fx*.6+6,cy-ry*.60),(fx*.6-20,cy-ry*.46)]),hc,6.5,.1)
    return f
def h_weld(rx,ry,cy,hy,fx,yaw,hc,t): swirl(rx,ry,cy,hc); q=(232,176,60); shp(sm([(-rx*1.02,hy+12),(-rx*1.0,hy-64),(-rx*.52,hy-128),(rx*.52,hy-128),(rx*1.0,hy-64),(rx*1.02,hy+12),(0,hy+22)]),q,7.5,.16); line([(0,hy-126),(0,hy-10)],9,dk(q,.74)); shp(sm([(-rx*1.18,hy+6),(0,hy+2),(rx*1.18,hy+6),(rx*1.14,hy+32),(0,hy+40),(-rx*1.14,hy+32)]),dk(q,.9),7,.08)
def h_fed(col,band=(90,60,60)):
    def f(rx,ry,cy,hy,fx,yaw,hc,t): swirl(rx,ry,cy,hc); shp(sm([(-rx*.84,hy+6),(-rx*.78,hy-96),(-rx*.34,hy-146),(0,hy-120),(rx*.34,hy-146),(rx*.78,hy-96),(rx*.84,hy+6)]),col,7.5,.14); line([(-rx*.82,hy-18),(0,hy-6),(rx*.82,hy-18)],30,band); shp(sm([(-rx*1.56,hy-4),(-rx*.9,hy-10),(0,hy+2),(rx*.9,hy-10),(rx*1.56,hy-4),(rx*1.1,hy+32),(0,hy+44),(-rx*1.1,hy+32)]),col,7.5,.14)
    return f
def h_nurse(rx,ry,cy,hy,fx,yaw,hc,t): fringe(rx,ry,cy,hy,fx,hc); bun(rx,ry,cy,yaw,hc); shp(sm([(-rx*.62,hy-10),(-rx*.74,hy-100),(0,hy-84),(rx*.74,hy-100),(rx*.62,hy-10),(0,hy+2)]),WH,7,.1); heart(0,hy-50,.5)
def d_vest(col,cr=(226,70,70)):
    def f(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.72,sy+24),(mx-tw*.30,sy+4),(mx,sy+110),(mx+tw*.30,sy+4),(mx+tw*.72,sy+24),(mx+tw*.84,hy+18),(mx,hy+34),(mx-tw*.84,hy+18)]),col,7,.12); [line([(mx-tw*.7,sy+150+i*40),(mx-tw*.35,sy+170+i*40),(mx,sy+150+i*40),(mx+tw*.35,sy+170+i*40),(mx+tw*.7,sy+150+i*40)],6,mix(col,WH,.5)) for i in range(2)]; scarf_(mx,sy,cr)
    return f
def scarf_(mx,sy,cr=(226,70,70)): shp(sm([(mx-66,sy-8),(mx,sy+20),(mx+66,sy-8),(mx+70,sy+24),(mx,sy+56),(mx-70,sy+24)]),cr,6.5,.14); shp(sm([(mx-8,sy+40),(mx+36,sy+36),(mx+52,sy+120),(mx+10,sy+128)]),cr,6.5,.14)
def d_khaki(scarf=True,tie=(96,90,60)):
    def f(mx,sy,tw,hy,wd,yaw,t): line([(mx,sy+40),(mx+3,hy+20)],5,(120,104,64)); [shp(rr(mx+q*tw*.5-38,sy+100,76,70,8),(206,186,128),6,.06) for q in(-1,1)]; shp(rr(mx-tw*.94,hy-18,tw*1.88,28,6),(110,90,60),6,.1); shp(rr(mx-20,hy-24,40,40,5),GOLD,5.5,.1); scarf and scarf_(mx,sy)
    return f
def d_brass(mx,sy,tw,hy,wd,yaw,t): PG.d_mil((134,128,84))(mx,sy,tw,hy,wd,yaw,t); [shp(rr(mx-tw*.72+(i%3)*34,sy+96+(i//3)*22,32,18,2),((226,70,70),(70,120,200),GOLD)[i%3],3.5,0) for i in range(6)]
def d_dr(mx,sy,tw,hy,wd,yaw,t): gown((250,250,250),(206,226,244))(mx,sy,tw,hy,wd,yaw,t)
CAST=cast.CAST; CAST.update(
 det=dict(sk=(246,198,160),top=(252,246,232),leg=(96,84,110),hair=(62,42,48),hat=h_slk,nose='long',face=(.94,1.08),wide=.94,dress=d_vest((56,140,150)),facefn=lambda fx,ey,ex0,rx,ry,yaw,t:line([(fx*1.1-46,ey+74),(fx*1.1-6,ey+64),(fx*1.1,ey+68),(fx*1.1+6,ey+64),(fx*1.1+46,ey+74)],11,(62,42,48)),shoe=(130,80,56)),
 cap=dict(sk=(246,198,160),top=(206,186,128),leg=(170,148,98),hair=(62,42,48),hat=h_gar,nose='long',face=(.94,1.08),wide=.94,dress=d_khaki(),facefn=lambda fx,ey,ex0,rx,ry,yaw,t:line([(fx*1.1-46,ey+74),(fx*1.1-6,ey+64),(fx*1.1,ey+68),(fx*1.1+6,ey+64),(fx*1.1+46,ey+74)],11,(62,42,48)),shoe=(110,70,50)),
 vero=dict(sk=(255,218,190),top=(150,90,180),leg=(150,90,180),hair=(255,214,110),hat=h_vero,nose='button',face=(.94,1.0),wide=.78,dress=gown((150,90,180),(255,226,150)),facefn=lash),
 major=dict(sk=(238,170,134),top=(134,128,84),leg=(160,142,94),hair=(206,200,190),hat=h_army(),nose='big',face=(1.16,1.0),wide=1.32,dress=d_brass,facefn=BR.walrus((214,208,198)),shoe=(96,60,44)),
 dot=dict(sk=(232,172,132),top=(240,130,80),leg=(70,84,120),hair=(92,50,44),hat=h_band(),nose='button',face=(1.04,.98),wide=.96,dress=d_over,facefn=lash,shoe=(120,80,56)),
 wk1=dict(sk=(150,100,78),top=(110,150,190),leg=(84,90,120),hair=(44,34,40),hat=h_weld,nose='round',face=(1.04,1.0),wide=1.12,dress=d_over,shoe=(96,66,56)),
 wk2=dict(sk=(252,208,176),top=(250,206,92),leg=(84,100,140),hair=(190,96,50),hat=h_band((214,80,90),False),nose='round',face=(.98,1.02),wide=.88,dress=d_over,facefn=lash,shoe=(96,66,56)),
 wk3=dict(sk=(240,186,146),top=(160,176,120),leg=(96,84,80),hair=(150,110,70),hat=h_weld,beard='tache',nose='big',face=(1.12,.98),wide=1.24,shoe=(96,66,56)),
 reader=dict(sk=(244,190,152),top=(150,110,84),leg=(104,88,90),hair=(110,76,60),hat=h_fed((170,130,96)),nose='big',face=(1.06,1.0),wide=1.1,dress=d_coat((150,110,84),(236,216,170),(70,130,160)),shoe=(96,60,50)),
 nurse=dict(sk=(206,146,110),top=(250,250,250),leg=(250,250,250),hair=(60,42,46),hat=h_nurse,nose='button',face=(1.,1.),wide=.84,dress=d_dr,facefn=lash,shoe=(240,240,244)),
 kid1=dict(sk=(250,206,170),top=(255,206,80),leg=(70,120,190),hair=(190,104,54),hat='none',nose='button',face=(1.08,1.0),wide=.92,dress=MT.d_tee((255,206,80)),shoe=(220,80,80)),
 kid2=dict(sk=(170,114,86),top=(236,110,130),leg=(236,110,130),hair=(50,36,42),hat=lambda *a:(fringe(a[0],a[1],a[2],a[3],a[4],a[6]),[shp(ell(q*a[0]*1.14,a[2]-60,46,46),a[6],7,.14) for q in(-1,1)]),nose='button',face=(1.06,1.0),wide=.80,dress=gown((236,110,130),(255,236,220)),facefn=lash,shoe=(250,250,250)),
)
def man(kind,x,y,s,t,**k): cast.man(kind,x,y,s,t,**k)
# ------------------------------------------------------------ the critic
def gull(x,y,s,t,look=(0,0),mth='flat',eyes=.8,up=0.,brow=0.,talk=0.,flip=False,item=None,tilt=0.,blink=None,wing=0.,fly=False,sweat=False,seed=0,walk=None):
    """seagull theater critic: bow tie, monocle. y = feet, about 430 tall. wing 0..1 lifts both wings, item(x,y) is drawn in front of the right wing"""
    c=G.c; sun0=G.sun; ph=t*2.2+seed; br=3*math.sin(ph); W_=(252,250,246); GY=(150,166,190); OR=(255,170,60); c.save(); c.translate(x,y); c.scale(s*(-1 if flip else 1),s); G.sun=sun0*(-1 if flip else 1)
    if not fly:
        for e in(-1,1): f_=0 if walk is None else max(0,math.sin(walk*2*math.pi+(0 if e>0 else math.pi)))*22; line([(e*34,-70),(e*34,-10-f_)],20); line([(e*34,-70),(e*34,-10-f_)],10,OR); shp(sm([(e*34-6,-16-f_),(e*34-40,2-f_),(e*34-4,-1-f_),(e*34+4,4-f_),(e*34+40,2-f_),(e*34+8,-16-f_)]),OR,6,.1)
    shp(sm([(-60,-90),(-120,-44),(-150,-52),(-96,-120)]),(60,62,84),7,.1)
    shp(sm([(0,-300+br),(-84,-262),(-122,-170),(-92,-82),(0,-52),(92,-82),(122,-170),(84,-262)]),W_,8.5,.13)
    for e in(-1,1):
        if fly: u=60*math.sin(t*9+seed); shp(sm([(e*70,-240),(e*190,-300-u),(e*350,-260-u*1.5),(e*420,-200-u*1.7),(e*270,-180-u),(e*110,-130)]),GY,8,.12); shp(sm([(e*330,-268-u*1.45),(e*420,-200-u*1.7),(e*300,-188-u*1.1)]),(60,62,84),7,0)
        elif wing>.02: a=wing; shp(sm([(e*78,-256),(e*150,-250-60*a),(e*210,-240-150*a),(e*200,-190-120*a),(e*150,-150-40*a),(e*96,-150)]),GY,8,.12)
        else: shp(sm([(e*80,-262+br),(e*136,-200),(e*132,-110),(e*104,-64),(e*84,-130)]),GY,8,.12); shp(sm([(e*128,-120),(e*104,-64),(e*96,-100)]),(60,62,84),6,0)
    c.save(); c.translate(0,-286+br); c.rotate(tilt+1.6*math.sin(ph*.5)); [shp(sm([(0,4),(e*50,-16),(e*56,30)]),(214,60,80),6.5,.12) for e in(-1,1)]; shp(ell(0,6,13,14),(214,60,80),6,.1)
    shp(sm([(0,-196),(-78,-176),(-112,-98),(-88,-24),(0,0),(88,-24),(112,-98),(78,-176)]),W_,8.5,.13); [line([(a,-192),(a*1.6,-222)],6) for a in(-12,0,14)]
    o=26*talk+(24 if mth in('o','open') else 0)
    if o>4: shp(sm([(-34,-62),(34,-62),(20,-20+o),(0,-8+o),(-20,-20+o)]),OR,7,.1); shp(sm([(-24,-58),(24,-58),(10,-26+o),(-10,-26+o)]),(150,44,60),0,0)
    shp(sm([(-44,-66),(0,-92),(44,-66),(30,-44),(12,-22),(0,-8),(-12,-22),(-30,-44)]),OR,7.5,.14); c.drawCircle(6,-20,7,P((226,70,60))); [c.drawOval(R(e*14-6,-66,12,7),P(IN)) for e in(-1,1)]
    if mth=='sad': [line([(e*38,-54),(e*56,-40)],6) for e in(-1,1)]
    elif mth=='smile': [line([(e*38,-58),(e*58,-74)],6) for e in(-1,1)]
    else: [line([(e*38,-56),(e*54,-56)],6) for e in(-1,1)]
    bl=((t*.6+seed*.43)%2.3<.10) if blink is None else blink
    for e in(-1,1):
        ex,ey=e*48,-116; 
        if bl or eyes<.12: line([(ex-24,ey),(ex,ey+10),(ex+24,ey)],8)
        else: p=ell(ex,ey,29,32*min(1.3,max(eyes,.6))); c.drawPath(p,P((255,252,236))); c.save(); c.clipPath(p,True); c.drawCircle(ex+look[0]*12,ey+look[1]*13,13 if eyes<1.2 else 10,P((40,26,34))); c.drawCircle(ex+look[0]*12-4,ey+look[1]*13-5,4.5,P(WH)); eyes<.95 and c.drawRect(R(ex-40,ey-60,80,62-34*eyes),P((206,212,226))); c.restore(); ink(p,7)
        line([(ex-26,ey-42-up*14+e*brow*12),(ex+26,ey-42-up*14-e*brow*12)],9,(90,90,112))
    c.drawCircle(48,-116,43,LN(13)); c.drawCircle(48,-116,43,LN(6.5,GOLD)); line([(88,-96),(112,-30),(96,30)],4,GOLD)
    if sweat:
        for i,(px,py) in enumerate(((-130,-150),(134,-170))): u=(t*.9+i*.5)%1; q=sm([(px,py-20+50*u),(px+14,py+6+50*u),(px,py+20+50*u),(px-14,py+6+50*u)]); c.drawPath(q,P((150,216,246),255*(1-u))); c.drawPath(q,LN(5,a=255*(1-u)))
    c.restore(); item and item(0,-170); c.restore(); G.sun=sun0
def stars(x,y,k,n,t=0,r=0,tot=5,title='REVIEW',q=None):
    """the running gag: the critic's card. n = how many stars are lit"""
    with at(x,y,k,r):
        G.c.drawRect(R(-296,-166,600,352),P((40,20,40),70)); shp(rr(-306,-176,600,352,14),(70,44,70),9,.06); shp(rr(-282,-152,552,304,8),PAP,6,0); text(title,-6,-70,76,(190,44,48),'head',mw=500); line([(-250,-44),(238,-44)],5)
        for i in range(tot): a=-6+(i-(tot-1)/2)*102; star(a,40,46,(226,214,190),6); u=cl(n-i); u>0 and star(a,40,46*back(u),GOLD,7)
        q and text(q,-6,128,44,IN,'body',mw=500)
# ------------------------------------------------------------ the fake town
def hs(x,y,k,col=(240,214,160),roof=(206,96,76),seed=0,door_=(90,140,150),prop=True,w=300,h=150,rh=120,a=0):
    """a dummy house of wood and canvas. y = ground, about 290 tall when a grown person is 1000"""
    with at(x,y,k,a):
        prop and [tube([(w/2+6,-h*.72),(w/2+74,0)],15,(206,154,104),6),tube([(-w/2-6,-h*.72),(-w/2-64,0)],15,(206,154,104),6)]
        shp(rr(-w/2,-h,w,h,3),col,8,.06); [line([(-w/2+8,-h+i*h/4),(w/2-8,-h+i*h/4+3)],3.5,dk(col,.84)) for i in(1,2,3)]
        shp(poly((-w/2-34,-h+8),(-w/2+30,-h-rh),(w/2-30,-h-rh),(w/2+34,-h+8)),roof,8.5,.10); r=rng(seed+3); [line([(a_,b_),(a_+34,b_)],5,dk(roof,.74)) for a_,b_ in zip(r.uniform(-w*.42,w*.32,11),r.uniform(-h-rh+20,-h-10,11))]; shp(rr(w*.16,-h-rh-44,40,66,3),(186,110,92),7,.1)
        for q in(-.34,.14): shp(rr(w*q,-h*.74,w*.21,h*.42,3),(90,104,130),6.5,0); line([(w*q+w*.105,-h*.74),(w*q+w*.105,-h*.32)],5,(250,246,236))
        shp(rr(-w*.07,-h*.66,w*.15,h*.66,3),door_,6.5,.06); G.c.drawCircle(w*.05,-h*.3,4.5,P(GOLD)); st=dk(col,.6); [line([(w*.36+i*9,-h*.30+j*16),(w*.36+i*9+5,-h*.30+j*16+5)],3.5,st) for i in range(1) for j in range(4)]
HP=(((240,214,160),(206,96,76),(90,140,150)),((180,214,206),(110,120,160),(206,110,80)),((250,190,160),(120,150,110),(80,110,150)),((222,206,236),(150,96,84),(120,150,90)),((250,240,214),(70,140,150),(206,86,90)))
def hsi(x,y,k,i,**m): c_=HP[i%5]; hs(x,y,k,c_[0],c_[1],i,c_[2],**m)
def ftree(x,y,k,t=0,seed=1,lw=7.5,bare=False,molt=False):
    """chicken wire, tar and feathers on a stick. about 420 tall"""
    r=rng(seed); sw=3*math.sin(t*1.5+seed); q=((96,160,84),(120,176,84),(84,148,100))[seed%3]
    with at(x,y,k):
        tube([(0,0),(0,-190)],24,(196,146,100),lw*.9); [tube([(e*56,0),(0,-64)],12,(196,146,100),5) for e in(-1,1)]; G.c.save(); G.c.translate(sw,0)
        p=skia.Path(); [p.addCircle(a,b,c_) for a,b,c_ in((0,-300,112),(-78,-236,76),(80,-240,78),(-50,-350,70),(56,-356,66))]; p=skia.Simplify(p)
        if bare: G.c.drawPath(p,P((236,232,220),90))
        else: shp(p,q,lw,.14)
        G.c.save(); G.c.clipPath(p,True); cw=(120,120,140) if bare else dk(q,.72)
        for j in range(-6,14): [line([(-190+j*40,-460+i*46),(-170+j*40,-437+i*46),(-190+j*40,-414+i*46)],4 if bare else 3,cw,a=255 if bare else 120) for i in range(7)]; 
        G.c.restore(); bare and ink(p,lw)
        if not bare:
            for i in range(26): a=r.uniform(0,6.28); d=r.uniform(.2,1.)**.5; fx,fy=132*d*math.cos(a),-290+128*d*math.sin(a); fea(fx,fy,r.uniform(.5,.8),r.uniform(-70,70),mix(q,(250,250,236),r.uniform(.25,.8)),3.5)
        G.c.restore()
def fea(x,y,k,r=0,col=(252,250,240),lw=5):
    with at(x,y,k,r): shp(sm([(0,34),(-16,6),(-12,-32),(4,-46),(16,-28),(14,8)]),col,lw,.1); line([(0,46),(2,-28)],3.5,dk(col,.7))
def fcar(x,y,k,col=(206,80,80),seed=0):
    """car as flat as a pancake"""
    with at(x,y,k): shp(sm([(-190,-20),(-184,-52),(-110,-62),(-70,-92),(70,-92),(118,-62),(186,-50),(194,-20),(0,-14)]),col,8,.14); shp(sm([(-58,-64),(-44,-82),(50,-82),(74,-62)]),(160,206,226),6,0); line([(6,-84),(8,-62)],6); [shp(ell(a,-16,34,17),(52,44,56),6.5,0) or shp(ell(a,-16,14,7),(220,220,226),4,0) for a in(-112,112)]; shp(ell(178,-42,12,8),YEL,4.5,0)
def sgn(x,y,k,r=0,both_=True):
    with at(x,y,k,r):
        tube([(0,0),(0,-560)],22,(150,160,170),7.5)
        for yy,q,c_,rr_ in((-520,'SYNTHETIC ST',(60,140,90),-3),(-418,'BURLAP BLVD',(60,110,170),3)):
            with at(0,yy,1,rr_): shp(rr(-250,-46,500,88,10),c_,8,.05); text(q,0,22,62,WH,'head',mw=450)
def chick(x,y,k,t=0,bald=False,look=.5):
    with at(x,y,k): q=(250,206,180) if bald else (252,248,240); [line([(e*16,-30),(e*16,0),(e*16+14,0)],8,(255,170,60)) for e in(-1,1)]; shp(sm([(-70,-120),(-84,-60),(-20,-22),(50,-40),(64,-110),(40,-170),(10,-180),(-10,-120)]),q,7.5,.14); shp(sm([(0,-184),(6,-214),(20,-196),(32,-216),(40,-176)]),(226,60,60),6,.1); shp(poly((60,-160),(90,-148),(58,-138)),(255,170,60),5.5,.1); shp(ell(34,-156,14,15),WH,5,0); G.c.drawCircle(34+6*look,-155,6,P(IN)); shp(ell(54,-122,10,16),(226,60,60),5,.1); [line([(-40+i*18,-90),(-34+i*18,-80)],5,(214,150,130)) for i in range(4)] if bald else shp(sm([(-52,-104),(-10,-112),(10,-80),(-30,-58)]),(236,226,210),6,.1)
def bucket(x,y,k,t=0):
    with at(x,y,k): line([(-84,-150),(0,-230),(84,-150)],9); shp(sm([(-96,-160),(-76,0),(0,10),(76,0),(96,-160)]),(150,166,186),8.5,.16); shp(ell(0,-160,96,26),(44,36,48),8,0); shp(sm([(-60,-158),(-64,-90),(-50,-70),(-38,-94),(-34,-156)]),(44,36,48),6,0); text('TAR',10,-54,64,IN,'head'); [G.c.drawCircle(-30+i*30,-164-8*abs(math.sin(t*3+i)),9,P((90,78,100))) for i in range(3)]
def roll(x,y,k,col=BUR,mesh=False):
    with at(x,y,k): shp(rr(-60,-300,120,296,16),col if not mesh else (222,226,234),8,.14); shp(ell(0,-300,60,20),dk(col,.8) if not mesh else (180,184,200),7.5,0); G.c.drawPath(ell(0,-300,30,10),LN(6)); [line([(-56,-280+i*26),(56,-270+i*26)],3.5,dk(col,.78) if not mesh else (130,134,156)) for i in range(11)]; mesh and [line([(-50+i*20,-290),(-50+i*20,-10)],3.5,(130,134,156)) for i in range(6)]
# ------------------------------------------------------------ aircraft
def b17(x,y,k,t=0,flip=1,prop=1.,gear=True,r=0,raw=False,pil=True):
    """big four-engine bomber, side view, nose to the right. y = ground (wheels). about 1000 long"""
    c=G.c; U=(126,136,88) if not raw else (206,214,222); D_=(176,186,196) if not raw else (186,196,208)
    with at(x,y,k,r,k*flip):
        gear and [ (tube([(a,-120),(a,-44)],20,(150,156,170),7),shp(ell(a,-40,44,42),(52,46,58),8,.14),shp(ell(a,-40,17,16),(200,206,214),5,0)) for a in(170,)]; gear and (tube([(-330,-120),(-344,-30)],12,(150,156,170),6),shp(ell(-346,-22,22,22),(52,46,58),7,.1))
        F_=sm([(-500,-196),(-420,-214),(-150,-262),(60,-286),(210,-296),(330,-262),(430,-226),(480,-180),(440,-136),(300,-110),(60,-104),(-160,-116),(-400,-160)]); shp(sm([(-430,-196),(-470,-330),(-450,-420),(-396,-440),(-330,-400),(-270,-300),(-150,-250),(-200,-214)]),U,9,.14); shp(F_,U,9,.12); c.save(); c.clipPath(F_,True); c.drawPath(sm([(-540,-172),(-200,-150),(100,-142),(300,-146),(520,-160),(520,-60),(-540,-60)]),P(D_)); c.restore(); ink(F_,9)
        shp(sm([(400,-238),(452,-216),(486,-180),(452,-146),(406,-132)]),(170,222,238),7.5,.1); line([(412,-184),(484,-180)],5); shp(sm([(196,-292),(222,-330),(300,-322),(336,-262),(210,-276)]),(170,222,238),7.5,.1); line([(262,-326),(268,-270)],5); pil and shp(ell(286,-284,15,16),(240,194,150),4.5,.1)
        shp(sm([(40,-284),(46,-318),(100,-318),(108,-288)]),(170,222,238),7,.1); line([(96,-310),(150,-330)],8); shp(ell(-20,-104,38,34),(150,160,172),7.5,.14); line([(-20,-84),(20,-66)],8)
        c.drawCircle(-250,-194,42,P((40,60,120))); star(-250,-194,40,WH,0); shp(sm([(-490,-206),(-400,-214),(-330,-196),(-390,-180),(-500,-186)]),dk(U,.9),7.5,.1)
        shp(sm([(-60,-170),(20,-196),(170,-196),(230,-172),(160,-146),(-20,-144)]),dk(U,.92),8.5,.12)
        for ex,ey,z in((196,-206,.86),(232,-166,1.)):
            with at(ex,ey,z): shp(sm([(-96,-30),(0,-44),(56,-38),(62,0),(56,38),(0,44),(-96,26)]),U,8,.14); shp(rr(44,-40,20,80,8),(70,70,84),6.5,.1); shp(ell(74,0,15,15),(200,206,214),5.5,.1)
            if prop>.05: q=abs(math.sin(t*37+ex)); c.drawOval(R(ex+70*z,ey-104*z,22*z,208*z),P((236,240,244),int(110*prop))); c.drawOval(R(ex+76*z,ey-104*z*q,12*z,208*z*q+4),P((80,84,100),150))
            else: shp(ell(ex+82*z,ey,9*z,104*z),(90,94,110),5,0)
def b17f(x,y,k,t=0,r=0,prop=0.,raw=False):
    """front view, for the line in the factory. y = ground"""
    U=(126,136,88) if not raw else (212,218,226)
    with at(x,y,k,r): 
        shp(sm([(-60,-216),(-560,-262),(-566,-242),(-60,-150)]),dk(U,.9),8,.1); shp(sm([(60,-216),(560,-262),(566,-242),(60,-150)]),dk(U,.9),8,.1); shp(poly((-10,-300),(0,-470),(10,-300)),U,8,.1); [ (tube([(a,-150),(a,-44)],22,(150,156,170),7),shp(rr(a-22,-90,44,92,18),(52,46,58),8,.1)) for a in(-170,170)]
        shp(ell(0,-210,92,100),U,9,.14); shp(sm([(-62,-196),(-50,-250),(0,-264),(50,-250),(62,-196),(44,-146),(0,-132),(-44,-146)]),(170,222,238),8,.1); line([(0,-262),(0,-134)],5); line([(-60,-196),(60,-196)],5); shp(sm([(-56,-292),(-40,-328),(40,-328),(56,-292)]),(170,222,238),7.5,.1); line([(0,-328),(0,-294)],5)
        for a,b_ in((-360,-226),(-170,-200),(170,-200),(360,-226)): shp(ell(a,b_,50,50),U,8,.14); shp(ell(a,b_,34,34),(84,82,96),6.5,0); an=t*24*prop+a; [tube([(a,b_),(a+82*math.cos(an+i*2.09),b_+82*math.sin(an+i*2.09))],13,(70,72,88),5,False) for i in range(3)]; shp(ell(a,b_,14,14),(210,216,224),5,.1)
def b17t(x,y,k,r=0,shadow_=True,col=(126,136,88)):
    """top view, nose up"""
    Q=sm([(-20,-210),(0,-226),(20,-210),(30,-90),(330,-40),(336,4),(32,24),(20,180),(104,210),(104,238),(-104,238),(-104,210),(-20,180),(-32,24),(-336,4),(-330,-40),(-30,-90)])
    if shadow_:
        with at(x+50*k,y+84*k,k*.94,r): G.c.drawPath(Q,P((30,40,70),84))
    with at(x,y,k,r): shp(Q,col,9,.12); [shp(rr(a-16,-96+abs(a)*.14,32,64,10),dk(col,.8),6,.1) or G.c.drawOval(R(a-40,-108+abs(a)*.14,80,14),P((240,244,248),130)) for a in(-196,-94,94,196)]; shp(rr(-16,-170,32,44,8),(170,222,238),6,.1); [star(a,-16,26,WH,4) for a in(-262,)]
def spy(x,y,k,r=0,t=0):
    """a plain little plane with no markings, top view: you"""
    with at(x+40*k,y+70*k,k*.94,r): G.c.drawPath(sm([(-20,-130),(0,-146),(20,-130),(24,-50),(210,-30),(210,16),(22,26),(16,120),(70,146),(-70,146),(-16,120),(-22,26),(-210,16),(-210,-30),(-24,-50)]),P((30,40,70),84))
    with at(x,y,k,r): shp(sm([(-20,-130),(0,-146),(20,-130),(24,-50),(210,-30),(210,16),(22,26),(16,120),(70,146),(-70,146),(-16,120),(-22,26),(-210,16),(-210,-30),(-24,-50)]),(250,206,92),8.5,.13); shp(ell(0,-20,18,34),(170,222,238),6.5,.1); G.c.drawOval(R(-60,-160,120,16),P((244,246,250),150))
# ------------------------------------------------------------ film gear
def clapb(x,y,k,r=0,a=0.,L=('SCENE 1','TAKE 1'),col=(56,54,74)):
    """clapperboard, a = how far the stick is open"""
    with at(x,y,k,r):
        shp(rr(-260,-150,520,340,12),col,9,.06); [text(q,0,-30+i*108,92,WH if i==0 else YEL,'head',mw=460) for i,q in enumerate(L)]
        for j,(yy,an) in enumerate(((-170,0),(-222,-a))):
            with at(-250,yy+20,1,an): shp(rr(-10,-26,520,50,6),(250,248,240),8,0); G.c.save(); G.c.clipPath(rr(-6,-22,512,42,5),True); [G.c.drawPath(poly((i*90+(0 if j==0 else 46),-30),(i*90+44+(0 if j==0 else 46),-30),(i*90+(44 if j==0 else 2)+(0 if j==0 else 44),30),(i*90+(0 if j==0 else -42)+(0 if j==0 else 44),30)),P(col)) for i in range(-1,7)]; G.c.restore(); ink(rr(-10,-26,520,50,6),7)
def mega(a,b,r=-20,k=1.,on=0.,t=0):
    with at(a,b,k,r): shp(poly((-20,-22),(150,-74),(150,74),(-20,22)),(240,240,236),8.5,.12); shp(ell(150,0,24,76),(226,70,70),8,.06); shp(rr(-44,-24,30,48,8),(226,70,70),7,.1); on and [line([(200+i*36+8*math.sin(t*20),-70-i*16),(216+i*36+8*math.sin(t*20),0),(200+i*36+8*math.sin(t*20),70+i*16)],9,YEL) for i in range(3)]
def dchair(x,y,k,q='DETLIE'):
    with at(x,y,k): [tube([(-a*130,-200),(a*130,0)],20,(206,150,96),7.5) for a in(-1,1)]; [tube([(a*140,-210),(a*140,-430)],18,(206,150,96),7) for a in(-1,1)]; shp(rr(-150,-226,300,40,8),(50,110,130),8,.1); shp(rr(-156,-430,312,110,8),(50,110,130),8,.08); text(q,0,-352,70,WH,'head',mw=270)
def spotl(x,y,k,a=30,on=True,flip=1,L=900):
    with at(x,y,k,0,k*flip): tube([(0,0),(0,-380)],18,(110,110,130),7); [tube([(0,-90),(e*90,0)],14,(110,110,130),6) for e in(-1,1)]; G.c.save(); G.c.translate(0,-400); G.c.rotate(a); on and G.c.drawPath(poly((60,-50),(L,-260),(L,260),(60,50)),P((255,240,170),96)); shp(rr(-90,-62,150,124,26),(80,82,104),8.5,.14); shp(ell(62,0,22,62),(255,240,180) if on else (160,170,190),7.5,.0); [line([(-70+i*34,-60),(-70+i*34,-80)],8) for i in range(3)]; G.c.restore()
def seat(x,y,k,col=(206,66,80)):
    with at(x,y,k): shp(sm([(-80,0),(-88,-130),(-70,-196),(0,-212),(70,-196),(88,-130),(80,0)]),col,8,.14); shp(rr(-94,-70,188,66,22),dk(col,1.14),8,.12); [shp(rr(e*96-16,-104,32,104,12),(120,64,70),7,.1) for e in(-1,1)]
def steamr(x,y,k,t=0):
    with at(x,y,k): shp(rr(-60,-250,230,120,10),(250,186,60),8.5,.12); shp(rr(-40,-420,190,24,8),(206,80,70),8,.1); [line([(a,-400),(a,-250)],12) for a in(-24,134)]; tube([(200,-240),(200,-360)],26,(90,86,104),7.5); [G.c.drawCircle(200-60*u,-380-120*u,16+34*u,P((240,236,230),200*(1-u))) for i in range(3) for u in [(t*.7+i/3)%1]]; shp(ell(-20,-92,92,92),(110,110,130),9,.12); shp(ell(-20,-92,30,30),(250,186,60),7,.1); shp(ell(230,-84,84,84),(130,130,150),9,.12); [line([(a0+r_*.3*math.cos(t*3+i*1.57),b0+r_*.3*math.sin(t*3+i*1.57)),(a0+r_*.84*math.cos(t*3+i*1.57),b0+r_*.84*math.sin(t*3+i*1.57))],6) for a0,b0,r_ in((-20,-92,92),(230,-84,84)) for i in range(4)]; line([(150,-180),(230,-180),(230,-100)],14)
def camf(x,y,k,t=0):
    """film camera on legs, lens to the right"""
    with at(x,y,k): [tube([(0,-300),(a,0)],16,(206,150,96),6.5) for a in(-110,10,110)]; shp(rr(-110,-430,220,130,12),(70,72,94),8.5,.12); [(shp(ell(a,-486,66,66),(90,92,116),8,.12),[G.c.drawCircle(a+34*math.cos(t*3+i*2.09),-486+34*math.sin(t*3+i*2.09),13,P((50,50,66))) for i in range(3)]) for a in(-66,66)]; shp(rr(108,-404,70,70,8),(110,112,136),7.5,.1); shp(ell(180,-369,14,38),(170,222,238),6.5,.0)
def oscar(x,y,k):
    """a plain gold cup, not the real statue"""
    with at(x,y,k): shp(rr(-60,-30,120,34,5),(90,64,60),7.5,.1); tube([(0,-34),(0,-90)],24,GOLD,7.5); [G.c.drawPath(sm([(e*70,-220),(e*126,-210),(e*110,-150),(e*50,-130)],False),LN(22)) or G.c.drawPath(sm([(e*70,-220),(e*126,-210),(e*110,-150),(e*50,-130)],False),LN(10,GOLD)) for e in(-1,1)]; shp(sm([(-80,-250),(-70,-150),(0,-84),(70,-150),(80,-250)]),GOLD,8.5,.16,True); star(0,-180,34,WH,5)
def ruler(x,y,w,q): shp(rr(x-w/2,y-34,w,68,6),(255,214,110),8,.05); [line([(x-w/2+w*i/12,y-32),(x-w/2+w*i/12,y-(4 if i%3==0 else 16))],5) for i in range(1,12)]
# ------------------------------------------------------------ places: aerial view
def ISO(): return X((960,560,1.),(540,1000,.92))
def iso(u,v,h=0): cx,cy,k=ISO(); return cx+(u*.98+v*.40)*k,cy+(-u*.16+v*.62)*k-h*k
def ipoly(Q,col,lw=6,sh=0,h=0): shp(poly(*[iso(u,v,h) for u,v in Q]),col,lw,sh)
def ih(u,v,w,d,h,col,roof,lw=5):
    """little house in the aerial view"""
    A=[(u,v),(u+w,v),(u+w,v+d),(u,v+d)]; G.c.drawPath(poly(iso(u+w,v),iso(u+w+h*.9,v+h*.5),iso(u+w+h*.9,v+d+h*.5),iso(u+w,v+d)),P((40,50,60),70)); f=lambda *q:poly(*[iso(*z) for z in q]); shp(f((u,v+d),(u+w,v+d),(u+w,v+d,h),(u,v+d,h)),col,lw,0); shp(f((u+w,v),(u+w,v+d),(u+w,v+d,h),(u+w,v+d/2,h*1.9),(u+w,v,h)),dk(col,.82),lw,0); shp(f((u-3,v+d+3,h),(u+w+3,v+d+3,h),(u+w+3,v+d/2,h*2.),(u-3,v+d/2,h*2.)),roof,lw,0); shp(f((u-3,v-3,h),(u+w+3,v-3,h),(u+w+3,v+d/2,h*2.),(u-3,v+d/2,h*2.)),dk(roof,.8),lw,0); G.c.drawPath(f((u+w*.4,v+d),(u+w*.6,v+d),(u+w*.6,v+d,h*.7),(u+w*.4,v+d,h*.7)),P((110,70,70)))
def itree(u,v,r_,col=(84,146,84),lw=5): x,y=iso(u,v); k=ISO()[2]; G.c.drawOval(R(x-r_*.2*k,y-r_*.3*k,r_*2.2*k,r_*1.0*k),P((40,50,60),70)); shp(ell(x,y-r_*.8*k,r_*k,r_*.94*k),col,lw,.18)
RF=(-430,-330,860,560)   # the roof in aerial units: u, v, w, d
def _town(u0,v0,w,d,seed,fake=False):
    r=rng(seed); J=[]; st=150; sv=140
    for v in np.arange(v0+20,v0+d-70,sv):
        for u in np.arange(u0+20,u0+w-80,st*.62): J.append((v+r.uniform(0,10),u+r.uniform(0,14),r.random(),r.integers(5),r.integers(3)))
    for v,u,q,c_,tq in sorted(J): 
        if q<.66: ih(u,v,54,40,20,HP[c_][0],HP[c_][1],4.5)
        else: itree(u+26,v+24,25,((84,146,84),(110,164,84),(70,130,94))[tq],4.5)
        itree(u+74,v+34,14,(96,154,84),4)
def _ground():
    G.c.drawRect(R(-40,-40,G.W+80,G.H+80),P((146,186,104))); 
    for v in np.arange(-1500,1500,140): ipoly([(-2200,v-20),(2200,v-20),(2200,v+4),(-2200,v+4)],(214,206,190),3.5)
    for u in np.arange(-2100,2100,310): ipoly([(u-14,-1500),(u+14,-1500),(u+14,1500),(u-14,1500)],(214,206,190),3.5)
def _river(): ipoly([(-2400,-1600),(-1000,-1600),(-700,-600),(-720,0),(-640,500),(-900,1600),(-2400,1600)],(84,164,196),7); [line([iso(u,v),iso(u+60,v+4)],6,(220,242,248)) for u,v in((-900,-300),(-1000,100),(-860,300),(-960,-700),(-820,620),(-1100,420),(-800,-100))]
def _field(painted=False):
    ipoly([(520,-1500),(1000,-1500),(1000,1600),(520,1600)],(176,196,120),6); ipoly([(680,-1500),(830,-1500),(830,1600),(680,1600)],(150,150,166),6); 
    if painted: [ipoly([(520,v-20),(1000,v-20),(1000,v+4),(520,v+4)],(214,206,190),3) for v in np.arange(-1500,1500,140)]; [ipoly([(u,v),(u+60,v),(u+60,v+44),(u,v+44)],((226,140,110),(140,176,110),(130,150,180))[i%3],3) for i,(u,v) in enumerate([(a,b) for b in np.arange(-1480,1500,140) for a in(560,690,780,900)])]
    else: [ipoly([(750,v),(760,v),(760,v+70),(750,v+70)],WH,0) for v in np.arange(-1500,1500,150)]
def p_airb():
    """before: a giant bare box next to the airfield"""
    _ground(); _town(-700,-1300,1160,860,3); _town(-560,330,1020,900,5); _river(); _field(); u,v,w,d=RF; G.c.drawPath(poly(iso(u+w,v),iso(u+w+70,v+40),iso(u+w+70,v+d+40),iso(u+30,v+d+50),iso(u,v+d)),P((40,50,60),80))
    f=lambda *q:poly(*[iso(*z) for z in q]); H=70; shp(f((u,v+d),(u+w,v+d),(u+w,v+d,H),(u,v+d,H)),(214,196,176),8,0); shp(f((u+w,v),(u+w,v+d),(u+w,v+d,H),(u+w,v,H)),(170,152,150),8,0); shp(f((u,v,H),(u+w,v,H),(u+w,v+d,H),(u,v+d,H)),(196,196,204),9,0)
    for i in range(7): a=u+40+i*116; shp(f((a,v+30,H+14),(a+46,v+30,H+14),(a+46,v+d-30,H+14),(a,v+d-30,H+14)),(226,228,232),6,0); shp(f((a,v+d-30,H+14),(a+46,v+d-30,H+14),(a+46,v+d-30,H),(a,v+d-30,H)),(150,176,196),5,0)
    for i in range(6): a=u+30+i*136; shp(f((a,v+d,0),(a+96,v+d,0),(a+96,v+d,50),(a,v+d,50)),(120,150,176),5.5,0)
def p_air():
    """after: a nice little neighborhood"""
    _ground(); _town(-700,-1300,1160,860,3); _town(-560,360,1020,900,5); _river(); _field(True); u,v,w,d=RF; ipoly([(u,v),(u+w,v),(u+w,v+d),(u,v+d)],(150,190,106),0); [ipoly([(u,a-20),(u+w,a-20),(u+w,a+4),(u,a+4)],(214,206,190),3.5) for a in(-280,-140,0,140)]; [ipoly([(a-14,v),(a+14,v),(a+14,v+d),(a-14,v+d)],(214,206,190),3.5) for a in(-240,70)]; _town(u,v-10,w,d+40,9)
# ------------------------------------------------------------ places: on the ground
SKY=((150,214,232),(214,238,226)); LAWN=(132,172,92)
def hills_(y,c1=(126,170,170),c2=(96,150,120)): 
    shp(poly((G.W*.58,y),(G.W*.72,y-X(250,260)),(G.W*.77,y-X(276,284)),(G.W*.82,y-X(250,260)),(G.W*1.0,y)),(190,206,230),6,.08); shp(sm([(G.W*.66,y-X(150,164)),(G.W*.72,y-X(250,260)),(G.W*.77,y-X(276,284)),(G.W*.82,y-X(250,260)),(G.W*.89,y-X(140,150)),(G.W*.84,y-X(170,180)),(G.W*.80,y-X(130,140)),(G.W*.76,y-X(176,186)),(G.W*.71,y-X(130,140))]),WH,0,0)
    shp(sm([(-60,y+40),(-60,y-60),(G.W*.18,y-X(120,110)),(G.W*.40,y-50),(G.W*.62,y-X(90,84)),(G.W*.84,y-40),(G.W+60,y-X(100,90)),(G.W+60,y+40)]),c1,6,.05); r=rng(8); [shp(poly((x-16,y+6),(x,y-54-a),(x+16,y+6)),c2,4.5,.1) for x,a in zip(np.arange(-10,G.W+30,X(34,30)),r.uniform(0,26,80))]
def weave(y,col=LAWN): 
    """a lawn made of green burlap: you can see the threads and the seams"""
    G.c.drawRect(R(-20,y,G.W+40,G.H),P(col)); line([(-20,y),(G.W+20,y)],7); [G.c.drawLine(-20,a,G.W+20,a+6,LN(2.5,dk(col,.86),150)) for a in np.arange(y+14,G.H+20,15)]; [G.c.drawLine(G.W/2+(x-G.W/2)*.5,y,G.W/2+(x-G.W/2)*1.5,G.H+20,LN(2.5,dk(col,.88),130)) for x in np.arange(-G.W*.6,G.W*1.6,26)]
    for x in(.12,.48,.86): a,b=G.W/2+(x-.5)*G.W*.7,G.W/2+(x-.5)*G.W*1.5; line([(a,y),(b,G.H+10)],6,dk(col,.62)); [line([(lerp(a,b,u)-13,lerp(y,G.H,u)-8),(lerp(a,b,u)+13,lerp(y,G.H,u)+8)],5,PAP) for u in np.linspace(.06,.98,14)]
def p_roof():
    """up on the roof, in the fake town"""
    grad(SKY,0,G.H*.5); y=G.H*X(.50,.44); cloud(G.W*.22,y*.40,X(1.1,.9),seed=3); cloud(G.W*.80,y*.26,X(.8,.6),seed=6); hills_(y); weave(y)
    [ftree(x*G.W,y+18,X(.44,.38),0,i+1,6) for i,x in enumerate((.02,.25,.47,.70,.94))]; [hsi(x*G.W,y+30,X(.66,.52),i+1) for i,x in enumerate((.13,.36,.585,.82))]
    yy=y+X(40,40); shp(poly((-20,yy),(G.W+20,yy),(G.W+20,yy+X(56,64)),(-20,yy+X(56,64))),(190,184,178),6.5,0); [shp(rr(a,yy+X(22,26),60,9,2),PAP,0,0) for a in np.arange(0,G.W,130)]
def p_roof2():
    """roof, empty stage before the town: flat gray, vents, edge"""
    grad(SKY,0,G.H*.5); y=G.H*X(.50,.44); cloud(G.W*.30,y*.44,X(1.0,.8),seed=4); hills_(y); G.c.drawRect(R(-20,y,G.W+40,G.H),P((190,192,202))); line([(-20,y),(G.W+20,y)],8); [line([(G.W/2+i*X(150,110),y),(G.W/2+i*X(420,300),G.H+20)],5,(150,150,166)) for i in range(-9,10)]; [line([(-20,y+a),(G.W+20,y+a)],5,(150,150,166)) for a in(X(50,60),X(140,170),X(280,350),X(470,620))]; [(shp(rr(x*G.W-34,y-X(56,50),68,X(70,64),6),(214,216,224),7,.12),shp(sm([(x*G.W-56,y-X(50,44)),(x*G.W,y-X(104,96)),(x*G.W+56,y-X(50,44))]),(170,176,190),7,.1)) for x in(.10,.44,.90)]
def _truss(y,n,col=(110,126,140)): 
    w=G.W/n; line([(-20,y),(G.W+20,y)],16); line([(-20,y),(G.W+20,y)],8,col); line([(-20,y+X(80,90)),(G.W+20,y+X(80,90))],16); line([(-20,y+X(80,90)),(G.W+20,y+X(80,90))],8,col); [(line([(i*w,y),((i+.5)*w,y+X(80,90)),],9,dk(col,.7)),line([((i+.5)*w,y+X(80,90)),((i+1)*w,y)],9,dk(col,.7))) for i in range(-1,n+1)]
def p_fact():
    """inside Plant 2"""
    grad([(70,116,126),(150,186,176)],0,G.H*.7); y=G.H*X(.62,.60)
    for i in range(X(7,4)): a=i*X(290,290)+30; shp(rr(a,y-X(330,420),X(220,210),X(210,280),4),(64,70,90),7,0); [line([(a+j*X(55,52),y-X(330,420)),(a+j*X(55,52),y-X(120,140))],5,(110,126,140)) for j in range(1,4)]; line([(a,y-X(226,280)),(a+X(220,210),y-X(226,280))],5,(110,126,140))
    _truss(X(40,150),X(12,7)); _truss(X(200,420),X(10,6),(130,146,156)); [ (line([(x*G.W,X(120,240)),(x*G.W,X(210,420))],6),glow(x*G.W,X(250,470),X(190,190),(255,240,180),150),shp(poly((x*G.W-54,X(250,466)),(x*G.W-20,X(206,420)),(x*G.W+20,X(206,420)),(x*G.W+54,X(250,466))),(60,110,100),7,.1)) for x in X((.16,.5,.84),(.24,.76))]
    G.c.drawRect(R(-20,y,G.W+40,G.H),P((206,176,130))); line([(-20,y),(G.W+20,y)],8); [line([(G.W/2+i*X(170,130),y),(G.W/2+i*X(430,330),G.H+20)],5,(170,136,100)) for i in range(-8,9)]; [line([(G.W/2+e*X(520,300),y),(G.W/2+e*X(1100,700),G.H+20)],14,YEL) for e in(-1,1)]
def p_cut():
    """cut in half: a quiet town on top, a bomber factory below. ground line of the town = CY"""
    grad(SKY,0,CY()); y=CY(); cloud(G.W*.2,y*.28,X(1.,.8),seed=3); cloud(G.W*.76,y*.40,X(.8,.7),seed=5); hills_(y-X(0,0)); G.c.drawRect(R(-20,y-4,G.W+40,X(40,44)),P(LAWN)); [ftree(x*G.W,y+6,X(.52,.50),0,i+1,6) for i,x in enumerate(X((.04,.235,.43,.62,.80,.97),(.05,.50,.96)))]; [hsi(x*G.W,y+8,X(.76,.78),i) for i,x in enumerate(X((.135,.33,.525,.71,.89),(.27,.74)))]
    line([(-20,y+8),(G.W+20,y+8)],9); G.c.drawRect(R(-20,y+X(36,40),G.W+40,G.H),P((58,86,104))); yb=G.H*X(.90,.80); grad_=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y),(0,yb)],[skia.Color(74,110,122),skia.Color(160,186,164)])); G.c.drawRect(R(-20,y+X(36,40),G.W+40,yb-y),grad_); shp(rr(-30,y+X(24,28),G.W+60,X(26,30),2),(206,154,104),8,0); _truss(y+X(66,76),X(14,7)); [glow(x*G.W,y+X(200,240),X(170,190),(255,240,170),150) for x in X((.14,.38,.62,.86),(.25,.75))]; [shp(poly((x*G.W-44,y+X(200,236)),(x*G.W-16,y+X(160,190)),(x*G.W+16,y+X(160,190)),(x*G.W+44,y+X(200,236))),(60,110,100),6.5,.1) for x in X((.14,.38,.62,.86),(.25,.75))]; G.c.drawRect(R(-20,yb,G.W+40,G.H),P((206,176,130))); line([(-20,yb),(G.W+20,yb)],9)
CY=lambda:X(450,760)
def plantb(x,y,w,h,q='PLANT 2',doors=4,open_=()):
    """the factory from the ground"""
    shp(rr(x-w/2,y-h,w,h,3),(226,206,176),9,.03); shp(rr(x-w/2-14,y-h-26,w+28,40,4),(190,160,140),8,.06); n=int(w//54); [shp(rr(x-w/2+22+i*(w-44)/n,y-h+38,(w-44)/n-8,h*.20,2),(130,190,206),4.5,0) for i in range(n)]; text(q,x,y-h*.48,h*.22,(190,64,60),'head'); dw=(w-60)/doors
    for i in range(doors): a=x-w/2+30+i*dw; shp(rr(a+8,y-h*.42,dw-16,h*.42,3),(64,70,90) if i in open_ else (120,156,170),8,0); i not in open_ and [line([(a+8+j*(dw-16)/4,y-h*.42),(a+8+j*(dw-16)/4,y)],5,(80,110,130)) for j in range(1,4)]
def p_ext(pl=True):
    grad(SKY,0,G.H*.6); y=G.H*X(.66,.60); cloud(G.W*.16,X(160,420),X(1.1,.9),seed=3); cloud(G.W*.84,X(120,540),X(.9,.8),seed=6); hills_(y-20); G.c.drawRect(R(-20,y,G.W+40,G.H),P((196,190,196))); line([(-20,y),(G.W+20,y)],8); [line([(G.W/2+i*X(200,150),y),(G.W/2+i*X(480,360),G.H+20)],5,(160,154,166)) for i in range(-7,8)]; pl and plantb(G.W/2,y+10,X(1560,980),X(400,440),doors=X(6,3),open_=X((2,3),(1,)))
def p_extt():
    """same place, with the town on top"""
    p_ext(); y=G.H*X(.66,.60)+10-X(400,440)-24; [ftree(G.W/2+x,y+6,X(.44,.42),0,i+1,6) for i,x in enumerate(X((-720,-380,-60,270,610),(-400,0,420)))]; [hsi(G.W/2+x,y+8,X(.60,.60),i) for i,x in enumerate(X((-550,-210,110,440,720),(-210,215)))]
def p_mgm():
    """a sound stage in Hollywood"""
    grad([(92,70,110),(140,100,130)],0,G.H*.7); y=G.H*X(.68,.62); [line([(a,0),(a,y)],5,(74,54,92)) for a in np.arange(0,G.W,X(70,60))]; line([(-20,X(90,200)),(G.W+20,X(90,200))],20); line([(-20,X(90,200)),(G.W+20,X(90,200))],11,(150,150,170)); [(line([(x*G.W,X(90,200)),(x*G.W,X(140,260))],9),shp(rr(x*G.W-44,X(140,260),88,70,16),(70,72,94),8,.12),shp(ell(x*G.W,X(212,332),40,12),(255,240,180),6,0),glow(x*G.W,X(300,440),X(150,140),(255,236,170),110)) for x in X((.1,.3,.7,.9),(.2,.8))]
    w,h=X((980,470),(820,620)); a,b=G.W/2-w/2,y-h-X(6,10); shp(rr(a-26,b-26,w+52,h+40,6),(206,150,96),9,.06); c=G.c; c.save(); c.clipRect(R(a,b,w,h)); c.drawRect(R(a,b,w,h),P((255,206,150))); shp(ell(a+w*.72,b+h*.34,h*.16,h*.16),(255,240,190),6,0); [shp(sm([(a-40+i*w*.3,b+h),(a+w*.04+i*w*.3,b+h*(.62-.1*(i%2))),(a+w*.22+i*w*.3,b+h*(.56-.12*(i%2))),(a+w*.42+i*w*.3,b+h)]),q,6,.08) for i,q in enumerate(((240,150,110),(214,110,110),(170,90,120)))]; c.restore(); ink(rr(a,b,w,h,3),8); floor(y,(196,136,96))
def p_army():
    G.c.drawPaint(P((206,196,150))); y=G.H*X(.72,.66); [G.c.drawRect(R(a,0,X(60,50),y),P((196,186,140))) for a in np.arange(0,G.W,X(120,100))]; a,b,w,h=X((560,130,800,500),(150,470,780,560)); shp(rr(a-20,b-20,w+40,h+40,6),(150,104,70),9,.06); shp(rr(a,b,w,h,3),(170,210,216),7,0); c=G.c; c.save(); c.clipRect(R(a,b,w,h)); shp(sm([(a+w*.52,b-20),(a+w*.46,b+h*.18),(a+w*.56,b+h*.34),(a+w*.50,b+h*.6),(a+w*.58,b+h+30),(a+w+30,b+h+30),(a+w+30,b-20)]),(236,214,150),7,0); shp(sm([(a+w*.60,b+h*.12),(a+w*.56,b+h*.3),(a+w*.62,b+h*.44),(a+w*.66,b+h*.2)]),(170,210,216),5,0); c.restore(); ink(rr(a,b,w,h,3),8); [line([(a+w*.68-22*e,b+h*.34-22),(a+w*.68+22*e,b+h*.34+22)],14,(214,50,56)) for e in(-1,1)]; text('SEATTLE',a+w*.82,b+h*.38,X(50,48),IN,'head'); floor(y,(170,116,84))
def p_field():
    """the airfield with streets and lawns painted over it"""
    grad(SKY,0,G.H*.5); y=G.H*X(.48,.44); cloud(G.W*.24,y*.36,X(1.1,.9),seed=3); cloud(G.W*.74,y*.28,X(.8,.7),seed=7); hills_(y); G.c.drawRect(R(-20,y,G.W+40,G.H),P((176,178,190))); line([(-20,y),(G.W+20,y)],8)
    def q(u0,u1,v0,v1,col,lw=5): f=lambda u,v:(G.W/2+(u-.5)*G.W*(1.0+1.5*v),y+(G.H-y+20)*v); shp(poly(f(u0,v0),f(u1,v0),f(u1,v1),f(u0,v1)),col,lw,0)
    r=rng(4)
    for v0,v1 in((.02,.10),(.17,.31),(.42,.64),(.78,1.02)):
        for i,u in enumerate(np.arange(-.6,1.6,.27)): q(u,u+.21,v0,v1,(140,182,98),4); q(u+.03,u+.11,v0+(v1-v0)*.2,v1-(v1-v0)*.25,HP[(i+int(v0*50))%5][1],4)
def p_coast():
    """December 1941: dusk, searchlights, an empty ocean"""
    grad([(70,66,120),(206,130,140),(250,190,140)],0,G.H*.62); y=G.H*X(.62,.58); [G.c.drawCircle(x*G.W,z*y*.5,4,P(WH,200)) for x,z in zip(rng(3).random(40),rng(4).random(40))]; G.c.drawRect(R(-20,y,G.W+40,G.H),P((62,92,140))); line([(-20,y),(G.W+20,y)],6); [line([(a,b),(a+60,b+3)],5,(206,170,180)) for a,b in zip(rng(6).uniform(0,G.W,24),rng(7).uniform(y+20,G.H*.86,24))]; shp(sm([(-40,G.H+30),(-40,G.H*.80),(G.W*.2,G.H*.78),(G.W*.5,G.H*.86),(G.W*.8,G.H*.84),(G.W+40,G.H*.90),(G.W+40,G.H+30)]),(74,66,90),8,.05)
def hosp(x,y,k):
    with at(x,y,k): shp(rr(-520,-420,1040,420,6),(250,236,210),9,.04); shp(rr(-180,-520,360,520,6),(255,246,226),9,.05); [shp(rr(-480+i*100,-360+j*130,70,84,4),(130,200,220),6.5,0) for i in(0,1,2,7,8,9) for j in(0,1,2)]; [shp(rr(-140+i*100,-400,80,84,4),(130,200,220),6.5,0) for i in range(3)]; shp(rr(-90,-210,180,210,6),(226,110,90),8.5,.05); line([(0,-204),(0,0)],7); [shp(rr(e*46-26,-176,52,90,4),(170,222,238),6,0) for e in(-1,1)]; shp(rr(-150,-250,300,36,8),(70,150,150),8,.08); heart(0,-462,.9)
def p_hosp():
    grad([(140,208,240),(226,244,230)],0,G.H*.6); y=G.H*X(.74,.66); cloud(G.W*.16,X(180,460),X(1.2,1.),seed=3); cloud(G.W*.86,X(140,560),X(1.,.8),seed=6); hills_(y-30); PG.grass(y-10,(132,190,96)); hosp(G.W/2,y+10,X(1.10,.84)); shp(poly((G.W/2-X(90,76),y+10),(G.W/2+X(90,76),y+10),(G.W/2+X(330,300),G.H+20),(G.W/2-X(330,300),G.H+20)),(236,222,196),7,0); [PG.tree(x*G.W,y+X(40,70),X(1.0,.9),fir=False) for x in X((.07,.93),(.02,.98))]
def p_curt():
    """red curtain: the critic's place"""
    G.c.drawPaint(P((150,36,56))); y=G.H*X(.80,.76); w=X(120,108)
    for i,a in enumerate(np.arange(-w,G.W+w,w)): shp(sm([(a,-30),(a+w*.5,-10),(a+w,-30),(a+w*1.02,y*.5),(a+w,y+10),(a+w*.5,y+22),(a,y+10),(a-w*.02,y*.5)]),(206,52,70) if i%2 else (190,44,64),6,.10)
    for i,a in enumerate(np.arange(0,G.W,X(240,216))): shp(sm([(a-10,-40),(a+X(250,226),-40),(a+X(226,204),X(70,120)),(a+X(120,108),X(112,176)),(a+X(14,12),X(70,120))]),(226,70,84),7.5,.12); line([(a,X(60,110)),(a+X(120,108),X(118,184)),(a+X(240,216),X(60,110))],10,GOLD)
    G.c.drawRect(R(-20,y,G.W+40,G.H),P((206,150,96))); line([(-20,y),(G.W+20,y)],9); [line([(G.W/2+i*X(150,110),y),(G.W/2+i*X(260,200),G.H+10)],5,(160,106,72)) for i in range(-9,10)]
def p_seats():
    """an empty theater, seen from the stage"""
    G.c.drawPaint(P((70,44,84))); glow(G.W*.5,G.H*.30,X(700,760),(170,110,150),170); [shp(rr(x*G.W-X(80,70),X(90,330),X(160,140),X(170,200),10),(120,74,110),7,.08) for x in(.12,.88)]; n=5
    for j in range(n): y=G.H*X(.50,.46)+j*X(130,180); k=X(.62,.60)+.13*j; w=k*220; m=int(G.W/w)+3; G.c.drawRect(R(-20,y-4,G.W+40,300),P(mix((84,54,92),(110,70,100),j/n))); [seat(G.W/2+(i-(m-1)/2)*w+(w/2 if j%2 else 0),y,k,mix((150,48,76),(214,70,84),j/n)) for i in range(m)]
def p_spt(a,b):
    """flat colour with two soft stage lights"""
    def f():
        G.c.drawPaint(P(a)); r=rng(4); [G.c.drawPath(poly((G.W*x0,-40),(G.W*x0-X(420,330),G.H+40),(G.W*x0+X(420,330),G.H+40)),P(b,110)) for x0 in(.16,.84)]; G.c.drawOval(R(G.W*.08,G.H*X(.70,.72),G.W*.84,G.H*X(.34,.22)),P(mix(a,b,.9))); [G.c.drawCircle(x*G.W,y*G.H,z,P(b,150)) for x,y,z in zip(r.random(26),r.random(26),r.uniform(4,12,26))]
    return f
def p_print():
    """front porch on a summer morning"""
    grad([(150,214,236),(240,236,206)],0,G.H*.6); y=G.H*X(.70,.64); cloud(G.W*.2,X(170,460),X(1.,.8),seed=5); [NP.house(x,y+6,X(330,300),X(360,400),q,i) for i,(x,q) in enumerate(X(((60,(240,206,150)),(470,(180,210,214)),(1130,(246,180,160)),(1540,(206,220,170))),((20,(240,206,150)),(380,(180,210,214)),(740,(246,180,160)))))]; PG.grass(y,(140,190,100)); shp(poly((-20,y+X(90,120)),(G.W+20,y+X(90,120)),(G.W+20,y+X(220,330)),(-20,y+X(220,330))),(226,214,196),7,0); [line([(a,y+X(90,120)),(a-40,y+X(220,330))],5,(190,176,160)) for a in np.arange(0,G.W+60,190)]
PL.update(extn=lambda:p_ext(False),air=p_air,airb=p_airb,roof=p_roof,roof2=p_roof2,fact=p_fact,cut=p_cut,ext=p_ext,extt=p_extt,mgm=p_mgm,army=p_army,tfield=p_field,coast=p_coast,hosp=p_hosp,curt=p_curt,seats=p_seats,porch=p_print,st=p_spt((36,150,156),(110,206,196)),so=p_spt((240,140,70),(255,196,110)),sp=p_spt((214,84,120),(250,150,170)),sb=p_spt((60,110,190),(120,176,236)),sg=p_spt((96,160,90),(160,210,120)),sv=p_spt((110,80,160),(170,136,214)))
MYP=['air','airb','roof','roof2','fact','cut','ext','extt','mgm','army','tfield','coast','hosp','curt','seats','porch','st','so','sp','sb','sg','sv']
if __name__=='__main__':
    what=sys.argv[1]
    if what=='pl':
        for W,H in((1920,1080),(1080,1920)):
            G.W,G.H=W,H; T=[]
            for n in (sys.argv[2:] or MYP): A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4,H//4) if W>H else (W//6,H//6),interpolation=cv2.INTER_AREA))
            n=4 if W>H else 11
            while len(T)%n: T.append(T[0]*0)
            cv2.imwrite(f'/tmp/pl_{"h" if W>H else "v"}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),cv2.COLOR_RGB2BGR))
    else:
        W,H=3000,2900; G.W,G.H=1920,1080; A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(250,240,216)); K=['det','cap','vero','major','dot','wk1','wk2','wk3','reader','nurse','kid1','kid2']
        [man(k,150+(i%8)*370,700+(i//8)*740,.66,1.3,mth=('smile','grin','flat','smirk')[i%4],yaw=(.3,0,-.3)[i%3]) for i,k in enumerate(K)]
        gull(1700,1440,.9,.3); gull(2050,1440,.9,.5,wing=1.,mth='o',eyes=1.3); gull(2500,1440,.7,.4,fly=True,mth='smile',look=(.5,0)); stars(2700,1180,.5,2)
        [hsi(200+i*330,1800,.8,i) for i in range(4)]; ftree(1500,1800,.8); ftree(1780,1800,.8,bare=True); fcar(2100,1800,.8); sgn(2450,1900,.7); chick(2700,1800,.8); chick(2860,1800,.8,0,True)
        b17(520,2250,.9,.3); b17f(1500,2250,.8); b17t(2300,2050,.6); spy(2700,2050,.7); bucket(2100,2280,.7); roll(2280,2280,.6); roll(2420,2280,.6,mesh=True)
        clapb(220,2580,.7,-4,20); mega(520,2600,0,.8,1,.2); dchair(820,2750,.7); spotl(1060,2780,.7,-10,True,1,300); seat(1400,2780,.9); steamr(1700,2780,.7); camf(2100,2780,.7); oscar(2400,2780,.9); fea(2600,2700,1.5); ruler(2780,2760,300,'')
        cv2.imwrite('/tmp/props.jpg',cv2.resize(cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR),(2000,1933),interpolation=cv2.INTER_AREA))
