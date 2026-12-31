"""everything drawn new for W. Reginald Bray, London 1898-1932: people, his terrier, the things he mailed, bicycle, pillar box, places"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
_s=importlib.util.spec_from_file_location('norprops','/home/claude/ink/norton/props.py'); NP=importlib.util.module_from_spec(_s); _s.loader.exec_module(NP); BP,MP=NP.BP,NP.MP
man,d_coat,gown,bun,fringe,lash,glasses,confetti,hills,floor,window,star,h_side,h_bowler,h_boater,calen=NP.man,NP.d_coat,NP.gown,NP.bun,NP.fringe,NP.lash,NP.glasses,NP.confetti,NP.hills,NP.floor,NP.window,NP.star,NP.h_side,NP.h_bowler,NP.h_boater,NP.calen
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PK=(255,170,190); PAP=(250,240,212); GOLD=(255,204,70); BRED=(222,48,50); NAVY=(50,62,116); FOX=(206,112,58)
# ------------------------------------------------------------ hats, hair, clothes
def curls(rx,ry,cy,hc): [shp(sm([(q*rx*.86,cy-70),(q*rx*1.05,cy-74),(q*rx*1.10,cy-24),(q*rx*1.04,cy+22),(q*rx*.93,cy+30),(q*rx*.90,cy-14)]),hc,6.5,.12) for q in(-1,1)]
def h_flat(col=(150,122,92)):
    """a tweed cycling cap"""
    def f(rx,ry,cy,hy,fx,yaw,hc,t):
        curls(rx,ry,cy,hc); shp(sm([(fx*.4-60,hy+18),(fx*.4-20,hy+40),(fx*.4+30,hy+16),(fx*.4+70,hy+30),(fx*.4+40,hy-10),(fx*.4-40,hy-10)]),hc,6.5,.12); shp(sm([(-rx*1.02,hy+10),(-rx*1.16,hy-46),(-rx*.70,hy-104),(rx*.10,hy-116),(rx*.84,hy-92),(rx*1.12,hy-36),(rx*1.0,hy+12),(0,hy+20)]),col,7.5,.16); [line([(a*rx,hy-100+20*abs(a)),(a*rx*1.2,hy+2)],4,dk(col,.78)) for a in(-.6,-.2,.2,.6)]; line([(-rx*1.0,hy-44),(0,hy-54),(rx*1.0,hy-44)],4,dk(col,.78)); shp(sm([(fx-rx*.72,hy+8),(fx,hy+20),(fx+rx*.72,hy+8),(fx+rx*.60,hy+44),(fx,hy+58),(fx-rx*.60,hy+44)]),dk(col,.86),7,.1); shp(ell(0,hy-112,15,10),dk(col,.8),5,.1)
    return f
def h_post(rx,ry,cy,hy,fx,yaw,hc,t):
    """postman's stiff cap, a peak in front, red piping, brass badge"""
    curls(rx*1.03,ry,cy+6,hc); shp(sm([(-rx*.94,hy+8),(-rx*.86,hy-90),(-rx*.62,hy-128),(rx*.62,hy-128),(rx*.86,hy-90),(rx*.94,hy+8),(0,hy+18)]),NAVY,7.5,.14); line([(-rx*.92,hy-10),(0,hy),(rx*.92,hy-10)],12,BRED); line([(-rx*.74,hy-116),(0,hy-108),(rx*.74,hy-116)],8,BRED); shp(ell(fx*.6,hy-58,30,32),GOLD,6,.16,True); text('GPO',fx*.6,hy-48,26,IN,'head'); shp(sm([(fx-rx*.78,hy+8),(fx,hy+18),(fx+rx*.78,hy+8),(fx+rx*.62,hy+48),(fx,hy+60),(fx-rx*.62,hy+48)]),(38,40,66),7,.12)
def walrus(col):
    def f(fx,ey,ex0,rx,ry,yaw,t):
        x,y=fx*1.2,ey+68; w=3*math.sin(t*3); shp(sm([(x,y-14),(x+50,y-18),(x+104,y+18),(x+118,y+64+w),(x+84,y+50),(x+40,y+52),(x,y+34),(x-40,y+52),(x-84,y+50),(x-118,y+64-w),(x-104,y+18),(x-50,y-18)]),col,6.5,.14); [line([(x+a,y+0),(x+a*1.35,y+34)],4,dk(col,.74)) for a in(-60,-28,28,60)]
    return f
def stache(col,k=1.): return lambda fx,ey,ex0,rx,ry,yaw,t:[shp(sm([(fx*1.2+q*2,ey+66),(fx*1.2+q*32*k,ey+62),(fx*1.2+q*66*k,ey+82),(fx*1.2+q*32*k,ey+84),(fx*1.2+q*2,ey+80)]),col,5,.0) for q in(-1,1)]
def both(*f): return lambda *a:[g(*a) for g in f]
def h_wbun(rx,ry,cy,hy,fx,yaw,hc,t): fringe(rx,ry,cy,hy,fx,hc); shp(ell(-fx*.2,hy-108,64,50),hc,7,.16,True); line([(-40-fx*.2,hy-104),(-fx*.2,hy-90),(40-fx*.2,hy-108)],4.5,dk(hc,.6))
def h_mum(rx,ry,cy,hy,fx,yaw,hc,t): bun(rx,ry,cy,yaw,hc,1.2); fringe(rx,ry,cy,hy,fx,hc); shp(sm([(-90,hy-52),(-60,hy-104),(0,hy-86),(60,hy-104),(90,hy-52),(0,hy-40)]),(252,248,240),6,.1)
def h_tril(rx,ry,cy,hy,fx,yaw,hc,t): curls(rx,ry,cy,hc); q=(116,110,124); shp(sm([(-rx*.84,hy+2),(-rx*.78,hy-100),(-rx*.40,hy-136),(0,hy-112),(rx*.40,hy-136),(rx*.78,hy-100),(rx*.84,hy+2)]),q,7.5,.14); line([(-rx*.83,hy-22),(0,hy-12),(rx*.83,hy-22)],28,(60,54,74)); shp(sm([(-rx*1.42,hy-20),(-rx*.8,hy+2),(0,hy+6),(rx*.8,hy+2),(rx*1.42,hy-20),(rx*1.1,hy+30),(0,hy+42),(-rx*1.1,hy+30)]),q,7.5,.14)
def h_santa(rx,ry,cy,hy,fx,yaw,hc,t):
    w=8*math.sin(t*2.2); shp(sm([(-rx*.92,hy+4),(-rx*.62,hy-110),(-rx*.1,hy-186),(rx*.66,hy-190),(rx*1.24,hy-96+w),(rx*1.30,hy-30+w),(rx*1.02,hy-70),(rx*.92,hy+4)]),(226,50,54),7.5,.14); shp(ell(rx*1.30,hy-4+w,40,38),(255,252,244),7,.14); shp(rr(-rx*1.08,hy-30,rx*2.16,64,32),(255,252,244),7.5,.12)
