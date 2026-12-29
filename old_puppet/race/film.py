import sys; sys.path.insert(0,'/home/claude/doc'); import stage; from stage import *
D='/home/claude/doc/race'; stage.BGDIR=D
f=Film(D,('THE WORST RACE','EVER RUN')); S=f.scene; X=f.SFX; at=f.at; tag=f.tag; T0=lambda k:f.T[k][0]
def fx(t,n,g,*a): X.append((t,n,g,*a))
RED=(214,50,44);BLU=(60,130,214);ORG=(238,150,40);YEL=(255,206,60);GRN=(70,150,84);PUR=(130,80,170)
def tg(k,word,n=0,off=0): t0=at(k,word,n,off); fx(t0-.08,'whoosh',.07,.2); fx(t0+.03,'pop',.13); fx(t0+.06,'woodk',.07); return t0
RC=(((250,248,240),'a',(110,66,38),(110,66,38)),((214,70,60),'c',(196,130,60),None),((70,130,200),'b',(40,30,34),(40,30,34)),((90,160,96),'a',(60,40,34),None),((240,180,70),'c',(120,64,40),None),((150,100,180),'b',(50,36,34),None))
def runner(c,i,x,y,s,t,num=None,shorts=(40,44,70),lean=0,squash=0,**k):
    cl,sk,hr,ta=RC[i%6]; sk=k.pop('skin',sk); kw={**dict(hat='none',skin=sk,hair=hr,tash=ta,shirt=cl,seed=4+i*3),**k}; man(c,x,y,s,t,pants=SK[sk],belt=False,lean=lean,squash=squash,**kw)
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(lean); c.translate(0,-3*math.sin(t*3.1+kw['seed']*1.7)+squash); shp(c,((-62,-196),(62,-196),(70,-112),(8,-112),(0,-134),(-8,-112),(-70,-112)),shorts,7,.08,2,1,60,False); n=str(num if num is not None else 7+i*6); rect(c,-40,-318,80,62,(255,252,244),6,0,3); txt(c,n,0,-270,50,center=True); c.restore()
RUN=lambda t,p=0: dict(walk=t*2.6+p,hands=((-120-26*math.sin(t*16+p),-300),(120-26*math.sin(t*16+p),-300)))
LZ=dict(skin='c',hair=(196,130,60),shirt=(250,248,240),tash=None,seed=5)
def lorz(c,x,y,s,t,**k): runner(c,1,x,y,s,t,**{**LZ,'num':31,**k})
def hicks(c,x,y,s,t,**k): runner(c,0,x,y,s,t,**{**dict(num=20,hair=(60,40,34),tash=None,shirt=(240,236,226),seed=2),**k})
def felix(c,x,y,s,t,cut=True,**k):
    kw={**dict(hat='beret',skin='b',hair=(40,30,34),tash=(40,30,34),shirt=(252,250,244),belt=False,seed=8),**k}; 
    if cut: runner(c,2,x,y,s,t,num=3,shorts=(70,64,80),**{q:v for q,v in kw.items() if q!='belt'})
    else: man(c,x,y,s,t,pants=(70,64,80),**kw)
def lenr(c,x,y,s,t,**k): runner(c,5,x,y,s,t,**{**dict(num=35,skin='b',hair=(30,24,26),shirt=(240,180,70),seed=16),**k})
def judge(c,x,y,s,t,i=0,**k): man(c,x,y,s,t,**{**dict(hat='bowler',hair=((150,140,130),(80,50,36))[i%2],tash=((150,140,130),(80,50,36))[i%2],shirt=((70,70,96),(110,76,60))[i%2],pants=(60,58,74),coat=True,belt=False,seed=31+i*3,skin='ac'[i%2]),**k})
def folk(c,i,x,y,s,t,**k): cl=((200,90,80),(90,140,170),(230,190,110),(120,160,110),(180,110,150))[i%5]; man(c,x,y,s,t,**{**dict(hat=('flat','bowler','none','slouch','none')[i%5],hair=((60,44,40),(150,130,116),(170,70,50),(120,72,40),(40,30,34))[i%5],shirt=cl,pants=dk(cl,.7),belt=False,skin='acb'[i%3],seed=50+i*3),**k})
def car(c,x,y,s,t,d=1,bump=0,colr=(170,50,50)):
    """open 1904 motor car"""
    c.save(); c.translate(x,y); c.scale(s*d,s); j=bump*6*math.sin(t*27); c.save(); c.translate(0,j); shp(c,((-250,-170),(-240,-300),(-120,-300),(-110,-190),(60,-190),(80,-250),(270,-240),(290,-110),(-260,-110)),colr,9,.05,2,1.5,60,False); rect(c,-232,-216,110,26,(110,60,50),6,0); line(c,[(70,-250),(20,-330)],9); shp(c,ell(10,-334,34,14,12),(60,56,66),6,0); shp(c,ell(284,-190,24,28,12),(255,236,160),7,0); rect(c,-280,-116,590,18,(60,56,66),7,0); c.restore()
    for wx in(-180,210): shp(c,ell(wx,-66,74,74,22),(236,226,206),8,0,3,1); shp(c,ell(wx,-66,54,54,20),(190,150,110),6,0,3,1); a=t*13*bool(bump); [c.drawLine(wx,-66,wx+54*math.cos(a+k*.785),-66+54*math.sin(a+k*.785),P(INK,255,5)) for k in range(8)]; c.drawCircle(wx,-66,13,P((210,170,80))); c.drawCircle(wx,-66,13,P(INK,255,5))
    c.restore()
def dog(c,x,y,s,t,d=1,run=0):
    c.save(); c.translate(x,y-(abs(math.sin(run*6.28))*26 if run else 0)); c.scale(s*d,s); K=(150,110,76)
    for a,p in((-110,0),(-70,3.14),(70,1.6),(110,4.7)): q=math.sin(run*12.56+p)*50 if run else 0; limb(c,[(a,-120),(a+q,-10)],26,K,7)
    shp(c,((-150,-190),(-60,-210),(80,-206),(150,-180),(140,-110),(0,-96),(-140,-110)),K,8,.08); limb(c,[(-140,-180),(-210,-250+20*math.sin(t*14))],18,K,7); c.translate(150,-240); shp(c,ell(0,0,74,64,16),K,8,.08); [shp(c,((a,-44),(a-6,-110),(a+36,-60)),dk(K),7,0,2,1,60,False) for a in(-50,14)]; shp(c,((40,-10),(120,-6),(116,26),(44,34)),lt(K,.2),7,0); shp(c,((44,34),(110,30),(98,60),(48,56)),(120,30,36),6,0); [shp(c,((56+i*18,30),(64+i*18,46),(72+i*18,30)),(255,253,246),4,0,1,.3,60,False) for i in range(3)]; shp(c,ell(118,-6,13,11,8),(40,28,32),5,0)
    for a in(-14,34): c.drawCircle(a,-18,18,P((255,253,246))); c.drawCircle(a+5,-16,9,P((20,14,16))); c.drawCircle(a,-18,18,P(INK,255,6)); line(c,[(a-18,-44),(a+14,-32)],8,amp=.2)
    c.restore()
