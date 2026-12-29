"""stage: 2160x2040 painted sets, extra puppets, scene runner. One staging -> 16:9 and 9:16.
Stage coords: centre x=540. 9:16 sees x 0..1080, y 0..1920. 16:9 sees x -420..1500, y 540..1620. Keep faces/signs inside x 60..1020, y 640..1500."""
import json,re,sys,os,subprocess,difflib; import paint; from toon import *
import toon
BW,BH=2160,2040; OX,OY=-540,-60   # set pixel (0,0) sits at stage (OX,OY)
def canvas(): A=np.zeros((BH,BW,4),np.uint8); A[...,3]=255; s=skia.Surface(A); c=s.getCanvas(); c.translate(-OX,-OY); return A,s,c
MODES=dict(day=((70,152,224),(146,208,240),(236,240,226),(255,251,240),(188,194,226)),hot=((60,150,226),(150,210,232),(255,226,160),(255,250,236),(226,196,200)),dusk=((66,60,150),(206,110,140),(255,186,110),(250,190,190),(150,100,170)),rain=((104,124,164),(150,172,196),(200,208,212),(214,222,232),(134,144,176)),morn=((90,160,220),(255,200,170),(255,232,170),(255,240,224),(226,170,170)),night=((24,30,84),(56,62,130),(110,96,150),(90,96,150),(50,54,110)))
def start(mode='day',hz=.62,cl=((.12,.34,.13),(.42,.28,.15),(.68,.42,.11),(.90,.30,.14),(.28,.56,.09)),seed=5):
    paint.SKY.update(MODES); A,s,c=canvas(); im=np.clip(paint.sky(BH,BW,BH*hz,seed,cl,mode),0,255).astype(np.uint8); A[...,:3]=im; return A,s,c
def flat(colr): A,s,c=canvas(); c.drawPaint(P(colr)); return A,s,c
def tex(im,k=.13,seed=7): n=.055*paint.noise(BH,BW,150,seed,4)+.05*paint.noise(BH,BW,11,seed+2,3)+.03*paint.noise(BH,BW,3,seed+3,1); return np.clip(im.astype(np.float32)*(1+(n-n.mean())*2*k)[...,None],0,255).astype(np.uint8)
def ridge(c,y,amp,colr,seed=1,n=9,lw=8): r=np.random.default_rng(seed); xs=np.linspace(-580,1660,n); shp(c,[(-600,2000)]+[(x,y+r.uniform(-amp,amp)) for x in xs]+[(1680,2000)],colr,lw,0,seed,3,60)
def ground(c,y,colr,seed=3,n=120,lw=8):
    shp(c,[(-600,y),(-100,y-8),(400,y+6),(900,y-6),(1680,y),(1680,2000),(-600,2000)],colr,lw,0,seed,3,60); r=np.random.default_rng(seed)
    for i in range(n): x=r.uniform(-560,1600); yy=y+30+(1950-y)*r.uniform(0,1)**1.2; l=r.uniform(20,70); line(c,[(x,yy),(x+l,yy+r.uniform(-3,3))],4,dk(colr,.82),i,1,170)
def gum(c,x,y,s,colr=(120,156,86)):
    c.save(); c.translate(x,y); c.scale(s,s); limb(c,[(0,0),(10,-150),(-8,-300)],30,(214,190,164),7); limb(c,[(4,-190),(60,-270),(110,-320)],16,(214,190,164),6); [shp(c,ell(a,b,w,h,12),colr,8,.1,i,5,30) for i,(a,b,w,h) in enumerate(((-60,-350,96,56),(120,-350,80,48),(20,-410,110,60)))]; c.restore()
def shed(c,x,y,s,wall=(212,150,96),roof=(178,84,66)):
    c.save(); c.translate(x,y); c.scale(s,s); rect(c,-150,-170,300,170,wall,8,.04); [line(c,[(-150+k*50,-168),(-150+k*50,-4)],4,dk(wall,.8),k) for k in range(1,6)]; shp(c,((-190,-160),(-130,-260),(130,-260),(190,-160)),roof,8,.05,2,2,60,False); rect(c,-34,-110,68,110,(96,62,50),7); rect(c,70,-120,50,46,(150,206,226),7); rect(c,-190,-64,380,12,dk(wall,.85),6) if 0 else None; c.restore()