def d_tweed(col,knick=None,tie=(70,130,190)):
    def f(mx,sy,tw,hy,wd,yaw,t):
        if knick: shp(sm([(-60*wd-34,hy+0),(60*wd+34,hy+0),(62*wd+44,hy+120),(62*wd+30,hy+176),(16,hy+176),(0,hy+60),(-16,hy+176),(-62*wd-30,hy+176),(-62*wd-44,hy+120)]),knick,7.5,.12)
        shp(sm([(mx-tw*.84,sy+60),(mx-tw*.98,sy+170),(mx-tw*.92,hy+0),(mx-tw*1.02,hy+60),(mx,hy+70),(mx+tw*1.02,hy+60),(mx+tw*.92,hy+0),(mx+tw*.98,sy+170),(mx+tw*.84,sy+60),(mx,sy+30)]),col,7.5,.12); [line([(mx+q*tw*.46,sy+30),(mx+q*tw*.50,hy+58)],5,dk(col,.74)) for q in(-1,1)]; line([(mx,sy+100),(mx+3,hy+66)],5); [G.c.drawCircle(mx+16,sy+140+i*56,8,P((90,60,54))) for i in range(3)]; shp(rr(mx-tw*.94,hy-34,tw*1.88,28,6),dk(col,.8),6,.1)
        shp(poly((mx-50,sy-4),(mx,sy+104),(mx+50,sy-4)),(252,250,244),6,0); shp(poly((mx-13,sy+16),(mx+13,sy+16),(mx+18,sy+76),(mx,sy+98),(mx-18,sy+76)),tie,5.5,.1); [line([(mx-14,sy+40+i*20),(mx+14,sy+30+i*20)],6,(250,230,140)) for i in range(2)]; [shp(sm([(mx+q*16,sy-10),(mx+q*80,sy+14),(mx+q*66,sy+62),(mx+q*34,sy+100)]),dk(col,.86),6,.1) for q in(-1,1)]
    return f
