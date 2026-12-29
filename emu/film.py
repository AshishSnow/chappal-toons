import sys; sys.path.insert(0,'/home/claude/doc'); import stage; from stage import *
D='/home/claude/doc/emu'; stage.BGDIR=D
f=Film(D,('THE ARMY','VS 20,000 EMUS')); S=f.scene; X=f.SFX; at=f.at; tag=f.tag; T0=lambda k:f.T[k][0]
def fx(t,n,g,*a): X.append((t,n,g,*a))
RED=(214,50,44);BLU=(60,130,214);ORG=(238,150,40);YEL=(255,206,60);GRN=(70,150,84)
def tg(k,word,n=0,off=0): t0=at(k,word,n,off); fx(t0-.08,'whoosh',.07,.2); fx(t0+.03,'pop',.13); fx(t0+.06,'woodk',.07); return t0
KA=(186,164,104)
def major(c,x,y,s,t,**k): man(c,x,y,s,t,**{**dict(hat='slouch',tash=(110,66,38),hair=(110,66,38),shirt=KA,seed=2),**k})
def pte(c,x,y,s,t,i=0,**k): man(c,x,y,s,t,**{**dict(hat='slouch',skin='cb'[i],hair=((196,130,60),(50,36,34))[i],shirt=(168,150,90),seed=5+i*3),**k})
FC=(((226,206,170),'flat','a',(150,130,116),(150,130,116)),((190,90,70),'slouch','b',(60,40,34),None),((96,130,160),'none','c',(196,130,60),None),((120,150,96),'flat','a',(40,30,34),(40,30,34)),((214,170,90),'slouch','c',(120,64,40),(120,64,40)))
def farmer(c,i,x,y,s,t,**k): cl,h,sk,hr,ta=FC[i%5]; man(c,x,y,s,t,**{**dict(hat=h,skin=sk,hair=hr,tash=ta,shirt=cl,pants=(92,98,130),belt=False,seed=4+i*3),**k})
def minister(c,x,y,s,t,**k): man(c,x,y,s,t,**{**dict(hat='none',hair=(210,206,200),tash=(210,206,200),shirt=(58,60,84),pants=(58,60,84),coat=True,belt=False,seed=9),**k})
def mob(c,t,n=14,y0=1180,y1=1500,s0=.42,s1=.85,run=0,d=1,seed=3,x0=-500,x1=1580,move=0,mood='calm',eat=0,gaze=(0,0)):
    r=np.random.default_rng(seed); Q=sorted([(r.uniform(0,1),i) for i in range(n)])
    for u,i in Q:
        x=x0+(x1-x0)*((i*.618+.07*r.uniform())%1); x=x0-200+((x-x0+200+move*(.7+.5*u))%(x1-x0+400)); s=s0+(s1-s0)*u; emu(c,x,y0+(y1-y0)*u,s,t+i*.37,d,run=(t*run+i*.29) if run else 0,mood=mood,seed=seed*7+i,eat=(.5+.5*math.sin(t*1.6+i*2)>.45)*1. if eat else 0,gaze=gaze)
@sset
def outback(): A,s,c=start('hot',.60); ridge(c,1010,34,(214,150,104),3); ridge(c,1085,18,(226,176,100),5); ground(c,1150,(224,150,84),4); gum(c,-330,1170,.8); gum(c,1390,1180,1.0); gum(c,250,1130,.45); return A,s
@sset
def farm(): A,s,c=start('day',.60); ridge(c,1010,26,(176,190,120),3); shed(c,-200,1130,1.0); gum(c,60,1130,.7); shed(c,1330,1130,.7,(226,214,186),(96,120,150)); wheat(c,1130,1330); ground(c,1330,(220,164,96),4,60); return A,s
@sset
def field(): A,s,c=start('day',.60); ridge(c,1000,24,(160,186,112),3); gum(c,1200,1060,.7); shed(c,-280,1080,.7); wheat(c,1070,1990,n=900); return A,s
@sset
def baddirt():
    A,s,c=start('hot',.60); ridge(c,1020,20,(206,150,116),3); ground(c,1130,(216,146,92),4); r=np.random.default_rng(8)
    for i in range(46): x,y=r.uniform(-500,1580),r.uniform(1190,1900); line(c,[(x,y),(x+40,y+18),(x+70,y+4),(x+120,y+26)],5,(142,84,56),i,2)
    [shp(c,ell(r.uniform(-500,1580),r.uniform(1180,1900),r.uniform(16,40),r.uniform(10,24),10),(176,128,100),7,.1,i) for i in range(22)]; limb(c,[(1240,1180),(1250,1000),(1220,860)],22,(150,120,104),7); limb(c,[(1248,980),(1310,920)],14,(150,120,104),6); return A,s
@sset
def office():
    A,s,c=flat((112,146,132)); [line(c,[(x,-80),(x,1300)],5,(92,126,112),int(x+600),1) for x in range(-520,1640,120)]; ground(c,1300,(158,100,66),4,60); rect(c,-560,1230,2240,74,(120,74,50),8,0); rect(c,-300,640,300,380,(120,74,50),9,0); rect(c,-272,668,244,324,(150,206,236),7,0); line(c,[(-150,668),(-150,992)],9); line(c,[(-272,830),(-28,830)],9); rect(c,1120,660,300,220,(214,170,80),9,.04); rect(c,1144,684,252,172,(236,222,180),6,0); shp(c,((1180,800),(1200,730),(1270,720),(1330,700),(1370,760),(1340,820),(1240,816)),(214,140,84),7,0); return A,s
@sset
def dam(): A,s,c=start('morn',.60); ridge(c,1010,26,(210,150,110),3); ground(c,1110,(222,152,88),4); shp(c,ell(1000,1290,420,74,30),(96,176,206),8,.03,3); [line(c,[(x,y),(x+70,y-3)],5,(200,234,244),int(x),1) for x,y in((760,1270),(900,1310),(1100,1280),(1200,1320),(960,1250))]; gum(c,1420,1150,.8); shp(c,((-600,1400),(-300,1330),(60,1340),(300,1420),(340,2000),(-600,2000)),(196,124,74),8,.03,5,3,60); return A,s
@sset
def paddock(): A,s,c=start('day',.60); ridge(c,1010,26,(170,190,120),3); ground(c,1110,(186,200,110),4); gum(c,-300,1130,.9); gum(c,1380,1130,.8); return A,s
@sset
def parliament():
    A,s,c=start('day',.62); ridge(c,1080,14,(130,180,110),3); rect(c,-260,800,1600,340,(250,246,232),9,.02); [rect(c,-230+k*132,860,56,120,(120,170,200),6,0,k) for k in range(12)]; rect(c,380,740,320,400,(244,238,220),9,.03); [rect(c,404+k*76,860,34,280,(255,252,240),7,.1,k) for k in range(4)]; shp(c,((360,745),(540,650),(720,745)),(236,228,206),9,.03,2,2,60,False); ground(c,1140,(150,196,110),4); return A,s
