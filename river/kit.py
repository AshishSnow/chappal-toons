"""Chicago 1900: a winter dawn, a dirty river with opinions, four men in top hats, St. Louis, Memphis, a judge. Colors: night violet, ice, hot rose, aqua, lime"""
import sys; sys.path.insert(0,'/home/claude/ink/river'); import base; from base import *; import pk
NI=(38,38,96); NI2=(26,26,70); VI=(92,82,168); VI2=(128,112,200); ICE=(208,234,252); ICE2=(162,204,236); ROS=(255,104,128); ROS2=(216,62,104); PEA=(255,196,178); AQ=(44,186,222); AQ2=(22,140,196); LIM=(206,240,84); LIM2=(120,206,70); SLG=(138,130,62); SLG2=(100,96,48); DIR=(132,92,96); DIR2=(104,70,82); CRE=(255,246,232); GOLD=(255,226,120); INK=(26,20,48); GRY=(150,156,186); SKIN=(252,200,168); SKD=(232,130,112); WOOD=(206,146,112); WOD2=(160,104,92); WOD3=(108,70,80); BRN=(120,76,64); ORG=(255,146,70); RED=ROS; BUT=LIM; PLUM=NI; BRK2=ROS2; PLU2=NI2; GRN2=(52,150,120)
base.CR=CRE; CR=CRE; base.INK=INK
def eyes(o,v,look,lid,ew,pup,gap,brow,skin,bc=INK,wet=0.,y=-138):
    k=pk.c
    for s in(-1,1):
        cx=s*gap+o; cy=y+v; p=el(cx,cy,ew,ew*1.16); fi(p,WHT); k.save(); k.clipPath(p,True); ci(cx+look[0]*ew*.48,cy+look[1]*ew*.5,pup,INK); ci(cx+look[0]*ew*.48+pup*.35,cy+look[1]*ew*.5-pup*.4,pup*.32,WHT); wet and fi(rr(cx-60,cy+ew*.55,120,60),(150,214,250)); fi(rr(cx-70,cy-ew*1.2-70,140,70+ew*2.4*max(0,min(1,lid))),(108,66,46) if skin[0]<160 else mix(skin,SKD,.6)); k.restore()
        h=cy-ew*1.42-max(0,brow)*16; k.drawLine(cx-s*ew*.85,h-(brow*12 if brow>0 else brow*-16 if brow<0 else 0)*(1 if brow>0 else -1),cx+s*ew*1.0,h+(12*brow if brow>0 else 10*brow),ST(bc,15))
def mouth_(o,v,w,talk,grin,sad,y=-52):
    if talk>.06 or grin>.5:
        m=max(talk,.5*grin); u=12*grin-16*sad; p=cv((o-w-10*grin,y+v-u),(o,y+v-4+u*.2),(o+w+10*grin,y+v-u),(o+w*.72,y+v+20+44*m),(o,y+v+28+56*m),(o-w*.72,y+v+20+44*m)); fi(p,(112,24,44)); k=pk.c; k.save(); k.clipPath(p,True); fi(rr(o-w*.8,y+v-16-u*.3,w*1.6,30,6),WHT); k.drawLine(o,y+v-20,o,y+v+14,ST((220,206,190),4)); fi(el(o,y+v+34+56*m,w*.6,26),(240,110,110)); k.restore()
    else: u=14*grin-18*sad; pk.c.drawPath(cv((o-w*.75,y+v-u*.6),(o,y+v+u*.7),(o+w*.75,y+v-u*.6),close=False),ST(mix(SKD,INK,.6),9))
def helmet(c,d):
    def f(w,o,v): 
        fi(cv((-w-16,-112+v*.4),(-w-20,-190),(-w*.7,-262),(0,-286),(w*.7,-262),(w+20,-190),(w+16,-112+v*.4),(w*.86+o*.3,-150),(w*.8+o*.5,-196+v*.4),(o*.6,-208+v*.4),(-w*.8+o*.5,-196+v*.4),(-w*.86+o*.3,-150)),c); [fi(cv((q*(w+18),-150),(q*(w+20),-70),(q*(w-2),-46),(q*(w-16),-96),(q*(w-8),-150)),d) for q in(-1,1)]
        k=pk.c; [k.drawPath(cv((o*.8+q*w*.34,-206),(o*.6+q*w*.34,-250),(o*.3+q*w*.18,-282),close=False),ST(d,9)) for q in(-1,1)]; fi(el(-w*.4,-246,24,10),mix(c,WHT,.35))
    return f
def hair(c,style):
    def f(w,o,v):
        if style=='mess': fi(cv((-w-8,-130),(-w-10,-210),(-w*.9,-262),(-w*.5,-240),(-w*.3,-292),(0,-256),(w*.35,-300),(w*.5,-250),(w*.95,-262),(w+10,-205),(w+8,-130),(w*.8,-180),(w*.3,-196),(-w*.3,-184),(-w*.8,-180)),c)
        if style=='old': [fi(cv((q*(w+2),-100),(q*(w+20),-150),(q*(w+10),-200),(q*(w-10),-190),(q*(w-8),-130)),c) for q in(-1,1)]; fi(el(-w*.3,-226,26,9),WHT,.5)
        if style=='slick': fi(cv((-w-6,-120),(-w-8,-205),(-w*.6,-256),(w*.2,-264),(w*.9,-236),(w+8,-190),(w+6,-120),(w*.84,-176),(w*.1,-214),(-w*.5,-196),(-w*.84,-166)),c); pk.c.drawLine(-w*.4,-204,-w*.2,-256,ST(mix(c,WHT,.3),6))
    return f
def fedora(c,b):
    def f(w,o,v): fi(cv((-w*.9,-200),(-w*.86,-300),(-w*.25,-330),(0,-312),(w*.25,-330),(w*.86,-300),(w*.9,-200)),c); fi(rr(-w*.91,-236,w*1.82,34),b); fi(el(o*.3,-198,w*1.7,20),mix(c,INK,.2))
    return f
