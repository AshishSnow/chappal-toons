"""1930s travel-poster cartoon, wide 1920x1080. cast: Doug, inspector, manager, officer, minister, reporter, guard, old Doug, and Sunshine the plane"""
import sys; sys.path.insert(0,'/home/claude/ink/corrigan'); import base; from base import *; import pk
W,H=1920,1080
INK=(28,32,58); CR=(252,240,212); BRICK=(214,78,52); TEAL=(30,118,126); TEA2=(70,160,160); MUS=(240,178,52); SKY=(158,212,214); SK2=(226,240,222); OLV=(126,142,66); OL2=(160,172,86); NAVY=(36,50,96); LEA=(134,78,46); LED=(96,54,36); SKIN=(248,196,152); SKD=(232,150,112); WHT=(255,251,240); GRY=(120,128,140); ROSE=(238,140,120); PLUM=(98,58,92); SEA=(28,98,118); SE2=(44,128,142); DUSK=(64,72,128); RUS=(196,92,44)
def grad(a,b,y0=0,y1=1080): pk.c.drawRect(R(-1200,-1200,4400,3600),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[skia.Color(*map(int,a)),skia.Color(*map(int,b))])))
def flat(q): pk.c.drawRect(R(-1200,-1200,4400,3600),P(q))
def burst(x,y,a,b,n=20,rot=0.): flat(a); [fi(pg((x,y),(x+3600*math.cos(u),y+3600*math.sin(u)),(x+3600*math.cos(u+math.pi/n),y+3600*math.sin(u+math.pi/n))),b) for u in[rot+i*2*math.pi/n for i in range(n)]]
def ground(y,q,amp=22,ph=0.): fi(cv((-1300,y,1),(-500,y-amp*math.sin(ph)),(400,y-amp),(1300,y+amp*.4),(2200,y-amp*.6),(3300,y,1),(3300,3000,1),(-1300,3000,1)),q)
def speed(T,q=CR,n=14,a=.6,w=8,L=420,v=5200,seed=3,ang=0):
    r=np.random.default_rng(seed); k=pk.c; k.save(); k.translate(960,540); k.rotate(ang)
    for i in range(n): y=r.uniform(-900,900); x=(r.uniform(0,3600)-T*v*r.uniform(.8,1.2))%3600-1800; fi(rr(x,y,L*r.uniform(.5,1.2),w*r.uniform(.5,1.1),5),q,a)
    k.restore()
def clouds(T,v=0.,n=7,seed=4,y0=40,y1=760,q=WHT,s=1.,a=.95):
    r=np.random.default_rng(seed)
    for i in range(n): x=(r.uniform(-400,2400)-T*v*r.uniform(.7,1.3))%2800-440; cloud(x,r.uniform(y0,y1),r.uniform(.8,1.8)*s,q,a)
# ------------------------------------------------------------ people
def _eyes(q,look,lid,ew,pup,y,gap,brow,bc,bw=13,skin=SKIN,lidb=0.):
    k=pk.c
    for s in(-1,1):
        cx=s*gap+q; fi(el(cx,y,ew,ew*1.14),WHT); k.save(); k.clipPath(el(cx,y,ew,ew*1.14),True); ci(cx+look[0]*ew*.45,y+look[1]*ew*.45,pup,INK); ci(cx+look[0]*ew*.45+pup*.35,y+look[1]*ew*.45-pup*.35,pup*.3,WHT); fi(rr(cx-60,y-ew*1.2-60,120,60+ew*2.4*max(0,min(1,lid))),mix(skin,SKD,.75)); lidb and fi(rr(cx-60,y+ew*1.2-ew*2.4*lidb,120,90),mix(skin,SKD,.6)); k.restore()
        k.drawLine(cx-s*ew*.8,y-ew*1.5-brow*9+(-brow*8 if brow>0 else -brow*9),cx+s*ew*.95,y-ew*1.5-brow*12+(6 if brow>=0 else -8),ST(bc,bw))
def mouthy(x,y,w,talk,grin,teeth='full',q=(110,26,40)):
    if talk>.05 or grin>.3:
        m=max(talk,.28*grin); fi(cv((x-w-14*grin,y-10*grin),(x,y-2),(x+w+14*grin,y-10*grin),(x+w*.66,y+16+40*m),(x,y+24+48*m),(x-w*.66,y+16+40*m)),q)
        if teeth=='gap': fi(rr(x-w*.62,y-4,w*.56,17,3),WHT); fi(rr(x+w*.08,y-4,w*.56,17,3),WHT)
        else: fi(rr(x-w*.72,y-4,w*1.44,14,4),WHT)
    else: pk.c.drawPath(cv((x-w*.7,y+4),(x,y+8+8*grin),(x+w*.7,y+4),close=False),ST(mix(SKD,INK,.55),7))
