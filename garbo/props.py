"""everything drawn new for Juan Pujol / Garbo 1936-1984: people, cardboard agents, medals, places"""
import sys,importlib.util; sys.path.insert(0,'/home/claude/ink')
from show import *
import cast,world,cut
def _ld(n): s=importlib.util.spec_from_file_location(n+'props',f'/home/claude/ink/{n}/props.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
NP=_ld('norton'); BP,MP=NP.BP,NP.MP; MO=_ld('mona')
man,d_coat,gown,bun,fringe,lash,glasses,paper,confetti,hills,floor,window,star,h_side,h_bowler,h_slick,curl=NP.man,NP.d_coat,NP.gown,NP.bun,NP.fringe,NP.lash,NP.glasses,NP.paper,NP.confetti,NP.hills,NP.floor,NP.window,NP.star,NP.h_side,NP.h_bowler,MO.h_slick,MO.curl
WH=(255,255,255); YEL=(255,214,60); RED=(255,96,84); GRN=(150,236,130); CY=(130,232,255); PK=(255,170,190); PAP=(250,240,212); GOLD=(255,204,70); TAN=(214,166,112); CRM=(255,248,230)
# ------------------------------------------------------------ hats, hair, clothes
def h_beret(rx,ry,cy,hy,fx,yaw,hc,t): h_slick(rx,ry,cy,hy,fx,yaw,hc,t); shp(sm([(-rx*1.10,hy+4),(-rx*1.20,hy-50),(-rx*.60,hy-112),(rx*.40,hy-118),(rx*1.24,hy-62),(rx*1.10,hy-4),(0,hy+12)]),(60,74,120),7.5,.16); line([(rx*.1,hy-114),(rx*.16,hy-138)],10)
def h_hom(rx,ry,cy,hy,fx,yaw,hc,t): MP.h_bald(rx,ry,cy,hy,fx,yaw,hc,t); q=(78,92,84); shp(sm([(-rx*.84,hy+2),(-rx*.76,hy-110),(-rx*.3,hy-138),(0,hy-116),(rx*.3,hy-138),(rx*.76,hy-110),(rx*.84,hy+2)]),q,7.5,.14); line([(-rx*.83,hy-22),(0,hy-12),(rx*.83,hy-22)],28,(50,54,58)); shp(sm([(-rx*1.36,hy-34),(-rx*.8,hy+4),(0,hy+8),(rx*.8,hy+4),(rx*1.36,hy-34),(rx*1.06,hy+26),(0,hy+40),(-rx*1.06,hy+26)]),q,7.5,.14)
def mono(fx,ey,ex0,rx,ry,yaw,t): x=fx+ex0*(1-.34*max(0,yaw)); G.c.drawCircle(x,ey+2,54,LN(11,GOLD)); line([(x+50,ey+24),(x+74,ey+90),(x+50,ey+170)],5,(190,140,50)); [shp(sm([(fx*1.2+q*2,ey+66),(fx*1.2+q*46,ey+58),(fx*1.2+q*92,ey+50),(fx*1.2+q*50,ey+84),(fx*1.2+q*2,ey+84)]),(206,200,196),5.5,.1) for q in(-1,1)]
def tash(col): return lambda fx,ey,ex0,rx,ry,yaw,t:shp(sm([(fx*1.2-60,ey+84),(fx*1.2-30,ey+64),(fx*1.2,ey+70),(fx*1.2+30,ey+64),(fx*1.2+60,ey+84),(fx*1.2,ey+88)]),col,5.5,.1)
def h_tam(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.9,cy-60),(q*rx*1.14,cy-50),(q*rx*1.16,cy+20),(q*rx*.94,cy+24)]),hc,6.5,.12) for q in(-1,1)]; shp(sm([(-rx*.96,hy+6),(-rx*1.34,hy-44),(-rx*.7,hy-104),(rx*.7,hy-104),(rx*1.34,hy-44),(rx*.96,hy+6),(0,hy+16)]),(60,110,90),7.5,.16); line([(-rx*.94,hy-8),(0,hy+2),(rx*.94,hy-8)],16,(210,70,70)); shp(ell(0,hy-112,34,28),(220,70,70),6.5,.16,True)
def fbeard(col): return lambda fx,ey,ex0,rx,ry,yaw,t:(shp(sm([(fx*1.1-rx*.98,ey+10),(fx*1.1-rx*.86,ey+110),(fx*1.1-rx*.4,ey+190),(fx*1.1,ey+214),(fx*1.1+rx*.4,ey+190),(fx*1.1+rx*.86,ey+110),(fx*1.1+rx*.98,ey+10),(fx*1.1+rx*.5,ey+72),(fx*1.1,ey+58),(fx*1.1-rx*.5,ey+72)]),col,7.5,.14),shp(ell(fx*1.1,ey+106,24,15),(150,44,54),5,0))
def h_sgt(rx,ry,cy,hy,fx,yaw,hc,t): h_slick(rx,ry,cy,hy,fx,yaw,hc,t); shp(sm([(-rx*.96,hy+4),(-rx*.7,hy-86),(0,hy-120),(rx*.9,hy-96),(rx*1.0,hy-6),(0,hy+12)]),(150,150,96),7.5,.14); line([(-rx*.9,hy-8),(0,hy-44),(rx*.94,hy-22)],6,(100,104,66)); star(rx*.5,hy-44,22,GOLD,5)
def h_poet(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.84,cy-70),(q*rx*1.28,cy-50),(q*rx*1.36,cy+60),(q*rx*1.16,cy+130),(q*rx*.92,cy+80)]),hc,7,.14) for q in(-1,1)]; shp(sm([(-rx*1.06,cy-10),(-rx*1.14,cy-ry*.7),(-rx*.5,cy-ry*1.22),(rx*.3,cy-ry*1.18),(rx*1.1,cy-ry*.76),(rx*1.06,cy-10),(rx*.8,cy-ry*.44),(fx,cy-ry*.66),(-rx*.7,cy-ry*.36)]),hc,7.5,.12)
def h_dock(rx,ry,cy,hy,fx,yaw,hc,t): [shp(sm([(q*rx*.9,cy-64),(q*rx*1.08,cy-60),(q*rx*1.06,cy+14),(q*rx*.94,cy+18)]),hc,6.5,.12) for q in(-1,1)]; shp(sm([(-rx*.98,hy+10),(-rx*.94,hy-70),(-rx*.4,hy-116),(rx*.4,hy-116),(rx*.94,hy-70),(rx*.98,hy+10),(0,hy+20)]),(70,110,160),7.5,.16); shp(rr(-rx*1.02,hy-24,rx*2.04,44,18),(96,140,190),7,.1)
def h_veil(rx,ry,cy,hy,fx,yaw,hc,t): bun(rx,ry,cy,yaw,hc,1.1); fringe(rx,ry,cy,hy,fx,hc); shp(sm([(-rx*1.1,hy+0),(-rx*.7,hy-60),(0,hy-84),(rx*.7,hy-60),(rx*1.1,hy+0),(0,hy+18)]),(56,48,66),7.5,.12); G.c.drawPath(sm([(-rx*1.08,hy+4),(0,hy+18),(rx*1.08,hy+4),(rx*1.2,cy+30),(rx*.9,cy+96),(0,cy+70),(-rx*.9,cy+96),(-rx*1.2,cy+30)]),P((60,50,74),64)); [shp(ell(rx*.66+a,hy-50+b,18,18),(240,90,110),5,.1) for a,b in((0,0),(24,14),(-8,24))]
def h_grey(rx,ry,cy,hy,fx,yaw,hc,t): h_side(rx,ry,cy,hy,fx,yaw,hc,t)
def d_knit(col): return lambda mx,sy,tw,hy,wd,yaw,t:([line([(mx-tw*.84,sy+70+i*56),(mx,sy+84+i*56),(mx+tw*.84,sy+70+i*56)],12,mix(col,WH,.55)) for i in range(4)],shp(rr(mx-44,sy-16,88,40,16),dk(col,.86),6.5,.1))
def d_shirt(col,br=(120,80,60)): return lambda mx,sy,tw,hy,wd,yaw,t:([line([(mx+q*tw*.50,sy+14),(mx+q*tw*.42,hy+24)],20,br) for q in(-1,1)],[G.c.drawCircle(mx,sy+70+i*50,7,P(IN)) for i in range(4)],[shp(poly((mx,sy+30),(mx+q*50,sy-4),(mx+q*56,sy+40)),dk(col,.92),5.5,.06) for q in(-1,1)])
def d_kilt(mx,sy,tw,hy,wd,yaw,t):
    d_coat((70,110,90),(240,220,170),(210,70,70))(mx,sy,tw,hy,wd,yaw,t); p=sm([(mx-tw*.94,hy-20),(mx+tw*.94,hy-20),(mx+tw*1.16,hy+170),(mx,hy+186),(mx-tw*1.16,hy+170)]); shp(p,(206,70,66),7.5,.12); G.c.save(); G.c.clipPath(p,True); [G.c.drawLine(mx+a,hy-40,mx+a*1.2,hy+200,LN(9,(50,90,80))) for a in range(-160,170,46)]; [G.c.drawLine(mx-240,hy+b,mx+240,hy+b,LN(8,(255,214,100))) for b in(24,80,136)]; G.c.restore(); ink(p,7.5)
