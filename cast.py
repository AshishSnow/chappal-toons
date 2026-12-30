"""cast.py : acting cartoon people. y = feet, 1000 units tall. yaw -1..1 turns the head and body (3/4 view), everything bends."""
from art import *
SK=(246,196,156)
CAST=dict(
 captain=dict(sk=(244,190,150),top=(44,66,120),leg=(38,52,92),hair=(236,232,226),hat='officer',beard='full',nose='round',face=(1.06,1.0),coat=1,wide=1.12),
 pip=dict(sk=(250,204,164),top=(250,248,240),leg=(248,246,238),hair=(232,140,60),hat='sailor',nose='button',face=(.96,1.02),collar=1,wide=.86),
 bosun=dict(sk=(228,166,124),top=(250,248,240),leg=(248,246,238),hair=(70,44,40),hat='sailor',beard='tache',nose='big',face=(1.16,.92),collar=1,wide=1.30),
 lanky=dict(sk=(248,206,170),top=(250,248,240),leg=(248,246,238),hair=(210,170,90),hat='sailor',nose='long',face=(.84,1.16),collar=1,wide=.80),
 stoker=dict(sk=(206,146,106),top=(96,120,150),leg=(70,84,112),hair=(48,34,36),hat='none',beard='stubble',nose='big',face=(1.05,1.0),wide=1.05),
 cook=dict(sk=(240,184,140),top=(252,250,244),leg=(110,120,150),hair=(110,70,48),hat='chef',beard='tache',nose='round',face=(1.14,.98),apron=1,wide=1.26),
 pilot=dict(sk=(240,194,150),top=(150,106,66),leg=(120,96,66),hair=(36,28,34),hat='pilot',nose='button',face=(1.0,1.0),scarf=(252,248,236),wide=1.0),
 aussie=dict(sk=(238,180,136),top=(196,170,112),leg=(170,140,90),hair=(150,96,54),hat='slouch',nose='long',face=(1.0,1.04),wide=1.0),
 kid=dict(sk=(250,206,170),top=(255,196,60),leg=(70,110,180),hair=(150,90,50),hat='none',nose='button',face=(1.1,1.0),wide=.92),
)
def hand(x,y,s,sk,pose='open',a=0,side=1):
    """a = direction the hand points (deg)"""
    with at(x,y,s,a,s*side if side<0 else None):
        if pose=='fist': shp(sm([(-6,-34),(30,-36),(48,-10),(44,22),(16,36),(-14,28),(-24,0)]),sk,7,.14); [line([(22+i*2,-20+i*15),(44,-18+i*15)],4.5) for i in range(3)]; line([(-4,6),(16,16),(30,4)],5)
        elif pose=='point': shp(sm([(-14,-26),(20,-30),(84,-27),(92,-14),(82,-3),(34,-4),(40,18),(18,34),(-12,28),(-26,0)]),sk,7,.14); [line([(16,2+i*11),(36,3+i*11)],4.5) for i in range(2)]
        elif pose=='thumb': shp(sm([(-14,-20),(-4,-34),(-2,-74),(14,-80),(24,-68),(22,-34),(44,-22),(44,20),(16,34),(-12,28),(-26,2)]),sk,7,.14); [line([(22,-14+i*14),(42,-13+i*14)],4.5) for i in range(3)]
        elif pose=='flat': shp(sm([(-18,-22),(20,-24),(74,-18),(86,-6),(76,6),(20,18),(-16,18)]),sk,7,.14); shp(sm([(0,-18),(18,-44),(32,-46),(34,-32),(22,-14)]),sk,6,0)
        else:
            for i,(q,l) in enumerate(((-34,40),(-12,50),(10,48),(32,38))): u=math.radians(q); tube([(18*math.cos(u),18*math.sin(u)*1.2),((22+l)*math.cos(u),(22+l)*math.sin(u))],17,sk,6,False)
            tube([(-4,-12),(6,-46)],17,sk,6,False); shp(sm([(-20,-24),(14,-28),(34,-14),(34,16),(12,28),(-20,22)]),sk,6.5,.12); G.c.drawCircle(18,0,20,P(sk))
