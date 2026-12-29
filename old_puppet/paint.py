"""flat passes -> ink + watercolour on cream paper"""
import OpenEXR,numpy as np,cv2,json,sys
def load(p,W,H):
    f=OpenEXR.File(p); C={k.replace('ViewLayer.',''):np.asarray(v.pixels,np.float32) for pt in f.parts for k,v in pt.channels.items()}
    d=dict(col=C['Diffuse Color'],dir=C['Diffuse Direct'],nor=np.dstack([C['Normal.'+k] for k in 'XYZ']),ao=C['Ambient Occlusion'][...,0],z=C['Depth.Z'],idx=C['Object Index.X'],a=C['Combined'][...,3]); d['z']=np.where(d['z']>5000,5000,d['z']); d['lit']=d['dir'].mean(2)
    return {k:cv2.resize(np.ascontiguousarray(np.nan_to_num(v)),(W,H),interpolation=cv2.INTER_NEAREST if k in('idx','z') else cv2.INTER_LINEAR) if v.shape[1]!=W else np.ascontiguousarray(np.nan_to_num(v)) for k,v in d.items()}
def noise(H,W,cell,seed,oct=4):
    r=np.random.default_rng(seed); o=np.zeros((H,W),np.float32); a=1;t=0
    for i in range(oct):
        n=r.random((int(H/cell)+3,int(W/cell)+3)).astype(np.float32); o+=a*cv2.resize(n,(W+int(2*cell),H+int(2*cell)),interpolation=cv2.INTER_CUBIC)[:H,:W]; t+=a; a*=.55; cell=max(2,cell/2.1)
    o/=t; return (o-o.mean())/(o.std()+1e-6)
def paper(H,W,seed=1):
    f=noise(H,W,5,seed,3); g=noise(H,W,170,seed+1,3); return np.clip(1+.013*f+.014*g,.9,1.06)[...,None]*np.float32([251,243,226])
def warp(a,amp,cell,seed,inter=cv2.INTER_LINEAR):
    H,W=a.shape[:2]; y,x=np.mgrid[0:H,0:W].astype(np.float32); return cv2.remap(a,x+amp*noise(H,W,cell,seed,2),y+amp*noise(H,W,cell,seed+9,2),inter,borderMode=cv2.BORDER_REPLICATE)
CL=((.15,.26,.30),(.56,.15,.25),(.88,.34,.30),(.40,.56,.22),(.70,.66,.24),(.05,.66,.20))
SKY=dict(day=((96,172,228),(158,214,236),(255,230,186),(255,250,238),(190,190,222)),dusk=((92,116,190),(236,150,140),(255,206,120),(255,226,196),(196,140,176)),rain=((120,136,164),(158,172,190),(200,206,208),(196,202,212),(130,138,166)),morn=((120,190,228),(200,222,220),(255,220,150),(255,246,224),(214,190,206)))
def sky(H,W,hz,seed=3,clouds=CL,mode='day'):
    """painted sky, big soft clouds. hz = horizon row"""
    y,x=np.mgrid[0:H,0:W].astype(np.float32); u=np.clip(y/hz,0,1)[...,None]; top,mid,low=[np.float32(c) for c in SKY[mode][:3]]; s=np.where(u<.62,top+(mid-top)*(u/.62),mid+(low-mid)*((u-.62)/.38)); s*=(1+.022*noise(H,W,190,seed,3))[...,None]
    r=np.random.default_rng(seed+4)
    for cx,cy,w in clouds:
        lay=np.zeros((H,W),np.float32); n=26
        puffs=[]
        for i in range(n):
            q=-1+2*(i+r.uniform(-.4,.4))/(n-1); R=w*W*.135*(1-.80*min(1,abs(q))**1.7)*r.uniform(.72,1.2); puffs.append(((cx+q*w*.52)*W,cy*hz-R*r.uniform(.45,.95)*(1.15-abs(q)),R))
        for a,b_,R in puffs: cv2.circle(lay,(int(a),int(b_)),int(R),1,-1,cv2.LINE_AA)
        by=cy*hz+w*W*.03; lay*=np.clip((by+18-y)/30,0,1); lay=warp(lay,5,46,seed+int(cx*100)); lay=cv2.GaussianBlur(lay,(0,0),2.0); lo=cv2.GaussianBlur(np.roll(np.roll(lay,int(w*W*.045),1),int(w*W*.05),0),(0,0),9); shd=lay*np.clip(1-lo*1.05,0,1); s=s*(1-lay[...,None]*.96)+lay[...,None]*.96*np.float32(SKY[mode][3]); bodyshade=lay*np.clip((y-(by-w*W*.13))/(w*W*.14),0,1); s=s*(1-.55*bodyshade[...,None])+.55*bodyshade[...,None]*np.float32(SKY[mode][4])
    return np.clip(s,0,255)
