"""Washington 1866 and 1872: dirt streets, two fast horses, a general with a cigar, a policeman who does not blink. Colors: money green, cream, apricot, burgundy, sky"""
import sys; sys.path.insert(0,'/home/claude/ink/grant'); import base; from base import *; import pk
DG=(22,74,62); DG2=(14,52,46); MG=(74,150,104); SG=(168,212,160); SG2=(142,192,140); APR=(255,172,104); APR2=(240,140,82); BUR=(168,42,66); BUR2=(128,28,54); SKC=(150,216,226); CRE=(255,246,226); YEL=(255,218,86); SAN=(238,206,150); SA2=(220,182,122); INK=(28,26,40); GRY=(150,160,172); SKIN=(252,202,164); SKD=(226,132,104); BRN=(122,78,56); BRN2=(92,56,44); NAV=(44,62,120); NAV2=(32,46,94); BLK=(40,38,54); WOOD=(206,150,100); WOD2=(160,106,74); WOD3=(112,72,58); GOLD=YEL
LIM=YEL; ROS=APR; ROS2=BUR; NI=DG; NI2=DG2; PEA=(255,226,180); AQ=SKC; ICE=(214,238,236); ICE2=(180,214,214); RED=BUR; BUT=YEL; PLUM=DG; BRK2=BUR2; PLU2=DG2; GRN2=MG; ORG=APR; DIR=SA2; DIR2=WOD2; VI=DG; VI2=MG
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

def slouchhat(c,b):
    """Grant: a soft black general's hat with a gold cord"""
    def f(w,o,v): fi(cv((-w*.84,-196),(-w*.9,-292),(-w*.36,-330),(0,-304),(w*.36,-332),(w*.9,-290),(w*.84,-196)),c); fi(rr(-w*.86,-236,w*1.72,26),b); fi(cv((-w*1.8,-214),(-w*1.1,-190),(0,-206),(w*1.1,-190),(w*1.8,-218),(w*1.1,-164),(0,-178),(-w*1.1,-164)),mix(c,WHT,.08))
    return f
def shortb(c):
    def f(w,o,v): fi(cv((-w-5,-112),(-w*.7,-90+v),(-42+o,-76+v),(o,-84+v),(42+o,-76+v),(w*.7,-90+v),(w+5,-112),(w+2,-30),(w*.62,22),(0,42),(-w*.62,22),(-w-2,-30)),c)
    return f
def copcap(c,st):
    """a tall police cap with a star"""
    def f(w,o,v): fi(cv((-w*1.0,-178,1),(-w*.94,-300),(0,-322),(w*.94,-300),(w*1.0,-178,1)),c); fi(rr(-w*1.0,-214,w*2.0,36,6),mix(c,INK,.45)); fi(cv((-w*.92+o,-180),(o,-196),(w*.92+o,-180),(w*.9+o*1.5,-152),(o*1.5,-148),(-w*.9+o*1.5,-152)),INK); star(o*.7,-256,34,st)
    return f
def b_cop(c,belly=1.):
    def f(K,W,fl):
        fi(cv((-W*.84,-414),(0,-440),(W*.84,-414),(W*1.04*belly,-280),(W*1.12*belly,-96),(-W*1.12*belly,-96),(-W*1.04*belly,-280)),c); [ci(q*26,-386+i*46,10,YEL) for i in range(5) for q in(-1,1)]; fi(rr(-W*1.06*belly,-218,W*2.12*belly,30),INK); fi(rr(-22,-224,44,42,6),YEL); fi(rr(-40,-446,80,30,8),mix(c,INK,.4)); star(W*.55,-334,30,YEL,.2)
    return f
def b_suit(c,v_,sash=None):
    bc=b_coat(c,v_,INK,1.08)
    def f(K,W,fl):
        bc(K,W,fl); sash and [(fi(rr(q*W*.78-34,-428,68,26,8),YEL),[ci(q*W*.78-24+i*16,-400,6,YEL) for i in range(4)]) for q in(-1,1)]; sash and [ci(q*30,-300+i*40,8,YEL) for i in range(3) for q in(-1,1)]
    return f
