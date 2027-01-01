"""covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/beaver")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/beaver"); import film as FM
def start(): k=FM.SF.getCanvas(); pk.setc(k); k.resetMatrix(); kit.CLK[0]=1.; kit.SHD[0]=0; return k
def save(o): FM.SF.flushAndSubmit(); cv2.imwrite(o,FM.BUF[...,2::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
def word(s,x,y,z,col,rot=-5,edge=INK,w=980):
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
if __name__=='__main__': A('tA.jpg'); B('tB.jpg'); C('tC.jpg'); D('tD.jpg')