def guy(who,x,y,s=1.,rot=0.,sq=0.,look=(0,0),lid=.12,talk=0.,brow=0.,L=None,R_=None,hx=0.,hy=0.,step=None,legs=True,grin=0.,bl=34,br=-34,tilt=0.,fx=1,pup=None,lidb=0.,old=False,hatup=0.,props=None,arms=True,sit=False):
    """feet at x,y. about 900-1050 tall"""
    K=CAST[who]; k=pk.c; u=(CLK[0]+.37*(int(x)%7)+K['seed'])%2.7
    if u<.13 and lid<.8 and talk<.55: lid=max(lid,1-abs(u-.065)/.065*.3)
    lg,bh,bw=K['lg'],K['bh'],K['bw']; top=-(lg+bh); k.save(); k.translate(x,y); k.rotate(rot); k.scale(s*fx*(1+sq*.7),s*(1-sq)*(1+.006*math.sin(CLK[0]*4.6+x)))
    if legs:
        for q in(-1,1): a=step*q if step is not None else 0; fx_=q*bw*.5+a*90; noodle((q*bw*.46,-lg-20),(fx_,-26-abs(a)*22),-q*8,K.get('lw',54),K['pants']); fi(rr(fx_-32+q*16-8,-40-abs(a)*22,86,42,20),K.get('shoe',INK))
    K['body'](K,lg,bh,bw,top)
    with at(hx*8,top+6,1,tilt):
        hw,hh=K['hw'],K['hh']; o=hx*26; v=hy*16; fi(rr(-26,-30,52,60),mix(K['skin'],SKD,.5)); K.get('back') and K['back'](hw,hh); [ci(q*(hw+2)-hx*8,-hh*.95,K.get('ear',19),mix(K['skin'],SKD,.4)) for q in(-1,1)]
        fi(K['face'](hw,hh),K['skin']); K.get('over') and K['over'](hw,hh,o,v)
        _eyes(o,look,lid,K.get('ew',25),pup or K.get('pup',9),-hh*1.16+v,hw*.42,brow,K['brow'],skin=K['skin'],lidb=lidb)
        mouthy(o*.9,-hh*.46+v,hw*K.get('mw',.42),talk,grin,K.get('teeth','full')); K.get('mous') and K['mous'](hw,hh,o,v,talk); fi(el(o*1.3,-hh*.80+v,K.get('nr',20),K.get('nh',24)),mix(K['skin'],SKD,.8)); K.get('spec') and K['spec'](hw,hh,o,v)
        with at(0,-hatup,1,-hatup*.1): K['hair'](hw,hh,o)
    if arms:
        L=L or (-bw-60,-lg-20); R_=R_ or (bw+60,-lg-20)
        for h,q,bd in((L,-1,bl),(R_,1,br)): noodle((q*(bw-12),top+48),h,bd,K.get('aw',42),K['slv']); ci(h[0],h[1],29,K['skin'])
    props and props(); k.restore()
egg=lambda w,h:cv((-w*.82,-h*1.9),(0,-h*2.05),(w*.82,-h*1.9),(w,-h*1.1),(w*.72,-h*.25),(0,0),(-w*.72,-h*.25),(-w,-h*1.1))
squ=lambda w,h:cv((-w,-h*1.85),(0,-h*1.95),(w,-h*1.85),(w*1.02,-h*.8),(w*.86,-h*.1),(0,0),(-w*.86,-h*.1),(-w*1.02,-h*.8))
def b_doug(K,lg,bh,bw,top):
    fi(cv((-bw,top+10),(0,top-10),(bw,top+10),(bw+14,top+150),(bw-4,-lg+6),(-bw+4,-lg+6),(-bw-14,top+150)),LEA); fi(pg((-34,top-2),(34,top-2),(0,top+120)),CR); fi(rr(-bw+2,-lg-26,2*bw-4,34,10),LED); pk.c.drawLine(0,top+110,0,-lg-20,ST(MUS,6)); [fi(rr(q*48-24,top+150,48,52,6),LED) for q in(-1,1)]
    [fi(cv((q*14,top+4),(q*74,top-12),(q*84,top+34),(q*30,top+74)),CR if K.get('wool',1) else LED) for q in(-1,1)]
