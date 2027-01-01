import sys,json
src=open('/home/claude/turk/shots2.py').read().split("# ============================================================ shots")[0].replace('ink/turk/','ink/napo/').replace("END=K['k17'][1]+1.7","END=K['e3'][1]+1.5").replace("END=K['k17'][1]+1.35","END=K['e3'][1]+1.5")
import numpy as np
exec(src); import soundfile as sf
vo,_sr=sf.read('/home/claude/ink/napo/vo.wav'); env=lambda T:float(np.clip(np.sqrt((vo[max(0,int((T-.01)*_sr)):int((T+.07)*_sr)]**2).mean()+1e-9)/.11,0,1)) if int(T*_sr)<len(vo) else 0.
import numpy as np
WHO={k:w for k,w in zip(K,'n b b a b a b b a b b a b b n a b'.split())}
def speaking(c,T): return next((env(T) for k,(a,b) in K.items() if WHO[k]==c and a-.02<=T<=b+.05),0.)
# ---- new parts: lids, mouth, arms, second stool
def rig(n,skin='skin',mw=.15):
    h=OB[n+'.h']
    for q in(-1,1): l=lathe([(.001,.150),(.08,.128),(.132,.062),(.150,0)],M['lid'],h,(q*.175,-.412,.062)); l.scale=(1.03,.70,1.16); OB[f'{n}.l{q}']=l
    m=empty(n+'.m',h,(0,-.44,-.235)); ball(mw,M['mouth'],m,(0,0,0),(1,.30,1)); ball(mw*.62,M['tong'],m,(0,-.012,-mw*.50),(1,.30,.62)); box((0,-.035,mw*.62),(mw*1.1,.03,mw*.36),M['eyew'],m,.01)
    for s in 'LR':
        a=empty(f'{n}.a{s}'); lathe([(.001,-.07),(.095,-.03),(.10,.05),(.085,.95),(.001,1.0)],M['navy' if n=='nap' else 'green'],a); w=empty(f'{n}.w{s}'); ring(.085,.035,M['gold' if n=='nap' else 'white'],w,(0,0,-.04)); ball(.115,M[skin],w,(0,0,.06),(1,.8,1.1)); [tube([(x,-.03,.10),(x*1.25,-.05,.22),(x*1.1,-.03,.29)],.033,M[skin],w) for x in(-.06,0,.06)]
M['mouth']=mat('mouth',(.10,.012,.015),.5,0); M['tong']=mat('tong',(.72,.14,.12),.4,.3)
rig('nap'); rig('inv')
s2=empty('stool2'); lathe([(.001,1.50),(.95,1.50),(1.0,1.56),(1.0,1.66),(.95,1.72),(.001,1.72)],M['oak'],s2,sm=False); [lathe([(.10,0),(.07,.5),(.11,.9),(.07,1.5)],M['dwood'],s2,(.6*math.cos(a),.6*math.sin(a),0)) for a in(.8,2.37,3.94,5.5)]
INV.update({o.name:n for n,o in OB.items()}); HID.update({OB[n].name:n for n in OB})
PARTS=lambda n:[n]+[f'{n}.{k}{s}' for k in 'aw' for s in 'LR']
def arm(n,s,tgt):
    """rubber-straight arm from the shoulder to a world point"""
    q=-1 if s=='L' else 1; A=OB[n].matrix_world@Vector((q*.40,-.08,1.14)); T=Vector(tgt); d=T-A; L=max(.1,d.length); o=OB[f'{n}.a{s}']; o.location=A; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); k=1/max(1.,L*.8); o.scale=(k**.5,k**.5,L-.08); w=OB[f'{n}.w{s}']; w.location=A+d*((L-.06)/L); w.rotation_mode='QUATERNION'; w.rotation_quaternion=d.to_track_quat('Z','Y'); w.scale=(1,1,1)
