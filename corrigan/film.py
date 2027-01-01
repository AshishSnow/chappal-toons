"""Wrong Way Corrigan, full video 1920x1080. every shot = f(local time t, length d, film time T)"""
import sys,json,re; sys.path.insert(0,'/home/claude/ink/poster'); import pk as _p; sys.path.insert(0,'/home/claude/ink/corrigan'); from kit import *; import kit
V='/home/claude/ink/corrigan/'; K={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; WD_=json.load(open(V+'words.json')); WHO=dict((l[0],l[1]) for l in __import__('script').L)
import soundfile as sf
_v,_sr=sf.read(V+'vo.wav'); _e=np.convolve(np.abs(_v),np.ones(1400)/1400,'same'); _e/=np.percentile(_e[_e>.01],92); END=K['p5'][1]+2.6
def at_(k,w=None,o=0.,n=0):
    if w is None: return K[k][0]+o
    q=[z[1] for z in WD_ if z[3]==k and re.sub(r'\W','',z[0].lower()).startswith(w)]
    if len(q)<=n: print('MISSING',k,w,n,file=sys.stderr); return K[k][0]+.5*(K[k][1]-K[k][0])+o
    return q[n]+o
def e_(k,o=0.): return K[k][1]+o
def M(who,T):
    for k,(a,b,x) in K.items():
        if WHO[k]==who and a-.02<=T<=b: return float(min(1,max(0,_e[min(len(_e)-1,int(T*_sr))]-.12)*1.15))
    return 0.
SH=[]
def shot(t0):
    def d(f): SH.append((t0,f)); return f
    return d
class cam:
    def __init__(s,x=960,y=540,z=1.,r=0.,sh=0.,T=0.): s.a=(x,y,z,r,sh,T)
    def __enter__(s): x,y,z,r,sh,T=s.a; k=pk.c; k.save(); k.translate(960+sh*math.sin(T*71),540+sh*math.cos(T*57)); k.rotate(r+sh*.04*math.sin(T*43)); k.scale(z,z); k.translate(-x,-y)
    def __exit__(s,*a): pk.c.restore()
bump=lambda t,a=10.,d=8.:a*math.exp(-d*max(0,t))*(t>0)
def big(s,x,y,z,t,col=MUS,edge=INK,rot=-3,w=1500):
    if t<=0: return
    z=min(z,fit(s,w,'bowl')); m=tw(s,z,'bowl'); k=pk.c
    with at(x,y+z*.35,over(t),rot): f=F('bowl',z); k.drawString(s,-m/2+7,9,f,ST(edge,z*.17)); k.drawString(s,-m/2,0,f,ST(edge,z*.17)); k.drawString(s,-m/2,0,f,P(col))
def tag(s,t,x=420,y=150,z=70,q=CR,c_=INK):
    if t>0:
        with at(x,y,over(t),-2): m=tw(s,z,'bowl'); fi(rr(-m/2-30+6,-z*.95+7,m+60,z*1.42,10),INK,.35); fi(rr(-m/2-30,-z*.95,m+60,z*1.42,10),q); tx(s,0,0,z,c_,'bowl')
def cu(who,T,bg,y=1480,s=1.55,x=960,voice=None,push=.06,t=0,d=1,**k):
    C_=CAST[who]; y=440+s*(C_['lg']+C_['bh']+C_['hh']*(.95 if who in('doug','old','minr') else 1.25)); bg()
    with cam(960,540,1+push*t/max(d,.1)): guy(who,x,y,s,**{**dict(talk=M(voice,T) if voice else 0),**k})
def dbg(a=TEAL,b=TEA2,T=0): return lambda:burst(960,620,a,b,20,T*.12)
def plain(q,q2=None): return lambda:(flat(q),ground(900,q2 or mix(q,INK,.16),0))
def sheep(x,y,s=1.,T=0,look=(0,0),run=0):
    with at(x,y-abs(math.sin(T*13))*26*run,s):
        [fi(rr(a,-44,16,46,6),INK) for a in(-50,-22,20,46)]; [ci(a,b,c_,WHT) for a,b,c_ in((-54,-84,40),(-10,-98,50),(44,-88,42),(0,-64,50))]; fi(el(84,-100,32,26),INK); [(ci(76+i*18,-106,8,WHT),ci(76+i*18+look[0]*3,-106+look[1]*3,3.6,INK)) for i in(0,1)]; fi(el(66,-120,14,8),INK)
def irish(T,x=0):
    grad((170,212,206),(232,240,214),0,700); clouds(T,16,5,11,60,260); ground(640,(118,160,92),40,.6); ground(720,(92,142,76),26,2.); [line([(-900+i*420+x*.4,712),(-640+i*420+x*.4,700)],(206,200,180),16) for i in range(9)]; ground(800,(122,176,84),14)
    with at(1560+x*.3,690,.55): fi(rr(-150,-150,300,150),WHT); fi(pg((-180,-146),(180,-146),(120,-250),(-120,-250)),(196,160,90)); fi(rr(-26,-100,52,100),BRICK); [fi(rr(a,-104,44,40),TEAL) for a in(-116,72)]
def office(T,dc=True):
    flat((206,196,160) if dc else (74,104,92)); [fi(rr(-900+i*240,-400,6,1250),(192,180,144) if dc else (66,94,82)) for i in range(16)]; fi(rr(-900,830,3800,900),(122,82,58) if dc else (96,58,48)); fi(rr(-900,800,3800,34),(150,104,72))
    fi(rr(1240,110,430,420,8),WHT); k=pk.c; k.save(); k.clipPath(rr(1262,132,386,376),True); grad(SKY,SK2,100,520); clouds(T,20,4,5,150,420,WHT,.4); k.restore(); fi(rr(1448,132,14,376),WHT); fi(rr(1262,310,386,14),WHT)
def desk(x=960,y=1000,w=900,q=(138,84,54)): fi(rr(x-w/2,y-190,w,36,8),mix(q,WHT,.14)); fi(rr(x-w/2+30,y-156,w-60,420),q)
def stamp(t,x=960,y=520,s=1.,txt='NO',q=BRICK):
    if t>0: 
        z=1+1.6*(1-eo(t/.10)) if t<.1 else 1
        with at(x,y,s*z,-9): pk.c.drawRRect(skia.RRect.MakeRectXY(R(-330,-190,660,350),26,26),ST(q,26)); tx(txt,0,104,300,q,'bowl',mw=560)
US=[(330,330),(520,300),(900,300),(1080,330),(1180,370),(1290,330),(1440,290),(1500,330),(1430,400),(1410,470),(1380,560),(1300,640),(1310,730),(1280,770),(1230,690),(1120,690),(1020,720),(960,800),(900,740),(820,690),(700,700),(560,690),(440,640),(360,540),(330,430)]
def atlas(T,zx=0): # US left, Ireland right
    flat((140,196,196)); [fi(rr(-400+i*190+10*math.sin(T*2+i),60+(i*137%900),90,7,4),(166,214,210)) for i in range(16)]
def usmap(x=0,y=0,s=1.): 
    with at(x,y,s): fi(cv(*[(a+10,b+14) for a,b in US]),INK,.25); fi(cv(*US),CR); [pk.c.drawLine(a,b,c_,d_,ST((226,208,170),5)) for a,b,c_,d_ in((560,300,560,690),(760,300,760,690),(960,310,960,780),(1160,380,1150,690),(340,480,1400,480))]
def dash(p0,p1,bend,u,col=BRICK,w=14,n=26):
    (x0,y0),(x1,y1)=p0,p1; mx,my=(x0+x1)/2,(y0+y1)/2-bend; q=lambda t:((1-t)**2*x0+2*t*(1-t)*mx+t*t*x1,(1-t)**2*y0+2*t*(1-t)*my+t*t*y1)
    for i in range(n):
        a,b=i/n,(i+.55)/n
        if a<u: pk.c.drawLine(*q(a),*q(min(b,u)),ST(col,w))
    return q(u)
def eire(x,y,s=1.,q=(92,160,84)):
    with at(x,y,s): p=cv((-60,-120),(10,-150),(70,-110),(60,-20),(70,60),(10,130),(-70,140),(-110,90),(-70,20),(-120,-20),(-90,-70)); fi(p,q)
def pin(x,y,t,q=BRICK,s=1.): 
    if t>0:
        with at(x,y-500*max(0,1-eo(t/.18)),s): fi(cv((0,0,1),(-34,-62),(0,-112),(34,-62)),q); ci(0,-70,14,WHT)
SC=dict(q=0)
# ================================================================= COLD OPEN
@shot(0)
def a1(t,d,T):
    """a wreck of a plane bounces into a field of sheep"""
    u=eo(t/1.7); x=-600+1500*u; h=abs(math.sin(t*7))*150*math.exp(-2.4*t); z=at_('a1','asks',-.1)
    with cam(960,560,1.04+.05*t/d,0,bump(t-.02,16,2.2),T):
        irish(T); [sheep(1180+i*210+520*max(0,t-.25-i*.05),880+(i%2)*60,1.,T,(-1,0),t>.25) for i in range(3)]; dust(x-300,930,(t%.45)/.45,1.1)
        sunshine(x,920-h,.95,-5*math.cos(t*7)*math.exp(-2*t),T,1 if t<1.9 else 0,(1,.2),0 if t<1.4 else .3,1 if t<1.4 else 0,doug=dict(lid=.1,look=(1,0),grin=1),puff=1 if t<2 else .0,smile=-.6 if t<1.4 else .3,fall=None if t<2.05 else 1)
        if t>2.05: f=min(1,(t-2.05)/.2); 
        if t>2.05:
            with at(x+112,920-180+ (150 if f>=1 else 150*f*f),.95,70*f): fi(rr(0,0,76,96,8),mix(MUS,RUS,.28))
@shot(at_('a2',None,-.08))
def a2(t,d,T):
    irish(T,-200); g=at_('a2','where',-.1)-T+t
    with cam(960,540,1.05): 
        with at(330,980,1): sunshine(0,0,.8,0,T,0,(1,0),.35,0,fall=1)
        guy('doug',860,1120,1.18,look=(.9,0),hx=.6,talk=M('c',T),grin=.6,brow=.5,L=(-250,-560),R_=(190,-330),sq=.12*wob(t,3,7)); guy('off',1500,1160,1.02,look=(-.9,0),hx=-.6,lid=.1,brow=.9 if t<g else .2,L=(-190,-280),R_=(190,-280))
@shot(at_('a3',None,-.10))
def a3(t,d,T): cu('off',T,dbg((72,120,84),(92,142,98),T),1610,1.62,voice='o',t=t,d=d,look=(-.5,0),hx=-.4,lid=.25,brow=.2)
@shot(at_('a4',None,-.10))
def a4(t,d,T): cu('doug',T,dbg(MUS,(248,200,96),T),1500,1.72,voice='c',t=t,d=d,look=(0,0) if t<.5 else (.9,-.2),lid=.2,brow=.3,grin=.2+.5*(t>.4))
@shot(at_('a5',None,-.10))
def a5(t,d,T):
    atlas(T); 
    with cam(960+60*t,540,1.02): usmap(-60,60,.8); eire(1690,330,.75); pin(1130,330,t,TEAL); q=dash((1130,330),(270,420),190,eo((t-.35)/.7),BRICK); tx('CALIFORNIA',400,290,58,INK,'bowl') if t>.8 else 0; tx('NEW YORK',1120,206,54,INK,'bowl')
    big('THE PLAN',960,790,130,t,CR)
@shot(at_('a6',None,-.06))
def a6(t,d,T):
    atlas(T); u=io(t/1.15)
    with cam(960+120*u,540,1.02): usmap(-200,40,.86); eire(1640,330,.8); pin(1060,330,9,TEAL); q=dash((1060,330),(1620,330),200,u,BRICK); pin(1630,330,t-1.1); tx('IRELAND',1640,560,62,INK,'bowl') if t>1.15 else 0
    with at(q[0],q[1]+40,.24,-14+30*u): sunshine(0,0,1,0,T,1,wheels=False)
    big('THE FLIGHT',960,790,130,t,MUS)
@shot(at_('a6','and',-.06))
def a6b(t,d,T): cu('doug',T,plain((188,214,196)),1400,1.45,t=t,d=d,look=(0,-.3) if t<.6 else (.8,0),lid=.25,brow=1,grin=.4,L=(-300,-640),R_=(300,-640),bl=70,br=-70,sq=.1*wob(t,3,7),hy=-.2)
@shot(at_('a7',None,-.06))
def a7(t,d,T):
    b=at_('a7','or',-.06)-T+t; k=pk.c; k.save(); k.clipRect(R(0,0,960,1080)); burst(480,640,BRICK,(228,106,78),18,T*.2); guy('doug',480,1380,1.35,look=(-.7,-.4) if int(t*3)%2 else (.7,.3),lid=0,brow=1,talk=.1,L=(-120,-620),R_=(190,-500),tilt=-8); k.restore(); big('WORST PILOT?',480,150,120,t,CR,w=820)
    if t>b: k.save(); k.clipRect(R(960,0,960,1080)); burst(1440,640,TEAL,TEA2,18,-T*.2); guy('doug',1440,1380,1.35,look=(-.8,0),lid=.5,brow=-.4,grin=1,L=(-190,-330),R_=(190,-330),tilt=6); k.restore(); big('BEST LIAR?',1440,150,120,t-b,MUS,w=820)
    else: fi(rr(960,0,960,1080),INK)
    fi(rr(950,0,20,1080),CR)
@shot(e_('a7',-.02))
def title(t,d,T):
    burst(960,600,MUS,(248,200,96),24,T*.3); 
    with cam(960,540,1,0,bump(t,14),T): sunshine(-500+2300*t/d,900,.8,-4,T,1,(1,0),0,1,doug=dict(grin=1,look=(1,0)),wheels=False); big('WRONG WAY',900,300,250,t+.06,BRICK,CR); big('CORRIGAN',1040,540,250,t+.02,INK,CR)
# ================================================================= DREAM
@shot(at_('b1',None,-.10))
def b1(t,d,T):
    runway(T,c1=(250,214,150),c2=(252,238,206)); w=math.sin(t*16)
    with cam(900+40*t,560,1.06): hangar(960,800,1.25); guy('doug',1180,1020,.92,look=(-.8,.2),hx=-.6,grin=.6,L=(-250,-420+40*w),R_=(150,-420),bl=-30,step=0); 
    with at(900,720+6*w,1,20*w): fi(rr(-70,-12,150,24,8),GRY); ci(84,0,32,GRY); ci(96,0,15,CR)
    with at(620,1000,1): [fi(rr(-190+i*30,-250,24,250,4),mix(GRY,WHT,.2*(i%2))) for i in range(12)]; fi(rr(-210,-270,420,30,10),INK); ci(0,-330,86,GRY); [ci(math.cos(a)*120,-330+math.sin(a)*120,34,mix(GRY,INK,.3)) for a in[i*1.257-.9 for i in range(5)]]
    tag('SAN DIEGO',t-.1); tag('DOUG',at_('b1','corrigan',-.1)*-1+T,1560,330,90,MUS)
def spirit(x,y,s,T,rot=0.,prop=1):
    with at(x,y,s,rot): fi(cv((-420,-20),(-100,-70),(260,-84),(360,-30),(340,40),(100,64),(-300,30)),(206,212,216)); fi(rr(-120,-130,420,34,16),(176,184,192)); fi(pg((-400,-20),(-470,-150),(-380,-150),(-300,-30)),(176,184,192)); [fi(rr(-60+i*46,-46,28,30,5),INK) for i in range(2)]; fi(rr(-170,-10,300,8),INK); [(pk.c.drawLine(a,40,b,130,ST(GRY,12)),ci(b,134,36,INK)) for a,b in((120,160),)]; [fi(el(372,0,8+12*abs(math.cos(T*44+i*1.1)),150),WHT,.4) for i in range(3)]
@shot(at_('b2',None,-.08))
def b2(t,d,T):
    l=at_('b2','guy',-.1)-T+t; flat((96,66,58)); [fi(rr(-400+i*200,-300,12,1200),(112,78,68)) for i in range(14)]; fi(rr(-900,860,3800,800),(150,120,98))
    with cam(960+30*t,560,1.04):
        spirit(880,760,1.5,T); h=abs(math.sin(t*12)); guy('doug',520,1010,.8,look=(.7,-.3),hx=.5,R_=(230,-620-70*h),L=(-180,-330),brow=.3); hit(740,520,.5 if h>.93 else 1,.5,MUS,7)
        if t>l: u=over(t-l); guy('lind',1560+500*(1-u),1030,.92,look=(-.3,0),grin=.5,L=(-170,-430),R_=(170,-430))
    t>l and tag('LINDBERGH',t-l-.1,1560,140,64,MUS)
@shot(at_('b3',None,-.06))
def b3(t,d,T):
    grad((66,86,140),(244,180,140),0,900); ci(1440,300,90,(252,236,200)); ground(900,(52,48,92),10)
    with at(1200,905,1.1): fi(pg((-150,0),(-96,0),(-26,-430),(-10,-640),(10,-640),(26,-430),(96,0),(150,0),(60,-210),(-60,-210)),(44,40,78)); fi(rr(-76,-230,152,24),(44,40,78)); fi(rr(-46,-420,92,18),(44,40,78))
    clouds(T,40,4,9,150,420,(250,214,190)); spirit(-400+2100*t/d,360-120*math.sin(t*1.5),.8,T,-6); tag('PARIS',t-.1)
@shot(at_('b3','becomes',-.06))
def b3b(t,d,T):
    burst(960,640,BRICK,(228,106,78),22,T*.4)
    with cam(960,540,1+.05*t,0,2,T): guy('lind',960,1330,1.3,look=(0,0),grin=1,L=(-280,-900),R_=(280,-900+30*math.sin(t*20)),talk=.2)
    [fi(rr((i*173%1920),(i*97+T*600*(1+.3*(i%3)))%1180-60,22,12,2),[CR,MUS,TEA2][i%3]) for i in range(60)]; 
    for i in range(7):
        if (int(T*9)+i*3)%7==0: ci(140+i*280,900-(i%2)*90,120,WHT,.8); ci(140+i*280,900-(i%2)*90,60,WHT)
    [guy('rep',60+i*300,1560,1.,look=(.3*(3-i)/3,-1),talk=.5,arms=False,hx=.1*(3-i)) for i in range(7)]
@shot(at_('b4',None,-.06))
def b4(t,d,T):
    grad(SKY,SK2); clouds(T,300,6,6); a=t/d*360*1.0
    with cam(960,560,1.05):
        with at(960+330*math.sin(math.radians(a)),620-330*math.cos(math.radians(a))+60,1,a): sunshine(0,120,.5,0,T,1,(1,0),0,1,name=False,patch=False,wheels=True,doug=dict(grin=1,look=(1,0)))
        x=960; fi(rr(820,540,280,70,14),(226,176,106)); fi(rr(812,596,296,26,8),OL2); fi(rr(816,612,288,18,6),BRICK); fi(rr(820,626,280,54,14),(226,176,106)); 
    tag('LUNCH BREAK',t-.1,480,150,64)
@shot(at_('b5',None,-.20))
def b5(t,d,T): cu('doug',T,plain((188,214,196)),1480,1.62,voice='c',t=t,d=d,look=(.3,-.7),hy=-.3,lid=.25,brow=.4,grin=.5,R_=(150,-470),props=lambda:(fi(rr(110,-540,120,40,8),(226,176,106)),fi(rr(106,-506,128,14,4),OL2)))
@shot(at_('b6',None,-.06))
def b6(t,d,T):
    atlas(T); z=at_('b6','where',-.15)-T+t; u=io(t/.9)
    with cam(lerp(700,1320,u),lerp(540,460,u),lerp(1.0,1.5,u)): usmap(-200,40,.86); q=dash((110,420),(1620,330),300,u,BRICK); eire(1640,330,.8*(1+.15*wob(t-.9,3,5))); pin(1630,330,t-.85); tx('IRELAND',1420,480,54,INK,'bowl') if t>.95 else 0
@shot(at_('b7',None,-.06))
def b7(t,d,T):
    z=at_('b7','so',-.05)-T+t; r=at_('b7','this',.06)-T+t; runway(T,c1=(250,214,150),c2=(252,238,206)); u=eo((t-r)/.3) if t>r else 0
    with cam(960,600,1.08+.06*u,0,bump(t-r,10),T):
        if u>0: sunshine(980,940,1.05,2*math.sin(t*30)*math.exp(-2*(t-r)),T,0,(0,0),.55,.8,name=False,smile=-.8,puff=1)
        if u<1: fi(cv((260,950-900*u),(360,690-1000*u),(700,600-1100*u),(1100,540-1100*u),(1500,640-1100*u),(1640,950-900*u)),(176,168,150)); [line([(400+i*250,930-900*u),(460+i*240,700-1000*u)],(150,142,124),8) for i in range(5)]
        guy('doug',300-60*u,1040,.86,look=(.9,0),hx=.6,R_=(240,-560) if u==0 else (200,-800),grin=.7,L=(-170,-300),brow=.5)
@shot(at_('b8',None,-.05))
def b8(t,d,T):
    burst(960,540,TEAL,TEA2,20,T*.1); u=at_('b8','used',-.06)-T+t
    with at(960,-160,1,10*math.sin(t*5)*math.exp(-1.4*t)): 
        pk.c.drawLine(0,0,0,330,ST(INK,10)); fi(pg((-380,420),(-250,300),(250,300),(380,420),(380,1000),(-380,1000)),INK,.3); fi(pg((-400,400),(-270,280),(270,280),(400,400),(400,980),(-400,980)),CR); ci(0,350,26,TEAL); tx('$310',0,720,280,BRICK,'bowl'); t>u and big('USED',40,850,150,t-u,MUS,INK,-6)
@shot(at_('b9',None,-.10))
def b9(t,d,T):
    runway(T,c1=(250,214,150),c2=(252,238,206)); w=.75; f=max(0,t-w)
    with cam(1240,690,1.45+.03*t,0,bump(f,8),T): sunshine(980,940,1.05,3*min(1,f*6),T,0,(.9,-.1),.3,.9,name=False,smile=.4); guy('doug',1640,1060,.86,look=(-.7,-.1),hx=-.6,lid=.42,grin=.6,talk=M('c',T),L=(-170,-500),R_=(-60,-470),rot=-8,bl=-30,br=40); f>0 and ci(1230+500*f,900-60*abs(math.sin(f*12))*math.exp(-3*f),44,INK); f>0 and ci(1230+500*f,900-60*abs(math.sin(f*12))*math.exp(-3*f),18,MUS)
# ================================================================= THE PLANE
def motor(x,y,s,q,r=0):
    with at(x,y,s,r): [(fi(rr(-34+0,-210,68,130,10),q) if 0 else None) for _ in(0,)]; [ (pk.c.save(),pk.c.rotate(i*72),fi(rr(-38,-210,76,140,12),mix(q,INK,.15)),[fi(rr(-46,-200+j*26,92,10,4),mix(q,WHT,.25)) for j in range(4)],pk.c.restore()) for i in range(5)]; ci(0,0,92,q); ci(0,0,40,INK)
@shot(at_('c1',None,-.06))
def c1(t,d,T):
    b=at_('c1','out',-.25)-T+t; flat((96,66,58)); [fi(rr(-400+i*200,-300,12,1600),(112,78,68)) for i in range(14)]; u=ei((t-.2)/.9); m=t>1.1
    with cam(960,540,1,0,bump(t-1.1,18),T):
        if not m: motor(lerp(360,900,u),540,1.1,GRY,t*60); motor(lerp(1560,1020,u),540,1.1,RUS,-t*60)
        else: motor(960,540,1.5+.3*wob(t-1.1,4,6),MUS,(t-1.1)*200); hit(960,540,(t-1.1)/.35,2.2,CR,14)
@shot(at_('c1','then',-.08))
def c1b(t,d,T): tanks(t,d,T,1)
def tanks(t,d,T,n,face=False):
    """the cockpit from the side; tanks land between the pilot and the world"""
    cockpit(T,day=True); k=0
    with cam(960,560,1.0,0,max([bump(t-.25-i*.3,14) for i in range(n)]+[0]),T):
        guy('doug',560,1250,1.15,legs=False,look=(1,0) if not face or t<.6 else (.2,-.1),hx=.7 if not face else .2,lid=.1 if not face else .35,L=(60,-480),R_=(190,-470),grin=.4 if not face else 0,brow=.4)
        X=[(1500,0),(1200,0),(900,0)]
        for i in range(3 if face else 1+0):
            if not face: x=1480; f=(t-.25)/.16
            else: x=(1480,1170,860)[i]; f=9 if i==0 else (t-.1-(i-1)*.55)/.16
            if f>0: y=860-900*(1-min(1,f)**2); tankd(x,y)
def tankd(x,y,s=1.,t='GAS'): 
    with at(x,y,s): fi(rr(-140+10,-620+12,280,620,40),INK,.3); fi(rr(-140,-620,280,620,40),(176,188,196)); fi(rr(-140,-620,70,620,34),(206,216,222)); [fi(rr(-140,a,280,18),GRY) for a in(-500,-120)]; fi(rr(-50,-654,100,40,8),BRICK); tx(t,0,-270,110,BRICK,'bowl')
def cockpit(T,day=False,fuel=0.,night=False,sky=None):
    flat((206,142,58)); [fi(rr(-700+i*260,-300,14,1500),(184,120,46)) for i in range(14)]; fi(rr(170,110,520,430,40),(150,92,40)); k=pk.c; k.save(); k.clipPath(rr(194,134,472,382,28),True)
    a,b=sky or ((SKY,SK2) if day else ((22,28,66),(58,64,120))); grad(a,b,100,540); clouds(T,900,7,3,160,520,WHT if day else (88,96,150),.55); k.restore(); fi(rr(-900,860,3800,900),(116,72,42)); fi(rr(-900,850,3800,20),(150,98,56))
@shot(at_('c2',None,-.06))
def c2(t,d,T): tanks(t,d,T,3,True)
@shot(at_('c3',None,-.06))
def c3(t,d,T):
    """he flies with his head out of the side"""
    grad(SKY,SK2); clouds(T,900,8,6); w=at_('c3','where',-.3)-T+t
    with cam(960,540,1.12,0,3,T): sunshine(900,800+30*math.sin(t*5),1.25,-3+2*math.sin(t*4),T,1,(1,0),.1,.5,wheels=True,name=False,doug=dict(look=(1,-.2),hx=.8,lid=.3,brow=1))
    speed(T,WHT,9,.6)
@shot(at_('c3','he',-.06))
def c3b(t,d,T):
    grad(SKY,SK2); clouds(T,900,8,6); z=.55
    with cam(1240,520,1.3,0,3,T):
        sunshine(900,800,1.25,0,T,1,(1,0) if t<z else (0,.9),0,1,name=False,smile=-.7,doug=dict(look=(1,0),hx=.8,lid=0 if t>z else .3,brow=1)); x=2200-1500*t
        with at(x,430+40*math.sin(T*9),.9): [fi(el(u,v,a,b),BRICK) for u,v,a,b in((0,0,60,34),)]; fi(pg((-50,0),(-96,6),(-50,14)),MUS); fi(pg((0,-10),(50,-110*abs(math.sin(T*16))-10,),(60,0)),mix(BRICK,INK,.2)); ci(-34,-8,12,WHT); ci(-36,-8,6,INK)
@shot(at_('c4',None,-.06))
def c4(t,d,T):
    flat((206,142,58)); w=at_('c4','wire',-.15)-T+t; k=pk.c
    with cam(960,540,1.05+.04*t,0,bump(t-.35,12)+bump(t-w,8),T): fi(rr(560,120,560,860,40),(184,104,46)); k.drawRRect(skia.RRect.MakeRectXY(R(560,120,560,860),40,40),ST((120,66,34),14)); ci(1040,560,36,INK); u=eo((t-.15)/.5); [line([(1060,540+i*26),(1220+40*math.sin(i*2),520+i*30),(1100,566+i*26),(1260,560+i*22)],GRY,11) for i in range(int(4*u)+1)]; ci(1262,590,24,INK); noodle((1900,900),(1290+60*(1-u),640),60,84,LEA); ci(1290+60*(1-u),640,54,SKIN)
@shot(at_('c4','and',-.06))
def c4b(t,d,T):
    runway(T,c1=(250,214,150),c2=(252,238,206)); n=at_('c4','sunshine',-.05)-T+t; u=cl((t-.1)/max(.2,n+.35)); 
    with cam(900,640,1.3): 
        sunshine(960,940,1.05,0,T,0,(-.9,.3),.15,.8,name=False,smile=.9); k=pk.c; k.save(); k.clipRect(R(500,600,20+430*u,260)); tx('SUNSHINE',960-226*1.05,940-196*1.05,44,INK,'bowl'); k.restore(); x=520+430*u; guy('doug',x-330,1130,.9,look=(.9,-.2),hx=.7,R_=(350,-400+14*math.sin(t*30)),grin=.6,L=(-150,-300)); pk.c.drawLine(x-20,750,x+6,726,ST(LED,12)); ci(x+6,724,12,INK)
# ================================================================= NO
@shot(at_('d1',None,-.10))
def d1(t,d,T):
    grad(SKY,SK2); clouds(T,20,5,8,60,300); ground(900,OL2,6); 
    with cam(960,560+40*t,1.0+.10*t/d): fi(rr(420,470,1080,440),WHT); fi(pg((380,480),(1540,480),(960,250)),CR); [fi(rr(470+i*146,490,62,420,6),mix(CR,GRY,.25)) for i in range(7)]; fi(rr(360,890,1200,40),CR); fi(rr(330,926,1260,40),mix(CR,GRY,.2)); fi(cv((800,262),(840,150),(960,110),(1080,150),(1120,262)),WHT); tx('GOVERNMENT',960,456,64,INK,'bowl')
    with at(300+260*t/d,1010-abs(math.sin(t*13))*26,1): guy('doug',0,0,.5,step=math.sin(t*13),look=(.6,-.6),hx=.5,grin=.5,R_=(170,-380)); fi(rr(70,-236,60,80,4),CR)
    tag('1935',t-.1,300,160,110,MUS)
def scene_no(t,d,T,who,**k):
    """two-shot in the office"""
    office(T); k_=dict(k)
    with at(1450,490,.16): sunshine(0,0,1,0,T,0,(-1,0),.3,1)
    desk(1330,1010,820); guy('insp',1360,1010+250,1.16,**{**dict(legs=False,look=(-.8,0),hx=-.5,lid=.3,brow=-.7,L=(-170,-450),R_=(150,-450)),**k_.get('i',{})}); desk(1330,1060,820); guy('doug',480,1040,1.04,**{**dict(look=(.9,-.1),hx=.6,lid=.1,grin=.5,brow=.5,L=(-130,-330),R_=(150,-420)),**k_.get('c',{})})
@shot(at_('d1','permission',-.06))
def d1b(t,d,T): 
    with cam(960,560,1.03+.03*t): scene_no(t,d,T,'c',c=dict(R_=(280,-480),talk=.25*abs(math.sin(t*14)),props=lambda:(fi(rr(250,-570,110,140,4),CR),[fi(rr(264,-548+i*24,80,8),GRY) for i in range(4)])))
@shot(at_('d2',None,-.16))
def d2(t,d,T):
    """out of the window: the plane loses a part"""
    f=max(0,t-.42); grad(SKY,SK2); clouds(T,20,4,5); ground(820,OL2,6)
    with cam(960,600,1.1+.03*t): sunshine(960,900,.95,2*wob(f,5,6),T,0,(-1,-.2),.2,1,smile=.6); f>0 and [fi(rr(640-40*f*6,640+900*f*f if 640+900*f*f<890 else 890,110,24,6),RUS)]
    fi(rr(0,0,1920,70),WHT); fi(rr(0,0,90,1080),WHT); fi(rr(1830,0,90,1080),WHT); fi(rr(930,0,40,1080),WHT,.0); noodle((1990,1120),(1560,760),-60,120,(104,110,128)); ci(1560,760,58,(246,188,160)); fi(rr(1440,734,130,42,20),(246,188,160))
@shot(at_('d3',None,-.10))
def d3(t,d,T): cu('doug',T,plain((188,214,196)),1480,1.6,voice='c',t=t,d=d,look=(.3,-.1),grin=.9,brow=.9,lid=0)
def no(t,d,T,i=0,s=1.55): 
    qs=((206,196,160),(226,170,150),(190,178,196),(240,178,120)); cu('insp',T,dbg(qs[i],mix(qs[i],WHT,.25),T),1560-60*i*.3,s+.16*i,voice='i',t=t,d=d,look=(0,0),lid=.30,brow=-1,grin=0); stamp(t-.04,1450 if i%2==0 else 470,360,.62+.07*i)
@shot(at_('d4',None,-.07))
def d4(t,d,T): no(t,d,T,0)
@shot(at_('d5',None,-.10))
def d5(t,d,T):
    runway(T,c1=(250,214,150),c2=(252,238,206)); 
    with cam(960,620,1.15,0,3,T): sunshine(1000,940,1.05,1.5*math.sin(t*40),T,0,(-.8,-.4),.1,.8); [hit(560+(i*233%760),700+(i*71%160),((t*3+i*.3)%1),.5,MUS,7) for i in range(4)]; guy('doug',520+560*t/d,1060,.86,look=(.6,-.4),hx=.5,step=math.sin(t*26),R_=(230,-520+90*math.sin(t*40)),L=(-200,-500-90*math.sin(t*33)),grin=.4)
    dust(900,930,(t%.4)/.4,1.5)
@shot(at_('d6',None,-.08))
def d6(t,d,T): no(t,d,T,1)
@shot(at_('d7',None,-.07))
def d7(t,d,T): cu('doug',T,plain((188,214,196)),1480,1.66,voice='c',t=t,d=d,look=(.3,0),brow=1,lid=0,R_=(190,-560),grin=.3)
@shot(at_('d8',None,-.07))
def d8(t,d,T): no(t,d,T,2)
@shot(at_('d9',None,-.07))
def d9(t,d,T): cu('doug',T,plain((226,206,170)),1510,1.8,voice='c',t=t,d=d,look=(.2,-.2),brow=1,lid=.1,L=(-190,-560),R_=(190,-560))
@shot(at_('d10',None,-.07))
def d10(t,d,T): no(t,d,T,3)
@shot(at_('d11',None,-.05))
def d11(t,d,T):
    burst(960,540,(190,178,196),(206,196,210),18,T*.1); r=at_('d11','away',-.1)-T+t; u=eo((t-r)/.35) if t>r else 0
    with cam(960,540,1,0,bump(t-r,12),T):
        for q in(-1,1):
            with at(960+q*260*u,560+60*u,1,-4+q*16*u): k=pk.c; k.save(); k.clipRect(R(-460,-400,460,800) if q<0 else R(0,-400,460,800)); fi(rr(-400,-280,800,560,10),CR); tx('LICENSE',0,-130,130,INK,'bowl'); [fi(rr(-320,-60+i*60,640,18),(222,206,170)) for i in range(4)]; ci(250,190,56,MUS); k.restore()
        [(noodle((960+q*1100,1200),(960+q*(300+260*u),640+60*u),q*60,120,(104,110,128)),ci(960+q*(300+260*u),640+60*u,60,(246,188,160))) for q in(-1,1)]
@shot(at_('d11','they',-.05,1) if len([1 for z in WD_ if z[3]=='d11' and z[0].lower().startswith('they')])>1 else at_('d11','say',-.1))
def d11b(t,d,T):
    """too unstable: it falls over by itself"""
    runway(T); f=t-.95; r=-26*eo(f/.18)*(f>0)+ (3*math.sin(t*22) if f<0 else 3*wob(f-.18,5,6))
    with cam(960,620,1.1,0,bump(f-.1,14),T): sunshine(960,930,1.05,r,T,0,(0,.3) if f<0 else (0,-.9),.1,1,smile=-.8,fall=None if f<0 else 1); f>0 and dust(560,930,f/.5,1.4); f>0 and (ci(1300+600*f,890,44,INK),ci(1300+600*f,890,18,MUS))
@shot(at_('d12',None,-.10))
def d12(t,d,T):
    with cam(560,520,1.25+.03*t): scene_no(t,d,T,'c',c=dict(talk=M('c',T),look=(.9,-.1),lid=.2,brow=.2,grin=.5,R_=(210,-620),L=(-210,-560)))
@shot(at_('d13',None,-.10))
def d13(t,d,T): cu('insp',T,plain((206,196,160)),1600,1.66,voice='i',t=t,d=d,look=(-.5,0),hx=-.3,lid=.45,brow=-.4,R_=(150,-700),L=(-150,-450),br=40)
@shot(at_('d14',None,-.08))
def d14(t,d,T):
    office(T); x=at_('d14','experimental',-.06)-T+t
    with cam(960,540,1.02+.04*t/d):
        with at(900,520,1,-5+3*over(t)): fi(rr(-480+14,-330+16,960,660,12),INK,.3); fi(rr(-480,-330,960,660,12),CR); tx('LICENSE',-60,-170,130,INK,'bowl'); [fi(rr(-400,-80+i*66,620,20),(222,206,170)) for i in range(5)]
        if t>x: stamp(t-x,1230,600,.62,'X',BRICK)
        noodle((2050,1000),(1420,560),-50,130,(104,110,128)); ci(1420,560,66,(246,188,160))
    tag('1938',t-.1,300,160,110,MUS)
@shot(at_('d14','with',-.08))
def d14b(t,d,T): cu('insp',T,plain((226,170,150)),1600,1.7,t=t,d=d,look=(0,0),lid=.3,brow=-1,R_=(70,-760+20*wob(t,4,5)),br=50,props=lambda:fi(rr(54,-860+20*wob(t,4,5),32,96,15),(246,188,160)))
@shot(at_('d15',None,-.06))
def d15(t,d,T):
    atlas(T); u=eo(t/.8)
    with cam(960,540,1.04): usmap(40,0,1.06); dash((480,520),(1480,420),150,u,BRICK); pk.c.drawRRect(skia.RRect.MakeRectXY(R(330,240,1330,640),60,60),ST(BRICK,16)) if t>.9 else None; stamp(t-at_('d15','all',-.1)+T-t,1560,860,.5,'ONLY',BRICK) if T>at_('d15','all',-.1) else 0
@shot(at_('d15','where',-.14))
def d15b(t,d,T): cu('insp',T,plain((226,170,150)),1660,1.86,voice='i',t=t,d=d,look=(0,0),lid=.40,lidb=.1,brow=-1)
@shot(at_('d16',None,-.10))
def d16(t,d,T): cu('doug',T,plain((188,214,196)),1500,1.7,voice='c',t=t,d=d,look=(0,0) if t<.75 else (-.8,0),lid=.15,brow=.6,grin=.8)
@shot(at_('d17',None,-.08))
def d17(t,d,T): cu('insp',T,plain((226,150,130)),1740,2.1,voice='i',t=t,d=d,look=(0,0),lid=.48,lidb=.18,brow=-1)
@shot(at_('d18',None,-.10))
def d18(t,d,T):
    """behind his back"""
    office(T); v=.5
    with cam(560,620,1.3): guy('doug',600,1290,1.16,look=(.8,-.1),hx=.5,lid=.15,grin=.9,brow=.6,talk=M('c',T),L=(-215,-470),R_=(150,-330),bl=60,props=lambda:[fi(rr(-232,-560,22,82,10),SKIN),(pk.c.save(),pk.c.translate(-205,-480),pk.c.rotate(-22),fi(rr(-11,-84,22,84,10),mix(SKIN,SKD,.35)),pk.c.restore())])
    pass
@shot(at_('d19',None,-.08))
def d19(t,d,T): cu('insp',T,plain((206,196,160)),1560,1.55,voice='i',t=t,d=d,look=(0,0) if t<.45 else (-.9,0),lid=.3 if t<.45 else .5,brow=-.2,grin=.6)
# ================================================================= NEW YORK
@shot(at_('e1',None,-.10))
def e1(t,d,T):
    atlas(T); u=io(t/1.5)
    with cam(960,540,1.04): usmap(40,0,1.06); q=dash((480,540),(1500,400),200,u,BRICK); tx('NEW YORK',1560,300,60,INK,'bowl') if u>.95 else 0
    with at(q[0],q[1]+50,.3,-10+20*u): sunshine(0,0,1,0,T,1,(1,0),wheels=False)
    tag('27 HOURS',t-at_('e1','27' if any(z[3]=='e1' and z[0].startswith('27') for z in WD_) else 'hours',-.1)+T-t,420,900,90,MUS) if T>at_('e1','hours',-.3) else 0
@shot(at_('e1','and',-.08))
def e1b(t,d,T):
    cockpit(T,True); tankd(1180,880,1.15); 
    for i in range(3): y=((t*1.6+i/3)%1); ci(1010,640+y*230,13*(1-.3*y),TEA2)
    with cam(0+960,540,1): guy('doug',520,1260,1.15,legs=False,look=(1,.3),hx=.7,lid=0 if t>.5 else .2,brow=.9,L=(60,-480),R_=(180,-470)); fi(el(1010,880,40+70*t,10+8*t),TEA2)
    k=pk.c; ci(1010,640,16,INK)
@shot(at_('e2',None,-.08))
def e2(t,d,T):
    flat((188,214,196)); n=int(eo(t/d)*9); 
    with cam(960,540,1.05): fi(rr(480,140,960,800,16),CR); fi(rr(480,140,960,150,16),BRICK); tx('JULY',960,254,120,CR,'bowl'); [fi(rr(520+(i%7)*128,330+(i//7)*140,108,118,8),(232,216,180)) for i in range(28)]; [(tx(str(i+1),574+(i%7)*128,412+(i//7)*140,54,INK,'bowl')) for i in range(28)]; [line([(534+(i%7)*128,346+(i//7)*140),(614+(i%7)*128,434+(i//7)*140)],BRICK,14) for i in range(8,8+n)]
@shot(at_('e3',None,-.12))
def e3(t,d,T):
    cockpit(T,True); tankd(1330,880,1.15); [ci(1160+j*60,520+j*40+((t*2+i/4+j*.2)%1)*330,14,TEA2) for i in range(4) for j in range(3)]; fi(el(1240,884,330,22),TEA2); guy('doug',620,1330,1.35,legs=False,look=(-.1,0),lid=.3,grin=.8,talk=M('c',T),brow=.3,L=(-170,-500),R_=(200,-560))
def field(T,fog=1.,dawn=True): 
    runway(T,c1=(196,186,196),c2=(240,214,190),g=(138,150,110)); hangar(330,790,.72,NAVY,'BROOKLYN'); fogs(T,.42*fog,7,8,420,760)
@shot(at_('f1',None,-.10))
def f1(t,d,T):
    with cam(960,560,1.02+.05*t/d): field(T); sunshine(1180,940,.95,1.2*math.sin(t*36),T,1,(1,0),.25,.6,doug=dict(look=(1,0),grin=.5),puff=1); fogs(T+5,.4,5,9,820,1020)
    tag('NEW YORK',t-.1,420,150,80); tag('5:15 AM',t-at_('f1','morning',-.9)+T-t if T>at_('f1','morning',-.9) else 0,420,270,70,MUS)
def duo(t,d,T,z=1.,x=960,c={},b={},y=540):
    with cam(x,y,z): field(T,.8); guy('doug',640,1090,1.1,**{**dict(look=(.9,0),hx=.6,grin=.4,lid=.2,L=(-130,-330),R_=(140,-330)),**c}); guy('mgr',1330,1090,1.12,**{**dict(look=(-.9,-.1),hx=-.5,lid=.25,L=(-150,-380),R_=(200,-330),props=lambda:(fi(rr(-250,-470,130,170,6),LED),fi(rr(-240,-456,110,146,4),CR))),**b})
@shot(at_('f2',None,-.10))
def f2(t,d,T): duo(t,d,T,1.06,b=dict(talk=M('b',T),brow=.3))
@shot(at_('f3',None,-.10))
def f3(t,d,T): duo(t,d,T,1.7,660,y=440,c=dict(talk=M('c',T),look=(.9,0) if t<.7 else (-.7,-.3),grin=.9,brow=.7))
@shot(at_('f4',None,-.08))
def f4(t,d,T): duo(t,d,T,1.25,1260,y=480,b=dict(talk=M('b',T),R_=(330,-640+20*math.sin(t*8)),brow=.3,look=(-.8,0)))
@shot(at_('f4','just',-.06))
def f4b(t,d,T):
    """west: a building"""
    b=at_('f4','there',-.1)-T+t; runway(T,c1=(196,186,196),c2=(240,214,190),g=(138,150,110)); u=eo((t-b)/.2) if t>b else 0
    with cam(960,560,1.04,0,bump(t-b-.05,12),T): 
        with at(470,800+700*(1-u),1.2): fi(rr(-250,-560,500,560),NAVY); [fi(rr(-210+(i%4)*110,-510+(i//4)*120,70,80,4),MUS if (i*7)%3 else (70,84,130)) for i in range(16)]; fi(rr(-60,-90,120,90),BRICK)
        guy('mgr',1400,1090,1.12,look=(-.9,0),hx=-.7,talk=M('b',T),brow=-.3,L=(-420,-560),R_=(190,-330)); 
        with at(900,330,over(t-.1),0): fi(pg((-190,0),(-60,-100),(-60,-44),(170,-44),(170,44),(-60,44),(-60,100)),BRICK); tx('WEST',50,24,70,CR,'bowl')
@shot(at_('f5',None,-.14))
def f5(t,d,T):
    atlas(T); w=at_('f5','west',-.12)-T+t
    with cam(960,540,1.04): usmap(40,0,1.06); pin(1520,420,9,TEAL); tx('NEW YORK',1560,290,56,INK,'bowl'); q=dash((1500,420),(480,520),120,eo(t/.7)); tx('CALIFORNIA',470,420,56,INK,'bowl') if t>.6 else 0; big('WEST',960,860,230,t-w,BRICK,CR)
@shot(at_('f6',None,-.12))
def f6(t,d,T): cu('mgr',T,lambda:(field(T,.5)),1330,1.5,voice='b',t=t,d=d,look=(-.3,0),grin=1,brow=.8,R_=(280,-820+50*math.sin(t*18)),L=(-170,-300),props=lambda:None)
@shot(at_('f7',None,-.14))
def f7(t,d,T):
    u=ei(t/d); 
    with cam(960,540,1.,0,4,T): field(T,.7); x=500+1700*u; h=260*eo((u-.35)/.65) if u>.35 else 0; sunshine(x,940-h,.9,-10*min(1,h/80),T,1,(1,0),0,-.4,doug=dict(look=(1,0),grin=1),puff=1); dust(x-420,940,(t%.3)/.3,1.); guy('mgr',300,1080,.95,look=(1,-.2*u),hx=.6,grin=.7,R_=(230,-760),brow=.5)
    tag('EAST',t-.3,1560,160,90,BRICK,CR)
@shot(at_('f7','everybody',-.16))
def f7b(t,d,T):
    """everybody waits. and waits."""
    with cam(960,560,1.05-.05*min(1,t/2.5)):
        field(T,.5); r=lerp(.5,.12,cl(t/2.6)); x,y=lerp(1180,1560,cl(t/2.6)),lerp(330,300,cl(t/2.6))
        with at(x,y,r*.7,-3): sunshine(0,120,1,0,T,1,(1,0),wheels=False)
        n=[('mgr',420),('rep',760),('rep',1010),('mgr',1290)]
        for i,(w,X) in enumerate(n): b=t>1.5+.12*i; guy(w,X,1100,.92,look=(.9,-.7) if not (b and t<2.1) else (0 if i%2 else -.5,0),hx=.6 if not b or t>2.1 else 0,hy=-.5,lid=.05,brow=.6+.4*(t>1.5),L=(-150,-300),R_=(150,-300) if not i==0 else (70,-690),br=40)
@shot(at_('f8',None,-.12))
def f8(t,d,T):
    g=at_('f8','not',-.1)-T+t; grad((196,186,196),(240,214,190)); clouds(T,10,5,4); 
    with cam(960,540,1+.05*t/d):
        s=max(.0,.16*(1-t/1.1)); s>.01 and [pk.c.save(),pk.c.translate(1200+120*t,420),pk.c.scale(s,s),sunshine(0,120,1,0,T,1,(1,0),wheels=False),pk.c.restore()]; s<=.01 and hit(1330,420,(t-1.05)/.3,.25,WHT,6)
        guy('mgr',520,1330,1.3,look=(.9,-.3),hx=.6,lid=0,talk=.7*(t>g),brow=1,R_=(190,-300),L=(-190,-300),pup=7)
# ================================================================= OCEAN
@shot(at_('g1',None,-.10))
def g1(t,d,T):
    flat((206,142,58)); [fi(rr(-400+i*240,0,8,1080),(190,126,50)) for i in range(11)]; c=at_('g1','chocolate',-.15)-T+t; b=at_('g1','boxes',-.2)-T+t; q=at_('g1','water',-.3)-T+t if any(z[3]=='g1' and z[0].lower().startswith('water') for z in WD_) else d-.9
    with cam(960,540,1+.03*t/d,0,max(bump(t-c,8),bump(t-b,8),bump(t-q,8)),T):
        for i in(0,1):
            if t>c+i*.12:
                with at(330+i*60,430+i*190,1.1*over(t-c-i*.12),-12+i*18): fi(rr(-150,-60,300,120,10),LED); fi(rr(-150,-60,150,120,10),BRICK); [pk.c.drawLine(30+j*40,-60,30+j*40,60,ST((70,38,26),6)) for j in range(3)]
            if t>b+i*.12:
                with at(880+i*250,470+i*150,1.15*over(t-b-i*.12),6-i*14): fi(rr(-130,-170,260,340,10),TEAL); fi(rr(-130,-70,260,120),CR); tx('FIGS',0,18,84,INK,'bowl'); ci(0,-118,30,PLUM)
        if t>q:
            with at(1590,560,1.1*over(t-q),5): fi(rr(-90,-210,180,420,40),(170,216,220)); fi(rr(-50,-270,100,70,10),BRICK); fi(rr(-90,-70,180,120),CR); tx('1 QT',0,10,60,INK,'bowl')
@shot(at_('g2',None,-.08))
def g2(t,d,T):
    flat((188,178,160)); c=at_('g2','compass',-.12)-T+t; x=eo((t-.35)/.15)
    with cam(960,540,1.03):
        if t<c: fi(rr(560,330,800,460,40),LED); ci(780,560,130,(230,210,170)); [fi(rr(980,430+i*70,300,26,8),(70,40,28)) for i in range(4)]; x>0 and [line([(480,260),(480+960*x,260+600*x)],BRICK,46),line([(1440,260),(1440-960*x,260+600*x)],BRICK,46)]
        else:
            u=t-c; ci(960,560,340,INK,.3); ci(950,545,340,(176,132,62)); ci(950,545,286,CR); [tx(a,950+math.sin(r)*220,545-math.cos(r)*220+24,70,INK,'bowl') for a,r in(('N',0),('E',1.57),('S',3.14),('W',4.71))]
            with at(950,545,1,70*math.sin(u*5)+u*140): fi(pg((-26,0),(26,0),(0,-190)),BRICK); fi(pg((-26,0),(26,0),(0,190)),INK)
            line([(690,380),(800,300),(960,262)],(210,208,200),5); line([(672,430),(800,360),(960,300),(1000,262)],(210,208,200),5); ci(1180+10*math.sin(u*6),330+40*math.sin(u*3),16,INK); pk.c.drawLine(1180+10*math.sin(u*6),200,1180+10*math.sin(u*6),330+40*math.sin(u*3),ST((210,208,200),4)); tag('20 YEARS OLD',u-.5,1440,920,64,MUS)
@shot(at_('g2','and',-.10))
def g2b(t,d,T):
    flat((206,142,58)); u=at_('g2','united',-.1)-T+t; z=eo(t/.3)
    with cam(960,540,1.02+.03*t): fi(rr(200,120-900*(1-z),1520,840,10),(214,184,132)); [fi(rr(200+i*380,120-900*(1-z),4,840),(226,208,170)) for i in range(1,4)]; z>=1 and (usmap(70,30,.96),[ci(1230,720,0,INK)]); big('UNITED STATES',960,850,120,t-u,BRICK,CR); t>u+.5 and big('?',1610,330,260,t-u-.5,TEAL,CR,12)
@shot(at_('g3',None,-.14))
def g3(t,d,T):
    cockpit(T,False); tankd(1420,880,1.2); guy('doug',620,1330,1.35,legs=False,look=(.0,.3) if t<.3 else (0,0),lid=.25,grin=.8,talk=M('c',T),brow=.4,L=(-10,-470),R_=(250,-470))
    with at(790,760,1,180): fi(rr(-210,-130,420,270,6),(214,184,132)); usmap(-210,-140,.235)
@shot(at_('g4',None,-.10))
def g4(t,d,T):
    grad((16,22,58),(50,58,116)); r=np.random.default_rng(3); [ci(r.uniform(0,1920),r.uniform(0,800),r.uniform(1.5,4),WHT,.8) for _ in range(60)]; clouds(T,500,8,6,500,1000,(82,90,146),1.2); 
    with cam(960,540,1.05,0,2,T): sunshine(900+30*math.sin(t),640+26*math.sin(t*3),.9,-2,T,1,(1,0),.3,.3,doug=dict(lid=.55,look=(.5,0)))
    tag('10 HOURS LATER',t-.1,480,150,66)
@shot(at_('g4','feet',-.25))
def g4b(t,d,T): feet(t,d,T,.35*min(1,t*1.5))
def feet(t,d,T,f,wig=True):
    flat((116,72,42)); fi(rr(-100,0,2200,500),(206,142,58)); fi(rr(-100,470,2200,30),(150,98,56)); 
    with cam(960,560,1.06):
        for q in(-1,1): a=math.sin(T*11+q)*8*wig; noodle((960+q*190,-60),(960+q*170,720),q*20,120,(92,98,110)); pk.c.save(); pk.c.translate(960+q*190,790); pk.c.rotate(a); fi(rr(-120+q*30,-60,240,110,54),LED); pk.c.restore()
        y=lerp(1120,720,f); fi(cv((-200,y,1),(300,y+16*math.sin(T*5)),(900,y+12*math.sin(T*6+1)),(1500,y+16*math.sin(T*5+2)),(2200,y,1),(2200,1400,1),(-200,1400,1)),TEA2,.86); [fi(rr(200+i*330+30*math.sin(T*3+i),y+60+(i%2)*50,130,10,5),WHT,.5) for i in range(5)]
@shot(at_('g5',None,-.12))
def g5(t,d,T): cockpit(T); tankd(1480,880,1.2); guy('doug',760,1420,1.55,legs=False,look=(0,.9),hy=.4,lid=.3,talk=M('c',T),brow=.5,L=(-170,-440),R_=(190,-440))
@shot(at_('g6',None,-.08))
def g6(t,d,T): feet(t,d,T,lerp(.45,1.,t/d)); big('GASOLINE',960,260,210,t-at_('g6','gasoline',-.1)+T-t if T>at_('g6','gasoline',-.1) else 0,BRICK,CR)
@shot(at_('g7',None,-.06))
def g7(t,d,T):
    grad((16,22,58),(50,58,116)); clouds(T,1200,8,6,100,1000,(82,90,146),1.2); g=.5+.5*math.sin(t*14)
    with cam(960-60*t,560,1.1+.08*t,0,4,T): fi(rr(-300,160,2600,330),MUS); fi(rr(-300,430,2600,90),mix(MUS,RUS,.45)); [fi(rr(380,600,900,a,50),(250,120+30*g,50),.16) for a in(210,180)]; fi(rr(420,620,820,120,50),mix(BRICK,(255,170,70),.5+.4*g)); fi(rr(360,560,110,200,20),INK); [ci(1290+i*110+40*((T*6+i*.4)%1),680+10*math.sin(T*20+i),44-i*9,(255,190,80) if i<2 else (250,120,60),.9) for i in range(4)]
    u=at_('g7','red',-.1); T>u and big('RED HOT',560,890,170,T-u,(255,190,80))
@shot(at_('g8',None,-.14))
def g8(t,d,T):
    burst(960,540,BRICK,(240,120,70),22,T*.8); 
    with cam(960,540,1+.10*over(t),0,9,T): guy('doug',960,1960,2.0,look=(0,.2),lid=0,pup=6,talk=max(.7*(t>.1),M('c',T)),brow=1,L=(-190,-760),R_=(190,-760),bl=70,br=-70)
@shot(at_('g9',None,-.08))
def g9(t,d,T):
    burst(960,600,TEAL,TEA2,22,T*.3); s=at_('g9','screwdriver',-.15)-T+t
    with cam(960,540,1,0,bump(t-s,10),T): 
        if t<s: guy('doug',960,1380,1.45,look=(-.8,.7) if int(t*5)%2 else (.8,.7),lid=.1,brow=.8,L=(-170,-430+40*math.sin(t*30)),R_=(170,-430-40*math.sin(t*26)))
        else:
            u=over(t-s)
            with at(960,560,1.3*u,-24+10*wob(t-s,3,4)): fi(rr(-330,-46,300,92,40),BRICK); [fi(rr(-300+i*70,-46,16,92),mix(BRICK,INK,.3)) for i in range(4)]; fi(rr(-40,-16,380,32,6),(206,212,216)); fi(pg((330,-26),(410,-12),(410,12),(330,26)),(206,212,216))
@shot(at_('g9','so',-.08))
def g9b(t,d,T):
    """the stab"""
    h=at_('g9','hole',-.06)-T+t; n=e_('g9',.02)-T+t; cockpit(T); y=eo((t-h)/.08) if t>h else -.15*math.sin(min(1,t/h)*3.1)
    with cam(900,620,1.15,0,bump(t-h,24,6),T):
        guy('doug',620,1160,1.15,legs=False,look=(.6,.9),hx=.4,hy=.3,lid=.05,brow=-.8,R_=(190,-620+330*max(0,y)),L=(60,-620+330*max(0,y)),bl=-40,grin=.4,sq=.05*(t>h)); yy=1160-1.15*(620-330*max(0,y)); fi(rr(770,yy-20,70,90,20),BRICK); fi(rr(796,yy+60,18,170,4),(206,212,216)); t>h and hit(805,880,(t-h)/.3,1.2,MUS,12); fi(rr(-400,852,2600,60),TEA2,.7)
@shot(e_('g9',-.12))
def g9c(t,d,T):
    """what the plane thinks about it"""
    grad((16,22,58),(50,58,116)); clouds(T,700,8,6,100,1000,(82,90,146),1.2)
    with cam(1120,560,1.55+.1*over(t),0,8*math.exp(-4*t),T): sunshine(800,800-60*math.sin(math.pi*min(1,t/.25)),1.1,-4,T,1,(0,-.3) if t>.12 else (1,0),0,1,smile=-.9,doug=dict(lid=0))
@shot(at_('g10',None,-.08))
def g10(t,d,T):
    grad((16,22,58),(50,58,116)); clouds(T,700,8,6,100,1000,(82,90,146),1.2); w=at_('g10','works',-.1)-T+t
    with cam(980,600,1.15,0,2,T): 
        x,y=920,700+20*math.sin(t*4); [ci(x+20-i*34-60*((T*5)%1)*0,y-60+i*i*3.2+6*math.sin(T*22+i),16-i*.6,TEA2,.9) for i in range(18)]; sunshine(x,y,1.05,-1,T,1,(-.6,.7) if t<w else (1,0),.2,.6 if t<w else 0,smile=-.3 if t<w else .9,doug=dict(look=(0,.8),brow=.5,grin=1 if t>w else 0),wheels=True)
@shot(at_('g11',None,-.12))
def g11(t,d,T): cockpit(T); tankd(1480,880,1.2); guy('doug',700,1330,1.35,legs=False,look=(.7,-.3),hx=.4,lid=.4,talk=M('c',T),brow=.9,grin=.3,L=(-150,-440),R_=(330,-560+22*math.sin(t*12)),br=-50); tankd(1480,880,1.2); ci(700+1.35*330,1330-1.35*560+30*math.sin(t*12),40,SKIN)
@shot(at_('h1',None,-.10))
def h1(t,d,T):
    u=cl(t/d); a=mix((16,22,58),(236,150,130),u**2); b=mix((50,58,116),(252,216,170),u**2); grad(a,b); q=mix((82,90,146),(250,220,200),u**2); clouds(T,900,10,6,300,1100,q,1.5); 
    with cam(960,540,1.04,0,2,T): sunshine(900,620+30*math.sin(t*3),.95,-2+2*math.sin(t*2),T,1,(1,0),.45,.2,doug=dict(lid=.6,look=(1,0)))
    clouds(T,1700,6,12,760,1200,q,1.9)
    tag('26 HOURS',t-at_('h1','26',-.1)+T-t if any(z[3]=='h1' and z[0].startswith('26') for z in WD_) and T>at_('h1','26',-.1) else 0,420,150,80,MUS)
@shot(at_('h1','looks',-.12))
def h1b(t,d,T):
    """through the hole in the clouds: water"""
    w=at_('h1','water',-.35)-T+t; flat((250,232,214)); o=eo(t/.5); k=pk.c; k.save(); k.clipPath(el(1060,620,900*o+40,470*o+30),True); grad(SEA,SE2,100,1000); [fi(rr((i*277%1900)+30*math.sin(T*2+i),180+(i*131%820),120,9,5),(104,180,186)) for i in range(26)]; k.restore(); clouds(T,80,8,15,-60,120,WHT,1.6); clouds(T,80,8,16,960,1100,WHT,1.6)
    with cam(960,540,1): 
        with at(330,760,1,8): guy('doug',0,560,1.25,legs=False,arms=False,look=(.8,.8),hx=.5,hy=.4,lid=0 if t>w else .3,brow=.9,pup=8 if t>w else 11)
@shot(at_('h2',None,-.12))
def h2(t,d,T): cu('doug',T,lambda:(grad((244,190,150),(252,226,190)),clouds(T,600,7,5)),1540,1.72,voice='c',t=t,d=d,look=(.6,.6) if t<1.1 else (-.2,-.4),lid=.25,brow=.7,tilt=6 if t>1.1 else 0,L=(-170,-380),R_=(90,-620),br=50)
@shot(at_('h3',None,-.12))
def h3(t,d,T):
    atlas(T); usmap(-330,40,.86); eire(1720,330,.8); big('ATLANTIC',1330,800,190,t,BRICK,CR); 
    with at(1400,470,.3,0): sunshine(0,0,1,0,T,1,(0,.6),0,1,wheels=False)
    with at(300,820,over(t-.25),-8): tx('PACIFIC',0,0,90,INK,'bowl'); line([(-190,-30),(190,-34)],BRICK,16)
@shot(at_('h4',None,-.08))
def h4(t,d,T):
    grad((244,200,160),(252,232,204),0,600); clouds(T,30,5,3,60,300); sea(600,T)
    with cam(960,560,1.05):
        b=8*math.sin(t*3)
        with at(620,800+b,1.1,2*math.sin(t*2.3)): fi(cv((-260,-90,1),(260,-110,1),(190,20,1),(-200,20,1)),BRICK); fi(rr(-240,-84,480,20),CR); fi(rr(-40,-220,150,130,8),WHT); fi(rr(-16,-190,60,50,6),SEA); pk.c.drawLine(-120,-90,-120,-330,ST(LED,14)); fi(pg((-112,-320),(-112,-140),(-10,-150)),CR); guy('mgr',-180,90,.34,legs=False,look=(1,-.9),hx=.6,brow=1,lid=0,R_=(190,-800))
        with at(1420-90*t,330+14*math.sin(t*4),.5,2): sunshine(0,120,1,0,T,1,(1,.6),.1,.5,fx=-1,doug=dict(grin=1,look=(.5,.8)))
@shot(at_('h4','and',-.10))
def h4b(t,d,T): cockpit(T,True,sky=((244,190,150),(252,226,190))); tankd(1480,880,1.2); guy('doug',700,1330,1.38,legs=False,look=(.3,.5),lid=.3,grin=.9,brow=.5,L=(-40,-430),R_=(110,-430+40*eo(t/.5)*-1)); fi(rr(600,760,200,210,8),TEAL); fi(rr(600,820,200,76),CR); tx('FIGS',700,880,58,INK,'bowl')
@shot(at_('h5',None,-.35))
def h5(t,d,T):
    burst(960,600,MUS,(248,200,96),22,T*.2); c_=abs(math.sin(t*13))*(t>.3)
    with cam(960,540,1.02+.05*t): guy('doug',960,1640,1.76,look=(0,-.3),hy=-.2,lid=.72,brow=.9,talk=max(.35*c_,M('c',T)),R_=(70,-560) if t<.45 else (150,-470),br=50,grin=.7,L=(-170,-380),props=lambda:(fi(rr(40,-610,70,46,12),(206,150,88)),fi(rr(40,-594,70,14),PLUM)) if t<.4 else None)
# ================================================================= IRELAND
@shot(at_('j1',None,-.10))
def j1(t,d,T):
    u=eo(t/1.6); x=-500+1300*u
    with cam(960,560,1.04): irish(T,-60); h=340*(1-u)**1.4; sheep(1400,900,1.1,T,(-1,0)); sunshine(x,930-h,.9,6*(1-u),T,1 if t<1.8 else 0,(1,0),.3,.4,doug=dict(look=(1,0),grin=.6),puff=0,smile=.5)
    tag('28 HOURS 13 MINUTES',t-.15,620,150,70,MUS)
@shot(at_('j1','near',-.10))
def j1b(t,d,T):
    with cam(960,540,1.06+.03*t): irish(T,-200); sheep(1640,870,.9,T,(-1,0)); sunshine(430,960,.72,0,T,0,(1,0),.4,0,fall=1); u=eo(t/.5); guy('off',1560-260*u,1130,1.0,step=math.sin(t*15)*(u<1),look=(-.9,0),hx=-.6,lid=.15,brow=.6,R_=(100,-820),L=(-180,-280),br=60); guy('doug',820,1100,1.08,look=(.9,0),hx=.6,grin=.9,R_=(220,-760+40*math.sin(t*16)),L=(-130,-330),brow=.6)
@shot(at_('j2',None,-.08))
def j2(t,d,T): cu('off',T,lambda:irish(T,-400),1600,1.58,voice='o',t=t,d=d,look=(-.5,0),hx=-.4,lid=.2,brow=.5)
@shot(at_('j3',None,-.10))
def j3(t,d,T): cu('doug',T,lambda:irish(T,100),1500,1.66,voice='c',t=t,d=d,look=(.4,0),hx=.3,lid=.15,brow=.8,grin=1)
@shot(e_('j3',.10))
def j3b(t,d,T):
    """nobody moves. the sheep chews."""
    with cam(960,560,1.06): irish(T,-200); sunshine(330,960,.72,0,T,0,(1,0) if t<.5 else (1,.2),.4,0,fall=1); guy('doug',740,1100,1.08,look=(.9,0),hx=.6,grin=.9,lid=.15); guy('off',1480,1130,1.0,look=(-.9,0),hx=-.6,lid=.35,brow=-.1); sheep(1110,930+5*math.sin(t*16),1.0,T,(-1,0) if t<.5 else (1,0))
@shot(at_('j4',None,-.10))
def j4(t,d,T): cu('off',T,lambda:irish(T,-400),1600,1.58,voice='o',t=t,d=d,look=(-.5,0),hx=-.3,lid=.2,brow=.9,grin=.5,L=(-150,-470-30*over(t)),props=lambda:(fi(cv((-220,-560,1),(-110,-560,1),(-126,-490),(-204,-490)),WHT),pk.c.drawPath(el(-104,-532,18,18),ST(WHT,9)),fi(el(-165,-486,76,12),WHT),[line([(-190+i*34,-580),(-180+i*34,-610-10*math.sin(T*5+i)),(-190+i*34,-640)],WHT,6) for i in range(2)]))
@shot(at_('j5',None,-.08))
def j5(t,d,T):
    burst(960,600,(92,142,76),(112,162,92),20,T*.1); p=at_('j5','permission',-.25)-T+t; c=at_('j5','cookies',-.45)-T+t
    with cam(960,540,1.02,0,bump(t-c,6),T): guy('doug',960,1380,1.45,look=(0,.5) if t<c else (0,0),lid=.2,brow=.9,grin=0 if t<c else 1,L=(-230,-420),R_=(230,-420) if t<c else (190,-700),props=lambda:[fi(cv((-70,-400),(-130,-360),(-120,-300),(-76,-330)),CR) if t>.25 else 0,fi(cv((70,-400),(130,-360),(120,-300),(76,-330)),CR) if t>p else 0,(fi(rr(130,-900,140,180,8),TEAL),fi(rr(130,-850,140,64),CR),tx('FIGS',200,-800,46,INK,'bowl')) if t>c else 0])
    for i,(s,a) in enumerate((('PASSPORT',.2),('PERMISSION',p))): 
        if t>a: tag('NO '+s,t-a,400 if i==0 else 1500,300,54,CR,BRICK)
@shot(at_('j6',None,-.12))
def j6(t,d,T): cu('off',T,lambda:irish(T,-400),1600,1.62,voice='o',t=t,d=d,look=(.2,-.6),hy=-.2,lid=.1,brow=1,R_=(120,-900),br=70,hatup=46*over(t),L=(-170,-290))
def embassy(T):
    flat((96,64,72)); [fi(rr(-900+i*300,-300,150,1200),(108,72,80)) for i in range(14)]; fi(rr(-900,830,3800,900),(66,42,46)); fi(rr(690,110,540,400,8),MUS); fi(rr(716,136,488,348),(60,92,110)); ground_=0; fi(pg((716,484),(900,300),(1040,484)),(84,120,126)); fi(pg((960,484),(1100,340),(1204,484)),(74,108,116)); [fi(rr(a,0,130,900),(160,62,52)) for a in(-20,1810)]
def duo2(t,d,T,z=1.,x=960,y=540,c={},m={}):
    with cam(x,y,z): embassy(T); guy('minr',1440,1230,1.12,**{**dict(legs=False,look=(-.9,0),hx=-.5,lid=.35,brow=-.2,L=(-150,-520),R_=(120,-520)),**m}); desk(1400,1080,820,(112,60,46)); guy('doug',520,1090,1.1,**{**dict(look=(.9,-.1),hx=.6,lid=.2,grin=.5,L=(-130,-330),R_=(140,-330)),**c})
@shot(at_('k1',None,-.10))
def k1(t,d,T): u=eo(t/.5); duo2(t,d,T,1.03,c=dict(rot=-3*(1-u)),m=dict(lid=.25)); 
@shot(at_('k2',None,-.10))
def k2(t,d,T): cu('minr',T,lambda:embassy(T),1650,1.55,voice='m',t=t,d=d,look=(-.5,0),hx=-.3,lid=.35,brow=.2)
@shot(at_('k3',None,-.12))
def k3(t,d,T): cu('doug',T,plain((150,92,84)),1480,1.6,voice='c',t=t,d=d,look=(.4,0),hx=.2,lid=.3,brow=.8,grin=.5)
@shot(at_('k4',None,-.08))
def k4(t,d,T): duo2(t,d,T,1.15,1020,520,m=dict(talk=M('m',T),brow=-.7,R_=(-260,-560),br=60,lid=.2,rot=-4),c=dict(grin=.6))
@shot(at_('k4','see',-.25))
def k4b(t,d,T): cu('minr',T,plain((150,92,84)),1760,1.85,voice='m',t=t,d=d,look=(-.3,0),lid=.25,brow=-.9)
@shot(at_('k5',None,-.12))
def k5(t,d,T): cu('doug',T,plain((170,108,92)),1500,1.72,voice='c',t=t,d=d,look=(.3,0),lid=.3,brow=.9,grin=.9)
@shot(at_('k6',None,-.10))
def k6(t,d,T): cu('minr',T,plain((150,92,84)),1820,2.0,voice='m',t=t,d=d,look=(-.2,0),lid=.5,lidb=.15,brow=-.5)
@shot(at_('k7',None,-.12))
def k7(t,d,T): cu('doug',T,dbg(MUS,(248,200,96),T),1560,1.85,voice='c',t=t,d=d,look=(0,0),lid=.3,brow=.3,grin=1,hx=.0)
# ================================================================= PUNISHMENT
@shot(at_('l1',None,-.10))
def l1(t,d,T):
    w=at_('l1','with',-.1)-T+t; office(T); y=-700+lerp(0,1900,ei(t/d))
    with cam(960,540,1.02): fi(rr(560,60,800,1400),INK,.25); fi(rr(540,40,800,1400),CR); tx('TELEGRAM',940,190,110,BRICK,'bowl'); k=pk.c; k.save(); k.clipRect(R(540,230,800,860)); o=-1600*ei((t-.5)/max(.4,d-.5)); [(fi(rr(600,270+i*54+o,680-(i*97%260),20,4),(150,140,130)),fi(rr(560,268+i*54+o,24,24,4),BRICK)) for i in range(60)]; k.restore()
@shot(at_('l1','it',-.10) if any(z[3]=='l1' and z[0].lower().startswith("it") for z in WD_) else at_('l1','600',-.3))
def l1b(t,d,T):
    """it keeps coming"""
    irish(T,-200); n=at_('l1','words',-.5)-T+t
    with cam(960,560,1.06): 
        guy('off',1500,1230,1.0,look=(-.5,.8),hx=-.3,lid=0,brow=1,L=(-190,-560),R_=(150,-560)); u=eo(t/.9); p=skia.Path(); p.moveTo(1270,560); p.cubicTo(1200,900,1000,980,900-200*u,960); p.cubicTo(700-300*u,940,500-400*u,800,300-700*u,1000); pk.c.drawPath(p,ST(INK,150,.2,0)); pk.c.drawPath(p,ST(CR,136,1,0)); pk.c.drawPath(p,ST((190,178,150),8,1,0)); guy('doug',700,1180,1.0,look=(0,.8),brow=.9,lid=.1,hy=.3,sq=.0); sheep(330,880,1,T,(1,.5))
    big('600 WORDS',960,130,150,t-.15,BRICK,CR)
@shot(at_('l2',None,-.10))
def l2(t,d,T):
    grad((40,34,58),(96,64,84)); fi(pg((700,-50),(1220,-50),(1600,1080),(320,1080)),(255,236,180),.14); 
    with cam(960,540,1.0+.06*t): guy('insp',960,1420,1.45,look=(0,.2),lid=.4,brow=-1,R_=(260,-900-60*math.sin(min(1,t/.9)*1.57)),L=(-170,-450),props=lambda:(fi(rr(232,-1110-60*math.sin(min(1,t/.9)*1.57),30,200,8),LED),fi(rr(150,-1180-60*math.sin(min(1,t/.9)*1.57),190,110,16),(150,92,52))))
@shot(at_('l3',None,-.10))
def l3(t,d,T):
    f=at_('l3','for',-.06)-T+t
    if t<f: burst(960,540,BRICK,(228,106,78),22,T*.4); big('BANNED',960,110,210,t,CR); 
    else: flat((206,196,160))
    with cam(960,540,1+.05*t,0,6*(t<f),T): guy('insp',960,1790 if t<f else 1500,1.5 if t<f else 1.3,look=(0,0) if t<f+.6 else (.9,0),lid=.1 if t<f else .4,brow=-1 if t<f else .6,talk=M('i',T),grin=.5*(t<f),R_=(280,-880) if t<f else (150,-450),L=(-280,-880) if t<f else (-150,-450))
    t>f and big('2 weeks',1500,300,90,t-f,INK,CR,4)
@shot(at_('l4',None,-.08))
def l4(t,d,T):
    grad(SKY,SK2,0,600); clouds(T,40,5,7,40,260); sea(660,T)
    with cam(960,560,1.05): 
        with at(960,980+10*math.sin(t*2),1): fi(cv((-1100,-240,1),(1100,-240,1),(1100,300,1),(-1100,300,1)),WHT); fi(rr(-1100,-250,2200,26),BRICK); [pk.c.drawLine(-1000+i*200,-250,-1000+i*200,-400,ST(WHT,12)) for i in range(11)]; pk.c.drawLine(-1100,-400,1100,-400,ST(WHT,12)); fi(pg((-330,-60),(-250,-60),(-60,-250),(-130,-260)),LED); fi(pg((-120,-250),(-60,-250),(60,-430),(0,-440)),(206,150,88))
        guy('doug',900,1130,1.0,rot=-24,look=(0,-.3),lid=.75,grin=.9,L=(-170,-460),R_=(190,-640),sit=True,props=lambda:fi(rr(170,-740,50,90,10),MUS)); [fi(rr(1330,500+10*math.sin(t*2),300,250,40),BRICK),fi(rr(1330,540+10*math.sin(t*2),300,50),INK)] 
@shot(at_('l4','ban',-.20) if any(z[3]=='l4' and z[0].lower().startswith('ban') for z in WD_) else at_('l4','ends',-.35))
def l4b(t,d,T):
    flat((188,214,196)); n=min(14,int(eo(t/1.1)*14.99)); 
    with cam(960,540,1.03): fi(rr(560,150,800,800,16),INK,.25); fi(rr(540,130,800,800,16),CR); fi(rr(540,130,800,170,16),BRICK); tx('DAYS LEFT',940,250,110,CR,'bowl'); tx(str(14-n),940,800,460,INK if n<14 else TEAL,'bowl')
    n==14 and [fi(rr((i*173%1920),(i*97+(t-1)*900*(1+.3*(i%3)))%1180-60,26,14,2),[BRICK,MUS,TEAL][i%3]) for i in range(50)]
def nyc(T):
    grad(SKY,(250,226,190)); [ (fi(rr(-60+i*230,160+(i*71%240),200,1000),[(150,120,110),(176,142,120),(128,112,118)][i%3]),[fi(rr(-40+i*230+(j%4)*44,200+(i*71%240)+(j//4)*70,24,40),(238,206,140) if (i+j)%3 else (90,80,92)) for j in range(28)]) for i in range(9)]
def confetti(T,n=130): [fi(rr((i*173+60*math.sin(T*2+i))%1980-30,(i*97+T*340*(1+.4*(i%3)))%1200-60,26 if i%2 else 14,11,2),[CR,WHT,MUS,BRICK,TEA2][i%5]) for i in range(n)]
def crowd(T,y=1120,n=11,s=.62,look=(0,-.6),j=1.): [guy(('rep','mgr','lind','off')[i%4] if 0 else ('rep','mgr')[i%2],80+i*180,y-abs(math.sin(T*9+i*1.3))*46*j,s,look=look,talk=.6*abs(math.sin(T*8+i)),grin=1,L=(-170,-800-60*math.sin(T*12+i)),R_=(170,-800+60*math.sin(T*11+i)),legs=False) for i in range(n)]
@shot(at_('l5',None,-.10))
def l5(t,d,T):
    with cam(960,520,1.08,0,3,T): nyc(T); fi(rr(360,760,1200,200,60),INK); fi(rr(360,760,1200,70,40),BRICK); guy('doug',960,1160,1.02,look=(0,0),grin=1,brow=.8,L=(-270,-700+60*math.sin(t*14)),R_=(270,-700-60*math.sin(t*14)),legs=False); fi(rr(360,820,1200,140,40),BRICK); [ci(a,970,76,INK) for a in(600,1320)]; crowd(T,1400,11,.7)
    confetti(T)
@shot(at_('l6',None,-.08))
def l6(t,d,T):
    l=at_('l6','lindbergh',-.45)-T+t; flat((188,214,196)); u=eo((t-.1)/.6); v=eo((t-l)/.35) if t>l else 0; k=pk.c
    with cam(960,540,1.03,0,bump(t-.5,8),T):
        fi(rr(0,960,1920,200),(122,160,140)); fi(rr(440,960-480*u,420,480*u,10),BRICK); fi(rr(1100,960-390*v,420,390*v,10),GRY); guy('doug',650,960-480*u,.5,grin=1,L=(-250,-820),R_=(250,-820),brow=.6); v>0 and guy('lind',1310,960-390*v,.46,look=(-.9,-.2),hx=-.6,lid=.35,brow=-.6); tx('DOUG',650,900,90,CR,'bowl') if u>.5 else 0; tx('LINDBERGH',1310,900,58,CR,'bowl') if v>.6 else 0
@shot(at_('l7',None,-.08))
def l7(t,d,T):
    c=at_('l7','mostly',-.02)-T+t; burst(960,600,TEAL,TEA2,22,T*.2); 
    with cam(960,540,1.03,0,bump((t-c)%.12,6)*(t>c)*(t<c+1.1),T):
        guy('doug',960,1230,1.15,look=(0,-.9) if t<c+.2 else (0,0),lid=0 if t<c+.5 else .4,brow=.8 if t<c+.5 else .1,L=(-230,-560),R_=(230,-560),grin=.6 if t<c else 0)
        if t>c:
            for i in range(26):
                f=(t-c-i*.035)/.3
                if f>0: x=960+((i*197)%1000-500)*(1-.35*(i//9)/3); y1=1010-(i//9)*120-(i%3)*18; y=lerp(-150,y1,min(1,f)**2); ci(x,y,70,(176,132,62)); ci(x,y,56,CR); pk.c.save(); pk.c.translate(x,y); pk.c.rotate(i*47+T*60*(i%2)); fi(pg((-9,0),(9,0),(0,-44)),BRICK); fi(pg((-9,0),(9,0),(0,44)),INK); pk.c.restore()
@shot(at_('l8',None,-.08))
def l8(t,d,T):
    burst(960,540,(98,58,92),(122,78,114),20,-T*.3); 
    with cam(960,540,1.02+.05*t/d): fi(rr(780,-100,360,400),LED); fi(rr(780,800,360,400),LED); ci(960,540,340,MUS); ci(960,540,290,CR); [tx(str(12 if i==0 else 12-i),960-math.sin(-i*math.pi/6)*225*1,540-math.cos(i*math.pi/6)*225+22,58,INK,'bowl') for i in range(12)]; pk.c.save(); pk.c.translate(960,540); pk.c.rotate(-t*420); fi(rr(-9,-210,18,230,8),INK); pk.c.rotate(t*360); fi(rr(-12,-140,24,160,8),BRICK); pk.c.restore(); ci(960,540,22,INK)
    with at(1450,300,over(t-.3),0): pk.c.drawArc(R(-110,-110,220,220),-30,-250,False,ST(CR,26)); fi(pg((-130,70),(-60,110),(-60,30)) if 0 else pg((60,-110),(150,-70),(70,-10)),CR)
@shot(at_('l9',None,-.08))
def l9(t,d,T):
    m=at_('l9','money',-.15)-T+t; flat((40,30,44)); k=pk.c; fl=1+.02*math.sin(t*50)
    with cam(960,540,1.03+.03*t/d): fi(rr(330,90,1260,720,12),(236,228,206)); k.save(); k.clipPath(rr(330,90,1260,720),True); burst(960,520,(206,200,184),(224,218,200),18,T*.1); guy('doug',960,1060,1.1,look=(.5,-.3),hx=.4,lid=.3,grin=.9,brow=.5,R_=(150,-640),L=(-150,-330)); k.restore(); fi(rr(330,90,1260,720,12),(255,240,200),.10*fl); [ci(200+i*150,1010+(i%2)*26,70,(22,16,28)) for i in range(12)]; tag('THE FLYING IRISHMAN',t-.25,960,880,56,BRICK,CR)
    if t>m: [fi(rr((i*211%1900),(i*131+(t-m)*900*(1+.3*(i%3)))%1300-160,110,54,6),(122,160,110)) or tx('$',(i*211%1900)+55,(i*131+(t-m)*900*(1+.3*(i%3)))%1300-160+42,40,CR,'bowl') for i in range(26)]
# ================================================================= THE QUESTION
def mics(T,y=900): [(pk.c.drawLine(a,1200,b,y+20,ST(INK,18)),fi(rr(b-34,y-90,68,120,32),GRY),[fi(rr(b-30,y-70+i*24,60,6),INK) for i in range(4)]) for a,b in((500,690),(760,850),(1180,1070),(1430,1230))]
@shot(at_('m1',None,-.10))
def m1(t,d,T):
    flat((128,112,118)); [ci((i*331+120)%1900,300+(i*97%300),150*max(0,math.sin(T*9+i*2)),WHT,.7) for i in range(6)]
    with cam(960,540,1.02+.05*t/d): guy('doug',960,1330,1.3,look=(-.6 if int(t*2)%2 else .6,0),grin=.7,brow=.5,lid=.15); [guy('rep',180+i*520,1340,1.,look=(0,-.8),talk=.5*abs(math.sin(T*9+i)),brow=.6,R_=(150,-800)) for i in range(4)]; mics(T,860)
@shot(at_('m2',None,-.10))
def m2(t,d,T): cu('rep',T,plain((128,112,118)),1440,1.55,voice='r',t=t,d=d,look=(0,0),lid=.25,brow=-.4,grin=.3,R_=(110,-500),props=lambda:(fi(rr(86,-640,48,110,22),INK)))
@shot(at_('m3',None,-.10))
def m3(t,d,T): cu('doug',T,plain((188,214,196)),1500,1.66,voice='c',t=t,d=d,look=(0,0) if t<1.1 else (.6,-.3),lid=.2,brow=.8,grin=.6)
@shot(at_('m4',None,-.09))
def m4(t,d,T): cu('rep',T,plain((150,128,96)),1480,1.7,voice='r',t=t,d=d,look=(0,0),lid=.3,brow=-.7); tag('LATER',t,300,150,80,MUS)
@shot(at_('m5',None,-.09))
def m5(t,d,T): cu('doug',T,plain((226,190,150)),1540,1.8,voice='c',t=t,d=d,look=(0,0),lid=.3,brow=.5,grin=.5); tag('LATER',9,300,150,80,MUS)
@shot(at_('m6',None,-.09))
def m6(t,d,T): cu('rep',T,plain((190,120,96)),1540,1.9,voice='r',t=t,d=d,look=(0,0),lid=.35,brow=-1); tag('MUCH LATER',t,360,150,80,MUS)
@shot(at_('m7',None,-.10))
def m7(t,d,T): cu('old',T,plain((150,178,170)),1560,1.85,voice='k',t=t,d=d,look=(0,0),lid=.4,brow=.5,grin=.6); tag('MUCH LATER',9,360,150,80,MUS)
@shot(at_('m8',None,-.10))
def m8(t,d,T):
    grad((244,190,150),(252,226,190),0,800); ci(1400,460,150,(255,240,206)); ground(820,(196,140,92),12); [tree(200+i*330,850+(i%2)*40,1.1,(110,132,70)) for i in range(6) if i!=2]; [ci(200+i*330+j*36-40,850-250+(j*53%90),14,(240,140,50)) for i in range(6) if i!=2 for j in range(4)]
    with cam(960,560,1.05+.04*t/d): guy('old',900,1080,1.08,look=(0,0) if t<1.3 else (.8,-.4),lid=.35,grin=.5+.4*(t>1.3),brow=.4,L=(-130,-330),R_=(130,-330))
# ================================================================= 1988
def party(T,x=0):
    flat((96,120,150)); [fi(rr(-900+i*220,-300,14,1200),(84,106,136)) for i in range(18)]; fi(rr(-900,820,3800,900),(176,170,160)); 
    p=skia.Path(); p.moveTo(-400,120); p.quadTo(500,330,1000,140); p.quadTo(1500,330,2400,110); pk.c.drawPath(p,ST(CR,8)); [fi(pg((-360+i*120-34,(150+90*abs(math.sin((i-.2)*.62)))),(-360+i*120+34,150+90*abs(math.sin((i-.2)*.62))),(-360+i*120,230+90*abs(math.sin((i-.2)*.62)))),[BRICK,MUS,TEA2][i%3]) for i in range(23)]
@shot(at_('p1',None,-.10))
def p1(t,d,T):
    u=eo(t/1.0); 
    with cam(960,560,1.03+.03*t/d): party(T); sunshine(-500+1460*u,930,1.02,0,T,0,(1,0),.45 if t<1.2 else .1,.3,smile=.6); [ci(200+i*300,400-20*math.sin(t*3+i),46,[BRICK,MUS,TEA2][i%3]) for i in range(6)]
    tag('1988',t-.15,300,160,110,MUS)
@shot(at_('p1','doug',-.10))
def p1b(t,d,T): cu('old',T,lambda:party(T),1480,1.58,t=t,d=d,look=(.8,0) if t>.6 else (0,0),hx=.3*(t>.6),lid=.35,grin=.8,brow=.5,R_=(200,-560),L=(-130,-330),props=lambda:(fi(rr(140,-600,120,12,6),WHT),fi(pg((156,-600),(246,-600),(242,-670),(162,-670)),ROSE),fi(rr(156,-676,90,16,6),WHT),fi(rr(197,-712,8,38),MUS)))
@shot(at_('p2',None,-.08))
def p2(t,d,T):
    g=at_('p2','guards',-.12)-T+t; u=over(t-g) if t>g else 0; v=over(t-g-.14) if t>g+.14 else 0
    with cam(960,560,1.04,0,max(bump(t-g-.08,10),bump(t-g-.22,10)),T): party(T); sunshine(960,930,1.02,0,T,0,(-1,-.1) if t<g+.3 else (1,0),.15,.8,smile=-.2); t>g and guy('grd',330,1070-(1-min(1,u))*900,.86,look=(0,0),brow=-.6,L=(60,-540),R_=(-60,-500),bl=-60,br=60,sq=.14*wob(t-g-.1,4,7)); t>g+.14 and guy('grd',1620,1070-(1-min(1,v))*900,.86,look=(0,0),brow=-.6,L=(60,-540),R_=(-60,-500),bl=-60,br=60,sq=.14*wob(t-g-.24,4,7))
@shot(at_('p3',None,-.10))
def p3(t,d,T):
    """an eighty-one-year-old man on tiptoe"""
    s=t*8; x=480+360*cl(t/1.7); st=t>1.75
    with cam(960,580,1.06): party(T); sunshine(1380,940,1.02,0,T,0,(-1,0),.1,.7,smile=.8); guy('grd',1700,1070,.86,look=(-.9,0),hx=0 if not st else -.7,brow=-.6,L=(60,-540),R_=(-60,-500),bl=-60,br=60); guy('old',x,1060-(abs(math.sin(s))*30 if not st else 0),.98,look=(.9,0) if not st else (.9,-.3),hx=.6,lid=.1,grin=.5 if not st else .1,brow=.9,step=math.sin(s)*.8*(not st),L=(-60,-560),R_=(150,-560),bl=-40,br=40,rot=6*math.sin(s)*(not st),sq=-.05)
@shot(at_('p4',None,-.12))
def p4(t,d,T): cu('grd',T,lambda:party(T),1560,1.55,voice='g',t=t,d=d,look=(0,0),brow=-.5 if t<.6 else .7,L=(60,-540),R_=(-60,-500),bl=-60,br=60,tilt=-5*over(t-.4))
@shot(at_('p5',None,-.34))
def p5(t,d,T):
    v=e_('p5')-T+t; w=t>v+.42; party(T)
    with cam(960,540,1+.07*t): guy('old',960,1610,1.74,look=(0,0) if not w else (-.7,0),lid=.25 if not w else .55,grin=1 if t>.3 else .2,brow=.6,talk=M('k',T))
@shot(e_('p5',1.05))
def p6(t,d,T):
    """and the plane winks"""
    f=max(0,t-.45); party(T)
    with cam(1150,560,1.5+.04*t,0,3*(f>0),T): sunshine(900,860,1.1,1.0*math.sin(t*40)*(f>0),T,min(1,f*1.5) if f>0 else 0,(1,0) if t>.3 else (-.6,0),.1 if t<.45 or t>.7 else .95,.3,smile=1,puff=1 if f>.1 else 0)
    f>.45 and big('THE END?',640,210,170,f-.45,MUS)
SH.sort(key=lambda q:q[0])
exec(open(V+'caps.py').read()); CAP=caps()
DIG=[('nineteen thirty-eight','1938'),('nineteen thirty-five','1935'),('nineteen twenty-seven','1927'),('Three hundred and ten dollars','$310'),('Twenty-seven','27'),('July seventeenth','July 17th'),('Five fifteen','5:15'),('twenty-six','26'),('twenty-eight','28'),('thirteen minutes','13 minutes'),('six hundred','600'),('thirty years','30 years'),('twenty years','20 years'),('eighty-one','81'),('Fifty years','50 years')]
for q_ in CAP:
    for a_,b_ in DIG: q_[2]=q_[2].replace(a_,b_)
pass; CC=dict(n=WHT,c=MUS,k=MUS,i=(255,170,150),b=(170,220,255),o=(170,235,150),m=(230,190,240),r=(255,214,170),g=(190,210,255))
def captions(T):
    for a,b,s,w,_ in CAP:
        if a-.03<=T<b-.03:
            s=s.rstrip('.,'); z=min(58,fit(s,1500,'bowl')); m=tw(s,z,'bowl'); u=.86+.14*over((T-a+.03)*1.8); k=pk.c
            with at(960,1030,u): f=F('bowl',z); k.drawString(s,-m/2+3,5,f,ST(INK,15)); k.drawString(s,-m/2,0,f,ST(INK,14)); k.drawString(s,-m/2,0,f,P(CC[w]))
# print look: paper grain and a halftone shade in the corners
_n=np.random.default_rng(1); TX=cv2.GaussianBlur(_n.normal(0,1,(H,W)).astype(np.float32),(0,0),1.0); TX=1+TX/TX.std()*.014
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=8.; c1,c2=(xx+yy)/1.4142,(xx-yy)/1.4142; dots=(np.cos(c1*2*np.pi/g)+np.cos(c2*2*np.pi/g))/4+.5; vg=np.clip((((xx/W-.5)**2)*1.9+((yy/H-.5)**2)*1.5)*1.5-.30,0,1); HT=1-.13*(np.clip((vg*1.25-dots)*5+.5,0,1)*(vg>0))
TX=np.clip((TX*HT)[...,None]*252,0,256).astype(np.uint16)
BUF=np.zeros((H,W,4),np.uint8); SF=skia.Surface(BUF)
def raw(T,cap=True):
    i=max(j for j,(a,f) in enumerate(SH) if a<=T+1e-6); a,f=SH[i]; kit.CLK[0]=T; base.CLK[0]=T; d=(SH[i+1][0] if i+1<len(SH) else END)-a; k=SF.getCanvas(); pk.setc(k); k.resetMatrix(); k.save(); k.clear(skia.Color(*map(int,CR))); f(T-a,d,T); k.restore(); cap and captions(T); SF.flushAndSubmit(); return np.minimum(255,(BUF[...,2::-1].astype(np.uint16)*TX)>>8).astype(np.uint8)
if __name__=='__main__':
    import subprocess
    if sys.argv[1]=='len': print(END,len(SH)); print('  '.join(f"{f.__name__} {(SH[i+1][0] if i+1<len(SH) else END)-a:.2f}" for i,(a,f) in enumerate(SH)))
    elif sys.argv[1]=='sheet':
        I=[]; n=int(sys.argv[3]); on=sys.argv[4:]
        for i,(a,f) in enumerate(SH):
            if on and f.__name__ not in on: continue
            d=(SH[i+1][0] if i+1<len(SH) else END)-a
            for q in range(n): im=cv2.resize(raw(a+d*(q+.55)/n),(384,216),interpolation=3); cv2.putText(im,f.__name__,(4,14),0,.45,(0,0,255),1); I.append(im)
        while len(I)%5: I.append(I[0]*0)
        Rw=[np.hstack(I[k:k+5]) for k in range(0,len(I),5)]; [cv2.imwrite(sys.argv[2].replace('.jpg',f'{k//8}.jpg'),np.vstack(Rw[k:k+8])) for k in range(0,len(Rw),8)]; print(len(I))
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf',sys.argv[5] if len(sys.argv)>5 else '16','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(a,min(b,int(END*24))): p.stdin.write(raw(i/24+1e-4).tobytes())
        p.stdin.close(); p.wait()