def kuwa(img,r=5):
    """anisotropic-ish kuwahara: flattens detail to brush areas"""
    img=img.astype(np.float32); k=r+1; g=img.mean(2); best=None
    mu=cv2.blur(img,(k,k)); m2=cv2.blur(g*g,(k,k))-cv2.blur(g,(k,k))**2; H,W=g.shape; out=np.zeros_like(img); bv=np.full((H,W),1e9,np.float32); h=k//2
    for dx,dy in((-h,-h),(h,-h),(-h,h),(h,h),(0,-h),(0,h),(-h,0),(h,0)):
        M=np.float32([[1,0,dx],[0,1,dy]]); a=cv2.warpAffine(mu,M,(W,H),borderMode=cv2.BORDER_REPLICATE); v=cv2.warpAffine(m2,M,(W,H),borderMode=cv2.BORDER_REPLICATE); t=v<bv; out[t]=a[t]; bv[t]=v[t]
    return out
def edges(d):
    z,n,c,ix=d['z'],d['nor'],d['col'],d['idx']; lz=np.log(np.clip(z,.1,3000)); 
    lap=np.abs(cv2.Laplacian(cv2.GaussianBlur(lz,(0,0),.7),cv2.CV_32F,ksize=3)); ez=np.clip((lap-.05)/.10,0,1)
    gx=np.sqrt(((cv2.Sobel(n,cv2.CV_32F,1,0)**2)+(cv2.Sobel(n,cv2.CV_32F,0,1)**2)).sum(2)); en=np.clip((gx-1.5)/2.0,0,1)
    cg=np.clip(c,0,1)**.45; gc=np.sqrt(((cv2.Sobel(cg,cv2.CV_32F,1,0)**2)+(cv2.Sobel(cg,cv2.CV_32F,0,1)**2)).sum(2)); ec=np.clip((gc-.35)/.7,0,1)
    k=np.ones((3,3)); i1,i0=cv2.dilate(ix,k),cv2.erode(ix,k); ei=(i1!=i0).astype(np.float32)
    far=np.clip((z-70)/220,0,1); E=np.maximum.reduce([ez,en*.8*(1-far),ec*.75,ei*(.95-.35*far)]); gr=cv2.erode((ix==1).astype(np.float32),np.ones((5,5))); return E*(1-gr)+ec*.22*gr
def cast(img,d,people,vis):
    H,W=vis.shape; Z=d['z']
    for q in sorted(people,key=lambda q:-q['z']):
        f,ox,oy=q['img']; x0,y0=int(round(q['x']-ox)),int(round(q['y']-oy)); h=f.shape[0]
        if q.get('sh',1):
            m=np.zeros((H,W),np.float32); w=h*.62; M=cv2.getAffineTransform(np.float32([[ox,oy],[ox,oy-h*.8],[ox+30,oy]]),np.float32([[q['x'],q['y']],[q['x']+w,q['y']-h*.13],[q['x']+30,q['y']+3]])); m=cv2.warpAffine(f[...,3]/255,M,(W,H)); m=cv2.GaussianBlur(m,(0,0),1.4)*(np.abs(Z-q['z'])<q['z']*.25); m=m[...,None]*.80; img=img*(1-m)+m*(img*np.float32([.70,.68,.88])+np.float32([8,8,26]))
        a0,b0=max(0,y0),max(0,x0); a1,b1=min(H,y0+f.shape[0]),min(W,x0+f.shape[1])
        if a1<=a0 or b1<=b0: continue
        g=f[a0-y0:a1-y0,b0-x0:b1-x0]; al=g[...,3]/255*(Z[a0:a1,b0:b1]>q['z']-q.get('eps',.25)); img[a0:a1,b0:b1]=img[a0:a1,b0:b1]*(1-al[...,None])+g[...,:3]*al[...,None]; vis[a0:a1,b0:b1]=np.maximum(vis[a0:a1,b0:b1],al)
    return img