@sset
def rainy(): A,s,c=start('rain',.60,seed=9); ridge(c,1010,30,(150,130,130),3); ground(c,1130,(168,118,88),4); gum(c,1300,1150,.9,(96,130,92)); [shp(c,ell(x,y,150,20,18),(140,170,190),6,0,3) for x,y in((-200,1500),(700,1420),(1200,1600),(250,1660))]; return A,s
@S('a1')
def _(c,t,u,d): B(c,'outback',1.02+.01*u); mob(c,t,16,1190,1330,.40,.62,seed=4,gaze=(0,0)); pte(c,250,1500,1.12,t,0,mood='calm',gaze=(.7,-.2)); pte(c,830,1500,1.12,t,1,mood='calm',gaze=(-.7,-.2)); major(c,540,1520,1.2,t,mood='angry' if t<at('a1','bird') else 'wow',gaze=(0,0)); emu(c,1290,1520,1.3,t,-1,mood='smug',seed=8); emu(c,-230,1520,1.3,t,1,mood='smug',seed=9)
@S('a2')
def _(c,t,u,d):
    B(c,'blue',1.05); b=t>at('a2','ten',off=-.1); gun(c,360,1250,1.25,1,0,t); gun(c,830,1250,1.25,1,0,t)
    if b:
        for i in range(24): q=ss(t,at('a2','ten')+i*.03,at('a2','ten')+.15+i*.03); shp(c,((x:=60+(i%12)*84)-14,1450+(i//12)*90-60*(1-q)*8) and ((x-14,1400+(i//12)*96-500*(1-q)),(x-14,1340+(i//12)*96-500*(1-q)),(x,1312+(i//12)*96-500*(1-q)),(x+14,1340+(i//12)*96-500*(1-q)),(x+14,1400+(i//12)*96-500*(1-q))),(236,190,72),6,.1,i) if q>0 else None
    tag(c,'2 MACHINE GUNS',540,740,t,A2,BLU,size=96); tag(c,'10,000 BULLETS',540,900,t,A2b,RED,size=96,rot=2)
A2=tg('a2','two'); A2b=tg('a2','ten'); fx(at('a2','ten'),'burst',.07,10)
@S('a3')
def _(c,t,u,d): B(c,'rays',1.05); emu(c,470,1530,1.35,t,1,run=t*1.8,mood='wow',seed=8); dust(c,330,1520,t,6,1.1); tag(c,'LEGS',820,1290,t,A3,ORG,size=130,rot=5)
A3=tg('a3','legs'); fx(T0('a3'),'run',.10,1.2)
@S('a4')
def _(c,t,u,d): B(c,'outback',1.3,0,-40,4); major(c,330,1620,1.55,t,mood='angry',gaze=(.8,-.1)); emu(c,880,1600,1.45,t,-1,mood='angry',seed=8,gaze=(-.8,0)); tag(c,'VS',560,1130,t,A4,RED,size=170,rot=-6)
A4=tg('a4','guess'); fx(A4,'drumm',.25,.8)
@S('b1')
def _(c,t,u,d): B(c,'farm',1.02+.01*u); minister(c,270,1500,1.15,t,mood='happy',gaze=(.8,0),hands=((-104,-196),(150,-330))); pte(c,800,1500,1.15,t,0,mood='happy',gaze=(-.8,0),hands=((-140,-330),(104,-196))); paper(c,540,1120,-4,220,180); txt(c,'LAND',540,1150,80,(150,60,40),center=True); farmer(c,1,-160,1480,1.05,t,mood='happy'); farmer(c,3,1250,1480,1.05,t,mood='happy')
@S('b2',punch=None)
def _(c,t,u,d):
    on=t>at('b2','but',off=-.1); B(c,'baddirt' if on else 'farm',1.05); farmer(c,1,540,1500,1.25,t,mood='happy' if not on else 'sad',gaze=(0,.7) if on else (0,0),hands=((-104,-196),(104,-196)) if not on else ((-60,-300),(60,-300)))
    if on: shp(c,((500,1120),(530,1090),(570,1100),(590,1130),(540,1145)),(160,104,74),7,.1); [c.drawCircle(500+i*18,1150+((t*400+i*90)%300),6,P((160,104,74))) for i in range(6)]
    tag(c,'WESTERN AUSTRALIA',540,740,t,B2,ORG,size=84)
B2=tg('b2','western')
@S('b3')
def _(c,t,u,d):
    B(c,'desk',1.02); paper(c,540,1040,-2,900,680); txt(c,'PRICE OF WHEAT',540,810,74,center=True); t1=at('b3','falls',off=-.2); q=ss(t,T0('b3')+.2,t1); q2=ss(t,t1,t1+.7); P1=[(150,1000),(250,960),(350,985),(450,930),(560,960),(640,930)]; n=max(2,int(q*6)); line(c,P1[:n],14,(40,130,80)); 
    if q2>0: line(c,[P1[-1],(660,930+20*q2),(690+40*q2,930+400*q2)],16,(206,40,44))
    line(c,[(130,850),(130,1340),(950,1340)],9)
fx(at('b3','falls'),'whoosh',.16,.7); fx(at('b3','cliff'),'stamp',.26)
@S('b4')
def _(c,t,u,d): B(c,'office',1.02); minister(c,330,1500,1.3,t,mood='happy',talk=.5+.5*math.sin(t*22),gaze=(.8,0),hands=((-104,-196),(150,-400))); farmer(c,0,820,1500,1.25,t,mood='happy',gaze=(-.8,0)); farmer(c,2,1240,1480,1.15,t,mood='happy',gaze=(-.8,0)); f.tags.append((('GROW MORE WHEAT!',470,745,t,B4,GRN),dict(size=84)))
B4=tg('b4','grow')
@S('b5')
def _(c,t,u,d): B(c,'baddirt',1.12); farmer(c,0,540,1520,1.35,t,mood='sad',gaze=(.8*math.sin(t*2),-.1)); x=1500-520*u; shp(c,ell(x,1440,90,86,16),(190,150,96),7,.1,3,8,20); [line(c,[(x+70*math.cos(a+t*4),1440+66*math.sin(a+t*4)),(x-40*math.cos(a+t*4+1),1440-50*math.sin(a+t*4+1))],5,(130,92,56),i,6) for i,a in enumerate(np.arange(0,6,1.1))]
fx(T0('b5'),'wind',.10,2.4); fx(T0('b5')+.9,'crickets',.03,1.5)
@S('b6')
def _(c,t,u,d): B(c,'field',1.05); farmer(c,1,300,1560,1.35,t,mood='wow' if u>.6 else 'calm',gaze=(.8,-.1)); q=back(t,T0('b6')+.45,T0('b6')+.8); c.save(); c.clipRect(skia.Rect.MakeLTRB(-600,-100,1700,1330)); emu(c,790,1880-440*q,1.12,t,-1,mood='smug',seed=8); c.restore(); wheat_front(c)
def wheat_front(c,y=1330):
    r=np.random.default_rng(5)
    for i in range(90): x=-440+i*22+r.uniform(-8,8); h=70+r.uniform(-14,14); c.drawLine(x,y+30,x+r.uniform(-8,8),y-h+40,P((180,132,44),255,6)); c.drawOval(skia.Rect.MakeXYWH(x-9,y-h+4,18,44),P((250,208,96))); c.drawOval(skia.Rect.MakeXYWH(x-9,y-h+4,18,44),P((150,104,34),255,4))
fx(T0('b6')+.45,'boing',.10); fx(T0('b6')+.5,'drumm',.15,.6)
@S('c1')
def _(c,t,u,d): B(c,'paddock',1.02+.015*u); mob(c,t,34,1140,1520,.34,.95,run=1.6,move=t*300,seed=5,mood='calm'); dust(c,300,1500,t,8,1.6); dust(c,1100,1480,t+.4,8,1.4); tag(c,'20,000 EMUS',540,730,t,C1,RED,size=140)
C1=tg('c1','20'); fx(T0('c1'),'run',.20,2.6,.05); fx(T0('c1'),'drumm',.18,1.2)
@S('c2')
def _(c,t,u,d):
    r=t>at('c2','runs',off=-.1); B(c,'paddock',1.05,-(t*500%300) if 0 else 0)
    if not r: farmer(c,2,330,1500,1.15,t,mood='wow',gaze=(.8,-.4)); emu(c,720,1500,1.22,t,-1,mood='smug',seed=8); line(c,[(960,1500),(960,690)],8,(206,40,44)); line(c,[(935,690),(985,690)],8,(206,40,44)); line(c,[(935,1500),(985,1500)],8,(206,40,44))
    else: q=t-at('c2','runs'); emu(c,-100+520*q,1500,1.02,t,1,run=t*2.2,mood='calm',seed=8); dust(c,-200+520*q,1490,t,7,1.3)
    tag(c,'6 FEET TALL',540,720,t,C2,BLU,size=92,t1=at('c2','runs')-.1); tag(c,'30 MPH',540,740,t,C2b,RED,size=140)
C2=tg('c2','six'); C2b=tg('c2','thirty'); fx(at('c2','runs'),'run',.16,1.6,.07)
@S('c3')
def _(c,t,u,d): B(c,'field',1.02+.03*u,-20*u); emu(c,300,1440,1.05,t,1,mood='wow',seed=3,gaze=(.6,0)); emu(c,900,1450,1.1,t,-1,mood='wow',seed=6,gaze=(-.6,0)); emu(c,-160,1420,.95,t,1,mood='wow',seed=7); emu(c,1300,1420,.95,t,-1,mood='wow',seed=11); wheat_front(c,1500)
fx(T0('c3')+.2,'shing',.05)
@S('c4')
def _(c,t,u,d): B(c,'field',1.2,0,0,3); [emu(c,x,1500,1.15,t+i,q,eat=1 if math.sin(t*5+i*2)>-.3 else .3,seed=3+i) for i,(x,q) in enumerate(((-260,1),(180,1),(860,-1),(1300,-1)))]; wheat_front(c,1530); tag(c,'ALL YOU CAN EAT',540,740,t,C4,YEL,INK,size=108)
C4=tg('c4','all'); [fx(T0('c4')+.3+i*.22,'snap',.09) for i in range(8)]
@S('c5')
def _(c,t,u,d):
    s_=t>at('c5','stomp',off=-.25); b_=t>at('c5','bust',off=-.25)
    if not s_: B(c,'field',1.3,0,0,2); emu(c,400,1480,1.7,t,1,eat=1 if math.sin(t*12)>-.2 else .55,seed=3); wheat_front(c,1500)
    elif not b_: sh=5*math.sin(t*40); B(c,'field',1.1,0,sh); mob(c,t,12,1300,1520,.7,1.0,run=2,move=t*260,seed=9); wheat_front(c,1540)
    else:
        q=t-at('c5','bust'); sx,sy=shake(t,at('c5','holes'),18); B(c,'paddock',1.05,sx,sy); g=t>at('c5','holes',off=-.15); fence(c,1430,300,gap=(330,760) if g else None); emu(c,120+440*min(q,1.4),1480,1.2,t,1,run=t*2,mood='angry',seed=8)
        if g: [rect(c,430+i*90,1380-abs(math.sin((q+i)*3))*140,24,130,(150,112,76),7,.1,i) for i in range(3)]
[fx(at('c5','eat')+i*.16,'snap',.08) for i in range(4)]; fx(at('c5','stomp'),'run',.2,1.0,.08); fx(at('c5','holes')-.1,'stamp',.34); fx(at('c5','holes')-.1,'creak',.08,.5)
@S('c6')
def _(c,t,u,d): B(c,'paddock',1.05); fence(c,1330,280,gap=(330,760)); [rabbit(c,-100+((i*230+t*330)%1500),1420+60*(i%3),.9+.12*(i%3),t,1,i+1,hop=t*2.4+i*.37) for i in range(7)]; tag(c,'RABBITS TOO',540,740,t,C6,ORG,size=110)
C6=tg('c6','rabbits'); [fx(T0('c6')+i*.3,'boing',.03) for i in range(7)]
@S('d1')
def _(c,t,u,d): B(c,'farm',1.08); m=t>at('d1','mad',off=-.2); [farmer(c,i,x,1500+20*(i%2),1.15,t,mood='sad' if not m else 'angry',gaze=(0,0),hands=((-104,-196),(104,-196)) if not m else ((-100,-560+26*math.sin(t*14+i)),(100,-560-26*math.sin(t*14+i)))) for i,x in((3,-200),(4,1260),(0,170),(2,900),(1,540))]
fx(at('d1','mad'),'cheer',.09,1.0)
@S('d2')
def _(c,t,u,d):
    B(c,'farm',1.2,0,0,2); k=t>at('d2','scarecrow',off=-.25)
    if not k: [farmer(c,i,x,1560,1.4,t,mood='angry' if i==1 else 'calm') for i,x in((0,110),(2,960),(1,540))]; [rect(c,x-60+j*34,1140,28,18,cl,5,0) for x in(540,) for j,cl in enumerate(((206,44,44),(60,110,190),(240,200,80)))]
    else: limb(c,[(540,1520),(540,900)],22,(150,104,64),7); limb(c,[(260,1010),(820,1010)],20,(150,104,64),7); shp(c,((330,960),(750,960),(720,1050),(680,1300),(400,1300),(360,1050)),(206,90,70),8,.08); shp(c,ell(540,850,100,96,18),(236,206,140),8,.08); shp(c,((400,800),(540,640),(680,800)),(150,110,70),8,.08); [line(c,[(x-16,836),(x+16,866)],8) or line(c,[(x+16,836),(x-16,866)],8) for x in(505,580)]; line(c,[(490,900),(540,912),(590,898)],8); emu(c,980,1520,1.05,t,-1,mood='smug',seed=8); tag(c,'NOPE',540,1130,t,D2,RED,size=170,rot=-10)
D2=tg('d2','scarecrow',off=.35)
@S('d3')
def _(c,t,u,d): B(c,'office',1.02+.01*u); minister(c,860,1480,1.25,t,mood='calm' if t<at('d3','machine') else 'wow',gaze=(-.8,0)); rect(c,620,1270,520,60,(150,92,56),9,0); rect(c,650,1330,460,180,(130,78,48),9,.03); farmer(c,1,330,1500,1.25,t,mood='angry',talk=(.5+.5*math.sin(t*22)) if t>at('d3','ask') else 0,gaze=(.8,0),hands=((-104,-196),(150,-330))); farmer(c,0,-20,1500,1.15,t,mood='angry',gaze=(.8,0)); f.tags.append((('MINISTER OF DEFENCE',620,735,t,D3,BLU),dict(size=74,t1=at('d3','ask')))); bubble(c,'MACHINE GUNS',380,650,t,at('d3','machine'),(-20,150),size=78)
D3=tg('d3','minister'); fx(at('d3','machine'),'pop',.14)
@S('d4')
def _(c,t,u,d): B(c,'office',1.5,-300,-60,6); minister(c,540,2060,2.2,t,mood='happy',talk=.8 if u>.35 and u<.9 else 0,hands=((-104,-196),(150,-470))); tag(c,'YES',540,720,t,D4,GRN,size=200,rot=-4)
D4=tg('d4','yes'); fx(D4,'stamp',.3)
@S('d5')
def _(c,t,u,d):
    B(c,'desk',1.02); paper(c,540,1060,1,940,840); txt(c,'THE DEAL',540,760,88,center=True); line(c,[(120,790),(960,790)],6)
    for i,(w,s_,g) in enumerate((('army','ARMY: SHOOTS',0),('bullets','FARMERS: BULLETS',1),('food','FARMERS: FOOD',2),('beds','FARMERS: BEDS',3))):
        t0=at('d5',w); k=back(t,t0,t0+.2)
        if k>0: c.save(); c.translate(150,900+i*140); c.scale(k,k); shp(c,ell(20,-26,34,34,14),(BLU if i==0 else ORG),7,.1); line(c,[(4,-26),(18,-10),(42,-44)],9,(255,252,240)); txt(c,s_,90,0,84,(40,60,140) if i==0 else (150,60,40)); c.restore()
[fx(at('d5',w),'pencil',.09,.18) for w in('army','bullets','food','beds')]
def camera(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); [limb(c,[(0,-300),(k,0)],14,(150,100,60),7,False) for k in(-110,0,110)]; rect(c,-110,-460,190,170,(70,66,76),9,.05); rect(c,80,-410,66,70,(110,106,116),8,0); [ (shp(c,ell(a,-520,70,70,18),(96,92,104),8,.08),[c.drawLine(a,-520,a+50*math.cos(t*5+k*1.57),-520+50*math.sin(t*5+k*1.57),P(INK,255,6)) for k in range(4)]) for a in(-90,40)]; c.restore()
@S('d6')
def _(c,t,u,d): B(c,'outback',1.05); man(c,250,1500,1.2,t,hat='flat',shirt=(150,60,60),skin='c',hair=(120,64,40),belt=False,mood='happy',gaze=(.8,0),seed=12,hands=((-104,-196),(130,-330))); camera(c,470,1500,1.0,t); major(c,860,1500,1.25,t,mood='happy',gaze=(-.5,0),hands=((-104,-196),(96,-590))); tag(c,'BIG WIN!',860,1330,t,D6,GRN,size=90,rot=4)
D6=tg('d6','big'); fx(T0('d6'),'engine',.03,2.4)
@S('d7')
def _(c,t,u,d): B(c,'outback',1.4,0,-60,5); emu(c,300,2150,2.2,t,1,mood='smug',seed=8,gaze=(.5,0),talk=0)
fx(T0('d7')+.7,'crickets',.03,1.0)
@S('e1')
def _(c,t,u,d): B(c,'rainy',1.03); mob(c,t,9,1200,1400,.45,.75,seed=6,x0=300,move=u*60,d=1); major(c,240,1500,1.2,t,mood='tired',gaze=(.6,-.3)); rain(c,t); tag(c,'OCTOBER',540,740,t,E1,BLU,size=110,t1=at('e1','but'))
E1=tg('e1','october'); fx(T0('e1'),'rain',.13,8.0)
@S('e2')
def _(c,t,u,d): B(c,'rainy',1.3,0,-40,4); major(c,300,1600,1.45,t,mood='sad',gaze=(0,-.6)); pte(c,800,1600,1.45,t,0,mood='tired',gaze=(0,-.6)); rain(c,t); tag(c,'RAIN DELAY',540,740,t,E2,ORG,size=150)
E2=tg('e2','rain')
@S('f1')
def _(c,t,u,d): B(c,'outback',1.02+.01*u); x=ss(u,0,1.6); truck(c,-900+1230*x,1330,1.05,t,1,1-x); g=t>at('f1','major',off=-.1); (major(c,540,1500,1.25,t,mood='happy',hands=((-104,-196),(96,-590))) if g else None); (pte(c,150,1500,1.1,t,0) if t>at('f1','two',off=-.1) else None); (pte(c,930,1500,1.1,t,1) if t>at('f1','two',off=.1) else None); (gun(c,1290,1500,1.0,1) if t>at('f1','two',1) else None); (gun(c,-260,1500,1.0,-1) if t>at('f1','two',1) else None); tag(c,'NOVEMBER 2, 1932',540,740,t,F1,ORG,size=92,t1=at('f1','two')-.3); tag(c,'MAJOR MEREDITH',540,740,t,F1b,BLU,size=96)
F1=T0('f1')+.15; F1b=at('f1','two',off=-.1); fx(T0('f1'),'engine',.11,2.0); fx(F1,'pop',.13); fx(F1b,'pop',.13)
@S('f1b')
def _(c,t,u,d): B(c,'outback',1.02); mob(c,t,46,1130,1340,.24,.52,seed=12); major(c,540,1560,.95,t,mood='wow',gaze=(0,-.4)); pte(c,330,1560,.9,t,0,mood='wow',gaze=(.2,-.4)); pte(c,750,1560,.9,t,1,mood='wow',gaze=(-.2,-.4)); tag(c,'3 VS 20,000',540,740,t,F1c,RED,size=150)
F1c=tg('f1b','three'); fx(F1c,'sub',.25)
@S('f2')
def _(c,t,u,d): B(c,'outback',1.05); mob(c,t,15,1150,1210,.26,.38,seed=7,x0=120,x1=1300); major(c,250,1600,1.35,t,mood='happy',gaze=(.8,-.2),hands=((-104,-196),(170,-470))); tag(c,'50 EMUS',760,900,t,F2,YEL,INK,size=110)
F2=tg('f2','fifty')
@S('f3')
def _(c,t,u,d): B(c,'outback',1.05,-30*u); [emu(c,520+i*130-60*u,1290+20*(i%3),.62,t+i,-1,run=t*1.2+i*.3,seed=i+2) for i in range(6)]; [farmer(c,i,1130+i*130-60*u,1500+20*(i%2),1.0,t,mood='happy',walk=t*1.8+i*.3,hands=((-150,-470+30*math.sin(t*9+i)),(150,-470-30*math.sin(t*9+i))),gaze=(-.8,0)) for i in range(3)]; farmer(c,3,880-60*u,1520,1.05,t,mood='happy',walk=t*1.8,hands=((-150,-470),(150,-470)),gaze=(-.8,0)); gun(c,60,1500,1.0,1)
fx(T0('f3'),'run',.09,3.0,.12)
@S('f4')
def _(c,t,u,d):
    B(c,'outback',1.05); q=max(0,t-at('f4','split',off=-.2)); r=q>0
    for i in range(12): a=i*.5236+.2; dx=math.cos(a); s=.62+.22*math.sin(a); emu(c,540+dx*(90+620*q),1320+math.sin(a)*(50+90*min(q,1.6)),s,t+i,1 if dx>0 else -1,run=(t*2.3+i*.3) if r else 0,mood='wow' if r else 'calm',seed=i+2)
    if r: dust(c,540,1420,t,10,1.8)
fx(at('f4','split'),'run',.18,2.6,.06); fx(at('f4','split'),'whoosh',.13,.6)
@S('f5')
def _(c,t,u,d): fr=u<1.0; sx=(6*math.sin(t*90) if fr else 0); B(c,'outback',1.12,sx,0); gun(c,250,1400,1.5,1,fr,t); pte(c,-60,1500,1.15,t,1,mood='strain' if fr else 'wow',gaze=(.8,0)); [dust(c,900+i*160,1290+40*(i%2),t+i*.3,4,.8) for i in range(3)]; tag(c,'MISSED!',640,760,t,F5,RED,size=170)
fx(T0('f5'),'burst',.36,9); F5=tg('f5','nothing')
@S('f6')
def _(c,t,u,d): B(c,'outback',1.2,0,0,3); major(c,540,1620,1.55,t,mood='sad',gaze=(0,.8),hands=((-60,-250),(60,-250))); emu(c,-200,1500,1.1,t,1,mood='smug',seed=8); emu(c,1260,1500,1.1,t,-1,mood='smug',seed=9); tag(c,'DAY 1: NOT GREAT',540,730,t,F6,ORG,size=96)
F6=tg('f6','handful')
@S('g1')
def _(c,t,u,d): B(c,'blue',1.05); major(c,540,2020,2.15,t,mood='happy' if u>.7 else 'calm',gaze=(.6,-.6),hands=((-104,-196),(60,-400)),tilt=6); a=back(t,T0('g1')+.7,T0('g1')+.95); c.save(); c.translate(900,760); c.scale(max(a,.001),max(a,.001)); shp(c,ell(0,0,74,74,18),(255,224,84),9,.08,3); rect(c,-32,64,64,50,(150,150,166),8,0,3); c.restore()
fx(T0('g1')+.7,'shing',.09)
def bushes(c,x,y,s=1): [shp(c,ell(x+a*s,y+b*s,w*s,h*s,14),(128,160,86),8,.1,i+2,6,24) for i,(a,b,w,h) in enumerate(((-150,-50,110,84),(150,-46,120,84),(0,-80,140,100)))]
@S('g2')
def _(c,t,u,d): B(c,'dam',1.03+.008*u); major(c,60,1450,1.05,t,mood='calm',gaze=(.8,0),legs=True); pte(c,300,1460,1.0,t,1,gaze=(.8,0)); gun(c,430,1410,.95,1); bushes(c,130,1530,1.1); bushes(c,-260,1530,1.0); tag(c,'NOVEMBER 4: THE AMBUSH',540,740,t,G2,ORG,size=78)
G2=tg('g2','hides'); fx(T0('g2'),'crickets',.012,3.5)
@S('g3')
def _(c,t,u,d): B(c,'dam',1.05); z=min(1,u/d); mob(c,t,44,1130,1170+220*z,.22,.36+.4*z,run=.9,seed=5,d=-1,move=-t*30,x0=200,x1=1700); gun(c,190,1500,1.15,1); bushes(c,60,1560,1.1); tag(c,'1,000+',640,760,t,G3,RED,size=170)
G3=tg('g3','thousand'); fx(T0('g3'),'run',.12,5.0,.08); fx(T0('g3'),'drumm',.14,1.0)
@S('g4')
def _(c,t,u,d):
    c1=t>at('g4','close',off=-.2)
    if not c1: B(c,'dam',1.5,200,-60,6); major(c,540,2040,2.2,t,mood='strain',gaze=(.7*math.sin(t*5),0),seed=2)
    else: q=t-at('g4','close'); z=1+.5*q; B(c,'dam',1.3,0,0,4); [emu(c,x,1700+100*q,1.5*z*.8,t+i,-1 if i%2 else 1,mood='smug',seed=8+i) for i,x in enumerate((60,560,1060,-380,1500))]
[fx(T0('g4')+i*.55,'drumm',.22,.5) for i in range(5)]
@S('g5')
def _(c,t,u,d): sx,sy=9*math.sin(t*88),7*math.cos(t*77); B(c,'rays',1.1,sx,sy); c.save(); c.translate(sx,sy); gun(c,420,1420,2.4,1,1,t); c.restore(); tag(c,'FIRE!',540,760,t,G5,RED,size=230,rot=-6)
G5=T0('g5'); fx(G5+.05,'burst',.42,9)
@S('g6')
def _(c,t,u,d):
    j=t>at('g6','then',off=-.1); jj=t>at('g6','jams',off=-.1); B(c,'dam',1.12); gun(c,300,1440,1.7,1,(not j) and u<1.2,t,rot=(-9 if jj else 0)); pte(c,-80,1520,1.2,t,1,mood='strain' if not j else 'wow',gaze=(.8,0))
    if jj: q=t-at('g6','jams'); [c.drawCircle(420+40*math.sin(i*2+t*3),1190-140*((q*.8+i*.2)%1),24+40*((q*.8+i*.2)%1),P((120,116,124),190*(1-((q*.8+i*.2)%1)))) for i in range(6)]
    mob(c,t,7,1200,1300,.5,.7,run=2.2,seed=8,x0=700,x1=1700,move=t*200,mood='wow') if j else mob(c,t,7,1200,1300,.5,.7,run=0,seed=8,x0=700,x1=1500,mood='wow'); tag(c,'12 DOWN',640,740,t,G6,ORG,size=130,t1=at('g6','then')-.1); tag(c,'JAMMED!',560,740,t,G6b,RED,size=170)
G6=tg('g6','twelve'); G6b=tg('g6','jams'); fx(T0('g6'),'burst',.26,10); fx(G6b,'clang',.24)
@S('g7')
def _(c,t,u,d): B(c,'dam',1.05); g=u>1.3; major(c,300,1500,1.2,t,mood='strain' if not g else 'sad',gaze=(.6,.5) if not g else (.8,-.1),hands=((-104,-196),(150,-300))); gun(c,560,1500,1.2,1); mob(c,t,14,1140,1230,.26,.42,run=2.2,seed=8,move=u*900,x0=200,x1=3400) if u<2.4 else None; x=900+230*u; emu(c,x,1480,1.1,t,1,run=t*1.6,mood='smug',seed=9,gaze=(-.8,0)); tag(c,'GONE',640,760,t,G7,RED,size=170)
G7=tg('g7','left'); fx(T0('g7'),'run',.12,2.6,.08); fx(T0('g7')+.4,'clang',.08); fx(T0('g7')+.9,'clang',.07)
@S('h1')
def _(c,t,u,d): B(c,'paddock',1.03+.01*u); pte(c,240,1540,1.3,t,0,mood='wow',gaze=(.8,-.2),hands=((-104,-196),(60,-590))); [emu(c,x,y,.72,t+i,q,eat=1,seed=i+2) for i,(x,y,q) in enumerate(((620,1290,1),(860,1330,-1),(1180,1300,-1),(1400,1360,1)))]; emu(c,760,1260,.95,t,1,mood='calm',seed=8,gaze=(.8*math.sin(t*1.6),0)); tag(c,'THE LOOKOUT',700,730,t,H1,RED,size=104)
H1=tg('h1','lookout')
@S('h2')
def _(c,t,u,d): B(c,'paddock',1.15,0,0,2); [emu(c,x,1520,1.0,t+i,q,eat=1 if math.sin(t*4+i)>-.5 else .7,seed=i+2) for i,(x,q) in enumerate(((-260,1),(40,1),(1010,-1),(1330,-1)))]; emu(c,500,1500,1.38,t,1,mood='angry',seed=8,gaze=(.9*math.sin(t*2.2),0))
[fx(T0('h2')+.4+i*.35,'snap',.06) for i in range(9)]
@S('h3')
def _(c,t,u,d):
    q=max(0,t-at('h3','whole',off=-.2)); B(c,'paddock',1.05); r=q>0; [emu(c,x+q*760*(1 if x>300 else -1),1480,.95,t+i,(1 if x>300 else -1) if r else dd,run=t*2.4+i*.3 if r else 0,mood='wow',seed=i+2) for i,(x,dd) in enumerate(((160,1),(520,-1),(860,-1),(1160,-1)))]
    k=back(t,T0('h3')+.5,T0('h3')+.75); pte(c,-140,1500,1.15,t,1,mood='calm',gaze=(.8,0)) if k>0 and 0 else None; bushes(c,120,1560,1.0); (man(c,120,1900-250*k,1.1,t,hat='slouch',shirt=(168,150,90),skin='b',hair=(50,36,34),mood='calm' if not r else 'wow',gaze=(.8,0),seed=8),bushes(c,120,1590,1.1)) if k>0 else None; (dust(c,540,1470,t,10,1.8),dust(c,900,1470,t+.3,8,1.6)) if r else None
fx(at('h3','whole'),'run',.18,1.8,.06); fx(at('h3','whole'),'whoosh',.14,.5)
@S('h4')
def _(c,t,u,d): B(c,'desk',1.02); g=t>at('h4','guerrilla',off=-.2); paper(c,540,1080,-2,920,760); [ (line(c,[(x-26,y-26),(x+26,y+26)],12,(206,40,44)),line(c,[(x+26,y-26),(x-26,y+26)],12,(206,40,44))) for x,y in((540,1100),)]; q=ss(t,T0('h4')+.5,T0('h4')+2.6); [(emu(c,540+math.cos(a)*(330*q+70),1160+math.sin(a)*(200*q+30),.30,t+i,1 if math.cos(a)>0 else -1,run=t*2+i*.2,seed=i+2)) for i,a in enumerate(np.arange(0,6.2,.9))]; tag(c,'GUERRILLA TACTICS',540,750,t,H4,RED,size=100)
H4=tg('h4','guerrilla'); fx(T0('h4')+.5,'pencil',.08,.9)
@S('i1')
def _(c,t,u,d): g=t>at('i1','chase',off=-.25); B(c,'blue' if not g else 'outback',1.05); (major(c,540,2020,2.15,t,mood='calm',gaze=(-.6,-.6),hands=((-60,-400),(104,-196)),tilt=-6)) if not g else (emu(c,860,1500,1.15,t,1,run=t*2.2,mood='wow',seed=8,gaze=(-.8,0)),major(c,330,1500,1.2,t,mood='strain',walk=t*2.4,gaze=(.8,0),hands=((150,-380),(170,-330))),dust(c,240,1490,t,6,1.2)); tag(c,'CHASE IT!',540,740,t,I1,GRN,size=130)
I1=tg('i1','chase'); fx(I1,'run',.12,1.0,.1)
def truckgun(c,x,y,t,bump,fire=0,m='happy'): major(c,x-150,y-130,.86,t,mood=m,gaze=(.8,0),hands=((40,-330),(110,-320)),bob=1+3*bump,lean=bump*4*math.sin(t*19)); gun(c,x-60,y-170+(bump*12*math.sin(t*29)),.95,1,fire,t,rot=bump*14*math.sin(t*17)); truck(c,x,y,1.3,t,1,bump)
@S('i2')
def _(c,t,u,d): B(c,'outback',1.05); truckgun(c,500,1500,t,.15); tag(c,'GUN + TRUCK',540,700,t,I2,YEL,INK,size=110)
I2=tg('i2','machine'); fx(I2,'clang',.16); fx(T0('i2'),'engine',.12,2.0)
@S('i3')
def _(c,t,u,d): B(c,'rays',1.05); p2=t>at('i3','two',off=-.1); major(c,540,2020,2.15,t,mood='happy' if not p2 else 'calm',gaze=(0,0) if not p2 else (.7,0),hands=((-104,-196),(150,-470)) if not p2 else ((-104,-196),(104,-196))); tag(c,'2 PROBLEMS',540,720,t,I3,RED,size=130)
I3=tg('i3','two')
@S('i4')
def _(c,t,u,d): B(c,'paddock',1.12,-((t*600)%60)); truckgun(c,270,1500,t,.8,0,'strain'); [emu(c,900+i*230+60*u,1440+i*40,.95,t+i,1,run=t*2.5+i*.3,mood='smug',seed=8+i,gaze=(-.8,0)) for i in range(3)]; dust(c,-250,1500,t,8,1.5); tag(c,'1. TOO SLOW',540,690,t,I4,ORG,size=110)
I4=tg('i4','one'); fx(T0('i4'),'engine',.13,2.6); fx(T0('i4'),'run',.12,2.2,.07)
@S('i5')
def _(c,t,u,d): j=14*math.sin(t*27); B(c,'paddock',1.18,-((t*500)%60),j); truckgun(c,480,1540,t,1.6,t>at('i5','gunner') and t<at('i5','aim',off=.4),'wow'); dust(c,60,1540,t,9,1.7); tag(c,'2. TOO BUMPY',540,690,t,I5,ORG,size=110)
I5=tg('i5','two'); fx(T0('i5'),'engine',.13,4); [fx(T0('i5')+i*.37,'clang',.04) for i in range(9)]; fx(at('i5','gunner'),'burst',.22,9)
@S('j1')
def _(c,t,u,d): B(c,'baddirt',1.1,0,0,2); q=ss(t,T0('j1')+.3,T0('j1')+1.7); r=np.random.default_rng(4); Q=[(r.normal(540,230),r.uniform(0,1),r.uniform(-90,90)) for _ in range(260)]; [ (c.save(),c.translate(x,1560-(300*math.exp(-((x-540)/260)**2))*w),c.rotate(a),rect(c,-9,-26,18,52,(236,190,72),5,.1,i%7),c.restore()) for i,(x,w,a) in enumerate(Q[:int(260*q)])]; tag(c,'2,500 BULLETS',540,760,t,J1,RED,size=140)
J1=tg('j1','2500'); [fx(T0('j1')+.4+i*.09,'coin',.022) for i in range(16)]
@S('j2')
def _(c,t,u,d): B(c,'farm',1.15,0,0,3); [farmer(c,i,x,1560,1.35,t,mood='angry' if t>at('j2','nobody') else 'calm',talk=(.5+.5*math.sin(t*20+i*2)) if t>at('j2','some') else 0,gaze=((.8,-.8)[k],0)) for k,(i,x) in enumerate(((1,240),(4,840)))]; bubble(c,'50!',240,690,t,at('j2','fifty'),(0,110),110); bubble(c,'500!',830,690,t,at('j2','five'),(0,110),110)
fx(at('j2','fifty'),'pop',.14); fx(at('j2','five'),'pop',.14); fx(at('j2','nobody'),'cheer',.05,1.2,5)
@S('j3')
def _(c,t,u,d): B(c,'outback',1.12,0,0,2); major(c,540,1560,1.45,t,mood='happy',hands=((-104,-196),(150,-500))); pte(c,150,1540,1.2,t,0,mood='tired'); pte(c,930,1540,1.2,t,1,mood='tired'); tag(c,'HUMANS HURT: 0',540,720,t,J3,GRN,size=112)
J3=tg('j3','none')
@S('j3b')
def _(c,t,u,d):
    k=t>at('j3b','army',off=-.3)
    if not k: B(c,'rays',1.05); emu(c,440,1540,1.45,t,1,mood='angry',seed=8); [ (c.save(),c.translate(60+((t*1500+i*260)%330),1040+i*36),rect(c,-22,-8,44,16,(236,190,72),5,0),c.restore()) for i in range(4)]; tag(c,'TANK MODE',760,740,t,J3b,ORG,size=100,rot=4)
    else: B(c,'outback',1.05); [ (emu(c,x,1500,.92,t+i*.01,1,run=0,mood='angry',seed=8+i),(lambda hx,hy:(shp(c,((hx-60,hy),(hx-52,hy-44),(hx,hy-72),(hx+52,hy-44),(hx+60,hy)),(112,134,70),8,.1,3),rect(c,hx-76,hy-6,152,18,(128,150,82),7,0)))(x+.92*(112+8*math.sin((t+i*.01)*2.1+8+i)),1500-.92*648)) for i,x in enumerate((-330,-60,210,480,750,1020,1290))]; major(c,540,1640,.8,t,mood='happy',hands=((-150,-480),(150,-480))) if 0 else None
J3b=tg('j3b','tanks'); [fx(T0('j3b')+.6+i*.13,'coin',.035) for i in range(8)]; fx(at('j3b','army'),'drumm',.2,1.0)
@S('j4')
def _(c,t,u,d):
    p=t>at('j4','politicians',off=-.3); o=t>at('j4','army',off=-.3)
    if not p: B(c,'desk',1.02); k=ss(t,T0('j4'),T0('j4')+.35); c.save(); c.translate(540,1060); c.rotate(-4+360*(1-k)); c.scale(.2+.8*k,.2+.8*k); c.translate(-540,-1060); paper(c,540,1060,0,880,820,(240,234,216)); txt(c,'THE DAILY NEWS',540,740,84,center=True); line(c,[(130,770),(950,770)],7); txt(c,'EMUS 1, ARMY 0',540,900,104,(170,30,34),center=True); c.save(); c.clipRect(skia.Rect.MakeXYWH(140,940,400,480)); c.drawPaint(P((206,196,170))); emu(c,250,1500,.95,t,1,mood='smug',seed=8,fea=(130,120,110)); c.restore(); [line(c,[(580,970+i*46),(940,970+i*46)],7,(150,140,124),i) for i in range(10)]; c.restore()
    elif not o: B(c,'parliament',1.05); [man(c,x,1520,1.15,t,hat='bowler' if i%2 else 'none',shirt=((58,60,84),(96,60,60),(60,90,80),(90,80,110))[i],pants=(58,58,70),coat=True,belt=False,hair=((150,140,130),(60,44,40))[i%2],mood='angry',talk=.5+.5*math.sin(t*21+i*2),gaze=(.8*(1 if i%2 else -1),0),seed=9+i,hands=((-104,-196),(140,-450+30*math.sin(t*9+i)))) for i,x in enumerate((140,520,900,1290))]
    else: B(c,'outback',1.05); q=t-at('j4','army'); truck(c,380-380*q,1400,1.1,t,-1,.6); emu(c,900,1500,1.15,t,-1,mood='smug',seed=8); emu(c,1290,1500,1.05,t,-1,mood='smug',seed=9)
fx(T0('j4'),'whoosh',.14,.5); fx(T0('j4')+.35,'stamp',.2); fx(at('j4','politicians'),'cheer',.05,1.3,6); fx(at('j4','army'),'engine',.10,2)
@S('j5')
def _(c,t,u,d): B(c,'rays',1.08); emu(c,430,1540,1.18,t,1,mood='smug',seed=8); limb(c,[(520,690),(545,740),(560,800)],10,RED,5,False) if 0 else None; tag(c,'ROUND 1: EMUS',540,700,t,J5,RED,size=130); [c.drawRect(skia.Rect.MakeXYWH(-420+(i*137)%1900,560+((i*211+t*420)%1080),16,26),P(((255,206,60),(60,130,214),(214,50,44),(90,180,100))[i%4])) for i in range(80)]
J5=tg('j5','round'); fx(J5,'cheer',.10,1.7); fx(J5,'clap',.07,1.6)
@S('k1')
def _(c,t,u,d): B(c,'field',1.05); [emu(c,x,1480,1.0,t+i,q,eat=1 if math.sin(t*4+i*2)>-.2 else .4,seed=i+3) for i,(x,q) in enumerate(((-280,1),(120,1),(900,-1),(1320,-1)))]; emu(c,480,1500,1.2,t,1,mood='smug',seed=8); wheat_front(c,1530)
[fx(T0('k1')+.5+i*.22,'snap',.07) for i in range(8)]
@S('k2')
def _(c,t,u,d): B(c,'baddirt',1.05); b=t>at('k2','farmers',off=-.2); shp(c,ell(900,640,86,86,20),(255,214,80),9,.05) if not b else None; (mob(c,t,9,1240,1480,.6,1.0,seed=11,mood='angry')) if not b else [farmer(c,i,x,1520,1.2,t,mood='sad',gaze=(0,-.4),hands=((-30,-330),(30,-330))) for i,x in((3,-180),(4,1260),(0,190),(2,890),(1,540))]
fx(T0('k2'),'crickets',.015,2.5)
@S('k3')
def _(c,t,u,d): x=ss(u,0,1.1); B(c,'outback',1.05); truckgun(c,-700+1200*x,1500,t,1-x,0,'happy'); tag(c,"HE'S BACK",560,690,t,K3,GRN,size=140)
K3=tg('k3','back'); fx(T0('k3'),'engine',.13,1.6)
@S('k4')
def _(c,t,u,d): B(c,'desk',1.02); paper(c,540,1080,-1,900,760); txt(c,'EMUS PER WEEK',540,790,72,center=True); [ (rect(c,190+i*190,1390-h*ss(t,T0('k4')+.4+i*.5,T0('k4')+.8+i*.5),130,max(6,h*ss(t,T0('k4')+.4+i*.5,T0('k4')+.8+i*.5)),cl,8,.08,i)) for i,(h,cl) in enumerate(((70,(150,150,166)),(170,ORG),(300,ORG),(480,RED)))]; line(c,[(140,1394),(950,1394)],9); tag(c,'100 A WEEK',400,920,t,K4,RED,size=96)
K4=tg('k4','hundred'); [fx(T0('k4')+.45+i*.5,'pop',.08) for i in range(4)]
@S('k5')
def _(c,t,u,d):
    B(c,'desk',1.02); paper(c,540,1070,2,840,820); txt(c,'FINAL REPORT',540,780,88,center=True); line(c,[(150,810),(930,810)],6)
    for w,s_,y in(('986','986 EMUS',980),('9860','9,860 BULLETS',1150)): k=back(t,at('k5',w),at('k5',w)+.2); (c.save(),c.translate(540,y),c.scale(k,k),txt(c,s_,0,0,130,(40,60,140),center=True),c.restore()) if k>0 else None
    stamp(c,'OFFICIAL',700,1340,t,at('k5','9860',off=1.3),90,-8)
fx(at('k5','986'),'pencil',.1,.3); fx(at('k5','9860'),'pencil',.1,.3); fx(at('k5','9860',off=1.3),'stamp',.32)
@S('k5b')
def _(c,t,u,d): B(c,'parliament',1.15,0,0,3); [man(c,x,1540,1.25,t,hat=h,shirt=cl,coat=True,belt=False,skin='c',hair=(150,120,100),mood='angry',talk=.5+.5*math.sin(t*18+i),seed=20+i,hands=((-90,-560),(90,-560))) for i,(x,h,cl) in enumerate(((160,'bowler',(90,60,90)),(540,'none',(60,100,90)),(920,'flat',(120,80,60))))]; [ (rect(c,x-160,690,320,140,(255,252,240),8,.02,3),txt(c,s_,x,784,68,(206,40,44),center=True)) for x,s_ in((160,'SHAME!'),(540,'SAVE EMUS'),(920,'BOO!'))]
fx(T0('k5b'),'cheer',.08,1.8)
@S('k6')
def _(c,t,u,d): B(c,'blue',1.05); [ (c.save(),c.translate(210+i*74,1010),rect(c,-18,-50,36,100,(236,190,72),7,.1,i),c.restore()) for i in range(10) if t>T0('k6')+.1+i*.07]; txt(c,'=',540,1200,120,(255,252,240),center=True); emu(c,520,1530,.55,t,1,seed=8); tag(c,'HMM...',800,1300,t,K6,ORG,size=120,rot=6); tag(c,'10 PER BIRD',540,760,t,K6b,RED,size=120)
K6=tg('k6','suspicious'); K6b=tg('k6','ten'); [fx(T0('k6')+.1+i*.07,'coin',.03) for i in range(10)]
@S('k7')
def _(c,t,u,d): B(c,'desk',1.02); paper(c,540,1080,0,940,800); [ (rect(c,130+i*42,860+j*52,34,44,(214,50,44) if (j*20+i)==0 else (240,190,90),4,0)) for i in range(20) for j in range(10)]; tag(c,'986',230,800,t,K7,RED,size=90); tag(c,'20,000',700,1130,t,K7b,ORG,size=150)
K7=at('k7','right'); K7b=tg('k7','20')
@S('k8')
def _(c,t,u,d): B(c,'field',1.05-.0*u); mob(c,t,30,1120,1500,.32,.95,seed=5,eat=1); wheat_front(c,1545)
[fx(T0('k8')+.4+i*.17,'snap',.07) for i in range(14)]
@S('l1')
def _(c,t,u,d): B(c,'office',1.05); minister(c,870,1500,1.25,t,mood='tired',gaze=(-.8,0)); farmer(c,1,250,1500,1.2,t,mood='sad',gaze=(.8,0),hands=((40,-340),(90,-340))); farmer(c,0,-150,1500,1.1,t,mood='sad',gaze=(.8,0)); [tag(c,s_,540,720+i*130,t,L1[i],(ORG,BLU,GRN)[i],size=104,rot=(-3,2,-2)[i]) for i,s_ in enumerate(('1934','1943','1948'))]
L1=[tg('l1','1934'),tg('l1','43'),tg('l1','48')]
@S('l2')
def _(c,t,u,d): B(c,'office',1.5,-300,-60,6); minister(c,540,2060,2.2,t,mood='angry',gaze=(.6*math.sin(t*9),0),tilt=5*math.sin(t*9)); [tag(c,'NO.',(230,540,850)[i],(740,690,740)[i],t,L2[i],RED,size=150,rot=(-6,2,6)[i]) for i in range(3)]
L2=[at('l2','no',i) for i in range(3)]; [fx(q,'stamp',.3) for q in L2]
@S('l2b')
def _(c,t,u,d): B(c,'farm',1.1,0,0,2); [ (rect(c,560+(i%3)*150-(i//3)*0,1390-(i//3)*130,146,126,(150,130,80),8,.04,i),txt(c,'.303',632+(i%3)*150,1470-(i//3)*130,54,(60,50,30),center=True)) for i in range(9)]; man(c,410,1530,1.2,t,hat='slouch',shirt=KA,mood='happy',gaze=(-.8,0),hands=((-160,-330),(150,-300)),seed=2,tash=(110,66,38)); farmer(c,1,60,1530,1.2,t,mood='wow',gaze=(.8,0)); tag(c,'500,000 BULLETS',540,720,t,L2b,RED,size=110)
L2b=tg('l2b','half'); fx(T0('l2b')+1,'woodk',.12)
@S('l3')
def _(c,t,u,d): B(c,'blue',1.05); emu(c,400,1560,1.5,t,1,mood='calm',seed=8,gaze=(0,-.5)); f.tags.append((('?',860,860,t,T0('l3')+.3,YEL,INK),dict(size=260,rot=8)))
fx(T0('l3')+.3,'boing',.08)
@S('l4')
def _(c,t,u,d): B(c,'office',1.05); man(c,860,1500,1.25,t,hat='flat',shirt=(70,110,96),coat=True,belt=False,skin='c',mood='happy',gaze=(-.8,0),seed=14,hands=((-150,-330),(104,-196))); farmer(c,4,250,1500,1.25,t,mood='happy',gaze=(.8,0),hands=((-104,-196),(150,-330))); [ (c.save(),c.translate(540,1110-i*20),shp(c,ell(0,0,62,22,18),(250,206,74),7,.1,3),c.restore()) for i in range(int(3+6*ss(t,T0('l4')+.4,T0('l4')+3)))]; tag(c,'CASH FOR EMUS',540,720,t,L4,GRN,size=100,t1=at('l4','more')-.1); tag(c,'57,000+ BIRDS',540,740,t,L4b,RED,size=128)
L4=tg('l4','cash'); L4b=tg('l4','57'); [fx(T0('l4')+.5+i*.2,'coin',.07) for i in range(10)]
@S('l5')
def _(c,t,u,d): B(c,'rays',1.05+.1*u); [emu(c,x,1560,1.1,t+i,q,mood='wow',seed=8+i,gaze=(0,-.7)) for i,(x,q) in enumerate(((60,1),(940,-1),(-300,1),(1320,-1)))]; major(c,520,1560,1.2,t,mood='wow',gaze=(0,-.7))
fx(T0('l5'),'drumm',.2,1.6,60); fx(T0('l5')+.8,'drumm',.24,1.6,64)
@S('l6')
def _(c,t,u,d): sx,sy=shake(t,T0('l6')+.25,26); q=ss(t,T0('l6')+.05,T0('l6')+.25); B(c,'paddock',1.05,sx,sy); c.save(); c.translate(sx,sy-900*(1-q)); fence(c,1500,560,(176,130,86),step=210,wire=9); c.restore(); tag(c,'A FENCE.',540,730,t,T0('l6')+.3,GRN,size=170)
fx(T0('l6')+.24,'stamp',.42); fx(T0('l6')+.24,'sub',.3); fx(T0('l6')+.4,'shing',.07)
@S('l7')
def _(c,t,u,d): B(c,'paddock',1.05); [emu(c,x,1480,1.05,t+i,q,mood='angry' if i%2 else 'calm',seed=8+i,gaze=(0,0)) for i,(x,q) in enumerate(((140,1),(560,1),(980,-1),(-280,1),(1330,-1)))]; fence(c,1530,620,(176,130,86),step=210,wire=10)
fx(T0('l7')+.6,'boing',.07); fx(T0('l7')+1.2,'boing',.06)
@S('m1')
def _(c,t,u,d): B(c,'blue',1.05); major(c,540,2040,2.15,t,mood='calm',gaze=(.7,0) if u>.8 else (0,0))
def roo(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); K=(196,120,72); limb(c,[(-40,-120),(-150,-30),(-260,-20)],44,K,8); shp(c,((-60,-330),(20,-420),(90,-380),(110,-250),(90,-90),(0,-40),(-90,-90),(-100,-210)),K,8,.08,2); shp(c,ell(20,-190,56,90,16),lt(K,.4),0,0); shp(c,ell(-10,-60,90,70,16),K,8,.08); shp(c,ell(40,-16,90,22,12),K,8,0); limb(c,[(70,-330),(130,-290),(176,-330)],28,K,8); limb(c,[(40,-380),(60,-470)],50,K,8); [shp(c,((a,-560),(a-24,-650),(a+4,-690),(a+26,-650),(a+22,-560)),K,8,.1) for a in(10,64)]; shp(c,ell(66,-520,72,58,16),K,8,.08); shp(c,ell(116,-500,40,32,12),lt(K,.3),7,0); shp(c,ell(146,-510,14,10,8),(40,26,30),5,0); [ (c.drawCircle(a,-540,19,P((255,253,246))),c.drawCircle(a+3,-538,10,P((20,14,16))),c.drawCircle(a,-540,19,P(INK,255,6))) for a in(40,84)]; c.restore()
def shield(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); shp(c,((-150,-220),(0,-236),(150,-220),(150,20),(90,130),(0,190),(-90,130),(-150,20)),(244,236,214),10,0,3,1,60); cl=((214,50,44),(60,110,190),(240,196,70),(70,150,96),(240,196,70),(206,90,60)); [ (rect(c,-128+(i%3)*88,-196+(i//3)*150,80,140,cl[i],6,.05,i)) for i in range(6)]; st=[(0+ (92 if i%2==0 else 40)*math.sin(i*math.pi/7),-330-(92 if i%2==0 else 40)*math.cos(i*math.pi/7)) for i in range(14)]; shp(c,st,(250,206,74),8,.08,2,.5,200,False); c.restore()
@S('m2')
def _(c,t,u,d): B(c,'rays',1.05); shield(c,540,1230,1.15,t); k=back(t,at('m2','kangaroo',off=-.2),at('m2','kangaroo',off=.1)); roo(c,210-700*(1-min(k,1.1)),1480,1.05,t) if k>0 else None; tag(c,'COAT OF ARMS',540,680,t,M2,BLU,size=96)
M2=tg('m2','coat'); fx(at('m2','kangaroo'),'boing',.09)
@S('m3')
def _(c,t,u,d): B(c,'rays',1.05); shield(c,540,1230,1.15,t); roo(c,210,1480,1.05,t); t0=at('m3','emu',off=-.15); q=ss(t,t0,t0+.25); sx,sy=shake(t,t0+.22,20); emu(c,850+700*(1-q)+sx,1490+sy,1.02,t,-1,mood='smug',seed=8); tag(c,'AN EMU.',830,700,t,t0+.2,RED,size=120)
fx(at('m3','emu'),'stamp',.36); fx(at('m3','emu'),'sub',.26)
@S('m4')
def _(c,t,u,d): B(c,'rays',1.4,0,0,4); emu(c,800,2170,2.2,t,-1,mood='smug',seed=8,gaze=(-.2,0))
fx(T0('m4')+.3,'drumm',.2,.8)
@S('m5')
def _(c,t,u,d): B(c,'rays',1.05); shield(c,540,1230,1.0,t); roo(c,230,1450,.92,t); emu(c,840,1450,.92,t,-1,mood='smug',seed=8); major(c,-230,1500,1.0,t,mood='sad',gaze=(.8,0)); pte(c,1310,1500,1.0,t,0,mood='sad',gaze=(-.8,0)); tag(c,'WAR WITH THEIR OWN LOGO',540,680,t,M5,RED,size=80)
M5=tg('m5','logo'); fx(M5,'stamp',.3); fx(M5+.3,'clap',.06,1.3)
MISS=[k for k,_ in f.CUT if k not in f.F]
REELS=dict(r1=(['a1-a4','f1-g7'],('THE ARMY','VS 20,000 EMUS')),r2=(['h1-j5'],('THE EMUS','HAD A LOOKOUT')),r3=(['a1','a4','k5','k6','k7','k8','l1-m5'],('WHO BEAT','THE EMUS?')))
def covers():
    def d1(c): B(c,'outback',1.05); mob(c,.4,18,1180,1330,.36,.6,seed=4); emu(c,60,1700,1.35,.4,1,mood='smug',seed=8); emu(c,1010,1700,1.35,.4,-1,mood='smug',seed=9); major(c,540,1720,1.45,.4,mood='wow'); gun(c,540,1740,1.1,1)
    def d2(c): B(c,'paddock',1.05); [emu(c,x,1650,1.0,1+i,q,eat=1,seed=i+2) for i,(x,q) in enumerate(((60,1),(1000,-1),(-300,1),(1350,-1)))]; emu(c,460,1660,1.5,.4,1,mood='angry',seed=8)
    def d3(c): B(c,'rays',1.05); shield(c,540,1330,1.25,0); roo(c,200,1640,1.15,0); emu(c,870,1640,1.12,.4,-1,mood='smug',seed=8)
    def dh(c): B(c,'outback',1.05); mob(c,.4,24,1240,1330,.36,.5,seed=4); emu(c,-190,1680,1.35,.4,1,mood='smug',seed=8); emu(c,1290,1680,1.35,.4,-1,mood='angry',seed=9); major(c,540,1830,1.3,.4,mood='wow'); gun(c,860,1600,1.2,1)
    f.cover(D+'/cover-r1.jpg','v',d1,'THE ARMY','VS 20,000 EMUS',190,138); f.cover(D+'/cover-r2.jpg','v',d2,'THE EMUS','HAD A LOOKOUT',190,142); f.cover(D+'/cover-r3.jpg','v',d3,'WHO BEAT','THE EMUS?',190,180); f.cover(D+'/cover-long.jpg','h',dh,'ARMY VS','20,000 EMUS',190,170,725)
if __name__=='__main__':
    a=sys.argv
    if MISS: print('MISSING',MISS)
    if a[1]=='sheet': f.sheet('h','h'); f.sheet('v','v',cols=9,w=230)
    if a[1]=='at': f.sheet(a[2],a[3],[float(x) for x in a[4:]],cols=6)
    if a[1]=='mix': f.mix(D+'/mix.wav'); f.audio(D+'/long.wav',[[0,f.END]]); [f.audio(f'{D}/{k}.wav',f.seg(v[0])) for k,v in REELS.items()]; print(f.END,{k:round(sum(b-a for a,b in f.seg(v[0])),1) for k,v in REELS.items()})
    if a[1]=='covers': covers()
    if a[1]=='long': f.rlist(f'{D}/long_{a[2]}.mp4','h',[[0,round(f.END*30)/30]],int(a[2]),int(a[3]))
    if a[1] in REELS: v=REELS[a[1]]; f.rlist(f'{D}/{a[1]}_{a[2]}.mp4','v',f.seg(v[0]),int(a[2]),int(a[3]),title=v[1])