def apple(c,x,y,s,bad=False): c.save(); c.translate(x,y); c.scale(s,s); shp(c,((0,-30),(34,-40),(50,-4),(30,42),(0,34),(-30,42),(-50,-4),(-34,-40)),(150,120,60) if bad else (240,150,96),7,.12,3); line(c,[(0,-30),(8,-58)],7); (c.drawCircle(-16,6,9,P((90,64,44))),c.drawCircle(18,-8,7,P((90,64,44)))) if bad else shp(c,((8,-50),(40,-66),(34,-40)),(110,170,80),5,0); c.restore()
def bottle2(c,x,y,s,label,colr,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); shp(c,((-60,160),(60,160),(62,-20),(26,-80),(26,-170),(-26,-170),(-26,-80),(-62,-20)),colr,9,.10,2,1.4,50,False); rect(c,-32,-200,64,36,(150,100,64),8,0); rect(c,-58,0,116,100,(255,250,236),7,0); F_=F('anton',min(46,46*104/max(104,F('anton',46).measureText(label)))); c.drawString(label,-F_.measureText(label)/2,64,F_,P(INK)); c.restore()
@sset
def road():
    A,s,c=start('hot',.60); ridge(c,1000,46,(150,186,112),3); ridge(c,1080,26,(176,200,116),5); ground(c,1150,(196,204,118),4); gum(c,-320,1170,.9,(96,150,80)); gum(c,1390,1180,1.0,(96,150,80)); shp(c,((-600,1300),(1680,1270),(1680,1720),(-600,1760)),(222,182,128),8,0,3,3,80); r=np.random.default_rng(4); [shp(c,ell(r.uniform(-560,1640),r.uniform(1330,1690),r.uniform(12,34),r.uniform(8,18),9),(180,146,110),6,.1,i) for i in range(44)]; return A,s
@sset
def stadium():
    A,s,c=start('day',.60); rect(c,-600,760,2300,330,(214,176,130),9,0); r=np.random.default_rng(5)
    for j in range(5):
        for i in range(48): x=-590+i*47+(j%2)*22; y=800+j*56; c.drawCircle(x,y,19,P(((246,194,150),(224,164,118),(252,208,170))[(i*7+j)%3])); c.drawCircle(x,y,19,P(INK,255,4)); c.drawRect(skia.Rect.MakeXYWH(x-20,y+16,40,30),P(((200,90,80),(90,140,170),(230,190,110),(120,160,110),(250,246,236))[(i*3+j*2)%5])); c.drawArc(skia.Rect.MakeXYWH(x-19,y-22,38,30),180,180,True,P(((60,54,64),(150,110,76),(236,226,206))[(i+j)%3]))
    rect(c,-600,1080,2300,60,(236,226,206),8,0); [c.drawRect(skia.Rect.MakeXYWH(-600+i*120,1086,60,48),P((200,70,60))) for i in range(20)]; ground(c,1140,(140,190,100),4,50); shp(c,((-600,1300),(1680,1290),(1680,1780),(-600,1790)),(206,130,90),8,0,3,2,90); [line(c,[(-600,y),(1680,y-6)],6,(250,240,220),int(y),1) for y in(1420,1550,1670)]; return A,s