def ik(ax,ay,bx,by,l1,l2,side):
    dx,dy=bx-ax,by-ay; d=max(1e-3,math.hypot(dx,dy)); m=l1+l2; 
    if d>m: k=d/m; l1*=k; l2*=k
    d2=max(d,abs(l1-l2)+1); a=math.acos(cl((l1*l1+d2*d2-l2*l2)/(2*l1*d2),-1,1)); q=math.atan2(dy,dx)+side*a; return ax+l1*math.cos(q),ay+l1*math.sin(q)
def mouth(kind,x,y,w,talk,t,lw=9,flip=0):
    """talk 0..1 = how loud the voice is now"""
    c=G.c; RED=(128,34,46)
    if talk>.08: kind=('aa','ee','o','aa')[int(t*9)%4] if kind not in('grin','teeth') else kind
    o=.35+.75*talk if talk>.08 else 1.
    if kind=='flat': line([(x-w*.6,y+2),(x,y-1),(x+w*.6,y+3)],lw)
    elif kind=='smile': line([(x-w*.8,y-8),(x-w*.1,y+16),(x+w*.8,y-10)],lw); line([(x+w*.8-7,y-20),(x+w*.8+7,y-4)],lw*.7)
    elif kind=='smirk': line([(x-w*.5,y+8),(x+w*.1,y+8),(x+w*.8,y-14)],lw); line([(x+w*.8-4,y-24),(x+w*.8+8,y-8)],lw*.7)
    elif kind=='sad': line([(x-w*.6,y+16),(x,y-4),(x+w*.6,y+16)],lw)
    elif kind=='wobble': line([(x-w*.7+i*w*.28,y+(7 if i%2 else -5)+3*math.sin(t*22+i)) for i in range(6)],lw)
    elif kind in('grin','teeth'):
        h=1. if kind=='grin' else .7; m=sm([(x-w,y-22*h),(x,y-10*h),(x+w,y-24*h),(x+w*.72,y+26*h),(x,y+42*h),(x-w*.72,y+28*h)]) if kind=='grin' else rr(x-w*.75,y-16,w*1.5,34,13); c.drawPath(m,P((255,252,244))); c.save(); c.clipPath(m,True); line([(x-w,y+4*h),(x,y+14*h),(x+w,y+2*h)],4) if kind=='grin' else c.drawLine(x-w,y,x+w,y,LN(4)); [c.drawLine(x+w*q,y-60,x+w*q,y+60,LN(3.6)) for q in(-.5,-.17,.17,.5)]; c.restore(); ink(m,lw*.9)
    else:
        W_,H_={'aa':(.62,46),'o':(.40,44),'ee':(.80,26),'big':(.80,84),'gasp':(.46,62)}[kind]; W_*=w; H_=max(9,H_*o); m=sm([(x-W_,y-H_*.18),(x-W_*.5,y-H_*.46),(x+W_*.5,y-H_*.46),(x+W_,y-H_*.18),(x+W_*.72,y+H_*.52),(x,y+H_*.74),(x-W_*.72,y+H_*.52)]); c.drawPath(m,P(RED)); c.save(); c.clipPath(m,True); c.drawOval(R(x-W_*.7,y+H_*.22,W_*1.4,H_),P((236,112,112))); kind in('aa','big','ee') and c.drawRect(R(x-W_*.75,y-H_*.6,W_*1.5,H_*.30),P((255,252,244))); c.restore(); ink(m,lw*.9)
