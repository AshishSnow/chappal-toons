import sys,json,re,math,os,time; sys.path.insert(0,'/home/claude/turk'); from world import *
T_=json.load(open('/home/claude/ink/turk/vo.json')); W_=json.load(open('/home/claude/ink/turk/words.json')); K={k:(a,b) for k,a,b,_ in T_}; WD={}
for w,a,b,k in W_: WD.setdefault(k,[]).append((re.sub(r'\W','',w.lower()),a))
def at(k,w=None,o=0.,n=0):
    if w is None: return K[k][0]+o
    return [u for q,u in WD[k] if q.startswith(w)][n]+o
END=K['k17'][1]+1.35; FPS=12
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); lerp=lambda a,b,u:a+(b-a)*u
def sm(x): x=cl(x); return x*x*(3-2*x)
def eo(x): x=cl(x); return 1-(1-x)**3
def seg(t,a,b): return cl((t-a)/(b-a))
def back(x): x=cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def L3(a,b,u): return tuple(lerp(a[i],b[i],u) for i in range(len(a)))
FN=[0]; RN=random.Random()
def jit(n,k=1.): RN.seed(hash((n,FN[0]//1))&0xffff); return [RN.uniform(-1,1)*.0055*k for _ in range(3)]
def put(n,x=0,y=0,z=0,rot=0,tx=0,ty=0,s=1.,j=1.):
    """rot: deg, 0 looks at the camera side (-y). tx = lean forward, ty = lean sideways"""
    o=OB[n]; q=jit(n,j); o.rotation_mode='XYZ'; o.location=(x,y,z); o.rotation_euler=Euler((math.radians(-tx)+q[0],math.radians(ty)+q[1],0)).to_matrix().to_4x4().to_euler(); M_=Euler((0,0,math.radians(rot)+q[2])).to_matrix()@Euler((math.radians(tx)+q[0],math.radians(ty)+q[1],0)).to_matrix(); o.rotation_euler=M_.to_euler(); o.scale=(s,s,s)
def hop(t,a,d=.42,h=.5): u=(t-a)/d; return h*4*u*(1-u) if 0<u<1 else 0.
def hd(n,rz=0,rx=0,ry=0): o=OB[n+'.h']; q=jit(n+'h'); o.rotation_euler=(math.radians(rx)+q[0],math.radians(ry)+q[1],math.radians(rz)+q[2]); 
def cam(p,t,lens=38,f=2.,foc=None): c=OB['cam']; aim(c,p,t); cm.lens=lens; cm.dof.aperture_fstop=f*.10; cm.dof.focus_distance=(Vector(foc or t)-Vector(p)).length
def lights(key=900,kc=(1,.80,.58),kp=(-5.5,-7.5,9),rim=500,rc=(.55,.70,1),rp=(6,3.5,8),fill=70,fc=(.8,.85,1),cur=(.32,.03,.035),bk=900,bc=(1,.75,.5),bp=(0,2.5,9.5),bt=(0,8,4),world=.012,tgt=(0,0,2.5),inl=0):
    for n,e,c,p in(('key',key,kc,kp),('rim',rim,rc,rp),('fill',fill,fc,(1,-12,5))): o=OB[n]; aim(o,p,tgt); o.data.energy=e*(1+.02*math.sin(FN[0]*2.3+len(n))); o.data.color=c
    aim(OB['back'],bp,bt); OB['back'].data.energy=bk; OB['back'].data.color=bc; bcol('cur',cur); b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.5,.6,1,1); b.inputs[1].default_value=world; OB['inL'].data.energy=inl; OB['inL'].data.color=(1,.62,.28)
def cnd(n,e): f=1+.16*math.sin(FN[0]*1.9)+.08*math.sin(FN[0]*3.7); OB[n+'L'].data.energy=e*f; OB[n+'.f'].scale=(1,1,.9+.2*abs(math.sin(FN[0]*1.3)))
def minis(mv=None,tip=None,fly=None):
    for n in MN:
        o=bpy.data.objects.get(OB[n].name); i,j=o['i'],o['j']; p=sqp(i,j); o.rotation_euler=(0,0,0)
        if mv and n in mv: p=Vector(mv[n])
        o.location=p
        if tip and n in tip: a=tip[n]; o.rotation_euler=(0,a*1.5,0); o.location=p+Vector((0,0,.07*math.sin(min(1,a)*math.pi/2)))
        if fly is not None:
            RN.seed(hash(n)&0xffff); t0=.05+.30*(i/7); u=fly-t0
            if u>0: v=Vector((RN.uniform(1.5,5.5),RN.uniform(-5.5,-1.),RN.uniform(1.2,4.2))); q=p+v*u+Vector((0,0,-4.9*u*u)); q.z=max(q.z,-2.55); o.location=q; o.rotation_euler=(RN.uniform(-9,9)*u,RN.uniform(-9,9)*u,RN.uniform(-5,5)*u)
REST=dict(L=(-1.25,.62,BZ+.42),R=(1.25,.62,BZ+.42))
def wp(p): return OB['mc'].matrix_world@Vector((p[0],p[1]-.15,BZ+p[2]))
def rest(R=True,L=True,up=0):
    bpy.context.view_layer.update(); mw=OB['mc'].matrix_world
    R and arm_to('R',mw@Vector((REST['R'][0],REST['R'][1],REST['R'][2]+up))); L and arm_to('L',mw@Vector(REST['L']))
def carry(n,a,b,u,hh=.34,lift=.45):
    """right hand takes mini n from square point a to b. returns its position"""
    bpy.context.view_layer.update(); mw=OB['mc'].matrix_world; r=Vector((REST['R'][0],REST['R'][1]+.15,REST['R'][2]-BZ)); a,b=Vector(a),Vector(b); up=Vector((0,.05,hh+.40))
    if u<.28: q=sm(u/.28); w=r.lerp(a+up,q)+Vector((0,0,.5*math.sin(math.pi*q))); p=a
    elif u<.74: q=sm((u-.28)/.46); p=a.lerp(b,q)+Vector((0,0,lift*math.sin(math.pi*q))); w=p+up
    else: q=sm((u-.74)/.26); p=b; w=(b+up).lerp(r,q)+Vector((0,0,.4*math.sin(math.pi*q)))
    arm_to('R',wp(w)); return p
def tk(look=(0,0),lid=.55,brow=0.,rz=0,rx=0,ry=0):
    o=OB['tk.h']; q=jit('tkh'); o.rotation_euler=(math.radians(rx)+q[0],math.radians(ry)+q[1],math.radians(rz)+q[2])
    for s in(-1,1): OB[f'tk.p{s}'].location=(s*.27+look[0]*.07,-.715+abs(look[0])*.015,.10+look[1]*.07); l=OB[f'tk.l{s}']; l.scale=(1.06,.66,1.08); l.rotation_euler=(math.radians(lerp(-62,22,lid)),0,0); OB[f'tk.b{s}'].rotation_euler=(0,-s*(.18+brow*.35),0)
def doors(a=0,b=0,c=0,d=0): OB['d1'].rotation_euler=(0,0,-math.radians(a)); OB['d2'].rotation_euler=(0,0,-math.radians(b)); OB['d3'].rotation_euler=(0,0,math.radians(c)); OB['drawer'].location.y=-CY-.02-d
def gears(t): 
    for n,_,_,sp,_ in G_: OB[n].rotation_euler=(0,t*sp*1.6,0)
MC=['mc']+['tk.'+a+s for a in('u','f','hd') for s in 'LR']
def vis(roots,hide=()):
    R_=set(roots); H=set(hide)
    for o in sc.objects:
        p=o; ok=False; hid=False
        while p is not None:
            nm=p.name; hid|=nm in HID and HID[nm] in H
            if p.parent is None: ok=INV.get(p.name) in R_ or p.name=='curt' or (p.type=='MESH' and p.name.startswith('b'))
            p=p.parent
        o.hide_render=not((ok and not hid) or o.type=='CAMERA' or (o.type=='LIGHT' and (o.parent is None or (ok and not hid))))
INV={o.name:n for n,o in OB.items()}; HID={OB[n].name:n for n in OB}
INSIDE=('op','seat','peg')+tuple(INV[m.name] for m in MAGS)
SH=[]
def shot(a):
    def d(f): SH.append((a,f)); return f
    return d
# ============================================================ shots
def nap_on(t,z=0,rot=-44,tx=0,ty=0,look=(-.6,-.3),brow=0.,up=0.,x=2.72,y=-.95): put('stool',x,y,0,j=.2); put('nap',x,y,1.72+z,rot,tx,ty); face('nap',look,brow,up); hd('nap')
@shot(0)
def s1(t,T):
    vis(MC+['nap','stool'],INSIDE); doors(); b=at('k1','beats',-.1); put('mc'); u=seg(t,.0,.95); p=None
    a_,b_=sqp(3,4),sqp(2,1); p=carry('w',a_,b_,cl(.34+u*.66)); tip=eo(seg(t,b,b+.35)); minis({'wP34':p,'bP23':(9,9,-9) if False else sqp(1,2)},{'bK50':tip}); rest(R=False)
    tk((.5,-.6) if t<b else (.7,.0),.42,.3,12,-8); nap_on(t,hop(t,b+.08,.4,.55),ty=6*math.sin(t*9)*(t>b),brow=-.3 if t<b else .9,up=0 if t<b else 1.,look=(-.5,-.5) if t<b+.3 else (-.1,.1))
    v=sm(t/2.2); lights(1000,cur=(.42,.03,.03),bk=1500,bc=(1,.5,.25)); cam((-.5+.8*v,-10.4+.5*v,3.6),(1.0,.2,3.4),37,2.2,(1.3,-.3,3.4))
@shot(at('k2',None,-.08))
def s2(t,T):
    h=at('k2','how',-.1)-S0(); c=at('k2','computers',-.15)-S0(); p=at('k2','telephones',-.15)-S0(); q=t>=h
    vis(['nap','thow' if q else 't1809']); put('thow' if q else 't1809',.0,-1.6,lerp(6.5,2.95,back((t-h)/.35) if q else back((t+.2)/.35)),7*math.sin(t*1.6),ty=2.5*math.sin(t*2.1))
    lk=(0,0) if t<c-.2 else ((-.9,.1) if t<c+.5 else ((.9,.1) if t<p+.5 else (0,.9))); put('nap',0,-2.6,hop(t,c,.35,.25)+hop(t,p,.35,.25)+hop(t,h,.4,.6),0,ty=7*math.sin(t*3)); face('nap',lk,.5 if not q else .9,.5 if not q else 1.); hd('nap',lk[0]*24,0,lk[0]*5)
    lights(900,cur=(.05,.16,.42),bk=1700,bc=(.4,.65,1),tgt=(0,-1,1.5)); cam((-.3+.6*sm(t/5),-10.6+.9*sm(t/5),2.5),(.0,-1.6,2.55),37,1.6,(0,-2.9,2.2))
    if c<=t<p-.25: put('nap',0,-2.6,hop(t,c,.35,.25),0); face('nap',(-.9 if t<c+.45 else .9,.05),.5,.6); hd('nap',-26 if t<c+.45 else 26); cam((-1.5,-7.3,1.25),(.0,-2.6,2.05),44,1.6,(0,-3.0,1.9)); INS.append(T)
@shot(at('k3',None,-.08))
def s3(t,T):
    m=at('k3','tell',-.1)-S0(); r=at('k3','seventeen',-.15)-S0() if any(w.startswith('seventeen') for w,_ in WD['k3']) else at('k3','1770',-.15)-S0(); k=eo(seg(t,r,r+.9)); z_=sm(seg(t,r-.1,r+1.1))
    vis(['emp','inv']+(MC if t>r-.05 else []),INSIDE); put('emp',-1.25,-2.6+.5*z_,0,38,ty=2*math.sin(t*2)); face('emp',(.7,-.2) if t<r+.3 else (.9,.3),-.5 if t<r else .8,0 if t<r else 1); hd('emp',10*z_)
    bow=18*math.sin(math.pi*seg(t,.5,1.3)); w=hop(t,m,.3,.22)+hop(t,m+.45,.3,.22)+hop(t,m+1.3,.3,.3); put('inv',1.25+.75*z_,-2.9,w,-38-20*z_,tx=bow,ty=4*math.sin(t*6)*(w>0)); face('inv',(-.7,.2),.2,.8 if t>m else .2); hd('inv')
    if t>r-.05: put('mc',lerp(9,.35,k),2.2,0,-6,ty=3*(1-k)); doors(); minis(); rest(); tk((0,0),.95,0,0,8)
    lights(950,cur=(.02,.24,.12),bk=1600,bc=(.5,1,.6),tgt=(0,-1,2)); cam((.2-.2*z_,-10.4-2.0*z_,2.9+1.2*z_),(.0+.1*z_,-1.4*(1-z_),1.9+1.15*z_),37,2.,(0,-2.6+1.5*z_,2))
    ti=at('k3','inventor',-.2)-S0(); te=at('k3','empress',-.1)-S0(); ta=at('k3','and',-.1)-S0()
    if ti<=t<te: put('inv',1.25,-2.9,hop(t,ti+.15,.3,.2),-30,ty=5*math.sin(t*6)); face('inv',(-.6,.3),.3,.9); cam((.2,-6.9,2.35),(1.15,-2.8,1.92),46,1.7,(1.2,-3.3,2.)); INS.append(T)
    elif te<=t<ta: v=seg(t,te+1.2,te+1.5); put('emp',-1.25,-2.6,0,26,ty=-4*v); face('emp',(.8,-.4) if v<.5 else (0,0),-.7*(1-v)+.2*v,.1+.9*v); hd('emp',0,0,9*v); cam((-.7,-6.9,2.75),(-1.2,-2.6,2.62),46,1.7,(-1.2,-3.1,2.5)); INS.append(T)
@shot(at('k4',None,-.08))
def s4(t,T):
    d=K['k4'][1]-K['k4'][0]; b=at('k4','behind',-.1)-S0(); vis(MC,INSIDE); doors(); put('mc'); minis(); rest(); u=sm(t/(d*.55)); v=sm(seg(t,b,d+.2)); op=eo(seg(t,d*.35,d*.35+.3)); tk((0,.0),lerp(1.,.30,op),.25*op,lerp(-14,0,u),lerp(10,0,u))
    lights(800,kp=(-4,-6,8.5),cur=(.35,.20,.02),bk=1400,bc=(1,.75,.25),tgt=(0,0,3.5)); cam((.9-.7*u,lerp(-6.4,-11.3,v),lerp(5.6,4.3,v)),(0,.6*(1-v),lerp(5.35,3.35,v)),40,2.2,(0,.5-1.6*v,4.5-1.5*v))
@shot(at('k5',None,-.08))
def s5(t,T):
    o=at('k5','opens',-.1)-S0(); h=at('k5','holds',-.15)-S0(); g=at('k5','gears',-.3)-S0(); n=at('k5','nothing',-.15)-S0(); vis(MC+['inv','chand'],INSIDE); put('mc'); minis(); rest(); tk((0,-.6),.5); gears(t); doors(112*back(seg(t,o,o+.5)),82*back(seg(t,o+.3,o+.8)),112*back(seg(t,o+.5,o+1.)))
    z=sm(seg(t,g-.3,g+.45))*(1-sm(seg(t,n,n+.55))); w=sm(seg(t,n,n+.55)); cx=lerp(3.0,lerp(-1.3,1.0,w),sm(seg(t,h,h+.6))); cp=(cx,-1.75,lerp(1.2,1.25,0)); put('chand',*cp,s=1.25,j=2); cnd('chand',90); put('inv',3.0-.35*0,-1.6,hop(t,h,.35,.2),-62,ty=-3); face('inv',(-.9,-.2),0,.5); hd('inv')
    lights(520,cur=(.02,.24,.12),bk=1200,bc=(.5,1,.6),fill=45,inl=14); cam((.35-1.5*z+.2*w,lerp(-11.2,-7.2,z)+.0,lerp(3.3,2.2,z)),(lerp(.5,-1.1,z),0,lerp(2.55,1.7,z)),38,2.,(0,-1.,1.7))
@shot(at('k6',None,-.08))
def s6(t,T):
    w=[u for q,u in WD['k6'] if q.startswith('win')]; w=(w[0] if w else K['k6'][1]-.5)-.15-S0(); vis(MC,INSIDE); doors(); put('mc'); u=seg(t,.0,w+.05); p=carry('q',sqp(3,7),sqp(5,2),u,.5,.7); minis({'wQ37':p},{'bK50':eo(seg(t,w,w+.4))}); rest(R=False); tk((.3,-.9),.30,.5,4,-22)
    lights(900,kp=(-4.5,-5,8.5),cur=(.05,.14,.36),bk=900,bc=(.5,.7,1),tgt=(0,0,2.8)); v=sm(t/2.8); cam((lerp(1.5,1.1,v),lerp(-4.3,-3.5,v),lerp(6.0,5.4,v)),(.22,-.05,3.05),30,1.6,(.3,-.6,3.0))
@shot(at('k7',None,-.08))
def s7(t,T):
    b=at('k7','beats',-.05)-S0(); vis(MC+['fra','stool'],INSIDE); doors(); put('mc'); minis(None,{'bK50':eo(seg(t,b,b+.3))}); u=seg(t,.0,b); p=carry('q',sqp(5,7),sqp(5,1),u,.45); OB['wB57'].location=p; rest(R=False); tk((.6,-.2),.35,.3,14)
    f=seg(t,b+.15,b+.75); fa=-88*(f*f); put('stool',2.80,-.90,0,j=.2); put('fra',2.80,-.90+1.1*f,1.72-1.72*max(0,f-.35)/.65+hop(t,b,.3,.3)*(f<=0),-48 if f<=0 else -30,tx=fa,ty=0); face('fra',(-.6,-.3) if t<b else (0,.5),.4 if t<b else .9,.4 if t<b else 1.); hd('fra')
    lights(950,cur=(.04,.15,.45),bk=1700,bc=(.45,.7,1)); cam((.5+.7*sm(t/3.3),-11.6,4.3),(1.05,.2,3.35),40,2.2,(1.5,-.4,3.4))
@shot(at('k8',None,-.08))
def s8(t,T):
    s=at('k8','sits',-.1)-S0(); c=at('k8','and',-.05)-S0(); vis(MC+['nap','stool'],INSIDE); doors(); put('mc'); rest()
    if t<c:
        minis(); u=sm(seg(t,0,s+.1)); z=1.72*sm(seg(t,s-.25,s+.05))+hop(t,0,.35,.35)+hop(t,s-.35,.45,.9); put('stool',2.80,-.90,0,j=.2); put('nap',lerp(5.6,2.80,u),lerp(-1.7,-.90,u),z,-48); face('nap',(-.5,0),-.6,0); hd('nap'); tk((.8,-.3),.4,.2,16); lights(1000,cur=(.42,.03,.03),bk=1500,bc=(1,.5,.25)); cam((.4,-11.4,4.3),(1.15,.2,3.35),40,2.2,(1.5,-.4,3.4))
    else:
        v=t-c; n='bP44' if False else 'bP23'; e=sm(seg(v,.75,1.25)); minis({'bP23':Vector(sqp(2,3)).lerp(sqp(5,5),e)}); lk=-1 if v<.3 else (1 if v<.6 else -.5); put('stool',2.80,-.90,0,j=.2); put('nap',2.62,-.95,1.72,-20,tx=6,ty=-9*sm(seg(v,.5,.9))); face('nap',(lk,-.1 if v<.6 else -.8),-.9,.2); hd('nap',lk*16); tk((.9,0),.3); lights(900,kp=(-3,-8,7),cur=(.42,.03,.03),bk=1500,bc=(1,.5,.25),tgt=(2.5,-.5,3.5)); cam((2.0,-6.9,4.0),(2.45,-.6,3.42),46,1.8,(2.85,-1.,3.5))
@shot(at('k9',None,-.08))
def s9(t,T):
    """he moves it. the machine moves it back. faster each time"""
    vis(MC+['nap','stool'],INSIDE); doors(); put('mc'); A,B=sqp(2,3),sqp(5,5); a1=at('k9','again',-.25)-S0(); a2=at('k9','again',-.2,1)-S0(); mv=at('k9','machine',-.15)-S0(); e=K['k10'][0]-.08-S0(); R=[(.05,.55,mv,mv+1.0),(a1-.05,a1+.22,a1+.25,a1+.72) if a2-a1>.9 else (a1-.3,a1-.05,a1-.03,a2-.25),(a2-.18,a2+.05,a2+.08,e)]; p=A; busy=False
    for x0,x1,m0,m1 in R:
        if x0<=t<x1: p=A.lerp(B,sm((t-x0)/(x1-x0)))
        elif x1<=t<m0: p=B
        elif m0<=t<m1: p=carry('q',B,A,(t-m0)/(m1-m0),.28,.4); busy=True
    minis({'bP23':p}); rest(R=not busy); tk((.1,-.9) if busy else (.9,.1),.35,.7,0,-16); nap_on(t,0,look=(-.6,-.9) if not busy else (0,.5),brow=-.8 if not busy else .5,up=.3,ty=-4)
    lights(950,kp=(-4,-6,8.5),cur=(.42,.03,.03),bk=1300,bc=(1,.5,.25),tgt=(.5,0,2.8)); v=sm(t/4.5); cam((-.9+.5*v,-5.9+.5*v,5.5),(.85,.0,3.35),30,1.8,(.6,-.5,3.1))
    so=at('k9','so',-.05)-S0(); se=at('k9','again',-.3)-S0()
    if so<=t<se+.05: put('nap',2.60,-.95,1.72,-10,tx=4,ty=-7); face('nap',(-1,-.2) if t<so+.35 else (.9,.0),-.9,.1); hd('nap',-12 if t<so+.35 else 14); cam((1.7,-6.6,3.9),(2.40,-.8,3.45),46,1.8,(2.7,-1.3,3.5)); INS.append(T)
@shot(at('k10',None,-.08))
def s10(t,T):
    w=at('k10','wipes',-.05)-S0(); vis(MC+['nap','stool'],INSIDE); doors(); put('mc'); u=seg(t,w-.05,w+.38); bpy.context.view_layer.update()
    if t<w-.05: q=sm(t/max(.05,w-.05)); W=Vector((1.25,.62,BZ+.42)).lerp(Vector((-1.35,-.05,BZ+.75)),q)
    else: q=eo(u); W=Vector((-1.35,-.05,BZ+.60)).lerp(Vector((1.75,-.35,BZ+.62)),q)+Vector((0,-.3*math.sin(math.pi*q),0))
    arm_to('R',W); rest(R=False); minis(fly=max(0,t-w)); h=seg(t,w+.15,w+.5); tk((.9,.0),.18,1.,20,-6); nap_on(t,hop(t,w+.2,.5,.5),tx=-14*h,ty=5*math.sin(t*14)*(t>w+.3)*math.exp(-2*(t-w)),look=(-.3,0),brow=.9*h,up=h)
    lights(1050,cur=(.50,.03,.02),bk=1900,bc=(1,.42,.18)); sh=.10*math.exp(-5*max(0,t-w))*math.sin(t*60)*(t>w); cam((.2+sh,-11.0+.8*sm(t/2.5),4.5+sh),(1.0,.2,3.4),39,2.4,(1.,-.5,3.4))
@shot(at('k11',None,-.08))
def s11(t,T):
    m=at('k11','magnets',-.25)-S0(); c=at('k11','child',-.3)-S0(); g=at('k11','evil',-.3)-S0(); k=0 if t<c else 1 if t<g else 2; vis(MC+[('mag','kid','gho')[k]],INSIDE); doors(); put('mc',0,1.6); minis(); rest(); tk((0,-.4) if k<2 else (0,.9),.4 if k<2 else .05,0,0)
    if k==0: u=back(seg(t,m,m+.35)); put('mag',0,-1.7,lerp(8,.55,u),8*math.sin(t*2),ty=6*math.sin(t*7)*(1-u)); lights(950,cur=(.04,.16,.46),bk=1800,bc=(.4,.65,1),tgt=(0,-1,2))
    elif k==1: put('kid',.1,-2.2,hop(t,c,.35,.7)+hop(t,c+.38,.35,.55)+hop(t,c+.76,.35,.4),8*math.sin(t*5)); face('kid',(0,.2),.3,1.); hd('kid',0,0,10*math.sin(t*6)); lights(950,cur=(.55,.26,.02),bk=1800,bc=(1,.8,.3),tgt=(0,-1,2))
    else: u=eo(seg(t,g,g+.5)); put('gho',.1*math.sin(t*5),-1.5,-2.4+u*2.9+.12*math.sin(t*4),10*math.sin(t*3),ty=6*math.sin(t*4)); lights(420,kc=(.7,.75,1),cur=(.20,.04,.36),bk=1800,bc=(.75,.4,1),tgt=(0,-1,2))
    cam((0,-10.6,2.9),(0,-.5,2.7 if k!=1 else 2.5),37,1.8,(0,-2,1.9))
def man(t,x=.75,look=(0,0),brow=.2,up=.4,rot=0,cn=55,tx=0,ty=0,hz=0,hx=0,z=.68): put('op',x,.15,z,rot,tx,ty,s=.70); face('op',look,brow,up); hd('op',hz,hx); OB['seat'].location.x=x; cnd('cin',cn)
@shot(at('k12',None,-.08))
def s12(t,T):
    """the front falls off"""
    g=at('k12','guy',-.16)-S0(); u=seg(t,g,g+.4); f=u*u; vis(MC+(['op'] if t>g-.05 else []),('gears','div') if t>g-.05 else INSIDE+('div',)); put('mc'); minis(); rest(); tk((0,-.9) if t>g+.2 else (0,0),.3,.6 if t>g else 0,0,-12 if t>g+.2 else 0); doors()
    for n in('d1','d2','d3','drawer'): o=OB[n]; o.location.y=-CY-.02-2.3*f; o.location.z=(1.72 if n!='drawer' else .62)*(1-f)+.08*f-.0; o.rotation_euler=(math.radians(-90*f),0,0)
    OB['fm'].hide_render=OB['rail'].hide_render=t>g
    if t>g-.05: man(t,.55,(0,.05) if t<g+.9 else (0,-.0),.6,1.,cn=70,hz=0)
    lights(lerp(800,420,u),cur=(.30,.16,.02),bk=1100,bc=(1,.7,.25),fill=50,inl=26*u); v=eo(seg(t,g,g+.6)); cam((.2+.25*v,lerp(-10.2,-7.4,v),lerp(3.2,2.3,v)),(lerp(.1,.45,v),0,lerp(2.9,1.85,v)),38,2.,(.4,-.6,1.8))
    OB['fm'].hide_render=OB['rail'].hide_render=(t>g)
def front_reset():
    for n,x,z in(('d1',-2.0,1.72),('d2',-.67,1.72),('d3',2.0,1.72),('drawer',0,.62)): OB[n].location=(x,-CY-.02,z); OB[n].rotation_euler=(0,0,0)
@shot(at('k13',None,-.08))
def s13(t,T):
    d=at('k13','when',-.05)-S0(); s=at('k13','slides',-.12)-S0(); l=at('k13','lights',-.15)-S0(); m=at('k13','watches',-.15)-S0(); vis(MC+['op'],('d2','d3','drawer','fm','div')+(('peg',) if t<l else ())); OB['rail'].hide_render=True; put('mc'); gears(t); doors(105*sm(seg(t,d+.25,d+.75))*(1-sm(seg(t,l-.5,l-.1)))); k=sm(seg(t,s,s+.45)); x=lerp(-.25,1.25,k); lit=t>l+.1
    bpy.context.view_layer.update(); up=sm(seg(t,m,m+.5)); i=0
    for q,mm in enumerate(MAGS): mm.rotation_euler=(.35*math.sin(t*9+q*1.7)*up*(1 if q%3==0 else .25),.35*math.cos(t*8+q)*up*(1 if q%3==0 else .25),0)
    man(t,x,(0,0) if t<d else ((-.9,0) if t<s+.5 else ((-.3,-.7) if t<m else (.3*math.sin(t*4),1.))),.4,.8 if t<s+.5 else .4,ty=14*math.sin(math.pi*k),cn=75 if lit else .01,hx=-22*up,rot=8); OB['cin.f'].scale=(1,1,1) if lit else (.01,.01,.01); tk((0,-.9),.4); minis(); p=carry('q',sqp(5,7),sqp(5,3),cl((t-m)/1.8)) if t>m else None; 
    if p is not None: OB['wB57'].location=p
    rest(R=p is None); lights(430,cur=(.30,.16,.02),bk=900,bc=(1,.7,.25),fill=65,inl=16 if not lit else 22); v=sm(seg(t,m-.2,m+.8)); cam((lerp(.1,.75,v),lerp(-8.4,-7.6,v),lerp(2.6,2.35,v)),(lerp(.05,.5,v),0,lerp(1.95,2.45,v)),lerp(38,38,v),2.2,(.3,-.3,1.8))
    if s-.02<=t<l-.35: cam((lerp(-.3,1.0,k),-5.3,2.0),(lerp(-.1,1.05,k),0,1.72),40,1.8,(x,-.3,1.8)); INS.append(T)
@shot(at('k14',None,-.08))
def s14(t,T):
    vis(MC+['op'],('d1','d2','d3','drawer','fm','div','gears')); OB['rail'].hide_render=True; put('mc'); minis(); rest(); man(t,.55,(0,0) if t<1.1 else (.6,.9),.95,1.,rot=6,cn=60,hz=5*math.sin(t*3),ty=3*math.sin(t*5)); lights(300,cur=(.30,.16,.02),bk=700,fill=60,inl=20); cam((.55,-4.9,2.1),(.66,0,1.78),40,1.8,(.55,-.35,1.9))
@shot(at('k15',None,-.08))
def s15(t,T):
    n=at('k15b',None,-.05)-S0(); r=at('k15','right',-.1)-S0(); C=[f'c{i}' for i in range(7)]; z=sm(seg(t,n-.35,n+.45)); vis(MC+C+['op'],('seat','peg','div','gears')+INSIDE[3:]); put('mc',0,1.2); minis(); rest(up=.25*abs(math.sin(t*4))); tk((.5*math.sin(t*2),-.3),.4,.2,10*math.sin(t*2)); q=eo(seg(t,n+.15,n+.45)); doors(0,0,-0); OB['d2'].rotation_euler=(0,0,-math.radians(84*q)); P_=[(-2.55,-1.5,52),(-1.75,-2.9,34),(2.65,-1.6,-52),(1.85,-3.0,-36),(-3.3,-.1,60),(3.4,-.2,-60),(0,0,0)]
    for i,c in enumerate(C[:6]): x,y,ro=P_[i]; x+=(2.0 if x>0 else -2.0)*z*.5; put(c,x,y,hop((t+i*.17)%.62,.0,.5,.32)*(1-z),ro+(0 if t<r else 10*(1 if x<0 else -1)),ty=4*math.sin(t*6+i)); face(c,(.6 if x<0 else -.6,.5 if t<r else 0),.3,.8); hd(c)
    put('c6',30,30); man(t,.02,(-.1,.0),.3,.6,cn=40,z=.68); OB['op'].location.y=.62
    lights(950*(1-.45*z),cur=(.34,.05,.30),bk=1800,bc=(1,.5,.9),tgt=(0,-.5,2),inl=10*z); cam((.0,lerp(-12.4,-6.6,z),lerp(3.9,2.3,z)),(0,0,lerp(3.0,2.05,z)),37,2.2,(0,-1.6+1.2*z,2.2))
def flames(t,k,pts):
    for i,n in enumerate(FL):
        x,y,z,s=pts[i%len(pts)]; x+=.25*math.sin(i*7.1); f=.75+.25*math.sin(FN[0]*2.1+i*2.4)+.12*math.sin(FN[0]*3.3+i); o=OB[n]; o.location=(x,y+.2*math.sin(i*3.),z); q=s*k; o.scale=(q*(.9+.1*math.sin(FN[0]*1.7+i)),q*.9,max(.001,q*f*1.25)); o.rotation_euler=(.10*math.sin(FN[0]*1.3+i),.16*math.sin(FN[0]*1.1+i*1.9),i)
FP=[(-3.1+i*.62,2.9+.3*(i%2),0,2.3+.5*(i%3)) for i in range(11)]+[(-3.0,.6,0,1.9),(3.1,.5,0,2.0),(-2.7,-.6,0,1.2),(2.8,-.5,0,1.3),(-3.6,1.6,0,2.4),(3.7,1.7,0,2.5),(-1.6,-1.9,0,.55),(1.5,-2.0,0,.6),(.1,-2.1,0,.42)]
@shot(at('k16',None,-.08))
def s16(t,T):
    f=at('k16','fire',-.35)-S0(); th=at('k16','swears',-.1)-S0(); k=back(seg(t,f,f+.5))*.95; vis(MC+(FL[:20] if t>f else []),INSIDE); doors(); put('mc'); minis(); rest(); u=sm(seg(t,th-.2,th+2.)); tk((0,-.3),lerp(.75,.45,u),.0,-10*(1-u),8*(1-u)); t>f and flames(t,k,FP); g=seg(t,f,f+.4)*(1+.16*math.sin(FN[0]*1.9)+.1*math.sin(FN[0]*3.1)); lights(lerp(500,260,cl(g)),cur=(.10+.34*cl(g),.05,.04),bk=500+2400*g,bc=(1,.34,.06),rim=300+900*g,rc=(1,.40,.10),fill=30+110*g,fc=(1,.5,.2)); cam((.0,lerp(-12.2,-7.4,u),lerp(3.9,5.1,u)),(0,.4*u,lerp(3.1,4.95,u)),38,2.2,(0,.2,4))
@shot(at('k17',None,-.30))
def s17(t,T):
    a=at('k17')-S0(); e=K['k17'][1]-S0(); vis(MC+FL[:11],INSIDE); doors(); put('mc'); rest(); o=eo(seg(t,a-.12,a+.05)); off=seg(t,e+.45,e+.75); tk((0,0),lerp(.45,-.05,o)+1.1*sm(seg(t,e+.3,e+.55)),.3,0,-4*o,7*o); minis(); flames(t,.95*(1-off)+.001,FP); g=(1+.16*math.sin(FN[0]*1.9)+.1*math.sin(FN[0]*3.1))*(1-off); lights(240*(1-off)+14*off,cur=(.44,.05,.04),bk=2900*g,bc=(1,.34,.06),rim=1200*g+25*off,rc=(1,.40,.10) if off<.9 else (.5,.6,1),fill=150*g,fc=(1,.5,.2)); cam((0,-7.1+.35*sm(t/2),5.15),(0,.4,5.0),44,2.2,(0,.6,5.2))
SH.sort(key=lambda q:q[0])
def S0(): return CUR[0]
INS=[]; CUR=[0.]; cy.max_bounces=1; cy.diffuse_bounces=1; cy.glossy_bounces=1; cy.denoising_quality='BALANCED'; cy.denoising_prefilter='FAST'
def draw(T,path,w,h,spp):
    FN[0]=int(round(T*FPS)); i=max(j for j,q in enumerate(SH) if q[0]<=T+1e-6); CUR[0]=SH[i][0]; front_reset()
    for n in('fm','rail'): OB[n].hide_render=False
    for n in OB:
        if n.startswith('m') and len(n)==3 and n[1:].isdigit(): OB[n].rotation_euler=(0,0,0)
    SH[i][1](T-SH[i][0],T); r.resolution_x,r.resolution_y=w,h; cy.samples=spp; r.filepath=path; bpy.ops.render.render(write_still=True); return SH[i][1].__name__
if __name__=='__main__' and sys.argv[1]=='ins':
    import types; L=[]; rr=bpy.ops.render.render
    for i in range(int(END*FPS)):
        T=i/FPS; j=max(q for q,z in enumerate(SH) if z[0]<=T+1e-6)
        if SH[j][1].__name__ not in('s2','s3','s9','s13'): continue
        FN[0]=i; CUR[0]=SH[j][0]; front_reset(); n=len(INS); SH[j][1](T-SH[j][0],T)
        if len(INS)>n: L.append(i)
    print('INS',len(L),L)
    if sys.argv[2]=='test':
        import cv2,numpy as np; I=[]
        for i in L[::max(1,len(L)//14)]: draw(i/FPS,'/tmp/_i.jpg',270,480,4); I.append(cv2.imread('/tmp/_i.jpg'))
        cv2.imwrite('/tmp/ins.jpg',np.hstack(I[:15]))
    else:
        os.makedirs('/home/claude/turk/ins',exist_ok=True)
        for i in L:
            p=f'/home/claude/turk/ins/{i:04d}.jpg'
            if not os.path.exists(p): draw(i/FPS,p,648,1152,4)
    sys.exit()
if __name__=='__main__':
    a=sys.argv
    if a[1]=='len': print(END,int(END*FPS),[(f.__name__,round(x,2)) for x,f in SH])
    elif a[1]=='test':
        import cv2,numpy as np; I=[]; only=a[3:] if len(a)>3 else None
        for j,(x,f) in enumerate(SH):
            if only and f.__name__ not in only: continue
            e=SH[j+1][0] if j+1<len(SH) else END
            for q in (.04,.36,.68,.95): n=draw(round((x+(e-x)*q)*FPS)/FPS+1e-4,'/tmp/_t.jpg',270,480,4); I.append(cv2.imread('/tmp/_t.jpg')); cv2.putText(I[-1],f'{n} {x+(e-x)*q:.1f}',(4,14),0,.45,(255,255,255),1)
        while len(I)%8: I.append(I[0]*0)
        cv2.imwrite(a[2],np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]))
    else:
        i0,i1=int(a[2]),int(a[3]); os.makedirs('/home/claude/turk/fr',exist_ok=True)
        for i in range(i0,min(i1,int(END*FPS))):
            p=f'/home/claude/turk/fr/{i:04d}.jpg'
            if not os.path.exists(p): t=time.time(); draw(i/FPS,p+'.tmp.jpg',int(a[4]),int(a[5]),int(a[6])); os.rename(p+'.tmp.jpg',p); i%20==0 and print('F',i,round(time.time()-t,1),flush=True)