def h_doug(col):
    def f(w,h,o): fi(cv((-w-8,-h*1.35),(-w-4,-h*2.0),(-w*.5,-h*2.34),(w*.1,-h*2.22),(w*.55,-h*2.42),(w+8,-h*1.96),(w+6,-h*1.35),(w*.7,-h*1.72),(w*.2,-h*1.62),(-w*.3,-h*1.78),(-w*.72,-h*1.6)),col); fi(cv((w*.0,-h*2.2),(w*.1,-h*2.62),(w*.42,-h*2.66),(w*.3,-h*2.2)),col)
    return f
def b_suit(c1,tie,stripe=None,shirt=CR):
    def f(K,lg,bh,bw,top):
        b=cv((-bw*.86,top+8),(0,top-12),(bw*.86,top+8),(bw+8,top+bh*.55),(bw*.94,-lg+20),(-bw*.94,-lg+20),(-bw-8,top+bh*.55)); fi(b,c1)
        if stripe: k=pk.c; k.save(); k.clipPath(b,True); [k.drawLine(-bw*1.1+i*30,top-20,-bw*1.1+i*30,-lg+40,ST(stripe,3)) for i in range(int(bw*2.3/30))]; k.restore()
        fi(pg((-44,top-4),(44,top-4),(0,top+bh*.5)),shirt); fi(pg((-12,top+6),(12,top+6),(18,top+bh*.34),(0,top+bh*.43),(-18,top+bh*.34)),tie); [ci(0,top+bh*.62+i*44,8,mix(c1,INK,.5)) for i in range(2)]
    return f
def b_unif(c1,c2,belt=True):
    def f(K,lg,bh,bw,top):
        fi(cv((-bw*.9,top+8),(0,top-12),(bw*.9,top+8),(bw+12,top+bh*.55),(bw,-lg+20),(-bw,-lg+20),(-bw-12,top+bh*.55)),c1); [ci(q*34,top+70+i*64,10,c2) for q in(-1,1) for i in range(int((bh-120)/64))]; [fi(rr(q*(bw*.62)-34,top+4,68,18,6),c2) for q in(-1,1)]
        if belt: fi(rr(-bw-6,-lg-54,2*bw+12,36,6),mix(c1,INK,.55)); fi(rr(-26,-lg-60,52,48,6),c2)
        fi(pg((-36,top-6),(36,top-6),(0,top+54)),mix(c1,INK,.3))
    return f
def capf(c1,band,peak=INK,badge=MUS):
    def f(w,h,o): fi(cv((-w*1.25,-h*2.22),(-w*.6,-h*2.62),(w*.6,-h*2.62),(w*1.25,-h*2.22),(w*.95,-h*1.84),(-w*.95,-h*1.84)),c1); fi(rr(-w*.98,-h*2.02,w*1.96,h*.30,6),band); ci(o*.8,-h*1.95,13,badge); fi(cv((-w*.9+o,-h*1.76),(o,-h*1.84),(w*.9+o,-h*1.76),(w*.6+o*1.3,-h*1.58),(o*1.3,-h*1.52),(-w*.6+o*1.3,-h*1.58)),peak)
    return f
def bowler(w,h,o): fi(cv((-w*.86,-h*1.8),(-w*.82,-h*2.5),(0,-h*2.86),(w*.82,-h*2.5),(w*.86,-h*1.8)),INK); fi(rr(-w*.88,-h*2.04,w*1.76,h*.2),BRICK); fi(el(0,-h*1.80,w*1.45,15),INK)
def fedora(c1,band,card=False):
    def f(w,h,o): fi(cv((-w*.84,-h*1.8),(-w*.74,-h*2.55),(-w*.2,-h*2.72),(0,-h*2.58),(w*.2,-h*2.72),(w*.74,-h*2.55),(w*.84,-h*1.8)),c1); fi(rr(-w*.86,-h*2.06,w*1.72,h*.22),band); fi(el(0,-h*1.80,w*1.55,17),mix(c1,INK,.2)); card and (fi(rr(w*.2,-h*2.5,58,46,3),WHT),tx('PRESS',w*.2+29,-h*2.5+30,17,BRICK,'bowl'))
    return f
