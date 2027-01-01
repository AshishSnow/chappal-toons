"""everything drawn new for the Kentucky meat shower, 1876: people, the cat, the vultures, meat, soap kettle, lab, jar, jerky plane, places"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
def _load(n): s=importlib.util.spec_from_file_location(n+'props',f'/home/claude/ink/{n}/props.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
BR=_load('bray'); PG=_load('pig'); NP,BP,MP=BR.NP,BR.BP,BR.MP
d_coat,gown,bun,fringe,lash,glasses,confetti,hills,floor,window,star,h_side,h_bowler,paper=BR.d_coat,BR.gown,BR.bun,BR.fringe,BR.lash,BR.glasses,BR.confetti,BR.hills,BR.floor,BR.window,BR.star,BR.h_side,BR.h_bowler,MP.paper
grass,fence,tree,stache,walrus,both,env,rub=PG.grass,PG.fence,PG.tree,BR.stache,BR.walrus,BR.both,BR.env,BR.rub
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PK=(255,170,190); PAP=(250,240,212); GOLD=(255,204,70); MEAT=(214,70,74); FAT=(255,232,220); VH=(226,72,66); VB=(74,56,70); CATC=(150,150,176)
# ------------------------------------------------------------ hair, hats, clothes
def h_crouch(rx,ry,cy,hy,fx,yaw,hc,t):
    """a head scarf with a knot, grey-brown hair under it"""
    fringe(rx,ry,cy,hy,fx,hc); q=(250,206,92); shp(sm([(-rx*1.08,cy-ry*.20),(-rx*1.12,cy-ry*.70),(-rx*.60,cy-ry*1.20),(0,cy-ry*1.28),(rx*.60,cy-ry*1.20),(rx*1.12,cy-ry*.70),(rx*1.08,cy-ry*.20),(rx*.84,cy-ry*.62),(0,cy-ry*.82),(-rx*.84,cy-ry*.62)]),q,7.5,.14); [G.c.drawCircle(a*rx,cy+b*ry,10,P((226,90,80))) for a,b in((-.8,-.72),(-.42,-1.0),(0,-1.06),(.42,-1.0),(.8,-.72))]; e=-1 if yaw>=0 else 1; w=6*math.sin(t*3); [shp(sm([(e*rx*.98,cy-ry*.5),(e*rx*1.36,cy-ry*(.72-i*.42)+w),(e*rx*1.44,cy-ry*(.50-i*.42)+w),(e*rx*1.04,cy-ry*.34)]),q,6.5,.12) for i in(0,1)]
def d_crouch(mx,sy,tw,hy,wd,yaw,t):
    gown((96,150,190),(250,244,230))(mx,sy,tw,hy,wd,yaw,t); sw=6*math.sin(t*2.2); shp(sm([(mx-tw*.60,hy-40),(mx+tw*.60,hy-40),(mx+tw*.98,hy+120),(mx+tw*1.04+sw,hy+236),(mx+sw,hy+250),(mx-tw*1.04+sw,hy+236),(mx-tw*.98,hy+120)]),(254,250,238),7,.08); shp(rr(mx-tw*.66,sy+74,tw*1.32,hy-40-sy-74,10),(254,250,238),6.5,.06); [line([(mx+q*tw*.5,sy+80),(mx+q*tw*.56,sy+14)],18,(254,250,238)) for q in(-1,1)]; shp(rr(mx-tw*.80,hy-52,tw*1.6,30,8),(226,90,80),6,.1); shp(sm([(mx-50,hy+60),(mx+50,hy+60),(mx+44,hy+118),(mx,hy+130),(mx-44,hy+118)]),(240,232,214),5,.06)
def h_coon(rx,ry,cy,hy,fx,yaw,hc,t):
    """raccoon cap with a striped tail"""
    e=-1 if yaw>=0 else 1; w=10*math.sin(t*3); [shp(sm([(s*rx*.84,cy-60),(s*rx*1.10,cy-70),(s*rx*1.20,cy+40),(s*rx*1.08,cy+ry*.9),(s*rx*.80,cy+ry*.6)]),hc,7,.12) for s in(-1,1)]
    P_=[(e*rx*.9,hy-10),(e*rx*1.34,hy+60),(e*rx*1.42+w,hy+150),(e*rx*1.34+w*1.6,hy+236)]; tube(P_,58,(168,140,118),8); [line([(lerp(P_[1+i//2][0],P_[2+i//2][0],(i%2)*.5)-26,lerp(P_[1+i//2][1],P_[2+i//2][1],(i%2)*.5)),(lerp(P_[1+i//2][0],P_[2+i//2][0],(i%2)*.5)+26,lerp(P_[1+i//2][1],P_[2+i//2][1],(i%2)*.5)+4)],20,(84,64,64)) for i in range(4)]
    shp(sm([(-rx*1.10,hy+20),(-rx*1.06,hy-80),(-rx*.60,hy-132),(0,hy-142),(rx*.60,hy-132),(rx*1.06,hy-80),(rx*1.10,hy+20),(0,hy+34)]),(168,140,118),7.5,.16); [line([(a*rx,hy-100+40*abs(a)),(a*rx*1.1,hy-60+40*abs(a))],5,(110,84,76)) for a in(-.8,-.5,-.2,.2,.5,.8)]; [line([(a*rx-6,hy+18),(a*rx+4,hy+38)],6,(110,84,76)) for a in(-.9,-.6,-.3,0,.3,.6,.9)]
def wild(col,k=1.):
    """a beard you could lose a squirrel in"""
    def f(fx,ey,ex0,rx,ry,yaw,t): x,y=fx*1.1,ey+70; w=4*math.sin(t*3); shp(sm([(x-rx*1.0-fx*.2,y-60),(x-rx*1.02,y+40),(x-rx*.86*k,y+130*k),(x-rx*.52,y+120*k),(x-rx*.34,y+200*k+w),(x,y+168*k),(x+rx*.30,y+206*k-w),(x+rx*.54,y+120*k),(x+rx*.86*k,y+130*k),(x+rx*1.02,y+40),(x+rx*1.0-fx*.2,y-60),(x+rx*.6,y-4),(x+46,y-10),(x-46,y-10),(x-rx*.6,y-4)]),col,7.5,.14); [line([(x+a,y+50),(x+a*1.2,y+120)],5,dk(col,.74)) for a in(-90,-44,44,90)]; shp(sm([(x,y-14),(x+50,y-20),(x+98,y+16),(x+44,y+22),(x,y+8),(x-44,y+22),(x-98,y+16),(x-50,y-20)]),dk(col,.9),6,.1); line([(x-26,y+36),(x,y+44),(x+26,y+36)],8,(110,40,46))
    return f
def d_buck(mx,sy,tw,hy,wd,yaw,t):
    q=(206,154,98); shp(sm([(mx-tw*.86,sy+34),(mx-tw*1.0,sy+170),(mx-tw*1.04,hy+80),(mx,hy+92),(mx+tw*1.04,hy+80),(mx+tw*1.0,sy+170),(mx+tw*.86,sy+34),(mx,sy+4)]),q,7.5,.12); w=3*math.sin(t*4); [line([(mx-tw*.94+i*tw*.17,hy+78),(mx-tw*.94+i*tw*.17+w,hy+112)],6,dk(q,.7)) for i in range(12)]; [line([(mx-tw*.8+i*tw*.16,sy+112+16*math.sin(i*.5+.6)),(mx-tw*.8+i*tw*.16+w,sy+146+16*math.sin(i*.5+.6))],5,dk(q,.7)) for i in range(11)]; shp(rr(mx-tw*1.0,hy-24,tw*2.0,32,8),(96,60,50),6.5,.1); shp(rr(mx-24,hy-30,48,44,6),GOLD,6,.1); [line([(mx-10,sy+40+i*22),(mx+10,sy+50+i*22)],5,(96,60,50)) for i in range(3)]
def napkin(mx,sy,tw): shp(sm([(mx-60,sy-6),(mx+60,sy-6),(mx+84,sy+90),(mx+40,sy+150),(mx,sy+172),(mx-40,sy+150),(mx-84,sy+90)]),(255,252,244),6.5,.08); [G.c.drawCircle(mx+a,sy+b,6,P((226,90,80))) for a,b in((-50,80),(50,80),(-26,124),(26,124),(0,60))]
def d_nap(col,vest,tie=(200,70,60)): return lambda mx,sy,tw,hy,wd,yaw,t:(d_coat(col,vest,tie)(mx,sy,tw,hy,wd,yaw,t),napkin(mx,sy,tw))
def d_lab(mx,sy,tw,hy,wd,yaw,t): shp(sm([(mx-tw*.86,sy+40),(mx-tw*.98,sy+170),(mx-tw*.96,hy),(mx-tw*1.14,hy+160),(mx,hy+172),(mx+tw*1.14,hy+160),(mx+tw*.96,hy),(mx+tw*.98,sy+170),(mx+tw*.86,sy+40),(mx,sy+4)]),(250,250,246),7.5,.10); line([(mx,sy+90),(mx+4,hy+164)],5); shp(poly((mx-44,sy-2),(mx,sy+96),(mx+44,sy-2)),(206,226,244),6,0); shp(poly((mx-34,sy+8),(mx+34,sy+44),(mx+34,sy+8),(mx-34,sy+44)),(96,70,140),5.5,.1); shp(rr(mx+tw*.26,sy+150,tw*.44,60,6),(238,238,236),5.5,.05); [line([(mx+tw*(.36+.12*i),sy+154),(mx+tw*(.36+.12*i),sy+122)],8,((226,90,80),(70,120,190))[i]) for i in(0,1)]
def h_part(rx,ry,cy,hy,fx,yaw,hc,t): shp(sm([(-rx*1.03,cy),(-rx*1.08,cy-ry*.62),(-rx*.62,cy-ry*1.12),(-rx*.16,cy-ry*1.10),(rx*.02,cy-ry*1.0),(rx*.5,cy-ry*1.14),(rx*1.08,cy-ry*.62),(rx*1.03,cy),(rx*.88,cy-ry*.40),(fx+rx*.34,cy-ry*.72),(fx,cy-ry*.90),(fx-rx*.34,cy-ry*.72),(-rx*.88,cy-ry*.40)]),hc,7.5,.12); line([(0,cy-ry*1.0),(fx*.9,cy-ry*.86)],4.5,dk(hc,.6))
def vandyke(col): return lambda fx,ey,ex0,rx,ry,yaw,t:(shp(sm([(fx*1.1-44,ey+132),(fx*1.1,ey+122),(fx*1.1+44,ey+132),(fx*1.1+26,ey+190),(fx*1.1,ey+226),(fx*1.1-26,ey+190)]),col,6.5,.14),stache(col,1.25)(fx,ey,ex0,rx,ry,yaw,t))
def h_oldhat(rx,ry,cy,hy,fx,yaw,hc,t): NP.swirl(rx,ry,cy,hc); q=(226,190,110); shp(sm([(-rx*.78,hy+2),(-rx*.70,hy-80),(-rx*.30,hy-140),(rx*.20,hy-120),(rx*.62,hy-134),(rx*.78,hy+2)]),q,7.5,.14); line([(-rx*.78,hy-16),(0,hy-6),(rx*.78,hy-16)],22,(150,60,60)); shp(sm([(-rx*1.9,hy+26),(-rx*1.2,hy-22),(0,hy-4),(rx*1.2,hy-22),(rx*1.9,hy+16),(rx*1.3,hy+30),(0,hy+38),(-rx*1.3,hy+32)]),q,7.5,.14); [line([(rx*(1.5+.1*i),hy+14),(rx*(1.6+.12*i),hy+40)],5,dk(q,.8)) for i in range(3)]; line([(rx*.3,hy-60),(rx*.44,hy-84),(rx*.5,hy-52)],6,dk(q,.6))
def h_curly(rx,ry,cy,hy,fx,yaw,hc,t): p=skia.Path(); [p.addCircle(rx*1.02*math.cos(a),cy-ry*.34+ry*.80*math.sin(a),52) for a in np.linspace(math.pi*.98,math.pi*2.02,8)]; p.addPath(sm([(-rx*.96,cy-ry*.4),(-rx*.5,cy-ry*1.1),(rx*.5,cy-ry*1.1),(rx*.96,cy-ry*.4),(fx+rx*.4,cy-ry*.66),(fx,cy-ry*.56),(fx-rx*.4,cy-ry*.66)])); shp(skia.Simplify(p),hc,7.5,.12); [line([(a*rx-14,cy-ry*(.98-.3*abs(a))),(a*rx,cy-ry*(1.08-.3*abs(a))),(a*rx+14,cy-ry*(.98-.3*abs(a)))],5,dk(hc,.66)) for a in(-.7,-.35,0,.35,.7)]
def d_card(col): return lambda mx,sy,tw,hy,wd,yaw,t:(shp(sm([(mx-tw*.86,sy+40),(mx-tw*.98,sy+170),(mx-tw*.98,hy+40),(mx-26,hy+46),(mx-30,sy+120),(mx-56,sy+4)]),col,7,.12),shp(sm([(mx+tw*.86,sy+40),(mx+tw*.98,sy+170),(mx+tw*.98,hy+40),(mx+26,hy+46),(mx+30,sy+120),(mx+56,sy+4)]),col,7,.12),[G.c.drawCircle(mx+38,sy+140+i*56,9,P((250,240,214))) for i in range(3)])
def d_tee(col,mark=None): return lambda mx,sy,tw,hy,wd,yaw,t:(line([(mx-46,sy+4),(mx,sy+28),(mx+46,sy+4)],8,dk(col,.7)),mark and mark(mx,sy+150))
def h_cap(col):
    def f(rx,ry,cy,hy,fx,yaw,hc,t): NP.swirl(rx,ry,cy,hc); shp(sm([(-rx*1.0,hy+14),(-rx*.98,hy-60),(-rx*.5,hy-118),(rx*.5,hy-118),(rx*.98,hy-60),(rx*1.0,hy+14),(0,hy+22)]),col,7.5,.14); shp(sm([(fx-rx*.70,hy+8),(fx,hy+18),(fx+rx*.70,hy+8),(fx*1.5+rx*.66,hy+50),(fx*1.5,hy+64),(fx*1.5-rx*.66,hy+50)]),dk(col,.84),7,.1); meat(fx*.5,hy-46,.34,-10,1,lw=5)
    return f
CAST=cast.CAST; CAST.update(
 crouch=dict(sk=(250,200,168),top=(96,150,190),leg=(96,150,190),hair=(150,120,106),hat=h_crouch,nose='round',face=(1.06,.98),wide=1.04,dress=d_crouch,facefn=lash,shoe=(96,66,60)),
 mr=dict(sk=(236,172,130),top=(214,96,72),leg=(84,104,150),hair=(120,84,64),hat=BP.h_cow,nose='big',face=(1.06,1.02),wide=1.10,dress=PG.d_farm,facefn=walrus((120,84,64)),shoe=(96,66,56)),
 son=dict(sk=(246,190,150),top=(240,206,110),leg=(104,124,90),hair=(150,96,60),hat=h_oldhat,nose='button',face=(.94,1.02),wide=.84,dress=PG.d_farm,shoe=(96,66,56)),
 gent1=dict(sk=(252,190,160),top=(110,76,120),leg=(90,80,100),hair=(210,116,56),hat=lambda *a:(PG.whisk(a[0],a[1],a[2],a[6],.96),h_bowler(*a,col=(84,60,90))),nose='round',face=(1.20,.96),wide=1.42,dress=d_nap((110,76,120),(240,196,110)),facefn=stache((210,116,56),1.2)),
 gent2=dict(sk=(244,204,172),top=(66,120,110),leg=(84,84,96),hair=(64,50,58),hat=lambda *a:(NP.swirl(a[0],a[1],a[2],a[6]),MP.h_top(*a,col=(56,90,90),band=(230,170,80))),nose='long',face=(.82,1.18),wide=.80,dress=d_nap((66,120,110),(230,220,200)),facefn=vandyke((64,50,58))),
 trap=dict(sk=(232,164,124),top=(206,154,98),leg=(150,108,78),hair=(132,84,56),hat=h_coon,nose='big',face=(1.16,1.0),wide=1.40,dress=d_buck,facefn=wild((132,84,56)),shoe=(110,72,56)),
 bran=dict(sk=(250,206,176),top=(250,250,246),leg=(90,84,110),hair=(56,46,60),hat=h_part,nose='long',face=(.94,1.10),wide=.94,dress=d_lab,facefn=both(vandyke((56,46,60)),glasses)),
 kas=dict(sk=(240,186,150),top=(64,72,112),leg=(64,72,112),hair=(206,200,196),hat=h_side,nose='round',face=(1.08,1.04),wide=1.16,dress=d_coat((64,72,112),(214,110,90),(250,240,220)),facefn=both(walrus((214,208,204)),glasses)),
 smith=dict(sk=(250,196,166),top=(150,110,70),leg=(100,84,80),hair=(246,244,240),hat=NP.h_wave if False else MP.h_messy,nose='big',face=(1.02,1.06),wide=1.0,dress=d_coat((150,110,70),(120,160,110),(60,110,90)),facefn=walrus((246,244,240))),
 writer=dict(sk=(250,202,166),top=(206,210,230),leg=(90,80,100),hair=(176,92,46),hat=BP.h_visor,nose='button',face=(1.06,1.0),wide=1.0,dress=BP.d_garter,facefn=stache((150,76,40))),
 ohio=dict(sk=(240,178,142),top=(240,226,190),leg=(80,104,150),hair=(244,242,236),hat=h_oldhat,nose='round',face=(1.0,1.08),wide=1.06,dress=BP.d_over,facefn=wild((246,244,238),.86),shoe=(110,76,60)),
 aprof=dict(sk=(222,164,126),top=(250,244,230),leg=(70,86,126),hair=(80,56,50),hat=h_curly,nose='button',face=(1.02,1.02),wide=.94,dress=d_card((196,110,70)),facefn=glasses,shoe=(230,230,234)),
 fan1=dict(sk=(198,138,102),top=(255,196,70),leg=(70,104,160),hair=(50,38,44),hat=h_cap((60,160,190)),nose='button',face=(1.06,1.0),wide=.96,dress=d_tee((255,196,70),lambda x,y:meat(x,y,.62,-8,0)),shoe=(240,240,244)),
 fan2=dict(sk=(252,206,174),top=(110,190,150),leg=(90,80,110),hair=(226,170,86),hat=lambda *a:(bun(a[0],a[1],a[2],a[5],a[6]),fringe(a[0],a[1],a[2],a[3],a[4],a[6])),nose='button',face=(1.0,1.02),wide=.84,dress=d_tee((110,190,150),lambda x,y:text('1876',x,y+18,64,WH,'head')),facefn=lash,shoe=(226,90,100)),
 fan3=dict(sk=(246,190,156),top=(236,110,110),leg=(84,96,120),hair=(120,80,60),hat=h_cap((236,110,110)),beard='stubble',nose='big',face=(1.12,.98),wide=1.24,dress=d_tee((236,110,110),lambda x,y:text('MEAT',x,y+18,60,WH,'head')),shoe=(70,64,80)),
 fan4=dict(sk=(160,108,84),top=(140,120,210),leg=(70,84,110),hair=(44,34,40),hat=h_curly,nose='round',face=(1.0,1.0),wide=1.0,dress=d_tee((140,120,210)),shoe=(240,240,244)),
)
def man(kind,x,y,s,t,**k): cast.man(kind,x,y,s,t,**k)
# ------------------------------------------------------------ meat
def meat(x,y,k,r=0,v=0,a=1.,lw=7,face=None,t=0):
    """one clean cartoon chunk: red, a white fat edge, a few marbled lines. about 200 wide"""
    F_=[[(-96,-20),(-70,-70),(0,-84),(70,-60),(100,-4),(66,58),(-4,72),(-74,50)],[(-90,-50),(-10,-74),(78,-46),(92,26),(30,70),(-60,62),(-100,10)],[(-80,-64),(20,-60),(90,-30),(70,50),(-10,78),(-92,30)]][v%3]
    with at(x,y,k,r):
        p=sm(F_); shp(p,FAT,lw,.10); c=G.c; c.save(); c.scale(.80,.76); c.drawPath(sm(F_),P(mix(MEAT,(240,110,110),.18*(v%3)))); c.restore(); [line([(a0,b0),(a0+26,b0+10),(a0+48,b0-4)],6,(250,196,190)) for a0,b0 in((-52,-22),(0,10),(-40,30))[:3 if k>.3 else 1]]
        if face: [ (c.drawCircle(q*26,-8,17,P(WH)),c.drawCircle(q*26,-8,17,LN(5)),c.drawCircle(q*26+face[0]*6,-8+face[1]*6,8,P(IN))) for q in(-1,1)]; line([(-14,26),(0,20 if face[2]<0 else 34),(14,26)],6)
def meatrain(T,n=26,v=520,k=.42,seed=3,y1=None,a=1.):
    r=rng(seed); H_=y1 or G.H
    for i in range(n): x=r.uniform(-.02,1.02)*G.W; s=r.uniform(.7,1.3); y=(r.uniform(0,H_+300)+T*v*s)%(H_+300)-150; meat(x+20*math.sin(T*2+i),y,k*s*X(1.,1.05),T*120*(1 if i%2 else -1)+i*40,i)
def ground_meat(y0,y1,n,seed=5,k=.42,x0=0,x1=None): 
    r=rng(seed); L=sorted([(r.uniform(y0,y1),r.uniform(x0,x1 or G.W),r.uniform(.7,1.2),i) for i in range(n)]); [(G.c.drawOval(R(x-70*k*s,y+34*k*s,140*k*s,30*k*s),P((40,60,40),80)),meat(x,y,k*s*(.7+.5*(y-y0)/(y1-y0+1)),0 if i%2 else 12,i)) for y,x,s,i in L]
def forkm(a,b,k=1.,ang=0,v=0,bite=False):
    with at(a,b,k,ang): tube([(0,90),(0,-60)],13,(206,212,226),5); tube([(-26,-96),(-24,-60),(24,-60),(26,-96)],9,(206,212,226),4.5); [tube([(q,-62),(q,-124)],8,(206,212,226),4.5) for q in(-26,0,26)]; meat(0,-132,.62,-8,v) if not bite else meat(14,-126,.44,20,v)
def plate_(x,y,k,v=0): 
    with at(x,y,k): shp(ell(0,0,190,52),(252,250,244),8,.1); shp(ell(0,-4,140,34),(236,240,246),5,0); meat(0,-44,1.1,-4,v)
# ------------------------------------------------------------ the cat
def cat(x,y,s,t,look=(0,0),mth='smile',eyes=1.,fat=0.,chew=False,up=0.,brow=0.,flip=False,green=0.,cheek=0.,item=None,tilt=0.,blink=None,bib=False,seed=0):
    """Mrs. Crouch's cat, sits facing us. y = bottom, about 430 tall. fat 0..1 grows with every meal"""
    c=G.c; ph=t*2.2+seed; br=3*math.sin(ph); q=mix(CATC,(150,206,120),green*.6); st=dk(q,.66); L_=(246,240,240); f=1+.62*fat; sun0=G.sun; c.save(); c.translate(x,y); c.scale(s*(-1 if flip else 1),s); G.sun=sun0*(-1 if flip else 1)
    w=16*math.sin(t*2.6); P_=[(96*f,-26),(178*f,-30),(214*f+w*.4,-96),(188*f+w,-166)]; tube(P_,40,q,7.5); [c.drawCircle(*p_,17,P(st)) for p_ in(P_[1],P_[2],P_[3])]
    shp(sm([(-58,-236),(-96*f,-150),(-124*f,-60),(-104*f,-8),(0,4),(104*f,-8),(124*f,-60),(96*f,-150),(58,-236)]),q,8.5,.13); shp(sm([(-34,-206),(-58*f,-120),(-62*f,-44),(0,-20),(62*f,-44),(58*f,-120),(34,-206)]),L_,0,0); [line([(e*106*f,-120+i*32),(e*74*f,-112+i*32)],11,st) for e in(-1,1) for i in range(3)]
    [shp(ell(e*52*min(f,1.3),-12,40,24),L_,7,.1) for e in(-1,1)]; [line([(e*52*min(f,1.3)+a,-4),(e*52*min(f,1.3)+a,-16)],4) for e in(-1,1) for a in(-12,8)]
    if item: 
        [tube([(e*70*min(f,1.2),-170),(e*92*min(f,1.25),-120),(e*40,-112+br)],36,q,7) for e in(-1,1)]; item(0,-120+br)
    c.save(); c.translate(0,-262+br); c.rotate(tilt+2*math.sin(ph*.5)); cw=6*math.sin(t*13) if chew else 0
    for e in(-1,1): shp(sm([(e*40,-96),(e*108,-158-up*8),(e*124,-36)]) if False else poly((e*34,-92),(e*104,-160-up*10),(e*122,-30)),q,8,.12); G.c.drawPath(poly((e*62,-94),(e*96,-132-up*10),(e*104,-64)),P((250,180,184)))
    ck=max(cheek,.35 if chew else 0); shp(sm([(0,-112),(-70,-100),(-124,-40),(-132-26*ck,24+cw*.5),(-88,78+cw),(0,92+cw),(88,78+cw),(132+26*ck,24+cw*.5),(124,-40),(70,-100)]),q,8.5,.12); [line([(a,-110+abs(a)*.3),(a*.8,-72+abs(a)*.3)],12,st) for a in(-34,0,34)]; [line([(e*126,-4+i*26),(e*94,0+i*24)],10,st) for e in(-1,1) for i in range(2)]
    shp(sm([(0,8),(-34,0),(-66,34+cw*.5),(-40,70+cw),(0,62+cw),(40,70+cw),(66,34+cw*.5),(34,0)]),L_,5,.06); shp(poly((-15,2),(15,2),(0,20)),(240,120,130),5.5,.0)
    if mth=='o': shp(ell(0,48+cw,15,18),(128,34,46),6,0)
    elif mth in('smile','grin'): line([(-30,34+cw),(-15,48+cw),(0,24),(15,48+cw),(30,34+cw)],7); mth=='grin' and shp(sm([(-13,46+cw),(13,46+cw),(10,68+cw),(-10,68+cw)]),(244,120,130),5,.1)
    elif mth=='sad': line([(-24,58+cw),(0,42+cw),(24,58+cw)],7)
    elif mth=='wob': line([(-32+i*13,50+(5 if i%2 else -5)+2*math.sin(t*20+i)) for i in range(6)],7)
    else: line([(-20,44+cw),(20,44+cw)],7)
    for e in(-1,1): [line([(e*72,30+i*12),(e*(170+20*ck),16+i*22+3*math.sin(t*3+i))],3.5) for i in(0,1)]
    bl=((ph*.33+seed*.4)%2.1<.07) if blink is None else blink
    for e in(-1,1):
        ex,ey=e*52,-24
        if bl or eyes<.12: line([(ex-24,ey),(ex,ey+10),(ex+24,ey)],8.5)
        else: p=ell(ex,ey,31,34*min(eyes,1.25)); c.drawPath(p,P((214,240,130))); c.save(); c.clipPath(p,True); px,py=ex+look[0]*12,ey+look[1]*13; c.drawOval(R(px-(9 if eyes<1.15 else 15),py-22,2*(9 if eyes<1.15 else 15),44),P((40,26,34))); c.drawCircle(px-5,py-9,5.5,P(WH)); eyes<.85 and c.drawRect(R(ex-40,ey-60,80,62-34*eyes),P(dk(q,.86))); c.restore(); ink(p,7)
        brow and line([(ex-26,ey-50-up*10-e*brow*12),(ex+26,ey-50-up*10+e*brow*12)],10,st)
    c.restore()
    if bib: shp(sm([(-52,-196),(0,-178),(52,-196),(66,-120),(0,-92),(-66,-120)]),WH,7,.06); meat(0,-138,.26,0,1,lw=8)
    c.restore(); G.sun=sun0
