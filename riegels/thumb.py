"""Riegels covers: one huge feeling, one short word, one odd thing behind it. python3 thumb.py"""
import sys; sys.path.insert(0,"/home/claude/ink/poster"); import pk; sys.path.insert(0,"/home/claude/ink/riegels")
from kit import *; import kit; sys.path.insert(0,"/home/claude/ink/riegels"); import film as FM
def start(): k=FM.SF.getCanvas(); pk.setc(k); k.resetMatrix(); kit.CLK[0]=1.; kit.SHD[0]=0; return k
def save(o): FM.SF.flushAndSubmit(); cv2.imwrite(o,FM.BUF[...,2::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
def word(s,x,y,z,col,rot=-5,edge=INK,w=850):
    z=min(z,fit(s,w,'bowl')); m=tw(s,z,'bowl'); f=F_(z)
    with at(x,y,1,rot): k=pk.c; k.drawString(s,-m/2+14,18,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(edge,z*.22)); k.drawString(s,-m/2,0,f,ST(WHT,z*.075)) ; k.drawString(s,-m/2,0,f,P(col))
F_=lambda z:pk.F('bowl',z)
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
def A(o):
    """tug: happy Roy runs left, Benny pulls his shirt, two goals"""
    k=start(); burst(540,1000,(20,150,90),(34,172,106),16,.1)
    guy('ben',800,2010,2.1,rot=8,look=(-.9,.1),hx=-.55,talk=1,brow=1.5,lid=0,ew=46,pup=8,L=(-190,-300),R_=(150,-660),br=50); guy('roy',350,2210,2.3,rot=-9,look=(-.6,0),hx=-.35,talk=.8,grin=1,brow=1,lid=0,ew=44,pup=15,L=(-90,-250),R_=(150,-300),hold=lambda:ball(0,-262,1.15,-30))
    vign(); word('WRONG',540,350,270,WHT,-5); word('WAY!',540,590,300,(255,214,40),-5); save(o)
def A2(o):
    """the same fight, whole faces, the goal the other way"""
    k=start(); burst(540,1000,(255,120,40),(255,146,62),16,.1); 
    guy('ben',778,1985,1.88,rot=7,look=(-.9,.1),hx=-.5,talk=1,brow=1.5,lid=0,ew=47,pup=8,L=(-190,-300),R_=(150,-300)); sh(778,1985,1.88,7,'ben')
    guy('roy',384,2150,2.08,rot=-7,look=(.1,0),hx=-.1,talk=.8,grin=1,brow=1,lid=0,ew=45,pup=16,L=(-96,-250),R_=(140,-290),hold=lambda:ball(8,-262,1.25,-24)); sh(384,2150,2.08,-7,'roy')
    vign(); word('WRONG',540,400,275,WHT,-5); word('GOAL!',540,628,280,(255,226,50),-5); save(o)
def B(o):
    """he thinks they are cheering"""
    k=start(); burst(540,900,(24,140,170),(36,164,192),16,.1); FM.fan(20,10,.01,1.)
    for w,x,y,s_,hx in(('mcn',150,1430,1.25,.3),('fan',905,1400,1.3,-.3),('cb2',540,1290,1.1,0),('old',40,1830,1.35,.4),('cb1',1040,1830,1.35,-.4)): guy(w,x,y,s_,talk=1,brow=1.5,lid=0,pup=7,ew=40,look=(hx*2,.1),hx=hx,L=(-130,-600) if w in('mcn','fan') else (-120,-200),R_=(130,-600) if w in('mcn','fan') else (120,-200),bl=-50,br=50)
    pk.c.drawRect(R(0,0,1080,1920),P((10,60,100),.14))
    guy('roy',540,2570,2.75,rot=-4,look=(0,0),talk=.8,grin=1,brow=1.2,lid=.12,ew=45,pup=17,L=(-110,-330),R_=(110,-330),hold=lambda:ball(0,-300,1.3,-8)); sh(540,2570,2.75,-4,'roy')
    vign(); word('THEY',540,345,220,WHT,-4); word('LOVE ME!',540,550,300,(255,222,48),-4); save(o)
def Cc(o):
    """field map poster: a tiny man, a huge arrow"""
    k=start(); flat(TURF); [fi(rr(0,120+i*210,1080,105),TUR2) for i in range(9)]; [fi(rr(0,118+i*210,1080,10),CRE) for i in range(9)]
    arrow(560,1420,1.25,0,(255,214,40)); guy('roy',610,1700,1.75,run=.12,rot=-12,look=(-.6,0),hx=-.5,talk=.8,grin=1,brow=1,L=(-96,-236),hold=lambda:ball(-64,-268,.95,-58)); vign(); word('GOAL IS',540,350,230,WHT,-4); word('THAT WAY',540,560,260,(255,214,40),-4); save(o)
def D(o):
    """the moment he understands"""
    k=start(); burst(540,1050,(26,74,190),(40,96,214),16,.1)
    guy('ben',905,1560,1.25,rot=6,look=(-.8,0),hx=-.5,lid=.5,brow=-.3,L=(-100,-190),R_=(110,-190)) 
    guy('roy',440,2460,3.0,rot=-3,look=(0,0),lid=0,pup=7,ew=46,brow=1.6,sad=1,talk=.35,L=(-70,-250),R_=(80,-250),hold=lambda:ball(5,-250,1.2,0)); sh(440,2460,3.0,-3,'roy')
    vign(); word('OTHER',540,350,260,WHT,-5); word('GOAL!',540,580,300,(255,214,40),-5); save(o)
BIG=np.zeros((3840,2160,4),np.uint8); BSF=skia.Surface(BIG)
def hi(f,o):
    """YouTube size: 2160 x 3840. keep words and faces between y 230 and y 1690 (1080 scale), x 70 to 1010"""
    a,b=FM.SF,FM.BUF; FM.SF,FM.BUF=BSF,BIG; g=globals(); st=g['start']
    def start2(): k=st(); k.scale(2,2); return k
    g['start']=start2; f(o); g['start']=st; BSF.getCanvas().resetMatrix(); FM.SF,FM.BUF=a,b
if __name__=='__main__': [f(f'/tmp/t{n}.jpg') for n,f in dict(A=A2,B=B,C=Cc).items()]; hi(A2,'/tmp/yt.jpg')