def mo(col,sz=1.):
    def f(w,h,o,v,t): y=-h*.58+v-6*t; fi(cv((o,y-10*sz),(o+34*sz,y-16*sz),(o+72*sz,y+18*sz),(o+34*sz,y+16*sz),(o,y+8*sz),(o-34*sz,y+16*sz),(o-72*sz,y+18*sz),(o-34*sz,y-16*sz)),col)
    return f
def spec(w,h,o,v): k=pk.c; [k.drawRRect(skia.RRect.MakeRectXY(R(o+q*w*.42-35,-h*1.16+v-30,70,60),10,10),ST(INK,8)) for q in(-1,1)]; k.drawLine(o-6,-h*1.16+v,o+6,-h*1.16+v,ST(INK,8))
def mono(w,h,o,v): k=pk.c; k.drawPath(el(o+w*.42,-h*1.16+v,36,38),ST(MUS,7)); k.drawPath(cv((o+w*.42+30,-h*1.0+v),(o+w*.8,-h*.4),(w*.6,0),close=False),ST(MUS,4))
def shades(w,h,o,v): [fi(rr(o+q*w*.42-36,-h*1.16+v-26,72,48,16),INK) for q in(-1,1)]; fi(rr(o-10,-h*1.16+v-20,20,10),INK); [fi(pg((o+q*w*.42-20,-h*1.16+v-18),(o+q*w*.42-4,-h*1.16+v-18),(o+q*w*.42-20,-h*1.16+v+10)),(120,140,170)) for q in(-1,1)]
def side(col): 
    def f(w,h,o,v): [fi(cv((q*w*1.02,-h*1.6),(q*w*.8,-h*1.5),(q*w*.84,-h*.5),(q*w*.98,-h*.7)),col) for q in(-1,1)]
    return f
CAST=dict(
 doug=dict(seed=0,lg=330,bh=300,bw=96,hw=76,hh=104,skin=SKIN,pants=(92,98,110),slv=LEA,body=b_doug,face=egg,hair=h_doug((72,42,34)),brow=(72,42,34),teeth='gap',mw=.5,ew=29,pup=11,ear=25,nr=17,nh=19),
 old=dict(seed=0,lg=300,bh=300,bw=100,hw=76,hh=104,skin=SKIN,pants=(92,98,110),slv=LEA,body=b_doug,face=egg,hair=h_doug((240,240,236)),brow=(236,236,232),teeth='gap',mw=.5,ew=27,pup=11,ear=28,nr=21,nh=24,over=lambda w,h,o,v:[pk.c.drawPath(cv((o+q*w*.72,-h*1.0),(o+q*w*.86,-h*.9),(o+q*w*.78,-h*.78),close=False),ST(mix(SKIN,SKD,.9),5)) for q in(-1,1)]),
 insp=dict(seed=1,lg=250,bh=470,bw=158,hw=92,hh=100,skin=(246,188,160),pants=(84,88,104),slv=(104,110,128),body=b_suit((104,110,128),BRICK,(132,138,154)),face=squ,hair=bowler,brow=GRY,mous=mo(GRY,1.15),spec=spec,ew=24,pup=8,nr=25,nh=27,aw=52),
 mgr=dict(seed=2,lg=210,bh=380,bw=172,hw=90,hh=92,skin=SKIN,pants=NAVY,slv=CR,body=lambda K,lg,bh,bw,top:(fi(cv((-bw*.8,top+8),(0,top-10),(bw*.8,top+8),(bw+16,top+bh*.6),(bw*.9,-lg+24),(-bw*.9,-lg+24),(-bw-16,top+bh*.6)),CR),fi(cv((-bw*.74,top+130,1),(bw*.74,top+130,1),(bw+14,top+bh*.66),(bw*.9,-lg+26),(-bw*.9,-lg+26),(-bw-14,top+bh*.66)),NAVY),[fi(rr(q*bw*.52-15,top+4,30,150,4),NAVY) for q in(-1,1)],[ci(q*bw*.52,top+146,11,MUS) for q in(-1,1)]),face=squ,hair=capf(NAVY,mix(NAVY,INK,.5)),brow=(90,54,40),ew=25,nr=28,nh=28,aw=50,over=lambda w,h,o,v:fi(cv((-w*.95,-h*.72),(0,-h*.86),(w*.95,-h*.72),(w*.8,-h*.12),(0,0),(-w*.8,-h*.12)),mix(SKIN,GRY,.35))),
 off=dict(seed=3,lg=290,bh=440,bw=146,hw=90,hh=102,skin=(252,200,170),pants=(70,96,62),slv=(88,120,76),body=b_unif((88,120,76),MUS),face=squ,hair=capf((88,120,76),(60,84,54)),brow=RUS,mous=mo(RUS,1.25),over=side(RUS),ew=25,nr=24,nh=26,aw=50),
 minr=dict(seed=4,lg=400,bh=440,bw=112,hw=74,hh=124,skin=SKIN,pants=(54,50,70),slv=(44,42,62),body=b_suit((44,42,62),PLUM),face=egg,hair=lambda w,h,o:[fi(el(q*w*.95,-h*1.25,15,34),(210,208,204)) for q in(-1,1)],brow=(190,188,186),mous=mo((190,188,186),.7),spec=mono,ew=24,pup=8,nr=19,nh=30),
 rep=dict(seed=5,lg=330,bh=360,bw=112,hw=74,hh=96,skin=SKIN,pants=(140,104,70),slv=(188,142,92),body=b_suit((188,142,92),TEAL),face=egg,hair=fedora((188,142,92),INK,True),brow=(80,52,40),ew=27,nr=20,nh=28),
 grd=dict(seed=6,lg=320,bh=460,bw=158,hw=88,hh=98,skin=(206,142,104),pants=(40,46,72),slv=(54,64,104),body=b_unif((54,64,104),(210,214,224)),face=squ,hair=capf((54,64,104),INK,INK,(210,214,224)),brow=(60,40,34),spec=shades,ew=24,nr=25,nh=26,aw=56),
 lind=dict(seed=7,lg=430,bh=360,bw=100,hw=70,hh=110,skin=SKIN,pants=(150,128,92),slv=(170,148,108),body=b_suit((170,148,108),NAVY),face=egg,hair=lambda w,h,o:(fi(cv((-w-10,-h*.8),(-w-6,-h*2.0),(0,-h*2.3),(w+6,-h*2.0),(w+10,-h*.8),(w*.8,-h*1.5),(0,-h*1.72),(-w*.8,-h*1.5)),LED),[ci(q*w*.45,-h*1.86,22,INK) or ci(q*w*.45,-h*1.86,15,SKY) for q in(-1,1)]),brow=(200,160,80),ew=24,nr=16,nh=22))