def sideb(c):
    def f(w,o,v): hair(c,'slick')(w,o,v); [fi(cv((q*(w-10),-170),(q*(w+18),-140),(q*(w+12),-60),(q*(w-14),-50)),c) for q in(-1,1)]
    return f
def bun_(c):
    def f(w,o,v): ci(0,-262,46,c); fi(cv((-w-10,-80),(-w-14,-190),(0,-250),(w+14,-190),(w+10,-80),(w*.86,-160),(w*.1,-200),(-w*.86,-160)),c)
    return f
GB=(112,70,46)
CAST=dict(
 gra=dict(w=92,j=.96,h=222,skin=(250,194,158),body=b_suit(BLK,CRE),slv=BLK,cuff=CRE,pants=BLK,sock=INK,top=slouchhat((54,50,70),YEL),W=122,lg=170,ew=34,pup=12,nose=(24,24),mw=36,brow=(84,50,34),brd=GB,ear=20),
 gen=dict(w=92,j=.96,h=222,skin=(250,194,158),body=b_suit(NAV,NAV2,1),slv=NAV,cuff=YEL,pants=NAV2,sock=INK,top=slouchhat((54,50,70),YEL),W=122,lg=170,ew=34,pup=12,nose=(24,24),mw=36,brow=(84,50,34),brd=GB,ear=20),
 wes=dict(w=80,j=.9,h=238,skin=(150,98,72),body=b_cop((36,76,124)),slv=(36,76,124),cuff=YEL,pants=(30,56,98),sock=INK,top=copcap((36,76,124),YEL),W=112,lg=268,ew=29,pup=12,nose=(22,22),mw=36,brow=(40,28,30),nc=(122,76,58),ear=18,mo=(40,28,30)),
 cop=dict(w=70,j=.74,h=236,skin=(255,214,184),body=b_cop((92,112,150),.92),slv=(92,112,150),cuff=CRE,pants=(70,84,118),sock=INK,top=copcap((92,112,150),YEL),W=88,lg=230,ew=37,pup=9,nose=(16,26),mw=34,brow=(206,120,60),fr=1,ear=26),
 f1=dict(w=88,j=1.,h=210,skin=(255,196,170),body=b_coat((120,60,110),CRE,'bow',1.2),slv=(120,60,110),cuff=CRE,pants=BLK,sock=INK,top=tophat((70,40,70),APR,310),W=126,lg=150,ew=31,pup=9,nose=(30,24),mw=44,brow=(230,226,230),mo=(236,232,236),ear=22),
 f2=dict(w=68,j=.76,h=250,skin=(246,190,150),body=b_coat((210,120,60),CRE,BUR,1.),slv=(210,120,60),cuff=CRE,pants=BRN2,sock=INK,top=tophat((120,76,52),YEL,320),W=92,lg=260,ew=32,pup=9,nose=(18,36),mw=34,brow=(60,40,36)),
 jud=dict(w=104,j=1.05,h=206,skin=(250,186,160),body=b_coat((96,40,60),CRE,YEL,1.2),slv=(96,40,60),cuff=CRE,pants=BLK,sock=INK,top=sideb((200,120,60)),W=128,lg=170,ew=29,pup=9,nose=(34,26),mw=44,brow=(200,120,60),jowl=1,spec=1,ear=22),
 his=dict(w=76,j=.8,h=222,skin=(232,178,140),body=b_coat((232,96,92),CRE,None,.98),slv=(232,96,92),cuff=None,pants=(60,90,120),sock=CRE,top=bun_((70,44,48)),W=90,lg=230,ew=35,pup=12,nose=(17,18),mw=38,brow=(70,44,48),spec=1),
)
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
        K.get('brd') and shortb(K['brd'])(w,o,v)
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

