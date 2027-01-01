"""titles, captions, colour, sound, join"""
import sys,json,re,subprocess,os; sys.path[:0]=['/home/claude/ink/poster']
import pk; from pk import *
import soundfile as sf
V='/home/claude/ink/napo/'; T_={k:(a,b,x) for k,a,b,x in json.load(open(V+'vo.json'))}; W_=json.load(open(V+'words.json')); END=T_['e3'][1]+1.5
WHO_=lambda k:dict(zip(T_,'n b b a b a b b a b b a b b n a b'.split()))[k]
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
            rest_=next((m for m in range(i,len(A)) if A[m][-1] in '.?!' or (A[m][-1]==',' and sum(len(z)+1 for z in A[m+1:])>8 and len(A[m])+m*2>6)),len(A)-1); left=sum(len(A[m])+1 for m in range(i+1,rest_+1)); tot=n+left
            if i==rest_ or (tot>25 and n>=tot/2-3 and left>7): o.append([T[cur[0]],0,' '.join(A[m] for m in cur)]); cur=[]
        o[-1][1]=b+.14
        [q.append(WHO_(k)) for q in o if len(q)==3]
    for i in range(len(o)-1): o[i][1]=o[i][1] or o[i+1][0]
    return o
CAP=caps(); FITF=0
def at(k,w=None,o=0.,n=0):
    if w is None: return T_[k][0]+o
    return [q[1] for q in W_ if q[3]==k and re.sub(r'\W','',q[0].lower()).startswith(w)][n]+o
TT=[(-.3,at('a1','chess',-.04),['NAPOLEON','VS A TABLE'],1),(at('b1',None,-.3),at('b2',None,-.1),['CHEAT 1'],2),(at('c1',None,-.1),T_['c1'][1]+.2,['CHEAT 2'],2),(T_['c3'][1]+1.98,T_['c3'][1]+2.9,['CHEAT 3'],2),(at('e1',None,-.05),at('e2',None,-.12),['GAME 2'],0),(at('e2',None,.0),T_['e2'][1]+.1,['19 MOVES'],1)]
WHO={k:w for k,w in zip(T_,'n b b a b a b b a b b a b b n a b'.split())}; CC=dict(n=(255,250,236),b=(255,210,92),a=(150,240,214))
COL=((255,248,226),(255,206,84),(255,120,96))
def overlay(T):
    A=np.zeros((H,W,4),np.uint8); s=skia.Surface(A); c=s.getCanvas(); pk.setc(c)
    for a,b,L,k in TT:
        if a<=T<b:
            u=sp((T-a),2.1,8) if T-a<1 else 1; n=len(L)
            for i,q in enumerate(L):
                z=min(150,fit(q,880)); y=(1355 if q=='19 MOVES' else 1270 if q=='CHEAT 1' else 330 if n==1 else 300)+i*z*1.12; col=COL[1] if (k==1 and i==n-1) else COL[2] if k==2 else COL[0]; m=tw(q,z)
                with at_(W/2,y,u,-1.5): f=F('dela',z); c.drawString(q,-m/2+5,8,f,ST((24,8,8),z*.17)); c.drawString(q,-m/2,0,f,ST((24,8,8),z*.17)); c.drawString(q,-m/2,0,f,P(col))
    for a,b,x,w in CAP:
        if a<=T<b: z=min(74,fit(x,900,'leagueb')) if FITF else 74; m=tw(x,z,'leagueb'); f=F('leagueb',z); c.drawString(x,W/2-m/2+2,1456,f,ST((18,8,8),14)); c.drawString(x,W/2-m/2,1452,f,ST((18,8,8),12)); c.drawString(x,W/2-m/2,1452,f,P(CC[w]))
    s.flushAndSubmit(); return A
