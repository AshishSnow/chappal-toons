"""1920s college-pennant cartoon. cast: Roy, Benny, Georgia Tech players, two coaches, the announcer, Jim, old Roy, a big crowd. RIGHT = the right way, LEFT = the wrong way"""
import sys; sys.path.insert(0,'/home/claude/ink/riegels'); import base; from base import *; import pk
NAVY=(30,58,148); NAV2=(20,38,102); GOLD=(255,190,40); OLDG=(206,160,84); OG2=(168,122,60); TURF=(92,176,92); TUR2=(112,194,104); RED=(232,70,58); PNK=(255,206,184); SKYT=(122,200,232); VIO=(122,104,176); CRE=(255,246,226); LEA=(150,88,48); LED=(104,58,34); SKIN=(252,200,158); SKD=(232,140,104); BRN=(128,80,54); BRND=(92,54,38); GRY=(150,156,172); MINT=(190,232,206)
base.CR=CRE; CR=CRE
def ball(x,y,s=1.,rot=0.,face=False):
    with at(x,y,s,rot): fi(cv((-78,0,1),(-34,-38),(34,-38),(78,0,1),(34,38),(-34,38)),LEA); fi(cv((-78,0,1),(-34,30),(34,30),(78,0,1),(34,38),(-34,38)),LED); [fi(rr(q*46-6,-34,12,68,4),CRE) for q in(-1,1)]; fi(rr(-30,-10,60,6,3),CRE); [fi(rr(-24+i*15,-18,5,22,2),CRE) for i in range(4)]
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
def b_ply(c,st,pn,num,nc,sw=0):
    def f(K,W,fl):
        k=pk.c; b=cv((-W,-410),(-W*.5,-440),(W*.5,-440),(W,-410),(W*.96,-300),(W*.66,-180),(-W*.66,-180),(-W*.96,-300)); fi(b,c); k.save(); k.clipPath(b,True); [fi(rr(-200,-250+i*30,400,14),st) for i in range(2)]; k.restore(); fi(rr(-W*.68,-204,W*1.36,36,8),pn); fi(rr(-W*.68,-206,W*1.36,13,4),INK)
        num and (k.save(),k.scale(fl,1),tx(num,0,-292,104,nc,'bowl'),k.restore())
    return f
def b_coat(c,v_,tie,belly=1.):
    def f(K,W,fl):
        fi(cv((-W*.8,-414),(0,-440),(W*.8,-414),(W*1.06*belly,-280),(W*1.0*belly,-150),(-W*1.0*belly,-150),(-W*1.06*belly,-280)),c); fi(pg((-46,-432),(46,-432),(0,-250)),v_); tie=='bow' and ([fi(pg((0,-414),(q*44,-438),(q*44,-392)),RED) for q in(-1,1)],ci(0,-414,10,mix(RED,INK,.3))) ; tie not in('bow',None) and fi(pg((-12,-426),(12,-426),(20,-300),(0,-270),(-20,-300)),tie); [fi(pg((q*46,-434),(q*70,-400),(q*8,-240),(0,-250)),mix(c,INK,.25)) for q in(-1,1)]; [ci(0,-226+i*40,8,INK) for i in range(2)]
    return f
