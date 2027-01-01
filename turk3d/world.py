"""wooden chess-piece theatre in Blender (Cycles CPU)"""
import bpy,math,random
from mathutils import Vector,Euler
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
OB={}; 
def link(o,par=None):
    sc.collection.objects.link(o)
    if par: o.parent=par
    return o
def mat(n,c,r=.38,coat=.35,metal=0,emit=0,grain=0,gk=.52):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs; I['Base Color'].default_value=(*c,1); I['Roughness'].default_value=r; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.15; I['Metallic'].default_value=metal
    if emit: I['Emission Color'].default_value=(*c,1); I['Emission Strength'].default_value=emit
    if grain:
        t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,9,1.1) if grain==1 else (1.1,9,9); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=7; nz.inputs['Distortion'].default_value=1.2; rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.34; rp.color_ramp.elements[1].position=.66; rp.color_ramp.elements[0].color=(*[x*gk for x in c],1); rp.color_ramp.elements[1].color=(*[min(1,x*1.25) for x in c],1)
        nt.links.new(t.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs['Vector']); nt.links.new(nz.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],I['Base Color']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    return m
M=dict(oak=mat('oak',(.62,.36,.16),grain=1),lwood=mat('lwood',(.80,.50,.26),grain=1,gk=.80),dwood=mat('dwood',(.10,.045,.022),.3,.6,grain=1),wal=mat('wal',(.30,.125,.05),.34,.5,grain=2),skin=mat('skin',(.90,.55,.33),.42,.3,grain=1,gk=.86),teal=mat('teal',(.012,.20,.24),.42,.4),fur=mat('fur',(.34,.17,.07),.8,0),ivory=mat('ivory',(.93,.84,.66),.4,.3),navy=mat('navy',(.03,.07,.26),.4,.4),white=mat('white',(.92,.90,.84),.5,.2),black=mat('black',(.012,.011,.016),.3,.5),gold=mat('gold',(.95,.62,.18),.25,.3,1),brass=mat('brass',(.86,.52,.16),.28,.2,1),red=mat('red',(.66,.035,.03),.4,.4),green=mat('green',(.03,.26,.15),.4,.4),purple=mat('purple',(.30,.06,.36),.4,.4),blue=mat('blue',(.06,.24,.58),.4,.4),orange=mat('orange',(.90,.28,.05),.4,.4),pink=mat('pink',(.92,.34,.42),.4,.4),brown=mat('brown',(.20,.085,.04),.45,.3),grey=mat('grey',(.55,.53,.50),.6,.1),steel=mat('steel',(.7,.72,.76),.25,.2,1),eyew=mat('eyew',(.96,.95,.92),.18,.8),flame=mat('flame',(1,.52,.12),emit=9),flameo=mat('flameo',(1,.045,.0),emit=.62),flamey=mat('flamey',(1,.17,.0),emit=.95),ghost=mat('ghost',(.80,.88,1.),.6,.1,emit=.35),cur=mat('cur',(.3,.02,.03),.85,0),fl1=mat('fl1',(.82,.66,.44),.22,.5,grain=2),fl2=mat('fl2',(.07,.035,.022),.18,.6,grain=2),letter=mat('letter',(.96,.80,.50),.35,.4,grain=2),lid=mat('lid',(.80,.46,.27),.45,.2))
def mesh(n,v,f,m,smooth=True,par=None):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.update(); me.materials.append(m)
    if smooth: me.shade_smooth()
    return link(bpy.data.objects.new(n,me),par)
