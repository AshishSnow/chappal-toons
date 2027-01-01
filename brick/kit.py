"""Vernal, 1916: a desert town post office. cast: the postmaster, William, a freight man, a driver, Washington boss + aide, a mail carrier today. Brick = the color of the story"""
import sys; sys.path.insert(0,'/home/claude/ink/brick'); import base; from base import *; import pk
BRK=(222,84,54); BRK2=(188,60,44); MOR=(255,214,178); PLUM=(84,38,78); PLU2=(58,26,58); MINT=(150,214,190); MIN2=(122,190,168); BUT=(255,206,84); GOLD=BUT; RED=(226,52,62); CRE=(255,244,222); WOOD=(222,164,98); WOD2=(182,120,68); WOD3=(128,78,50); SAND=(244,196,128); SAN2=(228,172,104); SKYT=(120,206,226); PNK=(255,206,184); SKIN=(252,200,158); SKD=(232,140,104); BRN=(128,80,54); BRND=(92,54,38); GRY=(150,156,172); BLU=(66,120,200); MAU=(176,126,176); GRN2=(70,150,110); LEA=BRN; LED=BRND; NAVY=PLUM; NAV2=PLU2; VIO=MAU
base.CR=CRE; CR=CRE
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
CAST=dict(
 pm=dict(w=96,j=1.0,h=240,skin=(255,196,170),body=b_vest(CRE,PLUM,1.12),slv=CRE,cuff=BRK,pants=(70,64,90),sock=(70,64,90),top=visor,W=124,lg=104,ew=33,pup=10,nose=(30,24),mw=40,brow=(206,200,196),spec=1,mo=(240,236,230),ear=24),
 wil=dict(w=72,j=.78,h=262,skin=SKIN,body=b_check((52,156,150),(34,118,122),CRE,BRK),slv=(52,156,150),cuff=CRE,pants=(52,156,150),sock=(34,118,122),top=boater((255,226,140),BRK),W=96,lg=300,ew=33,pup=13,nose=(20,36),mw=44,brow=(94,52,38),ear=18),
 frt=dict(w=98,j=.95,h=220,skin=(226,150,112),body=b_susp((214,74,66),BRND,(92,92,126),1.15),slv=(214,74,66),pants=(92,92,126),sock=BRND,top=slouch((150,104,70),INK),W=138,lg=200,ew=27,pup=10,nose=(38,30),mw=38,brow=(110,56,34),brd=(150,78,44)),
 drv=dict(w=80,j=.86,h=226,skin=(250,194,150),body=b_coat((216,176,120),CRE,None,1.02),slv=(216,176,120),pants=BRND,sock=INK,top=goggles((130,84,58)),W=106,lg=210,ew=32,pup=9,nose=(26,22),mw=42,brow=(90,60,40)),
 bos=dict(w=112,j=1.08,h=216,skin=(250,186,158),body=b_coat((50,46,74),CRE,'bow',1.25),slv=(50,46,74),cuff=CRE,pants=(50,46,74),sock=INK,top=burns((196,190,200)),W=130,lg=170,ew=28,pup=10,nose=(36,28),mw=50,brow=(170,164,176),jowl=1,ear=24),
 aid=dict(w=60,j=.66,h=232,skin=(255,222,190),body=b_coat((206,120,140),CRE,PLUM,.9),slv=(206,120,140),cuff=CRE,pants=(120,70,96),sock=INK,top=hair((224,150,62),'slick'),W=78,lg=210,ew=36,pup=9,nose=(14,24),mw=28,brow=(190,110,40),spec=1,ear=16),
 car=dict(w=78,j=.82,h=222,skin=(150,98,70),body=b_susp((150,200,240),(60,76,130),(60,76,130),.96),slv=(150,200,240),pants=(60,76,130),sock=(60,76,130),top=pony((48,30,34),(60,76,130)),W=92,lg=220,ew=35,pup=12,nose=(20,18),mw=42,brow=(48,30,34),nc=(112,66,48)),
 bri=dict(w=84,j=.95,h=214,skin=(214,150,112),body=b_susp(CRE,BRN,(86,110,150),1.),slv=CRE,pants=(86,110,150),sock=BRND,top=cap_((120,110,120),(90,82,96)),W=114,lg=190,ew=29,pup=10,nose=(28,24),mw=42,brow=INK),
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
# ------------------------------------------------------------ props and places
def brick(x,y,s=1.,rot=0.,wrap=0.):
    with at(x,y,s,rot):
        fi(rr(-70,-30,140,60,6),BRK); fi(rr(-70,8,140,22,6),BRK2); [fi(el(q*34,-10,12,7),BRK2) for q in(-1,0,1)]
        if wrap>0: pk.c.save(); pk.c.clipRect(R(-80,-40,160*wrap,80)); fi(rr(-76,-36,152,72,6),(236,206,158)); fi(rr(-10,-36,20,72),(206,168,116)); fi(pg((-76,-36),(-40,0),(-76,36)),(220,186,136)); pk.c.restore()
def stamp(x,y,s=1.,q=RED): 
    with at(x,y,s): fi(rr(-26,-32,52,64),CRE); fi(rr(-19,-25,38,50),q); ci(0,-2,11,CRE)
def crate(x,y,s=1.,rot=0.,t='BANK',sq=0.,bricks=False,q=0.):
    """y = bottom, 260 x 190"""
    with at(x,y,1,rot):
        k=pk.c; k.scale(s*(1+sq*.6),s*(1-sq)); bricks and [fi(rr(-112+i*46,-214,42,60,4),(236,206,158) if i%2 else BRK) for i in range(5)]
        a=mix(WOOD,PLU2,q); b=mix(WOD2,PLU2,q); fi(rr(-130,-190,260,190,8),b); [fi(rr(-124,-184+i*61,248,55,4),a) for i in range(3)]; [fi(rr(u,-190,24,190,4),b) for u in(-130,106)]; t and tx(t,0,-70,66,mix(WOD3,PLU2,q),'bowl',mw=170); q<.3 and stamp(80,-144,.72,RED if t!='LUNCH' else GRN2)
def wall(x,y,w,n,s=1.,seed=1,T=0.,jig=0.,q=0.,t='BANK'):
    """a pile: n rows of crates, each row a little shorter"""
    r=np.random.default_rng(seed)
    for j in range(n):
        m=max(1,w-j//2)
        for i in range(m): crate(x+(i-(m-1)/2)*268*s+r.uniform(-14,14)*s,y-j*192*s,s,r.uniform(-2.5,2.5)+jig*math.sin(T*30+i+j*2),t,0,False,q)
def office(T=0.,z=0,door=True,clock=True,dark=0.):
    """the Vernal post office"""
    flat(MINT); [fi(rr(-900+i*150,-900,75,2400),MIN2,.45) for i in range(20)]; fi(rr(-900,1000,3000,520),mix(MIN2,GRN2,.55)); fi(rr(-900,990,3000,26),CRE); fi(rr(-900,1500,3000,1400),WOOD); [fi(rr(-900,1500+i*70,3000,6),WOD2) for i in range(12)]
    fi(rr(560,420,470,470,10),WOD3)
    for i in range(5):
        for j in range(5): fi(rr(578+i*89,438+j*89,78,78,4),PLU2); (i*3+j*5)%4 and fi(rr(590+i*89,462+j*89+(i%2)*8,54,46,3),(CRE,BUT,PNK)[(i+j)%3])
    clock and (ci(300,560,96,WOD3),ci(300,560,78,CRE),pk.c.drawLine(300,560,300+50*math.cos(T*2),560+50*math.sin(T*2),ST(INK,9)),pk.c.drawLine(300,560,300+34*math.cos(T*.3),560+34*math.sin(T*.3),ST(INK,12)),ci(300,560,10,RED))
def counter(y=1290,t='MAIL'): fi(rr(-900,y-34,3000,46,8),WOD3); fi(rr(-900,y+10,3000,1200),WOD2); [fi(rr(-120+i*330,y+50,290,420,10),WOOD) for i in range(5)]; 
def bell(x,y,s=1.,u=0.):
    with at(x,y,s,8*u): fi(cv((-46,0,1),(-42,-44),(0,-62),(42,-44),(46,0,1)),BUT); fi(rr(-56,-6,112,14,6),INK); fi(rr(-7,-78,14,20,5),INK)
def street(T,dx=0.,sky=(SKYT,PNK)):
    """Vernal, dirt road, wood fronts, red cliffs"""
    grad(sky[0],sky[1],200,1100); ci(880,430,90,BUT); mounts(1120,(236,140,104),5,360,dx*.1); mounts(1130,(206,104,84),9,200,dx*.15+90)
    for i,(c,w,h,t) in enumerate((((232,186,120),330,420,'FEED'),(MAU,300,480,'HATS'),((150,190,170),340,400,'CAFE'),((226,150,100),320,460,'TOOLS'))):
        x=(-420+i*560+dx)%2240-560
        fi(rr(x,1220-h,w,h,4),c); fi(rr(x-14,1220-h-26,w+28,40,6),mix(c,INK,.35)); [fi(rr(x+12+j*40,1220-h+20,5,h),mix(c,INK,.14)) for j in range(int(w/40))]; fi(rr(x+w*.14,1220-h+40,w*.72,80,8),CRE); tx(t,x+w/2,1220-h+102,58,PLUM,'bowl',mw=w*.5); fi(rr(x+w*.38,1220-170,w*.26,170,4),PLU2); [fi(rr(x+w*a,1220-200,w*.2,90,4),(190,230,236)) for a in(.1,.72)]
    fi(rr(-900,1210,3000,2000),SAND); fi(rr(-900,1210,3000,20),SAN2); [fi(el((i*310+dx*1.2)%2400-600,1330+(i%3)*110,120,12),SAN2) for i in range(8)]
def bankf(x,y,s=1.,n=1.,sign_=1.,win=True,T=0.,modern=False):
    """two-story brick front. n 0..1 built from the bottom. y = ground. 860 wide, 900 tall"""
    with at(x,y,s):
        k=pk.c; H_=900*n; fi(rr(-430,-900*max(n,.02),860,900*max(n,.02)),MOR); rows=int(H_/30); k.save(); k.clipRect(R(-430,-900,860,900))
        for j in range(rows):
            for i in range(-1,13): fi(rr(-430+i*74+(j%2)*37+2,-30*(j+1)+2,70,26,2),BRK if (i*7+j*3)%5 else BRK2 if (i+j)%2 else (240,112,74))
        k.restore()
        def w(a,b,ww,hh): 
            if -b<H_+40: fi(rr(a-ww/2-12,b-hh-12,ww+24,hh+24,8),CRE); fi(rr(a-ww/2,b-hh,ww,hh,4),(96,160,190) if not modern else (150,216,236)); fi(pg((a-ww/2,b),(a-ww/2+ww*.4,b-hh),(a-ww/2+ww*.6,b-hh),(a-ww/2+ww*.2,b)),WHT,.35); fi(rr(a-5,b-hh,10,hh),CRE)
        if win: [w(a,-540,120,190) for a in(-300,-100,100,300)]; w(-270,-90,210,220); w(270,-90,210,220)
        H_>300 and (fi(rr(-94,-330,188,330,10),CRE),fi(rr(-74,-310,148,310,6),PLUM),fi(rr(-56,-290,112,170,6),(96,160,190) if not modern else (150,216,236)),ci(50,-90,10,BUT))
        if n>.98: fi(rr(-456,-944,912,56,6),CRE); [fi(rr(-440+i*60,-900,30,22),CRE) for i in range(15)]
        if sign_>0: 
            with at(0,-412,sign_,0): fi(rr(-250,-56,500,104,10),PLU2); tx('BANK',0,32,98,BUT,'bowl')
def train(x,y,s,T,cars=3):
    """side view, going right. y = rail"""
    with at(x,y+4*math.sin(T*26),s):
        for i in range(cars): X=-420-i*400; fi(rr(X-180,-190,360,150,8),(BRK,PLUM,GRN2)[i%3]); [crate(X-112+j*112,-186-(j%2)*6,.42) for j in range(3)]; crate(X-50,-270,.42,3); crate(X+62,-270,.42,-4); [(ci(X+q*110,-36,38,INK),ci(X+q*110,-36,16,GRY)) for q in(-1,1)]; fi(rr(X+176,-90,60,16),INK)
        fi(rr(-190,-330,170,290,10),BRK2); fi(rr(-210,-356,210,36,8),INK); fi(rr(-160,-296,100,90,6),(190,230,236)); fi(rr(-40,-230,330,160,60),PLUM); fi(rr(180,-340,50,120),INK); fi(pg((160,-340),(250,-340),(226,-300),(184,-300)),INK); fi(el(70,-236,36,34),BUT); fi(pg((280,-90),(350,-20),(270,-20)),INK); ci(286,-150,26,BUT); fi(rr(-190,-90,480,50),INK)
        for i,(a,r) in enumerate(((-130,58),(20,58),(150,58),(250,36))): ci(a,-r,r,INK); ci(a,-r,r*.72,BRK); [pk.c.drawLine(a,-r,a+r*.7*math.cos(T*14+j*1.57),-r+r*.7*math.sin(T*14+j*1.57),ST(INK,8)) for j in range(4)]
        fi(rr(-130+30*math.cos(T*14),-66+20*math.sin(T*14),280,14,6),GRY)
    for i in range(7): u=(T*1.6+i/7)%1; ci(x+s*205-700*u*s,y-s*380-260*u*s,(40+90*u)*s,CRE,.9*(1-u))
def truck(x,y,s,T,rot=0.,spin=0.,load=4,drv=True,fx=1,**k):
    """old open truck facing right"""
    with at(x,y,1,rot):
        pk.c.scale(s*fx,s); fi(rr(-330,-170,420,40,6),WOD3)
        for j in range(load): [crate(-250+i*128-(j%2)*10,-168-j*92,.48,2*math.sin(T*20+i+j)) for i in range(3-(j>2))]
        drv and guy('drv',140,-60,.50,**{**dict(legs=False,look=(.6,0),L=(40,-260),R_=(110,-270),hx=.3),**k})
        fi(cv((90,-110,1),(90,-200),(110,-230),(190,-230,1),(210,-190),(370,-180),(392,-60,1),(90,-60,1)),GRN2); fi(rr(366,-200,26,140,6),BUT); ci(392,-160,24,CRE); fi(rr(-340,-132,740,34,8),INK); pk.c.drawLine(196,-230,176,-350,ST(INK,10)); pk.c.drawLine(190,-262,236,-284,ST(INK,9)); pk.c.drawLine(214,-322,256,-250,ST(INK,13))
        for a in(-220,280): ci(a,-66,70,INK); ci(a,-66,48,CRE); [pk.c.drawLine(a,-66,a+46*math.cos(spin+j*1.05),-66+46*math.sin(spin+j*1.05),ST(WOD3,9)) for j in range(6)]; ci(a,-66,14,RED)
def flame(x,y,s,T,sd=0):
    for c,z in((RED,1.),((255,140,40),.72),(BUT,.42)): a=18*math.sin(T*17+sd+z*5); fi(cv((-70*z*s+x,y),(-84*z*s+x,y-80*z*s),(x-40*z*s+a*s,y-130*z*s),(x+a*s,y-230*z*s,1),(x+36*z*s,y-140*z*s),(x+80*z*s,y-90*z*s),(x+70*z*s,y)),c)
def env(x,y,s=1.,rot=0.,q=CRE):
    with at(x,y,s,rot): fi(rr(-110,-70,220,140,6),q); pk.c.drawPath(cv((-106,-66,1),(0,16,1),(106,-66,1),close=False),ST(mix(q,INK,.35),6)); fi(rr(66,-58,32,38,3),RED)
def star(x,y,r,q=GOLD,rot=0.): fi(pg(*[(x+(r if i%2==0 else r*.45)*math.cos(rot+i*math.pi/5-1.57),y+(r if i%2==0 else r*.45)*math.sin(rot+i*math.pi/5-1.57)) for i in range(10)]),q)
def frame_(x,y,s=1.,rot=0.,inside=None):
    """gold picture frame, 440 x 540, centre"""
    with at(x,y,s,rot): k=pk.c; fi(rr(-240,-290,480,580,16),(206,140,46)); fi(rr(-226,-276,452,552,12),BUT); fi(rr(-190,-240,380,480,6),PLUM); k.save(); k.clipRect(R(-190,-240,380,480)); inside and inside(); k.restore()
def wash(T=0.):
    """Washington: a tall window with the dome"""
    flat((70,58,110)); [fi(rr(-900+i*180,-900,90,3000),(80,66,122)) for i in range(18)]; fi(rr(230,300,620,760,20),BUT); fi(rr(256,326,568,708,10),(140,200,236)); cloud(400+T*12%300,520,.7); fi(rr(330,880,420,154),CRE); fi(rr(430,800,220,90),CRE); [fi(rr(446+i*34,806,14,80),(206,196,206)) for i in range(6)]; fi(cv((440,800,1),(450,700),(540,640),(630,700),(640,800,1)),CRE); fi(rr(526,590,28,60),CRE); [fi(rr(350+i*40,910,16,120),(206,196,206)) for i in range(10)]; fi(rr(534,326,12,708),BUT); [fi(cv((q*300+540,280),(q*420+540,280),(q*440+540,700),(q*400+540,1100),(q*330+540,1100),(q*350+540,700)),RED) for q in(-1,1)]; fi(rr(80,262,920,40,16),BUT)
    fi(rr(-900,1420,3000,1000),(54,40,84))
