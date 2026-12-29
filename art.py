"""art.py : ink + watercolour drawing kit. Every helper draws on the current canvas G.c"""
import skia,numpy as np,cv2,math,functools,os
R=skia.Rect.MakeXYWH; IN=(44,26,34)
class G: c=None; W=1920; H=1080; sun=-1
def P(q,a=255): return skia.Paint(AntiAlias=True,Color=skia.Color(int(q[0]),int(q[1]),int(q[2]),int(max(0,min(255,a)))))
def LN(w,q=IN,a=255): p=P(q,a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p
def lerp(a,b,u): return a+(b-a)*u
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def eio(x): x=cl(x); return x*x*(3-2*x)
def eo(x): x=cl(x); return 1-(1-x)**3
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def spring(x,f=2.2,d=5.): return 0. if x<=0 else 1-math.exp(-d*x)*math.cos(2*math.pi*f*x)
def mix(a,b,u): return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def dk(q,k=.72): return (q[0]*k,q[1]*k,min(255,q[2]*k+8))
def poly(*q,close=True): p=skia.Path(); p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; close and p.close(); return p
def sm(pts,close=True):
    n=len(pts); p=skia.Path(); p.moveTo(*pts[0])
    for i in range(n if close else n-1):
        a,b,d,e=pts[(i-1)%n],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        if not close and i==0: a=b
        if not close and i==n-2: e=d
        p.cubicTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])
    close and p.close(); return p
def ell(x,y,a,b): return skia.Path().addOval(R(x-a,y-b,2*a,2*b))
def rr(x,y,w,h,r): return skia.Path().addRRect(skia.RRect.MakeRectXY(R(x,y,w,h),r,r))
def ink(p,w,col=IN):
    """thick-thin pen line"""
    c=G.c; c.drawPath(p,LN(w*.72,col)); c.save(); c.translate(w*.20,w*.26); c.drawPath(p,LN(w*.72,col)); c.restore()
def shp(p,col,w=8,sh=.16,hi=False,line=IN):
    """fill + shade crescent on the side away from the light + ink. sh = shade depth as share of size"""
    c=G.c; c.drawPath(p,P(col))
    if sh:
        b=p.getBounds(); m=min(b.width(),b.height(),420); q=skia.Path(p); q.offset(G.sun*m*sh,-m*sh*.8); c.save(); c.clipPath(p,True); d=skia.Op(p,q,skia.PathOp.kDifference_PathOp)
        if d is not None: c.drawPath(d,P(dk(col,.70)))
        if hi: q2=skia.Path(p); q2.offset(-G.sun*m*.10,m*.09); d=skia.Op(p,q2,skia.PathOp.kDifference_PathOp); d is not None and c.drawPath(d,P(mix(col,(255,255,240),.45)))
        c.restore()
    if w: ink(p,w,line)
def line(pts,w,col=IN,close=False,a=255): G.c.drawPath(sm(pts,close) if len(pts)>2 else poly(*pts,close=False),LN(w,col,a))
def tube(pts,w,col,lw=8,sh=True):
    p=sm(pts,False) if len(pts)>2 else poly(*pts,close=False); c=G.c; c.drawPath(p,LN(w+lw*1.7)); c.save(); c.translate(lw*.2,lw*.3); c.drawPath(p,LN(w+lw*1.5)); c.restore(); c.drawPath(p,LN(w,dk(col,.72) if sh else col)); 
    if sh: c.save(); c.translate(G.sun*w*.13,-w*.10); c.drawPath(p,LN(w*.74,col)); c.restore()
class at:
    def __init__(s,x=0,y=0,k=1.,r=0,kx=None): s.a=(x,y,k,r,kx)
    def __enter__(s): x,y,k,r,kx=s.a; c=G.c; c.save(); c.translate(x,y); r and c.rotate(r); c.scale(k if kx is None else kx,k)
    def __exit__(s,*a): G.c.restore()
def glow(x,y,r,col=(255,220,140),a=150): G.c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.Color(*map(int,col),int(a)),skia.Color(*map(int,col),0)])))
def grad(L,y0=0,y1=None,pos=None): G.c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,G.H if y1 is None else y1)],[skia.Color(*map(int,q)) for q in L],pos)))
FD='/home/claude/ink/fonts/'
@functools.lru_cache(None)
def F(n,z): return skia.Font(skia.Typeface.MakeFromFile(FD+n+'.ttf'),z)
def text(s,x,y,z,col=IN,f='body',al='c',mw=None):
    q=F(f,z); m=q.measureText(s)
    if mw and m>mw: z=z*mw/m; q=F(f,round(z,1)); m=q.measureText(s)
    G.c.drawString(s,x-(m/2 if al=='c' else m if al=='r' else 0),y,q,P(col)); return m
def big(s,x,y,z,col=(255,255,255),e=None,r=0,k=1.,mw=None,f='head'):
    """headline: thick ink edge, slight drop"""
    if k<.03: return
    q=F(f,z); m=q.measureText(s)
    if mw and m>mw: z=round(z*mw/m,1); q=F(f,z); m=q.measureText(s)
    e=e or z*.13
    with at(x,y,k,r): c=G.c; c.drawString(s,-m/2+z*.03,z*.07,q,LN(e*2)); c.drawString(s,-m/2,0,q,LN(e*2)); c.drawString(s,-m/2,0,q,P(col))
# ---------------------------------------------------------------- paint
@functools.lru_cache(40)
def noise(H,W,cell,seed,oct=4):
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=1.
    for i in range(oct):
        n=r.random((int(H/cell)+3,int(W/cell)+3)).astype(np.float32); o+=a*cv2.resize(n,(W+int(2*cell),H+int(2*cell)),interpolation=cv2.INTER_CUBIC)[:H,:W]; a*=.55; cell=max(2,cell/2.1)
    return ((o-o.mean())/(o.std()+1e-6)).astype(np.float32)
@functools.lru_cache(12)
def wmap(H,W,amp,cell,seed): y,x=np.mgrid[0:H,0:W].astype(np.float32); return cv2.convertMaps(x+amp*noise(H,W,cell,seed,2),y+amp*noise(H,W,cell,seed+9,2),cv2.CV_16SC2)
def wash(im,seed=1,k=1.,sat=1.18):
    """watercolour: blotches, granulation, dark pigment edges. im uint8 rgb"""
    H,W=im.shape[:2]; f=im.astype(np.float32); g=cv2.GaussianBlur(f,(0,0),6); rim=np.clip((g-f).mean(2)/60,0,.45); t=1-f/255; t*=(1+k*(.10*noise(H,W,150,seed+40,5)+.045*noise(H,W,3.4,seed+50,2))+.55*rim)[...,None]; f=1-np.clip(t,0,1); l=f@np.float32([.3,.59,.11]); f=l[...,None]+(f-l[...,None])*sat; return np.clip(f*255,0,255).astype(np.uint8)
def surf(W,H): A=np.zeros((H,W,4),np.uint8); s=skia.Surface(A); return A,s,s.getCanvas()
def unpre(A): a=A[...,3:].astype(np.float32); return np.where(a>0,np.minimum(255,A[...,:3]*255./np.maximum(a,1)),0).astype(np.uint8)