@sset
def town():
    A,s,c=start('hot',.60); x=-580; k=0
    while x<1640: w=(210,170,240,190)[k%4]; h=(330,420,290,380)[k%4]; cl=((206,130,100),(230,200,150),(150,170,170),(190,110,90))[k%4]; rect(c,x,1160-h,w,h,cl,8,.03,k); rect(c,x-8,1140-h,w+16,30,dk(cl),7,0); [rect(c,x+24+i*58,1160-h+50+j*96,36,56,(170,210,226),6,0) for i in range(int((w-30)//58)) for j in range(int((h-90)//96))]; rect(c,x+w/2-26,1080,52,80,(110,70,50),7,0); x+=w+12; k+=1
    ground(c,1160,(222,186,136),4,90); [line(c,[(-600,y),(1680,y-4)],9,(130,120,126),int(y),1) for y in(1255,1300)]; return A,s
@sset
def orchard(): A,s,c=start('day',.60); ridge(c,1010,24,(150,190,110),3); ground(c,1110,(160,200,104),4); [ (rect(c,x-22,900,44,300,(140,96,64),8,.1,int(x)+600),shp(c,ell(x,800,190,150,18),(96,160,80),9,.08,int(x)+601,7,30),[apple(c,x+a,800+b,.42) for a,b in((-110,-20),(-40,-80),(50,-30),(110,40),(-60,60),(10,50))]) for x in(-300,170,900,1390)]; return A,s
@sset
def tent2(): A,s,c=flat((236,216,170)); [shp(c,((-600+i*150,-80),(-525+i*150,-80),(-525+i*150,1290),(-600+i*150,1290)),(214,84,70),0,0) for i in range(16)]; [line(c,[(-600+i*75,-80),(-600+i*75,1290)],4,(150,90,70),i,1) for i in range(31)]; ground(c,1280,(170,196,110),4,60); return A,s
@sset
def dream(): A,s,c=start('dusk',.60); ridge(c,1050,70,(150,90,170),3); ridge(c,1130,40,(190,100,160),5); ground(c,1200,(110,80,150),4); [shp(c,ell(x,y,r_,r_,18),cl,7,.1,int(x)+700) for x,y,r_,cl in((-300,700,70,(255,206,120)),(1300,660,90,(140,220,210)),(200,640,40,(255,150,170)),(980,760,50,(255,240,170)))]; return A,s
def medal(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); shp(c,((-70,-260),(-10,-260),(30,-60),(-20,-40)),(60,110,190),8,0); shp(c,((70,-260),(10,-260),(-30,-60),(20,-40)),(214,60,54),8,0); shp(c,ell(0,40,120,120,26),(250,206,74),10,.09); shp(c,ell(0,40,88,88,22),(255,226,130),7,0); txt(c,'1',0,92,140,(170,110,30),center=True); c.restore()
def finish(c,y=1180,broken=False): [rect(c,x-14,900,28,480,(250,246,236),8,.1,int(x)+9) for x in(180,900)]; rect(c,150,860,780,110,(214,50,44),9,0); txt(c,'FINISH',540,948,96,(255,252,240),center=True); None if broken else line(c,[(194,1220),(540,1232),(886,1220)],9,(255,252,240))
@S('a1')
def _(c,t,u,d): B(c,'road',1.05,-((t*300)%60)); car(c,560,1500,1.45,t,1,1); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,-100,1600,1200)); lorz(c,300,1420,1.05,t,mood='happy',gaze=(0,0),hands=((-104,-196),(150,-500+30*math.sin(t*12)))); c.restore(); dust(c,130,1500,t,7,1.4)
fx(T0('a1'),'engine',.13,2.4)
@S('a2')
def _(c,t,u,d): B(c,'tent2',1.05); hicks(c,430,1530,1.35,t,mood='tired',gaze=(.6,.2),tilt=-10+4*math.sin(t*2)); bottle2(c,850,1200,1.35,'POISON',(120,170,110),6+3*math.sin(t*4)); tag(c,'RAT POISON',540,700,t,A2,GRN,size=130)
A2=tg('a2','rat')
def zzz(c,x,y,t): [txt(c,'Z',x+i*50+8*math.sin(t*2+i),y-i*60-((t*40)%30),60+i*26,(255,252,244)) for i in range(3)]
def nap(c,x,y,s,t): c.save(); c.translate(x,y); c.rotate(-86); c.translate(-x,-y); felix(c,x,y+300*s,s,t,mood='bliss',blink=False,bob=.4); c.restore()
@S('a3')
def _(c,t,u,d): B(c,'orchard',1.05); nap(c,520,1430,1.1,t); zzz(c,300,1130,t); tag(c,'4TH PLACE',560,700,t,A3,ORG,size=130)
A3=tg('a3','fourth'); fx(at('a3','nap'),'snore',.12,1.1)
@S('a4')
def _(c,t,u,d): B(c,'stadium',1.05); medal(c,540,1200,1.7,t); tag(c,'THE OLYMPICS',540,680,t,A4,RED,size=130)
A4=tg('a4','olympics'); fx(A4,'cheer',.11,1.6); fx(A4,'clap',.08,1.5)
@S('b1')
def _(c,t,u,d): B(c,'town',1.03+.01*u); [folk(c,i,x,1500,1.12,t,mood='happy',hands=((-100,-560+24*math.sin(t*10+i)),(100,-560-24*math.sin(t*10+i)))) for i,x in enumerate((-180,60,300,780,1020))]; judge(c,540,1510,1.2,t,mood='happy'); tag(c,'ST. LOUIS, 1904',540,690,t,B1,ORG,size=120)
B1=tg('b1','1904')
@S('b2')
def _(c,t,u,d): B(c,'stadium',1.05); [runner(c,i,x,1490+16*(i%2),1.05,t,mood='calm' if t<at('b2','ninety') else 'tired',gaze=(0,0)) for i,x in enumerate((-250,-50,150,350,730,930,1130,1330))]; hicks(c,540,1510,1.1,t,mood='calm' if t<at('b2','ninety') else 'tired'); tag(c,'90°F+',540,700,t,B2,RED,size=160)
B2=tg('b2','ninety')
@S('b3')
def _(c,t,u,d): B(c,'road',1.05); a=t*2; shp(c,[(540+(190 if i%2 else 260)*math.cos(i*math.pi/14+t*.4),900+(190 if i%2 else 260)*math.sin(i*math.pi/14+t*.4)) for i in range(28)],(255,176,50),9,0,2,1,200,False); shp(c,ell(540,900,180,180,28),(255,224,90),9,.05); [ (c.drawCircle(x,880,34,P((255,253,246))),c.drawCircle(x,886,16,P((20,14,16))),c.drawCircle(x,880,34,P(INK,255,7)),line(c,[(x-34,826+(14 if x>540 else 0)),(x+34,826+(0 if x>540 else 14))],10)) for x in(480,600)]; line(c,[(490,970),(540,990),(590,970)],9); [runner(c,i,x,1560,.82,t,mood='tired',gaze=(0,-.7)) for i,x in enumerate((60,300,540,780,1020))]; tag(c,'3:00 PM',540,1190,t,B3,BLU,size=120)
B3=tg('b3','three')
@S('b4')
def _(c,t,u,d): B(c,'road',1.12,-((t*260)%70)); [runner(c,i,x,1530+20*(i%2),1.12,t,mood='strain',gaze=(.4,.5),lean=5,**RUN(t,i*.7)) for i,x in enumerate((130,430,750,1080))]; dust(c,60,1530,t,9,1.6); tag(c,'7 BIG HILLS',540,700,t,B4,GRN,size=124)
B4=tg('b4','seven'); fx(T0('b4'),'run',.10,4.6,.13)
def trolley(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); rect(c,-330,-380,660,320,(200,70,60),9,.03); rect(c,-350,-410,700,44,(240,220,180),8,0); [rect(c,-300+i*122,-340,96,120,(180,222,236),7,0) for i in range(5)]; rect(c,-330,-190,660,26,(240,200,100),6,0); [shp(c,ell(a,-44,50,50,18),(60,56,66),8,0) for a in(-210,210)]; line(c,[(0,-410),(60,-560)],8); c.restore()
@S('b5')
def _(c,t,u,d): B(c,'town',1.05); trolley(c,1500-330*u,1340,1.05); runner(c,3,300-20*u,1530,1.12,t,mood='wow',gaze=(.8,0),**RUN(t)); runner(c,1,20-20*u,1550,1.12,t,mood='wow',gaze=(.8,0),**RUN(t,1)); (dog(c,900,1560,.7,t,-1),folk(c,2,1090,1560,1.05,t,mood='calm',gaze=(-.5,0))) if t>at('b5','people',off=-.2) else None
fx(at('b5','trolleys'),'clang',.18); fx(at('b5','trains'),'horn',.12,1.2)
@S('b6')
def _(c,t,u,d): B(c,'road',1.05,-((t*300)%60)); car(c,860,1430,1.1,t,1,1,(70,110,90)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1200)); judge(c,690,1390,.8,t,0,mood='happy',gaze=(-.6,0)); c.restore(); [runner(c,i,x,1560,1.15,t,mood='strain',blink=True,gaze=(0,0),**RUN(t,i)) for i,x in enumerate((90,390))]; [dust(c,760+i*40,1520-i*40,t+i*.2,9,2.6,a=235) for i in range(4)]; tag(c,'DUST',360,700,t,B6,ORG,size=150)
B6=tg('b6','dust'); fx(T0('b6'),'engine',.14,4); fx(at('b6','blowing'),'wind',.12,2.4)
@S('b7')
def _(c,t,u,d): B(c,'blue',1.05); runner(c,3,540,1990,2.05,t,mood='tired',gaze=(0,-.6)); tag(c,'WATER STOPS: ?',540,710,t,B7,BLU,size=120)
B7=tg('b7','water')
@S('b8')
def _(c,t,u,d): sx,sy=shake(t,T0('b8')+.1,18); B(c,'road',1.05,sx,sy); limb(c,[(540,1500),(540,1250)],26,(150,104,64),8); rect(c,330,1150,420,110,(190,130,80),9,.04); bottle2(c,540,1010,.8,'WATER',(150,206,236)); tag(c,'1',540,1330,t,T0('b8')+.05,RED,size=220,rot=-5)
fx(T0('b8')+.05,'stamp',.42)
@S('b9')
def _(c,t,u,d): B(c,'stadium',1.2,0,0,4); judge(c,400,1550,1.45,t,0,mood='happy',gaze=(.6,.5),hands=((-60,-330),(100,-330))); rect(c,400,1080,180,220,(200,150,96),8,.04); rect(c,416,1100,148,190,(255,252,240),6,0); [line(c,[(430,1130+i*30),(550,1130+i*30)],5,(120,110,100),i) for i in range(5)]; runner(c,4,850,1550,1.2,t,mood='tired',gaze=(-.4,.4),tilt=8*math.sin(t*2)); tag(c,'AN EXPERIMENT',540,690,t,B9,PUR,size=112)
B9=tg('b9','happens'); [fx(B9+.4+i*.5,'pencil',.08,.4) for i in range(5)]
def down(c,i,x,y,s,t): c.save(); c.translate(x,y); c.rotate(88); c.translate(-x,-y); runner(c,i,x,y+300*s,s,t,mood='tired',bob=.5); c.restore()
@S('b10')
def _(c,t,u,d): B(c,'road',1.05); down(c,1,250,1400,.85,t); down(c,3,900,1420,.85,t); down(c,4,560,1600,.9,t); runner(c,2,560,1480,1.0,t,mood='tired',tilt=12,squash=30,gaze=(0,.8))
fx(T0('b10')+.5,'crickets',.03,1.2)
@S('c1')
def _(c,t,u,d): B(c,'rays',1.05); felix(c,480,1530,1.3,t,cut=False,mood='happy',hands=((-104,-196),(100,-590))); shp(c,((640,1270),(780,1270),(790,1450),(630,1450)),(150,100,64),8,.06); limb(c,[(650,1280),(560,1100)],14,(110,72,48),6); [rect(c,660+i*34,1230-i*8,60,70,(255,252,240),6,0,i) for i in range(3)]; line(c,[(880,1530),(880,900)],8,(206,40,44)); line(c,[(850,900),(910,900)],8,(206,40,44)); tag(c,"5'1\"",880,1180,t,C1b,RED,size=110); tag(c,'FELIX CARVAJAL',540,690,t,C1,BLU,size=112)
C1=tg('c1','felix'); C1b=tg('c1','five')
def coins(c,x,y,n): [shp(c,ell(x+(i%4)*44,y-(i//4)*20,32,14,12),(250,206,74),6,.1,i) for i in range(n)]
@S('c2')
def _(c,t,u,d): g=t>at('c2','loses',off=-.1); B(c,'tent2',1.05); rect(c,120,1330,840,60,(70,130,90),9,.02); rect(c,170,1390,40,160,(120,80,54),8,0); rect(c,870,1390,40,160,(120,80,54),8,0); r_=t*9 if at('c2','loses',off=-1.2)<t<at('c2','playing') else .3; [ (c.save(),c.translate(x,1270),c.rotate(math.degrees(r_)*q),rect(c,-40,-40,80,80,(255,252,244),8,.04),[c.drawCircle(a,b,8,P((206,40,44))) for a,b in((-18,-18),(18,18),(0,0))],c.restore()) for x,q in((500,1),(610,-1))]; (coins(c,250,1310,12),) if not g else coins(c,740,1310,12); c.save(); c.clipRect(skia.Rect.MakeLTRB(-600,-100,1700,1330)); felix(c,300,1560,1.2,t,cut=False,mood='happy' if not g else 'sad',gaze=(.6,.6)); folk(c,1,830,1560,1.2,t,mood='happy' if g else 'calm',gaze=(-.6,.6)); c.restore(); rect(c,120,1330,840,60,(70,130,90),9,.02); (coins(c,250,1310,12) if not g else coins(c,740,1310,12)); tag(c,'$0',300,700,t,C2,RED,size=150)
C2=tg('c2','loses'); [fx(at('c2','loses')-1+i*.13,'woodk',.09) for i in range(7)]
@S('c3')
def _(c,t,u,d): B(c,'road',1.05); felix(c,330,1520,1.2,t,cut=False,mood='calm',gaze=(.8,0),hands=((-104,-196),(170,-400))); rect(c,60,1430,130,110,(150,96,60),8,.05); line(c,[(100,1430),(110,1400),(140,1400),(150,1430)],8); car(c,1500-420*u,1460,1.0,t,-1,1,(70,110,90)); rect(c,430,900,260,120,(190,130,80),8,.04) if 0 else None; tag(c,'HITCHHIKING',540,700,t,C3,ORG,size=116)
C3=tg('c3','hitchhikes'); fx(T0('c3'),'engine',.12,2.4)
@S('c4')
def _(c,t,u,d): B(c,'stadium',1.05); runner(c,0,60,1500,1.1,t,mood='wow',gaze=(.8,0)); runner(c,3,1020,1500,1.1,t,mood='wow',gaze=(-.8,0)); felix(c,540,1530,1.3,t,cut=False,mood='happy'); [tag(c,s_,x,y,t,at('c4',w),cl,size=62,rot=r_) for s_,x,y,w,cl,r_ in(('LONG PANTS',850,1200,'long',BLU,4),('DRESS SHIRT',250,1130,'dress',GRN,-5),('STREET SHOES',240,1290,'street',ORG,-3),('BERET',800,700,'beret',RED,5))]
[fx(at('c4',w),'pop',.13) for w in('long','dress','street','beret')]
@S('c5')
def _(c,t,u,d): k=t>at('c5','turns',off=-.05); B(c,'stadium',1.15,0,0,3); felix(c,430,1540,1.35,t,cut=k,mood='wow' if not k else 'happy',gaze=(.6,.7)); runner(c,1,870,1540,1.2,t,mood='happy',gaze=(-.8,.3),hands=((-170,-250),(104,-196))); a=12+14*math.sin(t*22) if not k else 10; [ (c.save(),c.translate(630,1300),c.rotate(q*a),limb(c,[(0,0),(-110,0)],14,(200,206,216),6,False),shp(c,ell(50,q*18,34,26,12),(214,60,54),8,0),c.restore()) for q in(-1,1)]; tag(c,'SNIP!',560,700,t,C5,RED,size=140)
C5=tg('c5','turns'); [fx(at('c5','scissors')+i*.28,'snap',.13) for i in range(5)]
@S('c6')
def _(c,t,u,d): B(c,'road',1.05,-((t*200)%60)); [folk(c,i,x,1430,.95,t,mood='happy',gaze=(.4,0),hands=((-104,-196),(100,-520+30*math.sin(t*11+i)))) for i,x in enumerate((-260,40,860,1140))]; felix(c,460,1560,1.25,t,mood='happy',walk=t*2.2,gaze=(.8*math.sin(t*2.6),0),hands=((-130,-540+30*math.sin(t*13)),(130,-300))); tag(c,'BEST DAY EVER',540,700,t,C6,GRN,size=116)
C6=tg('c6','best'); fx(at('c6','waving'),'cheer',.05,1.8,6)
@S('c7')
def _(c,t,u,d): g=t>at('c7','grabs',off=-.1); B(c,'road',1.05); car(c,330,1450,1.15,t,1,0,(70,110,90)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1230)); [folk(c,i,x,1400,.95,t,mood='calm' if not g else 'wow',gaze=(.8,0)) for i,x in((3,190),(2,330))]; c.restore(); q=max(0,t-at('c7','runs')); felix(c,790+520*q,1550,1.2,t,mood='sad' if at('c7','no')<t<at('c7','grabs') else 'happy',gaze=(-.8,0) if not q else (.8,0),walk=t*3 if q else 0,hands=((-170,-370),(104,-196)) if not g else ((-60,-330),(60,-330))); (apple(c,740+520*q,1160,.9),apple(c,850+520*q,1160,.9)) if g else [apple(c,430+i*50,1180,.7) for i in range(2)]; bubble(c,'NO.',330,650,t,at('c7','no'),(0,110),110,t1=at('c7','grabs'))
fx(at('c7','no'),'pop',.13); fx(at('c7','grabs'),'whoosh',.16); fx(at('c7','runs'),'run',.13,1.2,.1)
@S('c8')
def _(c,t,u,d): r=t>at('c8','rotten',off=-.1); B(c,'orchard',1.05); felix(c,540,1530,1.25,t,mood='happy' if not r else 'sad',gaze=(.4,-.4) if not r else (.5,.4),hands=((-104,-196),(110,-420))); apple(c,690,1000,1.3,r); tag(c,'ROTTEN',540,700,t,C8,GRN,size=140)
C8=tg('c8','rotten'); fx(at('c8','apple'),'snap',.12)
@S('c9')
def _(c,t,u,d): B(c,'dream',1.3+.03*math.sin(t*6),6*math.sin(t*9),0,4); felix(c,540,1960,2.0,t,mood='sad',tilt=8*math.sin(t*5),gaze=(0,.6),hands=((-40,-260),(40,-260))); tag(c,'UH OH',540,700,t,T0('c9')+.4,ORG,size=150)
fx(T0('c9')+.3,'growl',.16,.9,60); fx(T0('c9')+1.3,'growl',.13,.8,52)
@S('c10')
def _(c,t,u,d): B(c,'orchard',1.05); nap(c,520,1440,1.15,t); zzz(c,300,1130,t); [runner(c,i,((x+t*330)%2300)-600,1330,.6,t,mood='wow',gaze=(0,.6),**RUN(t,i)) for i,x in enumerate((0,500,1300))] if t>at('c10','middle') else None; tag(c,'NAP TIME',540,700,t,C10,BLU,size=130)
C10=tg('c10','nap'); fx(at('c10','lies'),'cloth',.12,.4); fx(at('c10','nap'),'snore',.13,1.3); fx(at('c10','olympics'),'snore',.11,1.0)
@S('c11')
def _(c,t,u,d): e=t>at('c11','comes',off=-.2); B(c,'stadium',1.05); finish(c,broken=e); felix(c,540 if e else 240+130*min(u,2),1550,1.25,t,mood='happy',walk=0 if e else t*2.4,hands=((-110,-560),(110,-560)) if e else None); tag(c,'4TH PLACE!',540,700,t,C11,GRN,size=140)
C11=tg('c11','fourth'); fx(C11,'cheer',.12,1.8); fx(C11,'clap',.09,1.6)
@S('d1')
def _(c,t,u,d): B(c,'road',1.05,-((t*300)%60)); lenr(c,560,1540,1.25,t,mood='happy',gaze=(.6,0),lean=5,**RUN(t)); [runner(c,i,x,1500,1.0,t,mood='tired',gaze=(.6,0),**RUN(t,i)) for i,x in((3,60),(1,-220))]; tag(c,'LEN, SOUTH AFRICA',540,700,t,D1,BLU,size=94)
D1=tg('d1','len'); fx(T0('d1'),'run',.10,3.0,.12)
@S('d2')
def _(c,t,u,d): B(c,'road',1.15,0,0,2); q=back(t,at('d2','mean',off=-.1),at('d2','mean',off=.3)); lenr(c,300,1550,1.25,t,mood='calm' if q<.2 else 'wow',gaze=(.8,.3)); dog(c,1400-540*q,1550,1.25,t,-1)
fx(at('d2','mean'),'growl',.24,.9,95); fx(at('d2','shows'),'growl',.18,.5,120)
@S('d3')
def _(c,t,u,d): B(c,'orchard',1.05,((t*420)%70)); lenr(c,330-10*math.sin(t*3),1530,1.15,t,mood='wow',gaze=(.8,.2),lean=-9,**RUN(t*1.4)); dog(c,810+20*math.sin(t*5),1550,1.05,t,-1,run=t*2.2); dust(c,1000,1540,t,7,1.3); tag(c,'WRONG WAY',540,700,t,D3,RED,size=130)
D3=tg('d3','wrong'); fx(T0('d3'),'run',.17,2.8,.07); [fx(T0('d3')+.3+i*.6,'growl',.13,.3,130) for i in range(4)]
@S('d4')
def _(c,t,u,d): e=t>at('d4','ninth',off=-.3); B(c,'stadium',1.05); finish(c,broken=e); lenr(c,540 if e else 200+130*min(u,2.4),1550,1.25,t,mood='tired' if not e else 'happy',walk=0 if e else t*2.6,hands=((-110,-560),(110,-560)) if e else None); tag(c,'9TH!',540,700,t,D4,GRN,size=150)
D4=tg('d4','ninth'); fx(D4,'cheer',.09,1.4)
@S('e1')
def _(c,t,u,d): B(c,'rays',1.05); lorz(c,430,1540,1.35,t,mood='happy',gaze=(.6,0),hands=((-104,-196),(150,-400))); medal(c,850,1130,1.2,t); tag(c,'CHEATER',430,1330,t,E1,RED,size=110,rot=-8)
E1=tg('e1','cheated'); fx(at('e1','gold'),'shing',.13)
@S('e2')
def _(c,t,u,d): B(c,'town',1.05); [rect(c,640+(i%4)*96+((i//4)%2)*40,1450-(i//4)*52,92,48,(200,100,76),6,.05,i) for i in range(20)]; lorz(c,360,1530,1.25,t,mood='calm',gaze=(.6,.2),hands=((-104,-196),(160,-330))); tag(c,'FRED LORZ',540,700,t,E2,BLU,size=130)
E2=tg('e2','fred'); [fx(T0('e2')+1+i*.4,'woodk',.09) for i in range(4)]
@S('e3')
def _(c,t,u,d): g=t>at('e3','so',off=-.1); B(c,'road',1.05); car(c,560 if g else 1080,1500,1.4,t,1,.3); (lorz(c,330,1540,1.2,t,mood='strain',gaze=(0,.8),hands=((-40,-190),(40,-190)),squash=26,lean=6) if not g else (c.save(),c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1210)),lorz(c,300,1430,1.05,t,mood='happy',gaze=(.4,0)),c.restore())); tag(c,'MILE 9',540,700,t,E3,ORG,size=130)
E3=tg('e3','nine'); fx(at('e3','cramp'),'creak',.10,.6); fx(at('e3','car'),'engine',.12,1.4)
@S('e4')
def _(c,t,u,d): B(c,'road',1.05,-((t*420)%60)); [runner(c,i,((x-t*170)%2300)-600,1440,.9,t,mood='wow',gaze=(.3,-.3),**RUN(t,i)) for i,x in((3,200),(1,900),(4,1600))]; car(c,560,1580,1.3,t,1,1); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1310)); lorz(c,320,1510,1.0,t,mood='happy',gaze=(.4,-.3),hands=((-104,-196),(150,-500+30*math.sin(t*12)))); c.restore(); dust(c,200,1580,t,7,1.3); tag(c,'11 MILES BY CAR',540,700,t,E4,RED,size=104)
E4=tg('e4','eleven'); fx(T0('e4'),'engine',.14,4)
@S('e5')
def _(c,t,u,d): B(c,'road',1.05); car(c,560,1540,1.45,t,1,0); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1240)); lorz(c,300,1460,1.05,t,mood='wow',gaze=(.8,0)); c.restore(); [c.drawCircle(860+30*math.sin(i*2+t*2),1180-260*((t*.7+i*.12)%1),(26+60*((t*.7+i*.12)%1)),P((110,106,116),220*(1-((t*.7+i*.12)%1)))) for i in range(9)]
fx(T0('e5')+.3,'clang',.26); fx(T0('e5')+.8,'creak',.12,.9)
@S('e6')
def _(c,t,u,d): B(c,'blue',1.05); lorz(c,540,1990,2.1,t,mood='calm' if t<at('e6','feel') else 'happy',gaze=(.6,-.5) if t<at('e6','feel') else (0,0)); a=back(t,at('e6','know'),at('e6','know',off=.25)); (c.save(),c.translate(890,790),c.scale(a,a),shp(c,ell(0,0,74,74,18),(255,224,84),9,.08),rect(c,-32,64,64,50,(150,150,166),8,0),c.restore()) if a>.01 else None
fx(at('e6','know'),'shing',.11)
@S('e7')
def _(c,t,u,d): e=t>at('e7','crosses',off=.1); B(c,'stadium',1.05); finish(c,broken=e); lorz(c,540 if e else 60+160*min(u,3),1550,1.25,t,mood='happy',walk=0 if e else t*2.6,hands=((-110,-560),(110,-560)) if e else None); tag(c,'1ST PLACE!',540,700,t,E7,YEL,INK,size=130)
E7=tg('e7','first'); fx(T0('e7'),'run',.10,2.8,.12); fx(E7-.4,'cheer',.13,2.0)
@S('e8')
def _(c,t,u,d): B(c,'stadium',1.05); lorz(c,360,1530,1.25,t,mood='happy',gaze=(.6,0),hands=((-110,-560),(104,-196))); judge(c,860,1530,1.2,t,0,mood='happy',gaze=(-.8,0),hands=((-170,-370),(104,-196))); medal(c,630,1130,.62,t); [c.drawRect(skia.Rect.MakeXYWH(-420+(i*137)%1900,560+((i*211+t*420)%1080),16,26),P(((255,206,60),(60,130,214),(214,50,44),(90,180,100))[i%4])) for i in range(70)]
fx(T0('e8'),'cheer',.14,3.0); fx(T0('e8'),'clap',.10,3.0)
@S('e9')
def _(c,t,u,d): k=t>at('e9','wasnt',off=-.05); B(c,'stadium',1.15,0,0,3); (judge(c,540,1570,1.45,t,1,mood='angry',talk=.5+.5*math.sin(t*20),gaze=(.6,0),hands=((-104,-196),(190,-400))) if not k else (lorz(c,330,1560,1.35,t,mood='wow',gaze=(.8,-.4)),judge(c,860,1560,1.25,t,1,mood='angry',gaze=(-.8,0),hands=((-190,-370),(104,-196))))); a=back(t,at('e9','car',off=-.4),at('e9','car')); (c.save(),c.translate(560,700),c.scale(a,a),shp(c,ell(0,0,220,130,22),(255,253,246),9,.02),car(c,-6,86,.52,t),c.restore()) if a>.01 else None
fx(at('e9','hey'),'stamp',.26); fx(at('e9','car'),'pop',.15); fx(at('e9','car'),'drumm',.2,.8)
@S('e10')
def _(c,t,u,d): B(c,'rays',1.05); lorz(c,540,1990,2.1,t,mood='happy',gaze=(.8*math.sin(t*4),0),talk=0); tag(c,'JUST A JOKE?',540,700,t,E10,ORG,size=130)
E10=tg('e10','joke'); fx(E10+.2,'boing',.08)
@S('e11')
def _(c,t,u,d): B(c,'stadium',1.05); [judge(c,x,1530,1.25,t,i,mood='angry',gaze=(0,0),blink=False) for i,x in enumerate((-200,170,540,910,1280))]
fx(T0('e11')+.5,'crickets',.035,1.3)
@S('f1')
def _(c,t,u,d): B(c,'road',1.05,-((t*120)%60)); hicks(c,540,1540,1.3,t,mood='tired',gaze=(0,.4),tilt=14*math.sin(t*2.2),lean=6*math.sin(t*2.2),walk=t*1.2); tag(c,'THOMAS HICKS',540,700,t,F1,BLU,size=120)
F1=tg('f1','thomas')
def coach(c,x,y,s,t,i=0,**k): man(c,x,y,s,t,**{**dict(hat='flat',shirt=((120,110,90),(90,110,130))[i],skin='ac'[i],hair=((60,44,40),(170,100,50))[i],tash=((60,44,40),None)[i],pants=(80,74,84),belt=False,seed=61+i*3),**k})
@S('f2')
def _(c,t,u,d): n=t>at('f2','no',off=-.05); B(c,'road',1.05); hicks(c,300,1540,1.25,t,mood='sad',gaze=(.8,0),hands=((40,-330),(100,-330))); coach(c,830,1540,1.25,t,0,mood='calm' if not n else 'angry',gaze=(-.8,0),hands=((-104,-196),(150,-470))); bottle2(c,1020,900,.62,'WATER',(150,206,236)); tag(c,'NO WATER',540,700,t,F2,RED,size=140)
F2=tg('f2','no'); fx(F2,'stamp',.28)
@S('f3')
def _(c,t,u,d): B(c,'tent2',1.05); rect(c,60,1370,960,70,(170,110,70),9,.03); [shp(c,ell(250+i*90,1330,38,48,14),(255,250,240),8,.1,i,1) for i in range(3)]; k=back(t,at('f3','strychnine',off=-.1),at('f3','strychnine',off=.15)); (c.save(),c.translate(740,1180),c.scale(k,k),bottle2(c,0,0,1.2,'STRYCHNINE',(120,170,110)),c.restore()) if k>.01 else None; tag(c,'EGG WHITES',360,1120,t,F3,ORG,size=88,rot=-4); tag(c,'+ STRYCHNINE',540,700,t,F3b,GRN,size=120)
F3=tg('f3','egg'); F3b=tg('f3','strychnine')
@S('f4')
def _(c,t,u,d): sx,sy=shake(t,at('f4','rat'),16); B(c,'rays',1.05,sx,sy); bottle2(c,540,1160,2.0,'POISON',(120,170,110),4*math.sin(t*5)); rx=880; c.save(); c.translate(rx,1500); shp(c,ell(0,-60,110,62,16),(150,146,160),8,.08); shp(c,ell(-100,-90,54,46,14),(150,146,160),8,.08); [shp(c,ell(a,-140,24,24,12),(230,170,170),7,0) for a in(-124,-76)]; limb(c,[(100,-50),(180,-20),(230,-60)],10,(230,170,170),6,False); [ (c.drawCircle(a,-96,13,P((255,253,246))),c.drawCircle(a,-94,6,P((20,14,16))),c.drawCircle(a,-96,13,P(INK,255,5))) for a in(-116,-84)]; c.restore(); tag(c,'RAT POISON',540,690,t,F4,RED,size=140)
F4=tg('f4','rat'); fx(F4,'drumm',.26,1.0,55)
@S('f5')
def _(c,t,u,d): k=t>at('f5','a',1,off=-.15) and t>at('f5','little',off=-.2); B(c,'desk',1.02); paper(c,540,1080,-1,880,760); txt(c,'STRYCHNINE IN 1904',540,790,72,center=True); [ (rect(c,x-130,900,260,360,cl,9,.03),txt(c,s1,x,1000,64,(255,252,244),center=True)) for x,cl,s1 in((330,(90,160,96),'TINY BIT'),(750,(200,54,48),'TOO MUCH'))]; txt(c,'AWAKE',330,1180,84,(255,252,244),center=True) if t>at('f5','wakes') else None; txt(c,'DEAD',750,1180,84,(255,252,244),center=True) if t>at('f5','kills') else None
fx(at('f5','wakes'),'pop',.13); fx(at('f5','kills'),'stamp',.32)
@S('f6')
def _(c,t,u,d): B(c,'road',1.08); hicks(c,480,1550,1.3,t,mood='tired',gaze=(.4,-.2),tilt=10); coach(c,860,1550,1.2,t,0,mood='happy',gaze=(-.8,0),hands=((-170,-420),(104,-196))); coach(c,90,1550,1.2,t,1,mood='happy',gaze=(.8,0),hands=((-104,-196),(170,-400))); bottle2(c,660,1030,.62,'BRANDY',(190,120,60),-40); bottle2(c,300,1070,.55,'POISON',(120,170,110),40); tag(c,'+ BRANDY',540,700,t,F6,ORG,size=130)
F6=tg('f6','brandy'); [fx(at('f6','more')+i*.25,'glug',.12) for i in range(4)]; [fx(F6+.2+i*.22,'glug',.12) for i in range(5)]
@S('f7')
def _(c,t,u,d): B(c,'dream',1.1+.05*math.sin(t*2),20*math.sin(t*1.7),12*math.sin(t*2.3)); hicks(c,480,1560,1.3,t,mood='wow',gaze=(.8*math.sin(t*5),.6*math.cos(t*4)),tilt=12*math.sin(t*3),walk=t*1.2); [bottle2(c,880+60*math.sin(t+i),900+i*230,.5,'HI!',((150,206,236),(255,190,120))[i],20*math.sin(t*2+i)) for i in range(2)]; tag(c,'20 MORE MILES?!',540,700,t,F7,PUR,size=104)
F7=tg('f7','twenty'); fx(T0('f7'),'boing',.09); fx(T0('f7')+1.1,'boing',.07); fx(T0('f7'),'wind',.07,4,400,1400)
@S('f8')
def _(c,t,u,d): B(c,'stadium',1.05); x=min(1,u/4); finish(c,broken=x>.8); X_=170+370*x; coach(c,X_-235,1550,1.2,t,0,mood='strain',walk=t*1.6,gaze=(.8,0),hands=((-104,-196),(130,-400))); coach(c,X_+235,1550,1.2,t,1,mood='strain',walk=t*1.6+.5,gaze=(-.8,0),hands=((-130,-400),(104,-196))); hicks(c,X_,1510,1.15,t,mood='tired',tilt=16,gaze=(0,.7),hands=((-150,-380),(150,-380)),walk=t*2,lean=5)
fx(at('f8','carry'),'cheer',.09,2.0)
@S('f9')
def _(c,t,u,d): B(c,'stadium',1.3,0,-120,4); c.save(); c.translate(540,1560); c.scale(2.3,2.3); w=t*3.4
for _k in(): pass
def feet(c,t):
    B(c,'stadium',1.4,0,-160,5); [ (limb(c,[(540+q*70,620),(540+q*74+60*math.sin(t*15+q),1000),(540+q*78+130*math.sin(t*15+q*1.57),1250-60*abs(math.cos(t*15+q)))],96,SK['a'],10),shp(c,ell(540+q*78+130*math.sin(t*15+q*1.57)+26,1290-60*abs(math.cos(t*15+q)),104,46,14),(84,54,40),10,.06)) for q in(-1,1)]; rect(c,370,500,340,220,(40,44,70),10,.06); shadow(c,540,1500,230,80); [line(c,[(230-i*40,1000+i*90),(330-i*40,1000+i*90)],9,(255,252,244),i) for i in range(3)]
f.F['f9']=lambda c,t,u,d: feet(c,t); fx(T0('f9'),'whoosh',.09,.6); fx(T0('f9')+1,'whoosh',.09,.6); fx(T0('f9')+1.9,'boing',.07)
@S('f10')
def _(c,t,u,d): B(c,'rays',1.05); hicks(c,540,1560,1.35,t,mood='tired',tilt=12,gaze=(0,.6)); medal(c,540,1230,.62,t); tag(c,'GOLD MEDAL',540,690,t,F10,YEL,INK,size=130)
F10=tg('f10','gold'); fx(F10,'shing',.12); fx(F10+.2,'clap',.06,1.4,2)
@S('g1')
def _(c,t,u,d): B(c,'desk',1.02); q=t>at('g1','only',off=-.1); paper(c,540,1080,1,940,800); [ (c.save(),c.translate(170+(i%8)*106,860+(i//8)*165),c.scale(.24,.24),runner(c,i,0,300,1,1,mood='happy' if not q or i<14 else 'sad'),c.restore(),(line(c,[(130+(i%8)*106,770+(i//8)*165),(210+(i%8)*106,930+(i//8)*165)],12,(206,40,44)) if q and i>=14 else None)) for i in range(32)]; tag(c,'14 OF 32',540,660,t,G1,RED,size=120)
G1=tg('g1','fourteen'); fx(at('g1','only'),'pencil',.14,.5)
@S('g2')
def _(c,t,u,d): B(c,'blue',1.05); shp(c,ell(540,1160,300,300,36),(255,250,236),12,.03); rect(c,500,800,80,64,(180,186,200),9,0); [line(c,[(540+250*math.sin(i*math.pi/6),1160-250*math.cos(i*math.pi/6)),(540+275*math.sin(i*math.pi/6),1160-275*math.cos(i*math.pi/6))],10) for i in range(12)]; a=t*1.2; line(c,[(540,1160),(540+220*math.sin(a),1160-220*math.cos(a))],12,(206,40,44)); tag(c,'3:28:53',540,1330,t,G2,RED,size=120); tag(c,'SLOWEST EVER',540,690,t,G2,ORG,size=120)
G2=tg('g2','slowest'); [fx(T0('g2')+i*.5,'snap',.06) for i in range(6)]
@S('g3')
def _(c,t,u,d): B(c,'desk',1.02); paper(c,540,1080,-2,820,820); txt(c,'1908 GAMES',540,790,96,center=True); [txt(c,s_,250,920+i*100,66,(60,60,90)) for i,s_ in enumerate(('LONG JUMP','HAMMER THROW','MARATHON','TUG OF WAR'))]; (line(c,[(240,1096),(240+330*ss(t,at('g3','canceled'),at('g3','canceled',off=.4)),1096)],14,(206,40,44)) if t>at('g3','canceled') else None)
fx(at('g3','canceled'),'pencil',.14,.4)
@S('g4')
def _(c,t,u,d): B(c,'stadium',1.05); lorz(c,330,1540,1.25,t,mood='sad',gaze=(.6,.3)); judge(c,840,1540,1.25,t,0,mood='angry',gaze=(-.8,0),hands=((-190,-400),(104,-196))); stamp(c,'BANNED',470,1190,t,at('g4','ban'),130,-10)
fx(at('g4','ban'),'stamp',.42)
@S('g5')
def _(c,t,u,d): k=t>at('g5','let',off=-.1); B(c,'stadium',1.05); lorz(c,330,1540,1.25,t,mood='sad' if not k else 'happy',gaze=(.6,0),hands=((-30,-330),(30,-330)) if not k else None); judge(c,840,1540,1.25,t,0,mood='angry' if not k else 'calm',gaze=(-.8,0)); bubble(c,'SORRY',330,640,t,at('g5','sorry'),(0,110),96,colr=(60,80,140))
fx(at('g5','sorry'),'pop',.12)
@S('g6')
def _(c,t,u,d): B(c,'town',1.05,-((t*240)%50)); [runner(c,i,x,1510,1.05,t,mood='strain',gaze=(.5,0),**RUN(t,i)) for i,x in((3,70),(4,-190),(0,1010),(2,1270))]; lorz(c,540,1550,1.25,t,mood='strain',gaze=(.6,0),lean=5,**RUN(t)); tag(c,'BOSTON, 1905',540,690,t,G6,BLU,size=120)
G6=tg('g6','boston'); fx(T0('g6'),'run',.13,2.8,.1)
@S('g7')
def _(c,t,u,d): B(c,'stadium',1.05); finish(c,broken=True); lorz(c,540,1560,1.35,t,mood='happy',hands=((-110,-560),(110,-560))); [c.drawRect(skia.Rect.MakeXYWH(-420+(i*137)%1900,560+((i*211+t*420)%1080),16,26),P(((255,206,60),(60,130,214),(214,50,44),(90,180,100))[i%4])) for i in range(80)]; tag(c,'HE WINS!',540,690,t,G7,GRN,size=150)
G7=tg('g7','wins'); fx(G7,'cheer',.14,1.8); fx(G7,'clap',.1,1.8)
@S('g8')
def _(c,t,u,d): B(c,'town',1.05); lorz(c,250,1550,1.25,t,mood='happy',gaze=(.5,0)); car(c,810,1500,1.0,t); k=ss(t,at('g8','we',off=-.1),at('g8','we',off=.15)); (line(c,[(590,1180),(590+440*k,1180+360*k)],26,(214,40,44)),line(c,[(1030,1180),(1030-440*k,1180+360*k)],26,(214,40,44))) if k>0 else None; judge(c,540,1550,1.1,t,0,mood='calm',gaze=(.8,.2)); tag(c,'NO CAR',540,690,t,G8,RED,size=150)
G8=tg('g8','no'); fx(at('g8','we'),'stamp',.34)
MISS=[k for k,_ in f.CUT if k not in f.F]
REELS=dict(r1=(['c1-c11'],('HE TOOK A NAP','MID-RACE')),r2=(['e1-e11','g4-g8'],('HE CHEATED','WITH A CAR')),r3=(['a4','b2','b7-b10','f1-f10','g2'],('HE WON ON','RAT POISON')))
def covers():
    def d1(c): B(c,'orchard',1.05); nap(c,520,1540,1.25,.2); zzz(c,300,1150,.2)
    def d2(c): B(c,'road',1.05); car(c,560,1720,1.6,1,1,1); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1390)); lorz(c,300,1640,1.25,1.2,mood='happy',hands=((-104,-196),(150,-500))); c.restore()
    def d3(c): B(c,'rays',1.05); hicks(c,400,1720,1.5,1.2,mood='tired',tilt=-8,gaze=(.5,.2)); bottle2(c,860,1300,1.5,'POISON',(120,170,110),8)
    def dh(c): B(c,'road',1.05); car(c,-90,1600,1.3,1,1,1); c.save(); c.clipRect(skia.Rect.MakeLTRB(-500,0,1700,1330)); lorz(c,-300,1530,1.05,1.2,mood='happy',hands=((-104,-196),(150,-480))); c.restore(); hicks(c,640,1700,1.2,1.2,mood='tired',tilt=-8,gaze=(.5,.2)); bottle2(c,900,1330,.9,'POISON',(120,170,110),8); dog(c,1240,1590,1.15,1.2,-1)
    f.cover(D+'/cover-r1.jpg','v',d1,'HE TOOK A NAP','MID-RACE',152,180); f.cover(D+'/cover-r2.jpg','v',d2,'HE CHEATED','WITH A CAR',190,180); f.cover(D+'/cover-r3.jpg','v',d3,'HE WON ON','RAT POISON',190,180); f.cover(D+'/cover-long.jpg','h',dh,'THE WORST RACE','EVER RUN',160,190,715)
if __name__=='__main__':
    a=sys.argv
    if MISS: print('MISSING',MISS)
    if a[1]=='sheet': f.sheet('h','h'); f.sheet('v','v',cols=9,w=230)
    if a[1]=='at': f.sheet(a[2],a[3],[float(x) for x in a[4:]],cols=6)
    if a[1]=='mix': f.mix(D+'/mix.wav'); f.audio(D+'/long.wav',[[0,f.END]]); [f.audio(f'{D}/{k}.wav',f.seg(v[0])) for k,v in REELS.items()]; print(f.END,{k:round(sum(b-a for a,b in f.seg(v[0])),1) for k,v in REELS.items()})
    if a[1]=='covers': covers()
    if a[1]=='long': f.rlist(f'{D}/long_{a[2]}.mp4','h',[[0,round(f.END*30)/30]],int(a[2]),int(a[3]))
    if a[1] in REELS: v=REELS[a[1]]; f.rlist(f'{D}/{a[1]}_{a[2]}.mp4','v',f.seg(v[0]),int(a[2]),int(a[3]),title=v[1])