def cap_(c,d):
    def f(w,o,v): fi(cv((-w*1.15,-196),(-w*1.1,-262),(-w*.2,-294),(w*.9,-274),(w*1.2,-212),(w*.9,-190)),c); fi(cv((-w*.9+o,-196),(o,-212),(w*.9+o,-196),(w*.9+o*1.6,-172),(o*1.6,-166),(-w*.9+o*1.6,-172)),d); ci(0,-292,10,d)
    return f
def specs(w,o,v,y=-138): [pk.c.drawPath(el(o+q*w*.44,y+v,40,42),ST(INK,8)) for q in(-1,1)]; pk.c.drawLine(o-8,y+v,o+8,y+v,ST(INK,8))
def phones(w,o,v): pk.c.drawPath(cv((-w-10,-130),(-w-4,-240),(0,-300),(w+4,-240),(w+10,-130),close=False),ST(INK,14)); [fi(rr(q*(w+10)-22,-176,44,84,18),INK) for q in(-1,1)]; [fi(rr(q*(w+10)-12,-160,24,52,10),RED) for q in(-1,1)]
def jaw(w,j=.8,h=226): return cv((-w*.9,-h*.92),(0,-h),(w*.9,-h*.92),(w,-h*.55),(w*j,-h*.10),(0,0),(-w*j,-h*.10),(-w,-h*.55))
def b_coat(c,v_,tie,belly=1.):
    def f(K,W,fl):
        fi(cv((-W*.8,-414),(0,-440),(W*.8,-414),(W*1.06*belly,-280),(W*1.0*belly,-150),(-W*1.0*belly,-150),(-W*1.06*belly,-280)),c); fi(pg((-46,-432),(46,-432),(0,-250)),v_); tie=='bow' and ([fi(pg((0,-414),(q*44,-438),(q*44,-392)),RED) for q in(-1,1)],ci(0,-414,10,mix(RED,INK,.3))) ; tie not in('bow',None) and fi(pg((-12,-426),(12,-426),(20,-300),(0,-270),(-20,-300)),tie); [fi(pg((q*46,-434),(q*70,-400),(q*8,-240),(0,-250)),mix(c,INK,.25)) for q in(-1,1)]; [ci(0,-226+i*40,8,INK) for i in range(2)]
    return f

def visor(w,o,v):
    [fi(cv((q*(w-4),-86),(q*(w+24),-120),(q*(w+20),-172),(q*(w+2),-178),(q*(w-8),-130)),(236,232,226)) for q in(-1,1)]; fi(el(-w*.38,-222,22,8),WHT,.5)
    fi(cv((-w-4,-166+v*.3),(0,-184+v*.3),(w+4,-166+v*.3),(w+4,-142+v*.3),(0,-158+v*.3),(-w-4,-142+v*.3)),PLUM); fi(cv((-w*.95+o*.4,-160+v*.4),(o*.6,-176+v*.4),(w*.95+o*.4,-160+v*.4),(w*1.22+o,-128+v),(o*1.4,-146+v),(-w*1.22+o,-128+v)),(44,150,92))
def h_(w): return 196
def boater(c,b):
    def f(w,o,v): [fi(cv((q*(w+2),-120),(q*(w+6),-180),(q*(w-12),-206),(q*(w-16),-150)),(94,52,38)) for q in(-1,1)]; fi(rr(-w*.92,-306,w*1.84,100,10),c); fi(rr(-w*.93,-248,w*1.86,34),b); fi(el(o*.3,-210,w*1.62,18),mix(c,WOD2,.35)); fi(el(o*.3,-216,w*1.62,18),c)
    return f
def slouch(c,b):
    def f(w,o,v): fi(cv((-w*.84,-196),(-w*.92,-290),(-w*.4,-336),(0,-306),(w*.4,-340),(w*.9,-286),(w*.84,-196)),c); fi(rr(-w*.86,-232,w*1.72,28),b); fi(cv((-w*1.9,-232),(-w*1.2,-196),(0,-208),(w*1.2,-196),(w*1.9,-232),(w*1.2,-168),(0,-182),(-w*1.2,-168)),mix(c,INK,.15))
    return f
def goggles(c):
    def f(w,o,v): fi(cv((-w-10,-120),(-w-12,-200),(-w*.6,-270),(0,-286),(w*.6,-270),(w+12,-200),(w+10,-120),(w*.9,-176),(0,-204),(-w*.9,-176)),c); pk.c.drawPath(cv((-w-8,-206),(o*.4,-226),(w+8,-206),close=False),ST(INK,14)); [(ci(o*.5+q*40,-226,36,INK),ci(o*.5+q*40,-226,26,(130,214,226)),fi(el(o*.5+q*40-8,-236,8,5),WHT)) for q in(-1,1)]
    return f
def pony(c,hat):
    def f(w,o,v): fi(cv((w-6,-180),(w+70,-210),(w+96,-120),(w+66,-20),(w+40,-70),(w+20,-130)),c); fi(cv((-w-8,-70),(-w-10,-190),(0,-236),(w+10,-190),(w+8,-90),(w*.8,-166),(0,-186),(-w*.8,-160)),c); fi(cv((-w*1.02,-176),(-w*.98,-256),(0,-292),(w*.98,-256),(w*1.02,-176),(0,-204)),hat); fi(cv((-w*.9+o,-186),(o,-210),(w*.9+o,-186),(w*.94+o*1.8,-158),(o*1.8,-166),(-w*.94+o*1.8,-158)),mix(hat,INK,.35))
    return f
def burns(c):
    def f(w,o,v): [fi(cv((q*(w+0),-150),(q*(w+34),-120),(q*(w+44),-50),(q*(w+8),-10),(q*(w-18),-50),(q*(w-8),-100)),c) for q in(-1,1)]; fi(el(-w*.3,-206,30,10),WHT,.55)
    return f