# ------------------------------------------------------------ the vultures
def vhead(t,look=(0,0),mth='flat',eyes=.7,green=0.,cheek=0.,up=0.,talk=0.,seed=0,blink=None):
    """turkey vulture head, origin = base of the neck, ~250 tall"""
    c=G.c; q=mix(VH,(150,196,96),green); shp(sm([(-92,6),(-116,-34),(-70,-52),(-84,-82),(-36,-78),(0,-100),(36,-78),(84,-82),(70,-52),(116,-34),(92,6),(0,24)]),(236,222,214),7.5,.12); tube([(0,-40),(-8,-96),(0,-140)],60,q,8); [line([(-26,-70-i*22),(0,-64-i*22),(26,-70-i*22)],5,dk(q,.72)) for i in range(3)]
    c.save(); c.translate(0,-178); k=cheek; shp(sm([(0,-82),(-58,-66),(-82-26*k,-8+8*k),(-66-34*k,42),(-24,66),(24,66),(66+34*k,42),(82+26*k,-8+8*k),(58,-66)]),q,8,.14); [line([(a,-78),(a*1.3,-98)],5,(80,50,60)) for a in(-20,0,22)]
    o=18*talk+(26 if mth=='open' else 0)+(12 if mth=='o' else 0)
    if o>4: shp(sm([(-30,34),(30,34),(18,72+o),(0,84+o),(-18,72+o)]),(150,44,60),6.5,0)
    shp(sm([(-36,8),(0,-10),(36,8),(38,42),(20,62),(8,98),(-6,98),(-20,62),(-38,42)]),(252,238,206),7.5,.14); [c.drawOval(R(e*16-7,18,14,9),P(IN)) for e in(-1,1)]; line([(-38,44),(-16,58)],5); line([(38,44),(16,58)],5)
    bl=((t*.7+seed*.43)%2.3<.10) if blink is None else blink
    for e in(-1,1):
        ex,ey=e*46,-16
        if bl or eyes<.12: line([(ex-22,ey),(ex,ey+9),(ex+22,ey)],8)
        else: p=ell(ex,ey,27,30*min(1.3,max(eyes,.6))); c.drawPath(p,P((255,252,236))); c.save(); c.clipPath(p,True); c.drawCircle(ex+look[0]*11,ey+look[1]*12,13 if eyes<1.2 else 10,P((40,26,34))); c.drawCircle(ex+look[0]*11-4,ey+look[1]*12-5,4,P(WH)); eyes<.95 and c.drawRect(R(ex-40,ey-60,80,62-34*eyes),P(dk(q,.84))); c.restore(); ink(p,6.5)
        line([(ex-24,ey-36-up*14+e*6),(ex+24,ey-36-up*14-e*6)],9,dk(q,.6))
    c.restore()
