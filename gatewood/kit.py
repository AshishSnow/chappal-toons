"""Washington 1866 and 1872: dirt streets, two fast horses, a general with a cigar, a policeman who does not blink. Colors: money green, cream, apricot, burgundy, sky"""
import sys; sys.path.insert(0,'/home/claude/ink/gatewood'); import base; from base import *; import pk
INK=(44,26,66); CRE=(255,247,230); YEL=(255,224,92); PK=(238,64,120); PK2=(196,36,94); LV=(190,176,244); LV2=(160,142,226); PC=(255,196,158); TG=(255,126,66); TG2=(230,92,48); LM=(178,218,92); LM2=(128,184,84); FO=(58,92,128); FO2=(44,68,106); DN=(84,112,190); DN2=(62,86,158); KH=(214,180,116); KH2=(176,140,86); OLV=(104,110,70); SKY1=(150,206,255); AQ=(120,212,220); BRN=(128,80,70); BRN2=(96,58,62); GRY=(164,160,184); SKIN=(255,206,172); SKD=(232,128,112); BLK=(52,38,72); GOLD=YEL; WOOD=(226,164,110); WOD2=(178,114,84); BUR=PK2; BUR2=PK2; RED=TG; BUT=YEL; PLUM=PK2; BRK2=PK2; GRN2=LM2; NAV=DN2; MG=LM2; APR=PC; SAN=(244,206,160); LIM=YEL; NI=INK; NIG=(52,44,110); NIG2=(36,30,84)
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

GW=(244,240,250); GW2=(214,206,232)
def b_ging(c,d,collar=CRE,apron=None,hem=-74):
    """gingham dress to below the knee"""
    def f(K,W,fl):
        k=pk.c; p=cv((-W*.82,-414),(0,-440),(W*.82,-414),(W*.96,-300),(W*.94,-250),(W*1.34,hem,1),(0,hem+14),(-W*1.34,hem,1),(-W*.94,-250),(-W*.96,-300)); fi(p,c); k.save(); k.clipPath(p,True); [fi(rr(-240+i*44,-460,20,420),d,.55) for i in range(12)]; [fi(rr(-240,-456+i*44,480,20),d,.55) for i in range(10)]; fi(rr(-240,-270,480,26),PK2); k.restore(); [fi(cv((0,-430),(q*66,-436),(q*58,-388),(q*14,-396)),collar) for q in(-1,1)]; ci(0,-404,9,YEL)
    return f
def b_curt(c,hem=-60):
    """a shower curtain with ducks"""
    def f(K,W,fl):
        k=pk.c; p=cv((-W*.9,-420),(0,-450),(W*.9,-420),(W*1.25,-260),(W*1.5,hem,1),(W*.7,hem+26),(0,hem),(-W*.7,hem+26),(-W*1.5,hem,1),(-W*1.25,-260)); fi(p,c); k.save(); k.clipPath(p,True); [k.drawLine(q*W*.5,-420,q*W*.8,-40,ST(mix(c,DN,.35),9)) for q in(-1,0,1)]; [duck(-150+i*100+50*(j%2),-330+j*96,.34) for i in range(4) for j in range(4)]; k.restore(); ci(0,-420,13,PK)
    return f
def duck(x,y,s,rot=0.,fx=1):
    with at(x,y,1,rot,s*fx,s): fi(cv((-90,0),(-110,-50),(-40,-20),(10,-60),(60,-20),(70,30),(0,62),(-70,44)),YEL); ci(44,-60,42,YEL); fi(el(92,-52,26,12),TG); ci(56,-70,8,INK)
def straw(c,b):
    def f(w,o,v): bunhair(0)(w,o,v); fi(cv((-w*.86,-190),(-w*.8,-290),(-w*.3,-318),(w*.3,-318),(w*.8,-290),(w*.86,-190)),c); [pk.c.drawLine(-w*.7+i*w*.35,-204,-w*.6+i*w*.3,-308,ST(mix(c,WOD2,.35),5)) for i in range(5)]; fi(rr(-w*.86,-236,w*1.72,34),b); fi(cv((-w*1.75,-196),(-w*.9,-212),(0,-222),(w*.9,-212),(w*1.75,-196),(w*.9,-172),(0,-184),(-w*.9,-172)),mix(c,WOD2,.18))
    return f
