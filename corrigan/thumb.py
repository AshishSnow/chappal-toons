"""YouTube cover, wide: python3 thumb.py"""
import film as FM; from kit import *; import kit
O=np.zeros((1440,2560,4),np.uint8); S=skia.Surface(O); k=S.getCanvas()
def word(s,x,y,z,col,rot=-4,w=1100,edge=INK):
    z=min(z,fit(s,w,'bowl')); m=tw(s,z,'bowl'); f=F('bowl',z)
    with at(x,y,1,rot): c=pk.c; c.drawString(s,-m/2+12,16,f,ST(edge,z*.22)); c.drawString(s,-m/2,0,f,ST(edge,z*.22)); c.drawString(s,-m/2,0,f,ST(WHT,z*.07)); c.drawString(s,-m/2,0,f,P(col))
def shade_(who,x,y,s,tilt=0): pass
def go(f,o): pk.setc(k); k.resetMatrix(); k.scale(1.3334,1.3334); kit.CLK[0]=1.; base.CLK[0]=1.; f(); S.flushAndSubmit(); cv2.imwrite(o,O[...,2::-1],[1,94])
def A():
    grad((40,150,214),(178,226,236)); FM.sea(930,1.); clouds(1.,0,5,4,60,420); sunshine(620,1010,1.42,-7,1.,1,(1,.2),0,1,wheels=True,name=False,smile=-.6,doug=dict(grin=1,look=(1,0),lid=.3)); 
    with at(1590,300,1,7): fi(rr(-16,0,32,800),LED); fi(pg((-330,-130),(230,-130),(340,0),(230,130),(-330,130)),INK,.35); fi(pg((-340,-140),(220,-140),(330,-10),(220,120),(-340,120)),MUS); tx('IRELAND',-40,42,120,INK,'bowl'); fi(pg((340,180),(-220,180),(-330,300),(-220,420),(340,420)),CR); tx('CALIFORNIA',40,338,84,BRICK,'bowl')
    word('OOPS',560,300,330,(255,222,60),-6,900)
def B():
    burst(560,620,(238,92,58),(250,128,86),20,.1); guy('doug',560,2030,2.35,look=(.75,-.05),hx=.3,lid=.34,brow=.9,grin=1,talk=.25,tilt=-3,L=(-120,-330),R_=(120,-330),pup=13); guy('insp',1480,1830,1.75,look=(-.9,0),hx=-.5,lid=.22,brow=-1,talk=.0); word('WRONG WAY?',980,250,250,(255,222,60),-3,1500)
def C():
    flat((120,200,206)); FM.usmap(-330,60,1.05); FM.eire(1690,330,1.25,(60,160,80)); q=FM.dash((1210,400),(1640,330),150,1.,BRICK,22,12); guy('doug',700,1900,2.1,look=(.8,-.2),hx=.4,lid=.1,brow=1,grin=1,L=(-280,-640),R_=(280,-640),bl=60,br=-60,pup=12); word('CALIFORNIA?',1180,1000,230,(255,222,60),-4,1300)
def D():
    grad((96,186,214),(206,236,226),0,760); clouds(1.,0,5,11,40,300); ground(640,(104,168,84),30,.6); ground(780,(84,150,70),20,2.); FM.sheep(980,1010,1.9,1.,(1,-.6)); guy('doug',520,1680,1.85,look=(.85,-.1),hx=.5,lid=.25,grin=1,brow=.9,talk=.2,L=(-130,-330),R_=(190,-560),pup=12); guy('off',1480,1760,1.72,look=(-.85,-.05),hx=-.5,lid=.35,brow=-.6,L=(-150,-330),R_=(150,-330)); word('WHERE AM I?',960,220,250,(255,222,60),-3,1500)
if __name__=='__main__': [go(f,f't{f.__name__}.jpg') for f in(A,B,C,D)]