def vul(x,y,s,t,fly=False,flap=None,flip=False,tilt=0.,seed=0,item=None,**k):
    """y = feet when it sits, body centre when it flies"""
    c=G.c; c.save(); c.translate(x,y); c.rotate(tilt); c.scale(s*(-1 if flip else 1),s); sun0=G.sun; G.sun=sun0*(-1 if flip else 1); W_=(108,84,96)
    if fly:
        a=(math.sin(t*3.2+seed)*.5) if flap is None else flap
        for e in(-1,1):
            u=-70*a; Q=[(e*40,-60),(e*190,-120+u*.6),(e*360,-100+u*1.2)]; tips=[(e*(430+10*i),-110+44*i+u*(1.5-.12*i)) for i in range(5)]; z=[(e*40,-60),(e*190,-126+u*.6),(e*360,-116+u*1.2)]
            for p_ in tips: tube([(e*330,-70+u*1.1),p_],28,dk(VB,.9),7)
            shp(sm(z+[(e*400,-60+u*1.3),(e*350,20+u),(e*230,30+u*.6),(e*120,56+u*.3),(e*36,60)]),VB,8.5,.10); shp(sm([(e*70,-30),(e*200,-60+u*.6),(e*340,-50+u*1.1),(e*320,10+u),(e*200,20+u*.6),(e*90,40)]),W_,0,.0); [line([(e*(130+60*i),30+u*(.4+.16*i)),(e*(150+56*i),-16+u*(.4+.16*i))],5,VB) for i in range(4)]
        shp(sm([(-30,90),(-60,190),(0,206),(60,190),(30,90)]),VB,8,.12); shp(sm([(0,-96),(-70,-50),(-76,40),(-34,120),(34,120),(76,40),(70,-50)]),VB,8.5,.13); [line([(e*26,112),(e*30,150)],11,(226,170,120)) for e in(-1,1)]; c.translate(0,-54); vhead(t,seed=seed,**k)
    else:
        b=3*math.sin(t*2+seed); [line([(e*36,-60),(e*36,-8)],22) or line([(e*36,-60),(e*36,-8)],12,(232,180,130)) for e in(-1,1)]; [line([(e*36,-8),(e*36+a,2)],11) or line([(e*36,-8),(e*36+a,2)],5,(232,180,130)) for e in(-1,1) for a in(-26,0,26)]
        shp(sm([(-60,-60),(-26,-6),(0,6),(26,-6),(60,-60)]),dk(VB,.86),8,.1); shp(sm([(0,-330+b),(-96,-318+b),(-140,-230),(-120,-110),(-60,-40),(60,-40),(120,-110),(140,-230),(96,-318+b)]),VB,8.5,.13); [shp(sm([(e*70,-334+b),(e*168,-300+b),(e*176,-190),(e*130,-60),(e*84,-20),(e*66,-120)]),dk(VB,1.2),8,.12) for e in(-1,1)]; [line([(e*(96+i*22),-110-20*i),(e*(92+i*20),-50-26*i)],6,VB) for e in(-1,1) for i in range(3)]; item and item(0,-150); c.translate(0,-306+b); vhead(t,seed=seed,**k)
    c.restore(); G.sun=sun0