def bunhair(b=1):
    def f(w,o,v): b and (ci(0,-264,48,GW2),ci(-8,-272,38,GW)); [ci(q*(w-4),-150,30,GW2) for q in(-1,1)]; fi(cv((-w-10,-112),(-w-14,-190),(-w*.5,-244),(0,-252),(w*.5,-244),(w+14,-190),(w+10,-112),(w*.86,-176),(w*.3,-206),(0,-188),(-w*.3,-206),(-w*.86,-176)),GW); [pk.c.drawPath(cv((q*w*.1,-246),(q*w*.5,-226),(q*w*.9,-176),close=False),ST(GW2,6)) for q in(-1,1)]
    return f
def curthood(c):
    def f(w,o,v): fi(cv((-w-30,-20),(-w-40,-150),(-w*.8,-262),(0,-296),(w*.8,-262),(w+40,-150),(w+30,-20),(w+2,-60),(w-2,-160),(w*.6,-214),(0,-226),(-w*.6,-214),(-w+2,-160),(-w-2,-60)),c); bunhair_(w); duck(-w*.55,-250,.24); duck(w*.5,-254,.24); duck(-w-18,-110,.2); duck(w+18,-104,.2)
    return f
def bunhair_(w): fi(cv((-w*.94,-150),(-w*.8,-206),(0,-228),(w*.8,-206),(w*.94,-150),(w*.5,-192),(0,-182),(-w*.5,-192)),GW)
def ranger(c,b,hc):
    def f(w,o,v): hair(hc,'slick')(w,o,v); fi(cv((-w*.72,-198),(-w*.8,-280),(-w*.34,-326),(0,-300),(w*.34,-326),(w*.8,-280),(w*.72,-198)),c); fi(rr(-w*.76,-226,w*1.52,24),b); fi(el(o*.3,-198,w*1.72,18),mix(c,INK,.2))
    return f
def b_rang(c,tie,belly=1.):
    def f(K,W,fl):
        fi(cv((-W*.84,-414),(0,-440),(W*.84,-414),(W*1.06*belly,-280),(W*1.0*belly,-160),(-W*1.0*belly,-160),(-W*1.06*belly,-280)),c); [fi(rr(q*W*.5-28,-366,56,54,8),mix(c,INK,.14)) for q in(-1,1)]; fi(pg((-12,-426),(12,-426),(20,-300),(0,-270),(-20,-300)),tie); star(W*.5,-340,22,YEL); fi(rr(-W*belly,-196,W*2*belly,34),BRN2); fi(rr(-20,-200,40,42,6),YEL)
    return f
def curlers(c,q_):
    def f(w,o,v): fi(cv((-w-8,-90),(-w-12,-190),(0,-246),(w+12,-190),(w+8,-90),(w*.86,-160),(0,-196),(-w*.86,-160)),c); [fi(rr(a*w-26,b,52,36,16),q_) for a,b in((-.95,-196),(-.52,-248),(0,-268),(.52,-248),(.95,-196),(-1.08,-146),(1.08,-146))]
    return f
def pomp(c):
    def f(w,o,v): fi(cv((-w-6,-120),(-w-6,-210),(-w*.5,-250),(-w*.3,-310),(w*.4,-330),(w*.96,-284),(w*.7,-226),(w+6,-190),(w+6,-120),(w*.84,-178),(0,-206),(-w*.84,-170)),c); pk.c.drawPath(cv((-w*.2,-270),(w*.2,-300),(w*.66,-274),close=False),ST(mix(c,WHT,.3),8))
    return f
def flat_(c):
    def f(w,o,v): fi(cv((-w-5,-120,1),(-w-8,-262,1),(0,-276),(w+8,-262,1),(w+5,-120,1),(w*.86,-176),(0,-190),(-w*.86,-176)),c)
    return f
def b_jack(c,d,l):
    """a club jacket: body, sleeves another color, a big letter"""
    def f(K,W,fl):
        fi(cv((-W*.86,-414),(0,-440),(W*.86,-414),(W*1.08,-280),(W*1.0,-170),(-W*1.0,-170),(-W*1.08,-280)),c); fi(pg((-34,-436),(34,-436),(0,-330)),CRE); pk.c.drawLine(0,-330,0,-176,ST(d,6)); fi(rr(-W*1.0,-194,W*2.0,30,10),d); tx(l,W*.5,-296,76,d,'bowl'); [ci(10,-310+i*44,7,d) for i in range(3)]
    return f