def man(kind,x,y,s,t,yaw=0.,lean=0.,tilt=0.,nod=0.,hl=None,hr=None,pl='open',pr='open',al=None,ar=None,walk=None,run=False,eyes=1.,look=(0,0),brow=0.,up=0.,mth='smile',talk=0.,sweat=False,sq=0.,blink=None,legs=True,front=None,held=None,hold_l=None,hold_r=None,elb=1,crouch=0.,flip=False,hat=True,breath=1.,wet=0,seed=0,tint=None,shiver=0.):
    """hl/hr = hand targets from the chest centre (0,-560), +y down. al/ar = hand angles. brow<0 angry, >0 worried. up lifts brows"""
    K=CAST[kind]; sk=K['sk']; c=G.c; ph=t*2.0+seed*1.7+sum(map(ord,kind))*.7; wd=K['wide']; lw=8.; br=math.sin(ph)*breath
    if hl is None: hl=(-150*wd-26*yaw,262+3*br)
    if hr is None: hr=(150*wd-26*yaw,262+3*br)
    c.save(); c.translate(x+(shiver*math.sin(t*70)),y); c.scale(s*(-1 if flip else 1)*(1+sq*.5),s*(1-sq)); sun0=G.sun; G.sun=sun0*(-1 if flip else 1)
    hop=0; W0=wd
    if walk is not None: hop=-(34 if run else 15)*abs(math.sin(walk*2*math.pi))
    hip=(0,-318+hop+crouch*150); d=1 if yaw>=0 else -1
    def leg(q,far):
        hx=q*50*wd*(1-.45*abs(yaw)); a0=(hip[0]+hx,hip[1])
        if walk is None: fx,fy=q*62*wd*(1-.35*abs(yaw))+18*yaw,0; fr=0
        else: p=2*math.pi*walk+(0 if q>0 else math.pi); L=150 if run else 104; fx=d*L*math.cos(p)*(.35+.65*abs(yaw)); lift=max(0,-math.sin(p)); fy=-(100 if run else 52)*lift; fr=d*(-34*lift*math.cos(p)+ (18 if math.cos(p)>.6 else 0)*-1)
        kx,ky=ik(*a0,fx,fy-34,144,144,-d if d>0 else 1); col=K['leg'] if not far else dk(K['leg'],.84); tube([a0,(kx,ky),(fx,fy-34)],62*min(1.15,wd),col,lw*.9)
        with at(fx,fy,1,fr): shp(sm([(-34,0),(-38,-38),(-8,-56),(24,-42),(d*0+62 if d>0 else 34,-22),(66 if d>0 else 38,0)] if d>0 else [(34,0),(38,-38),(8,-56),(-24,-42),(-62,-22),(-66,0)]),K.get('shoe',(58,42,50)),lw*.85,.18)
    if legs: leg(-d,True); leg(d,False)
    c.translate(hip[0],hip[1]); c.rotate(lean); c.translate(-hip[0],-hip[1]); sy=hip[1]-292+br*4; tw=128*wd*(1-.14*abs(yaw)); cx0=14*yaw
    HL=(hl[0],hip[1]-242+hl[1]); HR=(hr[0],hip[1]-242+hr[1])
    def arm(q,H,pose,ang,hold):
        ax,ay=cx0+q*(tw-26)*(1-.20*abs(yaw))-8*yaw,sy+50; e=ik(ax,ay,H[0],H[1],138,132,(q if elb>0 else -q)*(1 if H[1]>ay-40 else -1)*-1); a=math.degrees(math.atan2(H[1]-e[1],H[0]-e[0])) if ang is None else ang; hold and hold(H[0],H[1],a); tube([(ax,ay),e,H],60*min(1.12,wd),K['top'],lw*.9); hx,hy=H[0]+16*math.cos(math.radians(a)),H[1]+16*math.sin(math.radians(a)); c.drawLine(H[0]-12*math.cos(math.radians(a)),H[1]-12*math.sin(math.radians(a)),H[0],H[1],LN(58*min(1.1,wd),dk(K['top'],.82))); hand(hx,hy,1.02,sk,pose,a,-1 if (abs(a)>90) else 1)
    fa=-d if abs(yaw)>.25 else 0
    if fa: arm(fa,HL if fa<0 else HR,pl if fa<0 else pr,al if fa<0 else ar,hold_l if fa<0 else hold_r)
    b=[(-tw*.86,hip[1]+22),(-tw*1.02,sy+150),(-tw*.96,sy+56),(-tw*.52,sy+4),(0,sy-8),(tw*.52,sy+4),(tw*.96,sy+56),(tw*1.02,sy+150),(tw*.86,hip[1]+22),(0,hip[1]+34)]; shp(sm([(px+cx0*(1-(py-sy)/300),py) for px,py in b]),K['top'],lw,.14); mx=cx0+34*yaw
    if K.get('coat'): line([(mx,sy+44),(mx+4,hip[1]+30)],6); [(c.drawCircle(mx+q*30,sy+96+i*62,9,P((255,206,70))),c.drawCircle(mx+q*30,sy+96+i*62,9,LN(4))) for q in(-1,1) for i in range(3)]; shp(poly((mx-46,sy+4),(mx,sy+66),(mx+46,sy+4)),(252,250,244),6,0); shp(poly((mx-9,sy+26),(mx+9,sy+26),(mx+13,sy+70),(mx,sy+86),(mx-13,sy+70)),(36,40,60),5,0)
    if K.get('collar'): shp(sm([(mx-74*wd,sy+2),(mx-70*wd,sy+56),(mx,sy+104),(mx+70*wd,sy+56),(mx+74*wd,sy+2),(mx,sy+18)]),(52,108,190),6.5,.1); line([(mx-60*wd,sy+48),(mx,sy+90),(mx+60*wd,sy+48)],4,(250,250,246)); shp(poly((mx-16,sy+92),(mx+16,sy+92),(mx+22,sy+146),(mx,sy+130),(mx-22,sy+146)),(36,44,70),5,0)
    if K.get('apron'): shp(sm([(mx-tw*.62,sy+110),(mx+tw*.62,sy+110),(mx+tw*.86,hip[1]+30),(mx-tw*.86,hip[1]+30)]),(255,255,250),6,.1); shp(sm([(mx-60,sy+4),(mx,sy+44),(mx+60,sy+4),(mx+14,sy+60),(mx-14,sy+60)]),(226,64,60),6,.1)
    if K.get('scarf'): shp(sm([(mx-84,sy-4),(mx,sy+34),(mx+84,sy-4),(mx+88,sy+34),(mx,sy+74),(mx-88,sy+34)]),K['scarf'],7,.16)
    K.get('dress') and K['dress'](mx,sy,tw,hip[1],wd,yaw,t)
    front and front()
    # ---- head
    hx,hy=cx0*1.7+16*yaw,sy-6; c.save(); c.translate(hx,hy); c.rotate(tilt+1.3*math.sin(ph*.7)*breath); c.translate(0,br*2); fw,fh=K['face']; rx,ry=150*fw,158*fh; cy=-ry*.94; fx=yaw*rx*.50; hc=K['hair']; ny=nod*26
    c.drawRect(R(-34,-34,68,60),P(dk(sk,.80)))
    es=-1 if yaw>0 else 1
    def ear(q): shp(sm([(q*rx*.94,cy-14+0),(q*(rx+30),cy-24),(q*(rx+30),cy+28),(q*rx*.92,cy+42)]),sk,6.5,.1); line([(q*(rx+6),cy-6),(q*(rx+16),cy+6),(q*(rx+6),cy+18)],4,(170,100,80))
    if abs(yaw)<.35: ear(-1); ear(1)
    beard=K.get('beard')
    hd=[(-rx,cy-6),(-rx*.90,cy-ry*.62),(-rx*.44,cy-ry*.97),(rx*.44,cy-ry*.97),(rx*.90,cy-ry*.62),(rx,cy-6),(rx*.90+6*max(0,yaw),cy+ry*.50),(rx*.46+18*yaw,cy+ry*.93),(-rx*.46+18*yaw,cy+ry*.93),(-rx*.90+6*min(0,yaw),cy+ry*.50)]; shp(sm(hd),sk,lw,.12)
    if beard=='stubble': c.save(); c.clipPath(sm(hd),True); c.drawPath(sm([(-rx*1.1,cy+20),(fx,cy+ry*.36),(rx*1.1,cy+20),(rx,cy+ry*1.1),(-rx,cy+ry*1.1)]),P((90,70,80),70)); c.restore(); ink(sm(hd),lw)
    c.save(); c.clipPath(sm(hd),True); [c.drawOval(R(fx*1.05+q*rx*.56-32,cy+30+ny,64,34),P((240,112,96),84)) for q in(-1,1)]; c.restore(); ink(sm(hd),lw)
    if hc and K['hat']!='none': [shp(sm([(q*rx*1.0,cy-44),(q*rx*.99,cy+18),(q*rx*.84-0,cy+6),(q*rx*.80,cy-52)]),hc,6,.1) for q in(-1,1) if not(q*yaw>.35)]
    if beard=='full': shp(sm([(-rx*1.02,cy-6),(-rx*.80,cy+44+ny),(fx-rx*.34,cy+36+ny),(fx,cy+48+ny),(fx+rx*.34,cy+36+ny),(rx*.80,cy+44+ny),(rx*1.02,cy-6),(rx*1.02+6*yaw,cy+ry*.62),(rx*.60+16*yaw,cy+ry*1.12),(18*yaw,cy+ry*1.30),(-rx*.60+16*yaw,cy+ry*1.12),(-rx*1.02+6*yaw,cy+ry*.62)]),hc,lw*.9,.13); [line([(px*rx+14*yaw,cy+ry*(.82+.1*(i%2))),(px*rx*.9+16*yaw,cy+ry*(1.0+.1*(i%2)))],4.5,dk(hc,.72)) for i,px in enumerate((-.5,-.2,.12,.42))]
    if abs(yaw)>=.35: ear(es)
    # mouth, nose, eyes
    my=cy+(86 if beard!='tache' else 98)*fh+ny; mouth(mth,fx*1.12,my,58*fw,talk,t+seed)
    bl=((ph*.42+seed*.37)%2.1<.07) if blink is None else blink; ex0=66*fw; lk=(look[0],look[1])
    for q in(-1,1):
        sqz=1-.34*max(0,q*yaw); ex=fx+q*ex0*sqz; ey=cy-16+ny; o=eyes
        if bl or o<=.12: line([(ex-30*sqz,ey+2),(ex,ey+13),(ex+30*sqz,ey+2)],9); 
        else:
            a,b=35*sqz*(.9+.1*o),42*o; p=ell(ex,ey,a,b); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); px,py=ex+lk[0]*17*sqz,ey+lk[1]*20; pr_=17 if o<=1.15 else 13; c.drawCircle(px,py,pr_,P((40,26,34))); c.drawCircle(px-5,py-6,5.4,P((255,255,255))); o<.75 and c.drawRect(R(ex-60,ey-60,120,60-b*.35),P(dk(sk,.9))); c.restore(); ink(p,7.5)
        by=cy-70*fh+ny-up*26-(8 if o>1.15 else 0); bw=36*sqz; line([(ex-bw,by+brow*-q*-14*-1),(ex,by-7),(ex+bw,by+brow*q*-14*-1)],14,dk(hc if hc[0]<200 else (196,186,180),.92))
    nx,nyy=fx*1.34,cy+28+ny; n=K['nose']; ns=1 if yaw>=-.05 else -1; nc=mix(sk,(240,110,90),.30)
    if n=='button': shp(ell(nx,nyy,19,16),nc,6,.2)
    elif n=='round': shp(ell(nx,nyy,30,26),nc,6.5,.2,True)
    elif n=='big': shp(sm([(nx-16*ns,nyy-42),(nx+20*ns,nyy-24),(nx+46*ns,nyy+10),(nx+20*ns,nyy+30),(nx-26*ns,nyy+22),(nx-24*ns,nyy-6)]),nc,6.5,.2,True)
    else: shp(sm([(nx-12*ns,nyy-44),(nx+14*ns,nyy-20),(nx+66*ns,nyy+6),(nx+60*ns,nyy+22),(nx+10*ns,nyy+24),(nx-20*ns,nyy+10)]),nc,6.5,.2,True)
    if beard in('tache','full'): mc=hc if beard=='full' else dk(hc,1.); shp(sm([(fx*1.2,nyy+24),(fx*1.2+44,nyy+16),(fx*1.2+88,nyy+44),(fx*1.2+44,nyy+50),(fx*1.2,nyy+38),(fx*1.2-44,nyy+50),(fx*1.2-88,nyy+44),(fx*1.2-44,nyy+16)]),mc,6.5,.12)
    K.get('facefn') and K['facefn'](fx,cy-16+ny,ex0,rx,ry,yaw,t)
    # hats
    h=K['hat'] if hat else 'none'; hyy=cy-ry*.70
    if h=='none' or not hat: shp(sm([(-rx*1.03,cy-20),(-rx*1.02,cy-ry*.66),(-rx*.60,cy-ry*1.10),(-rx*.1,cy-ry*1.02),(rx*.2,cy-ry*1.18),(rx*.70,cy-ry*1.02),(rx*1.03,cy-ry*.60),(rx*1.03,cy-20),(rx*.86,cy-ry*.42),(fx+rx*.42,cy-ry*.60),(fx+rx*.1,cy-ry*.46),(fx-rx*.3,cy-ry*.62),(-rx*.84,cy-ry*.40)]),hc,7.5,.12)
    if h=='sailor': shp(sm([(-rx*1.06,hyy+6),(-rx*1.14,hyy-50),(-rx*.70,hyy-98),(0,hyy-112),(rx*.70,hyy-98),(rx*1.14,hyy-50),(rx*1.06,hyy+6)]),(253,251,245),7.5,.16); shp(sm([(-rx*1.02,hyy+18),(-rx*1.04,hyy-22),(0,hyy-10),(rx*1.04,hyy-22),(rx*1.02,hyy+18),(0,hyy+32)]),(44,58,104),7,.1); tq=rx*1.02*(-1 if yaw>=0 else 1); w=8*math.sin(t*5+seed); [line([(tq,hyy+8),(tq*1.18,hyy+44+i*10),(tq*1.22+w,hyy+92+i*14)],13,(44,58,104)) for i in range(2)]
    if h=='officer': shp(sm([(-rx*1.02,hyy-6),(-rx*1.36,hyy-66),(-rx*.80,hyy-126),(0,hyy-140),(rx*.80,hyy-126),(rx*1.36,hyy-66),(rx*1.02,hyy-6)]),(253,251,245),7.5,.16); shp(sm([(-rx*1.02,hyy+14),(-rx*1.03,hyy-28),(0,hyy-16),(rx*1.03,hyy-28),(rx*1.02,hyy+14),(0,hyy+26)]),(36,48,92),7,.1); shp(sm([(fx*.8-rx*.74,hyy+14),(fx*.8,hyy+24),(fx*.8+rx*.74,hyy+14),(fx*.95+rx*.60,hyy+46),(fx,hyy+58),(fx*.95-rx*.60,hyy+46)]),(34,34,48),7,.1); shp(ell(fx*.8,hyy-46,24,26),(255,206,70),6,.2)
    if h=='chef': shp(sm([(-rx*.86,hyy+6),(-rx*1.14,hyy-90),(-rx*.62,hyy-150),(-rx*.1,hyy-132),(rx*.40,hyy-168),(rx*1.08,hyy-110),(rx*.86,hyy+6)]),(255,254,248),7.5,.16); shp(sm([(-rx*.92,hyy+20),(-rx*.90,hyy-26),(0,hyy-14),(rx*.90,hyy-26),(rx*.92,hyy+20),(0,hyy+34)]),(255,254,248),7,.12)
    if h=='pilot': shp(sm([(-rx*1.08,cy+34),(-rx*1.10,cy-ry*.60),(-rx*.52,cy-ry*1.12),(rx*.52,cy-ry*1.12),(rx*1.10,cy-ry*.60),(rx*1.08,cy+34),(rx*.86,cy+10),(fx+rx*.62,cy-ry*.50),(fx-rx*.62,cy-ry*.50),(-rx*.86,cy+10)]),(134,84,50),7.5,.14); line([(-rx*1.02,hyy-10),(rx*1.02,hyy-10)],26,(74,48,40)); [shp(ell(fx*.7+q*56,hyy-18,48,34),(170,226,240),9,.2,True) for q in(-1,1)]
    if h=='slouch': shp(sm([(-rx*.86,hyy),(-rx*.80,hyy-96),(-rx*.2,hyy-126),(rx*.3,hyy-112),(rx*.80,hyy-104),(rx*.86,hyy)]),(196,150,92),7.5,.14); shp(sm([(-rx*1.60,hyy-24),(-rx*.9,hyy-6),(0,hyy-14),(rx*.9,hyy-6),(rx*1.62,hyy-30),(rx*1.2,hyy+26),(0,hyy+34),(-rx*1.2,hyy+26)]),(206,160,100),7.5,.14)
    if callable(h): h(rx,ry,cy,hyy,fx,yaw,hc,t)
    if sweat:
        for i,(px,py) in enumerate(((-rx*1.24,-60),(rx*1.26,-90),(-rx*1.34,10))): u=(t*.9+i*.37)%1; yy=cy+py+56*u; q=sm([(px,yy-24),(px+16,yy+6),(px,yy+22),(px-16,yy+6)]); c.drawPath(q,P((150,216,246),255*(1-u))); c.drawPath(q,LN(5,a=255*(1-u)))
    c.restore()
    for q in ((-1,1) if not fa else (-fa,)): arm(q,HL if q<0 else HR,pl if q<0 else pr,al if q<0 else ar,hold_l if q<0 else hold_r)
    held and held(HL,HR); c.restore(); G.sun=sun0