def loc(n,p): return OB[n].matrix_world@Vector(p)
def over(x): x=cl(x); return 1+2.4*(x-1)**3+1.4*(x-1)**2
def track(keys,t,i,lag,dur):
    """value i of the last keys, eased with overshoot. lag: eyes first, then the head, then the body"""
    v=keys[0][i]
    for k in keys[1:]:
        u=(t-k[0]-lag)/dur
        if u>0: v=lerp(v,k[i],over(u)) if not isinstance(v,tuple) else tuple(lerp(a,b,cl(u*1.6)) for a,b in zip(v,k[i]))
    return v
def blink(n,t,keys):
    RN.seed(hash(n+'bl')&0xffff); tt=.7+RN.random(); L=[k[0]+.30 for k in keys[1:] if len(k)<8 or k[7]]
    while t>tt-.5 and tt<80: L.append(tt); tt+=RN.uniform(1.7,3.4)
    for b in L:
        f=int(math.floor((t-b)*FPS+1e-3))
        if 0<=f<4: return (.5,1.,.65,.3)[f]
    return 0.
def act(n,t,T,x,y,z,keys,base=-25,voice='b',lid=.16,tl=0.,sq=0.,tx=0.,ty=0.,rest=True,noblink=False):
    """keys: (time, look(x,y), headturn, headnod, body turn, brow, up)"""
    keys=[(k[0],k[1],k[2]*(.45 if k[2]*base>0 else 1),k[3],k[4]*(.5 if k[4]*base>0 else 1),*k[5:]) for k in keys]
    a=speaking(voice,T); body=base+track(keys,t,4,.30,.40); put(n,x,y,z+.02*math.sin(t*2.4)*(a<.05),body,tx+a*3.2,ty+2.2*math.sin(t*5)*min(1,a*2)); OB[n].scale=(1+sq*.45,1+sq*.45,1-sq-.02*a+.008*math.sin(t*2.6))
    hz=track(keys,t,2,.15,.32); hx=track(keys,t,3,.15,.32); q=jit(n+'h',.7); OB[n+'.h'].rotation_euler=(math.radians(hx-a*5)+q[0],math.radians(3.5*math.sin(t*4.1)*a)+q[1],math.radians(hz)+q[2]); OB[n+'.h'].location.z=OB[n+'.h']['z0']+.035*a
    face(n,track(keys,t,1,0,.14),track(keys,t,5,.08,.2),track(keys,t,6,.08,.2)+a*.25); c=0 if noblink else blink(n,t,keys); L=max(track([(k[0],lid if len(k)<9 else k[8]) for k in keys],t,1,.05,.2) if any(len(k)>8 for k in keys) else lid,c)
    for s in(-1,1): OB[f'{n}.l{s}'].rotation_euler=(math.radians(lerp(-78,24,cl(L))),0,0)
    m=OB[n+'.m']; o=0 if a<.10 else (.45 if a<.42 else (.8 if a<.75 else 1.)); m.scale=(1.05-.28*o if o else .80,1,.10+.95*o); m.location.z=-.225-.045*o
    bpy.context.view_layer.update()
    if rest: arm(n,'L',loc(n,(.10 if n=='nap' else -.20,-.47,.80))); arm(n,'R',loc(n,(.66,-.16,.52) if n=='nap' else (.20,-.47,.80)))