at_=pk.at
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=(1-.20*np.clip((((xx/W-.5)**2)*1.5+((yy/H-.5)**2)*2.0)*2-.25,0,1))[...,None]
GR_=[np.random.default_rng(i).normal(0,1,(H//2,W//2)).astype(np.float32) for i in range(6)]; GR_=[cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*3.0 for g in GR_]
def grade(im,i):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(im,(0,0),1.6); im=cv2.addWeighted(im,1.42,b,-.42,0).astype(np.float32)
    dx,dy=.9*math.sin(i*2.3),.9*math.cos(i*1.7); im=cv2.warpAffine(im,np.float32([[1.004,0,dx-2],[0,1.004,dy-4]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    hl=cv2.GaussianBlur(np.clip(im-205,0,50),(0,0),14); im=im+hl*np.float32([.35,.55,.9]); x=np.clip(im/255,0,1); x=x**.94; g=x@np.float32([.114,.587,.299]); x=g[...,None]+(x-g[...,None])*1.20; return np.clip(x*255*VG*(1+.012*math.sin(i*1.9))+GR_[i%6],0,255).astype(np.uint8)
def video(out,fps=24):
    N=int(END*fps); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i','/home/claude/turk/mixn.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v','9000k','-maxrate','18M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE); last=-1
    for f in range(N):
        i=f*12//fps
        if i!=last:
            q=f'/home/claude/turk/fn/{i:04d}.jpg'; im=cv2.imread(q); base=grade(im if im is not None else np.zeros((1152,648,3),np.uint8),i); last=i
        o=overlay(f/fps); a=o[...,3:].astype(np.float32)/255; p.stdin.write(np.clip(base*(1-a)+o[...,2::-1],0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
def mix():
    import importlib.util,scipy.signal as sg; sys.path.insert(0,'/home/claude/ink'); s_=importlib.util.spec_from_file_location('cf','/home/claude/ink/coat/film.py'); m=importlib.util.module_from_spec(s_); s_.loader.exec_module(m); FX=m.FXS; SR=m.SR; Y=m.Y; j=m.j
    v,sr=sf.read(V+'vo.wav'); v=sg.resample_poly(v,SR,sr); N=int(END*SR); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]
    tok=lambda f=1.:(lambda t:Y.norm(np.sin(2*np.pi*310*f*t)*np.exp(-t*60)+.6*np.sin(2*np.pi*740*f*t)*np.exp(-t*90)+.3*Y.lp(Y.nz(.12)[:len(t)],2500)*np.exp(-t*80)))(np.arange(int(.12*SR))/SR)
    FX.update(tok=tok,tok2=lambda:tok(.8),rattle=lambda:j(*[(i*.045+.02*(i%3),tok(.8+.12*(i%6)),.9-.03*i) for i in range(24)]),hops=lambda:j(*[(i*.21,tok(.6),.8) for i in range(3)]),gearx=lambda:j(*[(i*.10,Y.lp(tok(1.5),2600),.5) for i in range(14)]),thump=lambda:j((0,FX['thud1'](),1),(.02,tok(.45),.7)),front=lambda:j((0,FX['creak'](),.35),(.34,FX['thud1'](),1),(.35,tok(.4),.9),(.47,tok(.5),.5)))
    fx=np.zeros((N,2))
    def put(t,n,g,pan=0.): x=FX[n](); i=max(0,int(t*SR)); x=x[:max(0,N-i)]*g; fx[i:i+len(x),0]+=x*(1-max(0,pan)); fx[i:i+len(x),1]+=x*(1+min(0,pan))
    ce=T_['c3'][1]; d1=at('d1'); b3=T_['b3'][1]+.2; c1e=T_['c1'][1]+.22
    Q=[(.0,'hops',.0),(.05,'whoosh',.35),(.60,'thump',.7),(at('a1','chess',.25),'creak',.25),(at('a1','chess',1.05),'creak',.25),(T_['a2'][1]+.50,'tok2',.5),(T_['a2'][1]+.72,'creak',.28),(at('b1',None,-.30),'brush',.4),(at('b1',None,.12),'tok',.9),(b3+.35,'tok2',.5),(b3+.98,'tok',1.),(at('b4',None,-.25),'tok2',.0),(T_['b5'][1]+.55,'brush',.35),(at('c1',None,.2),'tok',.7),(c1e+.55,'tok2',.5),(c1e+1.2,'tok',1.),(at('c2'),'hops',.35),(ce+.35,'creak',.25),(ce+1.2,'creak',.22),(ce+1.72,'brush',.35),(ce+2.25,'tok',.7),(ce+2.62,'whoosh',.9),(ce+2.72,'rattle',1.1),(ce+3.15,'rattle',.6),(ce+3.5,'hops',.35),(d1-1.05+.42,'tok',1.),(at('d2'),'whoosh',.4),(at('d2',None,.34),'thump',.6),(at('e1',None,.0),'gearx',.5),(at('e1',None,.9),'rattle',.35),(at('e1',None,1.9),'gearx',.5),(at('e2',None,.22),'thump',.6),(T_['e2'][1]+.38,'tok2',.3),(T_['e2'][1]+.68,'tok2',.3),(at('e3',None,-.15),'creak',.3),(T_['e3'][1]+1.1,'tok',.8)]
    [put(t,n,g*.6,(.2,-.2,0)[i%3]) for i,(t,n,g) in enumerate(Q)]; room=Y.lp(Y.nz(END+1)[:N],420)*.006; fx+=np.pad(room,(0,max(0,N-len(room))))[:N,None]
    e=np.sqrt(sg.sosfiltfilt(sg.butter(1,5,'low',fs=SR,output='sos'),v**2).clip(0)); o=v[:,None]+fx*(1-.5*np.clip(e/.06,0,1))[:,None]; sf.write('/tmp/tm.wav',np.tanh(o*.95),SR); subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/tm.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','/home/claude/turk/mixn.wav'],check=True)
if __name__=='__main__':
    if sys.argv[1]=='mix': mix()
    elif sys.argv[1]=='stills':
        I=[]
        for i in map(int,sys.argv[3:]):
            b=grade(cv2.imread(f'/home/claude/turk/fn/{i:04d}.jpg'),i); o=overlay(i/12+.25); a=o[...,3:]/255.; I.append(cv2.resize(np.clip(b*(1-a)+o[...,2::-1],0,255).astype(np.uint8),(405,720),interpolation=cv2.INTER_AREA))
        cv2.imwrite(sys.argv[2],np.hstack(I))
    else: video(sys.argv[2])