def d_scarf(mx,sy,tw,hy,wd,yaw,t): d_coat((130,90,170),(250,236,210),(240,120,90))(mx,sy,tw,hy,wd,yaw,t); shp(sm([(mx-80,sy-14),(mx+80,sy-14),(mx+70,sy+40),(mx+50,sy+190),(mx+10,sy+190),(mx+14,sy+50),(mx-70,sy+36)]),(250,170,70),7,.14)
def d_sgt(mx,sy,tw,hy,wd,yaw,t): line([(mx,sy+40),(mx+3,hy+30)],6); [shp(ell(mx-18,sy+80+i*54,9,9),GOLD,5,.1) for i in range(4)]; [shp(rr(mx+q*tw*.48-34,sy+96,68,62,6),(166,166,110),6,.08) for q in(-1,1)]; shp(rr(mx-tw*.94,hy-30,tw*1.88,30,6),(130,120,70),6,.1); [line([(mx-tw*.9+4,sy+120+i*18),(mx-tw*.74,sy+104+i*18),(mx-tw*.58,sy+120+i*18)],8,GOLD) for i in range(3)]; shp(poly((mx-44,sy-6),(mx,sy+50),(mx+44,sy-6)),(226,214,160),6,0); shp(poly((mx-10,sy+10),(mx+10,sy+10),(mx+14,sy+60),(mx-14,sy+60)),(120,110,70),5,0)
def d_guay(mx,sy,tw,hy,wd,yaw,t): [line([(mx+q*tw*.5,sy+30),(mx+q*tw*.5,hy+16)],6,(206,190,160)) for q in(-1,1)]; [G.c.drawCircle(mx,sy+64+i*50,7,P((170,140,110))) for i in range(5)]; [shp(poly((mx,sy+30),(mx+q*54,sy-6),(mx+q*60,sy+40)),(244,232,206),5.5,.06) for q in(-1,1)]; shp(rr(mx+tw*.2,sy+96,70,60,5),(244,232,206),5.5,.06)
CAST=cast.CAST; BR=(150,98,66); HJ=(48,36,42); SJ=(240,188,142)
CAST.update(
 juan=dict(sk=SJ,top=BR,leg=(92,70,66),hair=HJ,hat=h_slick,nose='long',face=(.94,1.06),wide=.92,dress=d_coat(BR,(90,170,160),(214,60,60))),
 juanf=dict(sk=SJ,top=(250,244,228),leg=(110,120,150),hair=HJ,hat=h_beret,nose='long',face=(.94,1.06),wide=.92,dress=d_shirt((250,244,228)),shoe=(120,80,56)),
 juano=dict(sk=SJ,top=(252,244,222),leg=(150,130,110),hair=(244,240,234),hat=h_grey,nose='long',face=(.98,1.04),wide=1.04,dress=d_guay,facefn=glasses),
 brit=dict(sk=(250,196,166),top=(84,96,130),leg=(70,74,96),hair=(150,110,80),hat=lambda *a:h_bowler(*a,col=(60,58,74)),nose='big',face=(1.02,1.08),wide=1.02,dress=d_coat((84,96,130),(70,76,104),(190,60,80)),facefn=tash((150,104,70))),
 tom=dict(sk=(244,190,150),top=(70,120,130),leg=(70,74,96),hair=(70,50,46),hat=h_slick,nose='round',face=(1.06,1.0),wide=1.06,dress=d_coat((70,120,130),(240,214,140),(80,70,120)),facefn=tash((70,50,46))),
 germ=dict(sk=(248,196,172),top=(92,104,92),leg=(74,80,78),hair=(206,200,196),hat=h_hom,nose='round',face=(1.14,1.0),wide=1.28,dress=d_coat((92,104,92),(150,70,70),(50,54,60)),facefn=mono),
 scot=dict(sk=(252,190,160),top=(70,110,90),leg=(248,238,220),hair=(226,110,48),hat=h_tam,nose='big',face=(1.12,1.0),wide=1.22,dress=d_kilt,facefn=fbeard((226,110,48))),
 sgt=dict(sk=(246,196,156),top=(150,150,96),leg=(150,150,96),hair=(200,150,80),hat=h_sgt,nose='button',face=(1.08,1.0),wide=1.12,dress=d_sgt),
 poet=dict(sk=(190,128,92),top=(130,90,170),leg=(90,70,120),hair=(50,38,46),hat=h_poet,nose='long',face=(.9,1.08),wide=.84,dress=d_scarf),
 liv=dict(sk=(250,200,166),top=(70,110,160),leg=(80,80,104),hair=(150,90,50),hat=h_dock,nose='round',face=(1.06,1.0),wide=1.1,dress=d_knit((70,110,160))),
 wid=dict(sk=(250,208,184),top=(76,66,92),leg=(76,66,92),hair=(190,150,110),hat=h_veil,nose='button',face=(1.0,1.0),wide=.88,dress=gown((76,66,92),(230,220,236)),facefn=lash),
 ag1=dict(sk=(248,200,170),top=(214,84,90),leg=(214,84,90),hair=(232,180,90),hat=h_poet,nose='button',face=(1.0,1.0),wide=.86,dress=gown((214,84,90),(255,236,200)),facefn=lash),
 ag2=dict(sk=(236,180,140),top=(90,140,90),leg=(80,80,90),hair=(120,80,56),hat=h_tam,nose='big',face=(1.08,1.0),wide=1.14,dress=d_coat((90,140,90),(240,220,170)),facefn=fbeard((120,80,56))),
 ag3=dict(sk=(206,146,108),top=(80,90,150),leg=(70,74,110),hair=(50,40,46),hat=NP.h_top,nose='long',face=(.92,1.08),wide=.9,dress=d_coat((80,90,150),(250,214,110))),
 wri=dict(sk=(248,200,168),top=(170,120,80),leg=(80,100,150),hair=(120,80,50),hat=h_poet,nose='round',face=(1.04,1.0),wide=1.0,dress=d_coat((170,120,80),(150,190,210),(80,110,150)),facefn=glasses),
)
AG=('sgt','poet','liv','ag1','ag2','ag3')
# ------------------------------------------------------------ the cardboard agents: the running gag
_CC={}
def _cardimg(kind,num,res,a):
    """one cardboard agent, drawn once and kept as a picture"""
    key=(kind,num,res,repr(sorted(a.items())))
    if key not in _CC:
        W_,H_=int(760*res),int(1290*res); A,su,c=surf(W_,H_); c0=G.c; G.c=c; c.translate(W_/2,H_-40*res); c.scale(res,res); shp(poly((-150,0),(-116,-54),(116,-54),(150,0)),(190,138,88),9,.12)
        f=lambda col,n:skia.ImageFilters.ColorFilter(skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn),skia.ImageFilters.Dilate(n,n))
        for q in(f(IN,24),f(TAN,17)): c.saveLayer(None,skia.Paint(ImageFilter=q)); man(kind,0,-30,1.,1.3,**a); c.restore()
        man(kind,0,-30,1.,1.3,**a)
        if num: shp(rr(-74,-44,148,64,8),PAP,6,.04); text(f'No. {num}',0,4,46,(190,44,48),'head',mw=130)
        su.flushAndSubmit(); _CC[key]=su.makeImageSnapshot(); G.c=c0
    return _CC[key]