def monkey(x,y,s,t,look=(0,0),mth='smile',pose='sit',flip=False,eyes=1.,hat=None,item=None,seed=0,up=0.,swing=0.):
    """little brown monkey. y = seat"""
    c=G.c; B=(150,96,62); C=(246,206,160); ph=t*3+seed; br=3*math.sin(ph); c.save(); c.translate(x,y); c.rotate(swing); c.scale(s*(-1 if flip else 1),s)
    if pose=='hang': c.translate(0,170); tube([(20,-190),(10,-250),(34,-330)],22,B,6)
    else: tube([(56,-14),(130,-20),(168,-84),(128,-128+8*math.sin(ph*.8)),(100,-92)],20,B,6)
    [tube([(q*38,-44),(q*84,-34),(q*66,-4)],30,B,6.5) for q in(-1,1)]; [shp(ell(q*72,0,30,15),C,5.5,.1) for q in(-1,1)]
    shp(sm([(-62,-20),(-60,-120),(0,-156),(60,-120),(62,-20),(0,2)]),B,7,.14); shp(sm([(-36,-22),(-34,-98),(0,-114),(34,-98),(36,-22),(0,-10)]),C,0,.08)
    if pose=='hang': arms=[((-50,-116),(-96,-170),(-60,-250)),((50,-116),(96,-90),(74,-40))]
    elif pose=='wave': w=20*math.sin(t*11); arms=[((-50,-116),(-92,-80),(-60,-44)),((50,-116),(108,-150),(112+w,-216))]
    elif pose=='hold': arms=[((-50,-116),(-84,-80),(-24,-70)),((50,-116),(84,-80),(24,-70))]
    elif pose=='shrug': arms=[((-50,-116),(-104,-96),(-128,-150)),((50,-116),(104,-96),(128,-150))]
    elif pose=='cover': arms=[((-50,-116),(-120,-150),(-46,-222)),((50,-116),(120,-150),(46,-222))]
    else: arms=[((-50,-116),(-92,-70),(-56,-30)),((50,-116),(92,-70),(56,-30))]
    if pose!='cover': [(tube(a,26,B,6),shp(ell(*a[-1],17,16),C,5.5,.1)) for a in arms]
    with at(0,-190+br,1,4*math.sin(ph*.6)):
        [shp(ell(q*104,-30,36,38),B,6.5,.12) for q in(-1,1)]; [G.c.drawOval(R(q*106-20,-52,40,44),P(C)) for q in(-1,1)]
        shp(sm([(-98,-20),(-76,-108),(-14,-136),(6,-160),(20,-134),(76,-108),(98,-20),(74,52),(0,70),(-74,52)]),B,7,.12); shp(sm([(-74,-20),(-58,-76),(-24,-80),(0,-58),(24,-80),(58,-76),(74,-20),(66,30),(40,58),(0,64),(-40,58),(-66,30)]),C,5,.08)
        bl=(ph*.3+seed*.4)%1.6<.09
        for q in(-1,1):
            if bl or eyes<.1: line([(q*32-17,-28),(q*32,-20),(q*32+17,-28)],7)
            else: p=ell(q*32,-28,21,25*eyes); c.drawPath(p,P((255,254,248))); c.save(); c.clipPath(p,True); c.drawCircle(q*32+look[0]*9,-28+look[1]*10,11,P((40,26,34))); c.drawCircle(q*32+look[0]*9-3,-32+look[1]*10,3.5,P((255,255,255))); c.restore(); ink(p,6)
            line([(q*32-18,-64-up*10+q*0),(q*32+18,-64-up*10)],8,(96,56,40))
        [c.drawCircle(q*7,2,4,P(IN)) for q in(-1,1)]
        if mth=='o': shp(ell(0,32,14,17),(128,34,46),6,0)
        elif mth=='grin': m=sm([(-42,18),(0,24),(42,16),(28,44),(0,52),(-28,44)]); c.drawPath(m,P((255,252,244))); line([(-36,30),(0,36),(36,29)],3.5); ink(m,6.5)
        elif mth=='flat': line([(-22,30),(22,31)],7)
        else: line([(-34,22),(0,38),(34,20)],7)
        if hat=='officer':
            with at(4,-104,.62,8): shp(sm([(-150,0),(-196,-60),(-110,-120),(0,-134),(110,-120),(196,-60),(150,0)]),(253,251,245),10,.16); shp(sm([(-150,16),(-152,-24),(0,-12),(152,-24),(150,16),(0,28)]),(36,48,92),9,.1); shp(sm([(-108,16),(0,26),(108,16),(90,48),(0,60),(-90,48)]),(34,34,48),9,.1); shp(ell(0,-44,24,26),(255,206,70),8,.2)
    if pose=='cover': [(tube(a,26,B,6),shp(ell(*a[-1],20,18),C,5.5,.1)) for a in arms]
    if item=='banana':
        with at(0,-78,1,-20): shp(sm([(-52,-20),(-30,14),(10,26),(50,6),(56,-14),(20,2),(-20,-8),(-44,-30)]),(255,216,70),6,.16)
    c.restore()