def press(c,b):
    fe=fedora(c,b)
    def f(w,o,v): hair(BRN2,'slick')(w,o,v); fe(w,o,v); 
    return f
GM=dict(w=86,j=.9,h=216,skin=SKIN,slv=PK,cuff=CRE,pants=(250,214,186),sock=(250,214,186),shoe=(232,70,70),W=104,lg=190,ew=30,pup=11,nose=(18,20),mw=34,brow=GW2,ear=18,spec=1)
CAST=dict(
 gg=dict(GM,body=b_ging((255,206,222),PK),top=straw((248,214,130),PK)),
 gh=dict(GM,body=b_ging((255,206,222),PK),top=bunhair()),
 gs=dict(GM,body=b_curt((176,226,255)),slv=(176,226,255),cuff=None,top=curthood((176,226,255)),ear=0),
 r1=dict(w=88,j=1.,h=216,skin=(246,184,146),body=b_rang(KH,OLV,1.1),slv=KH,cuff=KH2,pants=OLV,sock=INK,top=ranger((196,150,92),BRN2,BRN2),W=116,lg=190,ew=31,pup=10,nose=(26,24),mw=40,brow=BRN2,mo=BRN2,ear=20),
 r2=dict(w=66,j=.76,h=246,skin=(255,214,186),body=b_rang(KH,OLV,.95),slv=KH,cuff=KH2,pants=OLV,sock=INK,top=ranger((196,150,92),BRN2,(224,130,60)),W=86,lg=260,ew=35,pup=9,nose=(16,30),mw=32,brow=(206,110,50),fr=1,ear=24),
 r3=dict(w=78,j=.86,h=226,skin=(150,98,76),body=b_rang(KH,OLV),slv=KH,cuff=KH2,pants=OLV,sock=INK,top=ranger((196,150,92),BRN2,INK),W=102,lg=220,ew=31,pup=11,nose=(22,20),mw=36,brow=INK,nc=(122,76,62),ear=18),
 r4=dict(w=100,j=1.04,h=204,skin=(255,198,164),body=b_rang(KH,OLV,1.25),slv=KH,cuff=KH2,pants=OLV,sock=INK,top=ranger((196,150,92),BRN2,GRY),W=124,lg=140,ew=28,pup=9,nose=(30,26),mw=42,brow=GRY,jowl=1,ear=20),
 da=dict(w=78,j=.84,h=222,skin=SKIN,body=b_ging((255,236,150),TG),slv=(255,236,150),cuff=None,pants=SKIN,sock=SKIN,top=curlers((150,80,60),LV),W=92,lg=190,ew=35,pup=11,nose=(15,16),mw=38,brow=(150,80,60),ear=0),
 s1=dict(w=80,j=.96,h=222,skin=(250,194,158),body=b_susp(CRE,TG,DN2),slv=CRE,cuff=None,pants=DN2,sock=INK,top=hair((150,80,60),'slick'),W=110,lg=210,ew=30,pup=10,nose=(24,24),mw=38,brow=(150,80,60),ear=20),
 s2=dict(w=70,j=.8,h=236,skin=(255,206,178),body=b_coat((110,170,150),CRE,TG,1.),slv=(110,170,150),cuff=CRE,pants=INK,sock=INK,top=hair((96,58,62),'mess'),W=90,lg=230,ew=32,pup=10,nose=(18,28),mw=34,brow=(96,58,62),ear=20,spec=1),
 po=dict(w=82,j=.9,h=230,skin=(242,178,142),body=b_susp((240,120,90),DN2,DN2,1.06),slv=(240,120,90),cuff=None,pants=DN2,sock=INK,top=slouch((206,164,104),BRN2),W=112,lg=220,ew=30,pup=9,nose=(32,28),mw=38,brow=GW2,brd=GW,ear=22),
 g1=dict(w=82,j=.94,h=226,skin=(140,90,70),body=b_jack(DN2,YEL,'K'),slv=CRE,cuff=YEL,pants=BLK,sock=CRE,top=flat_((40,28,44)),W=118,lg=230,ew=29,pup=11,nose=(24,20),mw=38,brow=(40,28,44),nc=(112,70,58),ear=18),
 g2=dict(w=72,j=.82,h=240,skin=(246,190,150),body=b_jack(PK2,CRE,'V'),slv=BLK,cuff=CRE,pants=DN2,sock=CRE,top=pomp((52,36,52)),W=98,lg=260,ew=29,pup=10,nose=(18,30),mw=34,brow=(52,36,52),ear=20),
 g3=dict(w=90,j=1.,h=212,skin=(206,146,108),body=b_jack(DN2,YEL,'K'),slv=CRE,cuff=YEL,pants=BLK,sock=CRE,top=pomp((70,40,44)),W=130,lg=180,ew=28,pup=10,nose=(28,24),mw=40,brow=(70,40,44),nc=(176,112,86),ear=18),
 re=dict(w=72,j=.78,h=236,skin=(255,206,172),body=b_coat((150,120,200),CRE,YEL,1.),slv=(150,120,200),cuff=CRE,pants=INK,sock=INK,top=press((150,120,200),CRE),W=92,lg=240,ew=33,pup=9,nose=(18,32),mw=36,brow=BRN2,ear=22),
 r_=dict(w=92,j=1.,h=212,skin=(232,168,132),body=b_coat((96,150,170),CRE,PK,1.15),slv=(96,150,170),cuff=CRE,pants=INK,sock=INK,top=press((96,150,170),INK),W=122,lg=170,ew=30,pup=9,nose=(28,24),mw=42,brow=INK,mo=INK,ear=22),
)
def guy(who,x,y,s=1.,rot=0.,sq=0.,look=(0,0),lid=.06,talk=0.,brow=0.,hx=0.,hy=0.,L=None,R_=None,run=None,d=-1,step=0.,legs=True,grin=0.,sad=0.,tilt=0.,bl=30,br=-30,arms=True,hold=None,wet=0.,props=None,pup=None,ew=None,fl=1,top=True,sit=False,hb=0.,mud=0,flap=0.,back=None,brk=0,leaf=0):
    """feet at x,y; about 700 tall. d=-1 runs left"""
    K=CAST[who]; k=pk.c; u=(CLK[0]+.41*(len(who)*7+int(s*10)))%2.7
    if u<.12 and not K.get('nb') and 0<lid<.7 and talk<.5 and run is None: lid=max(lid,1-abs(u-.06)/.06*.3)
    W=K['W']; k.save(); k.translate(x,y); SHD[0] and run is None and fi(el(0,2,120*s,16*s),INK,.18); k.rotate(rot); k.scale(s*(1+sq*.75)*fl,s*(1-sq)*(1+.006*math.sin(CLK[0]*5+x)))
    def leg(hp,ft,b,tint=0):
        m=mix(K['pants'],INK,.18*tint); c2=mix(K['sock'],INK,.18*tint); kx,ky=(hp[0]+ft[0])/2-b*.9,(hp[1]+ft[1])/2; noodle(hp,ft,b,48,c2); noodle(hp,(kx*.9+hp[0]*.1,ky),b*.4,62,m); fi(rr(ft[0]-34+18*(d if run is not None else (1 if ft[0]>0 else -1)),ft[1]-16,74,36,16),K.get('shoe',INK)); K.get('shoe') and fi(rr(ft[0]-34+18*(d if run is not None else (1 if ft[0]>0 else -1)),ft[1]+6,74,14,6),CRE)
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
    back and back()
    K['body'](K,W,fl)
    with at(hx*16,-432+hb,1,tilt):
        w=K['w']; o=hx*34; v=hy*18; h=K.get('h',226); fi(rr(-28,-16,56,40),mix(K['skin'],SKD,.5)); K.get('ear') and [ci(q*(w+4)-hx*8,-120,K['ear'],mix(K['skin'],SKD,.4)) for q in(-1,1)]; fi(jaw(w,K['j'],h),K['skin'])
        K.get('jowl') and [fi(el(q*w*.66+o*.3,-36,40,34),mix(K['skin'],SKD,.25)) for q in(-1,1)]
        K.get('fr') and [[ci(o+q*(60+i*13),-88+v+(i%2)*13,4.5,SKD) for i in range(3)] for q in(-1,1)]
        K.get('brd') and shortb(K['brd'])(w,o,v)
        top and K['top'](w,o,v); eyes(o,v,look,lid,ew or K['ew'],pup or K['pup'],w*.44,brow,K['skin'],K['brow'],wet); mouth_(o*.95,v,K['mw'],talk,grin,sad)
        n=K['nose']; K.get('mo') and fi(cv((o,-72+v),(o+58,-62+v),(o+66,-40+v),(o,-52+v),(o-66,-40+v),(o-58,-62+v)),K['mo']); fi(el(o*1.35,-92+v,*n),mix(K['skin'],SKD,.75) if not K.get('nc') else K['nc']); fi(el(o*1.35-n[0]*.3,-92+v-n[1]*.4,n[0]*.3,n[1]*.22),WHT,.5)
        K.get('over') and K['over'](w,o,v); K.get('spec') and specs(w,o,v)
        if brk: [k.drawLine(o+w*.44+a,-138+v+b,o+w*.44+c_,-138+v+e,ST(WHT,6)) for a,b,c_,e in((-26,-28,4,0),(4,0,30,-12),(4,0,12,34),(4,0,-24,14))]; k.save(); k.translate(o,-138+v); k.rotate(-18); k.drawPath(rr(-20,-13,40,26,4),P(CRE)); k.restore()
        if leaf: [fi(el(a,b,26,12),LM2 if i%2 else LM) for i,(a,b) in enumerate(((-w*.7,-232),(w*.5,-262),(w*.9,-190)))]
        if 0: [k.drawPath(cv((-w-12,-96+i*40),(o*1.3,-74+i*42),(w+12,-96+i*40),close=False),ST(GRY,9)) for i in(0,)]
        if mud: [fi(el(a*w,b,c_*26,c_*18),(112,98,108)) for a,b,c_ in((-.64,-74,.75),(.60,-84,.7),(.50,-28,.6),(-.45,-22,.45))]
        if wet: [fi(el(o+q*(w*.44+10),-96+v+((CLK[0]*170+q*30)%110),9,15),(120,200,250)) for q in(-1,1)]
    hold and hold()
    if arms: (arm(L,-1,bl) if not(run is not None and d>0) else None,arm(R_,1,br) if not(run is not None and d<0) else None)
    props and props(); k.restore()