def d_post(mx,sy,tw,hy,wd,yaw,t):
    shp(sm([(mx-tw*.84,sy+40),(mx-tw*.98,sy+170),(mx-tw*.94,hy+0),(mx-tw*1.08,hy+90),(mx,hy+100),(mx+tw*1.08,hy+90),(mx+tw*.94,hy+0),(mx+tw*.98,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),NAVY,7.5,.12); line([(mx+4,sy+40),(mx+6,hy+92)],9,BRED); line([(mx-tw*1.02,hy+76),(mx,hy+86),(mx+tw*1.02,hy+76)],9,BRED); [shp(ell(mx-22,sy+84+i*56,11,11),GOLD,5,.1) for i in range(4)]; shp(sm([(mx-50,sy-10),(mx+50,sy-10),(mx+46,sy+24),(mx,sy+34),(mx-46,sy+24)]),BRED,6,.1)
    shp(poly((mx+tw*.58,sy+10),(mx+tw*.82,sy+22),(mx-tw*.70,hy+20),(mx-tw*.92,hy-14)),(190,130,80),6,.05); shp(rr(mx-tw*1.36,hy-20,tw*.96,126,12),(206,146,92),7.5,.14); shp(sm([(mx-tw*1.38,hy-22),(mx-tw*.38,hy-22),(mx-tw*.42,hy+42),(mx-tw*.88,hy+62),(mx-tw*1.34,hy+42)]),(224,166,108),7,.1); shp(ell(mx-tw*.88,hy+44,11,11),GOLD,5,.1); [shp(rr(mx-tw*1.24+i*34,hy-54+7*(i%2),52,44,3),q,5,.03) for i,q in enumerate((PAP,(214,232,244)))]
def d_dad(mx,sy,tw,hy,wd,yaw,t): d_coat((110,74,86),(230,190,110),(120,60,70))(mx,sy,tw,hy,wd,yaw,t); line([(mx+20,sy+170),(mx+50,sy+194),(mx+86,sy+176)],6,GOLD)
def d_clerk(mx,sy,tw,hy,wd,yaw,t): sw=6*math.sin(t*2); shp(sm([(mx-tw*.70,hy-30),(mx+tw*.70,hy-30),(mx+tw*1.2,hy+140),(mx+tw*1.4+sw,hy+298),(mx+sw,hy+308),(mx-tw*1.4+sw,hy+298),(mx-tw*1.2,hy+140)]),(64,84,120),7.5,.1); shp(rr(mx-tw*.80,hy-46,tw*1.6,32,8),(48,50,74),6,.1); shp(sm([(mx-42,sy-12),(mx+42,sy-12),(mx+36,sy+22),(mx,sy+30),(mx-36,sy+22)]),(252,250,244),6,.1); shp(poly((mx-34,sy+30),(mx+34,sy+62),(mx+34,sy+30),(mx-34,sy+62)),(214,60,70),5.5,.1); [G.c.drawCircle(mx,sy+92+i*42,6,P((190,180,200))) for i in range(3)]
def d_santa(mx,sy,tw,hy,wd,yaw,t): R_=(226,50,54); shp(sm([(mx-tw*.84,sy+40),(mx-tw*1.04,sy+170),(mx-tw*1.10,hy+70),(mx,hy+86),(mx+tw*1.10,hy+70),(mx+tw*1.04,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),R_,7.5,.14); line([(mx,sy+30),(mx,hy+70)],40); line([(mx,sy+30),(mx,hy+70)],26,(255,252,244)); line([(mx-tw*1.06,hy+66),(mx,hy+80),(mx+tw*1.06,hy+66)],52); line([(mx-tw*1.06,hy+66),(mx,hy+80),(mx+tw*1.06,hy+66)],38,(255,252,244)); shp(rr(mx-tw*1.10,hy-44,tw*2.2,42,6),(54,44,54),7,.1); shp(rr(mx-32,hy-52,64,58,8),GOLD,6.5,.1)
def sbeard(fx,ey,ex0,rx,ry,yaw,t): x,y=fx*1.1,ey+62; W=(255,252,246); shp(sm([(x-rx*.98-fx*.2,y-50),(x-rx*.9,y+60),(x-rx*.5,y+150),(x,y+196),(x+rx*.5,y+150),(x+rx*.9,y+60),(x+rx*.98-fx*.2,y-50),(x+rx*.6,y+2),(x+40,y-4),(x-40,y-4),(x-rx*.6,y+2)]),W,7.5,.14); shp(ell(x,y+34,22,16),(150,44,54),5,0); shp(sm([(x,y-10),(x+46,y-18),(x+92,y+12),(x+40,y+24),(x,y+12),(x-40,y+24),(x-92,y+12),(x-46,y-18)]),W,6,.12)
TW=(196,150,92)
CAST=cast.CAST; CAST.update(
 reg=dict(sk=(252,208,172),top=TW,leg=(90,140,120),hair=(176,92,46),hat=h_flat(),nose='long',face=(.92,1.06),wide=.88,dress=d_tweed(TW,(168,124,78)),facefn=stache((156,78,40)),shoe=(120,70,48)),
 reg2=dict(sk=(248,200,166),top=(92,96,124),leg=(76,78,100),hair=(196,176,166),hat=h_tril,nose='long',face=(1.02,1.04),wide=1.24,dress=d_coat((92,96,124),(180,150,110),(200,70,70)),facefn=both(stache((168,146,136),1.1),glasses)),
 post=dict(sk=(246,184,146),top=NAVY,leg=(56,66,116),hair=(232,146,60),hat=h_post,nose='big',face=(1.12,.98),wide=1.14,dress=d_post,facefn=walrus((232,146,60))),
 post2=dict(sk=(240,184,154),top=NAVY,leg=(56,66,116),hair=(246,244,238),hat=h_post,nose='big',face=(1.12,.98),wide=1.2,dress=d_post,facefn=walrus((248,246,240))),
 clerk=dict(sk=(250,206,176),top=(250,246,238),leg=(64,84,120),hair=(98,60,50),hat=h_wbun,nose='button',face=(.98,1.02),wide=.84,dress=d_clerk,facefn=both(lash,glasses)),
 dad=dict(sk=(248,192,160),top=(110,74,86),leg=(90,84,100),hair=(214,204,200),hat=h_side,nose='round',face=(1.10,1.0),wide=1.22,dress=d_dad,facefn=walrus((224,216,210)),shoe=(190,70,70)),
 mum=dict(sk=(250,206,178),top=(170,130,200),leg=(170,130,200),hair=(150,112,96),hat=h_mum,nose='button',face=(1.06,1.0),wide=.96,dress=gown((170,130,200),(255,240,226)),facefn=both(lash,glasses)),
 pal=dict(sk=(240,186,146),top=(80,150,150),leg=(244,234,212),hair=(70,50,48),hat=h_boater,nose='round',face=(1.06,.98),wide=1.04,dress=d_coat((80,150,150),(255,250,236),(230,120,60))),
 santa=dict(sk=(252,200,172),top=(226,50,54),leg=(226,50,54),hair=(255,252,246),hat=h_santa,nose='round',face=(1.12,.98),wide=1.6,dress=d_santa,facefn=sbeard,shoe=(54,44,54)),
 star1=dict(sk=(244,192,152),top=(120,80,140),leg=(70,60,90),hair=(60,44,50),hat=NP.h_top,nose='long',face=(.9,1.1),wide=.9,dress=d_coat((120,80,140),(250,220,120))),
 star2=dict(sk=(206,146,108),top=(224,90,120),leg=(224,90,120),hair=(70,44,44),hat=h_wbun,nose='button',face=(1.,1.),wide=.86,dress=gown((224,90,120),(255,226,150)),facefn=lash),
 star3=dict(sk=(250,200,170),top=(96,130,84),leg=(96,130,84),hair=(240,236,230),hat=h_side,nose='big',face=(1.12,.96),wide=1.3,dress=d_coat((96,130,84),(240,230,200)),facefn=walrus((240,236,230))),
)
# ------------------------------------------------------------ the terrier
def dog(x,y,s,t,look=(0,0),mth='flat',walk=None,flip=False,eyes=1.,up=0.,brow=0.,nod=0.,tilt=0.,stampd=False,tag=None,wag=1.,seed=0,blink=None,sit=False):
    """Irish terrier. y = feet, faces right with the face to us, about 460 wide and 470 tall"""
    c=G.c; ph=t*2.4+seed; br=3*math.sin(ph); B=FOX; L_=(236,158,92); c.save(); c.translate(x,y); c.scale(s*(-1 if flip else 1),s); sun0=G.sun; G.sun=sun0*(-1 if flip else 1); hop=0 if walk is None else -12*abs(math.sin(walk*2*math.pi))
    w=24*math.sin(t*13)*wag; tube([(-178,-222+hop),(-206,-280+hop),(-200+w,-338+hop)],34,B,7)
    def leg(lx,o,far):
        p=2*math.pi*((walk or 0)+o); fx=0 if walk is None else 46*math.cos(p); fy=0 if walk is None else -28*max(0,-math.sin(p)); q=dk(B,.80) if far else B; a=[(lx,-150),(lx+fx*.4-(8 if lx<0 else 0),-80+fy*.5),(lx+fx,-22+fy)]; c.drawPath(sm(a,False),LN(62,IN)); c.drawPath(sm(a,False),LN(48,q)); shp(sm([(lx+fx-28,-2+fy),(lx+fx-26,-32+fy),(lx+fx+8,-38+fy),(lx+fx+40,-20+fy),(lx+fx+38,-2+fy)]),mix(q,L_,.6),6,.1)
    leg(-128,.5,True); leg(92,0.,True)
    shp(sm([(-196,-190+hop),(-176,-262+hop-br),(-70,-280+hop-br),(60,-290+hop-br),(136,-250+hop),(140,-160+hop),(80,-104+hop),(-20,-124+hop),(-130,-104+hop)]),B,8.5,.14,True); [line([(-120+i*44,-256+hop+6*(i%2)),(-132+i*44,-234+hop+6*(i%2))],5,dk(B,.7)) for i in range(5)]; [line([(-80+i*50,-160+hop),(-90+i*50,-136+hop)],5,dk(B,.7)) for i in range(4)]
    leg(-160,0.,False); leg(58,.5,False)
    shp(sm([(50,-300+hop),(150,-320+hop),(160,-250+hop),(90,-220+hop)]),(70,130,200),7,.1)
    c.save(); c.translate(116,-320+hop+br*.6); c.rotate(nod*14+tilt+2*math.sin(ph*.5))
    for e in(-1,1): shp(sm([(e*46,-100),(e*84,-128-up*10),(e*128,-90-up*6),(e*122,-34),(e*96,-44),(e*82,-70)]),dk(B,.82),7.5,.14)
    shp(sm([(-92,0),(-88,-76),(-40,-112),(40,-112),(88,-76),(92,0),(78,70),(50,112),(0,126),(-50,112),(-78,70)]),B,8.5,.12); [line([(a,-108),(a+6,-128)],6,dk(B,.8)) for a in(-20,2,22)]
    shp(sm([(-60,16),(-40,0),(0,-8),(40,0),(60,16),(70,70),(54,118),(26,104),(10,136),(-12,108),(-34,130),(-52,106),(-70,70)]),L_,7,.12)
    if mth in('o','bark'): shp(ell(0,72,22,26 if mth=='bark' else 16),(128,34,46),6,0)
    elif mth in('smile','grin'): line([(-40,58),(-20,76),(0,64),(20,76),(40,58)],7.5); mth=='grin' and shp(sm([(-16,74),(16,74),(15,106+4*math.sin(t*14)),(0,116+4*math.sin(t*14)),(-15,106)]),(244,120,130),5.5,.1)
    elif mth=='sad': line([(-34,82),(0,62),(34,82)],7.5)
    else: line([(-28,72),(0,68),(28,72)],7.5)
    shp(sm([(-28,14),(0,2),(28,14),(18,42),(0,50),(-18,42)]),(52,38,48),6,.1); G.c.drawOval(R(-14,14,14,8),P((150,130,150)))
    bl=((ph*.35+seed*.3)%2.2<.07) if blink is None else blink
    for e in(-1,1):
        ex,ey=e*44,-34
        if bl or eyes<.12: line([(ex-20,ey),(ex,ey+9),(ex+20,ey)],8)
        else: p=ell(ex,ey,25,28*eyes); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); px,py=ex+look[0]*11,ey+look[1]*13; c.drawCircle(px,py,14,P((40,26,34))); c.drawCircle(px-4,py-5,4.6,P(WH)); eyes<.8 and c.drawRect(R(ex-40,ey-50,80,50-26*eyes+4),P(dk(B,.86))); c.restore(); ink(p,6.5)
        line([(ex-24,ey-42-up*14-e*brow*12),(ex+24,ey-42-up*14+e*brow*12)],12,dk(B,.62))
    if stampd:
        with at(4,-92,.62,8,-.62 if flip else .62): pstamp(0,0,1.)
    c.restore()
    if tag:
        with at(118,-176+hop,1.05,6*math.sin(t*3)): line([(0,-30),(0,-6)],5); shp(rr(-70,-8,140,76,8),PAP,6,.04); c.save(); flip and c.scale(-1,1); text(tag,0,44,40,(190,44,48),'head',mw=120); c.restore()
    c.restore(); G.sun=sun0
# ------------------------------------------------------------ mail
def pstamp(x,y,k,r=0,col=(214,60,80),v='1d'):
    with at(x,y,k,r): shp(rr(-42,-50,84,100,3),(255,252,244),6,0); [G.c.drawCircle(-42+84*i/6,yy,5,P((236,222,206))) for i in range(7) for yy in(-50,50)]; G.c.drawPath(rr(-32,-40,64,80,3),P(col)); shp(poly((-20,2),(-24,-22),(-10,-10),(0,-28),(10,-10),(24,-22),(20,2)),(255,226,150),0,0); text(v,0,32,34,WH,'head')
def turnip(x,y,k,r=0,t=0,txt=('R. BRAY','FOREST HILL'),up=0.):
    with at(x,y,k,r):
        for i,(a,b) in enumerate(((-70,-190),(-26,-236),(30,-230),(78,-180))): w=6*math.sin(t*3+i); shp(sm([(a*.12-10,-116),(a*.8-30+w,b+70),(a+w,b),(a*.8+30+w,b+60),(a*.12+10,-116)]),((96,176,84),(130,200,96))[i%2],7,.14)
        H_=sm([(-30,-124),(30,-124),(120,-96),(158,-14),(120,74),(46,122),(8,176),(0,206),(-10,176),(-46,122),(-120,74),(-158,-14),(-120,-96)]); shp(H_,(252,246,230),9,.14,True); c=G.c; c.save(); c.clipPath(H_,True); c.drawPath(sm([(-200,-200),(200,-200),(190,-30),(110,-52),(50,-34),(0,-54),(-60,-36),(-120,-52),(-190,-30)]),P((190,96,170))); c.drawPath(sm([(-150,-90),(-90,-120),(-60,-110),(-120,-60)]),P((226,150,206))); c.restore(); ink(H_,9)
        [text(q,0,10+i*50,z,(120,66,60),'head',mw=(236,250)[i]) for i,(q,z) in enumerate(zip(txt,(62,46)))]
def skull(x,y,k,r=0,addr=True,flip=False,glowe=0.):
    """rabbit skull from the side, nose to the right, address on the nose, stamps at the back"""
    c=G.c; q=(250,240,214)
    with at(x,y,k,r,-k if flip else k):
        shp(sm([(-150,60),(-60,66),(40,86),(150,92),(210,74),(200,112),(110,132),(-30,128),(-120,120),(-168,96)]),dk(q,.93),8,.12); [shp(rr(-60+i*30,58,22,26,5),(255,252,240),5,0) for i in range(5)]
        shp(sm([(-240,-30),(-216,-120),(-120,-164),(0,-150),(120,-112),(236,-60),(262,-10),(240,34),(120,52),(0,58),(-60,70),(-150,66),(-220,40)]),q,9,.13,True)
        shp(ell(-26,-46,56,52),(70,50,64),7.5,0); c.drawCircle(-16,-40,13,P(mix((110,84,98),WH,glowe))); shp(sm([(196,-50),(238,-36),(240,-8),(206,-16)]),(70,50,64),6,0); [shp(rr(222+i*3,26,20,66-i*14,7),(255,252,240),6,.08) for i in(1,0)]; line([(-110,-20),(-60,30),(40,36)],6,dk(q,.7))
        if addr:
            c.save(); c.translate(112,-54); c.rotate(21); flip and c.scale(-1,1); text('R. BRAY',4,8,44,(60,60,130),'head',mw=150); c.restore()
            for i,(a,b,z) in enumerate(((-172,-66,-14),(-120,-104,-24))): pstamp(a,b,.62*(1),z,((214,60,80),(80,130,190))[i])
def onion(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-14,-120),(-24,-190),(2,-170),(20,-196),(14,-120)]),(214,176,100),7,.1); shp(sm([(-20,-126),(20,-126),(110,-70),(130,20),(70,100),(0,116),(-70,100),(-130,20),(-110,-70)]),(232,150,76),9,.16,True); [line([(0,-116),(a,0),(a*.5,104)],5,(180,100,56)) for a in(-76,-30,30,76)]; [line([(a,112),(a*1.6,134)],5,(150,110,80)) for a in(-14,0,14)]
def collar(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-140,-30),(-90,-84),(0,-100),(90,-84),(140,-30),(96,-46),(0,-58),(-96,-46)]),(226,232,240),7.5,.06); shp(sm([(-146,-30),(-96,14),(-10,44),(-26,110),(-90,92),(-150,40)]),(255,255,252),8,.1); shp(sm([(146,-30),(96,14),(10,44),(26,110),(90,92),(150,40)]),(255,255,252),8,.1); shp(ell(0,46,13,13),GOLD,5,.1)
def slipper(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-190,40),(-200,-50),(-120,-70),(-40,-30),(40,-66),(150,-40),(206,20),(190,66),(0,74),(-180,70)]),(200,66,84),9,.16,True); shp(sm([(-176,-34),(-120,-52),(-46,-14),(-90,12),(-160,4)]),(120,40,60),6,0); line([(-190,66),(0,74),(196,58)],16,(120,70,56)); shp(ell(92,-32,30,28),(255,240,220),7,.16)
def pan(x,y,k,r=0):
    with at(x,y,k,r): shp(rr(120,-18,230,38,18),(92,96,118),8,.14); G.c.drawCircle(326,0,9,P((230,230,236))); shp(ell(0,0,150,150),(92,96,118),10,.12,True); shp(ell(0,0,118,118),(64,66,88),7,.1)