def b_vest(shirt,vest,belly=1.,garter=None,watch=True):
    def f(K,W,fl):
        k=pk.c; b=cv((-W*.8,-414),(0,-440),(W*.8,-414),(W*1.08*belly,-290),(W*1.04*belly,-160),(-W*1.04*belly,-160),(-W*1.08*belly,-290)); fi(b,shirt); k.save(); k.clipPath(b,True); fi(pg((-W*.62,-450),(-14,-250),(-14,-100),(-300,-100),(-300,-450)),vest); fi(pg((W*.62,-450),(14,-250),(14,-100),(300,-100),(300,-450)),vest); fi(rr(-16,-262,32,160),vest); k.restore(); [ci(0,-240+i*36,8,BUT) for i in range(3)]; watch and k.drawPath(cv((8,-226),(W*.4,-196),(W*.72,-232),close=False),ST(BUT,7))
        [fi(pg((0,-408),(q*48,-434),(q*48,-384)),RED) for q in(-1,1)]; ci(0,-408,11,BRK2)
    return f
def b_check(c,d,v_,tie):
    bc=b_coat(c,v_,tie,1.)
    def f(K,W,fl):
        bc(K,W,fl); k=pk.c; k.save(); k.clipPath(cv((-W*.8,-414),(0,-440),(W*.8,-414),(W*1.06,-280),(W*1.0,-150),(-W*1.0,-150),(-W*1.06,-280)),True); k.clipPath(pg((-46,-440),(46,-440),(0,-240)),skia.ClipOp.kDifference,True); [k.drawLine(-160+i*34,-460,-160+i*34,-130,ST(d,5,.6)) for i in range(10)]; [k.drawLine(-200,-430+i*34,200,-430+i*34,ST(d,5,.6)) for i in range(9)]; k.restore()
    return f
def b_susp(c,s_,pn,belly=1.):
    def f(K,W,fl): fi(cv((-W*.9,-414),(0,-440),(W*.9,-414),(W*1.06*belly,-280),(W*1.0*belly,-160),(-W*1.0*belly,-160),(-W*1.06*belly,-280)),c); [pk.c.drawLine(q*W*.55,-424,q*W*.5,-180,ST(s_,20)) for q in(-1,1)]; fi(rr(-W*belly,-206,W*2*belly,50,10),pn); ci(0,-400,7,INK); ci(0,-350,7,INK)
    return f
def beard(c):
    def f(w,o,v): fi(cv((-w-6,-110),(-w*.7,-84+v),(-40+o,-72+v),(o,-82+v),(40+o,-72+v),(w*.7,-84+v),(w+6,-110),(w+4,10),(w*.5,80),(0,110),(-w*.5,80),(-w-4,10)),c)
    return f
def tophat(c,b,h=330,tl=0):
    def f(w,o,v):
        with at(0,0,1,tl): fi(cv((-w*.78,-206,1),(-w*.9,-h-60,1),(0,-h-76),(w*.9,-h-60,1),(w*.78,-206,1)),c); fi(rr(-w*.82,-252,w*1.64,40),b); fi(el(o*.3,-206,w*1.5,21),mix(c,INK,.35)); fi(rr(-w*.62,-h-40,16,h-230,8),WHT,.16)
    return f
def bowler(c,b):
    def f(w,o,v): fi(cv((-w*.98,-196,1),(-w*1.0,-262),(-w*.66,-322),(0,-340),(w*.66,-322),(w*1.0,-262),(w*.98,-196,1)),c); fi(rr(-w*.98,-232,w*1.96,30),b); fi(el(o*.3,-196,w*1.5,18),mix(c,INK,.3))
    return f
def capt(c,d):
    """a river boat captain"""
    def f(w,o,v): fi(cv((-w*1.0,-180),(-w*1.25,-270),(-w*.3,-312),(w*.3,-312),(w*1.25,-270),(w*1.0,-180)),CRE); fi(cv((-w*1.0,-186),(0,-206),(w*1.0,-186),(w*1.0,-222),(0,-240),(-w*1.0,-222)),c); fi(cv((-w*.85+o,-184),(o,-202),(w*.85+o,-184),(w*.8+o*1.5,-158),(o*1.5,-152),(-w*.8+o*1.5,-158)),INK); ci(o*.6,-232,17,d)
    return f
def sidehair(c):
    def f(w,o,v): [fi(cv((q*(w-4),-76),(q*(w+30),-96),(q*(w+34),-160),(q*(w+14),-196),(q*(w-14),-180),(q*(w-8),-120)),c) for q in(-1,1)]; fi(el(-w*.34,-218,30,10),WHT,.6)
    return f
def bighat(c,d,h):
    def f(w,o,v): fi(cv((-w-10,-90),(-w-16,-190),(0,-250),(w+16,-190),(w+10,-90),(w*.84,-160),(w*.1,-196),(-w*.84,-160)),h); fi(cv((-w*1.9,-214),(-w*.9,-262),(0,-300),(w*.9,-262),(w*1.9,-214),(w*.9,-196),(0,-206),(-w*.9,-196)),c); [ci(a*w,-262-b,c_,d) for a,b,c_ in((-.5,8,26),(0,24,32),(.5,10,26))]
    return f
def muffs(c):
    def f(w,o,v): hair((90,60,60),'slick')(w,o,v); pk.c.drawPath(cv((-w-6,-120),(-w*.8,-230),(0,-270),(w*.8,-230),(w+6,-120),close=False),ST(c,16)); [fi(el(q*(w+10),-112,30,38),c) for q in(-1,1)]
    return f