def star(x,y,r,q=GOLD,rot=0.): fi(pg(*[(x+(r if i%2==0 else r*.45)*math.cos(rot+i*math.pi/5-1.57),y+(r if i%2==0 else r*.45)*math.sin(rot+i*math.pi/5-1.57)) for i in range(10)]),q)


# ------------------------------------------------------------ things
def sack(x,y,s,rot=0.,T=0.):
    with at(x,y,s,rot): fi(cv((-70,-120),(0,-132),(70,-120),(104,0),(96,110),(0,136),(-96,110),(-104,0)),DN); fi(cv((10,-130),(70,-120),(104,0),(96,110),(20,134)),DN2,.5); fi(cv((-46,-170),(0,-150),(46,-170),(56,-120),(-56,-120)),DN); fi(rr(-60,-136,120,22,10),YEL); fi(rr(-46,-20,80,76,10),DN2); pk.c.drawPath(rr(-38,-12,64,60,8),ST(PC,5)); 
def sneak(x,y,s,rot=0.,c=(232,70,70),worn=0.,fx=1):
    with at(x,y,1,rot,s*fx,s):
        fi(cv((-120,-130,1),(-10,-130,1),(20,-60),(110,-40),(140,10),(136,30,1),(-130,30,1),(-132,-40)),c); fi(rr(-140,18,290,34,14),CRE); fi(cv((76,-50),(120,-34),(146,14),(140,30),(86,24)),CRE); [pk.c.drawLine(-24+i*26,-112+i*26,24+i*26,-128+i*28,ST(CRE,9)) for i in range(3)]; ci(-70,-54,26,CRE); star(-70,-54,18,c)
        if worn: fi(el(70,-4,26*worn,20*worn),INK); ci(72,-2,13*worn,SKIN); ci(56,2,9*worn,SKIN); [pk.c.drawLine(-110+i*70,44,-120+i*70,80,ST(CRE,7)) for i in range(4)]