def pump(x,y,k,r=0):
    with at(x,y,k,r): tube([(-210,0),(-90,0)],14,(190,194,206),6); shp(rr(-256,-30,56,60,12),(120,70,56),7.5,.14); shp(rr(-100,-26,270,52,10),(70,74,98),8,.16,True); line([(-60,-10),(130,-10)],6,(150,156,184)); shp(rr(168,-14,44,28,6),GOLD,6,.1); line([(210,0),(250,24),(244,70)],16); line([(210,0),(250,24),(244,70)],7,(90,60,60))
def tagl(x,y,k,r=0,q='BRAY',st=True):
    """a luggage label with a stamp"""
    with at(x,y,k,r): line([(-108,0),(-150,-24)],5); shp(poly((-110,0),(-80,-46),(120,-46),(120,46),(-80,46)),(250,232,186),6.5,.04); G.c.drawCircle(-86,0,9,P(IN)); text(q,-4,17,46,IN,'head',mw=110); st and pstamp(88,-2,.62,4)
def rbook(x,y,k,r=0):
    with at(x,y,k,r): shp(rr(-190,-236,400,490,10),(255,250,236),8,.03); [line([(204,-220+i*3),(204,240+i*3)],3) for i in range(1)]; shp(rr(-212,-250,400,490,10),(212,60,64),9,.06); G.c.drawPath(rr(-192,-230,360,450,6),LN(6,(255,214,120))); [text(q,-12,a,z,(255,240,206),'serif',mw=310) for q,a,z in(('POST OFFICE',-120,64),('GUIDE',-30,100),('1898',170,80))]; shp(poly((-60,70),(-72,10),(-34,38),(-12,-6),(10,38),(48,10),(36,70)),GOLD,6,.1)
def bee(x,y,k,t=0,r=0):
    with at(x,y+6*math.sin(t*6),k,r): w=.6+.4*abs(math.sin(t*40)); [shp(ell(a,-66*w,34,46*w),(226,244,252),5.5,0) for a in(-26,30)]; H_=ell(0,0,74,50); shp(H_,(255,206,60),7.5,.14,True); G.c.save(); G.c.clipPath(H_,True); [G.c.drawRect(R(a,-60,20,120),P((60,44,50))) for a in(-44,-6)]; G.c.restore(); ink(H_,7.5); shp(ell(58,-6,30,30),(70,52,56),6.5,.1); G.c.drawCircle(68,-12,10,P(WH)); G.c.drawCircle(71,-12,5,P(IN)); [line([(64,-32),(70+a,-62)],5) for a in(-10,14)]; line([(-74,0),(-94,4)],8)
