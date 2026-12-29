"""flat 2D puppet cartoon engine: thick wobbly ink, two-tone colour, front-facing puppets"""
import skia,math,numpy as np,cv2,functools
W,H=1080,1920; INK=(30,20,20); GF='/usr/share/fonts/truetype/google-fonts/'
def col(c,a=255): return skia.Color(*[int(max(0,min(255,q))) for q in c],int(max(0,min(255,a))))
def P(c,a=255,w=None):
    p=skia.Paint(AntiAlias=True,Color=col(c,a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
dk=lambda c,k=.78: (c[0]*k*.98,c[1]*k*.95,c[2]*k*1.04)
lt=lambda c,k=.35: tuple(q+(255-q)*k for q in c)
@functools.lru_cache(maxsize=60)
def F(n,z): return skia.Font(skia.Typeface.MakeFromFile(GF+{'anton':'ofl/anton/Anton-Regular.ttf','bold':'Poppins-Bold.ttf','x':'Poppins-ExtraBold.ttf'}[n]),z)
def ss(t,a,b): u=min(1,max(0,(t-a)/(b-a))) if b>a else float(t>=a); return u*u*(3-2*u)
def back(t,a,b): u=min(1,max(0,(t-a)/(b-a))); k=1.9; u-=1; return u*u*((k+1)*u+k)+1 if t>a else 0
def mix(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
@functools.lru_cache(maxsize=6000)
def wob(pts,closed=True,seed=0,amp=2.2,step=34,smooth=True):
    """hand-drawn path through points with a small steady wobble"""
    r=np.random.default_rng(seed+int(abs(sum(p[0]*3+p[1]*7 for p in pts)))%9999); Q=[]; n=len(pts); m=n if closed else n-1
    for i in range(m):
        a,b=pts[i],pts[(i+1)%n]; d=math.hypot(b[0]-a[0],b[1]-a[1]); k=max(1,int(d/step)); nx,ny=(-(b[1]-a[1])/(d+1e-6),(b[0]-a[0])/(d+1e-6))
        for j in range(k): u=j/k; o=r.uniform(-amp,amp) if j else r.uniform(-amp,amp)*.5; Q.append((a[0]+(b[0]-a[0])*u+nx*o,a[1]+(b[1]-a[1])*u+ny*o))
    if not closed: Q.append(pts[-1])
    p=skia.Path()
    if smooth and len(Q)>2:
        if closed:
            M=[((Q[i][0]+Q[(i+1)%len(Q)][0])/2,(Q[i][1]+Q[(i+1)%len(Q)][1])/2) for i in range(len(Q))]; p.moveTo(*M[-1]); [p.quadTo(*Q[i],*M[i]) for i in range(len(Q))]; p.close()
        else:
            p.moveTo(*Q[0]); [p.quadTo(*Q[i],(Q[i][0]+Q[i+1][0])/2,(Q[i][1]+Q[i+1][1])/2) for i in range(1,len(Q)-1)]; p.lineTo(*Q[-1])
    else: p.moveTo(*Q[0]); [p.lineTo(*q) for q in Q[1:]]; p.close() if closed else None
    return p
def shp(c,pts,fill,w=8,sh=.10,seed=0,amp=2.2,step=34,smooth=True,sc=None,a=255):
    p=wob(tuple((float(x),float(y)) for x,y in pts),True,seed,amp,step,smooth)
    if sh:
        b=p.getBounds(); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPath(p,P(sc or dk(fill),a)); c.translate(-b.width()*sh,-b.height()*sh*.35); c.drawPath(p,P(fill,a)); c.restore()
    else: c.drawPath(p,P(fill,a))
    if w: c.drawPath(p,P(INK,a,w))
    return p
def ell(cx,cy,rx,ry,n=18,a0=0): return tuple((cx+rx*math.cos(a0+2*math.pi*i/n),cy+ry*math.sin(a0+2*math.pi*i/n)) for i in range(n))
def box(x,y,w,h,r=0): return ((x,y),(x+w,y),(x+w,y+h),(x,y+h))
def rect(c,x,y,w,h,fill,lw=8,sh=0,seed=0,amp=2.0): return shp(c,box(x,y,w,h),fill,lw,sh,seed,amp,46,False)
def line(c,pts,w=8,color=INK,seed=0,amp=1.4,a=255): c.drawPath(wob(tuple((float(x),float(y)) for x,y in pts),False,seed,amp,30),P(color,a,w))
def limb(c,pts,w,fill,lw=8,shade=True):
    p=skia.Path(); p.moveTo(*pts[0])
    if len(pts)==3: a,b,d=pts; m1=mix(a,b,.72); m2=mix(b,d,.28); p.lineTo(*m1); p.quadTo(*b,*m2); p.lineTo(*d)
    else: [p.lineTo(*q) for q in pts[1:]]
    c.drawPath(p,P(INK,255,w+2*lw)); c.drawPath(p,P(dk(fill) if shade else fill,255,w)); 
    if shade: c.save(); c.translate(-w*.10,-w*.05); c.drawPath(p,P(fill,255,w*.78)); c.restore()
def ik(S,Hd,L1,L2,q):
    dx,dy=Hd[0]-S[0],Hd[1]-S[1]; d=math.hypot(dx,dy); m=(L1+L2)*.999
    if d>m: Hd=(S[0]+dx*m/d,S[1]+dy*m/d); dx,dy=Hd[0]-S[0],Hd[1]-S[1]; d=m
    d=max(d,abs(L1-L2)+1); a=(L1*L1-L2*L2+d*d)/(2*d); h=math.sqrt(max(0,L1*L1-a*a)); ux,uy=dx/d,dy/d; o=-1 if S[0]<0 else 1; E=[(S[0]+ux*a-uy*h*k,S[1]+uy*a+ux*h*k) for k in(-1,1)]; return max(E,key=lambda e:o*e[0]+.25*e[1]),Hd
def eyes(c,dx,y,r,gaze,blink,mood,iris=(104,66,40),seed=0,lid=(224,166,128),browc=INK,lw=6.5,bw=9,big=1):
    gx,gy=gaze
    for q in(-1,1):
        x=q*dx; R=r*(1.14 if mood=='wow' else 1)
        if blink>.6 or mood in('sleep','bliss'):
            s_=1 if mood!='bliss' else -1; line(c,[(x-R*.9,y),(x-R*.4,y+s_*R*.42),(x+R*.4,y+s_*R*.42),(x+R*.9,y)],lw+1.5,amp=.5)
        else:
            c.drawCircle(x,y,R,P((255,253,246))); ir=R*(.40 if mood=='wow' else .52); px,py=x+gx*R*.40,y+gy*R*.40; c.save(); cp=skia.Path(); cp.addCircle(x,y,R); c.clipPath(cp,True); c.drawCircle(px,py,ir,P(iris)); c.drawCircle(px,py,ir*.62,P((16,12,14))); c.drawCircle(px-ir*.32,py-ir*.36,ir*.26,P((255,255,255)))
            l=.30 if mood in('tired',) else .0; l=max(l,blink)
            if l>0: c.drawRect(skia.Rect.MakeLTRB(x-R*1.2,y-R*1.2,x+R*1.2,y-R+2*R*l),P(lid)); c.drawLine(x-R,y-R+2*R*l,x+R,y-R+2*R*l,P(INK,255,lw*.8))
            c.restore(); c.drawCircle(x,y,R,P(INK,255,lw))
        o={'angry':(-.95,-1.62),'strain':(-1.02,-1.55),'sad':(-1.85,-1.28),'tired':(-1.55,-1.30),'wow':(-1.95,-1.90),'happy':(-1.62,-1.56),'bliss':(-1.50,-1.30)}.get(mood,(-1.45,-1.46)); line(c,[(x-q*R*.85,y+o[0]*R),(x+q*R*.1,y+(o[0]+o[1])/2*R-R*.16),(x+q*R*.95,y+o[1]*R)],bw,browc,amp=.5)
def mouth(c,x,y,w,mood,op=0,lw=7,tooth=True):
    """op 0..1 = talking"""
    if mood=='wow' or (op>.35 and mood not in('strain','bliss','sleep')):
        h=w*(.62 if mood=='wow' else .22+.42*op); ww=w*(.42 if mood=='wow' else .56); p=skia.Path(); p.addOval(skia.Rect.MakeXYWH(x-ww,y-h*.7,2*ww,2*h*.85)); c.drawPath(p,P((104,26,32))); c.save(); c.clipPath(p,True); c.drawOval(skia.Rect.MakeXYWH(x-ww*.8,y+h*.35,ww*1.6,h),P((226,92,92))); c.restore(); c.drawPath(p,P(INK,255,lw))
    elif mood=='happy':
        p=skia.Path(); p.moveTo(x-w*.8,y-w*.12); p.quadTo(x,y+w*.06,x+w*.8,y-w*.12); p.cubicTo(x+w*.55,y+w*.55,x-w*.55,y+w*.55,x-w*.8,y-w*.12); p.close(); c.drawPath(p,P((255,252,244))); c.drawPath(p,P(INK,255,lw))
    elif mood in('strain','angry'):
        R=skia.Rect.MakeXYWH(x-w*.62,y-w*.20,w*1.24,w*.44); c.drawRRect(skia.RRect.MakeRectXY(R,w*.16,w*.16),P((255,252,244))); [c.drawLine(x+k*w*.31,y-w*.20,x+k*w*.31,y+w*.24,P(INK,255,lw*.5)) for k in(-1,0,1)]; c.drawLine(x-w*.62,y+w*.02,x+w*.62,y+w*.02,P(INK,255,lw*.5)); c.drawRRect(skia.RRect.MakeRectXY(R,w*.16,w*.16),P(INK,255,lw))
    else:
        k={'sad':-.34,'tired':-.18}.get(mood,.26); line(c,[(x-w*.6,y-k*w*.5),(x-w*.2,y+k*w*.4),(x+w*.2,y+k*w*.4),(x+w*.6,y-k*w*.5)],lw+1,amp=.4)
def blinkf(t,seed): u=(t+seed*.731)%(2.6+.17*(seed%7)); return 1 if u<.11 else 0
SK=dict(a=(246,194,150),b=(224,164,118),c=(252,208,170)); KH=(176,158,92); KH2=(136,124,70)
def man(c,x,y,s=1,t=0,hat='beret',hair=(92,56,38),skin='a',shirt=KH,pants=None,mood='calm',gaze=(0,0),hands=None,talk=0,tash=None,seed=1,tilt=0,walk=0,front=(True,True),lean=0,belt=True,coat=False,legs=True,blink=True,bob=1,glove=None,squash=0):
    pants=pants or KH2; S=SK[skin]; b=math.sin(t*3.1+seed*1.7)*bob; c.save(); c.translate(x,y); c.scale(s,s); c.rotate(lean); w=7.5
    if legs:
        for q in(-1,1):
            l=max(0,math.sin(walk*2*math.pi+(0 if q>0 else math.pi)))*26 if walk else 0; limb(c,[(q*36,-190),(q*38,-22-l)],46,pants,w); shp(c,ell(q*46,-14-l,40,20,12),(84,54,40),w,.0,seed)
    c.translate(0,-3*b+squash); hd=hands or ((-104,-196),(104,-196)); arms=[]
    for i,q in enumerate((-1,1)): Sx=(q*70,-372); h=(hd[i][0],hd[i][1]+3*b); E,h=ik(Sx,h,98,96,-q if h[1]<9e9 else q); arms.append((Sx,E,h))
    def arm(i): A=arms[i]; e=mix(A[2],A[1],.16); limb(c,[A[0],A[1],e],40,shirt,w); shp(c,ell(A[2][0],A[2][1],25,24,12),glove or S,w,.08,seed+i)
    [arm(i) for i in(0,1) if not front[i]]
    c.drawPath(wob(((-24,-440),(24,-440),(26,-380),(-26,-380)),True,seed),P(S)); c.drawPath(wob(((-24,-440),(24,-440),(26,-380),(-26,-380)),True,seed),P(INK,255,w))
    shp(c,((-62,-400),(62,-400),(98,-370),(92,-250),(88,-172),(-88,-172),(-92,-250),(-98,-370)),shirt,w,.11,seed,1.6)
    if coat: line(c,[(0,-392),(0,-178)],w*.8); [c.drawCircle(16,-330+k*56,5,P((236,200,96))) for k in range(3)]; shp(c,((-40,-404),(0,-346),(40,-404),(0,-392)),lt(shirt,.25),w*.8,0,seed)
    else: shp(c,((-42,-404),(0,-366),(42,-404),(52,-384),(0,-340),(-52,-384)),lt(shirt,.18),w*.8,0,seed); [rect(c,q*46-22,-330,44,40,shirt,w*.65,0,seed) for q in(-1,1)] if belt else None
    if belt: rect(c,-90,-206,180,30,(228,206,150),w*.8,0,seed); rect(c,-17,-210,34,38,(214,168,70),w*.7,0,seed)
    # head
    c.save(); c.translate(0,-440); c.rotate(tilt+1.6*math.sin(t*2.2+seed)); hr=(16,8,6)
    [shp(c,ell(q*88,-78,19,25,10),S,w,.0,seed) for q in(-1,1)]
    shp(c,((-84,-120),(-66,-176),(0,-196),(66,-176),(84,-120),(80,-62),(52,-14),(0,2),(-52,-14),(-80,-62)),S,w,.085,seed,1.2)
    if hair and hat!='none': [shp(c,((q*64,-150),(q*90,-140),(q*88,-92),(q*74,-94)),hair,w*.75,0,seed) for q in(-1,1)]
    [c.drawOval(skia.Rect.MakeXYWH(q*58-15,-60,30,19),P((236,120,96),120)) for q in(-1,1)]
    eyes(c,35,-94,27,gaze,blinkf(t,seed) if blink else 0,mood,seed=seed,lid=dk(S,.9),browc=dk(hair,.7) if hair else INK)
    line(c,[(-2,-78),(13,-58),(-6,-52)],6.5,amp=.4); my=-30
    if tash: mouth(c,0,my+6,40,mood,talk); shp(c,((-46,-40),(-20,-56),(0,-48),(20,-56),(46,-40),(18,-34),(0,-38),(-18,-34)),tash,w*.75,0,seed)
    else: mouth(c,0,my,40,mood,talk)
    if hat=='none': shp(c,((-88,-112),(-96,-176),(-48,-222),(-30,-206),(0,-236),(22,-208),(60,-216),(94,-172),(88,-112),(66,-150),(20,-160),(-30,-152),(-66,-146)),hair,w,.08,seed)
    if hat=='helmet': shp(c,((-94,-146),(-86,-206),(-40,-246),(40,-246),(86,-206),(94,-146)),(112,134,70),w,.10,seed); shp(c,((-128,-142),(-96,-160),(0,-168),(96,-160),(128,-142),(96,-128),(0,-136),(-96,-128)),(128,150,82),w,.06,seed)
    if hat=='beret': shp(c,((-96,-156),(-104,-196),(-40,-232),(56,-236),(122,-204),(112,-168),(60,-158)),(104,116,60),w,.09,seed); shp(c,((-90,-140),(0,-160),(90,-140),(92,-160),(0,-180),(-92,-160)),(70,50,40),w*.9,0,seed); c.drawCircle(-46,-176,11,P((240,206,96))); c.drawCircle(-46,-176,11,P(INK,255,5))
    if hat=='flat': shp(c,((-98,-150),(-96,-200),(-30,-232),(50,-228),(100,-190),(98,-150)),(124,112,100),w,.09,seed); shp(c,((-104,-146),(0,-164),(104,-146),(98,-128),(0,-146),(-98,-128)),(96,86,78),w,0,seed)
    if hat=='slouch':
        shp(c,((-80,-146),(-84,-206),(-44,-244),(0,-232),(44,-244),(84,-206),(80,-146)),(178,136,84),w,.10,seed); shp(c,((-150,-150),(-90,-168),(0,-174),(90,-168),(150,-150),(96,-130),(0,-140),(-96,-130)),(194,152,98),w,.06,seed); line(c,[(-82,-168),(0,-184),(82,-168)],11,(92,60,42),amp=.3)
    if hat=='bowler': shp(c,((-84,-146),(-84,-206),(-40,-240),(40,-240),(84,-206),(84,-146)),(52,50,66),w,.12,seed); shp(c,((-112,-146),(-90,-160),(0,-166),(90,-160),(112,-146),(90,-134),(0,-144),(-90,-134)),(66,62,80),w,.06,seed)
    if hat=='fedora': shp(c,((-84,-148),(-82,-214),(-40,-240),(0,-222),(40,-240),(82,-214),(84,-148)),(84,80,92),w,.11,seed); shp(c,((-124,-146),(-90,-164),(0,-170),(90,-164),(124,-146),(90,-130),(0,-142),(-90,-130)),(98,94,108),w,.06,seed); shp(c,((-84,-186),(84,-186),(86,-160),(-86,-160)),(34,30,40),w*.7,0,seed)
    if hat=='police': shp(c,((-88,-148),(-110,-204),(-60,-236),(60,-236),(110,-204),(88,-148)),(52,66,120),w,.09,seed); shp(c,((-84,-142),(0,-152),(84,-142),(62,-118),(0,-112),(-62,-118)),(30,30,44),w,0,seed); c.drawCircle(0,-188,14,P((240,200,80))); c.drawCircle(0,-188,14,P(INK,255,5))
    if hat=='cap': shp(c,((-88,-148),(-122,-206),(-60,-242),(60,-242),(122,-206),(88,-148)),(250,248,240),w,.09,seed); rect(c,-90,-176,180,34,(48,64,120),w,0,seed); shp(c,((-84,-142),(0,-152),(84,-142),(62,-118),(0,-112),(-62,-118)),(34,32,44),w,0,seed); c.drawCircle(0,-186,14,P((240,200,80))); c.drawCircle(0,-186,14,P(INK,255,5))
    c.restore(); [arm(i) for i in(0,1) if front[i]]; c.restore()
FUR=(176,108,58); FURL=(224,170,110)
def bear(c,x,y,s=1,t=0,mood='calm',gaze=(0,0),hands=None,talk=0,tilt=0,walk=0,sit=0,old=False,cub=False,seed=3,front=(True,True),badge=False,blink=True,hat=None,lean=0,legs=True,look=(0,0),armsoff=False,bob=1):
    f=(188,142,104) if old else FUR; m=(240,222,198) if old else FURL; w=8.5; b=math.sin(t*2.6+seed)*bob; c.save(); c.translate(x,y); c.scale(s,s); c.rotate(lean); hs=1.30 if cub else 1.0
    if legs and not sit:
        for q in(-1,1): l=max(0,math.sin(walk*2*math.pi+(0 if q>0 else math.pi)))*30 if walk else 0; limb(c,[(q*74,-150),(q*80,-40-l)],96,f,w); shp(c,ell(q*92,-24-l,64,30,14),dk(f,.86),w,0,seed)
    dy=78 if sit else 0; c.translate(0,dy-3.5*b)
    [shp(c,ell(q*196,-404+20,1,1,3),f,0,0) for q in()]
    hd=hands or ((-190,-150),(190,-150)); A=[]
    for i,q in enumerate((-1,1)): Sx=(q*118,-372); E,h=ik(Sx,hd[i],138,132,-q); A.append((Sx,E,h))
    def arm(i):
        q=-1 if i==0 else 1; a=A[i]; limb(c,list(a),82,f,w); hx,hy=a[2]; an=math.atan2(hy-a[1][1],hx-a[1][0]); c.save(); c.translate(hx,hy); c.rotate(math.degrees(an)); shp(c,ell(4,0,50,46,16),dk(f,.88),w,0,seed+i,1.0); [line(c,[(30,k*17),(50,k*19)],7,(250,236,208),amp=.1) for k in(-1,0,1)]; c.restore()
    [arm(i) for i in(0,1) if not front[i] and not armsoff]
    shp(c,((-104,-424),(-50,-440),(0,-446),(50,-440),(104,-424),(142,-372),(168,-310),(184,-240),(184,-180),(164,-118),(118,-80),(60,-66),(0,-62),(-60,-66),(-118,-80),(-164,-118),(-184,-180),(-184,-240),(-168,-310),(-142,-372)),f,w,.085,seed,1.6)
    c.drawPath(wob(tuple(ell(0,-214,104,122,16)),True,seed),P(lt(f,.22)))
    if sit:
        for q in(-1,1): shp(c,ell(q*132,-96,76,66,14),f,w,.08,seed); shp(c,ell(q*142,-70,50,46,14),m,w,0,seed); [c.drawCircle(q*142+k*24,-92+abs(k)*6,8,P(dk(m,.72))) for k in(-1,0,1)]; c.drawOval(skia.Rect.MakeXYWH(q*142-18,-76,36,28),P(dk(m,.72)))
    c.save(); c.translate(0,-438); c.rotate(tilt+1.4*math.sin(t*1.9+seed)); c.scale(hs,hs); lx,ly=look
    for q in(-1,1): shp(c,ell(q*96-lx*10,-196,46,44,14),f,w,.10,seed); shp(c,ell(q*96-lx*10,-192,24,23,12),m,0,0,seed)
    shp(c,((-138,-100),(-118,-184),(-50,-222),(50,-222),(118,-184),(138,-100),(118,-30),(60,8),(-60,8),(-118,-30)),f,w,.085,seed,1.6)
    c.save(); c.translate(lx*26,ly*20); shp(c,ell(0,-52,74,56,18),m,w*.8,.07,seed)
    eyes(c,50,-126,33,gaze,blinkf(t,seed) if blink else 0,mood,seed=seed,lid=dk(f,.9),browc=(60,34,24) if not old else (120,92,74),lw=7,bw=12)
    c.translate(lx*10,ly*6); shp(c,((-32,-88),(0,-96),(32,-88),(26,-64),(0,-50),(-26,-64)),(44,28,30),6,0,seed); c.drawOval(skia.Rect.MakeXYWH(-16,-88,16,9),P((150,120,120))); line(c,[(0,-50),(0,-36)],6.5,amp=.2)
    if mood=='happy':
        p=skia.Path(); p.moveTo(-50,-38); p.quadTo(0,-22,50,-38); p.cubicTo(40,16,-40,16,-50,-38); p.close(); c.drawPath(p,P((104,26,32))); c.save(); c.clipPath(p,True); c.drawOval(skia.Rect.MakeXYWH(-26,-12,52,34),P((226,92,92))); c.restore(); c.drawPath(p,P(INK,255,7))
    elif mood=='wow' or talk>.35: mouth(c,0,-24,46 if mood!='wow' else 52,'wow' if mood=='wow' else 'calm',talk)
    else: k=-1 if mood in('sad','tired') else 1; line(c,[(-32,-30-4*k),(-16,-28+8*k),(0,-34),(16,-28+8*k),(32,-30-4*k)],7,amp=.3)
    c.restore()
    if hat=='helmet': shp(c,((-104,-186),(-92,-240),(-40,-276),(40,-276),(92,-240),(104,-186)),(112,134,70),w,.10,seed); shp(c,((-140,-182),(-104,-200),(0,-208),(104,-200),(140,-182),(104,-168),(0,-176),(-104,-168)),(128,150,82),w,.06,seed)
    c.restore(); [arm(i) for i in(0,1) if front[i] and not armsoff]
    if badge: c.save(); c.translate(-142,-318); c.rotate(24); rect(c,-34,-40,68,78,(206,44,44),7,0,2); [line(c,[(-22,dyy+10),(0,dyy-8),(22,dyy+10)],9,(255,236,190),amp=.2) for dyy in(-8,16)]; c.restore()
    c.restore()
def crate(c,x,y,w=250,h=150,txt=None,rot=0,lw=8):
    c.save(); c.translate(x,y); c.rotate(rot); rect(c,-w/2,-h/2,w,h,(212,150,80),lw,.05,4); [line(c,[(-w/2,-h/2+h*k),(w/2,-h/2+h*k)],lw*.6,(134,84,44)) for k in(.34,.67)]; [rect(c,q*(w/2-24)-17,-h/2,34,h,(186,124,62),lw*.8,0,4) for q in(-1,1)]
    if txt: f=F('anton',h*.50); tw=f.measureText(txt); c.drawString(txt,-tw/2,h*.19,f,P((70,36,24)))
    c.restore()
def sign(c,txt,x,y,t,t0,fill=(214,50,44),fg=(255,250,236),size=74,rot=-3,t1=9999,pole=False):
    a=back(t,t0,t0+.26)*(1-ss(t,t1,t1+.14))
    if a<=0.01: return
    f=F('anton',size); w=f.measureText(txt)+size*.75; h=size*1.36; c.save(); c.translate(x,y); c.rotate(rot+1.0*math.sin(t*2.4)); c.scale(a,a); p=wob(box(-w/2,-h/2,w,h),True,5,2.4,60,False); c.save(); c.translate(9,11); c.drawPath(p,P(INK,150)); c.restore(); c.drawPath(p,P(fill)); c.save(); c.clipPath(p,True); c.drawRect(skia.Rect.MakeXYWH(-w/2,h*.22,w,h*.4),P(dk(fill,.86))); c.restore(); c.drawPath(p,P(INK,255,7.5)); c.drawString(txt,-(w-size*.75)/2,size*.40,f,P(fg)); c.restore()
def big(c,txt,x,y,size,fill,rot=0,a=1,lw=30,center=True):
    f=F('anton',size); w=f.measureText(txt); c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,a); x0=-w/2 if center else 0; p=P(INK); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(lw); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawString(txt,x0+6,9,f,p); c.drawString(txt,x0,0,f,p); c.drawString(txt,x0,0,f,P(fill)); c.restore()