def tent(x,y,s):
    with at(x,y,s): fi(pg((-220,0),(0,-260),(220,0)),TG); fi(pg((-60,0),(0,-260),(60,0)),INK); pk.c.drawLine(-220,0,-270,30,ST(INK,8)); pk.c.drawLine(220,0,270,30,ST(INK,8))
def mapp(x,y,s,rot=0.):
    with at(x,y,s,rot): [fi(pg((-210+i*140,-130+(i%2)*26),(-70+i*140,-104-(i%2)*26),(-70+i*140,136-(i%2)*26),(-210+i*140,110+(i%2)*26)),CRE if i%2 else PC) for i in range(3)]; pk.c.drawPath(cv((-170,80),(-90,10),(-20,40),(60,-40),(150,-70),close=False),ST(PK,14)); star(150,-76,26,TG)
def xout(x,y,s,t):
    for i in range(2):
        u=eo((t-i*.07)/.08); q=1 if i==0 else -1
        if u>0: pk.c.drawLine(x-150*s*q,y-150*s,x-150*s*q+300*s*q*u,y-150*s+300*s*u,ST(WHT,60*s)); pk.c.drawLine(x-150*s*q,y-150*s,x-150*s*q+300*s*q*u,y-150*s+300*s*u,ST(PK,38*s))
