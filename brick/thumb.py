"""Riegels covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/brick")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/brick"); import film as FM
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
def parcel(x,y,s,rot):
    """a whole brick bank, tied up like a present, with a stamp"""
    with at(x,y,s,rot):
        fi(rr(-470,-940,940,970,30),INK,.0); bankf(0,0,1.,1.,0,T=0)
        for a in(-210,190): fi(rr(a-17,-946,34,950),(255,236,190)); fi(rr(a+9,-946,8,950),(226,190,130))
        fi(rr(-458,-470-26,916,34),(255,236,190)); fi(rr(-458,-470,916,8),(226,190,130))
        [(fi(cv((-10,-940,1),(q*120,-1090),(q*210,-1030),(q*150,-950)),RED),fi(cv((0,-945),(q*90,-1030),(q*140,-1010),(q*100,-960)),BRK2)) for q in(-1,1)]; ci(0,-950,42,RED); fi(rr(-300,-905,600,150,14),PLU2); tx('BANK',0,-784,140,BUT,'bowl')
def bigstamp(x,y,s,rot):
    with at(x,y,s,rot): [ci(-120+i*40,q*150,18,CRE) for i in range(7) for q in(-1,1)]; [ci(q*130,-130+i*43,18,CRE) for i in range(7) for q in(-1,1)]; fi(rr(-130,-150,260,300),CRE); fi(rr(-104,-124,208,248),RED); tx('U.S.',0,-20,90,CRE,'bowl'); tx('MAIL',0,70,90,CRE,'bowl',mw=186)
def A(o):
    """he holds up a whole bank like a package. the clerk disagrees"""
    k=start(); burst(540,1150,(36,176,170),(58,196,186),16,.1)
    parcel(560,1180,.66,-6); bigstamp(800,720,.72,8)
    guy('wil',290,2330,1.95,look=(.5,0),hx=.3,grin=1,talk=.5,brow=1,lid=0,ew=40,pup=15,L=(-120,-600),R_=(190,-640),bl=-40,br=40) if 0 else None
    cu2('wil',330,1390,1.75,rot=-3,look=(.5,.05),hx=.2,grin=1,talk=.6,brow=1,lid=0,ew=39,pup=15,L=(-205,-600),R_=(170,-610),bl=-40,br=40)
    cu2('pm',800,1500,1.6,rot=4,look=(-.5,-.7),lid=0,brow=1.8,ew=44,pup=8,talk=.9,L=(-130,-240),R_=(150,-240))
    vign(); word('MAIL',540,330,230,WHT,-4); word('THIS.',540,520,250,BUT,-4); save(o)
def B(o):
    """buried"""
    k=start(); flat(PLUM); wall(540,700,5,4,1.35,3,0); wall(20,1980,1,6,1.4,5); wall(1060,1980,1,6,1.4,6)
    k.drawRect(R(0,0,1080,1920),P((60,20,60),.30))
    cu2('pm',540,1060,3.3,rot=-3,look=(0,0),lid=0,brow=1.7,ew=46,pup=8,talk=.95,sad=.5,arms=False); wall(540,2060,4,2,1.5,7)
    vign(); word("THAT'S",540,330,210,WHT,-4); word('MONDAY.',540,530,260,BUT,-4); save(o)
def Cc(o):
    """burnt man, clipboard"""
    k=start(); burst(540,1100,(255,150,40),(255,176,60),16,.1); fi(pg((-300,1250),(1400,1000),(1400,2300),(-300,2300)),RED); FM.SH; CAST['drs']={**CAST['drv'],'skin':(250,192,152),'body':b_coat((110,82,76),(214,190,166),None,1.02),'slv':(110,82,76)}
    flame(120,1560,3.6,.4,1); flame(980,1500,3.9,.7,2)
    cu2('drs',440,1130,2.8,look=(.1,0),lid=.36,brow=.2,talk=.15,grin=0,mud=1,ew=37,pup=12,L=(-130,-200),R_=(140,-262),br=-30)
    with at(840,1530,1.75,8): fi(rr(-120,-170,240,320,12),WOD3); fi(rr(-102,-140,204,270,4),CRE); fi(rr(-46,-190,92,44,8),GRY); [fi(rr(-80,-100+i*40,160,12),(206,186,166)) for i in range(4)]; tx('X ____',0,112,62,RED,'bowl',mw=166); [fi(rr(-150,0+i*34,70,30,15),(250,192,152)) for i in range(4)]
    vign(); word('SIGN',540,395,225,BUT,-4); word('HERE.',540,622,235,WHT,-4); save(o)
def D(o):
    """the clerk has to carry the whole bank"""
    k=start(); burst(540,900,(30,170,168),(54,192,186),16,.1); parcel(540,1510,.90,-3); bigstamp(810,960,.9,9)
    cu2('pm',540,1390,2.45,rot=0,look=(0,-.8),lid=0,brow=1.5,ew=46,pup=9,talk=1.,L=(-158,-560),R_=(158,-560),bl=-60,br=60)
    [fi(cv((540+q*(330+i*26),980+i*90,1),(540+q*(352+i*26),1020+i*90),(540+q*(330+i*26),1046+i*90),(540+q*(308+i*26),1020+i*90)),(170,228,255)) for q in(-1,1) for i in range(0)]
    vign(); word("IT'S",540,372,200,WHT,-4); word('MAIL.',540,598,240,BUT,-4); save(o)
BIG=np.zeros((3840,2160,4),np.uint8); BSF=skia.Surface(BIG)
def hi(f,o):
    """YouTube size: 2160 x 3840. keep words and faces between y 230 and y 1690 (1080 scale), x 70 to 1010"""
    a,b=FM.SF,FM.BUF; FM.SF,FM.BUF=BSF,BIG; g=globals(); st=g['start']
    def start2(): k=st(); k.scale(2,2); return k
    g['start']=start2; f(o); g['start']=st; BSF.getCanvas().resetMatrix(); FM.SF,FM.BUF=a,b
if __name__=='__main__': [f(f'/tmp/t{n}.jpg') for n,f in dict(A=A,B=B,C=Cc,D=D).items()]; hi(D,'/tmp/yt.jpg')