NX,NY,NZ=2.72,-.95,1.72; IX,IY=-2.78,-.95
ALL=MC+PARTS('nap')+PARTS('inv')+['stool','stool2']
def stage(): put('mc'); doors(); put('stool',NX,NY,0,j=.2); put('stool2',IX,IY,0,j=.2)
def mood(k=1.,c=(.40,.03,.03)): lights(1050*k,cur=c,bk=1600,bc=(1,.5,.25),fill=85,rim=560)
def nap_cu(z=1.,dx=0,low=0): cam((2.05+dx,-6.6,3.9-low),(2.52+dx*.4,-.9,3.52),lerp(44,62,z-1) if z>1 else 44,1.8,(2.72,-1.4,3.6))
def inv_cu(z=1.): cam((-2.1,-6.9,4.0),(-2.50,-.9,3.72),44*z,1.8,(-2.72,-1.4,3.8))
def tk_cu(z=1.,dx=0): cam((.1+dx,-4.9,5.0),(0,2.1,5.05),40*z,1.9,(0,1.7,5.2))
def wide(v=0.,z=1.): cam((.0+.2*v,-13.2+.5*v,4.5),(.0,.2,3.35),34*z,2.4,(0,-.3,3.5))
def brd(v=0.): cam((.9+.2*v,-4.7+.3*v,5.5),(.62,-.10,2.95),33,1.9,(.5,-.4,3.0))
BP='bB50'; B0=sqp(5,0); B1=sqp(5,4); OFF=Vector((1.38,.35,-.02))
def hand_to(t,n,p): arm(n,'L',wp((p[0]+.03,p[1]-.03,p[2]+.40)))
def s(k,w=None,o=0.,n=0): return at(k,w,o,n)-S0()
IL=dict(voice='a',base=23)
_m=next(m for m in M.values() if m.name==OB['nap.h'].name or m is M['black'])
for _n in _m.node_tree.nodes:
    if _n.type=='BSDF_PRINCIPLED':
        for _k,_v in(('Roughness',.85),('Coat Weight',0),('Specular IOR Level',.15)):
            [_m.node_tree.links.remove(l) for l in list(_n.inputs[_k].links)]; _n.inputs[_k].default_value=_v
# ============================================================ the scene
@shot(0)
def n1(t,T):
    vis(ALL,INSIDE); stage(); minis(); rest(); d=.60; tk((.55*(t>d+.4),-.2),.45,.1,8*sm(seg(t,d+.5,d+.9))); jump=seg(t,d-.45,d); z=NZ*sm(jump)+hop(t,d-.5,.5,.9)-(0 if t>d-.5 else 0); land=math.exp(-7*max(0,t-d))*(t>d); ant=.16*math.sin(math.pi*seg(t,d-.75,d-.45))
    act('nap',t,T,lerp(4.6,NX,sm(jump)),NY,z,[(0,(-.5,.3),-8,0,0,-.5,.1),(d+.6,(.0,-.05),16,0,14,-.4,.5)],sq=.20*land*math.cos(t*16)+ant); act('inv',t,T,IX,IY,NZ,[(0,(.5,.0),0,0,0,.2,.3),(d,(.9,-.1),10,0,0,.3,.6)],**IL); mood(); wide(sm(t/3.),1.)
@shot(at('a1','chess',-.04))
def n1b(t,T):
    """meet the machine: it looks up at you, then sideways at him"""
    vis(ALL,INSIDE); stage(); minis(); rest(); u=over(seg(t,.35,.75)); tk((lerp(0,.95,cl((t-1.0)/.10)),lerp(-.9,0,cl((t-.28)/.12))),.42,.15,10*over(seg(t,1.1,1.5)),-16*(1-u)); act('nap',t,T,NX,NY,NZ,[(0,(-.9,.2),0,0,0,0,0)]); act('inv',t,T,IX,IY,NZ,[(0,(.5,0),0,0,0,0,0)],**IL); mood(); tk_cu(.92+.10*sm(t/2))
@shot(at('a2',None,-.10))
def n2(t,T):
    """he counts his victories, then looks at the table"""
    p=s('a2','prussia',-.1) if any(w.startswith('prus') for w,_ in WD['a2']) else s('a2','i',-.05,1)+.9; q=s('a2','think',-.15); vis(ALL,INSIDE); stage(); minis(); rest(); tk((.6,-.3),.5)
    act('nap',t,T,NX,NY,NZ,[(0,(0,.1),14,-4,18,-.2,.5),(p,(.7,.15),26,-4,18,-.3,.7),(q,(-.8,-.5),-8,6,-4,-.6,.1)],rest=False); bpy.context.view_layer.update(); arm('nap','L',loc('nap',(.10,-.47,.80))); g=eo(seg(t,.15,.4))*(1-eo(seg(t,q,q+.3))); k=abs(math.sin(t*5))*.12; arm('nap','R',loc('nap',L3((.66,-.16,.52),(.95,-.50,1.55+k),g))); mood(); nap_cu(1+.25*sm(t/5))