def curt(x,y,s,T=0.,w=360,h=420,rot=0.):
    with at(x,y,s,rot):
        k=pk.c; p=cv((-w/2,0,1),(w/2,0,1),(w/2+8*math.sin(T*6),h*.5),(w/2,h,1),(w*.2,h+18),(0,h-8),(-w*.2,h+18),(-w/2,h,1),(-w/2+8*math.sin(T*6+1),h*.5)); fi(p,(176,226,255)); k.save(); k.clipPath(p,True); [k.drawLine(-w/2+40+i*70,0,-w/2+34+i*72,h+20,ST((140,196,240),10)) for i in range(6)]; [duck(-w/2+60+i*110+40*(j%2),70+j*110,.42) for i in range(4) for j in range(4)]; k.restore(); fi(rr(-w/2-30,-16,w+60,16,8),GRY); [k.drawPath(el(-w/2+20+i*(w-40)/5,0,12,16),ST(INK,6)) for i in range(6)]
def snake(x,y,s,T=0.,look=(0,0),lid=.2,brow=0.,talk=0.,h=520,lean=0.,tong=0.,sad=0.,col=(214,128,84),dk=(150,70,62),pup=10):
    """a coiled copperhead. y = ground"""
    with at(x,y,s):
        [fi(el(8*math.sin(i*2),-34-i*52,190-i*30,46),dk if i%2 else col) for i in range(3)]; [fi(el(-110+j*76-i*6,-30-i*52,26,20),dk if not i%2 else col) for i in range(2) for j in range(4)]
        P0=(0,-140); w=26*math.sin(T*5); top_=(lean,-h); k=pk.c; p=skia.Path(); p.moveTo(*P0); p.cubicTo(-120+w,-240,120+w+lean*.5,-h*.7,*top_); k.drawPath(p,ST(col,84))
        m=skia.PathMeasure(p,False); [ (lambda q:fi(el(q.x(),q.y(),30,15),dk))(m.getPosTan(m.getLength()*u)[0]) for u in(.15,.34,.53,.72)]
        with at(top_[0],top_[1],1,0): 
            fi(cv((-96,-20),(-70,-104),(0,-128),(70,-104),(96,-20),(56,44),(0,62),(-56,44)),col); fi(cv((-40,-110),(0,-126),(40,-110),(24,-70),(0,-56),(-24,-70)),dk)
            if tong>0: k.drawLine(0,40,0,40+90*tong,ST(PK,12)); [k.drawLine(0,40+90*tong,q*24,40+124*tong,ST(PK,10)) for q in(-1,1)]
            if talk>.1: fi(cv((-50,4),(0,-4),(50,4),(34,40+40*talk),(0,52+50*talk),(-34,40+40*talk)),(112,24,54)); [fi(pg((q*36,4),(q*22,4),(q*28,38)),WHT) for q in(-1,1)]
            else: k.drawPath(cv((-44,18+sad*10),(0,24-sad*12),(44,18+sad*10),close=False),ST(mix(dk,INK,.5),8))
            for q in(-1,1):
                cx,cy=q*50,-52; e=el(cx,cy,30,34); fi(e,YEL); k.save(); k.clipPath(e,True); fi(el(cx+look[0]*13,cy+look[1]*14,pup*.7,pup*1.8),INK); fi(rr(cx-50,cy-100,100,66+70*lid),dk); k.restore(); k.drawLine(cx-q*26,cy-40+(brow*-14),cx+q*28,cy-40+brow*12,ST(dk,13))