def eleph(x,y,k,t=0,flip=False,look=0,box=False):
    """y = feet"""
    c=G.c; q=(160,168,196)
    with at(x,y,k,0,-k if flip else k):
        [ (c.drawLine(a,-160,a,-30,LN(98)),c.drawLine(a,-160,a,-30,LN(82,dk(q,.84)))) for a in(-130,110)]; line([(-250,-290),(-280,-210),(-270,-160)],16); line([(-250,-290),(-280,-210),(-270,-160)],7,q)
        shp(sm([(-250,-250),(-210,-400),(-40,-440),(120,-410),(190,-300),(170,-170),(0,-140),(-200,-150)]),q,9,.13,True); [ (c.drawLine(a,-160,a,-34,LN(104)),c.drawLine(a,-160,a,-34,LN(88,q)),[c.drawCircle(a-26+i*26,-4,11,P((250,240,226))) for i in range(3)]) for a in(-176,56)]
        w=14*math.sin(t*2.4); shp(sm([(250,-300),(330,-250),(330,-140),(300+w,-60),(340+w,-30),(280+w,-20),(262,-110),(230,-220)]),q,8,.12); shp(sm([(130,-300),(150,-430),(250,-460),(320,-400),(316,-290),(240,-230),(160,-240)]),q,9,.12,True); shp(sm([(250,-246),(300,-210),(350,-216),(300,-250)]),(255,250,236),6,.1); shp(sm([(170,-420),(80+w*.6,-450),(30,-370),(56+w*.5,-270),(130,-240),(180,-300)]),mix(q,(240,170,180),.25),8,.12)
        p=ell(262,-368,24,27); c.drawPath(p,P(WH)); c.drawCircle(262+look*10,-366,13,P(IN)); ink(p,6)
def pcard(x,y,k,r=0,L=('MR. R. BRAY','FOREST HILL','LONDON'),mir=False,col=(252,240,212),kn=False,pic=None):
    with at(x,y,k,r):
        G.c.drawRect(R(-226,-140,470,310),P((40,20,40),70)); shp(rr(-240,-154,480,308,8),col,8,.03)
        if kn: [G.c.drawPath(sm([(-226+i*32,-140+j*32),(-210+i*32,-124+j*32),(-194+i*32,-140+j*32)],False),LN(5,mix(col,(150,60,110),.4))) for i in range(14) for j in range(9)]; [shp(ell(a,b,17,17),mix(col,WH,.4),5,0) for a in np.arange(-240,250,40) for b in(-154,154)]; shp(rr(-150,-46,270,112,8),PAP,5,0)
        c=G.c; c.save(); mir and c.scale(-1,1); [text(q,-216 if not kn else -136,(-30 if not kn else -4)+i*58,46,(60,60,130),'serif','l',mw=330 if not kn else 240) for i,q in enumerate(L)] if L else 0; c.restore(); pic and pic(); pstamp(-184 if mir else 184,-88,.9,5)
def knit(x,y,k,r=0): pcard(x,y,k,r,('MR. BRAY','FOREST HILL'),False,(246,160,190),True)
def rub(x,y,k,r=-9,q='DELIVERED',col=(60,160,80),a=1.):
    """rubber stamp mark, k grows from big to 1"""
    if k<=0: return
    with at(x,y,k,r): f=F('head',120); m=f.measureText(q); G.c.drawPath(rr(-m/2-40,-104,m+80,156,18),P((255,252,240),236)); G.c.drawPath(rr(-m/2-40,-104,m+80,156,18),LN(16,col)); G.c.drawPath(rr(-m/2-22,-86,m+44,120,10),LN(5,col)); text(q,0,16,120,col,'head')
def bike(x,y,k,a=0,flip=False,tag=True):
    """y = ground"""
    q=(60,130,110)
    with at(x,y,k,0,-k if flip else k):
        for w in(-190,190): G.c.drawCircle(w,-118,110,LN(24)); G.c.drawCircle(w,-118,110,LN(10,(236,226,206))); [G.c.drawLine(w,-118,w+104*math.cos(a+i*math.pi/5),-118+104*math.sin(a+i*math.pi/5),LN(3.5,(120,120,136))) for i in range(10)]; G.c.drawCircle(w,-118,13,P(IN))
        for p in(((-190,-118),(-70,-290)),((-190,-118),(0,-118)),((0,-118),(-80,-320)),((0,-118),(140,-290)),((-70,-290),(136,-296)),((190,-118),(130,-350))): tube(p,15,q,6)
        shp(ell(0,-118,34,34),GOLD,7,.1); G.c.drawCircle(0,-118,9,P(IN)); tube([(0,-118),(40*math.cos(a),-118+40*math.sin(a))],9,(150,150,170),4); shp(rr(-126,-352,104,28,14),(120,72,54),7,.14); tube([(130,-350),(140,-384),(196,-392),(210,-360)],13,(200,204,214),6); shp(ell(208,-352,14,20),(120,72,54),5,.1)
        if tag: c=G.c; c.save(); c.translate(26,-206); flip and c.scale(-1,1); tagl(0,0,.80,6*math.sin(a+1),'BRAY'); c.restore()
def pbox(x,y,k,sq=0.,eat=0.):
    """red pillar box. y = ground"""
    with at(x,y,k*(1-sq),0,k*(1+sq*.6)):
        shp(rr(-128,-46,256,50,8),(44,40,54),8,.1); shp(rr(-110,-450,220,410,10),BRED,9,.13,True); shp(rr(-122,-476,244,40,10),dk(BRED,.88),8,.1); shp(sm([(-128,-470),(-104,-520),(0,-552),(104,-520),(128,-470)]),BRED,9,.13,True); shp(rr(-74,-410-10*eat,148,34+22*eat,12),(44,30,42),7,0); shp(rr(-64,-330,128,96,6),(252,246,230),6,0); text('POST',0,-288,42,BRED,'head'); text('OFFICE',0,-250,34,BRED,'head'); line([(-90,-200),(90,-200),(90,-60),(-90,-60)],5,dk(BRED,.7),True); shp(ell(66,-130,10,14),GOLD,4,0)
def form(x,y,k,r=0,p=1.,sign=0.):
    """registered mail receipt"""
    with at(x,y,k,r):
        G.c.drawRect(R(-300,-220,640,480),P((40,20,40),70)); shp(rr(-320,-240,640,480,8),(236,228,250),9,.02); text('REGISTERED',-20,-158,82,(60,70,150),'head',mw=420); shp(ell(244,-176,46,46),(206,214,240),5,0); text('R',244,-150,66,(60,70,150),'head'); line([(-296,-128),(296,-128)],5,(60,70,150)); text('Contents:',-296,-62,52,(100,96,130),'serif','l'); text('Signed:',-296,166,52,(100,96,130),'serif','l'); line([(-296,58),(296,58)],4,(150,146,180)); line([(-120,186),(296,186)],4,(150,146,180))
        p>0 and text('PERSON'+(' CYCLIST' if p>1 else ''),-296,36,84,(190,44,48),'head','l',mw=590); u=cl(sign)
        if u>0: q=skia.PathMeasure(sm([(-110,176),(-80,100),(-50,170),(-20,120),(0,172),(30,110),(56,176),(96,130),(120,172),(160,126),(196,172),(280,136)],False),False); L=[q.getPosTan(q.getLength()*v)[0] for v in np.linspace(0,u,60)]; line([(a.x(),a.y()) for a in L],10,(40,50,130))
def env(x,y,k,r=0,q=None,col=(250,240,214),st=True):
    with at(x,y,k,r): shp(rr(-190,-120,380,240,6),col,8,.05); q and text(q,-10,34,52,(60,60,130),'serif',mw=320); not q and line([(-186,-114),(0,20),(186,-114)],6); st and pstamp(146,-66,.72,4)