def smoothp(P,k=4):
    """Catmull-Rom through the profile; a doubled point stays sharp"""
    o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for j in range(k): t=j/k; o.append(tuple(max(.0008,.5*((2*b[q])+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3)) if q==0 else .5*((2*b[q])+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in(0,1)))
    return o+[P[-1]]
def lathe(P,m,par=None,loc=(0,0,0),s=1.,n=48,sm=True,fold=0,fn=7):
    P=smoothp(P) if sm else P; v=[]
    for r,z in P:
        for a in range(n): q=a*2*math.pi/n; R=r*(1+fold*math.sin(q*fn)); v.append((R*math.cos(q),R*math.sin(q),z))
    f=[(i*n+a,i*n+(a+1)%n,(i+1)*n+(a+1)%n,(i+1)*n+a) for i in range(len(P)-1) for a in range(n)]+[tuple(range(n))[::-1]]
    o=mesh('l',v,f,m,True,par); o.location=loc; o.scale=(s,s,s); return o
def ball(r,m,par=None,loc=(0,0,0),sc_=(1,1,1)):
    n=24; P=[(max(.0006,r*math.sin(math.pi*i/n)),-r*math.cos(math.pi*i/n)) for i in range(n+1)]; o=lathe(P,m,par,loc,1,32,False); o.scale=sc_; return o
def box(c,s,m,par=None,bev=.03,rot=(0,0,0)):
    x,y,z=[a/2 for a in s]; v=[(i,j,k) for i in(-x,x) for j in(-y,y) for k in(-z,z)]; o=mesh('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False,par); o.location=c; o.rotation_euler=rot; b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(s)*.4); b.segments=2; return o
def tube(pts,r,m,par=None,cyc=False,res=3,smooth=True):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; s=cu.splines.new('NURBS' if smooth and len(pts)>3 else 'POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc; s.use_endpoint_u=True; s.order_u=3
    for p,q in zip(s.points,pts): p.co=(*q,1)
    cu.use_fill_caps=True; cu.materials.append(m); return link(bpy.data.objects.new('t',cu),par)
def ring(R,r,m,par=None,loc=(0,0,0),rot=(0,0,0)): o=tube([(R*math.cos(a*math.pi/8),R*math.sin(a*math.pi/8),0) for a in range(16)],r,m,par,True); o.location=loc; o.rotation_euler=rot; return o
def empty(n,par=None,loc=(0,0,0)): o=link(bpy.data.objects.new(n,None),par); o.location=loc; OB[n]=o; return o
def text(n,s,size,m=None):
    cu=bpy.data.curves.new(n,'FONT'); cu.body=s; cu.font=bpy.data.fonts.load('/home/claude/ink/poster/f/dela.ttf'); cu.size=size; cu.align_x='CENTER'; cu.extrude=.16*size; cu.bevel_depth=.02*size; cu.bevel_resolution=2; cu.materials.append(m or M['letter']); e=empty(n); o=link(bpy.data.objects.new(n+'t',cu),e); o.rotation_euler=(math.pi/2,0,0); return e
# ------------------------------------------------------------ people = turned pieces. the face looks along -y
BODY=[(.001,0),(.70,0),(.76,.05),(.76,.14),(.66,.24),(.56,.30),(.47,.48),(.38,.82),(.33,1.14),(.34,1.20),(.48,1.26),(.50,1.33),(.40,1.39),(.24,1.42),(.20,1.46)]
def person(n,mb,skin='skin',h=1.,w=1.,trim='gold',mous=None,nose=True,brow='brown'):
    e=empty(n); b=lathe([(r*w,z*h) for r,z in BODY],M[mb],e); [ring(R*w,.03,M[trim],e,(0,0,z*h)) for R,z in((.765,.10),(.50,1.30))]
    hd=empty(n+'.h',e,(0,0,1.86*h)); hd['z0']=1.86*h; ball(.50,M[skin],hd); eyes=[]
    for q in(-1,1):
        ball(.135,M['eyew'],hd,(q*.175,-.415,.06),(1,.55,1.12)); p=empty(f'{n}.p{q}',hd,(q*.175,-.487,.06)); ball(.066,M['black'],p,(0,0,0),(1,.45,1)); ball(.018,M['eyew'],p,(.02,-.03,.025)); br=box((q*.18,-.465,.265),(.20,.06,.05),M[brow],hd,.02); OB[f'{n}.b{q}']=br
    nose and ball(.072,M[skin],hd,(0,-.52,-.06))
    if mous: [tube([(0,-.525,-.145),(q*.09,-.54,-.14),(q*.18,-.50,-.17),(q*.25,-.44,-.12)],.038,M[mous],hd) for q in(-1,1)]
    return e,hd
def face(n,look=(0,0),brow=0.,up=0.):
    for q in(-1,1): p=OB[f'{n}.p{q}']; p.location=(q*.175+look[0]*.055,-.487+abs(look[0])*.012,.06+look[1]*.06); b=OB[f'{n}.b{q}']; b.rotation_euler=(0,q*brow*.5,0); b.location.z=.265+up*.08-abs(brow)*.02
def hat_bic(h):
    """Napoleon's hat, worn sideways"""
    n=20; P=[(.86*math.cos(math.pi*i/n),.30+.50*math.sin(math.pi*i/n)**.8 if 0<i<n else .24) for i in range(n+1)]+[(.45,.20),(0,.17),(-.45,.20)]; k=len(P); v=[(x,y,z) for y in(-.20,.20) for x,z in P]; f=[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]; o=mesh('bic',v,f,M['black'],False,h); b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=3; tube([(.80*math.cos(math.pi*i/12),-.215,.31+.45*math.sin(math.pi*i/12)) for i in range(13)],.022,M['gold'],h); ball(.10,M['red'],h,(.32,-.22,.52),(1,.4,1)); ball(.055,M['white'],h,(.32,-.255,.52),(1,.4,1))
e,h=person('nap','navy',h=.94,brow='black'); hat_bic(h); lathe([(.70,0),(.775,.05),(.775,.15),(.67,.26),(.575,.34)],M['white'],e,s=1.0); [ball(.15,M['gold'],e,(q*.44,0,1.18),(1.2,1,.6)) for q in(-1,1)]; [ball(.032,M['gold'],e,(q*.10,-.40+i*.02,.62+i*.17)) for q in(-1,1) for i in range(3)]
e,h=person('emp','purple',h=1.28,w=1.06); [ball(.19,M['white'],h,(q*.46,.06,.12-.16*i),(.8,1,1)) for q in(-1,1) for i in range(2)]; ball(.50,M['white'],h,(0,.10,.14),(1.03,1.,1.)); lathe([(.36,.40),(.38,.48),(.44,.66),(.47,.70),(.42,.70),(.34,.50)],M['gold'],h); [ (ball(.07,M['gold'],h,(.45*math.cos(a),.45*math.sin(a),.76)),ball(.045,M['red'],h,(.39*math.cos(a),.39*math.sin(a),.53))) for a in[i*math.pi/4 for i in range(8)]]; ring(.40,.05,M['ivory'],e,(0,0,1.66))
e,h=person('inv','green',h=1.08); ball(.505,M['white'],h,(0,.09,.10),(1.02,1,1)); [ball(.14,M['white'],h,(q*.50,.02,.02-.20*i),(.8,1,.8)) for q in(-1,1) for i in range(2)]; ball(.16,M['white'],e,(0,-.30,1.44),(1,.6,1)); 
e,h=person('fra','brown',h=1.0,w=1.1,brow='grey'); ball(.50,M['grey'],h,(0,.13,-.04),(1.10,.95,1.)); [ball(.17,M['grey'],h,(q*.44,.10,-.34),(.9,1,1.1)) for q in(-1,1)]; [ring(.165,.02,M['gold'],h,(q*.18,-.535,.05),(math.pi/2,0,0)) for q in(-1,1)]; tube([(-.03,-.54,.06),(0,-.56,.08),(.03,-.54,.06)],.018,M['gold'],h); ball(.15,M['white'],e,(0,-.30,1.34),(1,.6,1))
e,h=person('op','ivory',h=.92,trim='brown',mous='brown'); ball(.50,M['brown'],h,(0,.10,.13),(1.02,.98,1.)); [ball(.14,M['brown'],h,(x,-.20+.1*abs(x),.47),(1,1,.8)) for x in(-.26,-.05,.18,.34)]
arm=empty('op.arm',OB['op'],(.38,-.1,1.02)); tube([(0,0,0),(.22,-.12,-.16),(.30,-.34,.02)],.085,M['ivory'],arm); ball(.10,M['skin'],arm,(.30,-.38,.06)); 
def candle(n,par=None,loc=(0,0,0),s=1.):
    e=empty(n,par,loc); e.scale=(s,s,s); lathe([(.16,0),(.18,.02),(.17,.05),(.05,.06)],M['brass'],e,sm=False); lathe([(.06,.05),(.06,.42),(.045,.44),(.001,.43)],M['ivory'],e,sm=False); f=empty(n+'.f',e,(0,0,.47)); lathe([(.001,0),(.045,.05),(.05,.10),(.03,.19),(.001,.30)],M['flame'],f); l=bpy.data.lights.new(n+'L','POINT'); l.color=(1,.56,.20); l.energy=40; l.shadow_soft_size=.06; lo=link(bpy.data.objects.new(n+'L',l),e); lo.location=(0,0,.66); OB[n+'L']=lo; return e
candle('cin',arm,(.30,-.40,.10)); candle('chand')
for i,(c,hh) in enumerate((('blue',.95),('orange',1.05),('red',.9),('green',1.1),('pink',.98),('purple',1.),('ivory',.92))):
    e,h=person(f'c{i}',c,h=hh); k=i%4
    if k==0: lathe([(.50,.24),(.72,.26),(.72,.30),(.42,.32),(.40,.74),(.001,.75)],M['black'],h,sm=False)
    elif k==1: ball(.505,M['brown'],h,(0,.10,.13),(1.03,1,1)); ball(.24,M['brown'],h,(0,.16,.62))
    elif k==2: ball(.505,M['grey'],h,(0,.10,.12),(1.03,1,1))
    else: lathe([(.50,.22),(.80,.20),(.82,.24),(.44,.34),(.34,.56),(.001,.60)],M['oak'],h)
e,h=person('kid','pink',h=.74); h.location.z=1.46; h['z0']=1.46; ball(.505,M['orange'],h,(0,.10,.12),(1.03,1,1)); [ball(.17,M['orange'],h,(q*.56,.06,.10)) for q in(-1,1)]; [ball(.13,M['blue'],h,(q*.13,-.10,.58),(1.2,.7,.8)) for q in(-1,1)]
g=empty('gho'); lathe([(.72,0),(.66,.10),(.58,.5),(.54,1.1),(.52,1.6),(.42,2.0),(.22,2.2),(.001,2.25)],M['ghost'],g,n=64,fold=.05,fn=9); [ball(.13,M['black'],g,(q*.19,-.47,1.62),(1,.5,1.3)) for q in(-1,1)]; ball(.12,M['black'],g,(0,-.52,1.22),(1,.4,1.5))
mg=empty('mag'); tube([(-.7,0,0),(-.7,0,.9),(-.62,0,1.35),(-.35,0,1.66),(0,0,1.76),(.35,0,1.66),(.62,0,1.35),(.7,0,.9),(.7,0,0)],.24,M['red'],mg,res=6); [lathe([(.25,-.34),(.25,.04)],M['steel'],mg,(q*.7,0,0),sm=False) for q in(-1,1)]
# ------------------------------------------------------------ the machine
mc=empty('mc'); body=empty('tk',mc,(0,2.38,1.0)); lathe([(.001,0),(1.15,0),(1.18,.3),(1.12,1.1),(1.05,2.0),(1.12,2.7),(1.02,3.2),(.60,3.50),(.30,3.60)],M['teal'],body); [lathe([(1.02-.3*i,3.10+.22*i),(1.20-.3*i,3.14+.22*i),(1.22-.3*i,3.28+.22*i),(1.0-.3*i,3.36+.22*i)],M['fur'],body) for i in(0,1)]; [ball(.07,M['gold'],body,(0,-1.11,1.5+.32*i)) for i in range(5)]; ring(1.10,.10,M['gold'],body,(0,0,1.75)); 
th=empty('tk.h',body,(0,-.05,4.25)); ball(.74,M['lwood'],th,(0,0,0),(1,1,1.06))
for q in(-1,1):
    ball(.17,M['eyew'],th,(q*.27,-.63,.10),(1,.5,1)); p=empty(f'tk.p{q}',th,(q*.27,-.715,.10)); ball(.085,M['black'],p,(0,0,0),(1,.45,1)); ball(.022,M['eyew'],p,(.025,-.035,.03)); ld=lathe([(.001,.19),(.10,.16),(.17,.07),(.19,0)],M['lid'],th,(q*.27,-.625,.12)); ld.scale=(1,.62,1.); OB[f'tk.l{q}']=ld; b=box((q*.28,-.69,.36),(.32,.08,.07),M['black'],th,.03,(0,-q*.18,0)); OB[f'tk.b{q}']=b; tube([(0,-.79,-.24),(q*.16,-.80,-.25),(q*.32,-.70,-.33),(q*.47,-.58,-.20)],.062,M['black'],th)
ball(.11,M['lwood'],th,(0,-.78,-.08),(1,1,1.2)); lathe([(.72,.34),(.98,.42),(1.08,.66),(1.02,.92),(.80,1.06),(.5,1.12)],M['ivory'],th,fold=.02,fn=11); [ring(.99-.05*i,.065,M['white'],th,(0,0,.50+.17*i),(.14*(-1)**i,.10,0)) for i in range(4)]; lathe([(.62,1.02),(.56,1.28),(.34,1.50),(.001,1.58)],M['red'],th); ball(.13,M['gold'],th,(0,-1.0,.72),(1,.5,1)); ball(.075,M['blue'],th,(0,-1.06,.72),(1,.5,1)); tube([(0,-1.0,.80),(.02,-.98,1.2),(.10,-.80,1.55),(.20,-.55,1.66)],.05,M['white'],th)
def limb(n,L,r0,r1,m):
    e=empty(n); lathe([(.001,-r0*.9),(r0*.8,-r0*.5),(r0,0),(r1*1.02,L*.9),(r1*.7,L+r1*.4),(.001,L+r1*.5)],m,e); return e
for s in('L','R'): limb('tk.u'+s,1.62,.31,.25,M['teal']); f=limb('tk.f'+s,1.52,.25,.21,M['teal']); lathe([(.20,1.34),(.29,1.37),(.29,1.55),(.18,1.60)],M['fur'],f); ring(.25,.03,M['gold'],f,(0,0,1.30)); hnd=empty('tk.hd'+s); ball(.18,M['lwood'],hnd,(0,0,0),(1,.8,1.1)); [tube([(x,-.02,-.10),(x*1.3,-.10,-.24),(x*1.1,-.06,-.38)],.045,M['lwood'],hnd) for x in(-.11,-.035,.04,.115)]; tube([(.05,.10,-.05),(.04,.12,-.22),(.02,.03,-.36)],.05,M['lwood'],hnd)
def arm_to(s,tgt,droop=1.):
    """two-bone reach. tgt = world point for the wrist"""
    q=-1 if s=='L' else 1; mw=OB['mc'].matrix_world; A=OB['tk'].matrix_world@Vector((q*.98,-.15,3.02)); T=Vector(tgt); d=T-A; l=min(d.length,3.08); a,b=1.62,1.52; ca=(a*a+l*l-b*b)/(2*a*l); h=math.sqrt(max(0,1-ca*ca))*a; D=d.normalized(); side=(Vector((q*.9,.25,-.55*droop))); side=(side-D*side.dot(D)).normalized(); E=A+D*ca*a+side*h; W=A+D*l
    for n,p0,p1 in(('tk.u'+s,A,E),('tk.f'+s,E,W)): o=OB[n]; o.location=p0; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(p1-p0).to_track_quat('Z','Y')
    o=OB['tk.hd'+s]; o.location=W+Vector((0,0,-.05)); return W
# cabinet
CX,CY,CZ=2.1,1.2,2.62; cb=empty('cab',mc); w=M['wal']
box((0,0,CZ+.06),(4.5,2.7,.14),w,cb,.05); box((0,CY-.04,1.5),(4.2,.08,2.3),M['dwood'],cb); [box((q*(CX-.05),0,1.5),(.10,2.4,2.3),w,cb) for q in(-1,1)]; box((0,0,.38),(4.3,2.5,.12),w,cb); dv=box((-.72,.1,1.6),(.07,2.1,2.0),w,cb); OB['div']=dv
[lathe([(.14,0),(.17,.05),(.10,.16),(.17,.28),(.17,.34)],M['dwood'],cb,(a*1.95,b*1.05,0)) for a in(-1,1) for b in(-1,1)]; [box((x,-CY+.02,1.55),(.10,.10,2.2),w,cb) for x in(-2.05,2.05)]; fm=box((-.72,-CY+.02,1.66),(.10,.10,1.95),w,cb); OB['fm']=fm; rail=box((0,-CY+.02,.86),(4.2,.10,.09),w,cb); OB['rail']=rail
dr=empty('drawer',cb,(0,-CY-.02,.62)); box((0,0,0),(4.0,.12,.38),w,dr,.03); box((0,-.05,0),(3.7,.06,.22),M['oak'],dr,.02); [ball(.07,M['gold'],dr,(x,-.12,0)) for x in(-1.1,1.1)]
def door(n,x0,x1,hinge):
    wd=x1-x0; hx=x0 if hinge<0 else x1; e=empty(n,cb,(hx,-CY-.02,1.72)); cx=(x0+x1)/2-hx; box((cx,0,0),(wd-.03,.10,1.66),w,e,.03); box((cx,-.05,0),(wd-.34,.06,1.30),M['oak'],e,.02); ball(.065,M['gold'],e,(cx+(wd*.5-.11)*(1 if hinge<0 else -1),-.10,0))
door('d1',-2.0,-.77,-1); door('d2',-.67,.66,-1); door('d3',.66,2.0,1)
def gear(n,R,th,par,loc,nt=14):
    e=empty(n,par,loc); v=[]; k=nt*4
    for y in(-th/2,th/2): v+=[((R if (i%4) in(0,1) else R*.84)*math.cos(2*math.pi*i/k),y,(R if (i%4) in(0,1) else R*.84)*math.sin(2*math.pi*i/k)) for i in range(k)]
    o=mesh('g',v,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],M['brass'],False,e); b=ball(R*.25,M['dwood'],e,(0,-th*.6,0),(1,.5,1)); [ball(R*.14,M['dwood'],e,(R*.55*math.cos(a),-th*.52,R*.55*math.sin(a)),(1,.3,1)) for a in[i*math.pi*2/5 for i in range(5)]]; return e
gg=empty('gears',cb); G_=[('g1',.46,(-1.55,-.55,1.25),1,14),('g2',.34,(-1.02,-.62,1.78),-1.35,10),('g3',.38,(-1.62,-.40,2.12),1.2,12),('g4',.22,(-1.10,-.75,1.15),-2.1,8)]; [gear(n,R,.10,gg,l,nt) for n,R,l,_,nt in G_]
# operator's seat, peg board, hanging magnets
st=empty('seat',cb,(.75,.25,.46)); box((0,0,.16),(1.1,1.0,.12),M['oak'],st); [box((0,y,.05),(2.6,.07,.06),M['steel'],cb) for y in()]; 
pb=empty('peg',cb,(.0,-.50,1.15)); box((0,0,0),(.9,.6,.06),M['oak'],pb,.02,(.5,0,0)); [ball(.03,M['red'] if (i+j)%3 else M['ivory'],pb,(-.35+i*.1,-.02+(-.2+j*.1)*.88,.05+(-.2+j*.1)*.48)) for i in range(8) for j in range(5) if (i*3+j*2)%4==0]
MAGS=[]
for i in range(6):
    for j in range(2): e=empty(f'm{i}{j}',cb,(-.45+i*.48,-.15+j*.5,CZ-.02)); tube([(0,0,0),(0,0,-.20)],.008,M['ivory'],e,smooth=False); lathe([(.001,-.25),(.075,-.25),(.075,-.20),(.001,-.20)],M['steel'],e,sm=False); MAGS.append(e)
# board and mini pieces
BZ=CZ+.15; bd=empty('bd',mc,(0,-.15,BZ)); SQ=.27; box((0,0,0),(SQ*8+.2,SQ*8+.2,.07),M['dwood'],bd,.02)
[box(((i-3.5)*SQ,(j-3.5)*SQ,.035),(SQ,SQ,.02),M['fl1'] if (i+j)%2 else M['dwood'],bd,.002) for i in range(8) for j in range(8)]
MP=dict(P=[(.09,0),(.09,.03),(.05,.07),(.032,.15),(.05,.17),(.03,.18),(.052,.225),(.045,.265),(.001,.285)],R=[(.10,0),(.10,.04),(.06,.08),(.052,.22),(.075,.24),(.075,.31),(.001,.31)],B=[(.10,0),(.10,.04),(.05,.09),(.036,.24),(.06,.26),(.035,.28),(.058,.34),(.03,.42),(.001,.45)],Q=[(.11,0),(.11,.04),(.06,.10),(.04,.30),(.07,.33),(.045,.36),(.08,.46),(.05,.47),(.03,.50),(.001,.52)],K=[(.11,0),(.11,.04),(.065,.10),(.045,.34),(.075,.37),(.05,.40),(.075,.50),(.04,.53),(.001,.54)])
MN=[]
def mini(k,col,i,j):
    n=f'{col}{k}{i}{j}'; e=empty(n,bd); lathe(MP[k],M['ivory' if col=='w' else 'navy'],e,n=24); k=='K' and (box((0,0,.59),(.022,.022,.12),M['gold'],e,.004),box((0,0,.60),(.08,.022,.022),M['gold'],e,.004)); e['i'],e['j']=i,j; MN.append(n); return n
for i,k in enumerate('RBBQKBBR'): mini(k,'w',i,7); mini(k,'b',i,0)
for i in range(8): (i not in(3,4)) and mini('P','w',i,6); (i not in(2,4)) and mini('P','b',i,1)
mini('P','w',3,4); mini('P','w',4,4); mini('P','b',2,3); mini('P','b',4,3)
def sqp(i,j,z=.045): return Vector(((i-3.5)*SQ,(j-3.5)*SQ,z))
# stool, floor, curtain
so=empty('stool'); lathe([(.001,1.50),(.95,1.50),(1.0,1.56),(1.0,1.66),(.95,1.72),(.001,1.72)],M['oak'],so,sm=False); [lathe([(.10,0),(.07,.5),(.11,.9),(.07,1.5)],M['dwood'],so,(.6*math.cos(a),.6*math.sin(a),0)) for a in(.8,2.37,3.94,5.5)]
[box(((i-9.5)*1.7,(j-5)*1.7,-.1),(1.7,1.7,.2),M['fl1'] if (i+j)%2 else M['fl2'],None,.012) for i in range(20) for j in range(9)]
n=260; v=[(x,8.2+.38*math.sin(x*2.1)+.14*math.sin(x*5.3+1),z) for z in(-.2,18) for x in[(-22+44*i/n) for i in range(n+1)]]; curt=mesh('curt',v,[(i,i+1,n+2+i,n+1+i) for i in range(n)],M['cur'])
text('t1809','1809',1.75); text('thow','HOW?',1.32,M['red']); [tube([(x,.06,.7),(x,.06,9)],.02,M['ivory'],OB[q],smooth=False) for q in('t1809','thow') for x in(-1.3,1.3)]; text('t1770','1770',1.5)
FL=[]
for i in range(34): e=empty(f'fl{i}'); lathe([(.001,0),(.34,.12),(.42,.42),(.26,.95),(.10,1.35),(.001,1.7)],M[('flameo','flamey','flameo')[i%3]],e,n=20,fold=.06,fn=5); FL.append(f'fl{i}')
# lights, camera
def area(n,size): l=bpy.data.lights.new(n,'AREA'); l.size=size; o=link(bpy.data.objects.new(n,l)); OB[n]=o; return o
area('key',1.6); area('rim',2.2); area('fill',6.); bl=bpy.data.lights.new('back','SPOT'); bl.spot_size=1.5; bl.spot_blend=.9; OB['back']=link(bpy.data.objects.new('back',bl)); il=bpy.data.lights.new('inL','POINT'); il.shadow_soft_size=.1; OB['inL']=link(bpy.data.objects.new('inL',il),cb); OB['inL'].location=(.1,-.55,2.42)
def aim(o,p,t): o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(t)-Vector(p)).to_track_quat('-Z','Y')
cm=bpy.data.cameras.new('cam'); OB['cam']=link(bpy.data.objects.new('cam',cm)); sc.camera=OB['cam']; cm.dof.use_dof=True; cm.sensor_fit='VERTICAL'; cm.sensor_height=36
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True
r=sc.render; r.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.1; cy.sample_clamp_indirect=4; cy.sample_clamp_direct=12; cy.caustics_reflective=cy.caustics_refractive=False; r.use_persistent_data=True; r.image_settings.file_format='JPEG'; r.image_settings.quality=96; sc.view_settings.view_transform='AgX'
sc.view_settings.exposure=.38
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
def bcol(m,c): M[m].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1)
def show(roots):
    """only these families are rendered"""
    roots=set(roots)
    for o in sc.objects:
        p=o
        while p.parent and p.name not in roots: p=p.parent
        keep=p.name in roots or (o.parent is None and o.name in('curt',) or o.name.startswith('b') and o.parent is None and o.type=='MESH') or o.type in('LIGHT','CAMERA'); o.hide_render=not keep