# ------------------------------------------------------------ Sunshine
def sunshine(x,y,s=1.,rot=0.,T=0.,prop=1.,look=(0,0),lid=.2,brow=0.,doug=None,fx=1,sq=0.,wheels=True,door=0.,puff=0.,smile=.3,patch=True,fall=None,name=True):
    """side view, nose to the right, 1150 long. y = ground"""
    k=pk.c; k.save(); k.translate(x,y); k.rotate(rot); k.scale(s*fx*(1+sq),s*(1-sq)); by=-200
    if puff: [ci(330-i*120-60*((T*3+i*.3)%1),by+110+8*math.sin(T*9+i),30+i*12,(112,112,120),.55-.12*i) for i in range(4)]
    if wheels: [(k.drawLine(a,by+80,b,-52,ST(mix(GRY,INK,.4),14)),ci(b,-46,46,INK),ci(b,-46,20,MUS)) for a,b in((150,250),(60,250))]; k.drawLine(-500,by+10,-520,-70,ST(INK,10)); ci(-522,-62,20,INK)
    fi(pg((-560,by-30),(-640,by-210),(-520,by-220),(-400,by-40)),RUS); fi(pg((-580,by-20),(-700,by-36),(-690,by-6),(-460,by+10)),mix(RUS,INK,.2))
    b=cv((-590,by-24),(-200,by-96),(60,by-150),(250,by-120),(400,by-70),(440,by+10),(390,by+80),(200,by+110),(-200,by+80)); fi(b,MUS); k.save(); k.clipPath(b,True); fi(pg((-620,by+30),(460,by+50),(460,by+160),(-620,by+160)),mix(MUS,RUS,.45)); k.restore()
    if patch: [(fi(pg(*q),c_),[k.drawLine(q[i][0],q[i][1],q[(i+1)%4][0],q[(i+1)%4][1],ST(INK,3,.7)) for i in range(4)]) for q,c_ in((((-500,by-18),(-430,by-26),(-424,by+26),(-494,by+32)),TEA2),(((-150,by+24),(-90,by+20),(-86,by+66),(-148,by+70)),ROSE))]
    name and tx('SUNSHINE',-226,by+4,42,INK,'bowl')
    # cabin window and door
    fi(rr(-40,by-128,150,112,14),SKY)
    if doug is not None: k.save(); k.clipPath(rr(-36,by-124,142,104,12),True); guy('doug',36,by+402,.66,**{**dict(legs=False,arms=False),**doug}); k.restore()
    k.drawRRect(skia.RRect.MakeRectXY(R(-40,by-128,150,112),14,14),ST(mix(MUS,INK,.45),9))
    if fall is None: k.save(); k.translate(118,by-10); k.rotate(door); fi(rr(-4,0,76,96,8),mix(MUS,RUS,.28)); ci(58,44,8,INK); k.restore(); line([(188,by+30),(206,by+44),(190,by+58),(208,by+70)],GRY,6)
    else: fi(rr(114,by-10,76,96,8),INK)
    fi(rr(-190,by-196,440,44,20),RUS); fi(rr(-190,by-196,440,16,8),mix(RUS,WHT,.25)); [k.drawLine(a,by-156,a-30,by+60,ST(RUS,10)) for a in(-90,190)]
    # nose, face
    fi(rr(372,by-74,70,150,26),mix(GRY,INK,.25)); [ci(408,by-50+i*34,13,mix(GRY,WHT,.3)) for i in range(4)]; ci(452,by+4,24,INK)
    for q in(0,1): 
        cx,cy=262+q*84,by-50; w=42; fi(el(cx,cy,w,w*1.1),WHT); k.save(); k.clipPath(el(cx,cy,w,w*1.1),True); ci(cx+look[0]*18,cy+look[1]*18,15,INK); ci(cx+look[0]*18+5,cy+look[1]*18-5,5,WHT); fi(rr(cx-60,cy-w*1.1-60,120,60+w*2.2*lid),mix(MUS,RUS,.3)); k.restore(); k.drawLine(cx-30,cy-62-brow*8+(brow*14 if q else -brow*14)*-1,cx+30,cy-62-brow*8+(brow*14 if q else -brow*14),ST(mix(RUS,INK,.4),12))
    k.drawPath(cv((258,by+50-abs(smile)*4),(306,by+50+26*smile),(354,by+50-abs(smile)*4),close=False),ST(INK,9))
    if prop: a=T*44*prop; [fi(el(462,by+4,9+13*abs(math.cos(a+i*1.1)),176),CR,.34) for i in range(3)]
    else: fi(el(462,by-80,15,96),LED); fi(el(462,by+88,15,96),LED)
    k.restore()
