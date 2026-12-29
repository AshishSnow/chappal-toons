import sys; sys.path.insert(0,'/home/claude/doc'); import stage; from stage import *
D='/home/claude/doc/lustig'; stage.BGDIR=D
f=Film(D,('HE SOLD THE','EIFFEL TOWER')); S=f.scene; X=f.SFX; at=f.at; tag=f.tag; T0=lambda k:f.T[k][0]
def fx(t,n,g,*a): X.append((t,n,g,*a))
RED=(214,50,44);BLU=(60,130,214);ORG=(238,150,40);YEL=(255,206,60);GRN=(70,150,84);PUR=(130,80,170)
def tg(k,word,n=0,off=0): t0=at(k,word,n,off); fx(t0-.08,'whoosh',.07,.2); fx(t0+.03,'pop',.13); fx(t0+.06,'woodk',.07); return t0
NV=(52,70,130)
def vic(c,x,y,s,t,**k): man(c,x,y,s,t,**{**dict(hat='fedora',hair=(46,34,36),shirt=NV,pants=(44,56,104),coat=True,belt=False,seed=2,skin='c'),**k})
def poi(c,x,y,s,t,**k): man(c,x,y,s,t,**{**dict(hat='bowler',hair=(120,72,40),tash=(120,72,40),shirt=(134,92,64),pants=(96,70,56),coat=True,belt=False,seed=6),**k})
def cop(c,x,y,s,t,i=0,**k): man(c,x,y,s,t,**{**dict(hat='police',hair=(80,50,36),shirt=(52,66,120),pants=(44,54,96),skin='abc'[i%3],seed=11+i*3,tash=(80,50,36) if i%2==0 else None),**k})
def cap(c,x,y,s,t,**k): man(c,x,y,s,t,**{**dict(hat='fedora',hair=(40,30,30),shirt=(150,150,164),pants=(110,110,126),coat=True,belt=False,seed=14,skin='a'),**k}) 
def wife(c,x,y,s,t,**k): man(c,x,y,s,t,**{**dict(hat='none',hair=(170,70,50),shirt=(190,80,120),pants=(150,60,96),belt=False,seed=17,skin='c'),**k})
def gent(c,i,x,y,s,t,**k): cl,h,ha=(((110,84,70),'bowler',(150,140,130)),((80,100,90),'fedora',(60,44,40)),((120,70,80),'bowler',(40,30,34)),((90,90,120),'none',(210,206,200)),((134,92,64),'bowler',(120,72,40)))[i%5]; man(c,x,y,s,t,**{**dict(hat=h,hair=ha,tash=ha if i!=2 else None,shirt=cl,pants=dk(cl),coat=True,belt=False,skin='abc'[i%3],seed=20+i*3),**k})
def tower(c,x,y,s,colr=(150,104,74),lw=8):
    c.save(); c.translate(x,y); c.scale(s,s); shp(c,((-250,0),(-150,-250),(-92,-400),(-50,-620),(-20,-900),(20,-900),(50,-620),(92,-400),(150,-250),(250,0),(150,0),(100,-120),(0,-180),(-100,-120),(-150,0)),colr,lw,.07,2,1.6,60,False)
    for a,b in(((-120,-60),(-170,-190)),((120,-60),(170,-190))): line(c,[a,b],5,dk(colr,.6))
    for y0,w0,y1,w1 in((-270,142,-390,96),(-420,88,-510,68),(-520,66,-610,52),(-630,48,-720,36),(-730,34,-820,24)): c.drawLine(-w0+8,y0,w1-8,y1,P(dk(colr,.6),255,5)); c.drawLine(w0-8,y0,-w1+8,y1,P(dk(colr,.6),255,5))
    for yy,w in((-255,176),(-405,112),(-630,62)): rect(c,-w,yy-14,2*w,28,lt(colr,.12),lw*.85,0,3)
    rect(c,-26,-930,52,34,lt(colr,.12),lw*.8,0); line(c,[(0,-930),(0,-1010)],8); c.restore()
def bill(c,x,y,s,rot=0,txt_='100',colr=(150,196,130)): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rect(c,-150,-66,300,132,colr,8,.02,3); rect(c,-130,-48,260,96,lt(colr,.2),4,0,3); shp(c,ell(0,0,40,42,14),lt(colr,.5),5,0,2,1); txt(c,txt_,-120,18,46,(50,90,50)); txt(c,txt_,62,18,46,(50,90,50)); txt(c,'$',-13,20,52,(50,90,50)); c.restore()
def mbox(c,x,y,s,t,knob=0):
    c.save(); c.translate(x,y); c.scale(s,s); rect(c,-230,-240,460,240,(170,100,58),9,.03); rect(c,-206,-216,412,190,(190,120,72),6,0); rect(c,-130,-190,260,22,(50,34,34),6,0); 
    for i,q in enumerate((-130,0,130)): shp(c,ell(q,-90,40,40,16),(230,190,90),7,.1,3,1); a=knob*(1+i*.4)+i; c.drawLine(q,-90,q+32*math.cos(a),-90+32*math.sin(a),P(INK,255,8))
    rect(c,-250,-6,500,26,(130,74,44),8,0); c.restore()
def limo(c,x,y,s,t,d=1,bump=0,colr=(46,48,66)):
    c.save(); c.translate(x,y); c.scale(s*d,s); j=bump*5*math.sin(t*25); c.translate(0,j); shp(c,((-360,-150),(-340,-190),(-300,-330),(90,-330),(130,-200),(330,-180),(350,-80),(-370,-80)),colr,9,.04,2,1.6,60,False); [rect(c,a,-304,w,96,(180,222,236),7,0) for a,w in((-280,100),(-164,110),(-38,110))]; line(c,[(-172,-300),(-172,-90)],6); line(c,[(-46,-300),(-46,-90)],6); shp(c,ell(336,-146,22,26,12),(255,236,160),7,0); rect(c,-390,-92,770,20,(210,200,180),7,0); c.translate(0,-j)
    for wx in(-240,220): shp(c,ell(wx,-54,64,64,20),(40,38,46),8,0,3,1); shp(c,ell(wx,-54,32,32,14),(226,222,214),7,0,3,1); a=t*14*bool(bump); [c.drawLine(wx,-54,wx+28*math.cos(a+k*1.57),-54+28*math.sin(a+k*1.57),P(INK,255,5)) for k in range(4)]
    c.restore()
