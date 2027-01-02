"""Chicago River covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/river")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/river"); import film as FM
def start(): k=FM.SF.getCanvas(); pk.setc(k); k.resetMatrix(); kit.CLK[0]=1.; kit.SHD[0]=0; return k
def save(o): FM.SF.flushAndSubmit(); cv2.imwrite(o,FM.BUF[...,2::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
def word(s,x,y,z,col,rot=-5,edge=INK,w=850):
    z=min(z,fit(s,w,'bowl')); m=tw(s,z,'bowl'); f=F_(z)
    with at(x,y,1,rot): k=pk.c; k.drawString(s,-m/2+14,18,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(WHT,z*.075)) ; k.drawString(s,-m/2,0,f,P(col))
F_=lambda z:pk.F('bowl',z); BUT=(255,214,64)
def vign(): pk.c.drawRect(R(0,0,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[skia.Color(0,0,0,0),skia.Color(20,10,50,120)],[.55,1.])))
def fall_bg(a,b):
    burst(540,760,a,b,16,.12); 
def sh(x,y,s,rot,who):
    """soft shadow side on the face and body"""
    K=CAST[who]
    with at(x,y,s,rot):
        k=pk.c; p=jaw(K['w'],K['j'],K.get('h',226)); k.save(); k.translate(0,-432); k.clipPath(p,True); k.drawRect(R(-140,-300,280,320),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(110,20)],[skia.Color(90,20,40,0),skia.Color(90,20,40,95)]))); k.restore()
def arrow(x,y,s,rot,col,edge=INK,t=''):
    with at(x,y,s,rot): 
        p=pg((330,-120),(330,120),(-60,120),(-60,230),(-360,0),(-60,-230),(-60,-120)); pk.c.drawPath(p,ST(edge,44)); pk.c.drawPath(p,ST(WHT,16)); fi(p,col); t and tx(t,120,44,128,INK,'bowl')
def cu2(who,x,fy,s,rot=0,**k): 
    y=fy+s*(570-(190-CAST[who].get('lg',190))); guy(who,x,y,s,rot=rot,**k); J=190-CAST[who].get('lg',190)
    K=CAST[who]
    if not k.get('hx',0): 
        k_=pk.c; k_.save(); k_.translate(x,y); k_.rotate(rot); k_.scale(s,s); k_.translate(0,J-432); k_.clipPath(jaw(K['w'],K['j'],K.get('h',226)),True); k_.drawRect(R(-140,-300,280,320),skia.Paint(Shader=skia.GradientShader.MakeLinear([(20,0),(120,20)],[skia.Color(90,20,40,0),skia.Color(90,20,40,80)]))); k_.restore()

def rshade(x,y,s,rot=0,lean=0):
    """soft shadow side on the river"""
    k=pk.c
    with at(x,y,s,rot):
        b=cv((-330,40,1),(-262,-20),(-232,-190),(-214+lean*.5,-350),(-130+lean*.9,-476),(20+lean,-540),(150+lean*1.1,-520),(140+lean,-420),(160+lean*.8,-340),(214+lean*.5,-210),(250,-40),(330,40,1)); k.save(); k.clipPath(b,True); k.drawRect(R(-400,-700,900,800),skia.Paint(Shader=skia.GradientShader.MakeLinear([(20,0),(250,0)],[skia.Color(10,20,50,0),skia.Color(10,20,50,110)]))); k.restore()
def A(o):
    """a man tries to turn a river around"""
    k=start(); burst(540,1100,(0,160,214),(40,186,232),16,.1); DK=dict(col=(176,160,58),dark=(120,108,40),foam=(232,218,120),junk=1)
    riv(655,1830,2.1,DK,lid=.44,look=(-.7,.35),hx=-.1,brow=-.1,ew=62,pup=18,lean=40); rshade(655,1830,2.1,0,40)
    cu2('bos',200,1560,1.3,rot=16,look=(.7,-.9),hx=.3,lid=0,brow=-1.3,talk=.9,ew=39,pup=10,L=(200,-330),R_=(230,-250)); water(1850,1.,DK)
    vign(); word('TURN',540,385,235,WHT,-4); word('AROUND.',540,600,235,BUT,-4); save(o)
def B(o):
    """she drinks the river. the river looks at you"""
    k=start(); burst(540,1000,(255,206,50),(255,222,104),16,.1)
    cu2('cit',300,980,2.15,rot=-4,look=(.7,.2),hx=.15,lid=0,brow=1.2,talk=.15,grin=0,ew=40,pup=12,L=(-120,-210),R_=(120,-180))
    with at(765,1720,4.3,5):
        p=pg((-76,-215),(76,-215),(58,0),(-58,0)); fi(p,ICE,.75); k.save(); k.clipPath(p,True); fi(rr(-90,-60,180,70),SLG); riv(0,0,.345,lid=.45,look=(-.3,-.15),brow=.4,ew=66,pup=19,T=1.3); k.restore(); k.drawPath(p,ST(WHT,9)); k.drawLine(-60,-190,-48,-30,ST(WHT,7,.8))
    vign(); word('CRUNCHY.',540,500,250,WHT,-5); save(o)
def Cc(o):
    """green, with a hat, not amused"""
    k=start(); burst(540,1000,(255,84,124),(255,116,148),16,.1); riv(520,1830,2.35,GREEN,lid=.45,look=(0,-.05),brow=.1,ew=62,pup=19); rshade(520,1830,2.35); water(1850,1.,GREEN)
    with at(640,640,1.95,9): fi(el(0,0,130,22),(14,92,52)); fi(cv((-78,0,1),(-70,-120,1),(70,-120,1),(78,0,1)),(20,120,66)); fi(rr(-76,-44,152,34),INK); fi(rr(-22,-50,44,44,4),(255,214,70)); fi(rr(-11,-39,22,22,2),INK)
    vign(); word("I'M A RIVER.",540,1610,230,WHT,-3); save(o)
def D(o):
    """dragged backward past his own city"""
    k=start(); flat((40,40,110)); fi(pg((-300,1250),(1400,700),(1400,2300),(-300,2300)),(255,92,120)); [fi(rr(700+(i*70)%260,760+i*120,420,20,9),CRE,.9) for i in range(6)]
    riv(560,1720,2.15,lid=0,look=(-.3,.0),brow=1.7,talk=1.,sad=.4,lean=-130,rot=-8,ew=66,pup=11,R_=(262,-520),br=-60); rshade(560,1720,2.15,-8,-130); water(1740,1.)
    vign(); word('OTHER',540,385,235,BUT,-5); word('WAY!',540,600,255,WHT,-5); save(o)
BIG=np.zeros((3840,2160,4),np.uint8); BSF=skia.Surface(BIG)
def hi(f,o):
    """YouTube size: 2160 x 3840. keep words and faces between y 230 and y 1690 (1080 scale), x 70 to 1010"""
    a,b=FM.SF,FM.BUF; FM.SF,FM.BUF=BSF,BIG; g=globals(); st=g['start']
    def start2(): k=st(); k.scale(2,2); return k
    g['start']=start2; f(o); g['start']=st; BSF.getCanvas().resetMatrix(); FM.SF,FM.BUF=a,b
if __name__=='__main__': hi(A,'/tmp/yt.jpg'); [f(f'/tmp/t{n}.jpg') for n,f in dict(A=A,B=B,C=Cc,D=D).items()]; 