def sack(x,y,k,full=1.,q='MAIL'): 
    with at(x,y,k): shp(sm([(-170,0),(-200,-160),(-120,-300*full),(-60,-340*full),(70,-340*full),(130,-300*full),(204,-160),(170,0),(0,14)]),(214,176,124),9,.14); line([(-100,-300*full),(0,-280*full),(110,-300*full)],12,(140,90,60)); text(q,0,-110,76,(140,80,56),'head')
def yarn(x,y,k,t=0,col=(240,110,160)): shp(ell(x,y,70*k,66*k),col,7,.16,True); [G.c.drawPath(sm([(x-60*k,y-(20-i*24)*k),(x,y-(54-i*22)*k),(x+60*k,y-(10-i*24)*k)],False),LN(5,dk(col,.78))) for i in range(4)]
def frame(x,y,w,h,col,q=0): shp(rr(x-w/2-12,y-h/2-12,w+24,h+24,5),(224,170,80),7,.06); shp(rr(x-w/2,y-h/2,w,h,3),col,5,0); shp(ell(x,y-h*.12,w*.18,h*.17),((244,196,156),(214,154,116))[q%2],4,.1); shp(sm([(x-w*.32,y+h*.42),(x-w*.24,y+h*.14),(x,y+h*.06),(x+w*.24,y+h*.14),(x+w*.32,y+h*.42)]),((80,90,140),(170,80,100),(90,130,96))[q%3],4,.1); line([(x-w*.3,y+h*.40),(x-w*.1,y+h*.30),(x+w*.05,y+h*.42),(x+w*.32,y+h*.28)],5,(255,250,240))
# ------------------------------------------------------------ painted places
def house(x,y,w,h,col,door,seed=0):
    """London terrace house with a bay window"""
    shp(rr(x,y-h,w,h,2),col,7,.03); r=rng(seed); [G.c.drawRect(R(x+a*w,y-b*h,22,9),P(dk(col,.88))) for a,b in zip(r.uniform(.03,.92,30),r.uniform(.05,.97,30))]; shp(poly((x-10,y-h+8),(x+w*.30,y-h-w*.34),(x+w*.62,y-h+8)),dk(col,.92),7,.06); shp(ell(x+w*.30,y-h-w*.08,w*.05,w*.05),(250,240,226),5,0); shp(poly((x+w*.44,y-h-w*.17),(x+w*1.0,y-h-w*.17),(x+w+8,y-h+8),(x+w*.60,y-h+8)),(122,112,140),6.5,.05); shp(rr(x+w*.78,y-h-w*.40,w*.13,w*.26,3),dk(col,.8),6,.1); [shp(rr(x+w*(.79+.055*i),y-h-w*.46,w*.04,w*.07,2),(226,130,90),4,0) for i in range(2)]
    for yy in(y-h*.88,y-h*.46): shp(rr(x+w*.08,yy,w*.44,h*.34,4),(252,246,232),7,.05); [shp(rr(x+w*(.105+.14*i),yy+h*.03,w*.115,h*.27,2),((180,220,236),(255,232,160))[(i+seed)%4==0],5,0) for i in range(3)]
    shp(rr(x+w*.66,y-h*.86,w*.22,h*.28,3),(180,220,236),6,0); line([(x+w*.77,y-h*.86),(x+w*.77,y-h*.58)],5); shp(rr(x+w*.62,y-h*.44,w*.30,h*.44,3),(252,246,232),6.5,.04); shp(rr(x+w*.67,y-h*.38,w*.20,h*.38,3),door,6.5,.08); G.c.drawCircle(x+w*.84,y-h*.19,5,P(GOLD))
HC=((226,140,104),(240,196,130),(206,120,100),(232,166,120),(214,150,130)); DC=((60,130,110),(60,90,160),(190,60,70),(110,70,130),(50,110,130))
def lampp(x,y,k,lit=False): tube([(x,y),(x,y-420*k)],13*k,(52,70,74),6*min(1,k+.2)); tube([(x-36*k,y-370*k),(x+36*k,y-370*k)],9*k,(52,70,74),4); lit and glow(x,y-470*k,190*k,(255,226,140),210); shp(poly((x-26*k,y-426*k),(x+26*k,y-426*k),(x+38*k,y-506*k),(x-38*k,y-506*k)),(255,236,160),6*min(1,k+.2),0); shp(poly((x-46*k,y-504*k),(x,y-548*k),(x+46*k,y-504*k)),(52,70,74),6*min(1,k+.2),.1)
def p_street(snow=False):
    if snow: grad([(40,52,120),(88,98,170),(196,170,206)],0,G.H*.6); r=rng(4); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H*.3),r.uniform(2,5),P((255,250,220),210)) for i in range(40)]
    else: sky([(96,184,232),(180,228,240),(255,238,206)],((.16,.12,1.2),(.60,.07,1.),(.92,.14,1.1)))
    y=G.H*X(.66,.60); w=X(330,300); n=X(6,4); [house(-40+i*w,y,w,X(450,470),HC[(i*2)%5],DC[i%5],i+3) for i in range(n+1)]
    if snow: [shp(sm([(-40+i*w-20,y-X(450,470)+14),(-40+i*w+w*.30,y-X(450,470)-w*.38),(-40+i*w+w*.62,y-X(450,470)-w*.18),(-40+(i+1)*w,y-X(450,470)-w*.18),(-40+(i+1)*w+8,y-X(450,470)+16),(-40+i*w+w*.6,y-X(450,470)+2),(-40+i*w+w*.30,y-X(450,470)-w*.26)]),(246,250,255),6,.05) for i in range(n+1)]
    a,b,q=((232,238,250),(214,222,244),(196,206,236)) if snow else ((226,206,180),(196,176,166),(176,158,156)); G.c.drawRect(R(-10,y,G.W+20,G.H),P(a)); line([(-10,y),(G.W+10,y)],7); yy=y+X(76,120); G.c.drawRect(R(-10,yy,G.W+20,G.H),P(b)); shp(rr(-20,yy-10,G.W+40,26,4),(246,240,232) if not snow else WH,6,.05); [line([(x,y+4),(x-24,yy-12)],4,dk(a,.82)) for x in np.arange(60,G.W,X(170,180))]; r=rng(6); [G.c.drawOval(R(r.uniform(-20,G.W),r.uniform(yy+50,G.H),X(64,60),16),P(q)) for i in range(60)]
    [lampp(G.W*x,y+30,X(1.,1.05),snow) for x in X((.13,.87),(.08,.94))]
def p_snow(): p_street(True)
def bricks(y,col,k=1.): 
    G.c.drawRect(R(-10,-10,G.W+20,y+10),P(col)); r=rng(2); [G.c.drawPath(rr(x+(j%2)*56*k,yy,100*k,38*k,3),P(mix(col,((190,90,70),(250,190,150))[r.integers(2)],r.uniform(.04,.26)))) for j,yy in enumerate(np.arange(-6,y,48*k)) for x in np.arange(-70,G.W,112*k)]