def pigment(img,seed,colour=1.0,rimk=.55):
    H,W=img.shape[:2]; blot=noise(H,W,120,seed+40,5); gr=noise(H,W,3.2,seed+50,2); t=1-np.clip(img,0,255)/255; g=cv2.GaussianBlur(img,(0,0),7); rim=np.clip((g.mean(2)-img.mean(2))/70,0,.5)[...,None]; t=t*(1+.085*blot+.05*gr)[...,None]*(1+rimk*rim)*colour; return np.clip(255*(.02+.98*np.clip(1-t,0,1)),0,255)
def layers(d,seed=1,fog=(60,420,.62),fogc=(206,220,232),tint=None,bright=1.0,ink=1.0,nseed=3,wob=1.0,shadow=.40):
    """foreground wash (0-255 on white), alpha, ink masks"""
    H,W=d['z'].shape; al=np.clip(d['a'],0,1); base=np.clip(d['col'],0,1)**(1/2.2)*255; lit=np.clip(cv2.medianBlur(np.clip(d['lit'],0,3).astype(np.float32),5),0,1.2)
    lit=warp(lit,2.0,34,seed+20); sh=np.clip((shadow-cv2.GaussianBlur(lit,(0,0),1.1))/.10,0,1); half=np.clip((shadow+.34-cv2.GaussianBlur(lit,(0,0),3))/.12,0,1)*(1-sh); b=base*bright
    warm=np.clip(b*np.float32([1.05,1.02,.95])+np.float32([5,3,-2]),0,255); lav=b*np.float32([.68,.68,.87])+np.float32([20,18,46]); mid=b*np.float32([.90,.89,.95])+np.float32([4,3,10]); c=warm*(1-sh[...,None])*(1-half[...,None])+mid*half[...,None]+lav*sh[...,None]
    ao=np.clip((.62-cv2.GaussianBlur(d['ao'],(0,0),2))/.5,0,1)[...,None]; c=c*(1-.24*ao)+.24*ao*np.float32([92,80,134]); f=(1-np.exp(-np.clip(d['z']-fog[0],0,1e5)/fog[1]))[...,None]*fog[2]; c=c*(1-f)+f*np.float32(fogc)
    if tint is not None: c=c*np.float32(tint)
    fill=c.copy(); m=(al>.5).astype(np.uint8); 
    if m.min()==0: k=np.ones((9,9)); dl=np.dstack([cv2.dilate(c[...,q]*m,k) for q in range(3)]); fill=np.where(m[...,None]>0,c,dl)
    img=pigment(warp(kuwa(fill,6),1.6,40,seed+30),seed); al=warp(al,1.6,40,seed+30)
    e0=edges(d); gr=noise(H,W,3.2,seed+50,2); inks=[]
    for q in range(nseed):
        e=warp(e0,1.5*wob,26,seed+60+q*31); wt=np.clip(.62+.30*noise(H,W,60,seed+70+q,3),.18,1.15); zz=np.minimum(d['z'],cv2.erode(d['z'],np.ones((3,3)))); near=np.clip(1.35-zz/75,.45,1.15); fat=cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))),(0,0),.75); thin=cv2.GaussianBlur(e,(0,0),.7); L=np.clip(np.where(wt>.72,fat,thin)*wt*near*1.45*ink,0,1)*np.clip(1.0+.10*gr,.7,1.1); inks.append(np.clip(L*230,0,255).astype(np.uint8))
    return img.astype(np.uint8),np.clip(al*255,0,255).astype(np.uint8),inks
