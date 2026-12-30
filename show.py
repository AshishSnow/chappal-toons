"""show.py : timing, camera, paint pass, captions, renderer. A story file fills SHOTS with @shot(cue)."""
import sys,json,difflib,subprocess,re
from world import *
FPS=24
class Show:
    def __init__(s,D,brand='CHAPPAL TOONS'):
        s.D=D; s.T=json.load(open(f'{D}/vo.json')); s.W=json.load(open(f'{D}/words.json')); s.L={k:(a,b,x) for k,a,b,x in s.T}; s.keys=[q[0] for q in s.T]; s.S=[]; s.fx=[]; s.brand=brand; s.words(); s.caps(); s.end=s.T[-1][2]+1.0; s.big=[]
        import soundfile as sf; a,sr=sf.read(f'{D}/vo.wav'); n=sr//50; e=np.sqrt(np.convolve(a**2,np.ones(n*2)/(n*2),'same')[::n]); s.env=np.clip(e/.13,0,1)
    def words(s):
        """time of every written word, by lining the script up with what was heard"""
        nz=lambda q:re.sub(r'[^a-z0-9]','',q.lower()); s.K={}
        for k,a,b,x in s.T:
            A=x.split(); H=[w for w in s.W if w[3]==k]; t=[None]*len(A)
            for i,j,n in difflib.SequenceMatcher(None,[nz(q) for q in A],[nz(q[0]) for q in H],False).get_matching_blocks():
                for q in range(n): t[i+q]=(H[j+q][1],H[j+q][2])
            L=np.cumsum([0]+[len(q)+1 for q in A]); N=len(A)
            kn=[(-1,a)]+[(i,t[i][0]) for i in range(N) if t[i]]+[(N,b)]
            for i in range(N):
                if t[i] is None: p=[q for q in kn if q[0]<i][-1]; n_=[q for q in kn if q[0]>i][0]; lo=L[max(p[0],0)]; hi=L[n_[0]]; t[i]=(p[1]+(n_[1]-p[1])*(L[i]-lo)/max(1,hi-lo),None)
            s.K[k]=[(A[i],t[i][0]) for i in range(N)]
    def at(s,k,word=None,off=0.):
        if word is None: return s.L[k][0]+off
        nz=lambda q:re.sub(r'[^a-z0-9]','',q.lower())
        for w,t in s.K[k]:
            if nz(w)==nz(word): return t+off
        for w,t in s.K[k]:
            if nz(w).startswith(nz(word)): return t+off
        raise KeyError((k,word))
    def caps(s):
        s.C=[]
        for k,a,b,x in s.T:
            cur=[]; 
            for i,(w,t) in enumerate(s.K[k]):
                cur.append((w,t)); n=sum(len(q[0])+1 for q in cur)
                if n>24 or (re.search(r'[.?!,]$',w) and n>9) or i==len(s.K[k])-1:
                    s.C.append([cur[0][1]-.04,None,' '.join(q[0] for q in cur)]); cur=[]
            if len(s.C)>1 and s.C[-2][1] is None and len(s.C[-1][2])<11 and len(s.C[-1][2])+len(s.C[-2][2])<32: q=s.C.pop(); s.C[-1][2]+=' '+q[2]
            for i,q in enumerate(s.C):
                if q[1] is None: q[1]=s.C[i+1][0] if i+1<len(s.C) and s.C[i+1][1] is None else b+.12
    def shot(s,k,word=None,off=0.,grade=None,cap=True):
        def d(f): s.S.append((s.at(k,word,off) if k else 0.,f,grade,cap)); return f
        return d
    def sfx(s,t,name,g=.5,pan=0.,**k): s.fx.append((t,name,g,pan,k))
    def ready(s): s.S.sort(key=lambda q:q[0]); s.S[0]=(0.,)+s.S[0][1:]
    def talk(s,T): i=int(T*50); return float(s.env[i]) if 0<=i<len(s.env) else 0.
    # ------------------------------------------------ picture
    def raw(s,T):
        i=max(j for j,q in enumerate(s.S) if q[0]<=T+1e-6); t0,f,gr,cap=s.S[i]; d=(s.S[i+1][0] if i+1<len(s.S) else s.end)-t0; W,H=G.W,G.H
        global NOW; s.T0=t0; s.now=T; A,S_,c=surf(W,H); c.clear(skia.Color(0,0,0)); B,S2,c2=surf(W,H); s.bgc=c; s.fgc=c2; G.c=c2; s._cam=(0,0,1.); s.over=[]; f(T-t0,d,T); S_.flushAndSubmit(); S2.flushAndSubmit()
        bg=A[...,:3].copy(); q=wmap(H,W,1.5,26,40+int(T*7)%3); fg=cv2.remap(B,*q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); al=fg[...,3]; rgb=unprem(fg); fgw=wash2(rgb,al)
        if gr: fgw=cv2.multiply(fgw,gmap(gr,W,H,True),scale=1/128)
        im=cv2.blendLinear(fgw,bg,*(lambda a:(a,1-a))(al.astype(np.float32)/255)); im=cv2.multiply(im,gmap(gr,W,H,False),scale=1/128); im=np.ascontiguousarray(np.dstack([im,np.full((H,W),255,np.uint8)])); o=skia.Surface(im); G.c=o.getCanvas(); [g() for g in s.over]; cap and s.caption(T); o.flushAndSubmit(); return im[...,:3]
    def frame(s,T): return s.raw(T)
    def bg(s,n,x=0,y=0,z=1.04,blur=0):
        """painted place. x,y pan in px, z zoom"""
        im=plate(n); W,H=G.W,G.H; c=s.bgc; w,h=W*z,H*z; mx,my=(w-W)/2,(h-H)/2; x=cl(x,-mx,mx); y=cl(y,-my,my); p=skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur,blur)) if blur else None; c.drawImageRect(im,R(0,0,im.width(),im.height()),R((W-w)/2-x,(H-h)/2-y,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()),p)
    def cam(s,z=1.,x=None,y=None): c=G.c; x=G.W/2 if x is None else x; y=G.H/2 if y is None else y; c.translate(G.W/2,G.H/2); c.scale(z,z); c.translate(-x,-y)
    def title(s,tx,t,a=0.,b=99,col=(255,255,255),y=None,z=None,r=-2,x=None,mw=None):
        """big word on top, springs in"""
        if a<=t<b: k=back((t-a)/.22)*(1 if t<b-.12 else max(0,(b-t)/.12)); s.over.append(lambda:big(tx,x or G.W/2,y or X(190,470),z or X(150,132),col,None,r,k,mw or X(1500,920)))
    def caption(s,T):
        for a,b,x in s.C:
            if a<=T<b:
                z=X(50,54); f=F('body',z); m=f.measureText(x); y=X(1006,1452); k=eo((T-a)/.12); c=G.c
                with at(G.W/2,y,.94+.06*k): c.drawString(x,-m/2+1,4,f,LN(15,(30,18,34))); c.drawString(x,-m/2,0,f,LN(13,(30,18,34))); c.drawString(x,-m/2,0,f,P((255,253,244)))
                break