def b_fur(c,fur,belly=1.,btn=None):
    def f(K,W,fl):
        fi(cv((-W*.84,-414),(0,-440),(W*.84,-414),(W*1.08*belly,-280),(W*1.1*belly,-90),(-W*1.1*belly,-90),(-W*1.08*belly,-280)),c); pk.c.drawLine(0,-360,0,-96,ST(mix(c,INK,.35),7)); [ci(-24*q,-300+i*54,10,btn or CRE) for i in range(4) for q in(-1,1)]; fi(cv((-W*.9,-420),(-W*.3,-452),(W*.3,-452),(W*.9,-420),(W*.74,-366),(W*.2,-384),(0,-350),(-W*.2,-384),(-W*.74,-366)),fur)
    return f
def b_robe(c):
    def f(K,W,fl): fi(cv((-W*.8,-414),(0,-440),(W*.8,-414),(W*1.3,-200),(W*1.5,0),(-W*1.5,0),(-W*1.3,-200)),c); [pk.c.drawLine(q*W*.4,-400,q*W*.7,-10,ST(mix(c,WHT,.12),9)) for q in(-1,1)]; fi(pg((-34,-434),(34,-434),(0,-350)),CRE)
    return f
def b_dress(c,d):
    def f(K,W,fl): fi(cv((-W*.8,-414),(0,-436),(W*.8,-414),(W*.84,-290),(W*.6,-250),(W*1.5,0),(-W*1.5,0),(-W*.6,-250),(-W*.84,-290)),c); fi(rr(-W*.66,-268,W*1.32,30,10),d); fi(cv((-30,-440),(30,-440),(40,-390),(0,-366),(-40,-390)),CRE); ci(0,-392,10,d)
    return f