@shot(at('a2',None,0)+K['a2'][1]-K['a2'][0]+.12)
def n3(t,T):
    """silence. only the machine's eyes move"""
    vis(ALL,INSIDE); stage(); minis(); rest(); act('nap',t,T,NX,NY,NZ,[(0,(-.9,.2),0,0,0,0,0)]); act('inv',t,T,IX,IY,NZ,[(0,(.5,0),0,0,0,0,0)],**IL); e=.38; lx=lerp(0,.95,cl((t-e)/.10)); tk((lx,-.1*(t>e)),.42,.25*(t>e+.3),14*over(seg(t,e+.28,e+.62)),0); mood(); tk_cu(1+.10*sm(t))
@shot(at('a3',None,-.12))
def n4(t,T):
    vis(ALL,INSIDE); stage(); minis(); rest(); tk((.9,-.15),.40,.2,22); k=s('a4',None,-.05); act('nap',t,T,NX,NY,NZ,[(0,(-.9,.35),-10,-4,-6,.7,.8),(.15,(-.9,.45),-4,-6,4,.9,1.),(.95,(-1.,.35),10,-4,12,.9,1.)],ty=-5*over(seg(t,.05,.5))); mood(); cam((3.9,-6.0,4.2),(1.55,.4,3.95),40,2.2,(2.7,-1.3,3.6))
@shot(at('a4',None,-.10))
def n5(t,T):
    vis(ALL,INSIDE); stage(); minis(); rest(); tk((.9,-.15),.4,.2,22); e=K['a4'][1]-S0(); act('inv',t,T,IX,IY,NZ,[(0,(.8,0),6,0,4,0,.2,True,.34),(e+.15,(0,0),-34,0,-6,.0,.5,True,.34)],**IL); mood(); inv_cu()
@shot(at('b1',None,-.45))
def n6(t,T):
    """cheat one"""
    y=s('b1','your',-.1); vis(ALL,INSIDE); stage(); rest(); u=seg(t,.12,.62); p=B0.lerp(B1,sm(u)); minis({BP:p}); tk((.6,-.8),.45,.1,6,-12); act('nap',t,T,NX,NY,NZ,[(0,(-.9,-.7),-6,8,-6,-.6,.1),(y,(-.8,.7),0,-8,0,-.5,.7)],tx=9*(1-sm(seg(t,.9,1.2))),rest=False); bpy.context.view_layer.update(); arm('nap','R',loc('nap',(.66,-.16,.52))); r=sm(seg(t,.75,1.05)); h=wp((p[0]+.03,p[1]-.03,.40)); arm('nap','L',h.lerp(loc('nap',(.10,-.47,.80)),r)); mood(); brd(sm(t/2))
@shot(at('b2',None,-.10))
def n7(t,T):
    vis(ALL,INSIDE); stage(); minis({BP:B1}); rest(); tk((0,-.9),.4); c=s('b2','bishop',-.15); act('inv',t,T,IX,IY,NZ,[(0,(.9,.1),12,0,6,.3,.5),(c,(.6,-.8),2,10,2,.7,.5),(c+.9,(.95,.1),14,0,6,.8,.9)],**IL); mood(); inv_cu(1.05)
@shot(at('b3',None,-.12))
def n8(t,T):
    """low angle: he grows"""
    i=s('b3','it',-.15); vis(ALL,INSIDE); stage(); minis({BP:B1}); rest(); act('nap',t,T,NX,NY,NZ,[(0,(-.9,.1),-8,0,-6,-.9,.1),(.25,(0,.3),22,-10,24,-.9,.5),(i,(-.9,.0),0,2,4,-.9,.3)],sq=-.10*over(seg(t,.1,.4))); mood(1.05); cam((1.7,-5.6,2.3),(2.62,-.9,3.72),40,1.8,(2.7,-1.4,3.7))
@shot(K['b3'][1]+.20)
def n9(t,T):
    """the machine puts it back. slowly"""
    vis(ALL,INSIDE); stage(); u=seg(t,.05,1.45); p=carry('q',B1,B0,u,.45,.42); minis({BP:p}); rest(R=False); tk((.75,-.1) if t<.25 or t>1.15 else (.3,-.9),.50,.1,16 if t<.25 or t>1.15 else 4,-4); act('nap',t,T,NX,NY,NZ,[(0,(-.9,-.5),0,4,0,0,.3)]); mood(); brd(sm(t/1.6))
