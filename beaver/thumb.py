"""covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/beaver")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/beaver"); import film as FM
def start(): k=FM.SF.getCanvas(); pk.setc(k); k.resetMatrix(); kit.CLK[0]=1.; kit.SHD[0]=0; return k
def save(o): FM.SF.flushAndSubmit(); cv2.imwrite(o,FM.BUF[...,2::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
def word(s,x,y,z,col,rot=-5,edge=INK,w=850):
    z=min(z,fit(s,w,'bowl')); m=tw(s,z,'bowl'); f=F_(z)
    with at(x,y,1,rot): k=pk.c; k.drawString(s,-m/2+14,18,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(WHT,z*.075)) ; k.drawString(s,-m/2,0,f,P(col))
F_=lambda z:pk.F('bowl',z)
def vign(): pk.c.drawRect(R(0,0,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[skia.Color(0,0,0,0),skia.Color(20,10,50,120)],[.55,1.])))
def fall_bg(a,b):
    burst(540,760,a,b,16,.12); 
def fist(x,y,s,r):
    with at(x,y,s,r): fi(el(0,0,96,84),BRD); [fi(rr(-84+i*44,-118,36,90,18),BRD) for i in range(4)]; fi(el(0,10,58,46),(150,88,62))
def A(o):
    """falling at the camera, scared, plane above"""
    k=start(); fall_bg((32,150,226),(74,182,244)); plane(560,500,1.0,-9,1.)
    beaver(540,2230,3.55,lid=0,look=(0,-.15),talk=1.,brow=1.3,gog=0,cheek=.22,L=(-120,-60),R_=(120,-60),pup=9,ew=46,arms=False,tail=40,rot=-5)
    noodle((150,1560),(60,1130),-90,120,BRD); noodle((930,1540),(1010,1100),90,120,BRD); fist(92,1080,1.25,-16); fist(986,1050,1.25,16)
    vign(); word('AGAIN?!',540,400,330,(255,222,48)); save(o)
def B(o):
    """deadpan face, man pushing, clear joke"""
    k=start(); burst(540,1000,(255,92,60),(255,128,84),16,.1); elmo(250,2050,1.55,7,look=(1,.1),hx=.9,lid=0,grin=1,talk=.9,brow=1.2,L=(330,-560),R_=(400,-700),bL=-60,bR=-60,ew=34,pup=8)
    box(735,1690,1.95,0,front=False); beaver(735,1680,1.95,lid=.56,gog=0,look=(0,0),brow=-.5,L=(-120,-60),R_=(120,-60),ew=40,pup=15); box(735,1690,1.95,0,back=False); vign(); word('TEST',560,330,300,WHT,-4); word('PILOT',560,560,300,(255,222,48),-4); save(o)
def C(o):
    """only the face"""
    k=start(); fall_bg((255,196,30),(255,214,84)); chute(540,760,2.5,1,0,(COR,CR),(0,420),0.); beaver(540,2360,3.9,lid=.52,look=(0,0),brow=-.7,gog=0,ew=42,pup=16,L=(-110,-60),R_=(110,-60)); vign(); word('NOT AGAIN',540,500,270,WHT); save(o)
def D(o):
    """the odd picture that tells the story: pushed out of an open plane door, over mountains"""
    k=start(); grad((40,160,232),(190,232,244)); mounts(1990,PUR,3,520); cloud(150,1180,1.3); cloud(960,1500,1.5)
    fi(cv((-200,-100,1),(690,-100,1),(570,900),(470,1500),(300,2000,1),(-200,2000,1)),MUS); fi(rr(-60,640,470,830,70),INK)
    elmo(130,2190,1.36,9,look=(1,.25),hx=.9,lid=0,grin=1,talk=.9,brow=1.2,L=(440,-640),R_=(440,-770),bL=-50,bR=-50,ew=38,pup=8,legs=False)
    fi(cv((-200,1440,1),(483,1420,1),(430,1640),(300,2000,1),(-200,2000,1)),COR); fi(rr(-200,1424,690,30,15),mix(COR,INK,.25))
    with at(752,1600,1,8): box(0,0,1.7,0,front=False); beaver(0,-10,1.72,lid=.56,gog=0,look=(0,0),brow=-.5,ew=41,pup=16,L=(-120,-60),R_=(120,-60)); box(0,0,1.7,0,back=False)
    vign(); word('TEST',548,436,200,WHT,-4); word('PILOT',548,610,215,(255,222,48),-4); save(o)
BIG=np.zeros((3840,2160,4),np.uint8); BSF=skia.Surface(BIG)
def hi(f,o):
    """YouTube size: 2160 x 3840. keep words and faces between y 230 and y 1690 (1080 scale), x 70 to 1010"""
    a,b=FM.SF,FM.BUF; FM.SF,FM.BUF=BSF,BIG; g=globals(); st=g['start']
    def start2(): k=st(); k.scale(2,2); return k
    g['start']=start2; f(o); g['start']=st; BSF.getCanvas().resetMatrix(); FM.SF,FM.BUF=a,b
def shadebody(x,y,s,rot):
    """soft shadow side and a light edge so the face looks round"""
    with at(x,y,s,rot):
        k=pk.c; b=cv((-72,-402),(0,-430),(72,-402),(104,-300),(126,-130),(98,-18),(0,2),(-98,-18),(-126,-130),(-104,-300)); k.save(); k.clipPath(b,True)
        k.drawRect(R(-200,-450,400,470),skia.Paint(Shader=skia.GradientShader.MakeLinear([(-20,0),(125,0)],[skia.Color(60,20,40,0),skia.Color(60,20,40,105)]))); k.restore()
def E1(o):
    """falling, bored, the plane leaves above him"""
    k=start(); grad((20,120,220),(150,222,250),0,1900); [fi(rr(x,y,w,l,9),WHT,.55) for x,y,w,l in((70,760,16,420),(985,640,18,520),(930,1330,14,380),(140,1330,14,330),(1030,1250,12,300))]
    cloud(120,1560,1.5); cloud(1010,1690,1.7);  plane(700,330,.72,-8,1.)
    beaver(560,2400,3.75,rot=-7,lid=.50,look=(-.35,-.1),brow=-.7,gog=0,ew=43,pup=17,L=(-128,-70),R_=(128,-70)); shadebody(560,2400,3.75,-7)
    vign(); word('NOT',330,500,215,WHT,-6); word('AGAIN',560,690,260,(255,222,48),-6); save(o)
def E2(o):
    """held by the scruff: the frame people see, made into a poster"""
    k=start(); burst(430,900,(0,150,160),(28,182,188),16,.1); elmo(330,2420,1.85,-3,look=(1,.25),hx=.8,lid=0,grin=1,talk=1.,brow=1.3,L=(-170,-560),R_=(262,-905),ew=40,pup=10)
    beaver(800,1660,1.75,rot=7,lid=.5,look=(0,0),brow=-.7,gog=0,ew=42,pup=16,L=(-112,-60),R_=(112,-60),tail=-58); shadebody(800,1660,1.75,7); ci(790,905,70,SKIN); [fi(rr(735+i*34,900,28,64,14),mix(SKIN,COR,.12)) for i in range(4)]
    vign(); word('AGAIN!',540,440,300,(255,222,48),-5); save(o)
def E3(o):
    """two seats: scared lady, bored pilot"""
    k=start(); flat((214,70,62)); [fi(rr(-40+i*300,-10,16,1940),(184,52,52)) for i in range(5)]; ci(540,760,210,(150,40,46)); ci(540,760,172,SKY); cloud(500,800,.8)
    beaver(300,1930,2.35,lid=.52,look=(.9,0),hx=.4,brow=-.5,gog=0,ew=43,pup=16,L=(-60,-130),R_=(60,-130),bendL=-20,bendR=20); shadebody(300,1930,2.35,0)
    FM.lady(0,800,1930,2.2,lid=0,look=(-.5,0),talk=1,brow=1.3,ew=46,pup=9,L=(-112,-330),R_=(112,-330),bendL=-40,bendR=40); shadebody(800,1930,2.2,0)
    vign(); word('FIRST TIME?',540,470,300,(255,222,48),-4); save(o)
if __name__=='__main__': A('tA.jpg'); B('tB.jpg'); C('tC.jpg'); D('tD.jpg'); E1('tE1.jpg'); E2('tE2.jpg'); E3('tE3.jpg'); hi(E1,'Beaver YouTube thumbnail.jpg')