# ------------------------------------------------------------ horses
H1=dict(c=(176,96,58),d=(132,68,46),m=(62,38,40)); H2=dict(c=(238,226,214),d=(200,184,178),m=(150,140,150)); H3=dict(c=(96,72,80),d=(70,52,62),m=(34,28,40))
def hhead(x,y,s,K=H1,rot=0.,look=(.3,0),lid=.1,talk=0.,brow=0.,grin=0.,T=0.,pup=12,ew=40,tongue=0.,bridle=True):
    """three quarter horse face looking right. 0,0 = base of the skull"""
    k=pk.c
    with at(x,y,s,rot):
        c,d,m=K['c'],K['d'],K['m']; [fi(cv((a,-150,1),(a+14,-262),(a+56,-164,1)),c if i else d) for i,a in enumerate((-50,20))]
        fi(cv((-70,-20),(-80,-130),(0,-190),(80,-160),(170,-70),(250,-10),(262,60),(210,104),(120,96),(20,70),(-40,50)),c); fi(cv((168,-64),(250,-10),(262,60),(210,104),(140,98),(130,20)),mix(c,CRE,.5))
        fi(cv((-20,-190),(40,-220),(70,-170),(44,-120),(10,-150)),m); [fi(cv((-70-i*10,-150+i*60),(-130-i*14-14*math.sin(T*14+i),-130+i*64),(-120-i*12,-84+i*64),(-60-i*8,-90+i*60)),m) for i in range(3)]
        bridle and (k.drawLine(150,-84,126,98,ST(BUR,15)),k.drawLine(140,30,-60,-10,ST(BUR,13)))
        for i,cx in enumerate((6,92)):
            cy=-104+i*8; p=el(cx,cy,ew,ew*1.12); fi(p,WHT); k.save(); k.clipPath(p,True); ci(cx+look[0]*18,cy+look[1]*18,pup,INK); ci(cx+look[0]*18+4,cy+look[1]*18-5,pup*.3,WHT); fi(rr(cx-60,cy-ew*1.2-60,120,60+ew*2.4*lid),d); k.restore(); q=-1 if i==0 else 1; h=cy-ew*1.3-max(0,brow)*10; k.drawLine(cx-q*26,h-brow*8,cx+q*30,h+brow*8,ST(m,13))
        [fi(el(a,8,9,13),INK) for a in(206,238)]
        if talk>.05 or grin>.4: z=max(talk,grin*.5); fi(cv((120,62),(190,70),(244,56),(226,84+56*z),(170,92+60*z),(124,80+30*z)),(110,24,44)); fi(cv((128,62),(190,70),(240,57),(234,80),(186,90),(132,80)),WHT); [k.drawLine(a,66,a,84,ST(GRY,4)) for a in(156,184,212)]
        else: k.drawPath(cv((134,70),(190,76),(238,62),close=False),ST(mix(d,INK,.5),9))
        tongue and fi(cv((150,84),(120,100+20*math.sin(T*20)),(60,112+26*math.sin(T*20+1)),(70,140+26*math.sin(T*20+1)),(150,124)),(244,120,130))
def hors(x,y,s,K=H1,run=None,T=0.,skid=0.,rot=0.,**k):
    """side view facing right, y = ground, about 620 tall"""
    c,d,m=K['c'],K['d'],K['m']; b=abs(math.sin(run*6.28))*-30 if run is not None else 0
    with at(x,y+b*s,s,rot):
        fi(cv((-230,-330),(-330,-340-20*math.sin(T*16)),(-400,-270+30*math.sin(T*16)),(-330,-280),(-226,-280)),m)
        for i,(hx,far) in enumerate(((-150,1),(150,1),(-180,0),(120,0))):
            if run is not None: a=run*6.28+(i%2)*2.0+far*.8; fx,fy=hx+130*math.cos(a),-20-max(0,math.sin(a))*120-b
            elif skid: fx,fy=hx+110*skid,-16-b
            else: fx,fy=hx,-16
            q=mix(c,INK,.22) if far else c; noodle((hx,-240),(fx,fy),-30 if i%2 else 30,46,q); fi(rr(fx-26,fy-10,62,28,8),INK)
        fi(cv((-240,-300),(-210,-390),(-60,-372),(120,-400),(210,-360),(216,-260),(120,-210),(-60,-200),(-200,-214)),c); fi(cv((110,-380),(180,-540),(290,-520),(260,-400),(200,-270)),c); fi(rr(60,-404,40,200,16),BUR); hhead(236,-520,.72,K,T=T,**k)