def card_(kind,x,y,s,num=None,tip=0.,t=1.3,x_eyes=False,tag=True,**k):
    """a person cut out of cardboard with a stand. y = feet. tip = falling over, degrees"""
    if s<.03: return
    a=dict(yaw=0,breath=0,blink=False,mth='smile',hl=(-150,230),hr=(150,230)); a.update(k); res=.6 if s<.56 else .8 if s<.78 else 1.12; im=_cardimg(kind,num if tag else None,res,a); c=G.c; c.save(); c.translate(x,y); c.rotate(tip); c.scale(s/res,s/res); c.drawImage(im,-im.width()/2,-(im.height()-40*res),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
def iron(x,y,k,r=0):
    with at(x,y,k,r): [shp(poly((q*60-26,-330),(q*60+26,-330),(q*14+20,-130),(q*14-20,-130)),col,6,.05) for q,col in((-1,(40,40,50)),(1,(40,40,50)))]; line([(-34,-330),(-8,-140)],12,(206,60,60)); line([(34,-330),(8,-140)],12,(206,60,60)); shp(ell(0,-122,20,20),(206,210,220),6,.1); p=poly(*[z for a in range(4) for z in[(lambda u,v,a=a:(u*math.cos(a*math.pi/2)-v*math.sin(a*math.pi/2),u*math.sin(a*math.pi/2)+v*math.cos(a*math.pi/2)))(*w) for w in((26,-26),(118,-62),(118,62),(26,26))]]); shp(p,(206,210,220),9,.1); G.c.save(); G.c.scale(.80,.80); shp(p,(52,52,64),0,.10); G.c.restore()
def mbe(x,y,k,r=0):
    with at(x,y,k,r): shp(poly((-70,-330),(70,-330),(28,-130),(-28,-130)),(240,130,160),7,.05); [line([(a,-328),(a*.4,-140)],10,(230,226,230)) for a in(-52,52)]; shp(ell(0,-122,20,20),(226,230,238),6,.1); [shp(poly((-20+0,0),(0,-118),(20,0)) if False else sm([(0,0),(34*math.cos(a)-96*math.sin(a),34*math.sin(a)+96*math.cos(a)),(-112*math.sin(a),112*math.cos(a)),(-34*math.cos(a)-96*math.sin(a),-34*math.sin(a)+96*math.cos(a))]),(226,230,238),7,.12) for a in np.arange(0,6.2,math.pi/2)]; shp(ell(0,0,44,44),(244,246,250),7,.12); shp(poly((-24,16),(-28,-14),(-10,0),(0,-22),(10,0),(28,-14),(24,16)),GOLD,5,.1)
def hen(x,y,k,t=0,flip=False,mth=0,seed=0):
    with at(x,y,k,0,-k if flip else k): n=6*math.sin(t*5+seed); [line([(a,-40),(a,-4),(a+16,0)],9,(240,150,50)) for a in(-14,20)]; shp(sm([(-120,-130),(-90,-190),(-60,-130),(20,-130),(60,-220+n),(104,-220+n),(112,-150),(80,-60),(0,-30),(-80,-60)]),(255,252,242),7.5,.14); shp(sm([(-50,-110),(20,-112),(36,-80),(-10,-58),(-50,-76)]),(240,232,216),6,.1); shp(sm([(56,-214+n),(52,-246+n),(70,-234+n),(80,-256+n),(92,-234+n),(108,-240+n),(102,-212+n)]),(226,60,60),6,.1); shp(poly((106,-196+n),(140,-182+n),(106,-170+n)),(255,180,60),6,.1); shp(ell(104,-160+n,10,16),(226,60,60),5,.1); G.c.drawCircle(84,-194+n,13,P(WH)); G.c.drawCircle(84,-194+n,13,LN(5)); G.c.drawCircle(87,-193+n,6,P(IN))
def guide(x,y,k,r=0):
    with at(x,y,k,r): shp(rr(-176,-226,372,472,8),CRM,8,.03); shp(rr(-196,-240,372,472,10),(60,110,180),9,.06); G.c.drawPath(rr(-178,-222,336,436,6),LN(6,(255,226,140))); [text(q,-10,a,z,(255,246,214),'serif',mw=290) for q,a,z in(('TOURIST',-130,64),('GUIDE TO',-60,60),('ENGLAND',26,88))]; shp(poly((-60,160),(-60,90),(-44,90),(-44,110),(-16,110),(-16,70),(10,46),(36,70),(36,160)),GOLD,6,.1)
def letr(x,y,k,r=0,col=(250,240,214),seal=True):
    with at(x,y,k,r): shp(rr(-170,-108,340,216,6),col,8,.05); line([(-166,-102),(0,22),(166,-102)],6); seal and shp(ell(0,24,26,26),(206,50,56),5.5,.12)
def typew(x,y,k,t=0):
    with at(x,y,k): shp(rr(-120,-310,240,170,4),PAP,7,.03); [line([(-96,-286+i*26),(60-(i*31)%70,-286+i*26)],6,(150,140,150)) for i in range(4)]; shp(rr(-210,-176,420,44,18),(60,62,84),7.5,.14); shp(sm([(-190,-140),(190,-140),(230,0),(-230,0)]),(70,76,104),9,.14,True); [shp(ell(-150+i*50+j*14,-84+j*34+(5 if int(t*12)%7==i and j==1 else 0),17,14),CRM,5,.1) for j in range(2) for i in range(6)]
def radio(x,y,k,t=0,on=True):
    with at(x,y,k): shp(rr(-230,-300,460,300,16),(150,100,70),9,.12,True); shp(ell(-110,-170,84,84),(220,190,140),7.5,.1); [G.c.drawCircle(-110,-170,a,LN(5,(150,110,80))) for a in(24,46,66)]; shp(rr(10,-250,180,90,6),(250,236,170),7,0); a=-60+ (40*math.sin(t*9) if on else 0); line([(100,-166),(100+70*math.sin(math.radians(a)),-166-70*math.cos(math.radians(a)))],7,(206,50,50)); [shp(ell(50+i*100,-90,32,32),(60,56,74),7,.14) for i in(0,1)]; line([(-190,-300),(-240,-470)],9); shp(ell(-240,-476,12,12),RED,5,.1)
def wine(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-40,160),(-44,-10),(-18,-70),(-18,-170),(18,-170),(18,-70),(44,-10),(40,160)]),(70,120,80),8,.16,True); shp(rr(-38,20,76,84,4),PAP,6,.04); text('1 L',0,80,52,(150,30,60),'head'); shp(rr(-22,-196,44,40,6),(190,50,60),6,.1)
def tank(x,y,k,web=0,flip=False):
    with at(x,y,k,0,-k if flip else k):
        tube([(90,-250),(360,-262)],24,(118,126,96),8); shp(sm([(-130,-196),(-100,-290),(90,-296),(140,-200)]),(138,146,108),8.5,.16,True); shp(rr(-40,-318,80,30,8),(118,126,96),7,.1); shp(sm([(-270,-120),(-230,-206),(230,-206),(290,-130),(240,-90),(-240,-90)]),(138,146,108),9,.14); shp(rr(-280,-120,570,122,58),(74,72,84),9,.12); [shp(ell(-216+i*88,-58,38,38),(150,150,130),7,.14) for i in range(6)]
        if web: c=G.c; [line([(300,-262),(300+a,-262+b)],3.4,(250,250,255)) for a,b in((-10,130),(-90,110),(-160,70))]; [line([(300-10*q,-262+130*q),(300-90*q,-262+110*q),(300-160*q,-262+70*q)],3,(250,250,255)) for q in(.4,.7,1.)]