def trunk(x,y,w,h,q,bz=False): fi(pg((x-w*.5,y-h),(x+w*.5,y-h),(x+w*.72,y+20),(x-w*.72,y+20)),q); bz and fi(rr(x-w*.24,y-h*.52,w*.48,w*1.0,4),CRE)
def tree(x,y,s,a,b,tr=BRN2,ph=0.,bend=0.,bz=False):
    """tall tree with round leaf clouds"""
    with at(x,y,s,0): 
        q=skia.Path(); q.moveTo(0,20); q.quadTo(0,-260,bend*260,-520); pk.c.drawPath(q,ST(tr,52)); bz and fi(rr(-16,-260,32,62,4),CRE)
        for i,(u,v,r) in enumerate(((-110,-500,130),(110,-520,140),(0,-430,120),(-40,-660,140),(70,-680,110))): fi(el(u+bend*(300+.3*(-v)),v+abs(bend)*90+6*math.sin(ph+i),r*(1+abs(bend)*.35),r*.9*(1-abs(bend)*.25)),b if i in(1,4) else a)
def ridges(T,y=1000,cols=((214,200,252),(190,172,244),(160,140,226),(122,112,200),(86,88,168)),dx=0.,amp=1.,pop=None,step=120):
    """blue mountains behind blue mountains"""
    for i,q in enumerate(cols):
        r=np.random.default_rng(10+i); u=1. if pop is None else over(pop-i*.10); o=dx*(.15+.2*i); Y=y+i*step+(1-u)*700; X=np.arange(-700,2000,210); pts=[(x+o%210-210,Y-amp*r.uniform(40,210)*(1.3-.12*i)) for x in X]
        fi(cv(*pts,(2100,Y+1600,1),(-900,Y+1600,1)),q)
def woods(T,dx=0.,pal=0,ground_=1400,bz=True,sky=None,n=7):
    """forest walk"""
    P_=(dict(s=((255,226,170),(255,246,210)),far=(226,222,150),a=LM,b=LM2,a2=(206,232,120),b2=(168,210,110),tr=BRN2,g=(150,196,92),g2=(206,160,110)),
        dict(s=((60,50,124),(120,92,170)),far=(74,62,138),a=(58,70,134),b=(48,56,116),a2=(80,84,156),b2=(68,72,142),tr=(40,32,84),g=(48,50,104),g2=(70,66,130)),
        dict(s=((255,178,130),(255,226,180)),far=(244,160,120),a=TG,b=(246,170,64),a2=(255,160,90),b2=(255,196,96),tr=BRN2,g=(214,120,74),g2=(240,186,130)),
        dict(s=(SKY1,(224,240,255)),far=(176,208,232),a=(110,178,128),b=(84,152,118),a2=(150,206,150),b2=(128,190,138),tr=BRN,g=(128,186,110),g2=(222,184,130)))[pal]
    grad(*(sky or P_['s']),100,ground_); ridges(T,ground_-360,(mix(P_['s'][0],P_['far'],.5),P_['far']),dx,.8)
    for lay,(sc,sp_,yy,a,b,f) in enumerate(((.72,230,ground_-60,P_['a2'],P_['b2'],.45),(1.15,370,ground_+10,P_['a'],P_['b'],1.))):
        for i in range(-2,n+4): x=(i*sp_+dx*f)%(sp_*(n+5))-sp_*2; tree(x,yy+(i%3)*14,sc*(1+.08*(i%3)),a,b,P_['tr'] if lay else mix(P_['tr'],P_['far'],.45),i+T*2,0,bz=bz and lay==1 and i%3==0)
    fi(rr(-900,ground_,3000,1400),P_['g']); fi(cv((-900,ground_+70,1),(200,ground_+90),(1000,ground_+64),(2000,ground_+84,1),(2000,ground_+330,1),(900,ground_+300),(100,ground_+330),(-900,ground_+310,1)),P_['g2']); [fi(el((i*260+dx*1.1)%2600-700,ground_+40+(i%4)*96,44,15),mix(P_['g'],INK,.14)) for i in range(10)]