def wheel(x,y,r,a):
    k=pk.c; k.drawCircle(x,y,r,ST(BUR2,16)); [k.drawLine(x,y,x+r*math.cos(a+i*.785),y+r*math.sin(a+i*.785),ST(BUR2,8)) for i in range(8)]; ci(x,y,20,YEL)
def buggy(x,y,s,T,who='gra',run=1.,K=(H1,H2),h1={},h2={},pas=None,bump=1.,**k):
    """two horses and a light carriage going right. x = middle of the seat, y = ground. ~1500 wide at s 1"""
    with at(x,y,s):
        R_=T*2.6*run if run else None; j=10*abs(math.sin(T*18))*bump*(1 if run else 0); ho=dict(run=R_) if run else dict(run=None)
        hors(560,-36,.98,K[1],T=T,**{**ho,**dict(look=(.5,0)),**h2})
        c=pk.c; wheel(210,-96,96,T*16*run); 
        with at(0,-j):
            pas and guy(pas['who'],150,-20,.84,**{**dict(legs=False),**{a:b for a,b in pas.items() if a!='who'}}); guy(who,-20,-20,.92,**{**dict(legs=False,look=(.7,0),hx=.4,L=(120,-250),R_=(200,-270)),**k})
            fi(cv((-200,-330,1),(-150,-340,1),(-130,-200),(270,-196,1),(330,-250,1),(350,-236,1),(290,-130),(-170,-130)),BUR); fi(rr(-170,-214,420,24,8),YEL)
        wheel(-120,-124,124,T*16*run); c.drawLine(280,-170,820,-230,ST(BRN2,16)); hors(620,0,1.0,K[0],T=T,**{**ho,**h1}); c.drawPath(cv((170,-370-j),(500,-400),(860,-470),close=False),ST(BRN2,9))