DW=lambda:X((960,150,440,760),(540,480,440,800))   # centre x, top, width, height of the front door
def p_door(op=False):
    """Bray's front step. op = the door is open and we see the hall"""
    cx,ty,w,h=DW(); y=ty+h; bricks(G.H*.98,(214,124,96)); shp(rr(cx-w/2-70,ty-70,w+140,h+80,6),(252,246,232),9,.05); shp(rr(cx-w/2-96,ty-104,w+192,52,6),(252,246,232),9,.08)
    if op:
        c=G.c; c.save(); c.clipRect(R(cx-w/2,ty,w,h)); c.drawRect(R(cx-w/2,ty,w,h),P((250,214,150))); [c.drawPath(sm([(cx-w/2+a,ty+b-14),(cx-w/2+a+13,ty+b),(cx-w/2+a,ty+b+14),(cx-w/2+a-13,ty+b)]),P((236,180,120))) for a in np.arange(20,w,70) for b in np.arange(30,h*.7,80)]; glow(cx,ty+h*.25,w*.8,(255,250,200),190); c.drawRect(R(cx-w/2,ty+h*.72,w,h),P((178,112,80))); line([(cx-w/2,ty+h*.72),(cx+w/2,ty+h*.72)],7); shp(rr(cx+w*.14,ty+h*.12,w*.28,h*.18,4),(150,90,66),7,.08); shp(rr(cx+w*.17,ty+h*.14,w*.22,h*.14,3),(190,226,230),5,0); c.restore(); ink(rr(cx-w/2,ty,w,h,3),9); shp(poly((cx-w/2,ty),(cx-w/2-X(150,40),ty+36),(cx-w/2-X(150,40),y+30),(cx-w/2,y)),(48,120,104),8,.08)
    else:
        shp(rr(cx-w/2,ty,w,h,4),(58,140,120),9,.05); [shp(rr(cx+q*w*.24-w*.17,ty+h*.08,w*.34,h*.36,6),(180,220,236),7,0) for q in(-1,1)]; [shp(poly((cx+q*w*.24,ty+h*.13),(cx+q*w*.24+44,ty+h*.26),(cx+q*w*.24,ty+h*.39),(cx+q*w*.24-44,ty+h*.26)),((240,110,100),(255,206,90))[(q+1)//2],6,0) for q in(-1,1)]; [shp(rr(cx+q*w*.24-w*.17,ty+h*.62,w*.34,h*.30,6),(48,120,104),7,.06) for q in(-1,1)]; shp(rr(cx-74,ty+h*.505,148,40,8),GOLD,7,.1); line([(cx-50,ty+h*.505+20),(cx+50,ty+h*.505+20)],8); shp(ell(cx+w*.42,ty+h*.54,17,17),GOLD,6,.1)
    [shp(rr(cx-w/2-110-i*60,y+i*40,w+220+i*120,46,5),(236,228,216),8,.08) for i in range(3)]; G.c.drawRect(R(-10,y+126,G.W+20,G.H),P((206,186,170))); line([(-10,y+126),(G.W+10,y+126)],7)
    for q in(-1,1): x=cx+q*X(430,400); shp(poly((x-56,y-60),(x+56,y-60),(x+42,y+44),(x-42,y+44)),(222,120,80),8,.14); [shp(sm([(x+a*.3,y-60),(x+a-18,y-120-b),(x+a,y-160-b),(x+a+18,y-120-b)]),((90,170,90),(120,196,100))[i%2],6,.14) for i,(a,b) in enumerate(((-50,0),(-20,40),(20,44),(52,6)))]; [shp(ell(x+a,y-170-b,20,18),(250,120,140),5.5,.1) for a,b in((-46,4),(-4,50),(44,20))]
def p_dooro(): p_door(True)
def p_po2(): p_po(False)
def p_po(sign=True):
    """inside the post office"""
    grad([(120,190,176),(160,214,196)],0,G.H); y=G.H*X(.60,.56); 
    x0,yy,w,h=X((330,200,1260,y-230),(60,430,960,y-470)); shp(rr(x0,yy,w,h,4),(150,96,66),9,.05); n,m=X((14,4),(9,5)); cw,ch=(w-30)/n,(h-30)/m; r=rng(3)
    for i in range(n):
        for j in range(m): a,b=x0+15+i*cw,yy+15+j*ch; G.c.drawRect(R(a+4,b+4,cw-8,ch-8),P((96,60,52))); [shp(rr(a+9+q*2,b+ch-16-q*11-r.uniform(4,8),cw-22-q*3,10,1),((250,240,214),(206,226,240),(250,200,190))[r.integers(3)],3,0) for q in range(r.integers(1,max(2,int(ch/22))))]
    if sign: shp(rr(X(620,190),X(66,300),X(680,700),X(100,104),10),BRED,9,.06); text('POST OFFICE',X(960,540),X(142,378),X(84,84),(255,246,220),'serif',mw=600)
    shp(rr(-40,y,G.W+80,X(54,60),6),(206,146,92),9,.08); G.c.drawRect(R(-40,y+X(54,60),G.W+80,G.H),P((170,108,74))); [shp(rr(a,y+X(96,110),X(280,300),X(250,520),8),(186,122,84),7,.05) for a in np.arange(X(30,30),G.W,X(320,345))]; G.c.drawRect(R(-40,y+X(390,690),G.W+80,G.H),P((226,214,200))); line([(-40,y+X(390,690)),(G.W+40,y+X(390,690))],8)
def wallp(y,a,b,m,step=110):
    grad([a,b],0,y); [G.c.drawPath(sm([(x+(j%2)*step/2,yy-18),(x+(j%2)*step/2+16,yy),(x+(j%2)*step/2,yy+18),(x+(j%2)*step/2-16,yy)]),P(m)) for j,yy in enumerate(np.arange(30,y,step*.72)) for x in np.arange(20,G.W+60,step)]; shp(rr(-20,y-44,G.W+40,48,4),(252,246,232),7,.06)
def roofs(x,y,w,h): G.c.drawRect(R(x,y,w,h),P((166,222,242))); G.c.drawCircle(x+w*.74,y+h*.2,34,P((255,240,170))); [shp(poly((x+a*w-40,y+h),(x+a*w-40,y+h*b),(x+a*w+w*.12,y+h*(b-.12)),(x+a*w+w*.26,y+h*b),(x+a*w+w*.26,y+h)),q,5,.08) for a,b,q in((.0,.62,HC[0]),(.30,.56,HC[1]),(.62,.64,HC[2]),(.88,.58,HC[3]))]
def p_room():
    """Reginald's room"""
    y=G.H*X(.76,.72); wallp(y,(130,200,190),(164,220,204),(108,180,172)); a,b,w,h=X((170,130,380,420),(70,360,330,440)); window(a,b,w,h,roofs,(196,164,120)); floor(y,(196,132,88))
    x,yy=X((1290,130),(560,400)); shp(rr(x,yy,X(470,440),X(330,360),6),(224,176,116),9,.05); [ (lambda u,v,q,z:shp(rr(x+u,yy+v,96,66,3),q,5,.03) or G.c.drawCircle(x+u+48,yy+v+6,7,P(BRED)))(20+(i%4)*X(110,103),24+(i//4)*X(98,108),((250,240,214),(206,226,244),(250,206,190),(226,240,200))[(i*3)%4],0) for i in range(12)]; x=X(1240,560); [shp(rr(x-30,X(560,890)+0,X(580,480),26,4),(150,92,66),7,.1)]; [shp(rr(x+i*46,X(560,890)-(120+20*(i%3)),40,120+20*(i%3),4),((214,70,76),(70,120,170),(240,180,80),(90,150,110))[i%4],6,.06) for i in range(X(9,8))]
def p_parl():
    """mother's sitting room"""
    y=G.H*X(.76,.72); wallp(y,(252,206,190),(254,222,206),(244,176,170),126); floor(y,(184,116,92)); a,b=X((1230,330),(560,640)); w,h=X(520,460),y-b; shp(rr(a,b,w,h,4),(250,240,226),9,.06); shp(rr(a-34,b-34,w+68,44,6),(250,240,226),9,.08); q=sm([(a+w*.2,y),(a+w*.2,b+h*.44),(a+w*.5,b+h*.28),(a+w*.8,b+h*.44),(a+w*.8,y)]); shp(q,(60,44,54),8,0); glow(a+w*.5,y-60,170,(255,180,80),240); [BP.flame(a+w*(.38+i*.12),y-6,.8+.2*(i%2),i) if False else shp(sm([(a+w*(.36+i*.14)-26,y-10),(a+w*(.36+i*.14)-14,y-70),(a+w*(.36+i*.14),y-120-20*(i%2)),(a+w*(.36+i*.14)+18,y-66),(a+w*(.36+i*.14)+26,y-10)]),((255,150,60),(255,206,80))[i%2],6,.0) for i in range(3)]; [shp(rr(a+40+i*X(170,150),b-X(110,120),70,80,6),((90,150,190),(230,120,120),(120,170,110))[i],6.5,.1) for i in range(3)]; x,yy,ww,hh=X((190,130,380,430),(70,370,340,440)); window(x,yy,ww,hh,roofs,(206,170,140)); [shp(sm([(x+(ww if q else 0)-70,yy-60),(x+(ww if q else 0)+70,yy-60),(x+(ww if q else 0)+(20 if not q else 80),yy+hh+40),(x+(ww if q else 0)-(80 if not q else 20),yy+hh+40)]),(170,130,200),7.5,.12) for q in(0,1)]
def p_wall():
    """1930s: the autograph wall"""
    y=G.H*X(.78,.74); wallp(y,(250,214,140),(252,226,166),(240,194,110),120); floor(y,(170,106,80)); r=rng(8); n,m=X((8,3),(5,5)); [frame(G.W*(i+.5)/n+r.uniform(-14,14),X(130,330)+j*X(235,225)+r.uniform(-10,10),X(150,132),X(176,164),((206,226,240),(250,206,196),(226,240,206),(236,216,244))[(i+j*3)%4],i+j) for i in range(n) for j in range(m)]
def p_north():
    grad([(26,40,104),(48,90,160),(130,190,214)],0,G.H*.62); r=rng(9); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H*.45),r.uniform(2,5),P((255,252,230),220)) for i in range(90)]
    for i,q in enumerate(((120,240,190),(150,220,250),(200,150,240))): G.c.drawPath(sm([(-60,G.H*(.16+.07*i)),(G.W*.25,G.H*(.08+.07*i)),(G.W*.5,G.H*(.18+.06*i)),(G.W*.78,G.H*(.09+.07*i)),(G.W+60,G.H*(.15+.07*i))],False),LN(X(70,80),q,70))
    y=G.H*.60; hills(y,((206,222,246),(228,238,252),(244,249,255)),5,70,.10); [ (tube([(G.W*a,y+X(60,90)),(G.W*a,y)],20,(140,96,80),6),[shp(poly((G.W*a-(110-22*i)*k,y+(10-70*i)*k),(G.W*a,y-(130+70*i)*k),(G.W*a+(110-22*i)*k,y+(10-70*i)*k)),((70,130,130),(230,240,250))[i==2],7,.12) for i in range(3)]) for a,k in((.07,1.1),(.17,.8),(.86,1.),(.95,1.25))]
def p_sort():
    """the wall of pigeonholes"""
    G.c.clear(skia.Color(150,96,66)); n,m=X((12,7),(7,12)); cw,ch=G.W/n,G.H/m; r=rng(11)
    for i in range(n):
        for j in range(m): a,b=i*cw,j*ch; shp(rr(a+9,b+9,cw-18,ch-18,3),(98,62,54),6,0); [shp(rr(a+20+q*2,b+ch-28-q*15,cw-46-q*4,13,1),((250,240,214),(206,226,240),(250,200,190),(226,240,206))[r.integers(4)],4,0) for q in range(r.integers(2,7))]
MAPC=lambda:X((1130,760),(620,1230))   # Forest Hill on the painted map
def p_lond():
    """painted map of London: the river, the city, the hills to the south"""
    G.c.clear(skia.Color(206,226,166)); r=rng(4); [G.c.drawPath(ell(r.uniform(0,G.W),r.uniform(0,G.H),r.uniform(60,150),r.uniform(40,90)),P((186,212,146))) for i in range(24)]; T_=[(-80,G.H*.44),(G.W*.12,G.H*.50),(G.W*.24,G.H*.43),(G.W*.36,G.H*.52),(G.W*.47,G.H*.42),(G.W*.58,G.H*.43),(G.W*.68,G.H*.52),(G.W*.75,G.H*.43),(G.W*.84,G.H*.45),(G.W+80,G.H*.38)]; p=sm(T_,False); G.c.drawPath(p,LN(X(96,84))); G.c.drawPath(p,LN(X(78,68),(96,190,224)))
    for i in range(110):
        a,b=r.normal(.5,.19)*G.W,r.normal(.42,.13)*G.H
        if abs(b-G.H*.46)>X(110,130): s=r.uniform(18,34); shp(rr(a,b,s,s,2),HC[i%5],4,.08); shp(poly((a-5,b+2),(a+s/2,b-s*.5),(a+s+5,b+2)),(150,90,90),4,0)
    x,y=MAPC(); shp(sm([(x-X(330,300),y+90),(x-150,y-20),(x,y-60),(x+150,y-10),(x+X(330,300),y+90),(x,y+130)]),(140,192,110),7,.1); [world.bush(x+a,y+b,.5,(80,150,90),i) for i,(a,b) in enumerate(((-210,70),(-150,40),(170,40),(230,74)))]; [house(x-80+i*70,y+56,64,62,HC[i],DC[i],i) for i in range(3)]
PL.update(po2=p_po2,street=p_street,snow=p_snow,door=p_door,dooro=p_dooro,po=p_po,room=p_room,parl=p_parl,wall=p_wall,north=p_north,sort=p_sort,lond=p_lond,rayg=lambda:p_ray((110,190,110),(146,214,130)),rayp=lambda:p_ray((150,110,210),(176,140,228)),rayo=lambda:p_ray((250,150,66),(255,184,96)),raypk=lambda:p_ray((244,120,160),(252,154,184)),rayt=lambda:p_ray((60,180,176),(100,206,196)))
if __name__=='__main__':
    what=sys.argv[1]
    if what=='pl':
        for W,H in((1920,1080),(1080,1920)):
            G.W,G.H=W,H; T=[]
            for n in('street','snow','door','dooro','po','room','parl','wall','north','sort','lond'): A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4,H//4) if W>H else (W//5,H//5),interpolation=cv2.INTER_AREA))
            while len(T)%4: T.append(T[0]*0)
            cv2.imwrite(f'/tmp/pl_{"h" if W>H else "v"}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]) if W>H else np.hstack(T),cv2.COLOR_RGB2BGR))
    else:
        W,H=2600,2300; G.W,G.H=1920,1080; A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(250,240,216)); [man(k,150+i*225,720,.62,1.3,mth=('smile','grin','flat','smirk')[i%4],yaw=(.3,0,-.3)[i%3],talk=0) for i,k in enumerate(('reg','reg2','post','post2','clerk','dad','mum','pal','santa','star1','star2'))]
        dog(260,1180,.9,.3,mth='grin',tag='BRAY',stampd=True); dog(680,1180,.9,.6,mth='flat',walk=.1,flip=True,eyes=1.2); turnip(1000,1000,1.); skull(1380,1040,.9); onion(1680,1050,.7); collar(1900,1050,.7); slipper(2160,1060,.7); pan(2380,1050,.6)
        pump(260,1400,.8); tagl(640,1400,1.2); rbook(960,1480,.7); bee(1240,1400,1.1,.3); eleph(1560,1700,.8); pcard(2000,1400,.7); knit(2380,1400,.7); pcard(2380,1660,.7,0,mir=True); bike(300,2100,1.1,.3); pbox(720,2180,1.); form(1120,2000,.8,0,2,1); env(1560,1960,.8,0,'Santa Claus'); sack(1950,2200,.9); rub(2300,2100,.6); yarn(2100,1900,.8)
        cv2.imwrite('/tmp/props.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