@shot(at('b4',None,-.62))
def n10(t,T):
    """hold. blink. then he speaks"""
    vis(ALL,INSIDE); stage(); minis(); rest(); y=s('b4',None,0); act('nap',t,T,NX,NY,NZ,[(0,(-.8,-.6),-4,6,0,.0,.5),(y-.14,(-.9,.1),-16,0,-14,.8,1.)]); mood(); nap_cu(1.2)
@shot(at('b5',None,-.10))
def n11(t,T):
    vis(ALL,INSIDE); stage(); minis(); rest(); tk((.9,-.1),.45,.2,18); act('inv',t,T,IX,IY,NZ,[(0,(.9,.05),14,0,6,0,.3,False,.36),(s('b5','sir',.0),(.9,.05),14,9,6,0,.1,False,.5)],**IL); mood(); inv_cu(1.05)
@shot(K['b5'][1]+.16)
def n12(t,T):
    """cheat two: he looks everywhere except at his own hand"""
    l=at('c1')-S0(); vis(ALL,INSIDE); stage(); rest(); a0=.40; u=seg(t,a0,l+.25); p=B0.lerp(B1,u); minis({BP:p}); e=K['c1'][1]-S0(); act('nap',t,T,NX,NY,NZ,[(0,(-.8,.1),-6,0,-4,-.4,.1),(.18,(.9,.9),30,-14,10,.1,.9),(l+.1,(-.3,-.7),-4,8,0,.9,1.),(s('c1','all',-.1),(0,.1),18,0,8,.7,1.)],rest=False); bpy.context.view_layer.update(); arm('nap','R',loc('nap',(.66,-.16,.52))); r=sm(seg(t,l+.3,l+.6)); arm('nap','L',wp((p[0]+.03,p[1]-.03,.40)).lerp(loc('nap',(.3,-.62,1.1)),r)); tk((.2+.5*(t>l+.5),-.9 if t<l+.5 else 0),.45,.1,4+12*(t>l+.6)); mood(); cam((1.7,-6.9,4.5),(1.55,-.4,3.5),38,2.0,(2.0,-1.1,3.5))
@shot(K['c1'][1]+.22)
def n13(t,T):
    """so it takes the piece away"""
    vis(ALL,INSIDE); stage(); u=seg(t,.15,1.5); p=carry('q',B1,OFF,u,.45,.55); minis({BP:p}); rest(R=False); tk((.9,0) if t<.3 or t>1.2 else (.4,-.8),.5,.15,20 if t<.3 or t>1.2 else 8,0); act('nap',t,T,NX,NY,NZ,[(0,(-.8,-.3),0,0,0,.2,.6),(.75,(-.8,-.7),-10,8,-4,.8,1.)]); act('inv',t,T,IX,IY,NZ,[(0,(.8,-.3),8,0,4,.2,.4)],**IL); mood(); cam((.6,-8.6,5.0),(1.1,.1,3.55),38,2.2,(.9,-.3,3.3))
@shot(at('c2',None,-.10))
def n14(t,T):
    vis(ALL,INSIDE); stage(); minis({BP:OFF}); rest(); tk((.9,0),.42,.2,22); m=s('c2','mine',-.1); act('nap',t,T,NX,NY,NZ+hop(t,.0,.3,.25),[(0,(-.9,-.3),-12,0,-8,-.9,.3),(m,(-.9,.2),-14,-4,-10,-1.,.5)],tx=7*seg(t,0,.2),rest=False); bpy.context.view_layer.update(); arm('nap','R',loc('nap',(.66,-.16,.52))); arm('nap','L',loc('nap',L3((.1,-.47,.8),(-.25,-1.15,1.25+.06*math.sin(t*16)),eo(seg(t,.05,.25))))); mood(1.05); nap_cu(1.15)