def wheat(c,y0,y1,colr=(240,192,74),seed=2,n=420,x0=-580,x1=1660):
    r=np.random.default_rng(seed); shp(c,[(x0,y0),((x0+x1)/2,y0-6),(x1,y0),(x1,y1),(x0,y1)],colr,8,0,seed,2,60)
    for i,yy in enumerate(np.sort(r.uniform(y0+10,y1,n))): x=r.uniform(x0,x1); h=34+34*(yy-y0)/(y1-y0+1); q=r.uniform(-8,8); c.drawLine(x,yy,x+q,yy-h,P(dk(colr,.74),255,4)); c.drawOval(skia.Rect.MakeXYWH(x+q-6,yy-h-20,12,26),P(lt(colr,.30))); c.drawOval(skia.Rect.MakeXYWH(x+q-6,yy-h-20,12,26),P(dk(colr,.62),255,2.5))
SETS={}
def sset(f): SETS[f.__name__]=f; return f
@functools.lru_cache(maxsize=14)
def bg(n,blur=0):
    f=f'{BGDIR}/bg_{n}.png'
    if not os.path.exists(f): A,s=SETS[n](); s.flushAndSubmit(); cv2.imwrite(f,tex(A[...,:3])[...,::-1])
    im=cv2.imread(f)[...,::-1]
    if blur: im=cv2.resize(cv2.GaussianBlur(cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),blur/2),(BW,BH),interpolation=cv2.INTER_LINEAR)
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([im,np.full(im.shape[:2],255,np.uint8)])))
BGDIR='.'
def B(c,n,z=1,x=0,y=0,blur=0,fy=1080): c.save(); c.translate(540+x,fy+y); c.scale(z,z); c.translate(-540,-fy); c.drawImage(bg(n,blur),OX,OY,skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
@sset
def rays():
    A,s,c=flat((232,150,60)); [ (lambda p:(p.moveTo(540,1080),p.lineTo(540+2400*math.cos(a),1080+2400*math.sin(a)),p.lineTo(540+2400*math.cos(a+math.pi/18),1080+2400*math.sin(a+math.pi/18)),p.close(),c.drawPath(p,P((246,184,84)))))(skia.Path()) for a in [i*math.pi/9 for i in range(18)]]; return A,s
@sset
def blue():
    A,s,c=flat((44,120,196)); [ (lambda p:(p.moveTo(540,1080),p.lineTo(540+2400*math.cos(a),1080+2400*math.sin(a)),p.lineTo(540+2400*math.cos(a+math.pi/18),1080+2400*math.sin(a+math.pi/18)),p.close(),c.drawPath(p,P((66,146,218)))))(skia.Path()) for a in [i*math.pi/9 for i in range(18)]]; return A,s
@sset
def desk():
    A,s,c=flat((196,124,72)); r=np.random.default_rng(4); [line(c,[(x,-80),(x+6,1990)],7,(140,82,48),int(x+900),3) for x in range(-520,1700,230)]; [line(c,[(x,y),(x+4,y+r.uniform(60,160))],4,(168,102,60),i,2) for i,(x,y) in enumerate(zip(r.uniform(-540,1620,110),r.uniform(-60,1960,110)))]; return A,s
def shadow(c,x,y,rx,a=60): c.drawOval(skia.Rect.MakeXYWH(x-rx,y-rx*.13,2*rx,rx*.26),P((50,26,40),a))
FEA=(126,92,68)
def emu(c,x,y,s=1,t=0,d=1,run=0,mood='calm',gaze=(0,0),seed=1,neck=0,eat=0,talk=0,fea=FEA,jump=0):
    """d=+1 faces right. run = leg phase, eat 0..1 head down"""
    c.save(); c.translate(x,y-jump); c.scale(s*d,s); b=math.sin(t*3+seed*1.7)*4; w=8
    if run: b=abs(math.sin(run*2*math.pi))*-16
    for q,cl in((1,(96,76,70)),(-1,(120,96,86))):
        if run: ph=run*2*math.pi+(0 if q>0 else math.pi); fx=-10+74*math.cos(ph); fy=-10-max(0,math.sin(ph))*70
        else: fx,fy=-10+q*34,-10
        kx,ky=-24+(fx+10)*.35-26,-150+(fy+10)*.45; limb(c,[(-10+q*16,-250+b),(kx,ky),(fx,fy)],18,cl,w-1,False); [limb(c,[(fx,fy),(fx+a,fy+6)],8,cl,5,False) for a in(-20,22,38)]
    r=np.random.default_rng(seed); n=26; pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1.0 if i%2 else 1.13; k*=1.12 if math.cos(a)<-.5 and math.sin(a)>-.2 else 1; pts.append((-20+158*k*math.cos(a),-300+b+112*k*math.sin(a)))
    shp(c,pts,fea,w,.08,seed,1.2,200,False); [line(c,[(px,py),(px-26,py+30)],6,dk(fea,.68),i,1) for i,(px,py) in enumerate(zip(-20+r.uniform(-105,95,15),-300+b+r.uniform(-72,48,15)))]
    sw=8*math.sin(t*2.1+seed); hx,hy=112+sw+neck*40,-600+b*.6+neck*14; hx,hy=mix((hx,hy),(230,-70),eat); base=(78,-352+b); mid=((base[0]+hx)/2+(-34 if eat<.5 else 60),(base[1]+hy)/2)
    limb(c,[base,mid,(hx,hy+20)],44,(122,146,164),w); c.save(); c.translate(hx,hy); c.rotate(60*eat+4*math.sin(t*1.7+seed))
    [line(c,[(-34+i*13,-44),(-46+i*15,-78-6*(i%2))],7,(50,40,44),i,1) for i in range(6)]; shp(c,ell(0,-6,62,54,16),(104,124,142),w,.10,seed)
    op=max(talk,.5 if mood=='wow' else 0)*20; shp(c,((34,8),(112,18+op*.2),(40,34)),(66,58,64),6,0,seed,.6); 
    if op>3: shp(c,((36,30),(98,32+op),(34,44+op*.5)),(180,60,60),6,0,seed,.6)
    for q in(-1,1):
        ex=6+q*25; R=22 if mood!='wow' else 25
        if blinkf(t,seed) and mood!='wow': line(c,[(ex-R,-14),(ex,-8),(ex+R,-14)],8,amp=.3)
        else: c.drawCircle(ex,-14,R,P((255,253,246))); px,py=ex+gaze[0]*8*d,-14+gaze[1]*8; c.drawCircle(px,py,R*.55,P((226,120,30))); c.drawCircle(px,py,R*.33,P((16,12,14))); c.drawCircle(px-4,py-5,3.4,P((255,255,255))); c.drawCircle(ex,-14,R,P(INK,255,6.5))
        o={'angry':(-.8,-1.5) if q<0 else (-1.5,-.8),'smug':(-1.0,-1.25) if q<0 else (-1.6,-1.7)}.get(mood)
        if o: line(c,[(ex-R,-14+(o[0] if q<0 else o[0])*R),(ex+R,-14+o[1]*R)],9,amp=.3)
    c.restore(); c.restore()
def gun(c,x,y,s=1,d=1,fire=0,t=0,rot=0):
    """Lewis gun on a tripod"""
    c.save(); c.translate(x,y); c.scale(s*d,s); [limb(c,[(0,-110),(k,0)],10,(92,96,84),6,False) for k in(-70,16,74)]; c.translate(0,-120); c.rotate(rot+(1.5*math.sin(t*70) if fire else 0)); rect(c,-150,-14,90,34,(150,96,56),7,0); rect(c,-66,-24,120,46,(92,100,92),7,.05); rect(c,46,-22,190,34,(118,126,118),7,.05); rect(c,232,-12,46,14,(70,74,72),6,0); shp(c,ell(10,-40,62,20,16),(76,84,78),7,.05,2,.8); rect(c,-30,20,18,40,(70,74,72),6,0)
    if fire and math.sin(t*66)>-.2: k=1+.25*math.sin(t*91); [shp(c,[(280+(q*110*k if i%2==0 else q*48)*math.cos(a)+q*50,-6+(q*60 if i%2==0 else q*26)*math.sin(a)) for i,a in enumerate(np.arange(0,6.28,.628))],cl,6 if q==1 else 0,0,2,.8,200,False) for q,cl in((1,(255,170,40)),(.55,(255,240,150)))]
    c.restore()
def truck(c,x,y,s=1,t=0,d=1,bump=0):
    c.save(); c.translate(x,y); c.scale(s*d,s); j=bump*(10*math.sin(t*31)+7*math.sin(t*47)); c.save(); c.translate(0,j); c.rotate(bump*1.6*math.sin(t*23)); G=(110,136,86)
    rect(c,-330,-170,330,96,(156,112,70),8,.03); [line(c,[(-330+k*66,-168),(-330+k*66,-78)],5,(110,74,44),k) for k in range(1,5)]; rect(c,0,-300,150,226,G,8,.05); rect(c,26,-280,98,86,(170,220,236),8,0); shp(c,((150,-190),(300,-180),(318,-80),(150,-76)),G,8,.05,2,1.5,60,False); [line(c,[(298,-168+k*18),(312,-168+k*18)],5,k) if 0 else None for k in()]; shp(c,ell(306,-140,20,24,12),(255,236,160),7,0); rect(c,-346,-84,690,20,(70,64,66),7,0); c.restore()
    for wx in(-230,216): shp(c,ell(wx,-46,64,64,20),(52,48,54),8,0,3,1); shp(c,ell(wx,-46,34,34,14),(206,190,150),7,0,3,1); a=t*14*(1 if bump else .0); [c.drawLine(wx,-46,wx+30*math.cos(a+k*1.57),-46+30*math.sin(a+k*1.57),P(INK,255,5)) for k in range(4)]
    c.restore()
def fence(c,y,h=300,colr=(150,112,76),x0=-560,x1=1640,gap=None,step=190,wire=5,top=None):
    for x in range(x0,x1,step): (None if gap and gap[0]<x<gap[1] else rect(c,x-13,y-h,26,h+14,colr,7,.1,x+600))
    for k in range(wire):
        yy=y-h+22+k*(h-40)/max(1,wire-1)
        if gap: line(c,[(x0,yy),(gap[0],yy),(gap[0]+50,yy+34)],5,(92,88,96),k); line(c,[(gap[1]-46,yy+26),(gap[1],yy),(x1,yy)],5,(92,88,96),k+9)
        else: line(c,[(x0,yy),(x1,yy)],5,(92,88,96),k)
def rabbit(c,x,y,s,t,d=1,seed=1,hop=0):
    c.save(); c.translate(x,y-abs(math.sin(hop*math.pi))*50*s); c.scale(s*d,s); F_=(196,166,134); [shp(c,((a,-150),(a-14,-236),(a+4,-262),(a+20,-230),(a+20,-150)),F_,7,.1,seed,1) for a in(20,52)]; shp(c,ell(-20,-62,88,62,16),F_,7,.08,seed); shp(c,ell(46,-120,54,48,14),F_,7,.08,seed); c.drawCircle(-104,-70,20,P((255,250,240))); c.drawCircle(-104,-70,20,P(INK,255,6)); [ (c.drawCircle(a,-126,14,P((255,253,246))),c.drawCircle(a+3,-125,7,P((20,14,16))),c.drawCircle(a,-126,14,P(INK,255,5))) for a in(40,72)]; shp(c,ell(66,-102,9,7,8),(226,120,120),5,0); rect(c,58,-94,14,14,(255,253,246),4,0); shp(c,ell(-50,-10,40,14,10),F_,6,0); shp(c,ell(30,-10,30,13,10),F_,6,0); c.restore()
def paper(c,x,y,rot,w,h,col_=(250,238,208)): c.save(); c.translate(x,y); c.rotate(rot); rect(c,-w/2+14,-h/2+18,w,h,(70,36,30),0); rect(c,-w/2,-h/2,w,h,col_,9,.02,3); c.restore()
def txt(c,s,x,y,z,colr=INK,f='anton',center=False): F_=F(f,z); c.drawString(s,x-(F_.measureText(s)/2 if center else 0),y,F_,P(colr))
def stamp(c,s,x,y,t,t0,size=90,rot=-9,colr=(206,36,40)):
    if t<t0: return
    k=1+1.6*(1-ss(t,t0,t0+.10)); f=F('anton',size); w=f.measureText(s); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.drawRect(skia.Rect.MakeXYWH(-w/2-26,-size*.75,w+52,size*1.45),P(colr,235,11)); c.drawString(s,-w/2,size*.36,f,P(colr,235)); c.restore()
def shake(t,t0,k=16,d=.4): u=t-t0; return (k*math.exp(-u*9)*math.sin(u*70),k*math.exp(-u*9)*math.cos(u*61)) if 0<=u<d else (0,0)
def dust(c,x,y,t,n=6,s=1,colr=(232,200,150),a=200):
    for i in range(n): u=(t*1.3+i/n)%1; c.drawCircle(x-150*s*u+22*math.sin(i*3),y-60*s*u-10,(18+46*u)*s,P(colr,a*(1-u)))
def rain(c,t):
    r=np.random.default_rng(6)
    for i in range(170): x,y0,v,l=r.uniform(-480,1560),r.uniform(0,1920),r.uniform(1500,2100),r.uniform(40,80); y=(y0+v*t)%2050-60; c.drawLine(x,y,x-l*.18,y+l,P((226,238,250),130,4))
def bubble(c,s,x,y,t,t0,tail=(-60,190),size=80,rx=None,colr=(206,40,44),t1=9999):
    a=back(t,t0,t0+.25)*(1-ss(t,t1,t1+.1))
    if a<=.01: return
    f=F('anton',size); w=f.measureText(s); rx=rx or w/2+64; ry=size*1.05; c.save(); c.translate(x,y); c.scale(a,a); shp(c,((-40+tail[0]*.2,ry*.7),(34+tail[0]*.2,ry*.7),tail),(255,253,246),9,0,3,1,60,False); shp(c,ell(0,0,rx,ry,24),(255,253,246),9,.02,3); c.drawRect(skia.Rect.MakeXYWH(-38+tail[0]*.2,ry*.62,68,ry*.28),P((255,253,246))); c.drawString(s,-w/2,size*.37,f,P(colr)); c.restore()
# ---------- runner
class Film:
    def __init__(s,D,title,brand='CHAPPAL TOONS'):
        s.D=D; s.V=json.load(open(f'{D}/vo.json')); s.WD=json.load(open(f'{D}/words.json')); s.brand=brand; s.title=title; s.T={k:(a,b) for k,a,b,_ in s.V}; s.F={}; s.SFX=[]; s.tags=[]; s.PUNCH={}; ks=[v[0] for v in s.V]; s.CUT=[(k,max(0,s.T[k][0]-.10) if i else 0) for i,k in enumerate(ks)]; s.END=s.V[-1][2]+1.25; s.CAP=s._caps(); s.VG={}
    def scene(s,k,punch=None):
        def d(f): s.F[k]=f; s.PUNCH[k]=punch; return f
        return d
    def at(s,k,word,n=0,off=0):
        """time a word is spoken inside line k"""
        q=re.sub(r'[^a-z0-9]','',word.lower()); h=[w for w in s.AL if w[3]==k and re.sub(r'[^a-z0-9]','',w[0].lower()).startswith(q)]
        if not h: raise KeyError((k,word))
        return h[min(n,len(h)-1)][1]+off
    def _caps(s):
        n=lambda x:re.sub(r'[^a-z0-9]','',x.lower()); T=[]
        for k,a,b,x in s.V:
            w=x.split(); cs=np.cumsum([0]+[len(q)+2 for q in w]); T+=[[q,a+(b-a)*cs[j]/cs[-1],a+(b-a)*cs[j+1]/cs[-1],k] for j,q in enumerate(w)]
        for q in difflib.SequenceMatcher(None,[n(x[0]) for x in T],[n(x[0]) for x in s.WD],False).get_matching_blocks():
            for j in range(q.size):
                w=s.WD[q.b+j]; x=T[q.a+j]
                if abs(w[1]-x[1])<.8: x[1],x[2]=w[1],w[2]
        s.AL=T; G=[];cur=[]
        for j,x in enumerate(T):
            cur.append(x); nx=T[j+1] if j+1<len(T) else None
            if nx is None or nx[3]!=x[3] or len(cur)>=5 or x[0][-1] in '.?!' or (x[0][-1]==',' and len(cur)>=3) or len(' '.join(q[0] for q in cur))>19: G.append(cur); cur=[]
        O=[]
        for g in G:
            if O and len(g)==1 and O[-1][-1][3]==g[0][3] and O[-1][-1][0][-1] not in '.?!,' and len(O[-1])<6: O[-1]+=g
            else: O.append(g)
        return [(g[0][1]-.04,min(O[i+1][0][1]-.04 if i+1<len(O) else 1e9,g[-1][2]+.3),' '.join(q[0] for q in g)) for i,g in enumerate(O)]
    def tag(s,c,*a,**k): s.tags.append((a,k))
    def frame(s,t,mode='v',span=None,cover=None,t_title=0,title=None):
        W_,H_=(1080,1920) if mode=='v' else (1920,1080); A=np.zeros((H_,W_,4),np.uint8); sf=skia.Surface(A); c=sf.getCanvas(); c.save()
        if mode=='h': c.translate(420,-540)
        i=max(j for j,(k,a) in enumerate(s.CUT) if a<=t+1e-6); k,a=s.CUT[i]; b=s.CUT[i+1][1] if i+1<len(s.CUT) else s.END+9; s.tags=[]; c.save(); c.translate(0,45); p=s.PUNCH.get(k)
        if p and t>=p[0]: c.translate(p[1],p[2]); c.scale(p[3],p[3]); c.translate(-p[1],-p[2])
        s.F[k](c,t,t-a,b-a); c.restore(); [sign(c,q[0],q[1],max(q[2]-(85 if q[2]<800 else -45),(560+w.get('size',74)*.95) if mode=='h' else 0),*q[3:],**w) for q,w in s.tags]
        ti=title or s.title
        if t_title<=t<t_title+1.7: y0=705 if mode=='h' else 440; big(c,ti[0],540,y0,150,(255,252,240),-2); big(c,ti[1],540,y0+145,120,(255,214,50),-2)
        c.restore()
        if mode not in s.VG: s.VG[mode]=skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W_/2,H_/2),1250,[skia.Color(40,14,40,0),skia.Color(40,14,40,0),skia.Color(40,14,40,80)],[0,.55,1]))
        c.drawPaint(s.VG[mode]); f2=F('anton',34); q=P(INK); q.setStyle(skia.Paint.kStrokeAndFill_Style); q.setStrokeWidth(8); bx,by=(74,300) if mode=='v' else (48,72); c.drawString(s.brand,bx,by,f2,q); c.drawString(s.brand,bx,by,f2,P((255,214,50)))
        for x,y,tx in s.CAP:
            if x<=t<y:
                z=52; ft=F('bold',z); w=ft.measureText(tx)
                if w>800: z=int(z*800/w); ft=F('bold',z); w=ft.measureText(tx)
                kk=.9+.1*ss(t,x,x+.08); c.save(); c.translate(W_/2,1462 if mode=='v' else 1010); c.scale(kk,kk); q=P(INK); q.setStyle(skia.Paint.kStrokeAndFill_Style); q.setStrokeWidth(15); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawString(tx,-w/2,4,ft,q); c.drawString(tx,-w/2,0,ft,P((255,255,255))); c.restore()
        sf.flushAndSubmit(); r=A[...,:3].astype(np.int32); g=((r[...,0]*77+r[...,1]*150+r[...,2]*29)>>8)[...,None]; r=g+((r-g)*147>>7); return np.clip(r+(r>>5),0,255).astype(np.uint8)
    def render(s,out,mode,a,b,part=0,n=1,**kw):
        N0,N1=round(a*30),round(b*30); N=N1-N0; i0,i1=N0+N*part//n,N0+N*(part+1)//n; W_,H_=(1080,1920) if mode=='v' else (1920,1080)
        p=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W_}x{H_} -r 30 -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 {out}'.split(),stdin=subprocess.PIPE)
        for j in range(i0,i1): p.stdin.write(np.ascontiguousarray(s.frame(j/30,mode,**kw)).tobytes())
        p.stdin.close(); p.wait()
    def seg(s,keys):
        o=[]
        for k in keys:
            if '-' in k: x,y=k.split('-'); K=[q for q,_ in s.CUT]; o+=K[K.index(x):K.index(y)+1]
            else: o.append(k)
        C=dict((k,(a,s.CUT[i+1][1] if i+1<len(s.CUT) else s.END)) for i,(k,a) in enumerate(s.CUT)); S=[]
        for k in o:
            a,b=[round(z*30)/30 for z in C[k]]
            if S and abs(S[-1][1]-a)<.04: S[-1][1]=b
            else: S.append([a,b])
        return S
    def rlist(s,out,mode,S,part,n,title=None,cover=None):
        T=[j/30 for a,b in S for j in range(round(a*30),round(b*30))]; i0,i1=len(T)*part//n,len(T)*(part+1)//n; W_,H_=(1080,1920) if mode=='v' else (1920,1080)
        p=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W_}x{H_} -r 30 -i - -c:v libx264 -preset veryfast -crf {16 if mode=="v" else 19} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 {out}'.split(),stdin=subprocess.PIPE)
        for t in T[i0:i1]: p.stdin.write(np.ascontiguousarray(s.frame(t,mode,t_title=S[0][0] if t<S[0][0]+1.8 else -99,title=title)).tobytes())
        p.stdin.close(); p.wait()
    def audio(s,out,S):
        import soundfile as sf
        m,sr=sf.read(f'{s.D}/mix.wav'); o=[]
        for a,b in S: x=m[int(a*sr):int(b*sr)].copy(); q=int(.012*sr); x[:q]*=np.linspace(0,1,q)[:,None]; x[-q:]*=np.linspace(1,0,q)[:,None]; o.append(x)
        o=np.concatenate(o); q=int(.3*sr); o[-q:]*=np.linspace(1,0,q)[:,None]; sf.write(out,o,sr)
    def cover(s,out,mode,draw,l1,l2,z1=190,z2=140,y=None):
        W_,H_=(1080,1920) if mode=='v' else (1920,1080); A=np.zeros((H_,W_,4),np.uint8); sf=skia.Surface(A); c=sf.getCanvas(); c.save(); (c.translate(420,-540) if mode=='h' else None); draw(c); y=y or (430 if mode=='v' else 720); big(c,l1,540,y,z1,(255,252,240),-2,lw=36); big(c,l2,540,y+z2*1.12,z2,(255,214,50),-2,lw=34); c.restore(); sf.flushAndSubmit(); r=A[...,:3].astype(np.int32); g=((r[...,0]*77+r[...,1]*150+r[...,2]*29)>>8)[...,None]; r=np.clip(g+((r-g)*150>>7)+(r>>5),0,255).astype(np.uint8); cv2.imwrite(out,r[...,::-1],[1,94])
    def sheet(s,name,mode='h',times=None,cols=6,w=360):
        T=times or [a+((s.CUT[i+1][1] if i+1<len(s.CUT) else s.END)-a)*.72 for i,(k,a) in enumerate(s.CUT)]; I=[]
        for t in T: f=s.frame(t,mode); I.append(cv2.resize(f,(w,round(w*f.shape[0]/f.shape[1])),interpolation=cv2.INTER_AREA)[...,::-1])
        while len(I)%cols: I.append(I[0]*0)
        per=cols*(5 if mode=='h' else 2)
        for j in range(0,len(I),per): R=I[j:j+per]; cv2.imwrite(f'{s.D}/look/{name}{j//per}.jpg',np.vstack([np.hstack(R[q:q+cols]) for q in range(0,len(R),cols)]),[1,86])
    def mix(s,out,a=0,b=None):
        import synth as Y,soundfile as sf,scipy.signal as S
        SR=48000; b=b or s.END; N=int((s.END+.2)*SR); FX=np.zeros((N,2)); r=np.random.default_rng(1)
        def put(x,t,g,pan=0): i=int(t*SR); x=x[-i:] if i<0 else x; i=max(0,i); x=x[:max(0,N-i)]*g; FX[i:i+len(x),0]+=x*math.cos((pan+1)*math.pi/4)*1.2; FX[i:i+len(x),1]+=x*math.sin((pan+1)*math.pi/4)*1.2
        for k,t in s.CUT[1:]: put(Y.cloth(.13),t-.05,.026)
        for t,n,g,*ar in s.SFX:
            pan=0
            if ar and isinstance(ar[-1],str): pan=float(ar.pop())
            put(getattr(Y,n)(*ar),t,g,pan)
        v,sr=sf.read(f'{s.D}/vo.wav'); v=S.resample_poly(v,2,1); v=S.sosfilt(S.butter(2,75,'high',fs=SR,output='sos'),v); v=v+.22*Y.bp(v,2200,5200,1); env=np.sqrt(S.sosfiltfilt(S.butter(1,9,'low',fs=SR,output='sos'),v**2).clip(0)); gn=np.minimum(2.2,(np.maximum(env,1e-4)/.13)**-.32); v=v*np.where(env>.012,gn,1); v/=np.abs(v).max(); V=np.zeros(N); V[:min(N,len(v))]=v[:N]
        e=np.minimum(1,np.sqrt(S.sosfiltfilt(S.butter(1,4,'low',fs=SR,output='sos'),V**2).clip(0))/.12); FX*=(1-.42*e)[:,None]; m=V[:,None]*.8+FX*1.45; m=m[int(a*SR):int(b*SR)]; q=int(.35*SR); m[-q:]*=np.linspace(1,0,q)[:,None]; m=np.tanh(m*1.05)/np.tanh(1.05); sf.write('/tmp/m.wav',m,SR); subprocess.run(f'ffmpeg -loglevel error -y -i /tmp/m.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 {out}'.split())
