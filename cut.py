"""cut.py : sound, mixing, rendering, sheets, covers for any story"""
import sys,subprocess,os,json,numpy as np,cv2,soundfile as sf,scipy.signal as sg
sys.path.insert(0,'/home/claude/ink/lib'); import show as H; from show import *; import synth as Y
SR=Y.SR; T_=Y.T
def j(*a): 
    n=max(int(t*SR)+len(x) for t,x,g in a); o=np.zeros(n)
    for t,x,g in a: i=int(t*SR); o[i:i+len(x)]+=x*g
    return Y.norm(o)
def planeby(d=2.2): t=T_(d); f=96*(1-.22/(1+np.exp(-(t-d*.5)*7))); ph=2*np.pi*np.cumsum(f)/SR; return Y.norm(Y.lp(sg.sawtooth(ph)+.6*sg.sawtooth(ph*2.01)+.25*Y.nz(d)[:len(t)],1100)*np.exp(-((t-d*.5)/(d*.24))**2))
def monk(): r=np.random.default_rng(); return j(*[(i*.13,Y.cubcry(.11,620+90*(i%3)),.7+.3*(i%2)) for i in range(5)],(.72,Y.cubcry(.30,980),1.))
def leaves(): return j(*[(i*.055+.02*(i%3),Y.fade(Y.bp(Y.nz(.12),1800,8200),.01,.08),.4+.6*((i*7)%5)/5) for i in range(11)])
FXS=dict(planeby=planeby,monk=monk,leaves=leaves,boing=Y.boing,clang=Y.clang,boom=Y.boom,drumm=Y.drumm,ding=Y.shing,shing=Y.shing,click=lambda:j((0,Y.click(),1),(.12,Y.click(),.7)),papr=lambda:Y.brush(.35),brush=lambda:Y.brush(.6),horn=lambda:Y.horn(1.5),creak=Y.creak,gull=lambda:j((0,Y.gull(),1),(.6,Y.gull(),.6)),cheer=lambda:Y.cheer(1.3),
 thunder=lambda:Y.norm(Y.lp(Y.boom(),500)),rain3=lambda:Y.rain(2.6),bell=lambda:j(*[(i*.13,Y.coin(),1) for i in range(4)]),steps=lambda:j(*[(i*.21,Y.step(1.),1) for i in range(9)]),chop=lambda:j((0,Y.woodk(),1),(0,Y.snap(),.5)),engine2=lambda:Y.engine(1.6),gasp=lambda:Y.whoosh(.3),chain=lambda:j(*[(i*.05,Y.snap(),.5+.5*(i%2)) for i in range(9)]),splash=lambda:Y.norm(Y.bp(Y.nz(.9),300,4200)*np.exp(-np.arange(len(Y.nz(.9)))/SR*5.5)),tip=lambda:j(*[(i*.30,Y.glug(),1) for i in range(7)]),toll=lambda:Y.norm(Y.lp(Y.clang(),900)),heart=lambda:j((0,Y.sub(.5,50),1),(.22,Y.sub(.5,46),.8)),exhale=lambda:Y.whoosh(.7),stampy=Y.stamp,pop=Y.pop,whoosh=lambda:Y.whoosh(.3))
BED=dict(day=('sea',.05),open=('sea',.055),deck=('sea',.045),dusk=('sea',.05),port=('sea',.05),top=('wind',.045),cock=('engine',.10),smoke=('fire',.07),night=('night',.05),jungle=('jungle',.06),map=('wind',.05),rayb=(None,0))
def probe(S,D):
    """what is on screen when: places and big words, so the sound can follow"""
    G.W,G.H=1920,1080; ev=[]; pl=[]; t0=S.title; b0=S.bg; seen=set()
    def title(tx,t,a=0.,b=99,*z,**k):
        q=round(S.T0+a,2)
        if a<=t<b and (tx,q) not in seen: seen.add((tx,q)); ev.append((max(0,q),'pop'))
        return t0(tx,t,a,b,*z,**k)
    S.title=title; S.bg=lambda n,*a,**k:pl.append((S.now,n)); q=np.arange(0,S.T[-1][2]+.2,.2); A,su,c=surf(192,108); c.scale(.1,.1)
    for T in q:
        i=max(j for j,z in enumerate(S.S) if z[0]<=T+1e-6); tt,f,_,_=S.S[i]; d=(S.S[i+1][0] if i+1<len(S.S) else T+2)-tt; S.T0,S.now,S.bgc,S.fgc,S.over=tt,T,c,c,[]; G.c=c; c.save(); f(T-tt,d,T); c.restore()
    S.title=t0; S.bg=b0; json.dump(dict(ev=ev,pl=pl),open(f'{D}/probe.json','w'))