CAST=dict(
 bos=dict(w=100,j=1.05,h=222,skin=(255,190,166),body=b_fur((74,58,140),(196,186,214),1.14),slv=(74,58,140),cuff=(196,186,214),pants=NI2,sock=NI2,top=tophat(NI2,ROS),W=136,lg=140,ew=31,pup=10,nose=(34,28),mw=42,brow=(226,222,236),mo=(240,238,246),ear=24,jowl=1),
 eck=dict(w=80,j=.74,h=250,skin=SKIN,body=b_fur((226,86,110),CRE,.94,(120,30,60)),slv=(226,86,110),cuff=CRE,pants=(70,62,110),sock=INK,top=bowler((96,60,80),INK),W=88,lg=240,ew=35,pup=11,nose=(18,30),mw=38,brow=(110,60,46),spec=1,ear=18),
 tr3=dict(w=72,j=.8,h=240,skin=(240,178,146),body=b_fur((52,110,134),(120,84,80),1.),slv=(52,110,134),pants=NI2,sock=INK,top=tophat((60,40,70),LIM,300),W=98,lg=290,ew=29,pup=10,nose=(22,40),mw=36,brow=(70,44,50),brd=(104,62,58)),
 tr4=dict(w=104,j=1.,h=206,skin=(255,206,180),body=b_fur((176,120,64),CRE,1.2),slv=(176,120,64),pants=(70,50,70),sock=INK,top=muffs(ROS),W=132,lg=96,ew=32,pup=10,nose=(28,24),mw=44,brow=(90,60,60)),
 stl=dict(w=90,j=.92,h=232,skin=(250,182,146),body=b_coat((250,238,214),CRE,ORG,1.1),slv=(250,238,214),cuff=ORG,pants=(250,238,214),sock=INK,top=capt(ORG,LIM),W=118,lg=200,ew=33,pup=10,nose=(30,26),mw=46,brow=(196,84,40),mo=(206,92,44),ear=22),
 jud=dict(w=86,j=.9,h=256,skin=(250,204,184),body=b_robe(INK),slv=INK,cuff=CRE,pants=INK,sock=INK,top=sidehair((238,238,248)),W=112,lg=190,ew=27,pup=9,nose=(26,34),mw=34,brow=(238,238,248),mo=(238,238,248),ear=22),
 kid=dict(w=80,j=.84,h=204,skin=(255,204,168),body=b_susp((120,190,226),BRN,(104,80,110),.94),slv=(120,190,226),pants=(104,80,110),sock=(230,210,200),top=cap_((150,96,80),(110,68,66)),W=84,lg=120,ew=36,pup=13,nose=(20,18),mw=48,brow=(190,90,40),fr=1,ear=22),
 cit=dict(w=70,j=.76,h=226,skin=(255,212,186),body=b_dress((170,120,206),ROS),slv=(170,120,206),cuff=CRE,pants=(170,120,206),sock=INK,top=bighat(ROS,LIM,(120,62,50)),W=82,lg=190,ew=35,pup=12,nose=(15,18),mw=34,brow=(120,62,50)),
 mem=dict(w=78,j=.82,h=222,skin=(206,146,110),body=b_dress((40,150,150),LIM),slv=(40,150,150),cuff=CRE,pants=(40,150,150),sock=INK,top=bighat(CRE,(40,150,150),(74,44,46)),W=92,lg=190,ew=34,pup=12,nose=(16,18),mw=38,brow=(74,44,46),nc=(180,112,86)),
)
CAST['wrk']=dict(w=84,j=.95,h=210,skin=(236,166,130),body=b_susp((214,90,90),BRN,(80,84,130),1.),slv=(214,90,90),pants=(80,84,130),sock=BRN,top=cap_((90,84,120),(66,60,96)),W=112,lg=170,ew=28,pup=10,nose=(30,24),mw=40,brow=INK)
CAST['wr2']={**CAST['wrk'],'w':72,'h':236,'body':b_susp((80,160,150),BRN,(96,70,90),.94),'slv':(80,160,150),'pants':(96,70,90),'lg':230,'skin':(176,120,92),'nc':(146,90,70),'top':slouch((170,120,90),INK)}
def guy(who,x,y,s=1.,rot=0.,sq=0.,look=(0,0),lid=.06,talk=0.,brow=0.,hx=0.,hy=0.,L=None,R_=None,run=None,d=-1,step=0.,legs=True,grin=0.,sad=0.,tilt=0.,bl=30,br=-30,arms=True,hold=None,wet=0.,props=None,pup=None,ew=None,fl=1,top=True,sit=False,hb=0.,mud=0,flap=0.):
    """feet at x,y; about 700 tall. d=-1 runs left"""
    K=CAST[who]; k=pk.c; u=(CLK[0]+.41*(len(who)*7+int(s*10)))%2.7
    if u<.12 and not K.get('nb') and 0<lid<.7 and talk<.5 and run is None: lid=max(lid,1-abs(u-.06)/.06*.3)
    W=K['W']; k.save(); k.translate(x,y); SHD[0] and run is None and fi(el(0,2,120*s,16*s),INK,.18); k.rotate(rot); k.scale(s*(1+sq*.75)*fl,s*(1-sq)*(1+.006*math.sin(CLK[0]*5+x)))
    def leg(hp,ft,b,tint=0):
        m=mix(K['pants'],INK,.18*tint); c2=mix(K['sock'],INK,.18*tint); kx,ky=(hp[0]+ft[0])/2-b*.9,(hp[1]+ft[1])/2; noodle(hp,ft,b,48,c2); noodle(hp,(kx*.9+hp[0]*.1,ky),b*.4,62,m); fi(rr(ft[0]-34+18*(d if run is not None else (1 if ft[0]>0 else -1)),ft[1]-16,74,36,16),INK)
    lg=K.get('lg',190); J=190-lg
    def legz():
        if run is not None:
            for q in(1,0): a=run*2*math.pi+q*math.pi; fx=d*(55+lg*.27)*math.cos(a); fy=-20-max(0,math.sin(a))*lg*.6; leg((q*20-10,-lg),(fx,fy),d*(34+30*max(0,math.sin(a))),q)
        elif sit: [leg((q*44,-min(lg,190)),(q*92,-20),-q*40,0) for q in(-1,1)]
        else: [leg((q*44,-lg),(q*64+step*q*70,-20-abs(step)*14*(q>0)),0,0) for q in(-1,1)]
    legs and legz(); rb=abs(math.sin((run or 0)*2*math.pi))*-16; k.translate(0,rb+(J if not(sit and lg>190) else 0))
    def arm(h,q,bd):
        a=(q*(W-16),-386); noodle(a,h,bd,48,K['slv']); ang=math.atan2(h[1]-a[1],h[0]-a[0]); K.get('cuff') and k.drawLine(h[0]-math.cos(ang)*40,h[1]-math.sin(ang)*40,h[0]-math.cos(ang)*26,h[1]-math.sin(ang)*26,ST(K['cuff'],50)); ci(h[0],h[1],30,K['skin'])
    if run is not None:
        p=run*2*math.pi; L=L or (-W-50+60*math.sin(p),-270-50*math.cos(p)); R_=R_ or (W+50+60*math.sin(p),-270+50*math.cos(p))
    L=L or (-W-26,-210); R_=R_ or (W+26,-210)
    if arms and run is not None and d<0: arm(R_,1,br)
    elif arms and run is not None: arm(L,-1,bl)
    K['body'](K,W,fl)
    with at(hx*16,-432+hb,1,tilt):
        w=K['w']; o=hx*34; v=hy*18; h=K.get('h',226); fi(rr(-28,-16,56,40),mix(K['skin'],SKD,.5)); K.get('ear') and [ci(q*(w+4)-hx*8,-120,K['ear'],mix(K['skin'],SKD,.4)) for q in(-1,1)]; fi(jaw(w,K['j'],h),K['skin'])
        K.get('jowl') and [fi(el(q*w*.66+o*.3,-36,40,34),mix(K['skin'],SKD,.25)) for q in(-1,1)]
        K.get('fr') and [[ci(o+q*(60+i*13),-88+v+(i%2)*13,4.5,SKD) for i in range(3)] for q in(-1,1)]
        K.get('brd') and beard(K['brd'])(w,o,v)
        top and K['top'](w,o,v); eyes(o,v,look,lid,ew or K['ew'],pup or K['pup'],w*.44,brow,K['skin'],K['brow'],wet); mouth_(o*.95,v,K['mw'],talk,grin,sad)
        n=K['nose']; K.get('mo') and fi(cv((o,-72+v),(o+58,-62+v),(o+66,-40+v),(o,-52+v),(o-66,-40+v),(o-58,-62+v)),K['mo']); fi(el(o*1.35,-92+v,*n),mix(K['skin'],SKD,.75) if not K.get('nc') else K['nc']); fi(el(o*1.35-n[0]*.3,-92+v-n[1]*.4,n[0]*.3,n[1]*.22),WHT,.5)
        K.get('over') and K['over'](w,o,v); K.get('spec') and specs(w,o,v)
        if 0: [k.drawPath(cv((-w-12,-96+i*40),(o*1.3,-74+i*42),(w+12,-96+i*40),close=False),ST(GRY,9)) for i in(0,)]
        if mud: [fi(el(a*w,b,c_*26,c_*18),(112,98,108)) for a,b,c_ in((-.64,-74,.75),(.60,-84,.7),(.50,-28,.6),(-.45,-22,.45))]
        if wet: [fi(el(o+q*(w*.44+10),-96+v+((CLK[0]*170+q*30)%110),9,15),(120,200,250)) for q in(-1,1)]
    hold and hold()
    if arms: (arm(L,-1,bl) if not(run is not None and d>0) else None,arm(R_,1,br) if not(run is not None and d<0) else None)
    props and props(); k.restore()
