"""The Captain of Koepenick: the shots"""
import sys; sys.path[:0]=['/home/claude/ink','/home/claude/ink/coat']
from props import *; import geo
S=Show('/home/claude/ink/coat'); at_=S.at; shot=S.shot
def say(tx,x,y,t,a=0.,b=99,z=None,tail=(0,70),col=WH):
    if not a<=t<b: return
    def g():
        k=back((t-a)/.2); L=tx.split('|'); q=z or X(78,76); n=len(L); w=max(F('head',q).measureText(l) for l in L); xx=cl(x,w/2+X(50,74),G.W-w/2-X(50,90))
        abs(tail[0])>15 and line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],15,(36,22,40)); abs(tail[0])>15 and line([(x+tail[0]*.35,y+30+tail[1]*.2),(x+tail[0],y+22+tail[1])],7,WH); [big(l,xx,y-(n-1-i)*q*1.02,q,col,q*.13,0,k) for i,l in enumerate(L)]
    S.over.append(g)
def ecu(kind,xw,xt,dy=0,s=1.,**k): man(kind,X(xw,xt),X(1615,2290)+dy,X(1.36,1.46)*s,S.now,legs=G.H>G.W,**k)
def ff(kind,xw,xt,sw=.86,st=.84,yw=1050,yt=1590,sh=True,**k): x,y,s=X(xw,xt),X(yw,yt),X(sw*.84,st); sh and shadow(x,y,190*s); man(kind,x,y,s,S.now,**k)
def tp(): return S.talk(S.now)
def rel(k,w=None,o=0.): return at_(k,w,o)-S.T0
def nth(k,w,n,o=-.1): return [tt for q,tt in S.K[k] if q.lower().startswith(w)][n]-S.T0+o
def pop(t,a): return max(.02,back((t-a)/.22)) if t>a else 0.
def shake(t,a,m=22,w=60,d=9): v=t-a; return m*math.exp(-d*v)*math.sin(v*w) if v>0 else 0
def lab(q,x,y,z,col=WH): S.over.append(lambda:big(q,x,y,z,col,None,0,1.,None,'serif'))
def smoke(x,y,k,u): 0<u<1 and [G.c.drawCircle(x+k*80*math.cos(i*1.05)*(.3+u),y+k*50*math.sin(i*1.05)*(.3+u)-60*u,k*(34+46*u),P((255,250,240),235*(1-u))) for i in range(7)]
FIST=dict(hl=(-70,80),hr=(70,80),pl='fist',pr='fist',al=10,ar=170)
SALT=dict(hr=(150,-262),pr='flat',ar=-150,hl=(-165,250))
STAND=dict(hl=(-165,250),hr=(165,250))
SHRUG=dict(hl=(-215,10),hr=(215,10),al=-150,ar=-30)
GUN=lambda k=1.:dict(hl=(-165,250),hr=(190,90),pr='fist',ar=-60,held=lambda a,b:rifle(b[0]+6,b[1]+210,.86*k,0))
def dg(xw,xt,yw=1050,yt=1600,s=1.,st=1.,sh=True,**k): s=X(s,st); x,y=X(xw,xt),X(yw,yt); sh and shadow(x,y,210*s*(.6 if k.get('sit') else 1)); dax(x,y,s,S.now,**k)
GS=('g1','g2','g3','g4')
def squad(L,T,walk=True,w=1.5,gun=False,**m):
    for i,(k,x,y,s) in enumerate(L): shadow(x,y,170*s); man(k,x,y,s,T+i*.6,yaw=m.get('yaw',.45),walk=(T*w+i*.25) if walk else None,look=m.get('look',(.6,0)),mth=m.get('mth',('flat','smile','flat','flat')[i%4]),**(GUN() if gun else {}))
def gag(t,n,prev,bgn='kt',b=.25,**k):
    """THE RUNNING GAG: a brass counter of questions, and the one dog who has some"""
    S.bg(bgn,z=1.06,x=shake(t,b,9)); m=dict(sit=True,eyes=.7,mth='flat',look=(0,0),brow=-.4); m.update(k); dg(480,430,985,1580,1.62,1.26,**m); qcount(X(1290,540),X(985,930),X(1.62,1.34),n,cl((t-b)/.28) if prev is not None else 1.,prev,S.now)
def boot(x,y,k,r=0):
    with at(x,y,k,r): shp(sm([(-60,-250),(50,-250),(46,-110),(70,-70),(160,-50),(176,0),(-70,0),(-66,-110)]),(110,68,54),8.5,.14,True); shp(rr(-74,-6,256,22,5),(60,40,44),6.5,0); line([(-60,-220),(50,-220)],6,(70,44,40))
def hammer(x,y,k,r=0):
    with at(x,y,k,r): tube([(0,70),(0,-130)],20,WOOD,6.5); shp(rr(-56,-170,112,50,8),(150,160,176),7.5,.14)
def coatman(x,y,k,t):
    """nobody inside"""
    with at(x,y-8*abs(math.sin(t*7)),k,2*math.sin(t*7)): hang(0,-430,1.,t,False,0); capp(0,-560,.95,3*math.sin(t*5)); [shp(sm([(a-30,0),(a-32,-90),(a+20,-90),(a+24,-40),(a+70,-22),(a+70,0)]),(36,34,44),7,.12) for a in(-66+18*math.sin(t*7),46-18*math.sin(t*7))]
def autoc(x,y,k,t=0):
    with at(x,y,k): shp(sm([(-260,-90),(-250,-170),(-120,-180),(-100,-120),(0,-120),(10,-170),(140,-176),(210,-160),(216,-90)]),(200,60,60),9,.12); shp(rr(-250,-240,140,80,20),(110,68,54),8,.1); shp(rr(-60,-210,110,54,16),(110,68,54),8,.1); line([(60,-170),(40,-250)],9); shp(ell(36,-256,40,12),(70,60,76),6,0); shp(ell(214,-150,20,24),GOLD,6,.1); [(shp(ell(a,-62,62,62),(70,60,76),8,0),shp(ell(a,-62,44,44),(240,226,200),5,0),[line([(a,-62),(a+40*math.cos(i*math.pi/4),-62+40*math.sin(i*math.pi/4))],6,(200,60,60)) for i in range(8)]) for a in(-170,150)]
def bagm(a,b,k=1.): TN.MT.BR.sack(b[0],b[1]+150,k,.9,'MARKS') if False else (shp(sm([(b[0]-64*k,b[1]+150*k),(b[0]-76*k,b[1]+80*k),(b[0]-24*k,b[1]+10*k),(b[0]+24*k,b[1]+10*k),(b[0]+76*k,b[1]+80*k),(b[0]+64*k,b[1]+150*k)]),(226,196,140),7.5,.14),text('M',b[0],b[1]+120*k,70*k,(150,90,50),'head'))
_M={}
def mp(n,CFG=((11,51.2,22),(12.5,51.5,13))):
    k=(n,G.W,G.H)
    if k not in _M:
        M=geo.Map(*X(*CFG),G.W,G.H); f=f'/home/claude/ink/cache/coat_geo_{n}_{G.W}.npy'
        if not os.path.exists(f): np.save(f,np.dstack([M.image(),np.full((G.H,G.W),255,np.uint8)]))
        _M[k]=(M,skia.Image.fromarray(np.load(f).copy(),colorType=skia.kRGBA_8888_ColorType))
    return _M[k]
# ------------------------------------------------------------ A
def a0row(T,sal=None):
    L=X([('g2',1000,1030,.74),('g1',1240,1045,.74),('g3',1490,1035,.74),('g4',1735,1045,.74)],[('g2',560,1470,.62),('g1',720,1490,.62),('g3',880,1470,.62)])
    for i,(k,x,y,s) in enumerate(L): shadow(x,y,170*s); man(k,x,y,s,T+i*.6,yaw=-.35,look=(-.7,0),mth=('flat','o','smile','flat')[i],eyes=1.15,blink=False if T<1 else None,**(SALT if sal and T>sal+i*.08 else STAND))
@shot(None)
def a0(t,d,T):
    S.bg('kber',z=1.10+.01*t,x=-20); a0row(T); ff('hpt',470,260,.98,.90,1055,1600,yaw=.5,look=(.7,0),mth='big' if t>.1 else 'flat',talk=0,brow=-.6,hr=(330,-70),pr='point',ar=-6,hl=(-120,60),pl='fist',al=30,blink=False if t<1 else None); S.title('BERLIN, 1906',t,-.3,99,WH,z=X(140,132),y=X(180,400))
@shot('a1','orders',-.15)
def a1b(t,d,T): S.bg('kber',z=1.5,x=-200,blur=4); ecu('hpt',X(820,480),480,dy=X(30,40),yaw=.3,look=(.6,0),mth='grin',brow=-.7,eyes=.95,hr=(290,X(-40,-60)),pr='point',ar=-10,hl=(-200,235)); S.title('FOLLOW ME',t,rel('a1','follow',-.1),99,YEL,z=X(140,160),y=X(190,420),x=X(1430,540),mw=X(860,920))
@shot('a2')
def a2(t,d,T):
    b=rel('a2','why',-.3); S.bg('kber',z=1.4,x=120,blur=3); L=X((('g2',420),('g1',960),('g3',1500)),(('g1',290),('g3',790)))
    for i,(k,x) in enumerate(L): man(k,x,X(1560,2020),X(1.08,1.02),T+i,legs=G.H>G.W,yaw=(.2,0,-.2)[i],look=((.5,0),(0,0),(-.5,0))[i] if t<b else (0,-.3),mth=('flat','smile','flat')[i],eyes=(1.,.8,1.15)[i])
    S.title('NO NAME',t,rel('a2','name',-.1),b,WH,z=X(150,150),y=X(170,400)); S.title('NO REASON',t,b,99,YEL,z=X(150,150),y=X(170,400))
@shot('a2','just',-.3)
def a2b(t,d,T):
    u=t/max(d,.1); S.bg('kber',z=1.14,x=lerp(-60,60,u)); o=60*t; squad(X([('g1',1130+o,1030,.72),('g2',880+o,1040,.72),('g3',620+o,1030,.72),('g4',370+o,1040,.72)],[('g1',560+o,1520,.66),('g3',330+o,1540,.66)]),T); ff('hpt',X(1440,0)+o,820+o*.5,.90,.80,1050,1590,yaw=.5,walk=T*1.5,look=(.5,0),mth='smirk'); dg(90+o,70+o,1050,1640,.55,.52,walk=T*2.4,look=(.6,0),eyes=.8,brow=-.4); S.title('OFF THEY GO',t,.1,99,YEL,z=X(140,136),y=X(180,410))