def mix(S,D,CUES):
    probe(S,D); J=json.load(open(f'{D}/probe.json')); v,sr=sf.read(f'{D}/vo.wav'); v=sg.resample_poly(v,SR,sr) if SR!=sr else v; N=len(v)+SR; v=np.r_[v,np.zeros(N-len(v))]; fx=np.zeros((N,2)); bed=np.zeros(N); C={}
    def put(t,n,g,pan=0):
        x=FXS[n]() if n=='monk' else C.setdefault(n,FXS[n]()); i=max(0,int(t*SR)); x=x[:N-i]*g; fx[i:i+len(x),0]+=x*(1-max(0,pan)); fx[i:i+len(x),1]+=x*(1+min(0,pan))
    for i,(k,w,o,n,g) in enumerate(CUES): put(S.at(k,w,o),n,g*.62,(.25,-.25,0)[i%3])
    [put(t,n,.20) for t,n in J['ev']]; [put(q[0]-.10,'whoosh',.10) for q in S.S[1:]]
    L=N/SR+1; B=dict(sea=lambda:Y.sea(L),rain=lambda:Y.rain(L),wind=lambda:Y.wind(L),engine=lambda:Y.engine(L),fire=lambda:Y.fire(L),night=lambda:Y.norm(Y.sea(L)*.8+Y.crickets(L)[:int(L*SR)][:len(Y.sea(L))]*.25) ,jungle=lambda:Y.norm(Y.wind(L)*.5+sum(np.r_[np.zeros(int(q*SR)),Y.bird(),np.zeros(max(0,int(L*SR)-int(q*SR)-len(Y.bird())))][:int(L*SR)] for q in np.arange(.3,L-1,.83))[:len(Y.wind(L))]*.5)); BB={}
    P_=[tuple(p) for p in J['pl']]; tm=np.array([p[0] for p in P_]); 
    for n in set(p[1] for p in P_):
        b,g=BED.get(n,('sea',.04))
        if not b: continue
        if b not in BB: BB[b]=B[b]()
        m=np.zeros(N); [m.__setitem__(slice(int(t*SR),int((t+.21)*SR)),1) for t,q in P_ if q==n]; m=sg.sosfiltfilt(sg.butter(1,3,'low',fs=SR,output='sos'),m); x=BB[b][:N]; bed[:len(x)]+=x*m[:len(x)]*g
    e=np.sqrt(sg.sosfiltfilt(sg.butter(1,5,'low',fs=SR,output='sos'),v**2).clip(0)); du=1-.50*np.clip(e/.06,0,1); o=v[:,None]*1.0+fx*du[:,None]*.9+bed[:,None]*(1-.35*np.clip(e/.06,0,1))[:,None]; sf.write(f'{D}/mix.wav',np.tanh(o*.95),SR)
def segs(S,keys):
    o=[]
    for k in keys.split(): a,b,_=S.L[k]; nx=[q[1] for q in S.T if q[1]>b+1e-6]; o.append([a,min(b+.42,(nx[0]-.07 if nx else b+1))]); lim=nx[0]-.07 if nx else b+1
    m=[o[0]]
    for a,b in o[1:]: 
        if 0<=a-m[-1][1]<.36 and abs(a-min(q[1] for q in S.T if q[1]>=m[-1][1]-1e-6))<1e-6: m[-1][1]=b
        else: m.append([a,b])
    m[-1][1]=min(m[-1][1]+.45,lim); return m
F0=lambda a:int(np.ceil(a*FPS-1e-6))   # first frame AT or after the line start: rounding down flashed the previous shot
def run(S,D,name,R_,part,n):
    md='h' if name=='long' else 'v'; Q=[[0,S.end]] if name=='long' else segs(S,R_[name]); fr=[i/FPS for a,b in Q for i in range(F0(a),int(round(b*FPS)))]; G.W,G.H=(1920,1080) if md=='h' else (1080,1920)
    if part==0:
        x,_=sf.read(f'{D}/mix.wav'); out=[]
        for a,b in Q: y=x[int(F0(a)/FPS*SR):int(round(b*FPS)/FPS*SR)].copy(); f=np.minimum(1,np.minimum(np.arange(len(y)),np.arange(len(y))[::-1])/(SR*.012))[:,None]; out.append(y*f)
        sf.write(f'{D}/{name}_raw.wav',np.concatenate(out),SR); subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{D}/{name}_raw.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000',f'{D}/{name}.wav'],check=True)
    m=len(fr); fr=fr[m*part//n:m*(part+1)//n]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{G.W}x{G.H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','22' if md=='v' else '22','-pix_fmt','yuv420p','-colorspace','bt709','-g','48',f'{D}/{name}_{part}.mp4'],stdin=subprocess.PIPE)
    [p.stdin.write(S.frame(t).tobytes()) for t in fr]; p.stdin.close(); p.wait()
def main(S,REELS,CUES,mod):
    a=sys.argv; D=S.D
    if a[1]=='mix': mix(S,D,CUES)
    elif a[1]=='len': print({k:round(sum(b-c for c,b in segs(S,v)),1) for k,v in REELS.items()},'long',S.end)
    elif a[1]=='sheet':
        md=a[2]; i0,i1=int(a[3]),int(a[4]); Q=[]; [Q.extend([S.S[i][0]+f*((S.S[i+1][0] if i+1<len(S.S) else S.T[-1][2])-S.S[i][0]) for f in (.35,.85)]) for i in range(i0,min(i1,len(S.S)))]; sheet(S,md,f'/tmp/sh_{md}{i0}.jpg',Q,4 if md=='h' else 8,460 if md=='h' else 236)
    elif a[1]=='still': G.W,G.H=(1920,1080) if a[2]=='h' else (1080,1920); [cv2.imwrite(f'/tmp/st_{a[2]}_{x}.jpg',cv2.cvtColor(S.frame(float(x)),cv2.COLOR_RGB2BGR)) for x in a[3:]]
    elif a[1]=='cover': mod.covers()
    else: run(S,D,a[1],REELS,int(a[2]),int(a[3]))