def ship(x,y,k,col=(70,80,110)): 
    with at(x,y,k): shp(poly((-260,-50),(240,-50),(280,-80),(230,10),(-230,10)),col,7,.1); [shp(q,col,6,.08) for q in(rr(-70,-130,130,84,4),rr(-20,-190,60,64,4),rr(-170,-96,60,48,4))]; line([(20,-190),(20,-260)],6)
def wallet(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-130,90),(-150,-20),(-70,-90),(-40,-140),(40,-140),(70,-90),(150,-20),(130,90),(0,110)]),(196,150,90),9,.14,True); line([(-50,-96),(50,-96)],13,(120,76,50)); text('$',0,54,130,(80,120,70),'head')
# ------------------------------------------------------------ painted places
def p_farm():
    sky([(80,176,236),(170,224,244),(255,236,196)],((.14,.12,1.2),(.56,.07,.9),(.88,.16,1.2))); y=G.H*.50; hills(y-X(70,100),((170,190,214),(150,190,140),(186,200,110)),5,90,.07); x=G.W*X(.74,.66); yy=y+X(190,300); shp(rr(x-230,yy-210,460,216,3),(255,240,214),9,.08); shp(sm([(x-270,yy-200),(x-180,yy-310),(x+180,yy-310),(x+270,yy-200)]),(220,110,76),9,.1); [shp(rr(x+q,yy-150,70,76,3),(110,160,190),6.5,0) for q in(-170,100)]; shp(rr(x-44,yy-120,88,124,30),(130,80,64),7,.08); G.c.drawRect(R(-20,yy,G.W+40,G.H),P((226,190,120))); line([(-20,yy),(G.W+20,yy)],7); r=rng(5); [line([(a,b),(a+14,b-6)],5,(190,146,84)) for a,b in zip(r.uniform(0,G.W,50),r.uniform(yy+30,G.H,50))]; a=G.W*X(.20,.20); [tube([(a-X(170,150)+i*X(85,75),yy+10),(a-X(170,150)+i*X(85,75),yy-120)],13,(180,130,90),6) for i in range(5)]; [line([(a-X(180,160),yy-q),(a+X(180,160),yy-q)],9,(180,130,90)) for q in(40,92)]