CAST=dict(
 roy=dict(w=88,j=.92,skin=SKIN,body=b_ply(NAVY,GOLD,GOLD,'11',GOLD),slv=NAVY,cuff=GOLD,pants=GOLD,sock=NAVY,top=helmet(LEA,LED),W=122,ear=0,ew=36,pup=13,nose=(25,22),mw=48,brow=(120,62,30),fr=1),
 ben=dict(w=70,j=.66,h=244,skin=(255,214,178),body=b_ply(NAVY,GOLD,GOLD,'28',GOLD),slv=NAVY,cuff=GOLD,pants=GOLD,sock=NAVY,top=helmet((120,70,44),(82,46,32)),W=96,ew=35,pup=10,nose=(17,38),mw=36,brow=INK),
 tch=dict(w=92,j=1.02,skin=(240,180,140),body=b_ply(CRE,OLDG,OLDG,'',INK),slv=CRE,cuff=OLDG,pants=OLDG,sock=INK,top=helmet((66,54,62),(40,32,44)),W=126,ew=29,pup=10,nose=(30,26),mw=44,brow=INK),
 tc2=dict(w=72,j=.7,h=250,skin=(252,196,158),body=b_ply(CRE,OLDG,OLDG,'',INK),slv=CRE,cuff=OLDG,pants=OLDG,sock=INK,top=helmet((66,54,62),(40,32,44)),W=98,ew=31,pup=10,nose=(20,30),mw=36,brow=(150,80,40)),
 ale=dict(w=104,j=1.05,skin=(248,184,150),body=b_coat((96,72,66),CRE,OLDG,1.25),slv=(96,72,66),pants=(66,50,54),sock=(66,50,54),top=fedora((150,116,84),INK),W=120,ew=27,pup=11,nose=(36,30),mw=44,brow=(110,100,104),jowl=1),
 pri=dict(w=72,j=.74,skin=SKIN,body=b_coat(NAV2,CRE,GOLD,.95),slv=NAV2,pants=GRY,sock=GRY,top=cap_((176,184,200),(120,128,150)),W=98,ew=27,pup=10,nose=(24,30),mw=34,brow=(110,80,60),mo=(130,92,62)),
 mcn=dict(w=78,j=.8,skin=(255,208,170),body=b_coat((210,74,66),CRE,'bow',1.0),slv=(210,74,66),pants=INK,sock=INK,top=hair((74,44,44),'slick'),W=104,ew=34,pup=8,nose=(22,26),mw=40,brow=(74,44,44),over=phones),
 jim=dict(w=84,j=.84,skin=(138,88,60),body=b_ply((104,66,170),WHT,WHT,'70',WHT),slv=(104,66,170),cuff=WHT,pants=WHT,sock=(104,66,170),top=helmet((104,66,170),(80,48,140)),W=126,ew=33,pup=12,nose=(26,22),mw=46,brow=INK,mask=1),
 old=dict(w=86,j=.92,skin=(250,204,170),body=b_coat((74,132,120),CRE,NAVY,1.08),slv=(74,132,120),pants=(120,104,96),sock=(120,104,96),top=hair((196,196,206),'old'),W=112,ew=31,pup=12,nose=(28,26),mw=46,brow=(176,176,190),spec=1,ear=22),
)
CAST['cb1']={**CAST['tch'],'skin':(246,190,150),'body':b_ply(NAVY,GOLD,GOLD,'7',GOLD),'slv':NAVY,'cuff':GOLD,'pants':GOLD,'sock':NAVY,'top':helmet((134,82,48),(92,54,34)),'brow':(60,40,36)}
CAST['cb2']={**CAST['tc2'],'w':80,'nose':(34,24),'body':b_ply(NAVY,GOLD,GOLD,'34',GOLD),'slv':NAVY,'cuff':GOLD,'pants':GOLD,'sock':NAVY,'top':helmet((116,66,42),(80,44,30)),'brow':(210,150,60)}
ROYH={**CAST['roy'],'top':hair((214,128,58),'mess'),'ear':24}; CAST['royh']=ROYH; CAST['tie']={**ROYH,'body':b_coat((70,80,120),CRE,None),'slv':(70,80,120),'cuff':None,'pants':(70,80,120),'sock':INK}
def guy(who,x,y,s=1.,rot=0.,sq=0.,look=(0,0),lid=.06,talk=0.,brow=0.,hx=0.,hy=0.,L=None,R_=None,run=None,d=-1,step=0.,legs=True,grin=0.,sad=0.,tilt=0.,bl=30,br=-30,arms=True,hold=None,wet=0.,props=None,pup=None,ew=None,fl=1,top=True,sit=False,hb=0.,mud=0,flap=0.):
    """feet at x,y; about 700 tall. d=-1 runs left"""
    K=CAST[who]; k=pk.c; u=(CLK[0]+.41*(len(who)*7+int(s*10)))%2.7
    if u<.12 and lid<.7 and talk<.5 and run is None: lid=max(lid,1-abs(u-.06)/.06*.3)
    W=K['W']; k.save(); k.translate(x,y); SHD[0] and run is None and fi(el(0,2,120*s,16*s),INK,.18); k.rotate(rot); k.scale(s*(1+sq*.75)*fl,s*(1-sq)*(1+.006*math.sin(CLK[0]*5+x)))
    def leg(hp,ft,b,tint=0):
        m=mix(K['pants'],INK,.18*tint); c2=mix(K['sock'],INK,.18*tint); kx,ky=(hp[0]+ft[0])/2-b*.9,(hp[1]+ft[1])/2; noodle(hp,ft,b,48,c2); noodle(hp,(kx*.9+hp[0]*.1,ky),b*.4,62,m); fi(rr(ft[0]-34+18*(d if run is not None else (1 if ft[0]>0 else -1)),ft[1]-16,74,36,16),INK)
    def legz():
        if run is not None:
            for q in(1,0): a=run*2*math.pi+q*math.pi; fx=d*105*math.cos(a); fy=-20-max(0,math.sin(a))*120; leg((q*20-10,-190),(fx,fy),d*(34+30*max(0,math.sin(a))),q)
        elif sit: [leg((q*44,-190),(q*92,-20),-q*40,0) for q in(-1,1)]
        else: [leg((q*44,-190),(q*64+step*q*70,-20-abs(step)*14*(q>0)),0,0) for q in(-1,1)]
    legs and legz(); rb=abs(math.sin((run or 0)*2*math.pi))*-16; k.translate(0,rb)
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
        top and K['top'](w,o,v); eyes(o,v,look,lid,ew or K['ew'],pup or K['pup'],w*.44,brow,K['skin'],K['brow'],wet); mouth_(o*.95,v,K['mw'],talk,grin,sad)
        n=K['nose']; K.get('mo') and fi(cv((o,-72+v),(o+58,-62+v),(o+66,-40+v),(o,-52+v),(o-66,-40+v),(o-58,-62+v)),K['mo']); fi(el(o*1.35,-92+v,*n),mix(K['skin'],SKD,.75) if who!='jim' else BRND); fi(el(o*1.35-n[0]*.3,-92+v-n[1]*.4,n[0]*.3,n[1]*.22),WHT,.5)
        K.get('over') and K['over'](w,o,v); K.get('spec') and specs(w,o,v)
        if K.get('mask'): [k.drawPath(cv((-w-12,-96+i*40),(o*1.3,-74+i*42),(w+12,-96+i*40),close=False),ST(GRY,9)) for i in(0,)]
        if mud: [fi(el(a*w,b,c_*26,c_*18),(110,82,52)) for a,b,c_ in((-.80,-88,.8),(.70,-226,1.2),(.74,-44,.7),(-.35,-240,.9))]
        if wet: [fi(el(o+q*(w*.44+10),-96+v+((CLK[0]*170+q*30)%110),9,15),(120,200,250)) for q in(-1,1)]
    hold and hold()
    if arms: (arm(L,-1,bl) if not(run is not None and d>0) else None,arm(R_,1,br) if not(run is not None and d<0) else None)
    props and props(); k.restore()
