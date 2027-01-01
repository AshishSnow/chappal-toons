"""titles, captions, colour, sound, join"""
import sys,json,re,subprocess,os; sys.path[:0]=['/home/claude/ink/poster']
import pk; from pk import *
import soundfile as sf
V='/home/claude/ink/turk/'; T_={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; W_=json.load(open(V+'words.json')); END=T_['k17'][1]+1.35
def caps():
    o=[]
    for k,(a,b,x) in T_.items():
        A=x.split(); L=np.cumsum([0]+[len(q)+1 for q in A]); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in W_ if w[3]==k]; T=[None]*len(A); j=0
        for i,q in enumerate(A):
            z=re.sub(r'\W','',q.lower()); h=[m for m in range(j,min(j+4,len(ws))) if ws[m][0]==z]
            if h: T[i]=ws[h[0]][1]; j=h[0]+1
        T[0]=T[0] or a; kn=[(i,u) for i,u in enumerate(T) if u is not None]+[(len(A),b)]
        for i in range(len(A)):
            if T[i] is None: p=[q for q in kn if q[0]<i][-1]; n=[q for q in kn if q[0]>i][0]; T[i]=p[1]+(n[1]-p[1])*(L[i]-L[p[0]])/max(1,L[n[0]]-L[p[0]])
        cur=[]
        for i,q in enumerate(A):
            cur.append(i); n=sum(len(A[m])+1 for m in cur)
            if n>20 or (q[-1] in '.?!,' and n>8) or i==len(A)-1: o.append([T[cur[0]],0,' '.join(A[m] for m in cur)]); cur=[]
        o[-1][1]=b+.14
    for i in range(len(o)-1): o[i][1]=o[i][1] or o[i+1][0]
    return o
CAP=caps()
def at(k,w=None,o=0.,n=0):
    if w is None: return T_[k][0]+o
    return [q[1] for q in W_ if q[3]==k and re.sub(r'\W','',q[0].lower()).startswith(w)][n]+o
TT=[(-.3,at('k2',None,-.1),['NAPOLEON LOST','TO THIS MACHINE'],1),(at('k3',None,.1),at('k3','and',0),['THE PROMISE'],0),(at('k5','gears',-.1),at('k5','nothing',-.1),['ONLY GEARS'],0),(at('k7','paris',-.1),at('k7','beats',-.15),['PARIS'],0),(at('k7','beats',-.1),at('k8',None,-.1),['BYE, BEN FRANKLIN'],0),(at('k8','napoleon',-.1,1),at('k9',None,-.1),['HE CHEATS'],2),(at('k9','illegal',-.1),at('k9','machine',-.2),['CHEAT 1'],2),(at('k9','again',-.2),at('k9','again',-.2,1),['CHEAT 2'],2),(at('k9','again',-.15,1),at('k10',None,-.1),['CHEAT 3'],2),(at('k11','magnets',-.15),at('k11','child',-.35),['MAGNETS?'],0),(at('k11','child',-.15),at('k11','evil',-.35),['A CHILD?'],0),(at('k11','evil',-.15),at('k12',None,-.15),['A GHOST?'],0),(at('k12','guy',-.05),at('k13',None,-.1),["JUST A GUY"],1),(at('k15b',None,.25),at('k16',None,-.1),['HI.'],0)]
COL=((255,248,226),(255,206,84),(255,120,96))
def overlay(T):
    A=np.zeros((H,W,4),np.uint8); s=skia.Surface(A); c=s.getCanvas(); pk.setc(c)
    for a,b,L,k in TT:
        if a<=T<b:
            u=sp((T-a),2.1,8) if T-a<1 else 1; n=len(L)
            for i,q in enumerate(L):
                z=min(150,fit(q,880)); y=(1270 if q.startswith('CHEAT') or q=='HI.' else 1335 if q=="JUST A GUY" else 330 if n==1 else 300)+i*z*1.12; col=COL[1] if (k==1 and i==n-1) else COL[2] if k==2 else COL[0]; m=tw(q,z)
                with at_(W/2,y,u,-1.5): f=F('dela',z); c.drawString(q,-m/2+5,8,f,ST((24,8,8),z*.17)); c.drawString(q,-m/2,0,f,ST((24,8,8),z*.17)); c.drawString(q,-m/2,0,f,P(col))
    for a,b,x in CAP:
        if a<=T<b: z=50; m=tw(x,z,'leagueb'); f=F('leagueb',z); c.drawString(x,W/2-m/2+2,1456,f,ST((18,8,8),14)); c.drawString(x,W/2-m/2,1452,f,ST((18,8,8),12)); c.drawString(x,W/2-m/2,1452,f,P((255,250,236)))
    s.flushAndSubmit(); return A
