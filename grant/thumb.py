"""Grant covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/grant")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/grant"); import film as FM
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


def A(o):
    """the officer leans in. the President has never heard of speeding"""
    k=start(); burst(540,1100,(214,52,72),(232,78,96),16,.1); CAST['grb']={**CAST['gra'],'nb':1}
    cu2('wes',790,1060,1.95,rot=4,look=(-.9,.35),hx=-.3,lid=.34,brow=-.7,ew=32,pup=13,L=(-130,-210),R_=(130,-210)); cu2('grb',352,1380,2.1,rot=-5,look=(.15,-.15),hx=0,lid=0,brow=1.5,ew=42,pup=12,grin=.9,L=(-150,-250),R_=(150,-250))
    vign(); word('WHO,',540,350,230,WHT,-5); word('ME?',540,620,290,BUT,-5); save(o)
def B(o):
    """a huge calm hand, two horrified horses, one happy man"""
    k=start(); burst(540,1000,(40,160,190),(70,180,206),16,.1); hhead(250,830,2.0,H2,look=(.9,0),lid=0,pup=8,ew=48,brow=1.3,talk=1.,rot=-6); hhead(230,1420,2.25,H1,look=(.9,0),lid=0,pup=8,ew=48,brow=1.3,talk=1.,rot=-4); hand_(880,1180,1.15,-8); vign(); word('STOP!',500,470,320,BUT,-5); save(o)
def Cc(o):
    """on the fifty, with the evidence"""
    k=start(); flat((16,92,70)); burst(540,960,(16,92,70),(26,110,84),14,.1); fi(el(540,1180,520,640),(8,60,48)); fi(el(540,1180,490,606),(166,214,156)); CAST['grb']={**CAST['gra'],'nb':1}; k.save(); k.clipPath(el(540,1180,490,606),True)
    with at(650,660,1.1,8): fi(rr(-190,0,380,420,6),CRE); tx('ARREST',0,92,84,BUR,'bowl',mw=320); tx('REPORT',0,180,84,BUR,'bowl',mw=320)
    cu('grb',540,1400,2.5,look=(.3,-.95),lid=0,brow=1.5,ew=42,pup=12,L=(-190,-300),R_=(190,-300)); k.restore(); vign(); word('$50',250,420,250,BUT,-6); save(o)
cu=FM.cu
def D(o):
    """two men on one seat"""
    k=start(); grad((244,120,70),(255,206,130),0,1900); [cloud(a,b,s_,CRE) for a,b,s_ in((120,820,1.2),(980,900,1.1))]; cu2('wes',780,1150,2.15,look=(-.9,.1),hx=-.25,lid=.38,brow=-.6,ew=33,pup=13); cu2('gra',310,1310,2.15,look=(.1,0),lid=.1,brow=1.,ew=40,pup=13,grin=1,talk=.5); fi(cv((-100,1740,1),(1200,1700,1),(1200,2000,1),(-100,2000,1)),BUR); fi(rr(-100,1716,1300,40),BUT); vign(); word('NEED A',540,370,190,WHT,-4); word('RIDE?',540,570,260,BUT,-4); save(o)
BIG=np.zeros((3840,2160,4),np.uint8); BSF=skia.Surface(BIG)
def hi(f,o):
    """YouTube size: 2160 x 3840. keep words and faces between y 230 and y 1690 (1080 scale), x 70 to 1010"""
    a,b=FM.SF,FM.BUF; FM.SF,FM.BUF=BSF,BIG; g=globals(); st=g['start']
    def start2(): k=st(); k.scale(2,2); return k
    g['start']=start2; f(o); g['start']=st; BSF.getCanvas().resetMatrix(); FM.SF,FM.BUF=a,b
if __name__=='__main__': hi(A,'/tmp/yt.jpg'); [f(f'/tmp/t{n}.jpg') for n,f in dict(A=A,B=B,C=Cc,D=D).items()]; 