def room(wall,wall2,fl,win,rug=None): y=G.H*X(.74,.70); grad([wall,wall2],0,y); shp(rr(-20,y-46,G.W+40,50,4),mix(wall2,(90,60,50),.45),7,.06); floor(y,fl); return y
def towers(x,y,w,h,night=True): G.c.drawRect(R(x,y,w,h),P((60,80,140) if night else (176,204,220))); night and G.c.drawCircle(x+w*.76,y+h*.2,26,P((255,246,210))); [shp(rr(x+a*w,y+h*(1-b),w*.22,h,2),(70,70,104) if night else (150,150,170),5,.06) for a,b in((-.04,.34),(.20,.46),(.66,.40),(.86,.5))]; q=(206,170,110); shp(rr(x+w*.44,y+h*.26,w*.17,h,2),q,6,.08); shp(poly((x+w*.42,y+h*.27),(x+w*.525,y+h*.08),(x+w*.63,y+h*.27)),(120,120,140),6,.08); shp(ell(x+w*.525,y+h*.38,w*.066,w*.066),(255,250,226),5,0); line([(x+w*.525,y+h*.38),(x+w*.525,y+h*.34)],4); line([(x+w*.525,y+h*.38),(x+w*.56,y+h*.39)],4)
def p_brit():
    y=room((150,176,160),(176,198,178),(150,96,74),0); a,b,w,h=X((1220,120,380,430),(560,350,360,460)); window(a,b,w,h,roofs,(196,160,116)); a,b=X((250,170),(70,420)); shp(rr(a,b,X(440,380),X(300,300),4),(190,140,80),9,.06); shp(rr(a+24,b+24,X(392,332),X(252,252),2),(210,220,200),6,0); BP.skyl if False else None; G.c.drawRect(R(a+26,b+190,X(388,328),X(84,84)),P((90,150,180))); ship(a+X(220,190),b+205,.58,(110,90,90)); yy=y-X(20,30); x0,w=X((330,1260),(60,960)); shp(rr(x0,yy-X(150,160),w,X(40,44),8),(150,92,66),9,.08); shp(rr(x0+40,yy-X(112,118),w-80,X(250,300),4),(130,78,58),9,.06)