def vfar(x,y,k,t,seed=0):
    u=14*math.sin(t*3+seed); G.c.drawPath(sm([(x-70*k,y-10*k-u*k),(x-34*k,y-22*k-u*.4*k),(x,y),(x+34*k,y-22*k-u*.4*k),(x+70*k,y-10*k-u*k)],False),LN(13*k,VB)); G.c.drawCircle(x,y+2*k,9*k,P(VH))
# ------------------------------------------------------------ things
def kettle(x,y,k,t=0,stir=True,soap=True):
    """iron kettle of soap over a fire, y = ground"""
    with at(x,y,k):
        [tube([(a,0),(b,-26)],26,(150,100,76),7) for a,b in((-150,110),(150,-110),(-90,40))]; [shp(sm([(a-34,-14),(a-20,-70-12*math.sin(t*9+i)),(a,-120-18*math.sin(t*11+i*2)),(a+22,-66),(a+34,-14)]),((255,150,60),(255,206,80),(255,120,60))[i%3],6,0) for i,a in enumerate((-90,-30,30,90))]
        shp(sm([(-170,-250),(-190,-150),(-120,-66),(0,-44),(120,-66),(190,-150),(170,-250)]),(70,68,90),9,.16,True); shp(ell(0,-250,186,42),(92,90,114),8.5,.1); shp(ell(0,-250,156,30),(252,236,190),6.5,.05); [shp(ell(-90+i*44,-256-10*abs(math.sin(t*3+i)),24+6*math.sin(t*3+i*2),20),(255,250,232),5,.1) for i in range(5)]; line([(-170,-250),(-150,-360),(0,-400),(150,-360),(170,-250)],10,(70,68,90)) if False else None
        if stir: w=50*math.sin(t*3.2); tube([(w*.6,-256),(w+60,-520)],22,(206,154,104),7)