# ------------------------------------------------------------ places
HATS=[RED,NAVY,GOLD,CRE,(90,66,80),(70,150,140),OLDG]
def crowd(T,y0=300,y1=980,up=0.,dx=0.,seed=2,z=1.,a=(66,44,84),shock=0):
    fi(rr(-900,y0-60,3000,y1-y0+80),a); r=np.random.default_rng(seed); rows=max(1,int((y1-y0)/(84*z)))
    for j in range(rows):
        y=y0+(j+1)*84*z
        for i in range(-3,int(1500/(92*z))+3):
            v=r.random(4); x=((i*92+(j%2)*46)*z+dx)%(1600)-260; h=abs(math.sin(T*(9+3*v[0])+v[1]*6))*26*up; s=z*(.9+.2*v[2]); q=mix(HATS[int(v[3]*7)],a,.18+.10*(rows-j)/rows); sk=mix((SKIN,(226,170,130),(150,98,70))[int(v[1]*3)],a,.15)
            fi(rr(x-36*s,y-30*s-h,72*s,80*s,26*s),q); ci(x,y-52*s-h,30*s,sk); fi(rr(x-30*s,y-86*s-h,60*s,24*s,10*s),mix(HATS[int(v[2]*7)],a,.2)); fi(rr(x-42*s,y-68*s-h,84*s,9*s,4*s),mix(HATS[int(v[2]*7)],a,.35))
            up>.3 and [ci(x+e*11*s,y-50*s-h,4.5*s,INK) for e in(-1,1)]; up>.3 and fi(el(x,y-36*s-h,8*s,11*s),(112,24,44))