def star(x,y,r,q=GOLD,rot=0.): fi(pg(*[(x+(r if i%2==0 else r*.45)*math.cos(rot+i*math.pi/5-1.57),y+(r if i%2==0 else r*.45)*math.sin(rot+i*math.pi/5-1.57)) for i in range(10)]),q)
# ------------------------------------------------------------ the river himself
DIRTY=dict(col=SLG,dark=SLG2,foam=(190,184,110),junk=1); CLEAN=dict(col=AQ,dark=AQ2,foam=CRE,junk=0); GREEN=dict(col=(58,208,86),dark=(28,160,70),foam=(206,255,170),junk=0)
def riv(x,y,s=1.,k_=DIRTY,look=(0,0),lid=.3,talk=0.,brow=0.,hx=0.,L=None,R_=None,rot=0.,sq=0.,pup=15,ew=54,grin=0.,sad=0.,lean=0.,T=None,bl=40,br=-40,base_=True,shine=0.,skew=0.):
    """a wave with a face. y = water line, about 560 tall, 520 wide. lean pulls the top sideways (units)"""
    k=pk.c; T=CLK[0] if T is None else T; c,d,f=k_['col'],k_['dark'],k_['foam']; u=(T+.3)%2.9
    if u<.12 and 0<lid<.7 and talk<.4: lid=max(lid,1-abs(u-.06)/.06*.3)
    k.save(); k.translate(x,y); k.rotate(rot); k.scale(s*(1+sq*.7),s*(1-sq)); l=lean; w=8*math.sin(T*5)
    b=cv((-330,40,1),(-262,-20),(-232,-190+w),(-214+l*.5,-350),(-130+l*.9,-476),(20+l,-540+w),(150+l*1.1,-520),(214+l*1.3,-440),(190+l*1.2,-392),(140+l,-420),(160+l*.8,-340),(214+l*.5,-210-w),(250,-40),(330,40,1)); fi(b,c)
    k.save(); k.clipPath(b,True)
    for i in range(4): yy=-60-i*120+((T*50)%120)*0; line([(-300,yy+10*math.sin(T*4+i)),(-120,yy-16+10*math.sin(T*4+i+1)),(60,yy+8),(300,yy-12+8*math.sin(T*4+i))],d,16) if i in(0,) else None
    fi(cv((-340,60),(-250,-60+w),(-120,-20),(20,-74-w),(150,-26),(260,-70+w),(340,60)),d); fi(cv((120+l,-560),(260+l*1.3,-470),(210+l,-300),(260,-60),(400,-60),(400,-560)),d,.45); k.restore()
    [ci(a+l*e_,b_+w*.5,r,f) for a,b_,r,e_ in((60,-540,40,1),(120,-540,46,1.1),(178,-504,46,1.2),(210,-452,38,1.3),(184,-410,26,1.2))]
    fi(cv((-170+l*.7,-400),(-120+l*.85,-466),(-60+l*.9,-492),(-80+l*.9,-470),(-130+l*.8,-420),(-158+l*.7,-380)),WHT,.45)
    o=hx*44+l*.62; 
    for q in(-1,1):
        cx=q*74+o; cy=-296; p=el(cx,cy,ew,ew*1.14); fi(p,WHT); k.save(); k.clipPath(p,True); ci(cx+look[0]*26,cy+look[1]*28,pup,INK); ci(cx+look[0]*26+5,cy+look[1]*28-6,pup*.32,WHT); fi(rr(cx-90,cy-ew*1.2-100,180,100+ew*2.4*max(0,min(1,lid))),mix(c,d,.7)); k.restore()
        h=cy-ew*1.34-max(0,brow)*18; k.drawLine(cx-q*ew*.8,h-(brow*12 if brow>0 else brow*-18 if brow<0 else 0)*(1 if brow>0 else -1),cx+q*ew*.95,h+(12*brow if brow>0 else 10*brow),ST(mix(d,INK,.45),19))
    my=-186
    if talk>.06 or grin>.5:
        m=max(talk,.5*grin); z=18*grin-20*sad; p=cv((o-70-14*grin,my-z),(o,my-6+z*.2),(o+70+14*grin,my-z),(o+50,my+30+60*m),(o,my+40+76*m),(o-50,my+30+60*m)); fi(p,mix(d,(70,10,40),.75)); k.save(); k.clipPath(p,True); fi(el(o,my+56+70*m,44,34),(244,120,130)); k.restore()
    else: z=20*grin-26*sad; k.drawPath(cv((o-54,my-z*.6),(o,my+z*.7),(o+54,my-z*.6),close=False),ST(mix(d,INK,.5),13))
    if k_['junk']:
        with at(150+l*1.1,-548+w,.9,24): line([(-80,0),(70,0)],CRE,10); [line([(a,-24),(a+10,24)],CRE,8) for a in(-40,-12,16,42)]; fi(pg((70,-30),(120,0),(70,30)),CRE); ci(92,-6,6,INK); fi(pg((-80,0),(-112,-26),(-104,0),(-112,26)),CRE)
        with at(-196,-84+w,.8,-20): fi(rr(-44,-60,88,110,8),GRY); [fi(rr(-44,-40+i*34,88,6),mix(GRY,INK,.3)) for i in range(3)]; fi(el(0,-60,44,13),mix(GRY,WHT,.4)); fi(el(20,-74,40,12),mix(GRY,WHT,.2))
        with at(206,-76-w,.8,16): fi(cv((-40,-90,1),(20,-90,1),(24,-20),(90,10),(90,40,1),(-40,40,1)),BRN); fi(rr(-46,-100,72,20,6),mix(BRN,WHT,.25)); fi(rr(-44,34,136,16,5),INK)
    if shine: [star(a+l,b_,34*abs(math.sin(T*4+i*1.3))*shine,WHT,T*.6) for i,(a,b_) in enumerate(((-250,-430),(290,-300),(-290,-200),(40,-640)))]
    for h,q,bd in((L,-1,bl),(R_,1,br)):
        if h: noodle((q*206+l*.2,-190),h,bd,52,c); ci(h[0],h[1],40,c); ci(h[0]-10,h[1]-12,10,WHT,.4)
    k.restore()