def menu(x,y,k,q=None,old=(),r=0,z=1.,ok=False,note=None):
    """THE RUNNING GAG: today's special. old = crossed-out guesses, q = the new one"""
    with at(x,y,k,r):
        [tube([(e*190,300),(e*120,-250)],26,(176,118,80),7.5) for e in(-1,1)]; G.c.drawRect(R(-236,-320,500,560),P((40,20,40),60)); shp(rr(-250,-336,500,560,12),(196,136,90),9,.08); shp(rr(-222,-308,444,504,6),(56,76,72),7,0); text("TODAY'S SPECIAL",0,-236,58,(255,226,130),'head',mw=400); line([(-180,-206),(180,-206)],6,(240,240,226)); old=old[-3:]
        for i,w in enumerate(old): yy=-146+i*64; text(w,0,yy,50,(206,216,206),'head',mw=380); line([(-170,yy-22),(-40,yy-10),(60,yy-24),(176,yy-12)],9,(240,100,90))
        if q and z>.02:
            L=q.split('|'); 
            with at(0,(-146+len(old)*64+150)/2+20,z,-3): [text(w,0,(i-(len(L)-1)/2)*92+30,96,(150,236,130) if ok else WH,'head',mw=410) for i,w in enumerate(L)]
        note and text(note,0,178,36,(255,226,130),'body',mw=400)
def scope(x,y,k,t=0):
    """brass microscope, y = table"""
    with at(x,y,k): B=(232,180,84); D=(70,66,92); shp(rr(-120,-36,260,38,12),D,8,.12); shp(sm([(90,-30),(130,-130),(120,-260),(60,-330),(30,-310),(76,-240),(84,-140),(50,-30)]),D,8,.14); shp(rr(-110,-140,190,24,6),D,7,.1); meat(-20,-156,.30,0,1,lw=9); c=G.c; c.save(); c.translate(24,-300); c.rotate(-16); shp(rr(-34,-120,68,200,10),B,8,.18,True); shp(rr(-24,-190,48,76,8),B,7.5,.16); shp(rr(-34,-206,68,24,6),D,7,.1); shp(poly((-28,80),(28,80),(16,126),(-16,126)),B,7.5,.14); c.restore(); shp(ell(106,-200,26,26),B,7,.16)
def slide(x,y,r,kind,t=0):
    """what you see through the lens: lung | muscle | cart"""
    shp(ell(x,y,r*1.10,r*1.10),(70,66,92),9,.1); p=ell(x,y,r,r); c=G.c; c.drawPath(p,P(dict(lung=(255,206,206),muscle=(236,120,116),cart=(206,222,246))[kind])); c.save(); c.clipPath(p,True); n=rng(7); d=6*math.sin(t*1.3)
    if kind=='lung':
        for j in range(-3,4):
            for i in range(-3,4): a,b=x+i*r*.36+(j%2)*r*.18+d+n.uniform(-8,8),y+j*r*.32+n.uniform(-8,8); w=r*n.uniform(.12,.17); c.drawCircle(a,b,w,P((255,238,234))); c.drawCircle(a,b,w,LN(7,(206,84,96)))
    elif kind=='muscle':
        for i in range(-5,6): a=x+i*r*.22+d; c.drawPath(sm([(a-10,y-r*1.1),(a+14,y-r*.3),(a-8,y+r*.3),(a+10,y+r*1.1)],False),LN(r*.16,(250,160,150))); [c.drawLine(a-r*.07,y+j*r*.12,a+r*.07,y+j*r*.12+4,LN(5,(190,60,70))) for j in range(-9,10)]
    else:
        for i in range(17): a,b=x+n.uniform(-.85,.85)*r+d,y+n.uniform(-.85,.85)*r; c.drawOval(R(a-r*.13,b-r*.09,r*.26,r*.18),P((246,250,255))); c.drawOval(R(a-r*.13,b-r*.09,r*.26,r*.18),LN(6,(96,120,190))); [c.drawCircle(a+e*r*.045,b,r*.03,P((96,90,160))) for e in(-1,1)]
    c.restore(); ink(p,8); G.c.drawPath(sm([(x-r*.72,y-r*.40),(x-r*.50,y-r*.66),(x-r*.22,y-r*.80)],False),LN(r*.07,WH,210))
def nostoc(x,y,k,t=0,puff=0.,eyes=False):
    """a lump of jelly on the ground, puff 0..1"""
    s=.55+.6*puff; w=6*math.sin(t*5); q=(150,176,96)
    with at(x,y,k): shp(sm([(-170*s-w,0),(-180*s,-60*s),(-110*s,-120*s-w),(-40*s,-96*s),(20*s,-160*s+w),(100*s,-120*s),(170*s+w,-70*s),(176*s,0),(0,14)]),q,8.5,.16,True); [G.c.drawCircle(a*s,b*s,(12+6*(i%2))*s,P((196,216,140))) for i,(a,b) in enumerate(((-110,-50),(-40,-50),(40,-90),(100,-50),(20,-30)))]; G.c.drawPath(sm([(-130*s,-70*s),(-100*s,-98*s),(-70*s,-98*s)],False),LN(10,WH,220))
def frog(x,y,k,t=0,look=(0,0),flip=False):
    with at(x,y,k,0,-k if flip else k): q=(110,190,90); b=5*abs(math.sin(t*4)); [shp(sm([(e*60,-10),(e*130,-60),(e*150,-10),(e*170,4),(e*70,8)]),q,7,.12) for e in(-1,1)]; shp(sm([(-100,-20),(-96,-90),(0,-120-b),(96,-90),(100,-20),(0,6)]),q,8,.14,True); shp(sm([(-70,-16),(0,-50-b),(70,-16),(0,0)]),(226,240,170),0,0); [ (shp(ell(e*50,-122-b,32,32),q,7,.1),G.c.drawCircle(e*50,-124-b,20,P(WH)),G.c.drawCircle(e*50,-124-b,20,LN(5)),G.c.drawCircle(e*50+look[0]*8,-124-b+look[1]*8,10,P(IN))) for e in(-1,1)]; line([(-66,-66),(0,-50),(66,-66)],7)