if __name__=='__main__':
    W,H=2100,1500; G.W,G.H=W,H; A,s,c=surf(W,H); G.c=c; c.clear(skia.Color(250,240,216))
    L=[('captain',dict(yaw=.55,mth='smirk',look=(.6,-.3),brow=-.5,hr=(210,-60),pr='point',ar=-20)),('pip',dict(yaw=-.5,mth='gasp',eyes=1.3,brow=.9,up=.8,sweat=True,hl=(-150,-110),hr=(110,-120))),('bosun',dict(yaw=.0,mth='grin',brow=-.4,hr=(150,-60),pr='thumb',ar=0)),('lanky',dict(yaw=.7,walk=.1,mth='flat',lean=6)),('stoker',dict(yaw=-.7,walk=.32,mth='teeth',lean=-8,run=True)),('cook',dict(yaw=.3,mth='big',eyes=1.2,up=1)),('pilot',dict(yaw=.2,mth='flat',eyes=.6)),('aussie',dict(yaw=-.4,mth='o',eyes=1.2)),('kid',dict(yaw=.4,mth='grin',eyes=1.1))]
    for i,(k,d) in enumerate(L): man(k,220+(i%5)*410,700+(i//5)*760,.66,1.3,**d)
    monkey(1800,1440,1.5,.5,(.5,0),'grin','wave'); monkey(1620,1100,1.2,.5,(-.5,0),'o','shrug',hat='officer'); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else 0
    im=wash(A[...,:3].copy()); cv2.imwrite('/tmp/cast.jpg',cv2.cvtColor(im,cv2.COLOR_RGB2BGR))