@shot(at('c3',None,-.10))
def n15(t,T):
    vis(ALL,INSIDE); stage(); minis({BP:OFF}); rest(); e=K['c3'][1]-S0(); act('inv',t,T,IX,IY,NZ,[(0,(.9,.0),14,0,6,0,.3,False,.36),(s('c3','sir'),(.9,.0),12,5,6,.5,.2,False,.45)],**IL); tk((.9,0),.42,.2,22); mood(); inv_cu(1.05)
ST=K['c3'][1]+.25
@shot(ST)
def n16(t,T):
    """the stare: him"""
    vis(ALL,INSIDE); stage(); minis({BP:OFF}); rest(); act('nap',t,T,NX,NY,NZ,[(0,(-1.,.25),-12,0,-10,-.9,.1,False,.25),(.35,(-1.,.25),-14,2,-12,-1.,-.1,False,.58)],noblink=True); mood(.9); cam((1.75,-4.9,3.85),(2.52,-.9,3.58),58,1.6,(2.6,-1.4,3.6))
@shot(ST+.85)
def n17(t,T):
    """the stare: the machine"""
    vis(ALL,INSIDE); stage(); minis({BP:OFF}); rest(); tk((.95,-.12),lerp(.42,.66,over(seg(t,.25,.55))),.6,18+2*t); mood(.9); cam((.8,-3.4,5.0),(.05,2.0,5.2),58,1.6,(.1,1.7,5.25))
RK='bR70'; R0=sqp(7,0); R1=sqp(6,5); WT=ST+1.70
@shot(WT)
def n18(t,T):
    """cheat three, eyes locked. then the board goes"""
    w=.95; vis(ALL,INSIDE); stage(); u=sm(seg(t,.0,.55)); p=R0.lerp(R1,u); bpy.context.view_layer.update(); k=t-w
    if t<w-.28: rest(); tk((.95,-.1),.62,.6,18)
    else:
        if t<w: q=sm(seg(t,w-.28,w)); W_2=Vector((1.25,.62,BZ+.42)).lerp(Vector((-1.45,-.05,BZ+.95)),q)
        else: q=eo(seg(t,w,w+.30)); W_2=Vector((-1.45,-.05,BZ+.60)).lerp(Vector((1.85,-.35,BZ+.62)),q)+Vector((0,-.3*math.sin(math.pi*q),0))
        arm_to('R',W_2); rest(R=False); tk((.95,0),.15,1.1,20,-6)
    minis({RK:p,BP:OFF},fly=max(0,k)*1.0 if t>=w else None); h=seg(t,w+.08,w+.3); act('nap',t,T,NX,NY,NZ+hop(t,w+.15,.45,.45),[(0,(-1,.25),-14,2,-12,-1.,0,False,.5),(w+.05,(-.5,.2),10,-10,8,.95,1.3,False,0.)],tx=-13*h*math.exp(-1.4*max(0,t-w-.3)),rest=False); bpy.context.view_layer.update(); arm('nap','R',loc('nap',(.66,-.16,.52) if t<w else (.95,-.3,1.5))); arm('nap','L',wp((p[0]+.03,p[1]-.03,.40)) if t<w+.05 else loc('nap',(-.95,-.3,1.5))); act('inv',t,T,IX,IY,NZ,[(0,(.9,-.2),12,0,6,.2,.5),(w+.1,(.9,.1),14,-4,6,.95,1.2,False,0.)],**IL); sh=.09*math.exp(-5*max(0,k))*math.sin(t*60)*(k>0); mood(1.05); cam((.0+sh,-12.8,4.6+sh),(.0,.2,3.4),34,2.4,(0,-.4,3.5))
