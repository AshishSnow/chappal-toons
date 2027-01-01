"""music (own swing tune, rendered from the free TimGM6mb soundfont) + effects + voices -> mix.wav"""
import sys,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink','/home/claude/ink/riegels']
from cut import FXS,j,Y,SR
import film as F
from film import at_,e_,SH,END
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}
# ------------------------------------------------- music: our own college march, B flat
def dur_(k): a=S[k]; return min([b for b,_ in SH if b>a+1e-6]+[END])-a
BPM=176; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,58),(1,57),(2,56),(3,72),(4,61),(5,48),(6,13),(7,71)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0)
EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,v)); EV.append((t+d,0,ch,k,0))
CH=[(0,'M'),(0,'M'),(7,'7'),(0,'M'),(5,'M'),(0,'M'),(2,'7'),(7,'7')]
TUNE=[(0,65),(.5,65),(1,70),(2,74),(2.5,72),(3,70),(4,72),(4.5,74),(5,75),(5.5,72),(6,74),(7,70),(8,75),(8.5,74),(9,75),(9.5,79),(10,77),(11,74),(12,76),(12.5,74),(13,72),(13.5,70),(14,69),(14.5,72),(15,77)]
SWT=[(0,70,1.6),(2,74,1.6),(4,77,1.4),(6,74,1.6),(8,79,1.6),(10,77,1.6),(12,76,1.6),(14,72,1.8)]
def groove(a,b,lv=1.,tune=True,drum=True,bass=True,start=0,up=0,lead=2,chop=True):
    t=a; k=start
    while t<b-.05:
        r,q=CH[(k//2)%8]; R0=46+r+up; R0-=12*(R0>50); third=4
        if bass: n(t,0,(R0 if k%2==0 else R0-5),int(104*lv),B*.6)
        if chop: [n(t+B*.5,1,x,int(58*lv),B*.25) for x in sorted({R0+12,R0+12+third,R0+12+(10 if q=='7' else 7)})]
        if drum:
            k%2==0 and n(t,9,36,int(84*lv),.05); n(t+B*.5,9,38,int(56*lv),.05); n(t+B*.75,9,38,int(38*lv),.05); k%2==1 and n(t,9,38,int(66*lv),.05); k%16==0 and n(t,9,49,int(56*lv),.3)
        if tune and k%16==0:
            for o,p in TUNE: t+o*B<b-.1 and (n(t+o*B,lead,p+up,int(82*lv),B*.45),lead==2 and n(t+o*B,3,p+12+up,int(44*lv),B*.4))
        t+=B; k+=1
def stab(t,ps=(58,62,65,70,74),v=96,d=.16): [n(t,4,p,v,d) for p in ps]; n(t,9,49,70,.3); n(t,9,36,110,.05); n(t,0,ps[0]-12,105,.3)
def roll(a,b,v0=30,v1=90): 
    t=a
    while t<b: n(t,9,38,int(v0+(v1-v0)*(t-a)/max(.01,b-a)),.03); t+=.045
T=lambda k,o=0.:at_(k,None,o)
groove(0,T('a3',-.06),1.); stab(T('a3')); stab(T('a4'),(53,57,60,65,69))
roll(T('b1',-.10),T('b1',.25),40,80); groove(T('b1',.25),S['s9']+.42*dur_('s9'),.85); 
n(S['s9']+.42*dur_('s9'),0,34,110,.5); groove(S['s10'],at_('b2','not',-.05),.7,lead=7,start=8); [n(at_('b2','not',.02)+i*.13,1,p,80,.12) for i,p in enumerate((58,57,56,55))]
[n(T('b3',-.05)+i*.05,6,p,54,.3) for i,p in enumerate((65,70,74,77,82))]
groove(T('c1',-.05),S['s14'],.8,tune=False); roll(S['s14'],S['s14']+.5*dur_('s14')); stab(T('c3'),(58,62,65,70,77),110,.5)
groove(S['s16'],at_('c4','hits',-.05),1.); [n(S['s17']+i*.045,6,70+(i*5)%17,60,.06) for i in range(14)]
roll(S['s18'],S['s18']+.26,50,100); groove(S['s18']+.26,S['s19'],1.05,up=2); stab(at_('c5','that'),(53,57,60,63,69),90,.12); stab(at_('c5','way',.02),(52,56,59,62,68),100,.5)
groove(T('d1',-.02),T('d3',-.10),1.05,up=2); stab(at_('d3','am'),(55,58,61,64,70),90,.2)
groove(T('d4'),T('d5',-.14),1.0,up=2); [n(at_('d5','every')+i*B*2,0,p,70,.2) for i,p in enumerate((41,36,41,36))]
groove(T('e1'),T('e2',-.05),1.05,up=3); groove(T('e2'),S['s33_0'],1.,tune=True,up=3,start=0)
for i,q in enumerate(('s33_0','s33_1','s33_2','s33_3')): stab(S[q]+.03,tuple(p+i for p in(58,62,65,70,74)),100+i*4,.14); roll(S[q]+.2,S[q]+dur_(q)-.03,40,80)
groove(S['s34'],at_('f1','gets',.08),1.1,up=5); n(at_('f1','gets',.12),1,53,100,.1); [n(at_('f1','gets',.12)+i*.06,1,64-i*2,80,.08) for i in range(8)]
# silence from "looks up" to "Oh, no"
stab(e_('f3',.10),(46,50,53,58,62),115,.4)
groove(T('g1',.05),S['s41'],.8,tune=False); n(at_('g1','two'),6,70,80,.2); n(at_('g1','two')+.14,6,65,80,.2); [n(S['s42']+i*.42,1,p,62,.36) for i,p in enumerate((58,57,56))]
[n(T('g2')+o,5,p,54,d) for o,ps,d in((0,(58,61,65),1.0),(1.0,(56,61,65),.7)) for p in ps]; stab(S['s45']+.42,(49,52,55,58,61),80,.3)
[n(T('g3')+.1+o*.5,7,p,58,.4) for o,p in enumerate((65,70,74,77))]
roll(T('h1',-.05),T('h1',.5),40,100); groove(S['s49'],T('h2',-.12),1.1,up=3); stab(at_('h1','blocks',.08),(61,65,68,73,77),110,.3)
n(T('h2'),0,39,70,.3); n(at_('h2','one'),0,34,80,.5)
groove(T('h3'),S['s52'],.9,lead=7); [n(S['s52']+i*.12,6,p,58,.2) for i,p in enumerate((70,74,77,82,77,74,70))]; groove(at_('h3','and',-.05),e_('h3'),.8,lead=7,start=8)
roll(at_('h4','guess'),at_('h4','team',-.05),30,100); stab(at_('h4','team'),(58,62,65,70,77),112,.45)
groove(T('i1',-.05),S['s58'],1.,up=2,start=0); stab(at_('i1','same'),(53,57,60,63,69),90,.12); stab(at_('i1','thing'),(52,56,59,62,68),100,.4)
[n(T('i2')+o*B*2,5,p,56,B*2) for o,ps in enumerate(((58,62,65),(57,60,65),(55,58,62),(53,57,63))) for p in ps if T('i2')+o*B*2<T('i3',-.1)]
w=e_('i3',.05); stab(w,(58,62,65,70,74),112,.14); stab(w+B,(58,62,65,70,74),96,.12); stab(w+B*1.5,(57,60,63,65,72),96,.12); stab(w+B*2,(58,62,65,70,77),118,.7)
EV.sort(key=lambda e:(e[0],e[1])); out=[]; cur=0
for t,on,c,k,v in EV:
    m=int(t*SR)-cur
    if m>0: out.append(np.frombuffer(bytes(syn.generate(m)),np.float32).reshape(-1,2)); cur+=m
    syn.noteon(c,k,min(127,v)) if on else syn.noteoff(c,k)
out.append(np.frombuffer(bytes(syn.generate(SR*2)),np.float32).reshape(-1,2)); mu=np.concatenate(out); mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]
lp=sg.butter(2,6500,'low',fs=SR,output='sos'); mu=sg.sosfilt(lp,mu,axis=0); mu/=np.percentile(np.abs(mu),99.5); mu[int(at_('f2',None,.25)*SR):int(e_('f3',.06)*SR)]*=.0
# ------------------------------------------------- effects
tt=lambda d:np.arange(int(d*SR))/SR
def sweep(a,b,d,g=1.): t=tt(d); f=a*(b/a)**(t/d); p=2*np.pi*np.cumsum(f)/SR; return Y.norm((np.sin(p)+.25*np.sin(2*p))*np.sin(np.pi*np.minimum(1,t/d))**.5)*g
tok=lambda f=1.:(lambda t:Y.norm(np.sin(2*np.pi*310*f*t)*np.exp(-t*60)+.6*np.sin(2*np.pi*740*f*t)*np.exp(-t*90)+.3*Y.lp(Y.nz(.12)[:len(t)],2500)*np.exp(-t*80)))(tt(.12))
thud=lambda f=90,d=.35:(lambda t:Y.norm(np.sin(2*np.pi*(f*np.exp(-t*8)+30)*t)*np.exp(-t*12)+.6*Y.lp(Y.nz(d)[:len(t)],900)*np.exp(-t*26)))(tt(d))
air=lambda d,a=300,b=1600:(lambda t:Y.norm(Y.bp(Y.nz(d),a,b)[:len(t)]*(.7+.3*np.sin(2*np.pi*11*t))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.06)))(tt(d))
chew=lambda d:(lambda t:Y.norm(Y.bp(Y.nz(d),400,2200)[:len(t)]*(np.sin(2*np.pi*15*t)>0)*1.))(tt(d))
run=lambda d:j(*[(i*.06,tok(.55+.1*(i%2)),.7) for i in range(max(1,int(d/.06)))])
wood=lambda:j((0,thud(),1),(.03,tok(.5),.8),(.09,tok(.7),.6),(.14,tok(.6),.5))
fall=lambda d:sweep(1150,330,d); rise=lambda d:sweep(300,950,d); boing=FXS['boing']; pop=FXS['pop']; wh=FXS['whoosh']
fx=np.zeros((N,2))
def put(t,x,g,pan=0.):
    i=max(0,int(t*SR)); x=x[:max(0,N-i)]*g; fx[i:i+len(x),0]+=x*(1-max(0,pan)); fx[i:i+len(x),1]+=x*(1+min(0,pan))