def eggs(x,y,k,t=0):
    with at(x,y,k): [ (shp(ell(a,b+3*math.sin(t*3+i),40,38),(216,236,226),5.5,.1),G.c.drawCircle(a+4,b+3*math.sin(t*3+i),14,P((60,50,60))),G.c.drawCircle(a-14,b-14,7,P(WH))) for i,(a,b) in enumerate(((-110,0),(-40,10),(34,4),(106,8),(-76,-54),(-4,-60),(70,-54),(-34,-112),(36,-110)))]
def steakmeteor(x,y,k,r=0,t=0,v=0,face=None):
    with at(x,y,k,r): [shp(sm([(-40+i*8,-70+i*10),(-250+i*50+20*math.sin(t*12+i),-30+i*4),(-320+i*70+30*math.sin(t*14+i),10),(-250+i*50,50-i*4),(-40+i*8,70-i*10)]),q,7,0) for i,q in enumerate(((255,120,60),(255,170,70),(255,226,120)))]; meat(0,0,1.,0,v,face=face)
def jar(x,y,k,r=0,lab='OLYMPIA',t=0,glowr=False,sh=True):
    """small glass jar, cork, a pale chunk in clear liquid. y = bottom, 380 tall"""
    with at(x,y,k,r):
        glowr and glow(0,-170,330,(255,240,160),170); c=G.c; shp(rr(-60,-392,120,70,10),(206,154,104),7.5,.14); [c.drawOval(R(a,b,9,7),P((150,100,70))) for a,b in((-40,-370),(-6,-352),(26,-376),(10,-336),(-30,-340))]; p=sm([(-70,-326),(70,-326),(76,-296),(120,-250),(126,-40),(104,0),(-104,0),(-126,-40),(-120,-250),(-76,-296)]); c.drawPath(p,P((214,238,240),236)); c.save(); c.clipPath(p,True); c.drawRect(R(-140,-236+4*math.sin(t*2),280,260),P((250,240,186))); line([(-130,-236),(130,-236)],5,(220,200,130)); c.restore(); meat(4,-176+4*math.sin(t*1.7),.66,10+3*math.sin(t),1,lw=8); ink(p,8.5); c.drawPath(sm([(-96,-230),(-102,-150),(-98,-90)],False),LN(13,WH,220)); shp(rr(-96,-116,192,76,5),PAP,6,.03); text(lab,0,-62,46,(96,60,50),'serif',mw=172)
def beans(x,y,k,n=12,seed=2,t=0): r=rng(seed); [ (lambda a,b,q,z: (lambda: None)() or _bean(x+a*k,y+b*k,k,q,z))(r.uniform(-170,170),r.uniform(-40,40),((214,96,90),(236,140,120),(190,70,80))[i%3],r.uniform(-50,50)) for i in range(n)]
def _bean(x,y,k,q,r=0,face=False):
    with at(x,y,k,r): shp(sm([(-54,0),(-46,-24),(-20,-34),(20,-34),(46,-24),(54,0),(42,22),(20,18),(0,10),(-20,18),(-42,22)]),q,7,.16,True); G.c.drawPath(sm([(-26,-14),(-10,-18),(6,-14)],False),LN(7,WH,220))
def tin(x,y,k,empty=False):
    with at(x,y,k): shp(ell(0,0,230,80),(206,212,226),9,.12); shp(ell(0,-12,200,62),(150,158,180),6,0); empty or beans(0,-22,1.,16); shp(ell(-250,-120,210,120),(206,212,226),9,.1) if False else None
def jerky(x,y,k,r=0,v=0):
    """one wrapped stick of beef jerky"""
    with at(x,y,k,r): q=((226,70,60),(70,130,190),(240,170,60))[v%3]; [shp(poly((e*96,-32),(e*130,-44),(e*120,-14),(e*134,0),(e*120,16),(e*130,44),(e*96,32)),mix(q,WH,.3),6,.06) for e in(-1,1)]; shp(rr(-100,-38,200,76,8),q,7.5,.14,True); shp(rr(-66,-22,132,44,8),(120,52,46),6,.16); k>.5 and text('JERKY',0,14,38,(255,236,200),'head')
def jerkyrain(T,n=22,v=420,k=.40,seed=8):
    r=rng(seed)
    for i in range(n): x=r.uniform(-.02,1.02)*G.W; s=r.uniform(.75,1.25); y=(r.uniform(0,G.H+300)+T*v*s)%(G.H+300)-150; jerky(x+30*math.sin(T*2+i),y,k*s*X(1.,1.1),T*150*(1 if i%2 else -1)+i*50,i)
def goat_(x,y,k,t=0):
    """a plain farm goat, side view with the face to us, chewing. y = feet, 430 tall"""
    with at(x,y,k):
        q=(250,244,232); H_=(176,150,130); [tube([(a,-150),(a,-14)],34,dk(q,.84 if i%2 else 1.),7.5) for i,a in enumerate((-96,-150,60,110)[::-1])]; [shp(rr(a-22,-20,44,22,6),(70,54,60),6,.1) for a in(-96,-150,60,110)]; w=14*math.sin(t*9); shp(sm([(-180,-250),(-230,-290+w),(-214,-236),(-176,-210)]),q,7,.1); shp(sm([(-190,-190),(-180,-262),(-80,-284),(60,-280),(150,-262),(166,-180),(110,-124),(-60,-118),(-150,-130)]),q,9,.14,True); shp(sm([(-90,-280),(0,-282),(20,-220),(-50,-190),(-104,-230)]),(196,140,100),0,0)
        cw=6*math.sin(t*10); c=G.c; c.save(); c.translate(150,-320); c.rotate(3*math.sin(t*2))
        for e in(-1,1): shp(sm([(e*26,-70),(e*40,-130),(e*84,-168),(e*72,-118),(e*58,-64)]),H_,7.5,.16); shp(sm([(e*60,-44),(e*124,-50),(e*140,-20),(e*104,-8),(e*62,-16)]),(226,180,160),7,.12)
        shp(sm([(-34+cw*.5,92),(34+cw*.5,92),(12+cw,158),(-8+cw,162)]),(226,214,200),6.5,.12); shp(sm([(0,-88),(-62,-70),(-76,-10),(-54,58),(-40+cw*.6,104),(40+cw*.6,104),(54,58),(76,-10),(62,-70)]),q,8.5,.12); shp(sm([(-44,40),(0,28),(44,40),(40+cw*.6,98),(-40+cw*.6,98)]),(250,206,196),0,0); [c.drawOval(R(e*16-6,48,12,9),P(IN)) for e in(-1,1)]; line([(-24+cw,80),(0+cw,86),(24+cw,80)],7)
        for e in(-1,1): p=ell(e*36,-22,24,25); c.drawPath(p,P((255,236,150))); c.drawRoundRect(R(e*36-16,-28,32,12),5,5,P((40,26,34))); ink(p,7)
        c.restore()
def plane_(x,y,k,t=0,flip=1,drop=0.):
    """little high-wing plane, nose right"""
    with at(x,y+6*math.sin(t*2),k,-3+1.5*math.sin(t*1.7),k*flip):
        c=G.c; B=(252,250,244); S_=(226,80,70); shp(sm([(-360,-40),(-420,-180),(-350,-186),(-260,-50)]),S_,8,.12); shp(sm([(-400,-30),(-180,-76),(40,-96),(210,-60),(290,-20),(280,40),(120,76),(-100,60),(-380,6)]),B,9,.14,True); line([(-380,-6),(-100,16),(276,10)],15,S_); shp(sm([(10,-94),(50,-168),(150,-166),(206,-62),(20,-56)]),(170,222,238),8,.1); shp(ell(106,-96,32,34),(240,190,150),6,.1); shp(sm([(70,-104),(80,-146),(134,-144),(142,-100)]),(70,110,170),6,.1)
        shp(sm([(-90,-176),(230,-186),(250,-164),(-80,-150)]),S_,8,.1); line([(60,-160),(70,30)],9); [ (line([(a,60),(a+10,110)],9),shp(ell(a+10,122,28,28),(60,54,70),7,.1)) for a in(40,230)]; shp(poly((-430,-44),(-300,-50),(-300,-24),(-430,-16)),S_,7,.1); c.drawOval(R(286,-130,20,270),P((230,236,244),120)); shp(sm([(282,-28),(322,-2),(282,26)]),(90,96,120),7,.1)