def unprem(B):
    a=B[...,3]; k=np.where(a>0,255.*256/np.maximum(a,1),0).astype(np.float32); return cv2.convertScaleAbs(cv2.multiply(B[...,:3].astype(np.float32),cv2.merge([k]*3)),alpha=1/256.)
@functools.lru_cache(4)
def tex(W,H): t=1+.60*(.10*noise(H,W,170,51,5)+.055*noise(H,W,3.2,52,2)); return cv2.merge([np.clip(t*100,0,255).astype(np.uint8)]*3)
def wash2(rgb,al):
    """fast watercolour for moving things: blotch, grain, dark pigment edge, richer colour"""
    H,W=al.shape; v=cv2.bitwise_not(rgb); v=cv2.multiply(v,tex(W,H),scale=1.02/100); im=cv2.bitwise_not(v); hs=cv2.addWeighted(im,1.20,cv2.merge([cv2.cvtColor(im,cv2.COLOR_RGB2GRAY)]*3),-.20,0); return hs
@functools.lru_cache(40)
def gmap(gr,W,H,fig):
    """light. gr = None | 'night' | 'dusk' | 'sad' | 'lamp'"""
    w,h=W//8,H//8; y,x=np.mgrid[0:h,0:w].astype(np.float32); x=x/w-.5; y=y/h-.5
    if fig: b=dict(night=(.56,.66,1.0),dusk=(1.0,.80,.86),sad=(.62,.60,.74),lamp=(.80,.72,.84)).get(gr,(1,1,1)); m=np.ones((h,w,3),np.float32)*np.float32(b)
    else:
        v=1-.30*np.clip((x*x+y*y)*2.2-.35,0,1); m=v[...,None]*np.ones(3,np.float32); warm=np.exp(-((x+.25)**2+(y+.45)**2)*3.2)[...,None]
        if gr in(None,): m=m*(1+warm*np.float32([.10,.06,-.05]))
        if gr=='lamp': g=np.exp(-((x)**2+(y-.05)**2)*7)[...,None]; m=m*(np.float32([.72,.70,.92])+g*np.float32([.62,.44,.05]))
        if gr=='sad': m=m*np.float32([.86,.84,.95])
    return cv2.resize(np.clip(m*128,0,255),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.uint8)
def shadow(x,y,a,al=70): G.c.drawOval(R(x-a,y-a*.14,2*a,a*.28),P((40,20,50),al))
def render(show,out,mode,a,b):
    G.W,G.H=(1920,1080) if mode=='h' else (1080,1920); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{G.W}x{G.H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-g','48',out],stdin=subprocess.PIPE)
    for i in range(int(round(a*FPS)),int(round(b*FPS))): p.stdin.write(show.frame(i/FPS).tobytes())
    p.stdin.close(); p.wait()
def sheet(show,mode,out,times,cols=5,w=460):
    G.W,G.H=(1920,1080) if mode=='h' else (1080,1920); I=[]
    for t in times:
        try: im=show.frame(t)
        except Exception as e:
            import traceback; traceback.print_exc(); im=np.zeros((G.H,G.W,3),np.uint8)
        im=cv2.resize(im,(w,int(w*G.H/G.W)),interpolation=cv2.INTER_AREA).copy(); cv2.putText(im,f'{t:.1f}',(6,18),0,.5,(255,0,0),2); I.append(im)
    while len(I)%cols: I.append(I[0]*0)
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]),cv2.COLOR_RGB2BGR),[1,90])