def sea(y,T,a=SEA,b=SE2,sp=1.):
    ground(y,a,8); r=np.random.default_rng(5)
    for i in range(34): yy=y+20+(i/34)**1.5*600; x=(r.uniform(0,2600)-T*300*sp*(.4+i/34))%2600-340; fi(rr(x,yy,90+i*6,6+i*.3,4),b)
def tree(x,y,s=1.,q=OLV):
    with at(x,y,s): fi(rr(-12,-120,24,122),LED); [ci(a,b,c_,q if i%2 else mix(q,INK,.18)) for i,(a,b,c_) in enumerate(((0,-210,90),(-60,-160,66),(60,-160,66),(0,-140,70)))]
def hangar(x,y,s=1.,q=BRICK,t='RYAN'):
    with at(x,y,s): fi(cv((-420,0,1),(-420,-300,1),(-220,-440),(0,-480),(220,-440),(420,-300,1),(420,0,1)),q); fi(rr(-300,-270,600,272,10),mix(q,INK,.6)); [fi(rr(-300+i*75,-270,8,272),mix(q,INK,.45)) for i in range(8)]; t and (fi(rr(-170,-390,340,84,8),CR),tx(t,0,-328,58,INK,'bowl'))
def runway(T,fog=0.,c1=SKY,c2=SK2,g=OL2):
    grad(c1,c2,0,760); clouds(T,20,5,3,60,300); ground(720,OLV,16); [tree(x,742,.5,OLV) for x in(-200,140,1500,1790,2100)]; ground(790,g,6); fi(pg((-900,860),(2900,860),(3400,1400),(-1500,1400)),(150,146,140)); [fi(rr(-700+i*330,950,170,16,4),CR) for i in range(12)]
def fogs(T,a=.5,n=7,seed=8,y0=380,y1=900): r=np.random.default_rng(seed); [fi(el((r.uniform(-400,2400)+T*40*r.uniform(-1,1)),r.uniform(y0,y1),r.uniform(360,640),r.uniform(50,110)),WHT,a) for i in range(n)]