def roofs(x,y,w,h): G.c.drawRect(R(x,y,w,h),P((150,216,244))); G.c.drawCircle(x+w*.78,y+h*.18,30,P((255,240,170))); [(shp(rr(x+a*w,y+h*b,w*.30,h,2),q,5,.06),shp(poly((x+a*w-8,y+h*b+4),(x+a*w+w*.15,y+h*(b-.10)),(x+a*w+w*.30+8,y+h*b+4)),(216,104,76),5,.06)) for a,b,q in((-.08,.58,(255,240,214)),(.20,.50,(255,214,170)),(.48,.62,(250,236,226)),(.74,.54,(255,226,150)))]
def p_germ():
    y=room((110,92,110),(140,112,124),(110,72,70),0); [shp(rr(X(120,40)+i*X(1380,700),X(70,300),X(300,260),y-X(110,340),10),(150,50,66),8,.12) for i in(0,1)]; [[line([(X(120,40)+i*X(1380,700)+j*X(75,65),X(90,320)),(X(120,40)+i*X(1380,700)+j*X(75,65),y-60)],5,(110,34,52)) for j in(1,2,3)] for i in(0,1)]; x=G.W/2; shp(rr(x-X(330,230),X(120,420),X(660,460),X(300,330),4),(170,130,84),9,.06); q=(206,214,190); shp(rr(x-X(304,206),X(146,446),X(608,412),X(248,278),2),q,6,0); shp(sm([(x-170,X(300,620)),(x-120,X(220,540)),(x-30,X(200,510)),(x+60,X(230,560)),(x+40,X(330,650)),(x-60,X(360,690))]),(150,180,140),5,.06); [G.c.drawCircle(x+a,X(290,600)+b,10,P(RED)) for a,b in((-90,0),(10,-30),(100,-60))]; yy=y-X(20,30); x0,w=X((330,1260),(60,960)); shp(rr(x0,yy-X(150,160),w,X(40,44),8),(96,62,56),9,.08); shp(rr(x0+40,yy-X(112,118),w-80,X(250,300),4),(80,52,50),9,.06); lx=x0+X(110,110); glow(lx,yy-X(290,300),X(300,260),(255,226,140),170); tube([(lx,yy-150),(lx,yy-X(270,280))],13,GOLD,6); shp(sm([(lx-90,yy-X(250,260)),(lx-50,yy-X(340,350)),(lx+50,yy-X(340,350)),(lx+90,yy-X(250,260))]),(70,140,110),8,.14)