# ------------------------------------------------------------ places
def house_(x,y,w,h,c,T=0.,sd=0):
    fi(rr(x,y-h,w,h+6),c); fi(rr(x-12,y-h-26,w+24,34,4),mix(c,INK,.3)); n=max(2,int(w//90)); [fi(rr(x+18+i*(w-36)/n+8,y-h+34+j*130,(w-36)/n-18,86,4),(CRE if (i+j+sd)%4==0 else mix(c,INK,.5))) for i in range(n) for j in range(int((h-150)//130)+1)]; fi(rr(x+w*.36,y-118,w*.26,120,6),mix(c,INK,.45)); fi(rr(x+w*.3,y-16,w*.38,18),CRE)
def town(T,dx=0.,hy=1120,sky=(SKC,PEA),mon=True):
    """a wide dirt avenue. the big monument is still a stump"""
    grad(sky[0],sky[1],150,hy); [cloud((a+T*14+dx*.05)%1500-200,b,s,CRE,.95) for a,b,s in((200,330,.8),(900,460,.6))]
    if mon: m=(760+dx*.08)%2600-700; fi(pg((m-60,hy),(m-46,hy-330),(m+46,hy-330),(m+60,hy)),CRE); fi(pg((m+10,hy),(m+8,hy-330),(m+46,hy-330),(m+60,hy)),(222,208,186)); fi(rr(m-62,hy-346,124,20),WOOD); [fi(rr(m-50+i*44,hy-400,10,60),WOOD) for i in range(3)]
    C_=((214,110,84),(240,196,120),(150,186,160),(196,138,150),(232,160,104),(120,160,176)); W_=(250,300,230,280,260,300); t=0
    for i in range(12): w=W_[i%6]; x=(t+dx)%3240-800; t+=w+(40 if i%3 else 190); (i%3==2) or house_(x,hy+30,w,(420,540,480,600,440,520)[i%6]*.78,C_[i%6],T,i); (i%3==2) and (fi(rr(x+110,hy-150,24,190),BRN),[ci(x+a,hy-b,r,q) for a,b,r,q in((60,190,80,MG),(180,200,86,(96,170,112)),(122,280,92,(112,186,122)))])
    fi(rr(-900,hy+24,3000,2000),SAN); fi(rr(-900,hy+24,3000,26),CRE); [fi(rr((i*410+dx*1.15)%3000-900,hy+110+(i%4)*120,220,12,6),SA2) for i in range(12)]
def crash_(x,y,T): pass
def hand_(x,y,s,rot=0.,c=(150,98,72),sl=(36,76,124)):
    """a very large stop hand"""
    with at(x,y,s,rot): fi(rr(-120,250,240,900,30),sl); fi(rr(-132,236,264,70,16),YEL); fi(rr(-130,-60,260,330,90),c); [fi(rr(-132+i*67,-250+(20,0,8,44)[i],60,290,30),c) for i in range(4)]; 
    with at(x,y,s,rot-42): fi(rr(-176,20,70,220,34),c)
    with at(x,y,s,rot): pk.c.drawPath(cv((-90,70),(0,104),(90,60),close=False),ST(mix(c,INK,.25),9)); pk.c.drawPath(cv((-60,0),(20,20),(96,-6),close=False),ST(mix(c,INK,.25),9))
def bill(x,y,s,rot=0.,inside=None):
    """a cartoon fifty"""
    with at(x,y,s,rot):
        fi(rr(-500+14,-250+18,1000,500,18),INK,.25); fi(rr(-500,-250,1000,500,18),(214,232,200)); fi(rr(-476,-226,952,452,12),MG); fi(rr(-456,-206,912,412,8),(226,240,212)); [tx('50',a,b,110,DG,'bowl') for a,b in((-380,-110),(380,-110),(-380,186),(380,186))]; [fi(rr(q*330-90,-30+i*30,180,10,5),SG2) for q in(-1,1) for i in range(3)]
        fi(el(0,0,212,226),DG); k=pk.c; k.save(); k.clipPath(el(0,0,196,210),True); fi(rr(-300,-300,600,600),SG2); inside and inside(); k.restore()
def file_(x,y,s=1.,rot=0.,c=(244,206,130)):
    with at(x,y,s,rot): fi(rr(-130,-176,120,40,10),c); fi(rr(-130,-150,260,180,8),c); fi(rr(-116,-166,232,30),CRE); fi(rr(-130,-130,260,160,8),mix(c,WHT,.18))
def desk(y,c=WOD2): fi(rr(-900,y,3000,1400),mix(c,INK,.15)); fi(rr(-900,y-34,3000,52,8),c); [fi(rr(-150+i*300,y+70,250,500,10),c) for i in range(6)]
def station(T=0.):
    flat((120,164,150)); [fi(rr(-900+i*150,-900,74,2300),(130,174,158)) for i in range(20)]; fi(rr(-900,1000,3000,20),DG); fi(rr(-900,1020,3000,2000),(92,130,120)); fi(rr(90,330,330,440,10),DG); fi(rr(110,350,290,400,6),(60,110,100)); [fi(rr(136+i*52,350,16,400),GRY) for i in range(5)]; fi(rr(600,360,390,170,12),DG); tx('POLICE',795,476,92,YEL,'bowl',mw=330)
def archive(T=0.,dx=0.):
    """shelves and shelves"""
    flat((96,66,70)); 
    for j in range(6):
        fi(rr(-900,420+j*210,3000,22),WOOD)
        for i in range(24): w=34+(i*7+j*5)%26; x=(i*92+dx+j*37)%2200-600; h=120+(i*13+j*29)%50; fi(rr(x,420+j*210-h,w+24,h,4),(BUR,APR2,MG,(244,206,130),NAV,CRE)[(i*5+j)%6]); fi(rr(x+6,420+j*210-h+24,w+12,16),CRE,.8)