def stink(x,y,T,n=3): [line([(x+i*90+14*math.sin(T*5+j+i),y-j*46-((T*60)%46)) for j in range(5)],LIM2,10) for i in range(n)]
def water(y,T,k_=DIRTY,sp_=1.,h=1400,x0=-900):
    c,d,f=k_['col'],k_['dark'],k_['foam']; fi(cv((x0,y,1),*[(x0+i*100,y+9*math.sin(T*5*sp_+i*1.3)) for i in range(1,31)],(x0+3100,y,1),(x0+3100,y+h,1),(x0,y+h,1)),c)
    for i in range(12): X=(i*263+T*260*sp_)%3000+x0; fi(rr(X,y+50+(i*97%300),170,12,6),f if i%3==0 else d,.8)
# ------------------------------------------------------------ places
def dawn(T,q=0.,y=1000):
    """a cold morning, the old city far away, no light in the windows but one"""
    grad(mix(NI2,VI,q),mix(ROS,PEA,q),100,y+300); [ci(90+(i*271)%950,140+(i*173)%520,4+i%3*2,CRE,.9-.7*q) for i in range(14)]; ci(850,y-40,110,mix(PEA,CRE,.5)); city(y+60,mix(VI,ROS,.35),T)
def city(y,c,T=0.,seed=5,s=1.):
    r=np.random.default_rng(seed); x=-300
    while x<1500: w=r.uniform(70,170)*s; h=r.uniform(110,360)*s; fi(rr(x,y-h,w+2,h+10),c); r.random()<.4 and fi(rr(x+w*.3,y-h-60*s,18*s,70*s),c); [fi(rr(x+14*s+(i%3)*w*.3,y-h+24*s+(i//3)*44*s,w*.14,18*s),LIM if (i*7+int(x))%9==0 else mix(c,NI,.35),.9) for i in range(9) if y-h+24*s+(i//3)*44*s<y-20]; x+=w
def snow(T,n=40,q=CRE): r=np.random.default_rng(7); [ci((r.uniform(-50,1150)+60*math.sin(T*1.3+i)-T*50)%1180-50,(r.uniform(0,1920)+T*r.uniform(160,320))%1960-20,r.uniform(3,9),q,.85) for i in range(n)]
def ground_(y,c=ICE,d=ICE2): fi(rr(-900,y,3000,1700),c); [fi(el((i*331)%2200-500,y+60+(i*83%330),150,13),d) for i in range(12)]
def ridge(x,y,s=1.,cut_=0.,crack=0.,T=0.):
    """the last wall of frozen dirt, y = bottom, 420 wide, 380 tall; cut_ 0..1 takes the middle out"""
    with at(x,y,s):
        k=pk.c; h=380
        for q in(-1,1):
            k.save(); g=230*cut_; k.translate(q*g,0); k.clipRect(R(-400 if q<0 else 0,-600,400,620)); b=cv((-250,0,1),(-214,-180),(-180,-h+20),(-60,-h-14),(50,-h+10),(170,-h-6),(210,-190),(250,0,1)); fi(b,DIR); k.clipPath(b,True); [fi(rr(-300,-h+70+i*88,700,24),DIR2,.7) for i in range(4)]; [fi(el(a,b_,26,17),mix(DIR,WHT,.25)) for a,b_ in((-130,-60),(-60,-240),(60,-150),(120,-290),(150,-70),(-150,-190))]; fi(cv((-260,-h-60),(-190,-h+34),(-90,-h+10),(0,-h+40),(90,-h+12),(200,-h+36),(270,-h-60)),CRE); k.restore()
def shovel(x,y,s=1.,rot=0.,bent=0.):
    with at(x,y,s,rot):
        fi(rr(-9,-300,18,300,6),WOOD); pk.c.drawPath(el(0,-316,34,24),ST(WOOD,15))
        with at(0,0,1,bent): fi(cv((-50,-20,1),(50,-20,1),(48,70),(0,130),(-48,70)),GRY); fi(rr(-10,-20,20,90,6),mix(GRY,INK,.3))
def dredge(x,y,s=1.,arm=0.,T=0.,jaw_=0.,face=1,sad=0.,look=(0,0),load=0.,lid=.2,brow=0.):
    """a steam digger with a face and a big bucket on a boom that reaches LEFT. arm 0 up, 1 down"""
    k=pk.c
    with at(x,y,s):
        for i in range(5): u=(T*1.3+i/5)%1; ci(150+60*u,-640-230*u,30+60*u,CRE,.85*(1-u))
        fi(rr(110,-640,70,240),INK); fi(rr(96,-660,98,34,6),ROS); fi(rr(-190,-430,420,330,16),ROS); fi(rr(-210,-456,460,44,8),INK); fi(rr(-230,-110,500,60,12),INK); [(ci(q,-40,50,INK),ci(q,-40,24,GRY)) for q in(-150,-20,110,230)]
        for q in(-1,1): cx=20+q*78; fi(el(cx,-300,52,58),WHT); k.save(); k.clipPath(el(cx,-300,52,58),True); ci(cx+look[0]*22,-300+look[1]*24,17,INK); fi(rr(cx-70,-460,140,100+110*lid),ROS2); k.restore(); k.drawLine(cx-q*44,-378-brow*16-(-10 if brow<0 else 10)*abs(brow),cx+q*50,-378+brow*14*(1 if brow>0 else -1)*(1 if brow>0 else 1),ST(INK,18))
        k.drawPath(cv((-50,-186+30*sad),(20,-186-26*sad),(90,-186+30*sad),close=False),ST(INK,14)) if sad or 1 else 0
        a=(-170,-400); e=(-430,lerp(-760,-430,arm)); b=(lerp(-560,-520,arm),lerp(-520,-90,arm)); k.drawLine(*a,*e,ST(INK,46)); k.drawLine(*a,*e,ST(GRY,26)); k.drawLine(*e,*b,ST(INK,40)); k.drawLine(*e,*b,ST(GRY,20)); ci(*e,30,ROS)
        with at(b[0],b[1],1,lerp(20,-6,arm)): load and fi(el(-20,-70,110*load,60*load),DIR); fi(cv((-130,-60,1),(90,-60,1),(96,40),(20,92),(-90,70),(-140,0)),GRY); [fi(pg((-132+i*44,-58),(-96+i*44,-58),(-120+i*44,-104)),CRE) for i in range(5)]; fi(rr(-130,-64,222,22,6),mix(GRY,INK,.35))
def sign_(x,y,s,t,rot=0.,c=CRE,d=NI,pole=1):
    with at(x,y,s,rot): pole and fi(rr(-12,-20,24,330),WOD3); fi(rr(-210,-130,420,160,14),d); fi(rr(-196,-116,392,132,10),c); tx(t,0,-16,96,d,'bowl',mw=min(360,tw(t,96,'bowl')))
def paper_(x,y,s,rot=0.):
    with at(x,y,s,rot):
        fi(rr(-300+12,-370+14,600,740,4),INK,.3); fi(rr(-300,-370,600,740,4),(250,244,228)); tx('The New York Times',0,-290,58,INK,'bowl',mw=540); fi(rr(-270,-266,540,7),INK); fi(rr(-270,-252,540,3),INK); tx('CHICAGO RIVER',0,-168,80,INK,'bowl',mw=530); tx('NOW RESEMBLES',0,-84,74,INK,'bowl',mw=530); tx('LIQUID',0,40,150,ROS2,'bowl',mw=530); [[fi(rr(-270+j*186,80+i*32,168,10),(176,170,170)) for i in range(8)] for j in range(3)]
def glass(x,y,s,T,c=SLG,lv=.8,junk=1):
    with at(x,y,s): k=pk.c; p=pg((-62,-170),(62,-170),(48,0),(-48,0)); fi(p,ICE,.6); k.save(); k.clipPath(p,True); fi(rr(-80,-170*lv+5*math.sin(T*9),160,200),c); junk and [ci(-20+i*22,-50-i*34+6*math.sin(T*4+i),9,mix(c,INK,.45)) for i in range(3)]; k.restore(); k.drawPath(p,ST(WHT,8,.9))
def steps_(y,T):
    """the court: columns and stairs"""
    grad((150,190,240),(230,240,255),100,1200); cloud(180,360,.9,WHT); cloud(930,520,.7,WHT); fi(pg((40,560),(1040,560),(540,330)),CRE); fi(pg((170,536),(910,536),(540,374)),(214,210,232)); fi(rr(30,556,1020,56),CRE); [fi(rr(80+i*186,612,100,560),CRE) or fi(rr(150+i*186,612,30,560),(206,204,230)) for i in range(5) if 1]; fi(rr(0,612,1080,560),VI,.0); [fi(rr(-60-i*60,1170+i*70,1200+i*120,72),(238,236,248) if i%2 else (214,212,234)) for i in range(11)]
def court(T=0.,emb=1):
    flat((112,58,74)); [fi(rr(-900+i*170,-900,150,2300),(128,68,82)) for i in range(18)]; fi(rr(-900,560,3000,18),(84,40,58)); [fi(cv((q*420+540,120,1),(q*560+540,120,1),(q*560+540,1100,1),(q*470+540,1000),(q*390+540,620)),ROS2) for q in(-1,1)]; emb and (fi(el(540,330,120,120),LIM),fi(el(540,330,98,98),(112,58,74)),star(540,330,80,LIM))
def bench(y): fi(rr(-900,y,3000,1400),WOD3); fi(rr(-900,y-34,3000,52,8),WOOD); [fi(rr(-150+i*300,y+70,250,500,10),WOD2) for i in range(6)]
def gavel(x,y,s,rot):
    with at(x,y,s,rot): fi(rr(0,-14,230,28,12),WOOD); fi(rr(-56,-70,100,140,16),WOD2); [fi(rr(-64,a,116,24,8),LIM) for a in(-60,36)]
def umap(T,canal=0.,stl=0.,mem=0.,flow=0,k_=DIRTY,chi=1.):
    """the middle of America, drawn simply. flow +1 to the lake, -1 away"""
    flat((158,214,180)); [fi(el((i*277)%1100,(i*391)%1900,90,36),(142,200,166)) for i in range(16)]; k=pk.c
    lk=cv((700,-200,1),(660,200),(720,470),(700,640),(800,760),(980,720),(1400,700,1),(1400,-200,1)); fi(lk,CRE); k.save(); k.translate(20,-16); fi(lk,AQ); k.restore(); tx('LAKE',900,420,110,CRE,'bowl')
    M=[(190,-100),(240,300),(170,600),(260,860),(330,1080),(300,1300),(360,1500),(280,1720),(320,2100)]; k.drawPath(cv(*M,close=False),ST(CRE,86)); k.drawPath(cv(*M,close=False),ST(AQ2,62))
    C=[(600,640),(520,700),(460,800),(400,900),(330,1050)]
    if canal>0:
        p=cv(*C,close=False); m=skia.PathMeasure(p,False); q=skia.Path(); m.getSegment(0,m.getLength()*canal,q,True); k.drawPath(q,ST(CRE,70)); k.drawPath(q,ST(k_['col'],46))
    k.drawPath(cv((740,600),(660,610),(590,640),close=False),ST(CRE,80)); k.drawPath(cv((740,600),(660,610),(590,640),close=False),ST(k_['col'],56))
    def pin(x,y,u,t,dx,c=ROS,z=84):
        if u>0:
            with at(x,y,u): fi(cv((0,0,1),(-46,-78),(0,-136),(46,-78)),c); ci(0,-82,20,CRE); m=tw(t,z,'bowl'); k.drawString(t,dx-m/2,-60,F('bowl',z),ST(NI,18)); k.drawString(t,dx-m/2,-60,F('bowl',z),P(CRE))
    pin(600,640,chi,'CHICAGO',-250); pin(330,1080,stl,'ST. LOUIS',300,ORG); pin(310,1420,mem,'MEMPHIS',290,(255,170,70))