def p_lisb():
    sky([(64,170,240),(160,222,246),(255,236,196)],((.14,.10,1.1),(.60,.07,.9),(.90,.13,1.1))); y=G.H*.46; swell(y-20,(60,170,206),2,4); r=rng(6); n=X(9,6)
    for j in range(3):
        for i in range(n): w=G.W/n*1.1; x=(i-.3*(j%2))*G.W/n; h=X(170,200)+r.uniform(-30,60); yy=y+X(130,210)+j*X(130,200); q=((255,240,214),(255,206,160),(250,226,140),(246,190,180),(210,230,230))[r.integers(5)]; shp(rr(x,yy-h,w,h+80,2),q,6.5,.05); shp(poly((x-12,yy-h+4),(x+w*.5,yy-h-50),(x+w+12,yy-h+4)),(220,106,74),6.5,.08); [shp(rr(x+w*(.18+.38*a),yy-h+36+b*64,w*.2,40,2),(110,150,180),5,0) for a in(0,1) for b in(0,1)]
    yy=y+X(390,610); G.c.drawRect(R(-20,yy,G.W+40,G.H),P((214,196,180))); line([(-20,yy),(G.W+20,yy)],8); [line([(-20,yy+X(60,90)+i*X(70,120)+0),(G.W+20,yy+X(60,90)+i*X(70,120))],6,(180,160,150)) for i in range(4)]
def p_lib():
    """his room in Lisbon: shelves and a window"""
    y=room((250,214,150),(252,226,172),(176,106,78),0); a,b,w,h=X((1290,120,380,430),(620,350,340,460)); window(a,b,w,h,roofs,(120,160,150)); x0,y0,w,h=X((130,110,760,y-200),(50,380,500,y-470)); shp(rr(x0,y0,w,h,6),(150,94,66),9,.08); n=4; r=rng(3)
    for j in range(n):
        yy=y0+h*(j+1)/n-14; x=x0+26
        while x<x0+w-60: q=r.uniform(26,48); z=r.uniform(.55,.84)*h/n; shp(rr(x,yy-z,q,z,3),((206,70,72),(70,120,170),(240,186,80),(90,150,110),(150,100,170),(250,236,206))[r.integers(6)],5,.06); x+=q+1
        shp(rr(x0+10,yy,w-20,16,3),(120,74,56),6,.06)
def p_glas():
    sky([(120,136,160),(166,180,196),(206,206,200)],((.14,.12,1.5,(190,196,210),(150,160,180)),(.56,.08,1.3,(200,206,216),(160,170,190)),(.92,.16,1.5,(190,196,210),(150,160,180)))); y=G.H*X(.66,.60); w=X(400,370)
    for i in range(X(6,4)): x=-50+i*w; h=X(470,560)+30*(i%2); shp(rr(x,y-h,w,h,2),((150,130,126),(126,118,130),(170,140,120))[i%3],8,.05); [shp(rr(x+w*(.12+.30*a),y-h+50+b*X(120,140),w*.17,X(80,96),3),(255,226,140) if (a+b+i)%3 else (110,130,160),6,0) for a in range(3) for b in range(2)]; [shp(rr(x+w*.7+a*30,y-h-60,22,64,2),(150,90,76),5,.08) for a in(0,1)]
    x=X(760,250); shp(rr(x,y-X(210,230),X(460,560),X(210,230),3),(60,110,90),9,.06); shp(rr(x+20,y-X(200,220),X(420,520),60,5),GOLD,7,.05); text('THE THISTLE',x+X(230,280),y-X(155,174),48,IN,'serif'); [shp(rr(x+q,y-X(124,140),X(110,130),X(84,90),4),(255,226,140),6.5,0) for q in(30,X(320,400))]; shp(rr(x+X(180,225),y-X(130,146),X(100,110),X(130,146),4),(140,60,60),7,.08)
    G.c.drawRect(R(-20,y,G.W+40,G.H),P((136,140,156))); line([(-20,y),(G.W+20,y)],8); r=rng(3); [G.c.drawOval(R(r.uniform(-30,G.W),r.uniform(y+30,G.H),110,20),P((170,182,204),170)) for _ in range(26)]