@shot(K['d1'][0]-1.05)
def n19(t,T):
    """long silence. one last pawn falls on his hat"""
    l=at('d1')-S0(); vis(ALL,INSIDE); stage(); d=.42; u=seg(t,d-.35,d); mi={n:(9,9,-9) for n in MN}; hz=OB['nap.h'].matrix_world if False else None; y=s('d1',None,0); act('nap',t,T,NX,NY,NZ,[(0,(-.9,.1),-8,0,-8,.9,1.2,False,0.),(d+.02,(0,1.),-4,0,-4,.6,1.1,True,.05),(l-.10,(0,0),20,0,20,-.1,.4,True,.22)],sq=.10*math.exp(-9*max(0,t-d))*(t>d)); bpy.context.view_layer.update(); top=OB['nap.h'].matrix_world@Vector((.0,-.02,.80)); tp=OB['bd'].matrix_world.inverted()@top; mi['bP01']=(tp.x,tp.y,tp.z+2.6*(1-u)**1.0*(1+ (1-u))); minis(mi); rest(); mood(); nap_cu(1.15)
@shot(at('d2',None,-.08))
def n20(t,T):
    vis(ALL,INSIDE); stage(); act('nap',t,T,NX,NY,NZ+hop(t,.02,.35,.4),[(0,(-.8,.1),-8,-4,-4,-.5,.8)],rest=False); bpy.context.view_layer.update(); arm('nap','R',loc('nap',(.66,-.16,.52))); arm('nap','L',loc('nap',L3((.1,-.47,.8),(-.95,-.45,2.25),over(seg(t,.0,.3))))); tp=OB['bd'].matrix_world.inverted()@(OB['nap.h'].matrix_world@Vector((.0,-.02,.80))); mi={n:(9,9,-9) for n in MN}; mi['bP01']=tuple(tp); minis(mi); rest(); mood(1.05); nap_cu(1.)