@shot('a3')
def a3(t,d,T): b=rel('a3','arrested',-.1); S.bg('krat',z=1.06+.02*t,y=X(10,0)); ff('may',X(960,540),540,.80,.78,1040,1560,yaw=0,look=(.6*math.sin(T*4),0),mth='wobble',eyes=1.3,brow=.9,hl=(-215,-190),hr=(215,-190),al=-100,ar=-80,sweat=True); [(shadow(X(xw,xt),X(1050,1580),120),man(k,X(xw,xt),X(1050,1580),X(.68,.70),T+i,yaw=q,look=(q*1.5,0),mth='flat',flip=False,**GUN())) for i,(k,xw,xt,q) in enumerate((('g2',560,190,.35),('g3',1330,870,-.35)))]; S.title('ONE MAYOR',t,b,99,WH,z=X(140,140),y=X(170,370),mw=X(1500,900))
@shot('a3','emptied',-.15)
def a3b(t,d,T): S.bg('kvau',z=1.08); safe(X(1100,590),X(1020,1430),X(1.55,1.45),eo(t/.4),False); dg(430,250,1040,1590,1.05,.86,look=(.9,-.2),eyes=1.3,mth='o',up=.5); S.title('ONE CITY HALL',t,.05,99,YEL,z=X(140,126),y=X(150,410))
@shot('a4')
def a4(t,d,T): b=rel('a4',"isn't",-.1); S.bg('krat',z=1.5,y=-60,blur=5,x=shake(t,b,16)); ecu('hpt',X(960,540),540,dy=X(60,60),yaw=.15,look=(.5,-.3) if t<b else (0,0),mth='smirk' if t<b else 'flat',brow=-.4 if t<b else .4,eyes=.9 if t<b else 1.3,**FIST); S.over.append(lambda:rub(X(960,540),X(870,1300),X(1.05,.98)*lerp(1.9,1.,cl((t-b)/.14)),-7,'NOT A CAPTAIN',(214,50,56)) if t>b else None)
@shot('a4','shoemaker',-.45)
def a4b(t,d,T): S.bg('kshp',z=1.10,blur=2); table_(X(1240,700),X(860,1390),X(760,560),X(300,300)); ff('voi',X(620,330),330,1.06,.92,1050,1590,yaw=.4,look=(.6,.4),mth='smile',hr=(X(290,250),-40+60*abs(math.sin(T*6))),pr='fist',ar=20,elb=-1,hl=(-120,110),pl='fist',al=30,held=lambda a,q:hammer(q[0]+40,q[1]-30,.9,40)); boot(X(1200,730),X(840,1368),X(1.3,1.05)); S.title('A SHOEMAKER',t,.1,99,YEL,z=X(140,136),y=X(180,420),x=X(1330,540),mw=X(1000,920))
@shot('a5',cap=False)
def a5(t,d,T): b=rel('a5','coat',-.2); S.bg('kshp',z=1.5,x=-60,blur=5); ecu('half',X(720,520),540,dy=X(0,30),yaw=.1,look=(0,0),talk=tp(),mth='smirk',up=.6,brow=.3,hl=(-90,70) if t>b else (-225,20),hr=(90,70) if t>b else (225,20),pl='fist' if t>b else 'open',pr='fist' if t>b else 'open',al=20 if t>b else -150,ar=160 if t>b else -30); say('In my|defense,',X(1420,540),X(330,370),t,.02,b,z=X(110,130),tail=X((-210,60),(0,0))); say('the coat|is real.',X(1420,540),X(330,370),t,b,99,z=X(124,140),tail=X((-210,60),(0,0)),col=YEL)
# ------------------------------------------------------------ B
@shot('b1')
def b1(t,d,T): b=rel('b1','fifty-seven',-.25); S.bg('kber',z=1.08,x=-20+8*t); ff('voi',X(760,470),470,1.04,.96,1050,1590,yaw=.2,look=(.2,0) if t<b else (0,0),mth='smile' if t<b else 'flat',up=.3,hl=(-165,250),hr=(190,-200) if t<b else (165,250),ar=-80+14*math.sin(T*9) if t<b else None); dg(1380,800,1050,1600,1.05,.72,flip=True,look=(.7,-.8),eyes=1.1,wag=.6); S.title('WILHELM VOIGT',t,rel('b1','Wilhelm',-.1),b,YEL,z=X(140,118),y=X(170,410)); S.title('AGE 57',t,b,99,WH,z=X(170,170),y=X(180,420))
def tally(t,x,y,k,n=26):
    for i in range(min(n,int(t*13))): g,j=divmod(i,5); ax=x+(g%3)*190*k; ay=y+(g//3)*130*k; line([(ax+j*30*k,ay),(ax+j*30*k+3,ay+84*k)] if j<4 else [(ax-18*k,ay+66*k),(ax+112*k,ay+16*k)],11*k,(244,240,226))
@shot('b2')
def b2(t,d,T): S.bg('kcel',z=1.08); tally(t,X(660,480),X(250,760),X(1.05,1.0)); ff('con',X(420,310),310,1.0,.92,1060,1600,yaw=.2,look=(.5,-.4),mth='flat',brow=.6,eyes=.9,hl=(-165,250)); S.title('20+ YEARS',t,rel('b2','twenty',-.1),99,YEL,z=X(150,150),y=X(160,410))
def fdoc(x,y,k,r,u): 
    with at(x,y,k,r): shp(rr(-180,-240,360,480,6),PAP,8.5,.03); text('PAPERS',0,-150,74,IN,'head'); [line([(-130,-90+i*46),(130-50*(i%2),-90+i*46)],6,(190,176,160)) for i in range(4)]; shp(ell(70,150,56,56),(226,120,110),6,.1); star(70,150,26,(250,214,200),0)
    u>0 and rub(x-10*k,y+40*k,k*.72*lerp(1.8,1,cl(u/.14)),-14,'FAKE',(214,50,56))
@shot('b2','Mostly',-.1)
def b2b(t,d,T): b=rel('b2','faking',-.15); S.bg('kv',z=1.05); [coinst(X(430,300)+a*X(150,130),X(900,1330)+20*abs(a),X(1.3,1.1)*pop(t,.15+.08*i),(4,7,3)[i]) for i,a in enumerate((-1,0,1))]; note(X(430,300),X(600,960),X(1.3,1.1)*pop(t,.3),-8); ff('voi',X(880,540),540,.92,.74,1040,1600,yaw=.1,look=(0,-.9),mth='smile',up=.6,tilt=4,hl=(-165,250),hr=(165,250)); t>b-.25 and fdoc(X(1330,760),X(640,1030),X(1.35,1.02),4,t-b-.15); S.title('STEALING',t,rel('b2','stealing',-.15),b,WH,z=X(150,140),y=X(170,410)); S.title('FAKE PAPERS',t,b,99,YEL,z=X(150,130),y=X(170,410))
@shot('b3')
def b3(t,d,T): S.bg('krod',z=1.08+.02*t,x=-14); ff('voi',X(820,480),480,.92,.86,1040,1560,yaw=-.15,look=(-.3,.5),mth='sad',brow=1.,eyes=.85,tilt=-5,hl=(-165,250),hr=(165,250),pr='fist',ar=90,held=lambda a,q:bagm(a,q,.8) if False else shp(rr(q[0]-70,q[1]+20,140,100,12),(120,80,60),7.5,.12))
@shot('b3','No',-.1)
def b3b(t,d,T):
    S.bg('kb',z=1.05); L=X([(560,560),(1360,560)],[(540,620),(540,1210)]); a=.5*(1+math.sin(T*2.2)); c=rel('b3','job',.35)
    for i,((x,y),q) in enumerate(zip(L,('NO PAPERS','NO JOB'))):
        if t>=(0,rel('b3','job',-.15))[i]: k=X(1.15,1.05)*pop(t,(-.1,rel('b3','job',-.15))[i]); G.c.save(); G.c.translate(x,y); G.c.scale(k,k); shp(rr(-270,-120,540,220,10),PAP,9,.04); text(q,0,22,98,(190,60,60),'head',mw=480); G.c.restore()
    def arr(p,q,bend): m=((p[0]+q[0])/2+bend[0],(p[1]+q[1])/2+bend[1]); line([p,m,q],26); line([p,m,q],13,WH); g=math.atan2(q[1]-m[1],q[0]-m[0]); shp(poly((q[0]+30*math.cos(g),q[1]+30*math.sin(g)),(q[0]+46*math.cos(g+2.3),q[1]+46*math.sin(g+2.3)),(q[0]+46*math.cos(g-2.3),q[1]+46*math.sin(g-2.3))),WH,8,0)
    if t>c: arr(*X(((700,400),(1230,400),(0,-130)),((860,700),(860,1080),(70,0))))
    if t>c+.7: arr(*X(((1230,710),(700,710),(0,130)),((220,1130),(220,750),(-70,0))))
@shot('b3','police',-.35)
def b3c(t,d,T): S.bg('krod',z=1.10,x=20); ff('pol',X(480,300),280,.92,.80,1040,1570,yaw=.4,look=(.7,0),mth='flat',brow=-.3,hr=(320,-60),pr='point',ar=-6,hl=(-170,90),pl='fist',al=20); x=lerp(X(1050,700),X(1420,830),t/max(d,.1)); ff('voi',x,x,.84,.70,1030,1540,yaw=.45,look=(.4,.7),mth='sad',brow=.9,walk=T*.9,lean=5,hr=(120,230),pr='fist',ar=90,held=lambda a,q:shp(rr(q[0]-70,q[1]+20,140,100,12),(120,80,60),7.5,.12))
@shot('b4')
def b4(t,d,T): S.bg('kber',z=1.5,x=100,blur=5); ecu('voi',X(960,540),540,dy=X(40,40),yaw=lerp(-.4,.45,eio((t-.3)/.9)),look=(lerp(-.9,.9,eio((t-.3)/.9)),0),mth='o' if t>.9 else 'flat',eyes=1.25 if t>.9 else 1.,up=.7 if t>.9 else 0,hl=(-200,235),hr=(200,235)); S.title('WAIT A SECOND',t,rel('b4','noticed',-.1),99,YEL,z=X(130,126),y=X(150,390)) if G.H>G.W else S.title('WAIT...',t,rel('b4','noticed',-.1),99,YEL,z=150,y=400,x=1560)
@shot('b4','When',-.1)
def b4b(t,d,T):
    u=t/max(d,.1); S.bg('kber',z=1.10,x=10); x=lerp(X(800,430),X(1080,620),u); [ff(k,xw,xt,.84,.74,1050,1590,yaw=q,look=(q*1.6,-.2),mth='smile',eyes=1.1,**SALT) for k,xw,xt,q in(('gent',330,140,.3),('lad',1560,930,-.3))]; shadow(x,X(1030,1560),150); coatman(x,X(1030,1560),X(1.02,1.16),T); S.title('NOBODY INSIDE',t,rel('b4','stop',-.1),99,YEL,z=X(140,122),y=X(160,390))
@shot('b5')
def b5(t,d,T): S.bg('kshp',z=1.06); ff('frau',X(1330,790),800,.94,.82,1050,1590,yaw=-.35,look=(-.7,0),mth='grin',hl=(-215,10),al=-150); ff('voi',X(620,330),320,1.0,.90,1050,1590,yaw=.4,look=(.8*math.sin(T*3),-.5),mth='smile',up=.5,hr=(190,-110),pr='point',ar=-60); S.title('USED CLOTHES',t,rel('b5','secondhand',-.1),99,WH,z=X(140,124),y=X(920,1320) if False else X(170,410))
@shot('b5','gets',-.15)
def b5b(t,d,T): b=rel('b5','cap',-.15); S.bg('kg',z=1.05,x=shake(t,b,8)); hang(X(700,540),X(430,770)-X(500,700)*(1-eo(t/.3)),X(1.42,1.45),T,False,.6); t>b and capp(X(1380,540),X(620,560)-400*(1-back((t-b)/.25)),X(1.5,1.15),-6); S.title('ONE COAT',t,.1,b,WH,z=X(150,160),x=X(1370,540),y=X(560,420),mw=X(760,900)); S.title('ONE CAP',t,b,99,YEL,z=X(150,160),x=X(1380,540),y=X(330,350),mw=X(760,900))
@shot('b5','piece',-.2)
def b5c(t,d,T):
    b=rel('b5','captain',-.2); S.bg('kshp',z=1.14,blur=2); t<b and ff('half',X(960,540),540,1.06,1.02,1060,1600,yaw=.1*math.sin(T*3),look=(0,-.9),mth='flat',hl=(-60,-40+10*math.sin(T*9)),hr=(60,-40),al=-20,ar=200,elb=-1,pl='fist',pr='fist')
    t<b and capp(X(960,540),X(120,520)+X(60,70)*t,X(.96,1.08),6*math.sin(T*4)); t>=b and ff('hpt',X(960,540),540,1.06,1.02,1060,1600,yaw=.1,look=(0,0),mth='smirk',brow=-.4,**SALT); smoke(X(960,540),X(560,1000),X(5,5),cl((t-b+.05)/.5)); t>b and [star(X(960,540)+X(480,400)*math.cos(i*1.05+T*.4),X(560,1000)+X(330,420)*math.sin(i*1.05+T*.4),34,WH,6) for i in range(6)]; S.title('ONE CAPTAIN',t,b,99,YEL,z=X(130,134),y=X(960,1330))
@shot('b6',cap=False)
def b6(t,d,T): S.bg('kshp',z=1.5,x=50,blur=5); ecu('hpt',X(700,500),540,dy=X(60,60),yaw=.35 if t<.8 else .05,look=(.7,.6) if t<.8 else (0,0),talk=tp(),mth='smirk',up=.5,hl=(-90,50),hr=(90,50),pl='fist',pr='fist',al=20,ar=160); say('Not bad, for|a used coat.',X(1430,540),X(330,370),t,.03,z=X(104,128),tail=X((-210,60),(0,0)))
@shot('b7')
def b7(t,d,T): b=rel('b7','question',-.5); S.bg('krat',z=1.06+.03*t); ff('hpt',X(620,380),380,.92,.84,1050,1590,yaw=.45,look=(.6,-.6),mth='flat',hl=(-165,250),hr=(165,250)); S.title('HOW FAR?',t,rel('b7','far',-.1),99,YEL,z=X(170,170),y=X(200,420),x=X(1330,540) if False else None)
@shot('b7','somebody',-.15)
def b7b(t,d,T): gag(t,0,None,'kt',look=(.9,-.2),eyes=1.,brow=0.)
# ------------------------------------------------------------ C
@shot('c1')
def c1(t,d,T): b=rel('c1','soldiers',-.3); S.bg('kber',z=1.10,x=-30+10*t); o=90*min(t,b); squad(X([('g1',700+o*.6,1030,.74),('g2',450+o*.6,1040,.74),('g3',200+o*.6,1030,.74)],[('g1',390+o*.6,1520,.68),('g4',170+o*.6,1530,.68)]),T,walk=t<b,look=(.7,0) if t>b else (0,0)); u=eo((t-b+.5)/.5); ff('hpt',lerp(2100,1420,u),lerp(1300,830,u),.98,.84,1050,1590,yaw=-.45,look=(-.7,0),mth='flat',brow=-.5,walk=T*1.6 if u<.98 else None,hl=(-290,-60) if u>.9 else None,al=-170 if u>.9 else None,pl='open'); S.title('OCT. 16, 1906',t,.1,b,WH,z=X(140,128),y=X(170,400)); S.title('HALT!',t,b,99,YEL,z=X(180,180),y=X(180,420))
@shot('c1',"They've",-.1)
def c1b(t,d,T): S.bg('kber',z=1.3,x=-60,blur=3); [ff(k,xw,xt,1.06,.94,1070,1610,yaw=q,look=(-q,.4),mth='o' if (T+i)%2.4<1.1 else 'flat',eyes=.55,brow=.6,tilt=(-6,5,-4)[i],**m) for i,(k,xw,xt,q,m) in enumerate((('g2',480,X(0,-600),.1,STAND),('g3',960,300,0,dict(hr=(60,-300),pl='open',ar=-110,hl=(-165,250))),('g1',1440,790,-.1,STAND)))]; S.title('END OF SHIFT',t,rel('c1','guard',-.1),99,WH,z=X(140,126),y=X(150,390))
@shot('c2',cap=False)
def c2(t,d,T): S.bg('kber',z=1.5,x=-150,blur=5); ecu('hpt',X(700,500),540,dy=X(60,60),yaw=.1,look=(0,0),talk=tp(),mth='flat',brow=-.8,eyes=.9,hr=(250,-60),pr='point',ar=-12,hl=(-200,235)); say('You men.|Come with me.',X(1430,540),X(330,370),t,.03,z=X(104,118),tail=X((-210,60),(0,0)))
@shot('c3',cap=False)
def c3(t,d,T): S.bg('kber',z=1.5,x=150,blur=5); ecu('g1',X(1180,540),540,dy=X(90,80),yaw=-.1,look=(0,0),talk=tp(),mth='grin',eyes=1.3,up=.6,**SALT); say('Yes, sir!',X(480,540),X(400,370),t,.02,z=X(130,170),tail=X((210,60),(0,0)),col=YEL)
@shot('c4')
def c4(t,d,T): gag(t,0,None,'ko',look=(0,0),eyes=.7); S.title('QUESTIONS: ZERO',t,rel('c4','Zero',-.1),99,YEL,z=X(130,112),y=X(150,360)) if G.W>G.H and False else None
@shot('c5')
def c5(t,d,T):
    b=rel('c5','army',-.15); S.bg('kber',z=1.06,y=X(0,0)); n=10; P0=X([(300+i*150,1010+(i%2)*34) for i in range(10)],[(150+(i%5)*170,1390+(i//5)*190+(i%2)*14) for i in range(10)])
    for i,(x,y) in enumerate(P0):
        a=-1 if i<4 else rel('c5','six',-.15)+(i-4)*.12
        if t>a: s=X(.56,.50)*(pop(t,a) if i>3 else 1); shadow(x,y,110*s*1.4); man(GS[(i*3)%4],x,y,s,T+i*.37,yaw=.25,look=(.5,0),mth=('flat','smile')[i%2])
    ff('hpt',1740,930,.78,.60,1050,1330,yaw=-.35,look=(-.6,0),mth='smirk' if t>b else 'flat',**FIST); S.title('+6',t,rel('c5','six',-.1),b,WH,z=X(210,210),y=X(210,430)); S.title('ARMY OF 10',t,b,99,YEL,z=X(150,150),y=X(190,420))
@shot('c6')
def c6(t,d,T):
    b=rel('c6','car',-.15); S.bg('kt',z=1.05); autoc(X(960,540),X(930,1270),X(2.0,1.65),T)
    t>b+.15 and [line([(X(960,540)-e*X(430,380),X(390,800)),(X(960,540)+e*X(430,380),X(960,1300))],54*pop(t,b+.15)) or line([(X(960,540)-e*X(430,380),X(390,800)),(X(960,540)+e*X(430,380),X(960,1300))],34,CR) for e in(-1,1)]; S.title('NO CAR',t,b,99,YEL,z=X(170,180),y=X(180,430))
@shot('c6','terrifying',-.35)
def c6b(t,d,T): b=rel('c6','train',-.15); S.bg('krat' if False else 'kb',z=1.05); squad(X([('g2',330,1040,.78),('g1',640,1050,.78),('g3',1290,1050,.78),('g4',1600,1040,.78)],[('g1',230,1560,.72),('g3',850,1560,.72)]),T,True,1.7,True,yaw=0,look=(0,0),mth='flat'); ff('hpt',960,540,1.08,1.0,1060,1610,yaw=0,walk=T*1.7,look=(0,0),mth='flat',brow=-.9,eyes=.85); S.title('TERRIFYING',t,rel('c6','terrifying',-.1),99,RED,z=X(150,150),y=X(140,370))
@shot('c6','takes',-.2)
def c6c(t,d,T): S.bg('ksta',z=1.06); trn(X(lerp(1500,1900,t/max(d,.1)),lerp(860,1120,t/max(d,.1))),X(790,1290),X(1.05,.98),T); S.title('THE TRAIN',t,rel('c6','train',-.15),99,YEL,z=X(150,150),y=X(960,1400) if G.W>G.H else 420) if G.H>G.W else S.title('THE TRAIN',t,rel('c6','train',-.15),99,YEL,z=150,y=950)
@shot('c7',cap=False)
def c7(t,d,T): S.bg('ksta',z=1.5,blur=5); ecu('hpt',X(720,500),540,dy=X(60,60),yaw=.15,look=(0,0),talk=tp(),mth='flat',brow=-.3,eyes=.95,hr=(170,-20),pr='fist',ar=-70,elb=-1,hl=(-200,235),held=lambda a,q:tix(q[0]+20,q[1]-20,.9,-6) if t>.5 else None); say('Eleven tickets,|please.',X(1430,540),X(330,370),t,.03,z=X(100,116),tail=X((-210,60),(0,0)))
@shot('c8')
def c8(t,d,T):
    b=rel('c8','Köpenick',-.15); u=eio(t/(d*.85)); z=lerp(1.06,1.22,u); S.bg('kmap',z=1.02); A_,B_=MPK(); q=[A_,(lerp(A_[0],B_[0],.4),lerp(A_[1],B_[1],.2)-X(30,40)),(lerp(A_[0],B_[0],.7),lerp(A_[1],B_[1],.75)-10),B_]; f=lambda p:(G.W/2+(p[0]-G.W/2)*1.02,G.H/2+(p[1]-G.H/2)*1.02); M=skia.PathMeasure(sm([f(p) for p in q],False),False); p=M.getPosTan(M.getLength()*(.06+.86*u)); trn(p[0].x()+60,p[0].y()+12,X(.30,.28),T,1,1); x,y=f(A_); lab('Berlin',x+X(0,30),y-X(290,290),X(110,104)); x2,y2=f(B_); t>b and lab('Köpenick',x2-X(20,20),y2-X(230,230),X(110,104),YEL)
@shot('c8','And',-.05)
def c8b(t,d,T):
    b=rel('c8','Sausage',-.15); c=rel('c8','beer',-.15); S.bg('kbie',z=1.08); [(shadow(X(x,y),X(1000,1500),110),man(k,X(x,y),X(1010,1520),X(.80,.74),T+i,yaw=q,look=(q,.5),mth='grin' if t>b else 'smile',hr=(150,X(20,20)-30*abs(math.sin(T*4+i))),pr='fist',ar=-90,elb=-1,hl=(-150,100),pl='fist',al=40,legs=False)) for i,(k,x,y,q) in enumerate((('g3',420,230,.3),('g1',900,0,0),('g2',1400,800,-.3))) if not(G.H>G.W and k=='g1')]
    table_(X(930,540),X(810,1260),X(1500,1000),X(300,360),(206,146,94)); [t>b+i*.07 and plate_(x,X(786,1232),X(1.0,.82)*pop(t,b+i*.07)) for i,x in enumerate(X((430,930,1420),(240,760)))]; [t>c+i*.07 and beer(x,X(794,1240),X(.95,.9)*pop(t,c+i*.07)) for i,x in enumerate(X((670,1160),(500,)))]; S.title('LUNCH!',t,rel('c8','lunch',-.1),b,WH,z=X(160,160),y=X(190,420)); S.title('SAUSAGE',t,b,c,YEL,z=X(160,160),y=X(190,420)); S.title('AND BEER',t,c,99,YEL,z=X(160,160),y=X(190,420))
@shot('c9',cap=False)
def c9(t,d,T): S.bg('kbie',z=1.5,x=-60,blur=5); ecu('g3',X(1180,540),540,dy=X(90,80),yaw=-.1,look=(0,0),talk=tp(),mth='grin',eyes=1.2,up=.6,hl=(-215,-60),pl='fist',al=-90,elb=-1,hr=(200,235),held=lambda a,q:beer(a[0]-30,a[1]+70,1.05,-6,.8)); say('Best captain|I ever had!',X(440,540),X(300,370),t,.03,z=X(96,124),tail=X((210,80),(0,0)),col=YEL)
@shot('c10')
def c10(t,d,T): gag(t,0,None,'kg',eyes=.55,look=(0,0),brow=-.7); wurst(X(560,500),X(985,1580),X(.9,.8),-4)
# ------------------------------------------------------------ D
@shot('d1')
def d1(t,d,T): u=t/max(d,.1); S.bg('krat',z=1.06+.04*u,y=10); o=X(150,110)*u; squad(X([('g1',520+o,1030,.56),('g2',350+o,1040,.56),('g3',180+o,1030,.56)],[('g1',260+o,1530,.52),('g2',90+o,1545,.52)]),T,True,1.7,True); ff('hpt',740+o,480+o,.76,.64,1045,1580,yaw=.45,walk=T*1.7,look=(.4,-.3),mth='flat',brow=-.5); S.title('CITY HALL',t,rel('d1','city',-.1),99,YEL,z=X(150,150),y=X(950,1350) if G.W>G.H else 420) if G.H>G.W else S.title('CITY HALL',t,rel('d1','city',-.1),99,YEL,z=130,y=170,x=440,mw=800)
@shot('d1','puts',-.3)
def d1b(t,d,T):
    b=rel('d1','Nobody',-.1); c=nth('d1','nobody',1); S.bg('kcor',z=1.04); [t>.1+i*.16 and ff(k,xw,xt,.90,.82,1010,1500,yaw=0,look=(0,0),mth='flat',brow=-.3,eyes=.95,**GUN()) for i,(k,xw,xt) in enumerate((('g2',326,270),('g1',960,810),('g4',1594,0))) if X(1,xt)]; S.title('EVERY DOOR',t,rel('d1','every',-.1),b,WH,z=X(150,140),y=X(140,390)); S.title('NOBODY IN',t,b,c,YEL,z=X(150,150),y=X(140,390)); S.title('NOBODY OUT',t,c,99,YEL,z=X(150,140),y=X(140,390))
@shot('d2')
def d2(t,d,T): b=rel('d2','office',-.3); S.bg('kmay',z=1.06); ff('may',X(1330,800),800,.90,.78,1000,1480,yaw=-.3,look=(-.3,.5) if t<b else (-.8,0),mth='flat' if t<b else 'o',eyes=1. if t<b else 1.35,up=0 if t<b else .7); desk(X(1340,740),X(800,1300),X(620,520),X(240,270)); u=eo(t/.9); ff('hpt',lerp(-150,520,u),lerp(-150,270,u),1.0,.86,1055,1590,yaw=.45,walk=T*1.7 if u<.97 else None,look=(.6,0),mth='flat',brow=-.6); S.title('THE MAYOR',t,rel('d2',"mayor's",-.1),99,WH,z=X(150,140),y=X(170,370) if G.H>G.W else 150,x=X(620,540),mw=X(760,900))
@shot('d3',cap=False)
def d3(t,d,T): S.bg('kmay',z=1.5,x=-100,blur=5); ecu('hpt',X(700,500),540,dy=X(60,60),s=1+.03*t,yaw=.2,look=(.4,0),talk=tp(),mth='flat',brow=-1.,eyes=.85,hr=(250,-70),pr='point',ar=-15,hl=(-200,235)); say('You are|under arrest.',X(1440,540),X(330,370),t,.03,z=X(104,122),tail=X((-210,60),(0,0)),col=YEL)
@shot('d4',cap=False)
def d4(t,d,T): b=rel('d4','What',-.1); S.bg('kmay',z=1.5,x=100,blur=5); ecu('may',X(1200,540),540,dy=X(40,40),yaw=-.1,look=(0,0),talk=tp(),mth='o',eyes=1.35,up=.8,brow=.8,hl=(-80,40) if t<b else (-225,10),hr=(200,235) if t<b else (225,10),pl='point' if t<b else 'open',al=10 if t<b else -150,ar=None if t<b else -30); say('Me?',X(480,540),X(400,380),t,.02,b,z=X(190,210),tail=X((230,60),(0,0))); say('What for?',X(480,540),X(400,380),t,b,99,z=X(130,160),tail=X((230,60),(0,0)))
@shot('d5')
def d5(t,d,T): b=rel('d5','somebody',-.1); gag(t,1,0,'kg',b,eyes=1.35 if t>b else 1.,up=.8 if t>b else 0,brow=0.,mth='smile' if t>b else 'flat',wag=1. if t>b else .1,look=(.7,-.1)); t>b and confetti(T,50); S.title('FINALLY!',t,.02,99,YEL,z=X(150,170),y=1130,x=835,mw=370) if G.H>G.W else S.title('FINALLY!',t,.02,99,YEL,z=140,y=150,x=480,mw=760)
@shot('d6')
def d6(t,d,T): b=rel('d6','points',-.3); S.bg('kmay',z=1.10); ff('may',X(1290,770),790,.98,.84,1050,1590,yaw=-.35,look=(-.6,0) ,mth='flat' if t<b else 'o',brow=-.4 if t<b else .6,hl=(-260,20),pl='open',al=-170,hr=(160,70),pr='fist',ar=150); ff('hpt',X(620,300),310,1.0,.86,1055,1590,yaw=.45 if t<b else -.2,look=(.6,0) if t<b else (0,0),mth='flat' if t<b else 'smirk',brow=-.4,hl=(-150,90) if t<b else (-300,X(-60,-100)),pl='fist' if t<b else 'point',al=30 if t<b else 190,hr=(165,250)); S.title('PAPERS, PLEASE',t,rel('d6','papers',-.2),b,WH,z=X(130,114),y=X(150,350))
@shot('d6','men',-.3)
def d6b(t,d,T):
    b=rel('d6','bayonets',-.15); S.bg('kr',z=1.05); L=X((('g4',380),('g2',960),('g3',1540)),(('g2',290),('g3',790)))
    for i,(k,x) in enumerate(L): man(k,x,X(1420,1840),X(.98,.92),T+i,legs=G.H>G.W,yaw=0,look=(0,0),mth='flat',brow=-.9,eyes=.8,hl=(-165,250),hr=(200,60),pr='fist',ar=-60,held=lambda a,q:rifle(q[0]+6,q[1]+230,.95)); t>b and star(x+X(206,194),X(600,1160)-X(300,340),X(40,40)*(1+.3*math.sin(T*14+i)),WH,5)
    S.title('BAYONETS',t,b,99,YEL,z=X(150,160),y=X(160,380))
@shot('d7',cap=False)
def d7(t,d,T): b=rel('d7','Very',-.1); S.bg('kmay',z=1.5,x=100,blur=5); ecu('may',X(1200,540),540,dy=X(40,40),yaw=-.1,look=(-.8,-.1) if t<b else (0,0),talk=tp(),mth='wobble',eyes=1.25,brow=1.,sweat=True,hl=(-120,-60),hr=(120,-60),al=-100,ar=-80,elb=-1); say('I see.',X(470,540),X(400,380),t,.02,b,z=X(160,180),tail=X((230,60),(0,0))); say('Very good|papers.',X(470,540),X(330,370),t,b,99,z=X(116,140),tail=X((230,60),(0,0)))
@shot('d8')
def d8(t,d,T): gag(t,0,1,'kv',.15,eyes=.45,brow=-.6,look=(0,0),up=-.3)
@shot('d9')
def d9(t,d,T): u=eo(t/1.1); S.bg('kcor',z=1.06); ff('pol',lerp(-200,X(900,540),u),lerp(-200,500,u),1.08,1.0,1055,1600,yaw=.4 if u<.95 else .1,walk=T*1.3 if u<.96 else None,look=(.5,0) if u<.95 else (0,0),mth='flat',brow=-.7,hl=(-170,90),hr=(170,90),pl='fist',pr='fist',al=20,ar=160); S.title('POLICE CHIEF',t,rel('d9','police',-.1),99,YEL,z=X(140,126),y=X(140,380))
@shot('d9','So',-.05)
def d9b(t,d,T): S.bg('kcor',z=1.4,blur=4); z=1+.05*t; man('pol',X(560,300),X(1560,2000),X(1.08,1.0)*z,T,legs=G.H>G.W,yaw=.55,look=(.8,0),mth='flat',brow=-1.,eyes=.7); man('hpt',X(1370,790),X(1580,2020),X(1.10,1.02)*z,T,legs=G.H>G.W,yaw=-.55,look=(-.8,0),mth='flat',brow=-1.,eyes=.7); S.title('SHOWDOWN',t,.1,99,RED,z=150,y=420) if G.H>G.W else S.title('SHOWDOWN',t,.1,99,RED,z=140,y=150)
@shot('d10')
def d10(t,d,T): b=rel('d10','sends',-.2); S.bg('kcor',z=1.10); ff('hpt',X(620,320),310,1.04,.90,1060,1590,yaw=.4,look=(.6,0),mth='flat' if t<b else 'smirk',brow=-.4,hr=(150,70) if t<b else (320,-60),pr='fist' if t<b else 'point',ar=150 if t<b else -8,hl=(-165,250)); o=max(0,t-b)*260; ff('pol',1290+o,790+o*.5,1.02,.84,1055,1600,yaw=-.4 if t<b+.15 else .45,look=(-.6,0) if t<b else (.3,.3),walk=None if t<b+.15 else T*1.5,mth='o',eyes=1.25,brow=.6); S.title('GO HOME',t,b,99,YEL,z=X(160,170),y=X(160,390))
@shot('d10','take',-.15)
def d10b(t,d,T): S.bg('kb',z=1.05); G.c.save(); G.c.clipRect(R(-50,-50,3000,X(880,1340)+50)); man('polb',X(960,540),X(1215,1760),X(1.05,1.1),T,yaw=.05,look=(.5*math.sin(T*2),0),mth='flat',eyes=1.2,up=.5,legs=False,hr=(215,-170),pr='fist',ar=-70+14*math.sin(T*9),hl=(-215,60),held=lambda a,q:(tube([(q[0],q[1]+30),(q[0]-20,q[1]-120)],18,(206,150,96),6),shp(ell(q[0]-22,q[1]-140,44,30),(255,236,190),7,.1))); G.c.restore(); tub(X(960,540),X(1020,1480),X(1.5,1.22),T); duck(X(1330,800),X(600,1130),X(1.2,1.1)); S.title('TAKE A BATH',t,rel('d10','bath',-.25),99,YEL,z=X(140,136),y=X(140,370))
@shot('d11',cap=False)
def d11(t,d,T): S.bg('kb',z=1.05); G.c.save(); G.c.clipRect(R(-50,-50,3000,X(1060,1400)+50)); man('polb',X(1160,540),X(1455,1930),X(1.30,1.30),T,yaw=-.05,look=(0,0),talk=tp(),mth='flat',eyes=.7,brow=.4,legs=False,hl=(-235,0),hr=(235,0),al=-150,ar=-30,tilt=-4); G.c.restore(); tub(X(1160,540),X(1230,1560),X(1.7,1.3),T); say("Well, if it's|an order.",X(420,540),X(300,390),t,.03,z=X(92,124),tail=X((200,80),(0,0)))
# ------------------------------------------------------------ E
def moneyrain(T,n=18): [note((i*277+60*math.sin(T+i))%G.W,((i*191+T*260)%(G.H+300))-150,X(.55,.6),20*math.sin(T*2+i)) for i in range(n)]
@shot('e1')
def e1(t,d,T): b=rel('e1','two',-.1); S.bg('kvau',z=1.06); t>b and moneyrain(T,14); safe(X(1280,740),X(1030,1500),X(1.45,1.20)); ff('hpt',X(560,300),300,1.02,.88,1055,1600,yaw=.4,look=(.7,0),mth='smile' if t<b else 'grin',eyes=1. if t<b else 1.35,up=0 if t<b else .8,hl=(-60,20+14*math.sin(T*12)),hr=(60,20-14*math.sin(T*12)),al=-10,ar=190,elb=-1); S.title('2 MILLION?',t,b,99,YEL,z=X(150,150),y=X(150,400))
@shot('e2')
def e2(t,d,T): b=rel('e2','four',-.1); S.bg('kvau',z=1.06,x=shake(t,b,8)); safe(X(1180,640),X(1030,1500),X(1.45,1.20),1.); ff('hpt',X(460,250),250,1.02,.88,1055,1600,yaw=.4,look=(.7,0) if t<b+.4 else (0,0),mth='flat',eyes=1. if t<b+.4 else .7,up=0,brow=.5,hl=(-165,250),hr=(165,250)); S.title('ABOUT 4,000',t,b,99,WH,z=X(140,136),y=X(150,400))
@shot('e3')
def e3(t,d,T): b=rel('e3','gentleman',-.15); S.bg('kvau',z=1.10); ff('tre',X(1330,800),800,.98,.84,1055,1600,yaw=-.35,look=(-.6,.2),mth='wobble',brow=.8,eyes=1.2,sweat=True,**STAND); ff('hpt',X(640,320),320,1.02,.88,1055,1600,yaw=.35,look=(.5,0) if t<b else (0,0),mth='flat' if t<b else 'grin',hl=(-165,250),hr=(190,10),pr='fist',ar=60,elb=-1,held=lambda a,q:bagm(a,q,1.05)); S.title('SUCH A GENTLEMAN',t,b,99,YEL,z=X(130,104),y=X(140,390))
@shot('e3','writes',-.15)
def e3b(t,d,T): S.bg('ko',z=1.05); receipt(X(960,540),X(560,930),X(1.42,1.55)*pop(t,-.1),2*math.sin(T),0.); BP_q(t,d)
def BP_q(t,d,u=0.):
    x,y=X(960,540),X(560,930); k=X(1.42,1.55); px=x+(-160+330*u)*k; py=y+(200)*k-14*abs(math.sin(S.now*16)); quill_(px,py,k*.9)
def quill_(x,y,k): 
    with at(x,y,k,24): shp(sm([(0,0),(-26,-120),(-40,-260),(0,-350),(34,-250),(20,-120)]),WH,7,.12); line([(0,0),(-2,-300)],5); shp(poly((-7,-8),(7,-8),(0,26)),(50,50,80),4,0)
@shot('e4')
def e4(t,d,T): b=rel('e4','name',-.1); u=cl((t-b)/1.0); S.bg('ko',z=1.05); z=1.9; x,y=X(960,540),X(560-330,930-210); receipt(X(960,540),X(230,800),X(2.0,1.75),0,u); px=X(960,540)+(-160+300*u)*X(2.0,1.75); quill_(px,X(230,800)+206*X(2.0,1.75)-12*abs(math.sin(T*16))*(u<1),X(1.4,1.4)); S.title('HIS OLD WARDEN',t,rel('e4','old',-.1),99,YEL,z=X(130,116),y=X(180,400) if G.H>G.W else 130)
@shot('e5',cap=False)
def e5(t,d,T): S.bg('kvau',z=1.5,blur=5); ecu('hpt',X(700,500),540,dy=X(60,60),yaw=.05,look=(0,-.7),talk=tp(),mth='smile',eyes=.9,brow=.7,up=.3,hl=(-40,70),pl='flat',al=10,hr=(200,235),tilt=5); say('He would be|so proud.',X(1430,540),X(330,370),t,.03,z=X(106,126),tail=X((-210,60),(0,0)))
@shot('e6')
def e6(t,d,T):
    b=rel('e6','Berlin',-.2); S.bg('krat',z=1.06,y=10); u=t/max(d,.1); w=lambda k_:(lambda x,y:man(k_,x,y+190,.42,S.now,legs=False,mth='wobble',eyes=1.3,brow=1.,look=(0,0)))
    x=lerp(X(1000,330),X(1560,1060),u); coach(x,X(1030,1590),X(1.0,.92),T,w('may')); coach(x-X(1010,1000),X(1010,1380),X(.92,.80),T+.4,w('tre')); S.title('TWO CARRIAGES',t,rel('e6','two',-.1),b,WH,z=X(130,118),y=X(150,400)); S.title('TO BERLIN',t,b,99,YEL,z=X(150,150),y=X(150,400))
@shot('e7',cap=False)
def e7(t,d,T): b=rel('e7','wait',-.1); c=rel('e7','Half',-.1); S.bg('krat',z=1.5,y=-40,blur=5); ecu('hpt',X(700,500),540,dy=X(60,60),yaw=.1,look=(0,0),talk=tp(),mth='flat',brow=-.7,hr=(225,-170),pr='point',ar=-80,hl=(-200,235)); say('The rest|of you,',X(1440,540),X(330,370),t,.03,b,z=X(116,136),tail=X((-210,60),(0,0))); say('Wait here.',X(1440,540),X(400,380),t,b,c,z=X(120,146),tail=X((-210,60),(0,0))); say('Half an|hour.',X(1440,540),X(330,370),t,c,99,z=X(126,160),tail=X((-210,60),(0,0)),col=YEL)
# ------------------------------------------------------------ F
@shot('f1')
def f1(t,d,T): S.bg('krat',z=1.08,y=10); squad(X([('g2',250,1040,.66),('g1',480,1045,.66),('g3',710,1040,.66),('g4',940,1045,.66)],[('g2',160,1470,.58),('g1',380,1485,.58),('g3',600,1470,.58)]),T,False,1,True,yaw=0,look=(0,0),mth='flat'); x=lerp(X(1180,540),X(1620,830),t/max(d,.1)); ff('hpt',x,x,.90,.80,1060,1630,yaw=.45,walk=T*1.0,look=(-.9,0),mth='smirk',lean=7,hr=(120,120),pr='fist',ar=60,held=lambda a,q:bagm(a,q,1.)); S.title('BYE',t,rel('f1','walks',-.1),99,YEL,z=X(190,190),y=X(180,420))
@shot('f1','takes',-.2)
def f1b(t,d,T): S.bg('ksta',z=1.08); x=lerp(X(400,240),X(1000,640),t/max(d,.1)); ff('hpt',x,x,1.02,.92,1055,1590,yaw=.45,walk=T*1.7,look=(.5,0),mth='smile',hr=(130,120),pr='fist',ar=60,held=lambda a,q:bagm(a,q,1.05)); S.title('THE STATION',t,rel('f1','train',-.1),99,WH,z=X(140,130),y=X(940,420) if G.W>G.H else 420) if G.H>G.W else S.title('THE STATION',t,rel('f1','train',-.1),99,WH,z=110,y=420,x=1540,mw=600)
@shot('f1','changes',-.2)
def f1c(t,d,T): b=.45; S.bg('ksta',z=1.16,x=20); a=math.cos(T*16) if t<b else 1; G.c.save(); G.c.translate(X(960,540),0); G.c.scale(a if abs(a)>.15 else .15,1); (ff('hpt',0,0,1.04,.98,1055,1600,sh=False,mth='flat') if t<b*.6 else ff('voi',0,0,1.04,.98,1055,1600,sh=False,yaw=0,look=(0,0),mth='smirk',up=.5,hl=(-200,-20),hr=(200,-20),al=-130,ar=-50)); G.c.restore(); smoke(X(960,540),X(640,1100),X(5,5),cl((t-.15)/.6)); S.title('NEW CLOTHES',t,b,99,YEL,z=X(140,134),y=X(260,440))
@shot('f1',"he's",-.15)
def f1d(t,d,T): S.bg('ksta',z=1.10); hang(X(1180,660),X(500,860),X(1.25,1.15),T,True,.7); dg(560,290,1040,1590,1.2,.9,look=(.8,-.7),eyes=1.3,mth='o',up=.6,wag=0); smoke(X(1180,660),X(600,1000),X(4,4),cl(t/.6)); S.title('GONE',t,.15,99,YEL,z=X(200,200),y=X(250,430),x=X(560,540),mw=X(760,900)) if G.H>G.W else S.title('GONE',t,.15,99,YEL,z=190,y=420,x=520,mw=760)
@shot('f2')
def f2(t,d,T):
    b=rel('f2','nobody',-.15); S.bg('kwac',z=1.06+.02*t); sbox(X(210,110),X(1000,1460),X(.95,.72)); ff('g4',X(480,250),280,.88,.76,1045,1580,yaw=.35,look=(.7,0),mth='flat',eyes=1.2,brow=.5,**SHRUG); ff('may',X(1040,600),610,.94,.84,1050,1590,yaw=0,look=(0,0),mth='wobble',eyes=1.25,brow=.9,hl=(-215,40),hr=(215,40),al=-150,ar=-30); ff('g2',X(1560,910),920,.88,.76,1045,1575,yaw=-.35,look=(-.7,0),mth='o',eyes=1.2,up=.5); S.title('ONE MAYOR',t,rel('f2','mayor',-.1),b,WH,z=X(150,140),y=X(160,400)); S.title('NOBODY ORDERED',t,b,99,YEL,z=X(140,114),y=X(160,400))
@shot('f3')
def f3(t,d,T):
    S.bg('kwac',z=1.5,y=-60,blur=5); x,y,r=X(960,540),X(560,900),X(330,380); G.c.drawPath(ell(x+10,y+16,r+30,r+30),P((40,20,40),80)); shp(ell(x,y,r+30,r+30),(190,120,70),10,.10); shp(ell(x,y,r,r),(255,250,234),9,0); [line([(x+(r-18)*math.cos(i*math.pi/6),y+(r-18)*math.sin(i*math.pi/6)),(x+(r-54)*math.cos(i*math.pi/6),y+(r-54)*math.sin(i*math.pi/6))],12) for i in range(12)]; a=-1.57+t*7; h=-1.57+.5+t*.58*2; line([(x,y),(x+r*.52*math.cos(h),y+r*.52*math.sin(h))],24); line([(x,y),(x+r*.78*math.cos(a),y+r*.78*math.sin(a))],15); shp(ell(x,y,20,20),CR,6,0); S.title('HOURS LATER',t,rel('f3','hours',-.1),99,YEL,z=X(140,140),y=X(930,1400) if G.W>G.H else 400) if G.H>G.W else S.title('HOURS LATER',t,rel('f3','hours',-.1),99,YEL,z=130,y=150)
@shot('f3','And',-.05)
def f3b(t,d,T): b=rel('f3','asks',-.1); S.bg('kwac',z=1.2,blur=2); L=X((('g4',330,.3),('may',960,0),('g1',1590,-.3)),(('may',300,.2),('g1',790,-.2))); [man(k,x,X(1380,1760),X(.98,.94),T+i*.6,legs=G.H>G.W,yaw=q,look=(.6*math.sin(T*3+i),0) if t<b else ((1590-x)/900 if X(1,0) else (790-x)/500,0),mth='flat',eyes=1.05 if t<b else 1.35,up=0 if t<b or k!='g1' else 1.,brow=.3,**(dict(hr=(190,-150),pr='point',ar=-80,elb=1) if k=='g1' and t>b else STAND)) for i,(k,x,q) in enumerate(L)]; S.title('FINALLY...',t,rel('f3','finally',-.1),99,WH,z=X(150,150),y=X(130,380))
@shot('f4',cap=False)
def f4(t,d,T): b=rel('f4','What',-.1); S.bg('kwac',z=1.5,x=100,blur=5); ecu('g1',X(1190,540),540,dy=X(90,80),yaw=-.05,look=(0,0),talk=tp(),mth='o',eyes=1.15 if t<b else 1.45,up=.4 if t<b else 1.,brow=.5,hl=(-200,235),hr=(200,235) if t<b else (225,10),ar=None if t<b else -30); say('Wait.',X(460,540),X(400,380),t,.02,b,z=X(180,210),tail=X((220,60),(0,0))); say('What|captain?',X(460,540),X(330,370),t,b,99,z=X(140,170),tail=X((220,60),(0,0)),col=YEL)
@shot('f4','captain',.62)
def f4b(t,d,T): gag(t,1,0,'kg',.05,eyes=1.3,up=.7,mth='smile',wag=1.,look=(0,0),brow=0.); t>.1 and confetti(T,50)
@shot('f5')
def f5(t,d,T): b=rel('f5','very',-.1); S.bg('ksui',z=1.06); ff('tail_',X(1380,830),840,.92,.78,1050,1590,yaw=-.35,look=(-.6,-.1),mth='grin',hl=(-250,10),pl='open',al=-165); ff('dandy',X(780,410),410,1.02,.94,1060,1600,yaw=.15*math.sin(T*2.5),look=(0,0),mth='grin',up=.4,hl=(-130,40),hr=(130,40),pl='fist',pr='fist',al=-20,ar=200,elb=-1); S.title('NICE SUIT',t,b,99,YEL,z=X(150,150),y=X(950,420) if G.W>G.H else 390) if G.H>G.W else S.title('NICE SUIT',t,b,99,YEL,z=130,y=930)
# ------------------------------------------------------------ G
@shot('g1')
def g1(t,d,T): b=rel('g1','ten',-.1); S.bg('kr',z=1.05); paper(X(960,540),X(600,1030),X(700,820),pop(t,-.1),-3+2*math.sin(T),'WHERE IS THE|CAPTAIN?',lambda:man('hpt',0,232,.31,1.3,legs=False,mth='smirk',blink=False),'BERLIN NEWS'); S.title('10 DAYS',t,b,99,YEL,z=X(180,180),y=X(160,390))
@shot('g1','old',-.25)
def g1b(t,d,T): b=rel('g1','turns',-.15); S.bg('kcel',z=1.10); ff('cel',X(640,330),330,1.02,.90,1055,1590,yaw=.4,look=(.6,-.5) if t<b else (.7,0),mth='o' if t<b else 'grin',up=.7,hr=(190,-215) if t<b else (320,-60),pr='point',ar=-80 if t<b else -6,hl=(-165,250)); ff('det1',X(1330,800),800,.98,.84,1055,1600,yaw=-.35,look=(-.6,0),mth='flat',up=.5,hl=(-60,40),hr=(70,60),pl='fist',pr='fist',al=10,ar=170,elb=-1); S.title('OLD CELLMATE',t,.1,b,WH,z=X(140,126),y=X(150,400)); S.title('BUSTED',t,b,99,YEL,z=X(180,180),y=X(160,420))
@shot('g2')
def g2(t,d,T): S.bg('kbre',z=1.06); [ff(k,xw,xt,.90,.70,1020,1480,yaw=-.35,look=(-.7,0),mth='flat',brow=-.7,hl=(-240,-20),pl='point',al=-175) for k,xw,xt in(('det2',1330,650),('det1',1650,900))]; ff('dandy',X(520,280),280,.96,.84,1030,1540,yaw=.35,look=(.7,0),mth='o',eyes=1.35,up=.8,hat=False,hr=(150,0),pr='fist',ar=-60,elb=-1,legs=False); table_(X(560,330),X(820,1300),X(760,600),X(260,300),WH); cupp(X(760,470),X(800,1276),X(1.1,1.),T); plate_(X(430,210),X(790,1268),X(.8,.66)); S.title('BREAKFAST',t,rel('g2','breakfast',-.2),99,YEL,z=X(150,140),y=X(150,390),x=X(520,540) if False else None)
@shot('g3',cap=False)
def g3(t,d,T): S.bg('kbre',z=1.5,x=-80,blur=5); ecu('dandy',X(700,500),540,dy=X(0,20),hat=False,yaw=.1,look=(0,0),talk=tp(),mth='flat',eyes=.9,up=.6,brow=.4,hr=(150,20),pr='fist',ar=-60,elb=-1,hl=(-200,235),held=lambda a,q:cupp(q[0]-60,q[1]+30,1.,T)); say('Can I finish|my coffee?',X(1440,540),X(300,360),t,.03,z=X(100,122),tail=X((-210,60),(0,0)))
@shot('g4')
def g4(t,d,T): S.bg('kcel',z=1.14); ff('con',X(700,500),500,1.04,.96,1055,1590,yaw=.1,look=(0,0),mth='flat',brow=.5,eyes=.8,**STAND); S.over.append(lambda:[tube([(x,-20),(x,G.H+20)],X(34,34),(84,88,112),9) for x in np.arange(X(120,90),G.W,X(280,220))]); S.title('4 YEARS',t,rel('g4','four',-.1),99,YEL,z=X(180,180),y=X(180,420))
@shot('g4','But',-.05)
def g4b(t,d,T): b=rel('g4','laughed',-.15); S.bg('ko',z=1.06); l=max(0,math.sin(T*16)) if t>b else 0; man('kai',X(960,540),X(1560,2020)-10*l,X(1.18,1.22),T,legs=G.H>G.W,yaw=.05,look=(0,-.3) if t>b else (0,0),mth='big' if t>b else 'flat',talk=.6*l,eyes=.3 if t>b else 1.,tilt=6*math.sin(T*8) if t>b else 0,hl=(-70,90),pl='flat',al=20,hr=(200,235),up=.5); t>b and [big('HA',X((330,1600,420,1540),(190,880,170,900))[i],X((420,380,760,740),(620,560,1260,1220))[i]+12*math.sin(T*9+i),X(120,110),YEL,None,(-12,10,8,-9)[i],pop(t,b+.1*i)) for i in range(4)]; S.title('THE KAISER',t,rel('g4','Kaiser',-.15),99,WH,z=X(130,140),y=X(1010-60,1400) if False else X(120,390)) if G.H>G.W else S.title('THE KAISER',t,rel('g4','Kaiser',-.15),b,WH,z=120,y=420,x=430,mw=700)
@shot('g4','And',-.05)
def g4c(t,d,T): b=rel('g4','lets',-.1); S.bg('krod',z=1.10); u=t/max(d,.1); x=lerp(X(600,360),X(1080,620),u); [line([(a,X(330,760)),(a,X(930,1420))],0) for a in()]; ff('voi',x,x,1.0,.92,1050,1590,yaw=.4,walk=T*1.5,look=(.3,-.4),mth='grin',up=.5,hl=(-190,-180),al=-100); S.title('OUT EARLY',t,b,99,YEL,z=X(150,150),y=X(170,400))
@shot('g5')
def g5(t,d,T): b=rel('g5','passport',-.2); S.bg('kg',z=1.05); ff('voi',X(620,330),330,1.04,.96,1055,1600,yaw=.3,look=(.6,-.3),mth='sad' if t<b else 'smile',brow=1.,eyes=1.15,hl=(-60,20),hr=(60,20),al=-10,ar=190,elb=-1); t>b and passp(X(1310,770),X(570,960),X(1.35,1.05)*pop(t,b),6*math.sin(T*2)); S.title('JUST A PASSPORT',t,b,99,YEL,z=X(130,110),y=X(120,400))
@shot('g6')
def g6(t,d,T): b=rel('g6',"didn't",-.15); S.bg('kcor',z=1.06); passp(X(1350,760),X(640,1000),X(1.35,1.10),3,t>b); dg(520,310,1030,1580,1.5,1.05,sit=True,eyes=1. if t<b+.3 else .5,brow=-.5,look=(.8,-.3) if t<b+.3 else (0,0)); S.title('NO PASSPORTS HERE',t,b,99,YEL,z=X(120,102),y=X(130,400))
# ------------------------------------------------------------ H
@shot('h1')
def h1(t,d,T): b=rel('h1','star',-.1); S.bg('kwax',z=1.05); shadow(X(960,540),X(780,1290),120); man('hpt',X(960,540),X(795,1300),X(.56,.72),1.3,yaw=0,look=(0,0),mth='flat',blink=False,breath=0.,**SALT); roped(X(960,540),X(930,1440),X(1.5,1.2)); ff('gent',X(330,170),170,.80,.66,1060,1600,yaw=.35,look=(.7,-.3),mth='grin',hl=(-120,-215),hr=(150,-215),al=-80,ar=-90); ff('lad',X(1600,920),930,.80,.64,1060,1600,yaw=-.35,look=(-.7,-.3),mth='big',eyes=1.2,hl=(-150,-215),hr=(120,-215),al=-90,ar=-80); [S.over.append(lambda x=x,y=y,u=u:G.c.drawCircle(x,y,130*(1-u)+20,P(WH,220*(1-u)))) for i,(x,y) in enumerate(X(((430,560),(1500,540)),((240,1010),(860,1000)))) for u in[((T*1.3+i*.5)%1)] if u<.25 and t>.3]
@shot('h1','signing',-.25)
def h1b(t,d,T): S.bg('kt',z=1.05); pcardv(X(1160,540),X(560,900),X(1.55,1.72)*pop(t,-.1),4,eio((t-.35)/.9)); G.W>G.H and ff('hpt',450,0,1.0,.8,1060,1600,yaw=.35,look=(.6,0),mth='grin',hr=(250,0),pr='fist',ar=-20,elb=-1); u=eio((t-.35)/.9); quill_(X(1160,540)+X(-190,-210)+X(390,430)*u,X(900,1290),X(1.0,1.0)); 
@shot('h2')
def h2(t,d,T): b=rel('h2','everybody',-.1); S.bg('kb',z=1.05); hang(X(960,540),X(390,800),X(1.45,1.4),T,True,.8); t>b and rub(X(960,540),X(760,1130),X(1.1,1.1)*lerp(1.9,1.,cl((t-b-.3)/.14)) if t>b+.3 else 0,-9,'CHECKED',(50,150,80)); S.title('WHY IT WORKED',t,.1,b,WH,z=X(130,120),y=X(140,390)); S.title('THE COAT',t,b,99,YEL,z=X(150,160),y=X(560,390) if G.H<G.W else 390,x=X(440,540),mw=X(660,900))
@shot('h2','nobody',-.15)
def h2b(t,d,T): b=rel('h2','man',-.1); S.bg('kr',z=1.05); ff('voi',X(960,540),540,1.06,1.02,1060,1600,yaw=0,look=(0,0),mth='smirk',up=.6,**SHRUG); t>b and rub(X(960,540),X(700,1180),X(1.1,1.0)*lerp(1.9,1.,cl((t-b)/.14)),-8,'NOT CHECKED',(214,50,56)); S.title('THE MAN',t,rel('h2','nobody',0),99,YEL,z=X(150,160),y=X(150,390)) if G.H>G.W else S.title('THE MAN',t,rel('h2','nobody',0),99,YEL,z=140,y=400,x=400,mw=640)
def stat_(x,y,s,T,look=(0,0),talk=0.,**k):
    shp(rr(x-250*s,y-4,500*s,150*s,6),(170,164,176),9,.08); shp(rr(x-290*s,y+120*s,580*s,50*s,6),(150,144,160),9,.08); man('brz',x,y,s,T,look=look,talk=talk,breath=0.,**k)
@shot('h3')
def h3(t,d,T): b=rel('h3','statue',-.2); S.bg('krat',z=1.08+.02*t,y=10,x=X(-80,0)); stat_(X(640,420),X(930,1420),X(.76,.84),1.3,yaw=.1,look=(0,0),mth='flat',blink=False,**FIST); ff('lad',X(1230,800),860,.72,.62,1050,1590,yaw=-.35,look=(-.6,-.4),mth='smile',hl=(-70,60),hr=(70,60),al=20,ar=160); S.title('IN BRONZE',t,b,99,YEL,z=X(140,150),y=X(150,400) if G.H>G.W else 140,x=X(1330,540) if False else None)
@shot('h3',"He's",-.1)
def h3b(t,d,T): b=rel('h3','giving',-.15); S.bg('krat',z=1.3,y=-30,blur=3); stat_(X(860,540),X(1560,1900),X(1.22,1.18),1.3,yaw=.1,look=(0,0) if t<b else (.8,.5),mth='flat',blink=False,**FIST); dg(1560,860,1060,1560,.8,.62,sit=True,flip=True,look=(.8,-.7),eyes=1.2) if G.W>G.H else None; S.title('STILL IN UNIFORM',t,.25,b,WH,z=X(130,108),y=X(130,370)); S.title('STILL IN CHARGE',t,b,99,YEL,z=X(130,110),y=X(130,370))
@shot('h4',cap=False)
def h4(t,d,T):
    b=rel('h4','Half',-.1); e=S.L['h4'][1]-S.T0+.15; S.bg('krat',z=1.3,y=-30,blur=3); man('brz',X(860,540),X(1660,2010),X(1.28,1.24),T if t<e else 1.3,yaw=.1,look=(.8,.6) if t<e else (0,0),talk=tp(),mth='flat',brow=-.7,blink=False,legs=G.H>G.W,hl=(-200,235),hr=(235,-120),pr='point',ar=-70); dg(1580,890,1060,1580,.9,.56,sit=True,flip=True,look=(.8,-.7) if t<e else (0,0),eyes=1.1 if t<e else .6,brow=0 if t<e else -.5); say('Wait here.',X(1500,540),X(260,340),t,.02,b,z=X(104,146),tail=X((-240,90),(0,0))); say('Half an hour.',X(1480,540),X(260,340),t,b,99,z=X(100,128),tail=X((-240,90),(0,0)),col=YEL)
# ------------------------------------------------------------ hooks only the reels use
@shot('m1')
def m1(t,d,T):
    b=rel('m1','guarding',-.1); S.bg('krat',z=1.06+.02*t,y=X(10,0)); L=X([('g2',260,1030,.66),('g1',500,1045,.66),('g3',1420,1045,.66),('g4',1660,1030,.66)],[('g2',130,1480,.60),('g1',310,1520,.60),('g3',770,1520,.60),('g4',950,1480,.60)]); [(shadow(x,y,110),man(k,x,y,s,T+i*.5,yaw=0,look=(0,0),mth='flat',brow=-.5,blink=False if t<1 else None,**GUN())) for i,(k,x,y,s) in enumerate(L)]; ff('hpt',960,540,.98,.88,1055,1610,yaw=0,look=(.5*math.sin(T*2),0),mth='flat',brow=-.6,blink=False if t<1 else None,**FIST); S.title('10 REAL SOLDIERS',t,-.3,99,WH,z=X(120,108),y=X(130,350)); S.title('1 CITY HALL',t,-.3,99,YEL,z=X(120,118),y=X(260,470) if G.H>G.W else 250)
@shot('m1','captain',-.25)
def m1b(t,d,T): b=rel('m1','fake',-.35); S.bg('krat',z=1.5,y=-50,blur=5,x=shake(t,b,16)); ecu('hpt',X(960,540),540,dy=X(60,60),yaw=.1,look=(.7*math.sin(T*3),0),mth='flat' if t<b else 'wobble',brow=-.5 if t<b else .8,eyes=.9 if t<b else 1.3,sweat=t>b,**FIST); t>b and S.over.append(lambda:rub(X(960,540),X(880,1310),X(1.2,1.1)*lerp(1.9,1.,cl((t-b)/.14)),-7,'TOTAL FAKE',(214,50,56)))
@shot('m2')
def m2(t,d,T):
    S.bg('kmay',z=1.08); [(shadow(X(xw,xt),X(1000,1480),100),man(k,X(xw,xt),X(1000,1480),X(.72,.64),T+i,yaw=.3,look=(.6,0),mth='flat',blink=False if t<1 else None,**GUN())) for i,(k,xw,xt) in enumerate((('g2',180,110),('g4',1740,980)))]; ff('may',X(1360,810),810,.98,.84,1055,1600,yaw=-.3,look=(-.5,0),mth='wobble',eyes=1.35,brow=1.,hl=(-215,-190),hr=(215,-190),al=-100,ar=-80,sweat=True,blink=False if t<1 else None); ff('hpt',X(620,300),300,1.0,.86,1060,1610,yaw=.4,look=(.6,0),mth='flat',brow=-.9,hr=(X(310,225),X(-60,20)),pr='point',ar=-6,hl=(-130,80),pl='fist',al=30,blink=False if t<1 else None); S.title('ARRESTED BY',t,-.3,99,WH,z=X(120,124),y=X(120,340)); S.title('A SHOEMAKER',t,-.3,99,YEL,z=X(120,124),y=X(240,470))
@shot('m2','nobody',-.15)
def m2b(t,d,T): S.bg('kmay',z=1.4,blur=4); L=X((('g2',330),('may',820),('g3',1330)),(('may',300),('g3',790))); [man(k,x,X(1460,1800),X(1.0,.94),T+i*.7,legs=G.H>G.W,yaw=.1,look=(.5*math.sin(T*2+i*2),0),mth=('flat','wobble','smile')[i%3],brow=.3,**STAND) for i,(k,x) in enumerate(L)]; dg(1700,560,1040,1640,.8,.62,sit=True,flip=G.W>G.H,eyes=.5,brow=-.6,look=(0,0)); S.title('NOBODY KNOWS',t,.05,99,YEL,z=X(140,128),y=X(130,390))
S.ready()
S.S=[q for i,q in enumerate(S.S) if i+1>=len(S.S) or S.S[i+1][0]-q[0]>.12]; S.S[0]=(0.,)+S.S[0][1:]; S.end=S.L['h4'][1]+1.5
REELS=dict(r1='m1 a5 b5 b6 b7 c2 c3 c4 c5 c6 c7 c10 d1 d2 d3 d4 d5 d6 d7 d8 e7 f1',r2='m2 a5 d9 d10 d11 e1 e2 e3 e4 e5 e6 e7 f1 f2 f3 f4 g1 g2 g3 g4')
CUES=[('a1',None,.1,'steps',.4),('a1','orders',0,'drumm',.5),('a2','name',0,'boing',.2),('a2','just',-.2,'march',.6),('a3','arrested',0,'gasp',.5),('a3','emptied',0,'creak',.5),('a4',"isn't",-.05,'stampy',.9),('a4','shoemaker',0,'knock',.6),('a5','coat',0,'ding',.3),
('b1','Wilhelm',0,'ding',.3),('b2',None,.1,'toll',.5),('b2','twenty',0,'chain',.35),('b2','stealing',0,'coinsx',.4),('b2','faking',.1,'stampy',.8),('b3',None,0,'wind1',.5),('b4','noticed',0,'shing',.35),('b4','stop',0,'boing',.25),('b5','gets',0,'whoosh',.5),('b5','cap',0,'pop',.5),('b5','captain',-.15,'shing',.5),('b6',None,0,'papr',.4),('b7','somebody',0,'click',.5),
('c1',None,.1,'steps',.35),('c1','stops',0,'drumm',.6),('c2',None,0,'heel',.5),('c3',None,0,'heel',.7),('c4',None,.2,'click',.5),('c4','Zero',0,'thud1',.5),('c5','six',-.1,'thuds',.7),('c5','army',0,'cheer',.35),('c6','car',0,'honk',.5),('c6','terrifying',0,'march',.7),('c6','takes',0,'choo',.7),('c7','Eleven',.4,'cards',.5),('c8',None,.2,'chug',.5),('c8','lunch',0,'bell',.3),('c8','Sausage',0,'thuds',.5),('c8','beer',0,'glugk',.7),('c9',None,0,'clinkx',.5),('c10',None,.1,'crunch',.4),
('d1',None,.1,'march',.7),('d1','puts',0,'thuds',.6),('d2',None,0,'steps',.4),('d2','office',0,'knock',.6),('d3',None,-.05,'drumm',.6),('d4',None,0,'gasp',.4),('d5','somebody',0,'bell',.6),('d5','question',0,'cheer',.4),('d6','points',0,'whoosh',.4),('d6','bayonets',0,'shing',.6),('d7','Very',0,'boing',.25),('d8',None,.1,'click',.6),('d9',None,.1,'steps',.45),('d9','guy',0,'drumm',.5),('d10','sends',0,'whoosh',.5),('d10','bath',-.2,'splash',.7),('d11',None,.2,'bubble',.5),
('e1','two',0,'cards',.5),('e1','two',.1,'cheer',.3),('e2',None,0,'creak',.5),('e2','four',.1,'coinsx',.3),('e3','gentleman',0,'ding',.3),('e3','writes',0,'papr',.5),('e4','name',0,'scrib',.6),('e5',None,0,'ding',.2),('e6',None,.1,'hoof',.6),('e6','ships',0,'hoof',.6),('e7','wait',0,'heel',.5),
('f1',None,.2,'tipx',.5),('f1','train',0,'choo',.4),('f1','changes',0,'whoosh',.6),('f1',"he's",.1,'pop',.6),('f2',None,.1,'hoof',.4),('f2','nobody',0,'boing',.25),('f3',None,.1,'ticks',.5),('f3','finally',0,'drumm',.4),('f4','captain',.65,'bell',.7),('f4','captain',.75,'cheer',.4),('f5','very',0,'shing',.4),
('g1',None,0,'papr',.6),('g1','ten',0,'thud1',.5),('g1','turns',0,'gasp',.4),('g2',None,0,'knock',.8),('g3',None,.5,'clinkx',.3),('g4','four',0,'toll',.6),('g4','laughed',0,'haha',.5),('g4','lets',0,'creak',.4),('g5','passport',0,'ding',.3),('g6',"didn't",0,'stampy',.7),
('h1',None,.3,'flashb',.6),('h1','star',0,'flashb',.6),('h1','signing',.3,'scrib',.6),('h2','checked',0,'stampy',.9),('h2','man',0,'stampy',.9),('h3','statue',0,'clang',.25),('h3','giving',0,'heel',.5),('h4',None,-.1,'creak',.25),
('m1',None,0,'march',.7),('m1','fake',-.3,'stampy',.9),('m2',None,0,'drumm',.6),('m2','nobody',0,'boing',.25)]
from cut import FXS,j,Y,BED,SR
_ld=importlib.util
def _tone(d,f,a,lpf=2400): t=np.arange(int(d*SR))/SR; p=2*np.pi*np.cumsum(f(t))/SR; return Y.norm(Y.lp((np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*a(t),lpf))
def thud(f=120): t=np.arange(int(.16*SR))/SR; return Y.norm(np.sin(2*np.pi*(f*np.exp(-t*9))*t)*np.exp(-t*24)+.35*Y.lp(Y.nz(.16)[:len(t)],900)*np.exp(-t*40))
def puff(d=.16): return Y.fade(Y.bp(Y.nz(d),200,1500),.01,d*.7)
def honk(): return _tone(.34,lambda t:330+0*t,lambda t:np.minimum(1,t/.02)*np.clip((.34-t)/.08,0,1)*(1+.3*np.sin(2*np.pi*30*t)),1500)
def choo(): return j((0,_tone(.5,lambda t:520+0*t,lambda t:np.minimum(1,t/.05)*np.clip((.5-t)/.15,0,1),1400),.5),*[(.5+i*.22,puff(),.8) for i in range(6)])
FXS.update(march=lambda:j(*[(i*.27,thud(96+12*(i%2)),1) for i in range(7)]),heel=lambda:j((0,Y.woodk(),.8),(.01,thud(130),.8)),honk=honk,choo=choo,chug=lambda:j(*[(i*.2,puff(),.7+.3*(i%2)) for i in range(11)]),thud1=lambda:thud(100),thuds=lambda:j(*[(i*.12,thud(110+14*(i%4)),.8) for i in range(6)]),cards=lambda:j(*[(i*.07,Y.fade(Y.lp(Y.cloth(.12),2500),.01,.05),.7) for i in range(10)]),crunch=lambda:j(*[(i*.09,Y.fade(Y.bp(Y.nz(.1),200,1600),.005,.06),.8) for i in range(5)]),knock=lambda:j(*[(i*.17,Y.woodk(),1) for i in range(3)]),glugk=lambda:j((0,Y.woodk(),.6),(.05,Y.glug(),1),(.2,Y.glug(),.7)),wind1=lambda:Y.fade(Y.wind(1.8),.5,.8),flashb=lambda:j((0,Y.snap(),.6),(.03,Y.whoosh(.3),.6)),
 coinsx=lambda:j(*[(i*.09,Y.lp(Y.coin(),2600),.5) for i in range(4)]),clinkx=lambda:Y.norm(Y.lp(Y.coin(),2400)),scrib=lambda:j(*[(i*.11,Y.fade(Y.bp(Y.nz(.09),900,3000),.02,.05),.6+.3*(i%2)) for i in range(8)]),hoof=lambda:j(*[(i*.30+e,Y.woodk(),.8-.2*(e>0)) for i in range(5) for e in(0,.11)]),bubble=lambda:j(*[(i*.16,Y.glug(),.6+.2*(i%2)) for i in range(6)]),tipx=lambda:j(*[(i*.30,thud(150),.5) for i in range(5)]),ticks=lambda:j(*[(i*.2,Y.lp(Y.woodk(),1800),.6+.3*(i%2)) for i in range(9)]),haha=lambda:j(*[(i*.17,_tone(.13,lambda t:150-120*t,lambda t:np.minimum(1,t/.015)*np.clip((.13-t)/.06,0,1),900),1-.1*i) for i in range(5)]))
BED.update(kber=('jungle',.028),kbie=('jungle',.035),krat=('jungle',.026),ksta=('wind',.035),krod=('wind',.05),kwac=('wind',.035),kmap=('wind',.035),**{q:(None,0) for q in('kshp','kcel','kcor','kmay','kvau','ksui','kbre','kwax','kt','ko','kb','kg','kv','kr')})
def art(W,H,f,out,q=94):
    G.W,G.H=W,H; A,a_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,b_,c2=surf(W,H); S.bgc=c; S.fgc=c2; G.c=c2; S.now=1.3; S.T0=0; S.over=[]; tops=f(); al=B[...,3]; fg=wash2(unprem(B),al); im=cv2.blendLinear(fg,A[...,:3].copy(),*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(None,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in S.over]; tops(); cv2.imwrite(out,cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR),[1,q])
def covers():
    D=S.D
    def long():
        S.bg('kt',z=1.0); glow(520,560,720,(190,250,236),130); man('hpt',520,1500,1.24,1.3,yaw=.1,look=(0,0),mth='smirk',legs=False,eyes=1.,up=.4,brow=-.2,blink=False,**FIST); line([(792,900),(840,862),(896,850)],8); shp(rr(880,790,250,130,10),PAP,9,.05); text('USED',1012,884,86,CR,'head'); G.c.drawCircle(900,852,9,P(IN)); boot(1560,960,1.75,-6); return lambda:(big("HE'S A",1400,250,180,WH,None,-3,1.,900),big('SHOEMAKER',1400,440,190,YEL,None,-3,1.,960))
    def c1():
        S.bg('krat',z=1.05); [man(k,x,1700,.78,1.3+i,yaw=q,look=(0,0),mth='flat',brow=-.4,blink=False,**GUN()) for i,(k,x,q) in enumerate((('g2',190,0),('g3',890,0)))]; man('hpt',540,1880,1.06,1.3,yaw=.05,look=(0,0),mth='smirk',blink=False,**FIST); return lambda:(big('REAL SOLDIERS',540,330,140,WH,None,-2,1.,920),big('FAKE CAPTAIN',540,500,150,YEL,None,-2,1.,940))
    def c2():
        S.bg('kmay',z=1.05); man('may',800,1780,.92,1.3,yaw=-.3,look=(-.5,0),mth='wobble',eyes=1.35,brow=1.,sweat=True,hl=(-215,-190),hr=(215,-190),al=-100,ar=-80,blink=False); man('hpt',290,1800,1.0,1.3,yaw=.4,look=(.6,0),mth='flat',brow=-.9,hr=(215,20),pr='point',ar=-6,hl=(-130,80),pl='fist',al=30,blink=False); return lambda:(big('ARRESTED BY',540,350,140,WH,None,-2,1.,920),big('A SHOEMAKER',540,520,150,YEL,None,-2,1.,940))
    art(1920,1080,long,f'{D}/cover_long.jpg',92); art(1080,1920,c1,f'{D}/cover_r1.jpg'); art(1080,1920,c2,f'{D}/cover_r2.jpg')
if __name__=='__main__':
    from cut import main; main(S,REELS,CUES,sys.modules[__name__])