def p_lond():
    y=room((92,120,130),(120,146,146),(130,84,74),0); a,b,w,h=X((1180,90,440,480),(560,330,400,500)); window(a,b,w,h,towers,(206,190,160)); a,b,w,h=X((180,120,700,400),(50,380,460,420)); shp(rr(a,b,w,h,6),(190,140,90),9,.06); r=rng(4); pts=[(a+w*(.12+.19*(i%5)),b+h*(.24+.27*(i//5))) for i in range(15)]; [line([pts[i],pts[j]],4,(206,60,60)) for i,j in((0,6),(6,2),(2,8),(8,14),(6,11),(11,13),(4,8),(3,7),(7,12))]; [(shp(rr(p[0]-26,p[1]-30,52,60,2),((250,240,214),(206,226,244),(250,206,190))[i%3],5,.03),G.c.drawCircle(p[0],p[1]-4,11,P((120,110,130))),G.c.drawPath(sm([(p[0]-18,p[1]+24),(p[0],p[1]+8),(p[0]+18,p[1]+24)]),P((120,110,130)))) for i,p in enumerate(pts)]
def p_dawn():
    sky([(70,84,120),(140,140,160),(226,190,160)],((.20,.12,1.6,(130,136,160),(96,104,136)),(.66,.10,1.5,(146,146,166),(104,110,140)),(.96,.20,1.4,(130,136,160),(96,104,136)))); y=G.H*.48; r=rng(5); [ship(G.W*a,y+X(14,20)*b,(.16+.13*b)*X(1.,.9),mix((86,96,124),(150,150,166),1-b/3)) for a,b in((.05,1),(.16,2),(.27,1),(.38,2.4),(.50,1.3),(.62,2),(.72,1),(.83,2.6),(.95,1.4))]; swell(y+X(40,50),(96,112,136),2,5); swell(y+G.H*.12,(78,96,124),4,8); [ship(G.W*a,y+G.H*.17,X(.62,.50),(64,72,98)) for a in X((.24,.70),(.30,.80))]; swell(y+G.H*.22,(64,82,112),6,10); G.c.drawPath(sm([(-60,G.H+60),(-60,y+G.H*.36),(G.W*.4,y+G.H*.33),(G.W+60,y+G.H*.38),(G.W+60,G.H+60)]),P((176,156,130))); line([(-60,y+G.H*.36),(G.W*.4,y+G.H*.33),(G.W+60,y+G.H*.38)],7,(226,226,226))
def p_cal():
    sky([(86,180,236),(176,226,244),(255,240,206)],((.16,.11,1.2),(.56,.07,1.),(.90,.14,1.2))); y=G.H*.48; shp(sm([(G.W*.5,y+10),(G.W*.56,y-40),(G.W*.7,y-56),(G.W*.86,y-44),(G.W*1.05,y-60),(G.W*1.05,y+10)]),(252,252,250),6,.06); swell(y,(70,160,196),2,4); ripple(y+10,y+90,16); hills(y+X(110,150),((236,214,150),(190,200,110),(164,188,96)),8,40,.10)
def p_shop():
    y=room((250,170,120),(252,196,140),(206,130,90),0); a,b,w,h=X((1260,110,420,460),(600,330,370,480)); window(a,b,w,h,lambda x,y,w,h:(G.c.drawRect(R(x,y,w,h),P((120,214,240))),G.c.drawRect(R(x,y+h*.7,w,h),P((110,190,110))),[world.palm(x+w*q,y+h*.95,.42,.1,i) for i,q in enumerate((.25,.75))]),(70,150,150)); x0,w=X((130,980),(40,520)); r=rng(4)
    for j in range(3):
        yy=X(290,560)+j*X(160,190); shp(rr(x0,yy,w,24,4),(150,90,66),7,.08); x=x0+30
        while x<x0+w-90: q=((240,90,90),(80,160,190),(255,206,90),(110,180,120),(190,120,190))[r.integers(5)]; z=r.integers(3); (shp(rr(x,yy-88,52,88,3),q,6,.08) if z==0 else shp(sm([(x,yy),(x-4,yy-50),(x+16,yy-84),(x+44,yy-84),(x+64,yy-50),(x+60,yy)]),q,6,.14) if z==1 else (shp(rr(x,yy-60,66,60,4),q,6,.08),line([(x+33,yy-60),(x+33,yy)],7,CRM),line([(x,yy-32),(x+66,yy-32)],7,CRM))); x+=r.uniform(84,112)
PL.update(gfarm=p_farm,brit=p_brit,germ=p_germ,lisb=p_lisb,lib_=p_lib,glas=p_glas,londo=p_lond,dawn=p_dawn,cal=p_cal,shop=p_shop,rayg=lambda:p_ray((110,190,110),(146,214,130)),rayp=lambda:p_ray((150,110,210),(176,140,228)),rayo=lambda:p_ray((250,150,66),(255,184,96)),raypk=lambda:p_ray((244,120,160),(252,154,184)),rayt=lambda:p_ray((60,180,176),(100,206,196)),rayn=lambda:p_ray((70,84,150),(92,108,176)))
if __name__=='__main__':
    for W,H in((1920,1080),(1080,1920)):
        G.W,G.H=W,H; T=[]
        for n in('gfarm','brit','germ','lisb','lib_','glas','londo','dawn','cal','shop'): A,s,c=surf(W,H); G.c=c; c.drawImageRect(plate(n),R(0,0,W,H)); T.append(cv2.resize(A[...,:3],(W//4,H//4) if W>H else (W//6,H//6),interpolation=cv2.INTER_AREA))
        while W>H and len(T)%4: T.append(T[0]*0)
        cv2.imwrite(f'/tmp/gp_{"h" if W>H else "v"}.jpg',cv2.cvtColor(np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]) if W>H else np.hstack(T),cv2.COLOR_RGB2BGR))
        if W<H: break
    W,H=2700,2200; A,s,c=surf(W,H); G.c=c; G.W,G.H=1920,1080; c.clear(skia.Color(250,240,216)); [man(k,150+i*235,720,.62,1.3,mth=('smile','grin','flat')[i%3],yaw=(.3,0,-.3)[i%3]) for i,k in enumerate(('juan','juanf','juano','brit','tom','germ','scot','wid','wri','ag1','ag2'))]; [card_(k,180+i*300,1400,.55,i+1) for i,k in enumerate(('sgt','poet','liv','wid','ag3'))]
    iron(1750,1200,.8); mbe(2020,1200,.8); hen(2300,1300,1.); guide(2540,1180,.6); letr(200,1700,.9); typew(620,1800,1.); radio(1120,1800,.9); wine(1450,1700,1.); tank(1850,1850,1.,1); ship(2350,1800,1.); wallet(2560,1560,.8)
    cv2.imwrite('/tmp/gprops.jpg',cv2.cvtColor(wash(A[...,:3].copy()),cv2.COLOR_RGB2BGR))
