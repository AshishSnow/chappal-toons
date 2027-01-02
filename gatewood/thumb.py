"""Gatewood covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/gatewood")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/gatewood"); import film as FM
def start(): k=FM.SF.getCanvas(); pk.setc(k); k.resetMatrix(); kit.CLK[0]=1.; kit.SHD[0]=0; return k
def save(o): FM.SF.flushAndSubmit(); cv2.imwrite(o,FM.BUF[...,2::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
def word(s,x,y,z,col,rot=-5,edge=INK,w=850):
    z=min(z,fit(s,w,'bowl')); m=tw(s,z,'bowl'); f=F_(z)
    with at(x,y,1,rot): k=pk.c; k.drawString(s,-m/2+14,18,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(WHT,z*.075)) ; k.drawString(s,-m/2,0,f,P(col))
F_=lambda z:pk.F('bowl',z); BUT=YEL=(255,222,60)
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


cu=FM.cu
for _w in('gg','gh','gs','g1','g2','po'): CAST[_w]={**CAST[_w],'nb':1}
def A(o):
    """calm face in a duck curtain, the storm takes a cow"""
    k=start(); burst(540,1100,(236,58,112),(250,92,140),16,.1); FM.cow(800,800,1.0,-24) if 0 else None
    cu2('gs',540,1260,3.3,look=(0,0),lid=.36,brow=-.3,ew=33,pup=14,L=(-110,-170),R_=(110,-170)); FM.rain(1.,.75,26,0,30,(214,236,255),13,230); vign(); word('WHAT',500,395,215,WHT,-5); word('STORM?',550,620,290,YEL,-5); save(o)
def B(o):
    """grandma nose to nose with a snake"""
    k=start(); flat((120,214,120)); fi(pg((560,-300),(1400,-300),(1400,2300),(470,2300)),(112,78,214)); snake(840,2150,2.3,1.1,look=(-.9,0),lid=0,brow=1.2,pup=7,h=440,talk=.9,tong=.5); cu2('gg',300,1290,2.55,rot=3,look=(.9,0),hx=.3,lid=.36,brow=-.4,ew=33,pup=13,L=(-110,-170),R_=(110,-170)); vign(); word('EXCUSE',540,385,225,WHT,-4); word('ME.',540,650,290,YEL,-4); save(o)
def Cc(o):
    """carried by a tough guy, she gives the orders"""
    k=start(); burst(540,900,(40,120,230),(74,150,246),16,.1); cu2('gg',640,820,1.95,rot=5,look=(-.1,.4),lid=.05,brow=-1.2,talk=1,ew=34,pup=12,L=(-130,-170),R_=(210,-560),br=40); cu2('g1',470,1420,2.35,look=(.5,-.9),lid=0,brow=1.5,ew=38,pup=9,talk=.5,sad=.5,L=(-130,-210),R_=(130,-210)); vign(); word('FASTER!',540,420,250,YEL,-5); save(o)
def D(o):
    """four rangers look for her. she helps"""
    k=start(); flat((52,40,120)); burst(540,1100,(52,40,120),(70,56,148),16,.1); fi(pg((330,1060),(1500,300),(1500,1500)),YEL,.30)
    cu2('r1',760,1010,1.75,rot=5,look=(.9,-.1),lid=0,brow=1.5,pup=8,ew=36,talk=.9); cu2('gg',350,1330,2.35,rot=-3,look=(.1,0),lid=.34,brow=.2,ew=34,pup=13,brk=1,leaf=1,L=(-130,-190),R_=(130,-190)); vign(); word('NOT',390,370,230,WHT,-5); word('LOST.',560,590,280,YEL,-5); save(o)
BIG=np.zeros((3840,2160,4),np.uint8); BSF=skia.Surface(BIG)
def hi(f,o):
    """YouTube size: 2160 x 3840. keep words and faces between y 230 and y 1690 (1080 scale), x 70 to 1010"""
    a,b=FM.SF,FM.BUF; FM.SF,FM.BUF=BSF,BIG; g=globals(); st=g['start']
    def start2(): k=st(); k.scale(2,2); return k
    g['start']=start2; f(o); g['start']=st; BSF.getCanvas().resetMatrix(); FM.SF,FM.BUF=a,b
if __name__=='__main__': hi(A,'/tmp/yt.jpg'); [f(f'/tmp/t{n}.jpg') for n,f in dict(A=A,B=B,C=Cc,D=D).items()]