def umb(a,b,k=1.,col=(90,150,210),inv=False,t=0,L=None):
    """umbrella held at (a,b). inv = upside down, to catch things"""
    with at(a,b,k): L=L or(240 if not inv else 130); tube([(0,40),(0,-L-10)],12,(120,80,64),5.5); c=G.c; c.save(); c.translate(0,-L); inv and c.scale(1,-1); shp(sm([(-210,30),(-190,-60),(-90,-134),(0,-150),(90,-134),(190,-60),(210,30),(140,8),(70,30),(0,8),(-70,30),(-140,8)]),col,8,.12); [line([(0,-148),(q*72,20)],5,dk(col,.7)) for q in(-1,1)]; c.restore()
def halo(x,y,k): G.c.drawOval(R(x-90*k,y-24*k,180*k,48*k),LN(26*k)); G.c.drawOval(R(x-90*k,y-24*k,180*k,48*k),LN(14*k,(255,226,110)))
def football(x,y,w,h):
    """a field seen from above, w x h"""
    shp(rr(x-w/2,y-h/2,w,h,4),(110,186,96),9,.02); [G.c.drawRect(R(x-w/2+w*i/10,y-h/2+5,w/10,h-10),P((128,202,108))) for i in range(0,10,2)]; [line([(x-w/2+w*i/10,y-h/2+10),(x-w/2+w*i/10,y+h/2-10)],6,WH) for i in range(1,10)]; ink(rr(x-w/2,y-h/2,w,h,4),9)
# ------------------------------------------------------------ painted places
def farmhouse(x,y,k):
    with at(x,y,k): shp(rr(150,-420,70,200,4),(196,110,90),7.5,.12); shp(poly((-280,-236),(-190,-380),(190,-380),(280,-236)),(150,100,96),9,.10); shp(rr(-240,-240,480,240,3),(250,242,222),8,.06); [line([(-236,-240+i*34),(236,-240+i*34)],4,(216,204,184)) for i in range(1,7)]; shp(poly((-310,-150),(-250,-206),(250,-206),(310,-150)),(176,120,104),8,.08); [tube([(a,0),(a,-150)],17,(255,252,240),6.5) for a in(-280,-100,100,280)]; shp(rr(-36,-130,76,130,3),(110,150,130),7,.08); [shp(rr(a,-128,70,66,3),(170,214,230),6.5,0) for a in(-200,136)]; shp(rr(-310,-12,620,24,4),(206,160,116),7,.1)
def p_yard(mess=False):
    sky([(66,168,238),(152,216,246),(255,242,208)],()); y=G.H*.56; glow(G.W*.84,G.H*.13,X(300,260),(255,246,190),230); G.c.drawCircle(G.W*.84,G.H*.13,X(58,60),P((255,246,196))); hills(y-X(20,30),((150,200,160),(132,190,120),(116,178,98)),6,X(80,90),.10); [tree(G.W*a,y+X(70,90),k*X(1.,1.05),(96,170,90),False) for a,k in X(((.05,1.),(.56,.66),(.95,.9)),((.06,.8),(.95,.86)))]; farmhouse(G.W*X(.26,.50),y+X(110,130),X(.92,.94)); grass(y+X(108,128),(142,196,106),80); G.c.drawPath(ell(G.W*.5,G.H*X(.90,.84),G.W*X(.42,.56),X(120,170)),P((206,176,120))); [fence(a,y+X(160,190),X(1.,.9)) for a in X((1290,1660),(780,))]
    if mess: ground_meat(y+X(150,190),G.H*.985,X(34,30),5,X(.44,.46))
def p_yardm(): p_yard(True)
def p_bare():
    """just blue: a clear sky"""
    grad([(44,146,232),(96,190,246),(182,228,250)],0,G.H); glow(G.W*.5,-40,X(760,700),(255,250,220),160)
def p_high():
    """way up above the land"""
    grad([(30,104,206),(84,168,240),(176,222,248)],0,G.H*.72); y=G.H*.80; shp(sm([(-80,y),(G.W*.3,y-X(40,50)),(G.W*.7,y-X(40,50)),(G.W+80,y),(G.W+80,G.H+80),(-80,G.H+80)]),(140,196,120),7,0); r=rng(3); G.c.save(); G.c.clipPath(sm([(-80,y),(G.W*.3,y-X(40,50)),(G.W*.7,y-X(40,50)),(G.W+80,y),(G.W+80,G.H+80),(-80,G.H+80)]),True); [G.c.drawPath(poly((a,b),(a+150,b-26),(a+220,b+44),(a+60,b+74)),P(((206,196,120),(110,176,100),(168,206,120),(214,170,110))[i%4])) for i,(a,b) in enumerate(zip(r.uniform(-100,G.W,34),r.uniform(y-30,G.H,34)))]; line([(G.W*.1,G.H+20),(G.W*.34,y+X(90,140)),(G.W*.6,y+X(70,110)),(G.W*.86,y-30)],20,(96,180,220)); G.c.restore(); [cloud(G.W*a,y-X(30,40)+b,k*X(1.,.9),seed=i+2) for i,(a,b,k) in enumerate(((.10,0,.8),(.46,26,.6),(.86,-10,.9)))]