def news(c,x,y,s,head,sub,rot=0,pic=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rect(c,-406,-456,812,920,(70,36,30),0); rect(c,-420,-470,840,920,(240,234,216),9,.02,3); txt(c,'LE JOURNAL',0,-380,84,center=True); line(c,[(-390,-355),(390,-355)],7); txt(c,head,0,-245,96,(170,30,34),center=True); txt(c,sub,0,-170,54,(60,50,50),center=True)
    if pic: c.save(); c.clipRect(skia.Rect.MakeXYWH(-385,-130,370,540)); c.drawPaint(P((206,196,170))); pic(c); c.restore(); c.drawRect(skia.Rect.MakeXYWH(-385,-130,370,540),P(INK,255,7))
    [line(c,[(10,-105+i*46),(385,-105+i*46)],7,(150,140,124),i) for i in range(12)]; c.restore()
def phonepaper(): pass
@sset
def paris():
    A,s,c=start('day',.60); tower(c,820,1170,.62); r=np.random.default_rng(3); x=-580
    while x<1640: w=r.uniform(120,190); h=r.uniform(130,250); (None if 640<x+w/2<1000 else (rect(c,x,1160-h,w,h,((236,214,180),(226,196,168),(240,226,200))[int(x)%3],8,.03,int(x)+600),shp(c,((x-6,1160-h),(x+16,1110-h),(x+w-16,1110-h),(x+w+6,1160-h)),(110,120,150),7,0,3,1,60,False),[rect(c,x+18+i*44,1160-h+30+j*66,24,38,(130,170,196),5,0) for i in range(int((w-20)//44)) for j in range(int((h-30)//66))])); x+=w+6
    ground(c,1160,(204,190,170),4); [line(c,[(-600,y),(1680,y+4)],4,(176,160,142),int(y),1) for y in(1230,1330,1470,1650,1860)]; return A,s
@sset
def paris2():
    global tower; T=tower; tower=lambda *a,**k:None
    try: return paris()
    finally: tower=T
@sset
def cafe():
    A,s,c=flat((180,70,70)); rect(c,-600,560,2300,620,(150,54,58),0); [rect(c,-420+i*420,620,300,420,(250,232,196),9,0) or rect(c,-396+i*420,644,252,372,(160,206,226),7,0) for i in range(5)]; tower(c,612,1016,.34); 
    for i in range(-3,12): shp(c,((i*170-100,500),(i*170+70,500),(i*170+70,590),(i*170-15,630),(i*170-100,590)),(250,244,232) if i%2 else (214,60,56),8,0,i+5,1.4,60)
    ground(c,1190,(206,190,166),4); return A,s
@sset
def hotel():
    A,s,c=flat((226,190,120)); [rect(c,x,-80,8,1400,(206,166,96),0) for x in range(-520,1640,130)]; [rect(c,-440+i*520,640,250,430,(170,110,60),9,0) or rect(c,-416+i*520,664,202,382,(150,190,224),7,0) or shp(c,((-470+i*520,620),(-430+i*520,620),(-400+i*520,900),(-450+i*520,1090),(-480+i*520,1090)),(180,50,60),8,.1,3) or shp(c,((-160+i*520,620),(-200+i*520,620),(-230+i*520,900),(-180+i*520,1090),(-150+i*520,1090)),(180,50,60),8,.1,3) for i in range(4)]
    ground(c,1280,(170,60,66),4,0); [shp(c,((x,1400),(x+50,1430),(x,1460),(x-50,1430)),(230,180,90),6,0) for x in range(-480,1640,220)]; rect(c,-560,1220,2240,64,(250,240,216),8,0); return A,s
@sset
def lounge(): 
    A,s,c=flat((86,120,110)); [line(c,[(x,-80),(x,1300)],5,(72,104,94),int(x+600),1) for x in range(-520,1640,110)]; ground(c,1300,(150,92,62),4,60); rect(c,-560,1230,2240,74,(116,70,48),8,0); rect(c,-260,690,250,300,(214,170,80),9,.04); rect(c,-236,714,202,252,(150,196,220),6,0); rect(c,1070,700,300,270,(116,70,48),9,0); [rect(c,1094,724+j*82,252,12,(150,96,64),4,0) for j in(1,2)]; [rect(c,1100+(i%7)*36,740+(i//7)*82,24,62,((180,60,60),(70,110,160),(220,180,80),(90,140,100))[i%4],5,0,i) for i in range(14)]; return A,s
@sset
def station(): A,s,c=start('dusk',.60); ridge(c,1040,20,(110,90,140),3); ground(c,1250,(150,136,140),4); rect(c,-600,1170,2300,40,(90,80,90),8,0); return A,s
@sset
def alps(): A,s,c=start('day',.60); shp(c,((-600,1300),(-420,860),(-260,980),(-60,700),(140,960),(330,800),(560,1000),(760,680),(980,960),(1180,820),(1400,1000),(1680,860),(1680,1400)),(170,180,206),9,.03,2,2,60,False); [shp(c,((a-70,b+110),(a,b),(a+74,b+110),(a+30,b+92),(a,b+124),(a-34,b+92)),(250,252,255),7,0) for a,b in((-60,700),(760,680),(1180,820))]; ridge(c,1120,18,(120,176,110),4); ground(c,1180,(150,196,110),5); rect(c,1080,980,260,200,(214,160,100),9,.05); shp(c,((1040,990),(1210,860),(1380,990)),(160,80,60),9,0,2,1,60,False); rect(c,1180,1060,60,120,(110,64,44),7); return A,s
@sset
def chicago():
    A,s,c=flat((96,52,60)); [line(c,[(x,-80),(x,1300)],6,(80,40,50),int(x+600),1) for x in range(-520,1640,150)]; ground(c,1290,(84,60,72),4,40); rect(c,-560,1216,2240,76,(66,38,44),8,0); rect(c,-120,650,330,390,(66,38,44),9,0); rect(c,-94,676,278,338,(50,60,110),7,0); [rect(c,-84+i*46,900-(i*53%120),36,114+(i*53%120),(34,38,70),0) for i in range(6)]; [rect(c,-76+i*46,920+(i*37%60),10,12,(255,220,120),0) for i in range(6)]; rect(c,880,660,300,220,(214,170,80),9,.04); rect(c,904,684,252,172,(130,170,150),6,0); return A,s
@sset
def vault(): A,s,c=flat((120,132,150)); [rect(c,-560+i*176,500+j*150,160,134,(150,162,182),7,.05,i+j) or c.drawCircle(-560+i*176+80,567+j*150,14,P((230,196,96))) or c.drawCircle(-560+i*176+80,567+j*150,14,P(INK,255,5)) for i in range(13) for j in range(6)]; ground(c,1380,(96,104,122),4,30); return A,s
@sset
def street():
    A,s,c=start('day',.60); r=np.random.default_rng(7); x=-600
    while x<1660: w=r.uniform(170,260); h=r.uniform(420,820); cl=((190,110,90),(170,130,110),(150,120,130),(200,150,110))[int(abs(x))%4]; rect(c,x,1200-h,w,h,cl,8,.03,int(x)+700); [rect(c,x+20+i*54,1200-h+30+j*90,30,50,(170,206,222) if (i+j)%3 else (255,226,140),5,0) for i in range(int((w-30)//54)) for j in range(int((h-40)//90))]; x+=w
    ground(c,1200,(150,146,154),4,40); return A,s
@sset
def jail(): A,s,c=start('day',.60); rect(c,-120,-100,1320,1500,(186,120,92),10,.02); r=np.random.default_rng(5); [rect(c,-110+r.uniform(0,1220),-90+r.uniform(0,1400),70,26,(170,102,78),0) for _ in range(130)]; [rect(c,x,y,190,230,(90,96,116),9,0) or [rect(c,x+22+i*42,y+6,14,220,(60,64,80),5,0) for i in range(4)] for x in(40,800) for y in(330,720,1080)]; rect(c,430,640,220,270,(60,50,66),9,0); ground(c,1400,(150,146,154),4,40); return A,s
@sset
def cellroom(): A,s,c=flat((130,136,150)); r=np.random.default_rng(5); [rect(c,-560+i*150+(j%2)*70,-60+j*90,140,80,(142,148,164),5,0,i) for i in range(16) for j in range(16)]; ground(c,1300,(104,106,122),4,40); rect(c,360,640,360,340,(150,200,226),9,0); [rect(c,396+i*66,640,16,340,(70,74,90),6,0) for i in range(5)]; rect(c,900,1160,520,60,(110,90,80),8,0); rect(c,900,1100,520,66,(236,232,222),8,.03); return A,s
@sset
def rock(): A,s,c=start('rain',.60,seed=9); shp(c,((-600,1200),(1680,1200),(1680,2000),(-600,2000)),(70,110,140),8,0,2); shp(c,((-60,1240),(80,1060),(300,960),(780,950),(1020,1070),(1160,1240)),(120,116,120),9,.04,3,4,60); rect(c,280,780,520,190,(226,216,196),9,.03); [rect(c,306+i*62,810+j*70,30,40,(110,120,140),5,0) for i in range(8) for j in range(2)]; rect(c,860,760,70,260,(240,236,226),8,.1); shp(c,ell(895,740,44,40,14),(255,226,130),8,0); [line(c,[(x,y),(x+80,y-4)],5,(150,190,210),int(x)+600,1) for x,y in((-300,1300),(100,1360),(700,1320),(1200,1390),(300,1480),(900,1500))]; return A,s
CS=lambda c,n,t: [c.drawRect(skia.Rect.MakeXYWH(-420+(i*137)%1900,560+((i*211+t*420)%1080),16,26),P(((255,206,60),(60,130,214),(214,50,44),(90,180,100))[i%4])) for i in range(n)]
@S('a1')
def _(c,t,u,d): B(c,'paris2',1.05); tower(c,840,1500,.92); vic(c,330,1510,1.25,t,mood='happy',gaze=(.5,-.2),hands=((-104,-196),(150,-470)))
@S('a2')
def _(c,t,u,d): B(c,'paris',1.35,0,-60,5); vic(c,540,2020,2.15,t,mood='happy' if u<.5 else 'calm',gaze=(.8*math.sin(t*3),0)); tag(c,'NOT HIS',540,720,t,A2,RED,size=150)
A2=tg('a2',"wasn't"); fx(A2,'stamp',.25)
@S('a3')
def _(c,t,u,d): b=t>at('a3','sell',off=-.2); B(c,'paris2',1.05); tower(c,700,1500,.92); vic(c,200,1510,1.15,t,mood='happy',walk=t*1.6 if not b else 0,gaze=(.8,0)); [tag(c,'SOLD',700,1080,t,A3,RED,size=120,rot=-12),tag(c,'SOLD AGAIN',720,1260,t,A3b,ORG,size=110,rot=8)]
A3=at('a3','got'); A3b=at('a3','sell'); fx(A3,'stamp',.35); fx(A3b,'stamp',.4)
@S('a4')
def _(c,t,u,d): B(c,'rays',1.05); vic(c,540,1560,1.35,t,mood='happy',hands=((-104,-196),(96,-590))); tag(c,'VICTOR LUSTIG',540,730,t,A4,BLU,size=110)
A4=tg('a4','victor')
@S('a5')
def _(c,t,u,d):
    B(c,'desk',1.02); paper(c,540,1070,-1,900,880); txt(c,'WANTED',540,770,120,(170,30,34),center=True); r=('COUNT LUSTIG','ROBERT MILLER','ROBERT DUVAL','CHARLES GRUBER','VICTOR GROSS')
    [txt(c,s_,540,880+i*92,72,(60,50,60),center=True) for i,s_ in enumerate(r[:int(1+u*4)])]; stamp(c,'40+ NAMES',620,1330,t,at('a5','forty'),120,-10)
[fx(T0('a5')+i*.25,'pencil',.07,.2) for i in range(5)]; fx(at('a5','forty'),'stamp',.4)
@S('b1')
def _(c,t,u,d): B(c,'lounge',1.03); rect(c,520,1280,460,50,(150,92,56),9,0); rect(c,560,1330,34,180,(130,78,48),8,0); rect(c,906,1330,34,180,(130,78,48),8,0); mbox(c,750,1280,.8,t); vic(c,280,1500,1.2,t,mood='happy',gaze=(.8,.2),hands=((-104,-196),(160,-330))); tag(c,'AMERICA',540,730,t,B1,BLU,size=100)
B1=tg('b1','america')
@S('b2')
def _(c,t,u,d): B(c,'rays',1.05+.02*u); mbox(c,540,1440,1.7,t,t*.6); tag(c,'THE MONEY BOX',540,750,t,B2,GRN,size=120)
B2=tg('b2','box'); fx(B2+.2,'shing',.08)
@S('b3')
def _(c,t,u,d):
    w=t>at('b3','six',off=-.15); q=ss(t,at('b3','slides'),at('b3','bill',off=.3)); B(c,'lounge',1.2,0,0,3)
    if not w: mbox(c,540,1560,1.55,t,t*3 if t>at('b3','turns') else 0); (c.save(),c.clipRect(skia.Rect.MakeLTRB(0,0,1080,1290)),bill(c,540,1050+270*q,.95),c.restore()) if q<1 else None
    else: shp(c,ell(540,1120,300,300,36),(255,250,236),12,.03); [line(c,[(540+250*math.sin(i*math.pi/6),1120-250*math.cos(i*math.pi/6)),(540+275*math.sin(i*math.pi/6),1120-275*math.cos(i*math.pi/6))],10) for i in range(12)]; a=t*7; line(c,[(540,1120),(540+210*math.sin(a),1120-210*math.cos(a))],12); line(c,[(540,1120),(540+140*math.sin(a/12),1120-140*math.cos(a/12))],16); tag(c,'6 HOURS',540,730,t,B3,ORG,size=120)
B3=tg('b3','six'); fx(at('b3','slides'),'cloth',.12,.4); [fx(at('b3','turns')+i*.14,'snap',.10) for i in range(5)]; [fx(B3+i*.18,'snap',.06) for i in range(7)]
@S('b4')
def _(c,t,u,d): q=back(t,at('b4','out'),at('b4','out',off=.4)); B(c,'lounge',1.2,0,0,3); (c.save(),c.clipRect(skia.Rect.MakeLTRB(0,0,1080,1290)),bill(c,540,1330-330*q,1.05,3*math.sin(t*3)),c.restore()); mbox(c,540,1560,1.55,t,t); (gent(c,0,60,1560,1.2,t,mood='wow',gaze=(.8,0)),gent(c,1,1020,1560,1.2,t,mood='wow',gaze=(-.8,0))) 
fx(at('b4','out'),'pop',.18); fx(at('b4','out',off=.1),'shing',.12)
@S('b5')
def _(c,t,u,d): B(c,'blue',1.05); bill(c,540,1130,2.0,-4+2*math.sin(t*2)); vic(c,540,1950,1.4,t,mood='happy') if 0 else None; tag(c,'100% REAL',540,740,t,B5,GRN,size=140); tag(c,'HE HID IT INSIDE',540,1370,t,B5b,RED,size=96,rot=2)
B5=tg('b5','real'); B5b=tg('b5','hid')
@S('b6')
def _(c,t,u,d): B(c,'lounge',1.05); gent(c,0,300,1500,1.2,t,mood='happy' if t>at('b6','pays') else 'sad',gaze=(.8,0),hands=((40,-330),(90,-330)) if t<at('b6','pays') else ((-104,-196),(170,-330))); vic(c,850,1500,1.2,t,mood='happy',gaze=(-.8,0),hands=((-150,-330),(104,-196))); [bill(c,560,1130-i*16,.42,-4+i*3) for i in range(int(1+5*ss(t,at('b6','pays'),at('b6','pays',off=.8)))) if t>at('b6','pays')]; mbox(c,560,1500,.55,t); tag(c,'$1,000s',560,730,t,B6,GRN,size=120)
B6=tg('b6','thousands'); [fx(at('b6','pays')+i*.12,'coin',.07) for i in range(6)]
@S('b7')
def _(c,t,u,d): z=t>at('b7','victor',off=-.15); (B(c,'lounge',1.05),mbox(c,700,1500,1.0,t,t*8),gent(c,0,330,1500,1.25,t,mood='angry',gaze=(.8,.3),hands=((-100,-560),(150,-330)))) if not z else (B(c,'street',1.05,-((t*300)%80)),limo(c,460+60*u,1500,1.05,t,1,1),dust(c,60,1490,t,7,1.3))
[fx(T0('b7')+.2+i*.3,'clang',.07) for i in range(4)]; fx(at('b7','victor'),'engine',.13,1.8)
@S('c1')
def _(c,t,u,d): B(c,'cafe',1.03+.01*u); rect(c,560,1290,340,30,(250,246,236),8,0); limb(c,[(730,1320),(730,1500)],14,(90,80,90),7); rect(c,700,1236,60,56,(255,252,244),7,.1); vic(c,380,1510,1.2,t,mood='calm',gaze=(.2,.7),hands=((-86,-330),(86,-330))); rect(c,280,1080,210,150,(240,234,216),8,.03); line(c,[(385,1084),(385,1226)],5); [line(c,[(296,1106+i*22),(372,1106+i*22)],4,(150,140,124),i) or line(c,[(398,1106+i*22),(474,1106+i*22)],4,(150,140,124),i+9) for i in range(5)]; tag(c,'PARIS, 1925',540,720,t,C1,ORG,size=120)
C1=tg('c1','1925'); fx(at('c1','reading'),'cloth',.12,.4)
@S('c2')
def _(c,t,u,d): B(c,'cafe',1.3,0,0,8); news(c,540,1080,1.0,'EIFFEL TOWER','IN BAD SHAPE',-2,lambda c:tower(c,-200,400,.52)); [tag(c,s_,(300,760,520)[i],(960,1100,1290)[i],t,C2[i],(ORG,BLU,RED)[i],size=100,rot=(-7,5,-3)[i]) for i,s_ in enumerate(('RUSTY','NEEDS PAINT','$$$'))]
C2=[tg('c2','rusty'),tg('c2','needs'),tg('c2','fortune')]; fx(T0('c2'),'whoosh',.1)
@S('c3')
def _(c,t,u,d): B(c,'paris2',1.15); tower(c,540,1530,.95); k=t>at('c3','twenty',off=-.1); [gent(c,i,x,1540,1.0,t,mood='angry',gaze=(.6 if x<540 else -.6,-.6),hands=((-104,-196),(100,-560+24*math.sin(t*12+i)))) for i,x in((0,130),(2,960),(1,-200),(3,1280))]; tag(c,'BUILT TO LAST 20 YEARS',540,730,t,C3,RED,size=82)
C3=tg('c3','twenty')
@S('c4')
def _(c,t,u,d): B(c,'cafe',1.15,0,0,3); [gent(c,i,x,1540,1.25,t,mood='sad',gaze=(0,.4)) for i,x in((0,200),(2,540),(3,880))]; bubble(c,'AWW...',540,650,t,at('c4','aw'),(0,120),96,colr=(60,80,140))
fx(at('c4','aw'),'pop',.13)
@S('c5')
def _(c,t,u,d): B(c,'rays',1.05); k=t>at('c5','sale',off=-.1); vic(c,540,2020,2.15,t,mood='happy' if t>at('c5','thinks') else 'calm',gaze=(0,0),tilt=4*math.sin(t*3)); tag(c,'FOR SALE',540,720,t,C5,GRN,size=190,rot=-4)
C5=tg('c5','sale'); fx(C5,'coin',.16); fx(C5+.1,'coin',.12)
@S('d1')
def _(c,t,u,d):
    B(c,'desk',1.02); paper(c,540,1080,2,800,900,(252,248,236)); shp(c,ell(540,760,70,70,20),(210,170,80),8,.08); txt(c,'RF',540,785,64,(110,70,30),center=True); txt(c,'MINISTRY OF POSTS',540,900,68,center=True); q=ss(t,T0('d1')+.5,T0('d1')+3.5); [line(c,[(220,970+i*62),(220+640*min(1,max(0,q*6-i)),970+i*62)],9,(50,60,130),i) for i in range(6) if q*6>i]; stamp(c,'100% FAKE',620,1400,t,at('d1','fake',off=.2),100,-9)
fx(at('d1','fake',off=.2),'stamp',.35); [fx(T0('d1')+1.2+i*.5,'pencil',.08,.4) for i in range(5)]
@S('d2')
def _(c,t,u,d): B(c,'hotel',1.03+.01*u); [gent(c,i,x,1500,1.12,t,mood='wow' if i==4 else 'happy',gaze=(0,-.4),walk=t*1.4 if u<1.6 else 0) for i,x in((0,-190),(1,60),(2,300),(3,780),(4,540))]; vic(c,1060,1500,1.12,t,mood='happy',gaze=(-.8,0),hands=((-150,-400),(104,-196))); tag(c,'HOTEL DE CRILLON',540,730,t,D2,PUR,size=96)
D2=tg('d2','fanciest')
@S('d3')
def _(c,t,u,d): B(c,'hotel',1.35,0,-40,5); vic(c,540,1960,2.05,t,mood='calm',talk=.45+.45*math.sin(t*21) if t<at('d3','secret',off=.4) else 0,gaze=(0,0),hands=((-104,-196),(40,-452)) if t>at('d3','top') else ((-104,-196),(150,-400)),hat='none'); tag(c,'TOP SECRET',540,720,t,D3,RED,size=140)
D3=tg('d3','top'); fx(D3,'stamp',.3)
@S('d4')
def _(c,t,u,d): B(c,'paris2',1.05); k=t>at('d4','one',off=-.1); ro=0 if k else 8*ss(t,at('d4','tearing'),at('d4','tower')); c.save(); c.translate(540,1500); c.rotate(ro); tower(c,0,0,.95); c.restore(); [gent(c,i,x,1560,1.05,t,mood='wow',gaze=(.6 if x<540 else -.6,-.7)) for i,x in((0,120),(1,-170),(2,960),(4,1250))]; [tag(c,'SCRAP METAL SALE',540,730,t,D4,GRN,size=100)]
D4=tg('d4','buy'); fx(at('d4','tearing'),'creak',.12,1.0)
@S('d5')
def _(c,t,u,d): B(c,'blue',1.05); q=ss(t,T0('d5')+.2,T0('d5')+2.4); [bill(c,200+(i*173)%700,1500-(i//5)*42+((i*7)%5)*4,.62,-14+(i*37)%28) for i in range(int(60*q))]; tower(c,540,1130,.38,(110,110,130)); tag(c,'7,000 TONS',540,690,t,D5,ORG,size=130)
D5=tg('d5','7000'); [fx(T0('d5')+.3+i*.12,'coin',.05) for i in range(16)]
@S('d6')
def _(c,t,u,d): B(c,'paris',1.12,-60*u); limo(c,420+70*u,1500,1.15,t,1,1); [ (c.save(),c.clipRect(skia.Rect.MakeXYWH(420+70*u+1.15*a,1500-1.15*304,1.15*w,1.15*96)),gent(c,i,420+70*u+1.15*(a+w/2),1500+110,.62,t,mood='happy',legs=False),c.restore()) for i,(a,w) in enumerate(((-280,100),(-164,110)))]
fx(T0('d6'),'engine',.13,2.4)
@S('e1')
def _(c,t,u,d): k=t>at('e1','nervous',off=-.4); B(c,'hotel',1.1,0,0,2); [gent(c,i,x,1500,1.15,t,mood='calm' if i!=2 else 'happy') for i,x in((0,-180),(1,180),(3,1240))]; poi(c,620,1500,1.15,t,mood='sad' if k else 'calm',gaze=(.8*math.sin(t*6),.2),hands=((-30,-330),(30,-330)),squash=8+4*math.sin(t*30) if k else 0); [c.drawCircle(700+20*math.sin(i*9),820+((t*160+i*50)%110),7,P((130,204,244))) for i in range(3)] if k else None; vic(c,960,1500,1.15,t,mood='happy',gaze=(-.8,0)); tag(c,'NERVOUS',620,700,t,E1,ORG,size=110)
E1=tg('e1','nervous')
@S('e2')
def _(c,t,u,d): B(c,'rays',1.05); poi(c,540,1960,2.05,t,mood='sad' if t<at('e2','he',1) else 'happy',gaze=(.6*math.sin(t*2),0),hands=((-30,-330),(30,-330))); tag(c,'ANDRE POISSON',540,710,t,E2,BLU,size=110)
E2=tg('e2','andre')
@S('e3')
def _(c,t,u,d): B(c,'lounge',1.05); poi(c,320,1500,1.25,t,mood='calm',gaze=(.8,0)); wife(c,780,1500,1.2,t,mood='angry',gaze=(-.8,0),hands=((-60,-250),(60,-250))); a=back(t,at('e3','fishy',off=-.1),at('e3','fishy',off=.2)); (c.save(),c.translate(560,900),c.scale(a,a),c.rotate(8*math.sin(t*6)),shp(c,((60,0),(130,-50),(130,50)),(120,170,200),8,.05,2,1,60,False),shp(c,ell(-10,0,90,50,16),(140,190,216),8,.1),c.drawCircle(-54,-10,9,P(INK)),c.restore()) if a>.01 else None
fx(at('e3','fishy'),'boing',.09)
@S('e4')
def _(c,t,u,d): B(c,'lounge',1.4,0,-60,6); wife(c,540,1980,2.05,t,mood='angry',talk=.5+.5*math.sin(t*23) if t<at('e4','fast',off=.4) else 0,gaze=(-.5,0)); tag(c,'WHY SO SECRET?',400,690,t,E4,RED,size=88); tag(c,'WHY SO FAST?',700,1290,t,E4b,ORG,size=96,rot=4)
E4=tg('e4','why'); E4b=tg('e4','why',1)
@S('e5')
def _(c,t,u,d): B(c,'blue',1.05); vic(c,540,1980,2.1,t,mood='happy' if u>1 else 'calm',gaze=(0,0),hands=((-104,-196),(150,-400))); [bill(c,870,1130-i*14,.5,-8+i*4) for i in range(4)] if t>at('e5','bribe',off=-.1) else None; tag(c,'A BRIBE',540,710,t,E5,GRN,size=160)
E5=tg('e5','bribe'); fx(E5+.1,'coin',.14)
@S('e6')
def _(c,t,u,d): B(c,'hotel',1.1,0,0,2); vic(c,340,1520,1.3,t,mood='sad',hat='none',talk=.4+.4*math.sin(t*20) if t>at('e6','you') else 0,gaze=(.7,.3),hands=((-150,-300),(150,-300))); poi(c,830,1520,1.25,t,mood='calm',gaze=(-.8,0)); a=ss(t,at('e6','job'),at('e6','job',off=.3)); c.save(); c.translate(540,1330); c.scale(a,a); shp(c,((-60,-60),(60,-60),(80,60),(-80,60)),(150,100,70),8,.08); c.drawCircle(-96,20,16,P((250,206,74))); c.drawCircle(-96,20,16,P(INK,255,6)); c.restore()
fx(at('e6','sighs'),'wind',.05,.8); fx(at('e6','much'),'coin',.10)
@S('e7')
def _(c,t,u,d): r=t>at('e7','relaxes',off=-.1); B(c,'hotel',1.4,0,-40,5); poi(c,540,1980,2.1,t,mood='bliss' if r and t<at('e7','because') else 'happy' if r else 'sad',gaze=(0,0)); tag(c,'SEEMS LEGIT',540,700,t,E7,GRN,size=130)
E7=tg('e7','crooked')
@S('e8')
def _(c,t,u,d): B(c,'hotel',1.05); poi(c,280,1500,1.2,t,mood='happy',gaze=(.8,0),hands=((-104,-196),(170,-330))); vic(c,850,1500,1.2,t,mood='happy',gaze=(-.8,0),hands=((-170,-330),(104,-196))); q=t>at('e8','tower',off=-.6); rect(c,470,1130-(60 if q else 0),200,150+(60 if q else 0),(120,74,50),9,.05); [bill(c,570,1110-(60 if q else 0)-i*12,.5,-6+i*3) for i in range(3 if not q else 8)]; tag(c,'BRIBE: PAID',540,700,t,E8,ORG,size=100,t1=E8b-.05); tag(c,'TOWER: PAID',540,700,t,E8b,GRN,size=120)
E8=tg('e8','bribe'); E8b=tg('e8','tower'); [fx(E8b+i*.1,'coin',.08) for i in range(8)]
def train(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rect(c,-900,-420,1500,330,(60,110,90),10,.02); rect(c,-900,-450,1500,40,(40,70,64),8,0); [rect(c,-840+i*240,-370,170,150,(255,232,170),8,0) for i in range(6)]; rect(c,-900,-170,1500,20,(230,196,96),6,0)
    for wx in range(-820,600,180): shp(c,ell(wx,-60,58,58,18),(60,56,66),8,0,3,1); a=t*9; c.drawLine(wx-44*math.cos(a),-60-44*math.sin(a),wx+44*math.cos(a),-60+44*math.sin(a),P((200,190,180),255,8))
    c.restore()
@S('e9')
def _(c,t,u,d): B(c,'station',1.05); x=500+90*u; train(c,x,1400,1.25,t); c.save(); c.clipRect(skia.Rect.MakeXYWH(x-1.25*360,1400-1.25*370,1.25*170,1.25*150)); vic(c,x-1.25*275,1400+190,1.05,t,mood='happy',legs=False); c.restore(); [bill(c,x+100+i*90-60*math.sin(t*2+i),820-60*math.sin(t*3+i*2)-i*20,.34,t*90+i*50) for i in range(4)]; tag(c,'BYE!',700,690,t,E9,RED,size=150)
E9=tg('e9','train'); fx(T0('e9'),'horn',.14,1.4); fx(T0('e9'),'engine',.10,3)
@S('f1')
def _(c,t,u,d): B(c,'alps',1.03); vic(c,430,1510,1.25,t,mood='calm',gaze=(.8*math.sin(t*4),.3),hands=((-86,-330),(86,-330))); rect(c,318,1064,224,160,(240,234,216),8,.03); line(c,[(430,1068),(430,1220)],5); [line(c,[(334,1090+i*22),(416,1090+i*22)],4,(150,140,124),i) or line(c,[(444,1090+i*22),(526,1090+i*22)],4,(150,140,124),i+9) for i in range(5)]; [rect(c,760+(i%2)*30,1460-i*24,190,24,(240,234,216),6,.03,i) for i in range(int(2+u*4))]; tag(c,'AUSTRIA',540,700,t,F1,BLU,size=110)
F1=tg('f1','austria'); [fx(T0('f1')+1+i*.6,'cloth',.10) for i in range(4)]
@S('f2')
def _(c,t,u,d): B(c,'desk',1.02); news(c,540,1080,1.0,'NICE WEATHER','AGAIN',2,lambda c:shp(c,ell(-200,120,110,110,18),(250,206,74),8,.06)); tag(c,'NOTHING?',540,1330,t,F2,ORG,size=140,rot=-5)
F2=tg('f2','nothing'); fx(T0('f2')+.8,'crickets',.03,1.6)
@S('f3')
def _(c,t,u,d): B(c,'lounge',1.05); poi(c,540,1500,1.3,t,mood='sad',gaze=(0,.8),hands=((-40,-450),(40,-450))); wife(c,970,1500,1.15,t,mood='angry',gaze=(-.8,0),hands=((-60,-250),(60,-250))); wife(c,970,1500,1.15,t,mood='angry',gaze=(-.8,0)) if 0 else None; tag(c,'TOO EMBARRASSED',500,700,t,F3,RED,size=100)
F3=tg('f3','embarrassed')
@S('f4')
def _(c,t,u,d): B(c,'street',1.05); poi(c,280,1500,1.2,t,mood='sad',talk=.4+.4*math.sin(t*20) if t>at('f4','officer') else 0,gaze=(.8,0),hands=((-104,-196),(120,-330))); cop(c,830,1500,1.25,t,0,mood='calm' if t<at('f4','eiffel') else 'wow',gaze=(-.8,0)); a=back(t,at('f4','eiffel',off=-.1),at('f4','eiffel',off=.2)); (c.save(),c.translate(540,705),c.scale(a*.72,a*.72),shp(c,ell(0,0,170,170,24),(255,253,246),9,.02,3),tower(c,0,128,.25),c.restore()) if a>.01 else None
fx(at('f4','eiffel'),'pop',.14)
@S('f5')
def _(c,t,u,d): B(c,'paris2',1.05); tower(c,820,1500,.9); g=t>at('f5','goes',off=-.1); vic(c,(100+230*min(1,(t-at('f5','goes'))/1.2)) if g else 330,1510,1.2,t,mood='happy',walk=t*1.8 if g and t<at('f5','goes',off=1.2) else 0,gaze=(.6,0)); tag(c,'FOR SALE (AGAIN)',540,700,t,F5,GRN,size=108)
F5=tg('f5','again'); fx(F5,'coin',.12)
@S('f6')
def _(c,t,u,d): r=t>at('f6','victor',off=-.15); B(c,'paris',1.05,-((t*200)%40) if r else 0); q=t-at('f6','victor'); (gent(c,3,300,1500,1.25,t,mood='angry',gaze=(.8,0),talk=.5+.5*math.sin(t*20)),cop(c,800,1500,1.25,t,1,mood='wow',gaze=(-.8,0))) if not r else (vic(c,760+120*q,1500,1.15,t,mood='wow',walk=t*3.2,lean=8,gaze=(-.6,0),hands=((-150,-330),(150,-330))),cop(c,330+90*q,1500,1.1,t,0,mood='angry',walk=t*3,lean=8,gaze=(.8,0),hands=((-104,-196),(170,-380))),cop(c,60+90*q,1500,1.1,t,1,mood='angry',walk=t*3.1,lean=8,gaze=(.8,0),hands=((-104,-196),(170,-380))))
fx(at('f6','victor'),'run',.14,1.4,.1); fx(at('f6','police'),'pop',.12)
@S('g1')
def _(c,t,u,d): B(c,'chicago',1.05); cap(c,760,1520,1.35,t,mood='angry',gaze=(-.8,0)); vic(c,300,1520,1.2,t,mood='happy',gaze=(.8,0)); tag(c,'AL CAPONE',760,690,t,G1,RED,size=110)
G1=tg('g1','al'); fx(T0('g1'),'drumm',.2,1.0)
@S('g2')
def _(c,t,u,d): B(c,'chicago',1.03); [man(c,x,1480,1.15,t,hat='fedora',shirt=(60,54,64),pants=(50,46,56),coat=True,belt=False,mood='angry',gaze=(-.4,0),seed=31+i,skin='ab'[i],hair=(40,30,30)) for i,x in enumerate((560,1240))]; cap(c,880,1510,1.3,t,mood='calm',gaze=(-.8,0)); vic(c,240,1510,1.2,t,mood='happy',talk=.45+.45*math.sin(t*20) if t>at('g2','give') else 0,gaze=(.8,0),hands=((-104,-196),(150,-400))); tag(c,'$50,000',460,690,t,G2,GRN,size=140); tag(c,'x2',800,730,t,G2b,ORG,size=130,rot=8)
G2=tg('g2','50000'); G2b=tg('g2','double')
@S('g3')
def _(c,t,u,d): B(c,'chicago',1.4,0,-60,6); cap(c,540,2000,2.2,t,mood='angry',gaze=(0,0),blink=False)
fx(at('g3','look'),'drumm',.28,1.0,60)
@S('g4')
def _(c,t,u,d): B(c,'vault',1.05); o=t>at('g4','nothing'); vic(c,300,1530,1.2,t,mood='calm' if t<at('g4','goes') else 'happy',gaze=(.8,-.1),hands=((-104,-196),(160,-370)) if t<at('g4','goes') else ((-104,-196),(104,-196))); rect(c,560,960,360,280,(190,200,216),10,.04); rect(c,590,990,300,220,(70,76,92),8,0) if t<at('g4','goes') else [c.drawCircle(740,1100,40,P((230,196,96))),c.drawCircle(740,1100,40,P(INK,255,8))]; [bill(c,740,1180-i*16,.7,-3+i*2) for i in range(5)] if at('g4','sticks')<t<at('g4','goes') else None; tag(c,'THE PLAN: NOTHING',540,700,t,G4,ORG,size=98)
G4=tg('g4','nothing'); fx(at('g4','goes'),'clang',.16)
@S('g5')
def _(c,t,u,d): B(c,'chicago',1.05); vic(c,240+60*min(u,1.5),1520,1.25,t,mood='sad',hat='none',gaze=(.4,.7),walk=t*.9 if u<1.5 else 0,tilt=-8); cap(c,850,1520,1.3,t,mood='calm',gaze=(-.8,0)); tag(c,'2 MONTHS LATER',540,690,t,G5,BLU,size=104)
G5=tg('g5','two')
@S('g6')
def _(c,t,u,d): B(c,'chicago',1.08); vic(c,280,1520,1.25,t,mood='sad',hat='none',talk=.4+.4*math.sin(t*18) if t<at('g6','apart',off=.4) else 0,gaze=(.8,.2),hands=((-104,-196),(170,-330))); cap(c,850,1520,1.3,t,mood='calm' if t<at('g6','hands') else 'wow',gaze=(-.8,.2),hands=((-170,-330),(104,-196)) if t>at('g6','hands') else ((-104,-196),(104,-196))); [bill(c,560,1130-i*16,.52,-5+i*2) for i in range(7)] if t>at('g6','hands') else None; tag(c,'ALL $50,000',540,690,t,G6,GRN,size=130)
G6=tg('g6','every'); fx(at('g6','hands'),'cloth',.12,.4)
@S('g7')
def _(c,t,u,d): h=t>at('g7','heres'.replace("heres","here"),off=-.1); B(c,'chicago',1.05); [man(c,x,1500,1.12,t,hat='fedora',shirt=(60,54,64),pants=(50,46,56),coat=True,belt=False,mood='angry',gaze=(.8 if x<540 else -.8,0),seed=31+i,skin='abca'[i],hair=(40,30,30)) for i,x in enumerate((-190,90,1000,1280))] if not h else None; cap(c,540 if not h else 800,1520,1.3,t,mood='wow',gaze=(0,0) if not h else (-.8,0)); (vic(c,300,1520,1.25,t,mood='sad',hat='none',gaze=(.4,-.4),hands=((-30,-330),(30,-330))),c.drawOval(skia.Rect.MakeXYWH(210,680,180,44),P((255,226,90),255,14))) if h else None; tag(c,'HONEST MAN',300,1290,t,G7,YEL,INK,size=92)
G7=tg('g7','honest'); fx(at('g7','here'),'shing',.14)
@S('g8')
def _(c,t,u,d): B(c,'chicago',1.08); cap(c,850,1520,1.3,t,mood='happy',gaze=(-.8,0),hands=((-170,-330),(104,-196))); vic(c,280,1520,1.25,t,mood='wow' if u>1.5 else 'sad',hat='none',gaze=(.8,.1),hands=((-104,-196),(170,-330))); [bill(c,560,1140-i*16,.5,-5+i*4) for i in range(int(1+4*ss(t,at('g8','5000')-.3,at('g8','5000')+.5)))]; tag(c,'$5,000',540,690,t,G8,GRN,size=150)
G8=tg('g8','5000'); [fx(G8+i*.12,'coin',.09) for i in range(6)]
@S('g9')
def _(c,t,u,d): B(c,'rays',1.05); vic(c,540,1980,2.1,t,mood='calm' if t<at('g9','that',1) else 'happy',gaze=(0,0),hands=((-104,-196),(150,-400))); [bill(c,880,1130-i*14,.5,-8+i*4) for i in range(5)]; tag(c,'THE WHOLE PLAN',540,700,t,G9,RED,size=120)
G9=tg('g9','whole'); fx(G9,'stamp',.3)
def press(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); rect(c,-260,-300,520,300,(96,110,130),10,.03); [shp(c,ell(-120+i*120,-300,56,56,18),(150,160,180),8,.1,3,1) or c.drawLine(-120+i*120,-300,-120+i*120+46*math.cos(t*6+i),-300+46*math.sin(t*6+i),P(INK,255,8)) for i in range(3)]; rect(c,-200,-220,400,60,(50,54,66),8,0); c.restore()
@S('h1')
def _(c,t,u,d): B(c,'street',1.05); vic(c,540,1520,1.3,t,mood='happy',gaze=(.7*math.sin(t*2),-.2),hands=((-150,-330),(150,-330))); [bill(c,(300,790)[i%2]+20*math.sin(t*3+i),1120-(i//2)*40,.42,-10+i*7) for i in range(6)]; tag(c,'GREEDY',540,690,t,H1,RED,size=140)
H1=tg('h1','greedy')
@S('h2')
def _(c,t,u,d): B(c,'lounge',1.05); press(c,650,1500,1.2,t); man(c,250,1510,1.2,t,hat='flat',shirt=(120,110,90),skin='b',hair=(150,140,130),tash=(150,140,130),mood='happy',gaze=(.8,0),belt=False,seed=41,hands=((-104,-196),(150,-370))); q=(t*1.4)%1; bill(c,650+260*q,1290+10*q,.6,6*q); vic(c,1040,1500,1.1,t,mood='happy',gaze=(-.8,0)); tag(c,'FAKE $100s',540,700,t,H2,GRN,size=130)
H2=tg('h2','fake'); [fx(T0('h2')+i*.7,'clang',.05) for i in range(5)]
@S('h3')
def _(c,t,u,d): k=t>at('h3','secret',off=-.15); B(c,'blue' if not k else 'street',1.05); [bill(c,-300+(i*211)%1600,560+((i*173+t*(260+i%5*40))%1100),.5,t*60+i*40) for i in range(30)] if not k else [man(c,x,1510,1.25,t,hat='fedora',shirt=(90,90,104),pants=(70,70,84),coat=True,belt=False,mood='angry',seed=51+i,skin='acb'[i],hair=(80,56,40),gaze=(0,0)) for i,x in enumerate((190,540,890))]; tag(c,'SECRET SERVICE',540,690,t,H3,BLU,size=116)
H3=tg('h3','secret'); [fx(T0('h3')+i*.1,'coin',.03) for i in range(14)]
@S('h4')
def _(c,t,u,d): B(c,'street',1.05); g=t>at('h4','grab',off=-.1); vic(c,540,1510,1.25,t,mood='wow' if g else 'calm',walk=0 if g else t*1.5,hands=((-90,-560),(90,-560)) if g else None); [man(c,x if g else x+q*200,1510,1.2,t,hat='fedora',shirt=(90,90,104),pants=(70,70,84),coat=True,belt=False,mood='angry',seed=51+i,skin='ac'[i],hair=(80,56,40),gaze=(-q*.8,0),hands=((-140*(1 if q>0 else -1)*1,-370),(150,-370)) if g else None) for i,(x,q) in enumerate(((210,-1),(870,1)))]; tag(c,'MAY 10, 1935',540,690,t,H4,ORG,size=110)
H4=tg('h4','may'); fx(at('h4','grab'),'stamp',.3)
@S('h5')
def _(c,t,u,d): B(c,'cellroom',1.05); vic(c,540,1500,1.25,t,mood='calm',hat='none',shirt=(150,150,160),pants=(130,130,140),gaze=(.7*math.sin(t*2),-.3)); [rect(c,x,500,28,1140,(80,86,104),8,.2,int(x)+600) for x in range(-400,1520,150)]; rect(c,-600,560,2300,34,(80,86,104),8,0); tag(c,'ESCAPE-PROOF',540,700,t,H5,RED,size=120)
H5=tg('h5','nobody'); fx(T0('h5')+.1,'clang',.24)
def sheetrope(c,x,y0,y1,t): pts=[(x+14*math.sin(i*1.3+t*2),y0+(y1-y0)*i/9) for i in range(10)]; limb(c,pts,26,(246,242,232),7,False); [shp(c,ell(a,b,22,17,10),(230,226,216),6,0,i) for i,(a,b) in enumerate(pts[1::2])]
@S('h6')
def _(c,t,u,d): o=t>at('h6','goes',off=-.1); (B(c,'cellroom',1.05),vic(c,480,1500,1.25,t,mood='happy',hat='none',shirt=(150,150,160),pants=(130,130,140),gaze=(.8,.3),hands=((-60,-330),(150,-330))),sheetrope(c,690,1070,1480,t)) if not o else (B(c,'jail',1.05),sheetrope(c,540,880,1440,t),vic(c,650,1240+130*min(1,(t-at('h6','goes'))/2.4),.80,t,mood='strain',hat='none',shirt=(150,150,160),pants=(130,130,140),gaze=(0,.6),hands=((-150,-430),(-128,-520)))); tag(c,'BROAD DAYLIGHT',540,680,t,H6,YEL,INK,size=104)
H6=tg('h6','middle'); fx(at('h6','ties'),'cloth',.14,.5); fx(at('h6','goes'),'creak',.09,1.0)
@S('h7')
def _(c,t,u,d): r=t>at('h7','pulls',off=-.1); B(c,'jail',1.05); sheetrope(c,540,880,1440,t); vic(c,650,1300,.80,t,mood='wow' if not r else 'happy',hat='none',shirt=(150,150,160),pants=(130,130,140),gaze=(0,.6) if not r else (.8,0),hands=((-130,-480),(104,-196)) if not r else ((-130,-480),(150+40*math.sin(t*12),-440+20*math.cos(t*12)))); (rect(c,650+.8*(150+40*math.sin(t*12))-34,1300-.8*440-34+16*math.cos(t*12),70,60,(250,220,90),7,.1)) if r else None; [gent(c,i,x,1620,.85,t,mood='wow' if not r else 'calm',gaze=(.5 if x<540 else -.5,-.8)) for i,x in((0,120),(1,330),(2,900),(3,1130),(4,-150))]; tag(c,'JUST WASHING WINDOWS',540,680,t,H7,BLU,size=88)
H7=tg('h7','washing'); [fx(at('h7','pulls')+.2+i*.26,'cloth',.10) for i in range(6)]
@S('h8')
def _(c,t,u,d): B(c,'street',1.08,-((t*420)%90)); limo(c,680+30*math.sin(t*3),1500,.95,t,1,1.6,(150,50,54)); limo(c,-60+110*u,1540,.95,t,1,1.6,(52,66,120)); dust(c,420,1490,t,6,1.1); tag(c,'PITTSBURGH',540,700,t,H8,ORG,size=120)
H8=tg('h8','pittsburgh'); fx(T0('h8'),'engine',.16,4); [fx(T0('h8')+1+i*.8,'creak',.08,.5) for i in range(4)]; fx(T0('h8')+3.4,'stamp',.3)
@S('h9')
def _(c,t,u,d): B(c,'rock',1.03+.012*u); rain(c,t); tag(c,'20 YEARS',540,690,t,H9,RED,size=130,t1=at('h9','alcatraz')-.1); tag(c,'ALCATRAZ',540,690,t,H9b,RED,size=160)
H9=tg('h9','twenty'); H9b=tg('h9','alcatraz'); fx(T0('h9'),'rain',.10,3.4); fx(H9b,'clang',.22)
def form(c,t,job=None,name=True,z=0):
    paper(c,540,1080,-1,880,900); txt(c,'CERTIFICATE OF DEATH',540,770,78,center=True); line(c,[(140,800),(940,800)],7)
    for i,(a,b) in enumerate((('NAME','VICTOR LUSTIG'),('DATE','MARCH 1947'),('JOB',job or ''))): y=930+i*170; txt(c,a,140,y,50,(150,100,80)); line(c,[(300,y+20),(930,y+20)],6,(150,110,90)); (txt(c,b,310,y,72 if len(b)<16 else 66,(40,60,140)) if name else None)
@S('i1')
def _(c,t,u,d): B(c,'desk',1.02); form(c,t,name=False); q=(t*1.0)%1; line(c,[(860,1180),(700,1400)],24,(230,170,60)); line(c,[(700,1400),(686,1420)],14); tag(c,'1947',820,660,t,I1,ORG,size=110,rot=5)
I1=tg('i1','1947'); fx(at('i1','paperwork'),'cloth',.1,.4)
@S('i2')
def _(c,t,u,d): B(c,'desk',1.02); z=ss(t,at('i2','box',off=-.2),at('i2','box',off=.5)); c.save(); c.translate(540,1270); c.scale(1+.35*z,1+.35*z); c.translate(-540,-1270); form(c,t); c.restore()
[fx(at('i2',w),'pencil',.10,.4) for w in('name','date')]
@S('i3')
def _(c,t,u,d): B(c,'desk',1.35,0,0,3); c.save(); c.translate(540,1270); c.scale(1.35,1.35); c.translate(-540,-1270); form(c,t,'CON MAN'); q=ss(t,at('i3','con',off=.2),at('i3','con',off=.6)); line(c,[(300,1250),(300+300*q,1240)],14,(206,40,44)) if q>0 else None; c.restore()
fx(at('i3','con',off=.2),'pencil',.14,.4)
@S('i4')
def _(c,t,u,d): B(c,'desk',1.35,0,0,3); c.save(); c.translate(540,1270); c.scale(1.35,1.35); c.translate(-540,-1270); form(c,t); s_='APPRENTICE SALESMAN'; n=int(len(s_)*ss(t,T0('i4')+.4,at('i4','salesman',off=.4))); txt(c,s_[:n],306,1262,66,(40,60,140)); c.restore()
I4=tg('i4','salesman',off=.5); [fx(T0('i4')+.4+i*.25,'pencil',.1,.2) for i in range(5)]
@S('i5')
def _(c,t,u,d): B(c,'paris2',1.05); tower(c,820,1500,.95); vic(c,330,1510,1.25,t,mood='happy',gaze=(.5,-.3)); tag(c,'SOLD',820,1090,t,I5,RED,size=130,rot=-12)
I5=at('i5','sold'); fx(I5,'stamp',.35)
@S('i6')
def _(c,t,u,d): B(c,'rays',1.05); vic(c,540,1980,2.1,t,mood='sad' if t>at('i6','trainee') else 'calm',gaze=(0,.6) if t>at('i6','trainee') else (0,0)); k=back(t,at('i6','trainee',off=-.05),at('i6','trainee',off=.2)); (c.save(),c.translate(700,1450),c.scale(k,k),c.rotate(5),rect(c,-190,-80,380,170,(255,252,244),9,.03),rect(c,-190,-80,380,56,BLU,8,0),txt(c,'HELLO, I AM A',0,-38,40,(255,252,240),center=True),txt(c,'TRAINEE',0,66,92,(40,40,60),center=True),c.restore()) if k>.01 else None
fx(at('i6','trainee'),'stamp',.32); fx(at('i6','trainee',off=.3),'boing',.08)
MISS=[k for k,_ in f.CUT if k not in f.F]
REELS=dict(r1=(['a1-a3','c1-c5','d1','d3','d4','e2-f4'],('HE SOLD THE','EIFFEL TOWER')),r2=(['g1-g9'],('HE TRICKED','AL CAPONE')),r3=(['h4-i6'],('HE BROKE OUT','WITH BEDSHEETS')))
def covers():
    def d1(c): B(c,'paris2',1.05); tower(c,800,1700,.95); vic(c,330,1720,1.4,.2,mood='happy',gaze=(.4,0),hands=((-104,-196),(150,-470))); sign(c,'SOLD!',800,1250,9,0,RED,size=130,rot=-12)
    def d2(c): B(c,'chicago',1.05); cap(c,770,1720,1.5,1.0,mood='angry',gaze=(-.8,0)); vic(c,280,1720,1.35,.2,mood='happy',gaze=(.8,0),hands=((-104,-196),(150,-370))); [bill(c,530,1240-i*16,.5,-5+i*4) for i in range(5)]
    def d3(c): B(c,'jail',1.05); sheetrope(c,560,880,1700,.3); vic(c,710,1640,1.15,.2,mood='wow',hat='none',shirt=(150,150,160),pants=(130,130,140),gaze=(0,.3),hands=((-130,-480),(150,-440))); rect(c,838,1096,90,76,(250,220,90),8,.1)
    def dh(c): B(c,'paris2',1.05); tower(c,1230,1600,1.0); vic(c,-130,1720,1.45,.2,mood='happy',gaze=(.6,0),hands=((-104,-196),(150,-470))); sign(c,'SOLD TWICE!',1165,1380,9,0,RED,size=110,rot=-8); poi(c,560,1720,1.15,.2,mood='wow',gaze=(.6,-.3))
    f.cover(D+'/cover-r1.jpg','v',d1,'HE SOLD THE','EIFFEL TOWER',170,158); f.cover(D+'/cover-r2.jpg','v',d2,'HE TRICKED','AL CAPONE',185,185); f.cover(D+'/cover-r3.jpg','v',d3,'HE BROKE OUT','WITH BEDSHEETS',160,138); f.cover(D+'/cover-long.jpg','h',dh,'HE SOLD THE','EIFFEL TOWER',170,160,720)
if __name__=='__main__':
    a=sys.argv
    if MISS: print('MISSING',MISS)
    if a[1]=='sheet': f.sheet('h','h'); f.sheet('v','v',cols=9,w=230)
    if a[1]=='at': f.sheet(a[2],a[3],[float(x) for x in a[4:]],cols=6)
    if a[1]=='mix': f.mix(D+'/mix.wav'); f.audio(D+'/long.wav',[[0,f.END]]); [f.audio(f'{D}/{k}.wav',f.seg(v[0])) for k,v in REELS.items()]; print(f.END,{k:round(sum(b-a for a,b in f.seg(v[0])),1) for k,v in REELS.items()})
    if a[1]=='covers': covers()
    if a[1]=='long': f.rlist(f'{D}/long_{a[2]}.mp4','h',[[0,round(f.END*30)/30]],int(a[2]),int(a[3]))
    if a[1] in REELS: v=REELS[a[1]]; f.rlist(f'{D}/{a[1]}_{a[2]}.mp4','v',f.seg(v[0]),int(a[2]),int(a[3]),title=v[1])
