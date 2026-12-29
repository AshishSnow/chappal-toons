"""geo.py : satellite-look map of any region, crisp coastlines, countries that can light up. Mercator."""
from art import *
import json
GD='/home/claude/ink/geo/'
@functools.lru_cache(2)
def topo(n='countries-10m'):
    J=json.load(open(GD+f'wa/{n}.json')); (sx,sy),(tx,ty)=J['transform']['scale'],J['transform']['translate']; A=[np.cumsum(np.array(a),0)*[sx,sy]+[tx,ty] for a in J['arcs']]
    ring=lambda r:np.vstack([(A[i] if i>=0 else A[~i][::-1])[(0 if k==0 else 1):] for k,i in enumerate(r)])
    return {g['properties']['name']:[ring(p[0]) for p in ([g['arcs']] if g['type']=='Polygon' else g['arcs'])] for g in J['objects']['countries']['geometries'] if g.get('arcs')}
MY=lambda la:np.degrees(np.log(np.tan(np.pi/4+np.radians(la)/2)))
class Map:
    def __init__(s,lon,lat,span,W,H): s.k=W/span; s.W,s.H=W,H; s.x0=lon-span/2; s.y1=MY(lat)+H/s.k/2
    def xy(s,lon,lat): return (lon-s.x0)*s.k,(s.y1-MY(lat))*s.k
    def path(s,name):
        p=skia.Path()
        for r in topo()[name]:
            if np.ptp(r[:,0])>300: continue
            x,y=s.xy(r[:,0],r[:,1])
            if x.max()<-50 or x.min()>s.W+50 or y.max()<-50 or y.min()>s.H+50: continue
            q=np.c_[x,y]; k=np.r_[True,np.hypot(*np.diff(q,axis=0).T)>.4]; q=q[k]
            if len(q)>2: p.addPoly([skia.Point(float(a),float(b)) for a,b in q],True)
        return p
    def image(s):
        yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32); lon=s.x0+xx/s.k; m=s.y1-yy/s.k; lat=np.degrees(2*np.arctan(np.exp(np.radians(m)))-np.pi/2)
        B=cv2.cvtColor(cv2.imread(GD+'tg/example/img/earth-blue-marble.jpg'),cv2.COLOR_BGR2RGB); T=cv2.imread(GD+'tg/example/img/earth-topology.png',0); h,w=B.shape[:2]; T=cv2.resize(T,(w,h),interpolation=cv2.INTER_CUBIC); u=((lon+180)%360)/360*w; v=(90-lat)/180*h; u=u.astype(np.float32); v=v.astype(np.float32)
        P_=skia.Path(); [P_.addPath(s.path(n)) for n in topo()]; A,su,c=surf(s.W,s.H); c.drawPath(P_,P((255,255,255))); land=A[...,3].astype(np.float32)/255
        f=B.astype(np.float32); isl=(f[...,2]>f[...,0]*1.25)&(f[...,2]>f[...,1]*1.05); lm=(~isl).astype(np.float32); fl=cv2.GaussianBlur(f*lm[...,None],(0,0),3)/np.maximum(cv2.GaussianBlur(lm,(0,0),3),1e-2)[...,None]; f_l=np.where(lm[...,None]>.5,f,fl); im_l=cv2.remap(f_l,u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
        e=cv2.GaussianBlur(cv2.remap(T.astype(np.float32),u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP),(0,0),1.2)+5*noise(s.H,s.W,26,3,5); rel=np.clip(1+(cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5)+cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5))*.0021,.72,1.30)[...,None]
        nl=np.array([110,120,72],np.float32); im_l=np.maximum(cv2.GaussianBlur(im_l,(0,0),2.2),nl*.52)*1.45*rel*(1+.05*noise(s.H,s.W,5,9,3))[...,None]; im_l=im_l*np.float32([1.04,1.02,.88])+np.float32([10,12,0])
        near=cv2.GaussianBlur(land,(0,0),s.W/70)+.7*cv2.GaussianBlur(land,(0,0),s.W/22); d=np.clip(near*1.5+.10*noise(s.H,s.W,260,5,5),0,1)[...,None]; sea=np.float32([10,58,104])*(1-d)+np.float32([44,140,160])*d; sea=sea*(1+.05*noise(s.H,s.W,60,8,5)+.02*noise(s.H,s.W,4,18,2))[...,None]
        l=land[...,None]; edge=cv2.GaussianBlur(land,(0,0),2.2)[...,None]*(1-l); im=im_l*l+(sea+edge*np.float32([90,110,100]))*(1-l); return np.clip(im,0,255).astype(np.uint8)
def label(tx,x,y,z,col=(255,255,255),k=1.):
    """map label with a soft shadow"""
    if k<.03: return
    q=F('serif',z); m=q.measureText(tx)
    with at(x,y,k): p=P((0,0,0),190); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,z*.08)); G.c.drawString(tx,-m/2+z*.05,z*.09,q,p); G.c.drawString(tx,-m/2,0,q,LN(z*.10,(20,24,40),150)); G.c.drawString(tx,-m/2,0,q,P(col))
def light(path,col=(226,64,40),k=1.,w=4): G.c.drawPath(path,P(col,150*k)); G.c.drawPath(path,LN(w,(255,236,220),255*k))
if __name__=='__main__':
    for W,H,s in((1920,1080,62),(1080,1920,36)): 
        G.W,G.H=W,H; M=Map(115,-16,s,W,H); im=np.dstack([M.image(),np.full((H,W),255,np.uint8)]).copy(); q=skia.Surface(im); G.c=q.getCanvas(); light(M.path('Netherlands')); light(M.path('Indonesia'),(226,64,40),.8); x,y=M.xy(133,-25); label('Australia',x,y,90); cv2.imwrite(f'/tmp/map{W}.jpg',cv2.cvtColor(im[...,:3],cv2.COLOR_RGB2BGR))