def p_heaven(): p_ray((255,206,110),(255,232,166)); [cloud(G.W*a,G.H*b,k*X(1.,.9),(255,254,248),(244,210,190),i+2) for i,(a,b,k) in enumerate(((.10,.90,2.),(.50,.97,2.2),(.90,.90,2.)))]
def p_news():
    """newspaper office, New York"""
    y=G.H*X(.74,.70); BR.bricks(y,(206,128,100)); floor(y,(170,112,84)); a,b,w,h=X((150,110,480,430),(70,320,420,480)); window(a,b,w,h,BP.skyl,(110,72,66)); x=X(1180,560); shp(rr(x,X(150,360),X(560,440),X(330,400),6),(250,240,214),8,.04); [shp(rr(x+30+(i%4)*X(128,100),X(180,396)+(i//4)*X(146,178),X(100,80),X(120,150),3),((255,255,250),(226,236,246),(255,236,206))[i%3],5,.03) for i in range(8)]; [line([(x+44+(i%4)*X(128,100),X(216,436)+(i//4)*X(146,178)+j*20),(x+X(116,96)+(i%4)*X(128,100),X(216,436)+(i//4)*X(146,178)+j*20)],5,(150,140,140)) for i in range(8) for j in range(4)]
def p_space():
    grad([(30,24,80),(66,44,126),(120,70,150)],0,G.H); r=rng(6); [G.c.drawCircle(r.uniform(0,G.W),r.uniform(0,G.H),r.uniform(2,6),P((255,250,226),r.uniform(130,255))) for _ in range(150)]; x,y,q=G.W*X(.84,.80),G.H*X(.80,.74),X(190,180); glow(x,y,q*1.9,(140,200,255),150); shp(ell(x,y,q,q),(74,160,226),8,.14); G.c.save(); G.c.clipPath(ell(x,y,q,q),True); [shp(sm([(x+a*q+dx*q*s,y+b*q+dy*q*s) for dx,dy in((-.3,-.2),(.1,-.36),(.36,-.05),(.2,.3),(-.1,.42),(-.3,.12))]),(120,190,100),0,0) for a,b,s in((-.4,-.3,1.),(.35,.2,1.1),(-.2,.7,.7))]; G.c.restore(); ink(ell(x,y,q,q),8)
def shelf(x,y,w,r,z=1.): 
    shp(rr(x,y,w,20,4),(150,96,70),7,.1); q=x+14
    while q<x+w-80*z:
        i=int(r.integers(4)); ww=r.uniform(40,64)*z; hh=r.uniform(70,112)*z
        if i<2: shp(rr(q,y-hh,ww,hh,10),((196,226,226),(236,206,150),(190,210,160),(220,180,200))[int(r.integers(4))],6,.12); shp(rr(q+ww*.2,y-hh-18*z,ww*.6,20*z,4),(180,130,90),5,.1); shp(rr(q+6,y-hh*.55,ww-12,hh*.28,2),PAP,4,0)
        elif i==2: shp(rr(q,y-hh,ww*.7,hh,3),((206,86,76),(84,140,150),(230,180,90))[int(r.integers(3))],6,.1)
        else: shp(ell(q+ww*.5,y-ww*.55,ww*.5,ww*.55),((130,110,150),(200,120,90))[int(r.integers(2))],6,.14)
        q+=ww+12*z
def p_lab():
    """doctor's office with jars, 1876"""
    y=G.H*X(.74,.70); grad([(150,206,190),(180,222,204)],0,y); [line([(x,0),(x,y)],4,(130,188,172)) for x in np.arange(30,G.W,70)]; floor(y,(176,116,86)); r=rng(4); [shelf(a,b,w,r) for a,b,w in X(((90,250,560),(90,430,560),(1270,250,560),(1270,430,560)),((50,420,460),(50,590,460),(570,420,460),(570,590,460)))]; window(X(780,400) if False else X(770,300),X(90,690),X(380,440),X(400,360),BP.skyl,(120,80,70))
def p_ohio():
    """an Ohio farm: red barn, corn field"""
    sky([(96,184,238),(176,224,244),(255,240,206)],((.16,.14,1.1),(.70,.08,.9))); y=G.H*.56; hills(y,((170,206,130),(150,194,110)),8,40,.1); x=G.W*X(.76,.60); yy=y+X(110,140); k=X(1.,.96)
    with at(x,yy,k): shp(poly((-250,0),(-250,-250),(-170,-350),(0,-410),(170,-350),(250,-250),(250,0)),(206,72,64),9,.10); shp(poly((-274,-240),(-184,-356),(0,-424),(184,-356),(274,-240),(246,-232),(166,-334),(0,-394),(-166,-334),(-246,-232)),(250,244,230),7,.06); shp(rr(-90,-180,180,180,3),(250,244,230),7,0); shp(rr(-76,-166,152,166,2),(170,54,54),6,.05); [line([(-76,-166 if e<0 else 0),(76,0 if e<0 else -166)],11,(250,244,230)) for e in(-1,1)]; shp(rr(-38,-320,76,66,3),(70,44,54),7,0)
    grass(yy-4,(170,196,96),50); r=rng(6)
    for j in range(3):
        for i in range(X(17,10)): a=G.W*(i+.5*(j%2))/X(16,9); b=yy+X(70,110)+j*X(70,120); q=X(1.,1.15)+.2*j; tube([(a,b),(a+6,b-110*q)],9*q,(120,160,70),5); [line([(a,b-50*q),(a+e*34*q,b-86*q),(a+e*46*q,b-58*q)],9*q,(134,176,76)) for e in(-1,1)]; shp(ell(a+8,b-92*q,11*q,24*q),(250,206,90),5,.1)
def p_vault():
    """a storage closet: shelves of odd old things"""
    grad([(120,100,140),(150,124,150)],0,G.H); r=rng(12); n=X(4,6); [shelf(a,G.H*(.20+.215*j) if G.W>G.H else G.H*(.13+.145*j),w,r,X(1.35,1.3)) for j in range(n) for a,w in X(((60,540),(660,600),(1320,540)),((40,1000),))]; G.c.drawRect(R(0,G.H*.94,G.W*1.2,G.H),P((110,80,80)))
def p_fest():
    """the town square, 2026"""
    sky([(80,178,240),(160,218,246),(255,242,212)],((.14,.12,1.1),(.86,.10,1.))); y=G.H*.62; L=X([(-20,300,360,(206,110,86)),(300,340,300,(250,206,130)),(1290,330,310,(130,180,170)),(1630,320,370,(226,140,96))],[(-60,330,520,(206,110,86)),(280,260,400,(250,206,130)),(800,330,500,(130,180,170))]); hills(y-X(60,80),((150,200,150),(130,188,112)),6,70,.1); [MP.bld(a,y,w,h,q,i+2,rows=1 if h<380 else 2,aw=((226,90,80),(80,140,190))[i%2]) for i,(a,w,h,q) in enumerate(L)]; grass(y,(150,200,110),60); BP.bunting(X(30,250),X(1.,.9)); G.c.drawPath(ell(G.W*.5,G.H*X(.92,.86),G.W*.6,X(150,210)),P((222,200,150)))
    x=G.W*X(.5,.52); shp(rr(x-X(300,220),y-X(420,470),X(600,440),X(120,130),8),(226,70,66),8,.06); text('MEAT SHOWER FESTIVAL',x,y-X(340,386),X(64,60),WH,'head',mw=X(520,350)); [tube([(x+q*X(280,200),y+10),(x+q*X(280,200),y-X(420,470))],18,(250,244,230),7) for q in(-1,1)]
def p_nite2():
    """the other Transylvania"""
    grad([(40,24,70),(96,50,120),(190,90,130)],0,G.H*.8); mx,my=G.W*X(.74,.72),G.H*X(.24,.30); glow(mx,my,X(360,330),(255,230,170),170); G.c.drawCircle(mx,my,X(110,110),P((255,242,200))); hills(G.H*X(.78,.72),((70,52,96),(54,40,80)),5,X(70,90),.12)
def p_lab2():
    """a clean modern lab"""
    y=G.H*X(.74,.70); grad([(206,226,244),(232,242,250)],0,y); [line([(x,0),(x,y)],4,(186,208,230)) for x in np.arange(0,G.W,X(240,216))]; [line([(0,z),(G.W,z)],4,(186,208,230)) for z in np.arange(60,y,X(180,200))]; floor(y,(150,170,196)); r=rng(9); [shelf(a,b,w,r) for a,b,w in X(((90,300,520),(1300,300,520)),((60,470,420),(590,470,420)))]
def p_kent():
    """painted map: Kentucky"""
    G.c.clear(skia.Color(236,222,178)); r=rng(4); [G.c.drawPath(ell(r.uniform(0,G.W),r.uniform(0,G.H),r.uniform(60,150),r.uniform(40,90)),P((226,208,158))) for i in range(24)]
PL.update(yard=p_yard,yardm=p_yardm,bare=p_bare,high=p_high,heaven=p_heaven,mnews=p_news,space=p_space,mlab=p_lab,ohio=p_ohio,vault=p_vault,fest=p_fest,nite_=p_nite2,mlab2=p_lab2,rgo=lambda:p_ray((250,150,66),(255,184,96)),rgt=lambda:p_ray((60,180,176),(100,206,196)),rgp=lambda:p_ray((150,110,210),(176,140,228)),rgk=lambda:p_ray((244,120,160),(252,154,184)),rgg=lambda:p_ray((110,190,110),(146,214,130)),rgb=lambda:p_ray((70,150,226),(110,184,240)))
MYP=('yard','yardm','bare','high','heaven','mnews','space','mlab','ohio','vault','fest')
if __name__=='__main__':
    what=sys.argv[1]
    if what=='pl':
        for W,H in((1920,1080),(1080,1920)):
            G.W,G.H=W,H; T=[]
            for n in MYP: A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4,H//4) if W>H else (W//6,H//6),interpolation=cv2.INTER_AREA))
            while len(T)%4: T.append(T[0]*0)
            cv2.imwrite(f'/tmp/pl_{"h" if W>H else "v"}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]) if W>H else np.hstack(T[:11]),cv2.COLOR_RGB2BGR))
    else:
        W,H=3000,3000; G.W,G.H=1920,1080; A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(250,240,216)); K=['crouch','mr','son','gent1','gent2','trap','bran','kas','smith','writer','ohio','aprof','fan1','fan2','fan3','fan4']
        [man(k,150+(i%8)*370,700+(i//8)*740,.66,1.3,mth=('smile','grin','flat','smirk')[i%4],yaw=(.3,0,-.3)[i%3]) for i,k in enumerate(K)]
        cat(180,1900,.9,.3); cat(560,1900,.9,.5,fat=.6,chew=True,mth='flat',look=(.5,0)); cat(980,1900,.9,.5,fat=1.,mth='wob',green=.7,eyes=1.3,brow=-.6); vul(1380,1900,.9,.3,mth='flat'); vul(1900,1740,.8,.2,fly=True); vul(2640,1740,.7,.9,fly=True,green=.7,cheek=1.,eyes=1.3)
        kettle(200,2400,.8,.3); menu(620,2260,.62,'BEAR!',('MUTTON','VENISON')); scope(960,2400,.8); slide(1200,2250,100,'lung'); slide(1440,2250,100,'muscle'); slide(1680,2250,100,'cart'); nostoc(1960,2400,.8,0,1.); frog(2260,2400,.8); eggs(2550,2390,.7); jar(2820,2420,.8)
        steakmeteor(420,2600,.8,20); [meat(120+i*190,2850,.8,0,i) for i in range(3)]; tin(840,2800,.7); jerky(1200,2700,1.); jerky(1480,2700,.9,10,1); plane_(1900,2700,.6); umb(2300,2850,.8); umb(2620,2850,.8,(240,120,120),True); forkm(1250,2880,.8); plate_(1500,2880,.7); football(2850,2750,260,130)
        cv2.imwrite('/tmp/props.jpg',cv2.resize(cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR),(2000,2000),interpolation=cv2.INTER_AREA))