def field(T,dx=0.,y=980,lines_=True,c1=TURF,c2=TUR2,num=True):
    """side view; dx scrolls. yard lines lean a little"""
    fi(rr(-900,y,3000,2000),c1)
    for i in range(-3,12):
        x=(i*300+dx)%2700-700; n=int((i*300+dx)//2700)
        if i%2==0: fi(pg((x,y),(x+300,y),(x+300-180,2300),(x-180,2300)),c2)
        lines_ and fi(pg((x-5,y),(x+5,y),(x-172,2300),(x-194,2300)),CRE)
    fi(rr(-900,y,3000,14),CRE)
def stad(T,dx=0.,up=.3,y=980,shock=0,sky=True):
    sky and grad(SKYT,PNK,0,420); mounts(330,VIO,4,230,dx*.05%300); crowd(T,330,y-40,up,dx*.45,2); fi(rr(-900,y-56,3000,58),NAVY); [fi(rr((i*360+dx*.8)%2520-700,y-50,190,44,6),(GOLD,RED,CRE)[i%3]) for i in range(7)]; field(T,dx,y)
def post(x,y,s=1.,q=CRE):
    with at(x,y,s): fi(rr(-190,-620,20,620,8),q); fi(rr(170,-620,20,620,8),q); fi(rr(-190,-330,380,20,8),q)
def sign(x,y,s,t,right=True,rot=0.,q=GOLD,c=INK):
    with at(x,y,s,rot): fi(rr(-14,-40,28,360,6),LED); fi(pg((-260,-190),(200,-190),(310,-95),(200,0),(-260,0)) if right else pg((260,-190),(-200,-190),(-310,-95),(-200,0),(260,0)),q); tx(t,-10 if right else 10,-58,112,c,'bowl',mw=400)
def star(x,y,r,q=GOLD,rot=0.): fi(pg(*[(x+(r if i%2==0 else r*.45)*math.cos(rot+i*math.pi/5-1.57),y+(r if i%2==0 else r*.45)*math.sin(rot+i*math.pi/5-1.57)) for i in range(10)]),q)
def board(x,y,s,a,b,hi=None):
    """scoreboard"""
    with at(x,y,s):
        fi(rr(-400,-250,800,500,26),NAV2); fi(rr(-376,-226,752,452,18),(34,92,74)); 
        for q,t,n in((-1,'TECH',a),(1,'CAL',b)): tx(t,q*188,-120,100,CRE,'bowl'); fi(rr(q*188-120,-80,240,270,16),NAV2); tx(str(n),q*188,140,270,GOLD if hi==q else CRE,'bowl')
def door(x,y,s,o=0.,t=('TOUCHDOWN','CLUB'),q=RED,inside=None):
    """club door, hinge on the left. o 0..1 open"""
    with at(x,y,s):
        fi(rr(-300,-980,600,980,10),LED); fi(rr(-262,-944,524,944,6),(255,214,120)); inside and inside()
        with at(-262,0): 
            k=pk.c; k.save(); k.scale(max(.10,1-.9*o),1); fi(rr(0,-944,524,944,6),q); [fi(rr(40+i*232,-430,210,380,10),mix(q,INK,.2)) for i in(0,1)]; fi(rr(50,-880,424,250,14),CRE); t[0] and tx(t[0],262,-786,86,INK,'bowl',mw=390); t[1] and tx(t[1],262,-672,96,q,'bowl'); ci(474,-470,20,GOLD); k.restore()
