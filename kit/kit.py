"""Channel kit: profile picture, banner, example thumbnails. python3 kit.py"""
import sys; sys.path[:0]=['/home/claude/ink/bray']
from props import *
OUT='/home/claude/ink/kit_out/'; os.makedirs(OUT,exist_ok=True)
S_RED=(232,62,56)
def chap(x,y,k,r=0,t=1.3,look=(0,0),mth='aa',flip=False):
    """the mascot: a flip-flop who cannot believe this story. y = middle, about 420 wide, 900 tall"""
    with at(x,y,k,r,-k if flip else k):
        sole=sm([(-150,-400),(0,-452),(150,-400),(206,-250),(186,-60),(150,90),(168,260),(140,400),(0,452),(-140,400),(-168,260),(-150,90),(-186,-60),(-206,-250)])
        with at(20,30): G.c.drawPath(sole,P((150,30,40))); ink(sole,16)
        shp(sole,S_RED,16,.10,True)
        tube([(0,-330),(-60,-286),(-150,-190),(-196,-90)],54,(60,170,170),14); tube([(0,-330),(60,-286),(150,-190),(196,-90)],54,(60,170,170),14); shp(ell(0,-336,36,36),YEL,12,.1)
        for e in(-1,1):
            p=ell(e*82,-76,80,94); G.c.drawPath(p,P((255,254,248))); G.c.drawCircle(e*82+look[0]*30,-70+look[1]*30,34,P((40,26,34))); G.c.drawCircle(e*82+look[0]*30-12,-84+look[1]*30,11,P(WH)); ink(p,15)
        m=ell(0,150,78,100); G.c.drawPath(m,P((128,34,46))); G.c.save(); G.c.clipPath(m,True); G.c.drawOval(R(-60,180,120,110),P((240,112,112))); G.c.drawRect(R(-90,40,180,42),P((255,252,244))); G.c.restore(); ink(m,15)
def paint(W,H,f,out,post=None):
    G.W,G.H=W,H; A,s,c=surf(W,H); G.c=c; f(); B=wash(A[...,:3].copy(),3,.8); B=np.ascontiguousarray(np.dstack([B,np.full((H,W),255,np.uint8)])); o=skia.Surface(B); G.c=o.getCanvas(); post and post(); cv2.imwrite(out,cv2.cvtColor(B[...,:3],cv2.COLOR_RGB2BGR),[1,94])
def rays(a,b,cx,cy): G.c.clear(skia.Color(*a)); [G.c.drawPath(poly((cx,cy),(cx+4000*math.cos(q),cy+4000*math.sin(q)),(cx+4000*math.cos(q+.142),cy+4000*math.sin(q+.142))),P(b)) for q in np.arange(0,6.28,.2856)]
def prof(): rays((255,206,60),(255,222,104),540,540); chap(545,620,1.34,6)
def ban():
    rays((255,206,60),(255,222,104),1280,720); y=905
    for f in (lambda:eleph(330,y+10,.62,1.3),lambda:chap(640,722,.38,-7),lambda:dog(1880,y+6,.66,1.3,flip=True,mth='grin',stampd=True),lambda:bike(60,y+10,.8,.4),lambda:pbox(2170,y+10,.72),lambda:turnip(2400,y-96,.52,6)): f()
def bant(): big('CHAPPAL TOONS',1260,715,150,WH,None,-2,1.,900); big('TRUE STORIES. NO, REALLY.',1265,830,66,YEL,None,-2,1.,900)
def t_a():  # one face, one thing, one question
    rays((60,160,226),(96,190,240),1180,560); man('dad',540,1690,1.46,1.3,yaw=.25,look=(.7,.2),mth='gasp',brow=.5,eyes=1.5,up=.9,legs=False,blink=False); form(1330,640,1.35,4,2,0)
def t_b(): rays((232,72,62),(244,104,84),960,560); man('reg',960,1670,1.56,1.3,yaw=0,look=(0,0),mth='grin',eyes=1.25,up=.6,legs=False,blink=False)
def t_c(): rays((150,110,210),(176,140,228),960,560); skull(980,640,2.5,-3,True,False,1)
if __name__=='__main__':
    paint(1080,1080,prof,OUT+'profile.png'); paint(2560,1440,ban,OUT+'banner.jpg',bant)
    paint(1920,1080,t_a,OUT+'t_a.jpg',lambda:big('SIGN HERE?',610,210,190,YEL,None,-3,1.,1000)); paint(1920,1080,t_b,OUT+'t_b.jpg',lambda:(pstamp(975,215,2.1,8),big('1 STAMP',370,300,180,YEL,None,-3,1.,620))); paint(1920,1080,t_c,OUT+'t_c.jpg',lambda:big('NO BOX',420,230,200,YEL,None,-3,1.,760))
    im=[cv2.imread(OUT+f) for f in('profile.png','banner.jpg','t_a.jpg','t_b.jpg','t_c.jpg')]; h=400; row=lambda L:np.hstack([cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_AREA) for i in L]); a,b=row(im[:2]),row(im[2:]); w=max(a.shape[1],b.shape[1]); pad=lambda q:np.hstack([q,np.zeros((h,w-q.shape[1],3),np.uint8)]); tiny=np.zeros((100,w,3),np.uint8); tiny[4:92,4:92]=cv2.resize(im[0],(88,88),interpolation=cv2.INTER_AREA); tiny[30:62,110:142]=cv2.resize(im[0],(32,32),interpolation=cv2.INTER_AREA)
    for i,q in enumerate(im[2:]): tiny[4:95,200+i*180:200+i*180+162]=cv2.resize(q,(162,91),interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/kit.jpg',np.vstack([pad(a),pad(b),tiny]))