@shot(at('e1',None,-.10))
def n21(t,T):
    """time lapse: a whole game in three seconds"""
    vis(ALL,INSIDE); stage(); f=FN[0]; g=int(t*FPS)//2; RN.seed(7); alive=list(MN); mv={}; order=MN[:]; RN.shuffle(order); gone=[n for n in order if n!='bK40' and n!='wK47'][:min(18,g)]; 
    for n in MN:
        o=OB[n]; RN.seed(hash((n,g//2))&0xffff); i,j=o['i'],o['j']; a=min(1,g/9.); i2=cl(i+RN.randint(-1,1)*(a>.2),0,7); j2=cl(j+(1 if n[0]=='b' else -1)*RN.randint(0,int(1+3*a)),0,7) if 'K' not in n else j
        mv[n]=sqp(i2,j2) if n not in gone else Vector(((1.4+.13*(gone.index(n)%2)) if n[0]=='b' else (-1.4-.13*(gone.index(n)%2)),-.8+.16*(gone.index(n)//1%10),-.02))
    minis(mv); z=FN[0]%4; bpy.context.view_layer.update()
    if z<2: RN.seed(f//4); arm_to('R',wp((RN.uniform(-.6,.8),RN.uniform(-.2,.8),.5))); rest(R=False)
    else: rest()
    tk((.3*(1 if z<2 else 2.5),-.8 if z<2 else -.1),.45,.2,8 if z<2 else 16,-8 if z<2 else 0); act('nap',t,T,NX,NY,NZ,[(0,(-.8,-.7),-4+6*math.sin(f*1.3),6,0,-.5+.9*min(1,t/2.6),.1+.8*min(1,t/2.6))],rest=False,ty=4*math.sin(f*1.1)); RN.seed(f//4+9); bpy.context.view_layer.update(); arm('nap','R',loc('nap',(.66,-.16,.52))); arm('nap','L',wp((RN.uniform(.0,.9),RN.uniform(-.8,.1),.42)) if z>=2 else loc('nap',(-.25,-.72,1.55))); act('inv',t,T,IX,IY,NZ,[(0,(.8,-.3),10,0,4,0,.3,False,.3)],**IL); lights(1050*(1+.10*math.sin(f*2.1)),cur=(.40,.03,.03),bk=1600,bc=(1,.5,.25),fill=85,rim=560,kp=(-5.5+4.5*t,-7.5,9)); cam((1.2,-9.6,5.0),(1.0,.1,3.45),35,2.3,(1.2,-.5,3.3))
def after():
    mv={n:(9,9,-9) for n in MN}; mv.update({'bK40':sqp(4,0),'wK47':sqp(4,7),'wQ37':sqp(4,1),'wR77':sqp(0,0),'wB57':sqp(6,2),'bP01':sqp(0,3),'bP12':(9,9,-9)}); return mv
@shot(at('e2',None,-.12))
def n22(t,T):
    """the king falls over, then the number"""
    vis(ALL,INSIDE); stage(); minis(after(),{'bK40':eo(seg(t,.05,.40))}); rest(); tk((.5,-.6),.5); e=K['e2'][1]-S0(); act('inv',t,T,IX,IY,NZ,[(0,(.5,-.8),4,8,2,.1,.3,False,.3),(.15,(.9,.0),14,0,6,.1,.4,True,.34)],**IL); act('nap',t,T,NX,NY,NZ,[(0,(-.8,-.8),-4,10,0,.9,.6)]); mood(.95)
    if t<.62: brd(0)
    else: inv_cu(1.05)
@shot(K['e2'][1]+.18)
def n23(t,T):
    """he checks who is watching. then he leans in"""
    y=at('e3')-S0(); e=K['e3'][1]-S0(); vis(ALL,INSIDE); stage(); minis(after(),{'bK40':1}); rest(); lean=over(seg(t,y-.22,y+.12)); tk((.95,0),.42,.2,22); act('nap',t,T,lerp(NX,NX-.25,lean),lerp(NY,NY-.55,lean),NZ,[(0,(-.7,-.7),0,8,0,.5,.3,False,.25),(.22,(-.95,.1),-22,0,0,.0,.3,False,.15),(.50,(.95,.1),30,0,8,.0,.3,False,.15),(y-.10,(0,.0),20,4,22,-.8,-.05,True,.34)],tx=12*lean); mood(.95); nap_cu(1.1+.30*sm(seg(t,y-.2,e+.8)),low=.1); cm.dof.focus_distance=(Vector((lerp(2.72,2.47,lean),lerp(-1.4,-2.25,lean),3.55))-OB['cam'].location).length
SH.sort(key=lambda q:q[0])
CUR=[0.]
def S0(): return CUR[0]
cy.max_bounces=1; cy.diffuse_bounces=1; cy.glossy_bounces=1; cy.denoising_quality='BALANCED'; cy.denoising_prefilter='FAST'
OUT='/home/claude/turk/fn'
def draw(T,path,w,h,spp):
    FN[0]=int(round(T*FPS)); i=max(j for j,q in enumerate(SH) if q[0]<=T+1e-6); CUR[0]=SH[i][0]
    for n in('fm','rail'): OB[n].hide_render=False
    SH[i][1](T-SH[i][0],T); r.resolution_x,r.resolution_y=w,h; cy.samples=spp; r.filepath=path; bpy.ops.render.render(write_still=True); return SH[i][1].__name__
if __name__=='__main__':
    a=sys.argv
    if a[1]=='len': print(END,int(END*FPS),[(f.__name__,round(x,2),round((SH[j+1][0] if j+1<len(SH) else END)-x,2)) for j,(x,f) in enumerate(SH)])
    elif a[1]=='test':
        import cv2; I=[]; n=int(a[3]); only=a[4:]
        for j,(x,f) in enumerate(SH):
            if only and f.__name__ not in only: continue
            e=SH[j+1][0] if j+1<len(SH) else END
            for q in range(n): T=round((x+(e-x)*(q+.45)/n)*FPS)/FPS+1e-4; draw(T,'/tmp/_n.jpg',216,384,4); im=cv2.imread('/tmp/_n.jpg'); cv2.putText(im,f'{f.__name__} {T:.1f}',(3,12),0,.38,(255,255,255),1); I.append(im)
        c=12
        while len(I)%c: I.append(I[0]*0)
        cv2.imwrite(a[2],np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]))
    else:
        os.makedirs(OUT,exist_ok=True)
        for i in range(int(END*FPS)):
            p=f'{OUT}/{i:04d}.jpg'
            if not os.path.exists(p): t=time.time(); draw(i/FPS+1e-4,p+'.t.jpg',648,1152,4); os.rename(p+'.t.jpg',p); i%20==0 and print('F',i,round(time.time()-t,1),flush=True)