at_=pk.at
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.20*np.clip((((xx/W-.5)**2)*1.5+((yy/H-.5)**2)*2.0)*2-.25,0,1))[...,None]
GR_=[np.random.default_rng(i).normal(0,1,(H//2,W//2)).astype(np.float32) for i in range(6)]; GR_=[cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*3.0 for g in GR_]
def grade(im,i):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(im,(0,0),1.6); im=cv2.addWeighted(im,1.42,b,-.42,0).astype(np.float32)
    dx,dy=.9*math.sin(i*2.3),.9*math.cos(i*1.7); im=cv2.warpAffine(im,np.float32([[1.004,0,dx-2],[0,1.004,dy-4]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    hl=cv2.GaussianBlur(np.clip(im-205,0,50),(0,0),14); im=im+hl*np.float32([.35,.55,.9]); x=np.clip(im/255,0,1); x=x**.94; g=x@np.float32([.114,.587,.299]); x=g[...,None]+(x-g[...,None])*1.20; return np.clip(x*255*VG*(1+.012*math.sin(i*1.9))+GR_[i%6],0,255).astype(np.uint8)
def video(out,fps=24):
    N=int(END*fps); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i','/home/claude/turk/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v','9000k','-maxrate','18M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE); last=-1
    for f in range(N):
        i=f*12//fps
        if i!=last:
            q=f'/home/claude/turk/ins/{i:04d}.jpg'; q=q if os.path.exists(q) else f'/home/claude/turk/fr/{i:04d}.jpg'; im=cv2.imread(q); base=grade(im if im is not None else np.zeros((1152,648,3),np.uint8),i); last=i
        o=overlay(f/fps); a=o[...,3:].astype(np.float32)/255; p.stdin.write(np.clip(base*(1-a)+o[...,2::-1],0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def mix():
    import importlib.util,scipy.signal as sg; sys.path.insert(0,'/home/claude/ink'); s_=importlib.util.spec_from_file_location('cf','/home/claude/ink/coat/film.py'); m=importlib.util.module_from_spec(s_); s_.loader.exec_module(m); FX=m.FXS; SR=m.SR; Y=m.Y; j=m.j
    v,sr=sf.read(V+'vo.wav'); v=sg.resample_poly(v,SR,sr); N=int(END*SR); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]
    a,b=[int(q*SR) for q in T_['k17'][:2]]; w=v[a:b+4000].copy(); t=np.arange(len(w))/SR; w=.55*w+.6*Y.bp(w*(1+.6*np.sign(np.sin(2*np.pi*62*t))),240,2300); v[a:b+4000]=np.tanh(w*1.3)   # the voice box: a little mechanical
    tok=lambda f=1.:(lambda t:Y.norm(np.sin(2*np.pi*310*f*t)*np.exp(-t*60)+.6*np.sin(2*np.pi*740*f*t)*np.exp(-t*90)+.3*Y.lp(Y.nz(.12)[:len(t)],2500)*np.exp(-t*80)))(np.arange(int(.12*SR))/SR)
    FX.update(tok=tok,tok2=lambda:tok(.8),rattle=lambda:j(*[(i*.045+.02*(i%3),tok(.8+.12*(i%6)),.9-.03*i) for i in range(24)]),hops=lambda:j(*[(i*.21,tok(.6),.8) for i in range(3)]),gearx=lambda:j(*[(i*.10,Y.lp(tok(1.5),2600),.5) for i in range(14)]),thump=lambda:j((0,FX['thud1'](),1),(.02,tok(.45),.7)),front=lambda:j((0,FX['creak'](),.35),(.34,FX['thud1'](),1),(.35,tok(.4),.9),(.47,tok(.5),.5)))
    fx=np.zeros((N,2))
    def put(t,n,g,pan=0.): x=FX[n](); i=max(0,int(t*SR)); x=x[:max(0,N-i)]*g; fx[i:i+len(x),0]+=x*(1-max(0,pan)); fx[i:i+len(x),1]+=x*(1+min(0,pan))
    Q=[(.35,'tok',.8),(at('k1','beats'),'tok2',.9),(at('k1','beats',.08),'hops',.4),(at('k2',None,.0),'whoosh',.4),(at('k2','computers'),'hops',.35),(at('k2','telephones'),'hops',.35),(at('k2','how',-.1),'thump',.6),(at('k3','tell'),'hops',.3),(at('k3','seventeen' if any(w[3]=='k3' and w[0].lower().startswith('sev') for w in W_) else '1770',-.1),'engine2',.35),(at('k4',None,.9),'tok2',.5),(at('k5','opens',-.1),'creak',.45),(at('k5','holds',-.1),'whoosh',.3),(at('k5','gears',-.3),'gearx',.5),(at('k6',None,.8),'tok',.5),(at('k6','win' if any(w[3]=='k6' and w[0].lower().startswith('win') for w in W_) else 'he',-.35),'tok',.9),(at('k7','beats',-.1),'tok',.8),(at('k7','beats',.7),'thump',.9),(at('k8','sits',-.3),'hops',.5),(at('k8','cheats',-.1),'boing',.2),(at('k9',None,.45),'tok2',.7),(at('k9','puts',.4),'tok',.8),(at('k9','again',-.05),'tok2',.7),(at('k9','again',.45),'tok',.8),(at('k9','again',0,1),'tok2',.7),(at('k9','again',.35,1),'tok',.8),(at('k10','wipes',-.05),'whoosh',.8),(at('k10','wipes',.08),'rattle',1.),(at('k10','wipes',.5),'rattle',.5),(at('k11','magnets',-.05),'clang',.22),(at('k11','child',-.2),'hops',.6),(at('k11','evil',-.3),'wind1',.6),(at('k12','guy',-.2),'front',1.),(at('k12','guy',.35),'ding',.3),(at('k13','opens',-.1),'creak',.4),(at('k13','slides'),'brush',.5),(at('k13','lights',-.1),'scrib',.35),(at('k13','magnets'),'gearx',.35),(at('k14',None,.5),'bubble',.0),(at('k15'),'cheer',.45),(at('k15',None,1.3),'hops',.5),(at('k15b',None,.15),'creak',.45),(at('k16','fire',-.3),'boom',.6),(at('k17',None,-.5),'tok2',.4),(at('k17',None,1.0),'thump',.7)]
    [put(t,n,g*.6,(.2,-.2,0)[i%3]) for i,(t,n,g) in enumerate(Q)]; fi=Y.fire(12)*.10; a=int(at('k16','fire',-.3)*SR); n=min(len(fi),N-a-int(.75*SR)); fe=np.minimum(1,np.arange(n)/(SR*.4))*np.minimum(1,np.arange(n)[::-1]/(SR*.15)); fx[a:a+n]+=(fi[:n]*fe)[:,None]
    e=np.sqrt(sg.sosfiltfilt(sg.butter(1,5,'low',fs=SR,output='sos'),v**2).clip(0)); o=v[:,None]+fx*(1-.5*np.clip(e/.06,0,1))[:,None]; sf.write('/tmp/tm.wav',np.tanh(o*.95),SR); subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/tm.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','/home/claude/turk/mix.wav'],check=True)
if __name__=='__main__':
    if sys.argv[1]=='mix': mix()
    elif sys.argv[1]=='stills':
        I=[]
        for i in map(int,sys.argv[3:]):
            b=grade(cv2.imread(f'/home/claude/turk/fr/{i:04d}.jpg'),i); o=overlay(i/12+.25); a=o[...,3:]/255.; I.append(cv2.resize(np.clip(b*(1-a)+o[...,2::-1],0,255).astype(np.uint8),(405,720),interpolation=cv2.INTER_AREA))
        cv2.imwrite(sys.argv[2],np.hstack(I))
    else: video(sys.argv[2])