def dur(k): a=S[k]; return min([b for b,_ in SH if b>a+1e-6]+[END])-a
def roar(d,g=1.): t=tt(d); x=Y.bp(Y.nz(d),350,1500)[:len(t)]+.7*Y.bp(Y.nz(d),700,2600)[:len(t)]; return Y.norm(x*(.75+.25*np.sin(2*np.pi*3.1*t))*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.15))*g
steps=lambda d,r=.085:j(*[(i*r,tok(.5+.12*(i%2)),.7) for i in range(max(1,int(d/r)))])
whistle=lambda d=.3:(lambda t:Y.norm(np.sin(2*np.pi*(1450+50*np.sin(2*np.pi*32*t))*t)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.04)))(tt(d))
put(0,roar(S['s5']),.34); put(0,FXS['cheer'](),.2); put(0,steps(S['s5']),.5); put(S['s4'],wh(),.5); put(S['s4']+.52,thud(),.9); put(S['s5'],boing(),.12)
put(S['s7'],roar(dur('s7'),.7),.12); put(S['s7']+.12,pop(),.5); put(S['s8'],wh(),.6); put(S['s8']+.14,thud(100),.7)
h=S['s9']+.42*dur('s9'); [put(h+i*.10,thud(80+10*i),.8) for i in range(4)]; put(h+.05,boing(),.2); put(S['s10'],FXS['cheer'](),.22)
z=at_('b2','not',-.05); put(z-.08,wh(),.4); put(z+.01,wood(),1.); put(S['s12'],rise(.3),.10)
put(S['s13'],steps(.5),.4); h=at_('c1','fumbles',-.08); put(h,thud(),1.); put(h+.04,boing(),.3); put(h,roar(1.2),.22); c=S['s14']+.5*dur('s14'); put(S['s14'],fall(c-S['s14']),.22); put(c,tok(.6),1.); put(c,thud(120),.6); put(S['s15'],rise(.2),.25)
put(S['s16'],steps(.4),.5); h=at_('c4','hits',-.02); put(h,thud(),1.1); put(h,tok(.4),.8); put(S['s17'],air(dur('s17')),.5); put(S['s17'],sweep(400,900,dur('s17')),.14)
put(S['s18'],rise(.24),.2); put(S['s18']+.26,wh(),.7); put(S['s18']+.26,steps(.7,.06),.5); put(S['s19'],pop(),.5); [put(S['s19']+.1+i*.08,tok(1.2),.25,-i*.1) for i in range(6)]
put(S['s20'],roar(S['s23']-S['s20']),.62); put(S['s20'],FXS['cheer'](),.3); put(S['s22'],steps(.6),.4)
put(S['s23'],FXS['creak'](),.15); put(S['s24'],boing(),.2); put(S['s25'],roar(dur('s25')),.42); [put(S['s25']+i*.25,thud(110),.35) for i in range(5)]
put(S['s26'],tok(.5),.5); [put(S['s27']+.15+i*.22,tok(.5),.55,(-.5,-.2,.2,.5)[i]) for i in range(4)]; put(S['s27'],steps(1.4,.09),.25)
put(S['s28'],rise(.3),.22); put(S['s28']+.34,wh(),.7); put(S['s28']+.34,steps(.9,.06),.55); put(S['s29'],steps(dur('s29')),.5); put(S['s29'],roar(S['s34']+.8-S['s29']),.20); put(S['s30'],pop(),.5); put(S['s31'],thud(140),.7); put(S['s31']+.03,boing(),.14)
put(S['s33_1'],FXS['clang'](),.12); put(S['s33_1'],thud(),.7); [put(S[q],wh(),.4) for q in('s33_0','s33_2','s33_3')]
put(S['s34'],steps(.6),.5); h=at_('f1','benny',-.22); put(h,sweep(260,700,.5),.24); put(S['s35'],FXS['creak'](),.5); put(S['s35'],thud(),.9)
put(S['s37']+.05,Y.wind(S['s38']-S['s37']+.2),.10)
put(e_('f3',.02)+.06,wood(),1.2); put(e_('f3',.08),thud(70,.5),1.1); put(e_('f3',.02),whistle(),.10)
put(S['s40']+.14,thud(130),.9); h=S['s40']+.5*dur('s40'); put(h,tok(.5),1.1); put(h,thud(),.8); put(S['s41']+.12,FXS['clang'](),.14); put(S['s42'],Y.cloth(),.4)
put(S['s44'],rise(.2),.25); put(S['s44'],air(dur('s44')+.1,600,3000),.35); put(S['s45']+.42,FXS['creak'](),.5); put(S['s45']+.42,wood(),.9)
put(S['s46'],tok(.5),.3); put(S['s48'],thud(),.8); put(S['s48'],rise(.3),.2); h=at_('h1','blocks',.06); put(S['s49'],wh(),.5); put(h,tok(.45),1.2); put(h,thud(),1.1); put(h+.05,boing(),.3); put(h,roar(.9),.4)
put(S['s50'],tok(.6),.4); [put(S['s51']+.08+i*.06,Y.cloth(.12),.3,(i%5-2)*.3) for i in range(12)]; put(S['s51'],fall(.6),.14); [put(S['s52']+.1+i*.14,pop(),.3) for i in range(5)]; w=at_('h3','neckties',-.25); put(w,boing(),.35); put(w,wh(),.4)
g=at_('h4','guess',-.05); put(g,tok(.5),.5); put(g,wh(),.3); put(S['s55'],FXS['cheer'](),.3); put(S['s55'],roar(dur('s55')+.2),.35)
put(S['s56'],roar(S['s58']-S['s56']),.34); put(S['s56'],steps(1.2),.5); put(S['s57'],wh(),.5); put(S['s58'],pop(),.5); [put(S['s58']+.08+i*.07,tok(1.2),.25,-i*.1) for i in range(6)]
put(S['s59'],wh(),.5); put(at_('i2','letter',-.1),Y.cloth(),.6); put(S['s60'],Y.cloth(.2),.5); put(S['s61'],FXS['creak'](),.3); [put(S['s61']+.2+i*.24,tok(.7),.2) for i in range(6)]; w=e_('i3',.05); put(w,FXS['cheer'](),.4); put(w,roar(1.1),.25)
# ------------------------------------------------- mix
v,sr=sf.read(F.V+'vo.wav'); v=sg.resample_poly(v,SR,sr); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),v**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=v[:,None]*1.05+mu*.105*dk+fx*.30*(1-.35*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.12*SR):]=np.linspace(1,0,int(.12*SR)); o*=f[:,None]
sf.write('/tmp/bm.wav',np.tanh(o*1.2)/1.2,SR); sf.write('/tmp/mu.wav',mu*.3,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/bm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
