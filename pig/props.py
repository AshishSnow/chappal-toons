"""everything drawn new for the Pig War, San Juan Island 1859-1872: the pig, people, ships, places, props"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
_s=importlib.util.spec_from_file_location('norprops','/home/claude/ink/norton/props.py'); NP=importlib.util.module_from_spec(_s); _s.loader.exec_module(NP); BP,MP=NP.BP,NP.MP
man,d_coat,gown,bun,fringe,lash,glasses,paper,confetti,hills,floor,window,star,h_side,h_bowler,h_boater,h_top,h_cow,h_messy=NP.man,NP.d_coat,NP.gown,NP.bun,NP.fringe,NP.lash,NP.glasses,NP.paper,NP.confetti,NP.hills,NP.floor,NP.window,NP.star,NP.h_side,NP.h_bowler,NP.h_boater,NP.h_top,NP.h_cow,NP.h_messy
swirl,calen=NP.swirl,NP.calen
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); PK=(255,170,180); PAP=(250,240,212); GOLD=(255,204,70); NAVY=(48,66,126); COAT=(214,58,56)
# ------------------------------------------------------------ the hero: a black Berkshire boar with a white blaze
def spud(x,y,k,r=0,seed=1,bite=False):
    with at(x,y,k,r):
        shp(sm([(-62,4),(-50,-34),(-10,-46),(34,-40),(64,-10),(56,28),(12,42),(-38,36)]),(214,162,98),7,.16,True); [G.c.drawOval(R(a-5,b-3,11,7),P((140,92,60))) for a,b in((-28,-12),(6,-22),(30,2),(-6,14))]
        if bite: [G.c.drawCircle(58-i*4,-26+i*20,17,P((255,240,196))) for i in range(3)]
def pig(x,y,s,t,look=(0,0),mth='flat',walk=None,flip=False,eyes=1.,up=0.,brow=0.,chew=False,potato=False,ghost=False,bronze=False,nod=0.,seed=0,hat=None,held=None,lean=0.,blink=None):
    """y = feet, faces right with the face to us, about 560 wide and 430 tall. ghost = halo and wings. bronze = statue"""
    c=G.c; ph=t*2.2+seed; br=0 if bronze else 4*math.sin(ph); B=(92,84,112); BW=(250,240,234); PKN=(246,160,164); L_=IN
    if ghost: B=(176,190,232); BW=(252,252,255); PKN=(250,196,212); L_=(70,84,140)
    if bronze: B=BW=PKN=(176,122,66); 
    S=lambda p,q,w=7.5,sh=.14,hi=False:shp(p,q,w,sh,hi,L_)
    c.save(); 
    if ghost: c.translate(0,14*math.sin(t*2.4+seed)); c.saveLayerAlpha(None,232)
    c.translate(x,y); c.rotate(lean); c.scale(s*(-1 if flip else 1),s); sun0=G.sun; G.sun=sun0*(-1 if flip else 1)
    if ghost: # wings
        w=16*math.sin(t*7); [S(sm([(-60,-300),(-130,-400-w-j*8),(-230+j*40,-430-w),(-250+j*46,-380-w*.6),(-200+j*30,-330),(-120,-270)]),(255,255,255),7,.08) for j in(0,1)]
    # tail
    q=[(-246,-226),(-284,-250),(-300,-214),(-272,-200),(-262,-236),(-306,-262)]; c.drawPath(sm(q,False),LN(24,L_)); c.drawPath(sm(q,False),LN(12,B))
    hop=0 if walk is None else -10*abs(math.sin(walk*2*math.pi))
    def leg(lx,o,far):
        p=2*math.pi*((walk or 0)+o); fx=0 if walk is None else 40*math.cos(p); fy=0 if walk is None else -26*max(0,-math.sin(p)); col=dk(B,.80) if far else B; a=[(lx,-130),(lx+fx*.5,-70+fy*.5),(lx+fx,-22+fy)]; c.drawPath(sm(a,False),LN(74,L_)); c.drawPath(sm(a,False),LN(59,col)); S(rr(lx+fx-33,-42+fy,66,42,12),BW if not far else dk(BW,.86),6,.1); line([(lx+fx+4,-16+fy),(lx+fx+4,-2+fy)],5,L_)
    leg(-150,.5,True); leg(96,0.,True)
    S(sm([(-250,-200+hop),(-232,-296+hop-br),(-130,-344+hop-br),(20,-346+hop-br),(130,-310+hop),(170,-210+hop),(120,-104+hop),(-20,-78+hop),(-180,-92+hop)]),B,8.5,.13,True)
    not bronze and not ghost and [line([(-150+i*52,-322+hop-6*(i%2)),(-164+i*52,-346+hop-6*(i%2))],5,dk(B,.7)) for i in range(5)]
    leg(-190,0.,False); leg(56,.5,False)
    # head
    c.save(); c.translate(150,-262+hop+br*.6); c.rotate(nod*16+(0 if bronze else 1.5*math.sin(ph*.6)))
    [S(sm([(e*52,-86),(e*70,-176-up*10),(e*118,-190-up*12),(e*134,-120),(e*104,-50)]),B,7.5,.14) or G.c.drawPath(sm([(e*74,-96),(e*84,-150),(e*110,-160),(e*116,-114),(e*98,-72)]),P(dk(PKN,.92) if not bronze else dk(B,.8))) for e in(-1,1)]
    S(sm([(-122,-6),(-112,-86),(-46,-124),(46,-124),(112,-86),(122,-6),(98,72),(0,104),(-98,72)]),B,8.5,.12)
    not bronze and G.c.drawPath(sm([(-20,-118),(20,-118),(24,-50),(58,20),(0,40),(-58,20),(-24,-50)]),P(BW))
    ck=5*math.sin(t*15) if chew else 0; lk=look
    # mouth under the snout
    my=74+ck
    if mth=='o': S(ell(0,my+12,20,24),(128,34,46),6,0)
    elif mth in('smile','smug'): line([(-56,my-10),(-30,my+10),(0,my+15),(30,my+8),(60,my-14 if mth=='smile' else my-26)],8,L_); mth=='smug' and line([(52,my-34),(68,my-18)],6,L_)
    elif mth=='sad': line([(-34,my+22),(0,my+4),(34,my+22)],8,L_)
    elif mth=='grin': p=sm([(-60,my-16),(0,my+2),(60,my-16),(38,my+30),(0,my+40),(-38,my+30)]); c.drawPath(p,P((255,252,244))); ink(p,6.5,L_); line([(-46,my+8),(0,my+20),(46,my+8)],4,L_)
    else: line([(-34,my+8),(34,my+8)],8,L_)
    if chew and not potato: [spud(q_*64,my-4+ck*q_,.24,30*q_) for q_ in(-1,1)]
    S(sm([(-58,30),(-50,-8),(0,-18),(50,-8),(58,30),(42,60),(0,68),(-42,60)]),PKN,7.5,.14,not bronze); [G.c.drawOval(R(e*20-9,10,18,28),P((120,60,76) if not bronze else (90,56,34))) for e in(-1,1)]
    if potato: spud(0,my+18,.98,6)
    bl=(not bronze) and ((ph*.4+seed*.3)%2.3<.07) if blink is None else blink
    for e in(-1,1):
        ex,ey=e*58,-44
        if bronze: S(ell(ex,ey,24,26),(206,152,92),6,.1); c.drawCircle(ex+4,ey+2,12,P(dk(B,.42))); c.drawCircle(ex,ey-3,4,P((250,220,170))); continue
        if bl or eyes<.12: line([(ex-22,ey),(ex,ey+9),(ex+22,ey)],8,L_)
        else:
            p=ell(ex,ey,27,30*eyes); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); px,py=ex+lk[0]*12,ey+lk[1]*14; c.drawCircle(px,py,14,P((40,26,34))); c.drawCircle(px-4,py-5,4.6,P(WH)); eyes<.8 and c.drawRect(R(ex-40,ey-50,80,50-26*eyes+4),P(dk(B,.86))); c.restore(); ink(p,6.5,L_)
        line([(ex-24,ey-46-up*14-e*brow*12),(ex+24,ey-46-up*14+e*brow*12)],11,L_ if ghost else (44,36,56))
    if hat=='party': S(poly((-50,-112),(6,-236),(56,-112)),(255,120,150),7,.12); [G.c.drawCircle(a,b,8,P(YEL)) for a,b in((-14,-134),(20,-150),(2,-186))]; S(ell(6,-240,16,16),YEL,5,.1)
    if hat=='crown': S(poly((-64,-104),(-74,-190),(-34,-146),(0,-206),(34,-146),(74,-190),(64,-104)),GOLD,7,.14)
    if ghost: hy=-206-8*math.sin(t*3); c.drawOval(R(-74,hy-20,148,40),LN(22,(214,150,40))); c.drawOval(R(-74,hy-20,148,40),LN(12,(255,230,110)))
    c.restore(); held and held(); 
    if ghost: c.restore()
    c.restore(); G.sun=sun0
def pigcu(xw,xt,yw=1330,yt=1900,k=1.,**q): pig(X(xw,xt)-150*X(3.0,2.9)*k*(-1 if q.get('flip') else 1),X(yw,yt),X(3.0,2.9)*k,q.pop('t'),**q)
def sheep(x,y,k,t=0,flip=False,seed=0):
    with at(x,y,k,0,k*(-1 if flip else 1)): [tube([(a,-40),(a,-4)],16,(70,60,74),5) for a in(-46,-14,24,52)]; p=skia.Path(); [p.addCircle(a,b,r_) for a,b,r_ in((-54,-84,40),(-20,-108,44),(26,-106,44),(58,-80,38),(20,-66,44),(-24,-64,44))]; shp(skia.Simplify(p),(252,248,236),7,.12); n=3*math.sin(t*2+seed); shp(sm([(60,-128+n),(100,-136+n),(124,-100+n),(112,-70+n),(74,-78+n)]),(80,70,86),6,.12); G.c.drawCircle(98,-108+n,6,P(WH)); shp(sm([(64,-128+n),(38,-126+n),(44,-108+n)]),(80,70,86),5,0)
# ------------------------------------------------------------ hats, hair, clothes
def h_straw(rx,ry,cy,hy,fx,yaw,hc,t): 
    swirl(rx,ry,cy,hc); q=(246,212,120); shp(sm([(-rx*.74,hy+2),(-rx*.66,hy-96),(-rx*.2,hy-122),(rx*.3,hy-118),(rx*.68,hy-90),(rx*.74,hy+2)]),q,7.5,.14); [line([(a*rx,hy-100),(a*rx*1.15,hy-40)],4,dk(q,.74)) for a in(-.4,0,.4)]; line([(-rx*.74,hy-20),(0,hy-10),(rx*.74,hy-20)],20,(70,120,170)); shp(sm([(-rx*1.62,hy-10),(-rx*1.1,hy-18),(0,hy-2),(rx*1.1,hy-18),(rx*1.62,hy-10),(rx*1.3,hy+22),(0,hy+34),(-rx*1.3,hy+22)]),q,7.5,.14); [line([(e*rx*1.5,hy+4),(e*rx*1.76,hy+4+i*12)],5,dk(q,.8)) for e in(-1,1) for i in(-1,0,1)]
def ringlets(rx,ry,cy,hc,t=0,n=4):
    for e in(-1,1):
        for j in(1,0):
            for i in range(n): shp(ell(e*(rx*(1.0+.20*j))+5*math.sin(t*3+i),cy-18+i*42+j*14,33-i*2,27),hc,6,.18,True)
def h_pick(rx,ry,cy,hy,fx,yaw,hc,t):
    ringlets(rx,ry,cy,hc,t); shp(sm([(-rx*.92,hy+8),(-rx*.86,hy-70),(-rx*.50,hy-112),(rx*.62,hy-92),(rx*.86,hy-52),(rx*.92,hy+8),(0,hy+18)]),(50,66,132),7.5,.14); line([(-rx*.86,hy-14),(0,hy-4),(rx*.86,hy-14)],14,GOLD); star(fx*.6,hy-54,24,GOLD,5); shp(sm([(fx-rx*.74,hy+8),(fx,hy+16),(fx+rx*.74,hy+8),(fx+rx*.60,hy+44),(fx,hy+54),(fx-rx*.60,hy+44)]),(40,40,56),7,.1)
def goatee(fx,ey,ex0,rx,ry,yaw,t): shp(sm([(fx*1.1-24,ey+148),(fx*1.1,ey+140),(fx*1.1+24,ey+148),(fx*1.1+12,ey+192),(fx*1.1,ey+206),(fx*1.1-12,ey+192)]),(122,72,44),6,.12)
def h_kep(col): return lambda rx,ry,cy,hy,fx,yaw,hc,t:(swirl(rx,ry,cy,hc),shp(sm([(-rx*.90,hy+8),(-rx*.84,hy-74),(-rx*.40,hy-108),(rx*.66,hy-84),(rx*.86,hy-46),(rx*.90,hy+8),(0,hy+18)]),col,7.5,.14),line([(-rx*.84,hy-12),(0,hy-2),(rx*.84,hy-12)],9,(130,160,220)),shp(sm([(fx-rx*.74,hy+8),(fx,hy+16),(fx+rx*.74,hy+8),(fx+rx*.60,hy+42),(fx,hy+52),(fx-rx*.60,hy+42)]),(40,40,56),7,.1))
def h_shako(rx,ry,cy,hy,fx,yaw,hc,t):
    """black marine cap with a brass plate and a little plume"""
    swirl(rx,ry,cy,hc); shp(sm([(-20,hy-150),(-26,hy-200),(0,hy-232),(26,hy-200),(20,hy-150)]),(236,70,70),6,.14); shp(sm([(-rx*.84,hy+6),(-rx*.76,hy-110),(-rx*.66,hy-158),(rx*.66,hy-158),(rx*.76,hy-110),(rx*.84,hy+6),(0,hy+16)]),(58,54,76),7.5,.14,True); line([(-rx*.8,hy-10),(0,hy),(rx*.8,hy-10)],12,(214,58,56)); star(fx*.6,hy-72,36,GOLD,5); shp(sm([(fx-rx*.74,hy+6),(fx,hy+14),(fx+rx*.74,hy+6),(fx+rx*.60,hy+42),(fx,hy+52),(fx-rx*.60,hy+42)]),(36,34,50),7,.1)
def whisk(rx,ry,cy,hc,k=1.): [shp(sm([(e*rx*.90,cy-20),(e*rx*1.18*k,cy+10),(e*rx*1.24*k,cy+ry*.55),(e*rx*.98*k,cy+ry*.96),(e*rx*.62,cy+ry*.80),(e*rx*.70,cy+ry*.30)]),hc,7,.13) for e in(-1,1)]
def h_adm(rx,ry,cy,hy,fx,yaw,hc,t):
    """bicorne worn sideways, gold edge"""
    whisk(rx,ry,cy,hc); shp(sm([(-rx*1.72,hy+18),(-rx*1.36,hy-52),(-rx*.62,hy-138),(0,hy-166),(rx*.62,hy-138),(rx*1.36,hy-52),(rx*1.72,hy+18),(rx*.9,hy+14),(0,hy+2),(-rx*.9,hy+14)]),(52,54,86),8,.14,True); line([(-rx*1.62,hy+4),(-rx*1.30,hy-46),(-rx*.58,hy-124),(0,hy-150),(rx*.58,hy-124),(rx*1.30,hy-46),(rx*1.62,hy+4)],13,GOLD); shp(ell(rx*.42,hy-62,34,34),(250,248,240),6,.1); shp(ell(rx*.42,hy-62,17,17),(214,58,56),5,.1); line([(rx*.42,hy-30),(rx*.36,hy+2)],12,GOLD)
def h_scott(rx,ry,cy,hy,fx,yaw,hc,t):
    whisk(rx,ry,cy,hc,.92); f=6*math.sin(t*2); shp(sm([(-rx*1.5,hy+10),(-rx*1.1,hy-80),(0,hy-150),(rx*1.1,hy-80),(rx*1.5,hy+10),(0,hy+10)]),(54,50,74),8,.14); shp(sm([(-150,hy-84),(-196+f,hy-150),(-130+f,hy-168),(-120+f,hy-214),(-50+f,hy-196),(0+f,hy-236),(60+f,hy-198),(130+f,hy-212),(140+f,hy-164),(200+f,hy-140),(150,hy-84),(0,hy-112)]),(255,250,238),7,.14); line([(-rx*1.4,hy+2),(0,hy-2),(rx*1.4,hy+2)],14,GOLD)
def h_pres(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.03,cy+6),(-rx*1.12,cy-ry*.60),(-rx*.90,cy-ry*1.10),(-rx*.30,cy-ry*1.26),(rx*.24,cy-ry*1.52),(rx*.62,cy-ry*1.30),(rx*1.02,cy-ry*1.02),(rx*1.10,cy-ry*.56),(rx*1.03,cy+6),(rx*.86,cy-ry*.38),(fx+rx*.3,cy-ry*.62),(fx-rx*.2,cy-ry*.50),(-rx*.84,cy-ry*.36)]),hc,7.5,.12)
def h_spike(rx,ry,cy,hy,fx,yaw,hc,t):
    """the spiked helmet"""
    whisk(rx,ry,cy,hc,1.04); shp(poly((-16,hy-140),(0,hy-262),(16,hy-140)),GOLD,6.5,.14); shp(ell(0,hy-138,44,18),GOLD,6.5,.1); shp(sm([(-rx*.96,hy+10),(-rx*.94,hy-70),(-rx*.5,hy-134),(rx*.5,hy-134),(rx*.94,hy-70),(rx*.96,hy+10),(0,hy+20)]),(56,54,78),8,.14,True); star(fx*.6,hy-56,50,GOLD); shp(sm([(fx-rx*.80,hy+8),(fx,hy+18),(fx+rx*.80,hy+8),(fx+rx*.62,hy+46),(fx,hy+56),(fx-rx*.62,hy+46)]),(40,38,56),7,.1); line([(fx-rx*.62,hy+42),(fx,hy+52),(fx+rx*.62,hy+42)],7,GOLD)
def h_mut(col,band): return lambda rx,ry,cy,hy,fx,yaw,hc,t:(whisk(rx,ry,cy,hc,.90),h_bowler(rx,ry,cy,hy,fx,yaw,hc,t,col=col))
def d_mil(col,trim=GOLD,cross=False,medals=False,sash=None):
    def f(mx,sy,tw,hy,wd,yaw,t):
        shp(sm([(mx-tw*.84,sy+40),(mx-tw*.98,sy+170),(mx-tw*.94,hy+0),(mx-tw*1.10,hy+96),(mx,hy+106),(mx+tw*1.10,hy+96),(mx+tw*.94,hy+0),(mx+tw*.98,sy+170),(mx+tw*.84,sy+40),(mx,sy+6)]),col,7.5,.12)
        if sash: shp(poly((mx-tw*.80,sy+26),(mx-tw*.50,sy+14),(mx+tw*.95,hy-30),(mx+tw*.86,hy+6)),sash,6,.06)
        line([(mx,sy+40),(mx+3,hy+98)],5); [shp(ell(mx+q*28,sy+70+i*54,10,10),trim,5,.1) for q in(-1,1) for i in range(4)]
        if cross: [shp(poly((mx-q*tw*.80,sy+30),(mx-q*tw*.50,sy+14),(mx+q*tw*.90,hy-40),(mx+q*tw*.80,hy-6)),(252,250,244),6,.05) for q in(-1,1)]; shp(ell(mx,sy+140,24,24),GOLD,5,.1)
        if medals: [ (shp(rr(mx-tw*.72+i*34,sy+96,24,26,2),((214,60,60),(70,120,200),(250,240,230))[i],4.5,0),shp(ell(mx-tw*.72+i*34+12,sy+138,15,15),GOLD,5,.1)) for i in range(3)]
        shp(rr(mx-tw*.95,hy-30,tw*1.9,30,6),(252,250,244) if cross else (44,40,54),6,.1); shp(rr(mx-20,hy-36,40,42,5),GOLD,5.5,.1); shp(sm([(mx-46,sy-10),(mx+46,sy-10),(mx+40,sy+22),(mx,sy+30),(mx-40,sy+22)]),(trim if medals else dk(col,.8)),6,.1)
    return f
def d_farm(mx,sy,tw,hy,wd,yaw,t): [line([(mx+q*tw*.50,sy+14),(mx+q*tw*.42,hy+24)],22,(120,84,60)) for q in(-1,1)]; [G.c.drawCircle(mx,sy+70+i*50,7,P(IN)) for i in range(3)]; shp(sm([(mx-60,sy-6),(mx+60,sy-6),(mx+30,sy+36),(mx,sy+50),(mx-30,sy+36)]),(70,120,170),6,.1); shp(rr(mx-tw*.88,hy-14,tw*1.76,36,6),(84,104,150),6,.08)
def d_tee(col,q=None): return lambda mx,sy,tw,hy,wd,yaw,t:(line([(mx-46,sy+4),(mx,sy+28),(mx+46,sy+4)],8,dk(col,.7)),q and q(mx,sy+150))
S_=(56,74,136)
CAST.update(
 cut=dict(sk=(250,202,160),top=(222,96,66),leg=(84,104,150),hair=(222,164,78),hat=h_straw,nose='long',face=(.94,1.06),wide=.92,dress=d_farm,shoe=(110,72,54)),
 grif=dict(sk=(250,190,156),top=(92,120,84),leg=(150,126,92),hair=(196,98,52),hat=h_mut((110,82,64),0),beard='tache',nose='big',face=(1.12,.98),wide=1.24,dress=d_coat((92,120,84),(236,196,110),(200,70,60))),
 pick=dict(sk=(250,204,170),top=(50,66,132),leg=(134,160,206),hair=(122,72,44),hat=h_pick,beard='tache',nose='button',face=(.98,1.02),wide=1.0,dress=d_mil((50,66,132)),facefn=goatee,epau=1),
 adm=dict(sk=(246,186,154),top=(52,60,110),leg=(250,248,240),hair=(248,246,242),hat=h_adm,nose='round',face=(1.08,1.0),wide=1.20,dress=d_mil((52,60,110),GOLD,False,True),epau=1),
 offi=dict(sk=(246,196,160),top=(52,60,110),leg=(250,248,240),hair=(110,70,50),hat='officer',nose='long',face=(.86,1.14),wide=.84,dress=d_mil((52,60,110))),
 scott=dict(sk=(248,186,156),top=(50,58,104),leg=(120,140,186),hair=(246,244,240),hat=h_scott,nose='big',face=(1.20,1.0),wide=1.62,dress=d_mil((50,58,104),GOLD,False,True,(250,214,90)),epau=1),
 pres=dict(sk=(250,200,170),top=(60,54,72),leg=(60,54,72),hair=(250,248,244),hat=h_pres,nose='round',face=(1.06,1.02),wide=1.14,dress=d_coat((60,54,72),(96,90,110),(255,252,246))),
 gov=dict(sk=(216,150,112),top=(120,60,76),leg=(80,70,84),hair=(214,206,200),hat=lambda *a:(whisk(a[0],a[1],a[2],a[6],.9),h_top(*a,col=(70,60,80),band=(200,160,80))),nose='big',face=(1.10,1.04),wide=1.30,dress=d_coat((120,60,76),(236,206,130))),
 mar1=dict(sk=(250,196,166),top=COAT,leg=(70,74,104),hair=(214,120,60),hat=h_shako,nose='button',face=(1.04,.98),wide=1.0,dress=d_mil(COAT,GOLD,True)),
 mar2=dict(sk=(244,186,150),top=COAT,leg=(70,74,104),hair=(80,56,48),hat=h_shako,beard='tache',nose='long',face=(.86,1.12),wide=.88,dress=d_mil(COAT,GOLD,True)),
 mar3=dict(sk=(228,166,126),top=COAT,leg=(70,74,104),hair=(60,44,46),hat=h_shako,nose='round',face=(1.14,.98),wide=1.2,dress=d_mil(COAT,GOLD,True)),
 sol1=dict(sk=(238,178,136),top=S_,leg=(134,160,206),hair=(90,58,44),hat=h_kep(S_),beard='stubble',nose='big',face=(1.06,1.0),wide=1.08,dress=d_mil(S_)),
 sol2=dict(sk=(250,206,172),top=S_,leg=(134,160,206),hair=(236,186,96),hat=h_kep(S_),nose='button',face=(.96,1.02),wide=.88,dress=d_mil(S_)),
 sol3=dict(sk=(206,146,108),top=S_,leg=(134,160,206),hair=(52,40,44),hat=h_kep(S_),beard='tache',nose='long',face=(.90,1.10),wide=.94,dress=d_mil(S_)),
 kais=dict(sk=(250,200,172),top=(56,78,130),leg=(80,84,110),hair=(248,246,242),hat=h_spike,beard='tache',nose='round',face=(1.06,1.02),wide=1.18,dress=d_mil((56,78,130),GOLD,False,True,(240,150,70)),epau=1),
 ex1=dict(sk=(250,204,176),top=(96,76,110),leg=(80,70,90),hair=(240,238,234),hat=h_side,nose='long',face=(.88,1.14),wide=.88,dress=d_coat((96,76,110),(214,190,140)),facefn=glasses),
 ex2=dict(sk=(244,190,156),top=(70,110,110),leg=(70,80,90),hair=(150,86,50),hat=h_side,beard='full',nose='big',face=(1.16,1.0),wide=1.30,dress=d_coat((70,110,110),(240,200,120),(200,70,70))),
 ex3=dict(sk=(248,198,164),top=(150,96,66),leg=(96,80,80),hair=(70,56,60),hat=h_messy,nose='round',face=(1.0,1.04),wide=1.02,dress=d_coat((150,96,66),(150,180,200),(60,70,110)),facefn=glasses),
 lady=dict(sk=(252,212,184),top=(240,150,90),leg=(58,44,60),hair=(150,84,50),hat=NP.h_mrs((250,214,120)),nose='button',face=(1.0,1.0),wide=.84,dress=gown((240,150,90)),facefn=lash),
 lady2=dict(sk=(226,164,124),top=(150,120,200),leg=(58,44,60),hair=(56,42,48),hat=NP.h_mrs((240,240,250)),nose='button',face=(1.02,1.0),wide=.88,dress=gown((150,120,200)),facefn=lash),
 gent=dict(sk=(248,196,160),top=(110,150,190),leg=(214,200,170),hair=(120,78,50),hat=h_boater,beard='tache',nose='long',face=(.92,1.08),wide=.94,dress=d_coat((110,150,190),(250,240,220),(214,70,80))),
 now1=dict(sk=(196,136,100),top=(255,196,70),leg=(70,110,170),hair=(50,38,44),hat=NP.h_wave,nose='button',face=(1.0,1.0),wide=.84,facefn=lash,dress=d_tee((255,196,70)),shoe=(240,240,244)),
 now2=dict(sk=(250,206,170),top=(90,170,200),leg=(96,104,130),hair=(190,110,56),hat='none',nose='button',face=(1.10,.98),wide=.90,dress=d_tee((90,170,200)),shoe=(230,80,80)),
)
# ------------------------------------------------------------ things
def ujack(x,y,w,h,t=0,a=0):
    """British flag, pole side at x. y = top"""
    c=G.c; f=lambda u,v:(x+u*w,y+v*h+10*math.sin(t*4-u*5)*u*(w/200)); P_=[f(i/10,0) for i in range(11)]+[f(i/10,1) for i in range(10,-1,-1)]; p=poly(*P_); c.drawPath(p,P((50,70,150))); c.save(); c.clipPath(p,True)
    for u in((0,0,1,1),(0,1,1,0)): A_,B_=f(u[0],u[1]),f(u[2],u[3]); c.drawLine(*A_,*B_,LN(h*.22,WH)); c.drawLine(*A_,*B_,LN(h*.08,(214,50,60)))
    for wd,q in((h*.34,WH),(h*.20,(214,50,60))): c.drawPath(sm([f(i/6,.5) for i in range(7)],False),LN(wd,q)); c.drawPath(poly(f(.5,-.1),f(.5,1.1),close=False),LN(wd,q))
    c.restore(); ink(p,6)
def usflag(x,y,w,h,t=0):
    c=G.c; f=lambda u,v:(x+u*w,y+v*h+10*math.sin(t*4-u*5)*u*(w/200)); 
    for j in range(13): c.drawPath(poly(*[f(i/10,j/13) for i in range(11)],*[f(i/10,(j+1.03)/13) for i in range(10,-1,-1)]),P((214,54,60) if j%2==0 else (252,250,244)))
    c.drawPath(poly(*[f(i/10,0) for i in range(5)],*[f(i/10,7/13) for i in range(4,-1,-1)]),P((52,70,140))); [c.drawCircle(*f(.045+i*.062,.06+j*.105),h*.020+1,P(WH)) for i in range(6) for j in range(5)]
    ink(poly(*[f(i/10,0) for i in range(11)],*[f(i/10,1) for i in range(10,-1,-1)]),6)
def pole(x,y,h,k,who,t,z=1.): tube([(x,y),(x,y-h)],13*k,(240,236,226),6*k); G.c.drawCircle(x,y-h-8*k,12*k,P(GOLD)); (ujack if who=='uk' else usflag)(x+7*k,y-h+(1-z)*h*.75,190*k,120*k,t)
def frig(x,y,k,t=0,flip=1,seed=0,fire=0.,ports=9):
    """British steam frigate, sails rolled up. y = waterline, about 1050 long"""
    with at(x,y,k,1.2*math.sin(t*1.1+seed),k*flip):
        c=G.c; c.translate(0,5*math.sin(t*1.5+seed)); [c.drawCircle(60-150*u-14*math.sin(i+t),-330-110*u,18+40*u,P((110,106,124),150*(1-u))) for i in range(6) for u in[(t*.3+i/6+seed*.1)%1]]
        for m,h in((-300,470),(-10,560),(270,500)):
            tube([(m,-90),(m,-h)],15,(150,98,68),6); [ (tube([(m-w,-h*q),(m+w,-h*q)],9,(150,98,68),5),shp(rr(m-w+12,-h*q-2,2*w-24,22,11),(255,250,236),5,.12)) for q,w in((.52,112),(.74,86),(.92,60))]; [line([(m,-h),(m+q*130,-110)],3.4) for q in(-1,1)]
        a=[(270+i*20,-524+6*math.sin(t*6-i)) for i in range(5)]; shp(sm(a+[(p,q+22) for p,q in a[::-1]]),(214,54,60),4.5,0)
        shp(rr(24,-330,70,220,6),(74,72,96),7.5,.16); line([(26,-300),(92,-300)],14,(236,190,90)); tube([(440,-140),(620,-214)],14,(150,98,68),6); line([(610,-210),(270,-470)],4)
        H_=sm([(-520,-160),(-480,-116),(300,-110),(480,-150),(420,20),(380,48),(-440,48),(-500,-40)]); shp(H_,(60,58,82),9,.16,True); c.save(); c.clipPath(H_,True); c.drawRect(R(-560,-84,1100,54),P((250,244,226))); c.drawRect(R(-560,22,1100,50),P((176,82,66))); c.restore(); ink(H_,8)
        for i in range(ports): px=-420+i*94; shp(rr(px-19,-76,38,36,3),(46,42,60),5,0); tube([(px,-56),(px+4,-42)],15,(96,96,118),4)
        if fire>0:
            for i in range(ports): px=-420+i*94; u=cl(fire*1.4-i*.05); u>0 and u<1 and [c.drawCircle(px+q*16,-50+30*u+abs(q)*10,16+40*u,P((255,250,240),230*(1-u))) for q in(-1,0,1)]
        ujack(-520,-268,120,76,t); tube([(-524,-150),(-524,-276)],9,(150,98,68),4)
        line([(-540+i*56,54+7*math.sin(t*4+i*1.2)) for i in range(20)],12,(236,250,252))
def boat(x,y,k,t=0,flip=1,who=('mar1','mar2'),flag=None):
    with at(x,y,k,2*math.sin(t*1.8),k*flip): flag and (tube([(-236,-20),(-236,-400)],9,(150,98,68),4),(ujack if flag=='uk' else usflag)(-232,-398,150,96,t)); [man(w,-110+i*130,60,.36,t,yaw=.5,look=(.7,0),mth='flat',legs=False,seed=i) for i,w in enumerate(who)]; shp(sm([(-280,-50),(-236,-22),(210,-20),(300,-64),(226,54),(-200,58)]),(186,112,70),8.5,.16); line([(-262,-24),(272,-30)],9,(255,220,140)); [tube([(a,-10),(a-60+26*math.sin(t*3),70)],10,(222,178,120),5) for a in(-90,60)]; line([(-310+i*48,60+6*math.sin(t*4+i)) for i in range(13)],11,(236,250,252))
def cannon(x,y,k,flip=1,a=-8,fire=0.):
    with at(x,y,k,0,k*flip):
        fire>0 and [G.c.drawCircle(230+90*fire*q+q*20,-150-20*q+8*math.sin(q*3),30+60*fire,P((255,250,240),230*(1-fire))) for q in range(4)]
        shp(poly((-170,-20),(-150,-60),(40,-96),(60,-60)),(150,96,64),8,.12)
        with at(0,-120,1,a): shp(sm([(-130,-44),(-140,0),(-130,44),(60,34),(200,28),(214,40),(226,0),(214,-40),(200,-28),(60,-34)]),(92,96,120),8.5,.18,True); [line([(q,-40),(q,40)],8,(60,62,84)) for q in(-96,20)]; shp(ell(-150,0,18,18),(92,96,120),7,.1)
        BP.wheel(-10,-72,72,0)
def gun(x,y,k,a,flash=0.):
    """old hunting rifle, muzzle at +x"""
    with at(x,y,k,a): flash>0 and shp(poly(*[(260+(90 if i%2 else 40)*math.cos(i*math.pi/6),-8+(90 if i%2 else 40)*math.sin(i*math.pi/6)) for i in range(12)]),YEL,7,0); shp(sm([(-190,36),(-200,-6),(-120,-16),(-20,-18),(120,-14),(120,4),(-20,6),(-90,14),(-150,44)]),(160,100,64),7,.14); shp(rr(-20,-22,270,15,5),(116,122,146),6,.1); line([(-66,8),(-52,28),(-34,10)],6)
def fence(x,y,k,gap=False):
    [shp(rr(x+i*92*k-9*k,y-116*k,20*k,120*k,4),(206,160,110),6*min(1,k+.2),.1) for i in range(5)]
    for j,q in enumerate((96,54)):
        with at(x-20*k,y-q*k,1,9 if gap and j==0 else 0): shp(rr(0,0,410*k,17*k,4),(222,178,126),6*min(1,k+.2),.1)
def plant(x,y,k,t=0,seed=0): w=5*math.sin(t*2+seed); [shp(sm([(x,y),(x+a*k-8*k,y-b*k*.6),(x+a*k*1.5+w,y-b*k),(x+a*k+12*k,y-b*k*.5)]),(92,166,80) if i%2 else (124,190,90),5*min(1,k+.2),.14) for i,(a,b) in enumerate(((-52,56),(-24,88),(26,90),(54,54),(0,104)))]; seed%3==0 and shp(ell(x+w,y-104*k,11*k,10*k),(252,244,250),4,.1)
def tent(x,y,k,col=(252,246,230)): shp(poly((x-130*k,y),(x-8*k,y-230*k),(x+8*k,y-230*k),(x+130*k,y)),col,7.5*min(1,k+.2),.14); shp(poly((x-26*k,y),(x,y-150*k),(x+26*k,y)),(150,120,110),5*min(1,k+.2),0); [line([(x+q*8*k,y-220*k),(x+q*170*k,y+4)],3.5,(170,140,110)) for q in(-1,1)]
def cabin(x,y,k):
    with at(x,y,k): [shp(rr(-190,-46-i*42,380,44,20),(184,124,80) if i%2 else (200,140,92),6.5,.1) for i in range(5)]; shp(poly((-226,-236),(0,-372),(226,-236)),(150,96,74),8,.12); shp(rr(96,-420,56,120,4),(170,160,160),7,.12); shp(rr(-40,-170,84,170,4),(120,76,60),7,.08); shp(rr(80,-160,74,66,4),(255,232,150),6,0); line([(117,-160),(117,-94)],5)
def dollars(x,y,k,r=0,v='10'):
    with at(x,y,k,r): G.c.drawRect(R(-160,-70,340,170),P((40,20,40),60)); shp(rr(-170,-84,340,170,8),(190,224,170),8,.05); G.c.drawPath(rr(-154,-68,308,138,6),LN(5,(70,130,90))); text('$'+v,0,38,104,(44,110,76),'head')
def board(x,y,k,p=1.,h=1.,r=0,hu='0',pg='1'):
    """the running gag: the score so far"""
    with at(x,y,k,r):
        [tube([(q*150,150),(q*190,420)],20,(170,112,74),7) for q in(-1,1)]; G.c.drawRect(R(-300,-250,630,440),P((40,20,40),70)); shp(rr(-320,-270,640,440,14),(196,134,84),9,.08); shp(rr(-292,-242,584,384,6),(54,92,84),7,.03); text('CASUALTIES',0,-158,86,(250,248,236),'head',mw=540); line([(-250,-128),(250,-124)],6,(220,232,220))
        h>0 and text('HUMANS',-262,-26,84,(250,248,236),'head','l'); h>0 and text(hu,226,-26,100*h+.1,(150,236,150),'head'); p>0 and text('PIGS',-262,92,84,(255,176,186),'head','l'); p>0 and text(pg,226,96,max(1,118*p),(255,214,60),'head')
def scroll(x,y,k,r=0,L=('TREATY','1846'),sub=True):
    with at(x,y,k,r): G.c.drawRect(R(-190,-230,410,500),P((40,20,40),60)); shp(rr(-200,-240,400,490,6),PAP,8,.04); [shp(rr(-226,q,452,44,20),(232,212,160),7.5,.12) for q in(-268,226)]; [text(q,0,-110+i*88,80,IN if i==0 else (190,60,56),'serif',mw=350) for i,q in enumerate(L)]; sub and [line([(-140,46+i*36),(140-i*46,46+i*36)],7,(160,146,140)) for i in range(4)]; shp(ell(110,186,36,36),(206,50,56),6,.14)
def bolt(x,y,k,r=0): 
    with at(x,y,k,r): shp(poly((-20,-220),(70,-220),(20,-70),(90,-70),(-50,200),(-10,-20),(-80,-20)),YEL,9,.1)
def table(x,y,w,h): shp(rr(x-w/2,y,w,40,8),(255,250,240),8,.06); shp(sm([(x-w/2+10,y+30),(x+w/2-10,y+30),(x+w/2+10,y+h),(x+w*.25,y+h-18),(x,y+h),(x-w*.25,y+h-18),(x-w/2-10,y+h)]),(255,246,230),8,.06); [shp(poly((x-w/2+(i+.1)*w/8,y+42),(x-w/2+(i+.55)*w/8,y+100),(x-w/2+(i+1)*w/8,y+42)),((214,54,60),(60,90,170))[i%2],5,0) for i in range(8)]
def cake(x,y,k): [shp(rr(x-w*k,y-h*k,2*w*k,b*k,12*k),q,7*min(1,k+.2),.1) for w,h,b,q in((130,90,90,(255,236,220)),(90,170,84,(255,190,200)))]; [ (tube([(x+a*k,y-170*k),(x+a*k,y-214*k)],9*k,(120,190,230),4),shp(ell(x+a*k,y-228*k,8*k,13*k),YEL,4,0)) for a in(-50,-16,18,52)]
def mug(a,b,ang=0,col=(236,190,90)): shp(rr(a-34,b-70,70,86,8),col,7,.14); shp(sm([(a-40,b-66),(a-30,b-94),(a,b-100),(a+34,b-92),(a+42,b-66)]),(255,252,244),6,.06); line([(a+36,b-50),(a+62,b-42),(a+60,b-10),(a+36,b-4)],9)
def parasol(a,b,k=1.,col=(255,150,160)): 
    with at(a,b,k,14): tube([(0,30),(0,-250)],11,(190,130,90),5); shp(sm([(-180,-210),(-120,-300),(0,-344),(120,-300),(180,-210),(90,-232),(0,-212),(-90,-232)]),col,7.5,.12); [line([(0,-340),(q*92,-232)],4.5,dk(col,.75)) for q in(-1,0,1)]
def binoc(a,b,k=1.,r=0): 
    with at(a,b,k,r): [shp(sm([(q*36-24,-30),(q*36+24,-30),(q*36+32,34),(q*36-32,34)]),(74,70,92),7,.14) for q in(-1,1)]; line([(-12,0),(12,0)],14,GOLD)
def ped(x,y,k,name=True):
    with at(x,y,k): shp(rr(-280,-60,560,64,8),(170,172,186),8,.12); shp(rr(-240,-260,480,204,6),(196,198,210),8,.10); shp(rr(-262,-290,524,40,8),(210,212,222),8,.1)
def tree(x,y,k,col=(70,140,92),fir=True):
    if fir: tube([(x,y),(x,y-60*k)],26*k,(140,92,70),6*min(1,k+.2)); [shp(poly((x-(130-24*i)*k,y-(44+84*i)*k),(x,y-(210+84*i)*k),(x+(130-24*i)*k,y-(44+84*i)*k)),mix(col,(120,180,110),i*.08),6.5*min(1,k+.2),.14) for i in range(4)]
    else: tube([(x,y),(x+8*k,y-240*k)],44*k,(150,102,76),7*min(1,k+.2)); bush(x+6*k,y-190*k,1.9*k,(110,176,84),5,7*min(1,k+.2))
def blockh(x,y,k):
    """the white log blockhouse at English Camp"""
    with at(x,y,k): shp(rr(-110,-150,220,150,3),(250,248,240),7.5,.12); [line([(-108,-150+i*30),(108,-150+i*30)],4,(200,196,190)) for i in range(1,5)]; shp(rr(-150,-270,300,124,3),(250,248,240),7.5,.12); [line([(-148,-270+i*30),(148,-270+i*30)],4,(200,196,190)) for i in range(1,4)]; shp(poly((-176,-266),(0,-356),(176,-266)),(170,120,92),7.5,.12); [shp(rr(a-9,-226,18,34,2),(60,54,70),4,0) for a in(-90,0,90)]; shp(rr(-26,-104,52,104,3),(130,90,72),6,.08)
# ------------------------------------------------------------ painted places
def far(y,col=(150,186,214)): shp(sm([(-80,y+20),(0,y-60),(G.W*.12,y-X(110,140)),(G.W*.24,y-50),(G.W*.40,y-X(150,190)),(G.W*.55,y-60),(G.W*.70,y-X(120,150)),(G.W*.86,y-X(190,240)),(G.W+80,y-50),(G.W+80,y+20)]),col,6,.06); shp(poly((G.W*.82,y-X(172,216)),(G.W*.86,y-X(196,246)),(G.W*.91,y-X(150,190)),(G.W*.865,y-X(158,200))),(248,250,252),0,0)
def grass(y,col,n=60,seed=4): G.c.drawRect(R(-20,y,G.W+40,G.H),P(col)); r=rng(seed); [line([(a,b),(a+7,b-24)],5,dk(col,.78)) for a,b in zip(r.uniform(0,G.W,n),r.uniform(y+24,G.H,n))]
def rows(y0,n=5,col=(168,112,78)):
    for j in range(n): y=y0+j*X(78,120)+j*j*X(4,7); shp(sm([(-60,y+40)]+[(G.W*(i+.5)/9,y-(12 if i%2 else -4)) for i in range(9)]+[(G.W+60,y+40),(G.W+60,y+120),(-60,y+120)]),mix(col,(120,76,60),j*.10),6,.06); [plant(G.W*(i+.5+.25*(j%2))/X(9,6),y+8,(.62+.12*j)*X(1.,1.05),0,i+j) for i in range(X(9,6))]
def p_field():
    sky([(80,178,236),(170,224,244),(255,240,206)],((.14,.10,1.2),(.52,.07,.9),(.86,.14,1.2))); y=G.H*.50; far(y-6); swell(y,(64,166,196),2,4); ripple(y+8,y+60,10); hills(y+X(56,80),((140,190,104),),6,30,.1); [tree(G.W*a,y+X(100,130),k*X(1,.9)) for a,k in((.03,.8),(.09,.6),(.93,.86),(.985,.66))]; cabin(G.W*X(.22,.30),y+X(120,150),X(.86,.86)); fence(X(1120,560),y+X(140,190),X(1.05,1.),True); rows(G.H*X(.68,.64),X(5,6))
def p_farm():
    """Belle Vue sheep farm"""
    sky([(96,184,232),(180,228,240),(255,238,206)],((.2,.10,1.2),(.62,.07,1.),(.92,.15,1.1))); y=G.H*.52; far(y-X(60,90),(160,196,214)); hills(y-X(30,40),((160,206,120),(136,190,104),(118,176,94)),9,50,.10); 
    for a,b in X(((.50,.64),(.90,.66)),((.10,.63),(.74,.66))): x,yy=G.W*a,G.H*b; shp(rr(x-190,yy-160,380,164,3),(252,248,238),8,.08); shp(poly((x-220,yy-156),(x-150,yy-250),(x+150,yy-250),(x+220,yy-156)),(186,90,76),8,.1); [shp(rr(x+q-26,yy-120,52,60,3),(150,200,220),6,0) for q in(-120,120)]; shp(rr(x-32,yy-110,64,112,3),(120,80,66),6,.06)
    r=rng(4); [sheep(a,b,k,0,i%2==0,i) for i,(a,b,k) in enumerate(sorted([(r.uniform(0,G.W),G.H*r.uniform(.67,.80),r.uniform(.42,.62)) for _ in range(X(15,13))],key=lambda q:q[1]))]; grass(G.H*.90,(118,176,94),20)
def p_bayp():
    """Griffin Bay from the shore"""
    sky([(74,172,236),(166,222,244),(255,240,210)],((.12,.12,1.2),(.46,.07,.9),(.80,.13,1.2))); y=G.H*.48; far(y); shp(sm([(-80,y+30),(-40,y-X(50,70)),(G.W*.14,y-X(70,90)),(G.W*.26,y+8),(G.W*.20,y+34)]),(120,176,100),7,.1); swell(y+6,(56,164,196),2,4); swell(y+G.H*.10,(42,144,184),4,8); swell(y+G.H*.24,(32,122,170),6,12); ripple(y+20,G.H,40,5)
def p_hill():
    """the American camp on the bare hilltop"""
    sky([(96,184,236),(178,226,242),(255,238,200)],((.16,.10,1.2),(.58,.06,1.),(.90,.14,1.2))); y=G.H*.46; far(y); swell(y,(64,166,196),2,4); ripple(y+8,y+70,12); hills(y+X(80,110),((190,206,116),(168,194,100)),11,34,.12); [tent(G.W*a,y+X(b,b*1.35),k*X(1,.86)) for a,b,k in X(((.10,170,.62),(.24,150,.5),(.72,150,.5),(.88,176,.66)),((.12,170,.7),(.86,176,.7),(.36,146,.5)))]; grass(G.H*.70,(164,190,98),70)
def p_hilln(): p_hill(); G.c.drawRect(R(0,0,G.W*1.2,G.H*1.2),P((40,44,130),150)); r=rng(5); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H*.36),r.uniform(2,5),P((255,250,220),220)) for i in range(60)]
def p_engc():
    """English Camp: a quiet cove, a white blockhouse, a very neat garden"""
    sky([(110,190,232),(188,230,240),(255,240,212)],((.24,.08,1.1),(.70,.06,1.2))); y=G.H*.46; hills(y-X(70,100),((110,166,120),(86,146,106)),8,50,.05); [tree(G.W*a,y+10,k) for a,k in((.02,.7),(.08,.9),(.40,.6),(.46,.8),(.62,.7),(.96,.9))]; swell(y,(80,176,196),2,3); ripple(y+8,y+80,10); grass(y+X(96,136),(134,190,104),36); blockh(G.W*X(.20,.22),y+X(130,170),X(1.0,.95)); tree(G.W*X(.86,.90),y+X(170,230),X(1.15,1.15),fir=False); None; shp(sm([(-40,G.H*.76),(G.W*.5,G.H*.74),(G.W+40,G.H*.76),(G.W+40,G.H*.82),(-40,G.H*.82)]),(238,216,170),6,.04)
    for i in range(X(6,4)): a=G.W*(i+.5)/X(6,4); w=X(118,104); yy=G.H*.715; shp(ell(a,yy,w,X(38,46)),(96,160,86),7,.1); shp(ell(a,yy,w*.72,X(24,30)),(150,104,80),5,0); [shp(ell(a+w*.56*math.cos(q),yy+X(18,22)*math.sin(q),13,13),((226,70,90),(255,214,90),(255,240,240),(190,120,210))[i%4],4.5,.1) for q in np.arange(0,6.28,.785)]; 
def p_pres():
    grad([(120,170,160),(150,196,180)],0,G.H); y=G.H*.74; [G.c.drawRect(R(a,0,X(46,40),y),P((132,182,170))) for a in np.arange(10,G.W,X(130,120))]; [ (window(x,X(110,330),X(280,250),X(430,560),lambda a,b,c_,d:(G.c.drawRect(R(a,b,c_,d),P((160,216,240))),bush(a+c_*.3,b+d,1.2,(110,170,100),2),bush(a+c_*.8,b+d,1.0,(130,184,104),4)),(250,244,230)),[shp(sm([(x+q*X(140,125)+X(140,125)-20*0,X(70,290)),(x+X(140,125)+q*X(210,170),X(70,290)),(x+X(140,125)+q*X(200,160),X(600,960)),(x+X(140,125)+q*X(120,110),X(560,900)),(x+X(140,125)+q*X(150,130),X(300,560))]),(176,60,70),8,.1) for q in(-1,1)]) for x in X((230,1410),(80,760))]; shp(rr(X(840,440),X(120,380),X(240,200),X(300,260),8),GOLD,8,.12); shp(rr(X(864,460),X(144,400),X(192,160),X(252,220),4),(110,90,110),5,0); shp(ell(X(960,540),X(250,490),44,54),(246,200,170),5,.1); shp(sm([(X(960,540)-60,X(240,480)),(X(960,540)-40,X(180,424)),(X(960,540)+40,X(180,424)),(X(960,540)+60,X(240,480)),(X(960,540)+44,X(222,462)),(X(960,540)-44,X(222,462))]),(248,246,240),5,.1); [shp(rr(x-16,X(528,878),X(312,282),52,6),(250,244,230),6,.08) for x in X((230,1410),(80,760))]; floor(y,(170,84,80),12)
def p_kai():
    grad([(150,54,72),(186,80,84)],0,G.H); y=G.H*.74; r=rng(2); [star(a+(j%2)*70,b,16,(206,110,90),0) for j,b in enumerate(np.arange(40,y,110)) for a in np.arange(30,G.W,140)]; [shp(rr(a,0,X(76,60),y,4),(250,236,206),8,.12) or shp(rr(a-14,y-40,X(104,88),44,4),GOLD,7,.1) for a in X((60,620,1230,1790),(20,1000))]; [shp(rr(a,X(120,380),X(250,230),X(340,320),10),GOLD,9,.14) or shp(rr(a+26,X(146,406),X(198,178),X(288,268),4),(96,130,150),6,0) or shp(sm([(a+X(125,115)-80,X(434,674)),(a+X(125,115)-40,X(330,570)),(a+X(125,115)+40,X(330,570)),(a+X(125,115)+80,X(434,674))]),q,5,.1) or shp(ell(a+X(125,115),X(286,526),38,46),(246,200,170),5,.1) for a,q in zip(X((280,1400),(150,700)),((60,80,130),(120,60,70)))]; floor(y,(206,160,110),14)
def p_quar():
    """the quarterdeck of a British warship"""
    sky([(84,178,236),(172,224,244),(255,240,210)],((.14,.12,1.2),(.52,.07,1.),(.88,.14,1.2))); y=G.H*.46; far(y-4); swell(y,(56,164,196),2,4); ripple(y+10,G.H*.62,16); y=G.H*.64; G.c.drawRect(R(-10,y,G.W+20,G.H),P((226,176,118))); [line([(G.W/2+(i-8)*X(120,90),y),(G.W/2+(i-8)*X(300,240),G.H+10)],5,(170,116,78)) for i in range(17)]; shp(rr(-20,y-X(130,150),G.W+40,34,8),(150,92,64),8,.1); [shp(sm([(a-16,y),(a-8,y-60),(a-20,y-110),(a+20,y-110),(a+8,y-60),(a+16,y)]),(250,246,234),6,.12) for a in np.arange(40,G.W+60,X(118,108))]; shp(rr(-20,y-12,G.W+40,30,4),(150,92,64),7,.1); x=G.W*X(.10,.10); tube([(x,G.H*.80),(x,-40)],X(70,60),(176,116,76),9); [line([(x-34,q),(x+34,q+8)],8,(240,220,180)) for q in np.arange(60,G.H*.7,X(150,200))]; [line([(G.W*.99,y-120),(G.W*.80+i*30,-20)],5) for i in range(4)]
def p_park():
    """Friday Harbor today"""
    sky([(84,184,240),(170,226,246),(255,244,214)],((.18,.10,1.2),(.56,.07,1.),(.90,.13,1.2))); y=G.H*.50; far(y-4,(140,190,190)); swell(y,(64,170,200),2,4); ripple(y+8,G.H*.6,14); 
    for a,k in X(((.12,.8),(.26,.6),(.76,.7),(.90,.9)),((.12,.7),(.88,.7),(.70,.5))): x=G.W*a; yy=y+X(50,60); shp(sm([(x-100*k,yy-20*k),(x+110*k,yy-24*k),(x+80*k,yy+16*k),(x-80*k,yy+16*k)]),(252,250,246),6,.1); tube([(x,yy-20*k),(x,yy-240*k)],8*k,(220,220,226),4); shp(poly((x+8*k,yy-230*k),(x+90*k,yy-50*k),(x+8*k,yy-50*k)),((255,120,90),(255,250,240))[int(a*50)%2],5,.1)
    hills(y+X(110,140),((120,184,108),),6,14,.1); shp(sm([(G.W*.30,G.H+60),(G.W*.42,G.H*.76),(G.W*.58,G.H*.76),(G.W*.70,G.H+60)]),(232,214,184),7,.03); [bush(G.W*a,G.H*.76,k*X(1,.9),(94,164,90),i) for i,(a,k) in enumerate(((.05,1.1),(.17,.8),(.84,.8),(.96,1.1)))]; tree(G.W*X(.03,.02),G.H*.74,X(1.2,1.1)); tree(G.W*.98,G.H*.74,X(1.3,1.1))
# the two channels, a painted map. CH = points in both shapes
def CH(q): return X(dict(sj=(850,560),vi=(330,560),wa=(1640,600),haro=(645,170),ros=(1290,170),h1=(600,980),r1=(1230,980)),dict(sj=(500,960),vi=(130,900),wa=(960,900),haro=(330,420),ros=(780,420),h1=(300,1500),r1=(770,1500)))[q]
def CHP(w): return X(dict(h=[(700,-40),(640,170),(610,400),(560,620),(640,840),(700,1130)],r=[(1330,-40),(1270,180),(1300,420),(1210,640),(1250,860),(1180,1130)]),dict(h=[(330,-40),(330,420),(290,760),(262,980),(310,1240),(330,1960)],r=[(800,-40),(770,420),(792,760),(740,980),(770,1240),(760,1960)]))[w]
def p_chan():
    G.c.clear(skia.Color(96,190,208)); ripple(0,G.H,X(60,80),5,(190,236,240),150); L=(236,214,146); GN=(150,200,116); M=lambda p,q=GN:shp(sm(p),q,9,.08)
    if G.W>G.H: M([(-200,-100),(300,-120),(470,60),(420,260),(500,430),(430,640),(500,860),(400,1240),(-200,1240)]); M([(2100,-100),(1560,-120),(1470,120),(1540,300),(1430,470),(1500,680),(1420,880),(1500,1240),(2100,1240)],(214,206,120)); I_=((1060,330,1.),(1120,560,.7),(960,220,.6),(1100,800,.9),(960,890,.5))
    else: M([(-300,-100),(180,-100),(216,300),(130,560),(190,800),(120,1050),(200,1400),(140,2100),(-300,2100)]); M([(1400,-100),(960,-100),(900,320),(960,600),(880,860),(950,1120),(890,1500),(940,2100),(1400,2100)],(214,206,120)); I_=((610,560,1.),(660,800,.6),(500,430,.6),(620,1300,.9),(480,1480,.55))
    [M([(a-80*k,b+10),(a-50*k,b-60*k),(a+30*k,b-70*k),(a+86*k,b-10*k),(a+40*k,b+56*k),(a-40*k,b+50*k)],(176,210,130)) for a,b,k in I_]; x,y=CH('sj'); k=X(1.0,.98); M([(x-110*k,y-20*k),(x-80*k,y-150*k),(x-10*k,y-180*k),(x+30*k,y-60*k),(x+80*k,y+40*k),(x+130*k,y+150*k),(x+40*k,y+130*k),(x-60*k,y+100*k)],(255,214,96))
PL.update(hilln=p_hilln,field=p_field,farm=p_farm,bayp=p_bayp,hill=p_hill,engc=p_engc,presi=p_pres,kai=p_kai,quar=p_quar,park=p_park,chan=p_chan,rayg=lambda:p_ray((110,190,110),(146,212,136)),rayp=lambda:p_ray((168,120,206),(192,148,222)),rayo=lambda:p_ray((250,150,70),(255,178,98)),raypk=lambda:p_ray((246,140,160),(255,170,184)))
Q0=(None,0); cut.BED.update(hilln=('night',.04),field=('jungle',.03),farm=('jungle',.03),bayp=('sea',.05),hill=('wind',.04),engc=('jungle',.035),presi=Q0,kai=Q0,quar=('sea',.05),park=('jungle',.03),chan=('wind',.04),rayg=Q0,rayp=Q0,rayo=Q0,raypk=Q0)
def squeal(): SR=cut.SR; t=np.arange(int(.42*SR))/SR; f=520+260*np.sin(2*np.pi*3.2*t)-300*t; p=2*np.pi*np.cumsum(f)/SR; return cut.Y.norm((np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*np.clip(t/.03,0,1)*np.clip((.42-t)/.1,0,1)*(.7+.3*np.sin(2*np.pi*34*t)))
def oink(): 
    SR=cut.SR; o=lambda d,f0:(lambda t:cut.Y.lp(np.sign(np.sin(2*np.pi*f0*t))*(.6+.4*np.sin(2*np.pi*46*t))+.6*np.random.default_rng(2).normal(size=len(t)),900)*np.sin(np.pi*t/d)**.6)(np.arange(int(d*SR))/SR); return cut.j((0,o(.16,118),1),(.22,o(.20,96),.9))
cut.FXS.update(oink=oink,squeal=squeal)
if __name__=='__main__':
    W,H=2400,1700; G.W,G.H=W,H; A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(190,220,214)); t=1.3
    pig(330,560,1.,t,mth='smug'); pig(980,560,1.,t,(.6,.2),'smile',ghost=True); pig(1600,560,1.,t,bronze=True,potato=True); pig(2140,560,.8,t,(-.6,0),'o',walk=.2,flip=True,eyes=1.3,hat='party')
    frig(560,1000,.8,t); boat(1360,960,.9,t,flag='us',who=('pick','sol1')); cannon(1840,1000,.9); board(2160,860,.55); cabin(260,1500,.8); blockh(660,1500,.8); gun(1000,1200,1.,-10,1); dollars(1000,1380,.7); spud(1200,1400,1.); scroll(1460,1330,.6); cake(1700,1420,.8); tent(1950,1480,.8); sheep(2160,1500,1.); tree(2320,1500,.6); ped(1300,1640,.4); s.flushAndSubmit(); cv2.imwrite('/tmp/props.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
    A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(190,220,214)); K='cut grif pick adm offi scott pres gov mar1 mar2 mar3 sol1 sol2 sol3 kais ex1 ex2 ex3 lady lady2 gent now1 now2'.split()
    for i,k in enumerate(K): man(k,130+(i%12)*195,780+(i//12)*820,.62,t+i,yaw=(.3,-.3,0)[i%3],mth=('smile','flat','grin')[i%3])
    s.flushAndSubmit(); cv2.imwrite('/tmp/cast.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in 'field farm bayp hill engc presi kai quar park chan'.split(): A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); s.flushAndSubmit(); T.append(cv2.resize(A[...,:3],(W//3,H//3) if W>H else (W//4,H//4),interpolation=cv2.INTER_AREA))
        cv2.imwrite(f'/tmp/pl_{W}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+5]) for i in(0,5)]),cv2.COLOR_RGB2BGR))