def rain(T,a=.7,n=60,v=3600,ang=28,q=CRE,w=7,L=170):
    r=np.random.default_rng(8); k=pk.c; k.save(); k.translate(540,960); k.rotate(ang)
    for i in range(n): x=r.uniform(-1300,1300); y=(r.uniform(0,2800)+T*v*r.uniform(.8,1.2))%2800-1400; fi(rr(x,y,w*r.uniform(.5,1.),L*r.uniform(.5,1.1),4),q,a)
    k.restore()
def kitchen(T,dx=0.):
    flat((255,214,150)); [fi(rr(-900+i*120,-400,56,1700),(255,224,172)) for i in range(26)]; fi(rr(-900,1180,3000,1400),(150,206,200)); [fi(pg((x+j*60,1180+j*150),(x+150+j*60,1180+j*150),(x+190+j*60+20,1330+j*150),(x+40+j*60+20,1330+j*150)),(232,246,236)) for j in range(5) for x in range(-900+(j%2)*150,1900,300)]; fi(rr(-900,1160,3000,26),CRE)
    fi(rr(60+dx,380,300,330,14),CRE); fi(rr(84+dx,404,252,282,6),SKY1); fi(rr(204+dx,404,12,282),CRE); [fi(pg((60+dx+q*150,366),(210+dx+q*150,366),(60+dx+q*300,620)),PK) for q in(0,)]; fi(pg((210+dx,366),(372+dx,366),(372+dx,620)),PK)
def phone(x,y,s,rot=0.,sh=0.):
    """a wall phone"""
    with at(x,y,s,rot): fi(rr(-110,-170,220,340,36),PK); ci(0,40,82,CRE); [ci(54*math.cos(a),40+54*math.sin(a),15,PK2) for a in np.arange(0,6.28,.63)]; ci(0,40,24,PK2)
    with at(x,y-150*s-sh,s,rot*1.5): fi(rr(-170,-50,340,64,32),PK2); [fi(rr(q*140-44,-40,88,90,26),PK2) for q in(-1,1)]
def handset(x,y,s,rot):
    with at(x,y,s,rot): fi(rr(-26,-150,52,300,24),PK2); [fi(rr(-26,q*120-44,86,88,24),PK2) for q in(-1,1)]
def booth(T,x=540,y=1650,s=1.,inside=None,sky=((255,150,120),(255,220,160))):
    with at(x,y,s):
        fi(rr(-330,-1290,660,1300,20),TG2); fi(rr(-290,-1120,580,1090,8),(255,236,190)); inside and inside(); k=pk.c
        fi(pg((-290,-500),(-60,-1120),(40,-1120),(-290,-240)),WHT,.25); [fi(rr(a,-1130,26,1120),TG) for a in(-330,304)]; fi(rr(-330,-60,660,80),TG); fi(rr(-350,-1300,700,180,20),TG); tx('TELEPHONE',0,-1180,92,CRE,'bowl',mw=560)
def flash(x,y,t,s=1.):
    if 0<=t<.16: star(x,y,300*s*(1-t/.16*.4),WHT,t*3); ci(x,y,110*s,WHT)
import functools
sys.path.insert(0,'/home/claude/ink')
@functools.lru_cache(None)
def usa(lon,lat,span):
    import geo; M=geo.Map(lon,lat,span,1080,1920); return M,M.path('United States of America'),M.path('Canada'),M.path('Mexico')
def house_(x,y,w,h,c,T=0.,sd=0):
    fi(rr(x,y-h,w,h+6),c); fi(rr(x-12,y-h-26,w+24,34,4),mix(c,INK,.3)); n=max(2,int(w//90)); [fi(rr(x+18+i*(w-36)/n+8,y-h+34+j*130,(w-36)/n-18,86,4),(CRE if (i+j+sd)%4==0 else mix(c,INK,.5))) for i in range(n) for j in range(int((h-150)//130)+1)]; fi(rr(x+w*.36,y-118,w*.26,120,6),mix(c,INK,.45)); fi(rr(x+w*.3,y-16,w*.38,18),CRE)
