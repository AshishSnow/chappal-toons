"""music (own swing tune, rendered from the free TimGM6mb soundfont) + effects + voices -> mix.wav"""
import sys,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink','/home/claude/ink/beaver']
from cut import FXS,j,Y,SR
import film as F
from film import at_,e_,SH,END
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}
# ------------------------------------------------- music
BPM=196; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,32),(1,26),(2,71),(3,45),(4,58),(5,48)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0,True) if 'is_drums' in ts.Synth.program_select.__code__.co_varnames else syn.program_select(9,sid,128,0)
EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,v)); EV.append((t+d,0,ch,k,0))
ch_=[(0,'m'),(0,'m'),(5,'m'),(7,'7')]  # D minor swing
TUNE=[(0,74),(1,77),(1.67,76),(2,74),(3,69),(4,72),(4.67,74),(6,69),(8,67),(8.67,69),(9,70),(10,74),(11,72),(12,73),(12.67,76),(13,79),(14,76)]
rng=np.random.default_rng(4)
def groove(a,b,lv=1.,tune=True,drum=True,root=38,bass=True,start=0,up=0):
    t=a; k=start
    while t<b-.05:
        bar=(k//4)%4; r,q=ch_[bar]; R0=root+r+up; third=3 if q=='m' else 4; seq=[0,third,7,10 if bar%2 else 9]
        if bass: n(t,0,R0+seq[k%4]-(12 if R0+seq[k%4]>50 else 0),int(96*lv),B*.85)
        if k%2==1: [n(t,1,R0+24+x,int(52*lv),B*.22) for x in(third,7,10)]
        if drum:
            n(t,9,42 if k%2==0 else 44,int(58*lv),.05); k%2==0 and n(t,9,36,int(70*lv),.05); k%2==1 and (n(t,9,38,int(64*lv),.05),n(t+B*.667,9,42,int(44*lv),.05))
        if tune and k%16==0: 
            for o,p in TUNE: t+o*B<b-.1 and n(t+o*B,2,p+up,int(74*lv),B*.55)
        t+=B; k+=1
def stab(t,ps=(50,57,62,65,69),v=90,d=.16): [n(t,4,p,v,d) for p in ps]; n(t,9,38,80,.05); n(t,9,36,100,.05); n(t,0,ps[0]-12,100,.3)
T=lambda k,o=0.:at_(k,None,o)
groove(0,T('a2',-.10),.8,tune=False); stab(S['s2'],v=80)
groove(T('b1',-.12),T('c1',-.1),.8); stab(T('c1',.02)); stab(T('c1',.02)+B*1.5)
groove(S['s9'],T('c3',-.1),.85,up=0); stab(T('c3')); stab(e_('c3',-.05),v=70)
groove(T('d1'),at_('d1','and',-.08),.8); groove(at_('d1','and',.3),T('d2',-.25),.5,tune=False,drum=False); n(at_('d1','and',.34),3,74,70,.1); n(at_('d1','and',.34)+B,3,69,70,.1)
stab(T('d3')) ; groove(T('e1'),T('e2',-.12),.8,up=2); n(T('e2',.5),0,38,90,.3); stab(S['s20']+.02,v=70); stab(at_('e3','geronimo'),v=110,d=.5)
groove(S['s21'],S['s23'],1.,tune=True,up=5); stab(S['s23']+.52,v=110); stab(T('f2'),v=90)
groove(S['s25'],S['s38'],1.05,up=5,tune=True)
stab(S['s38']+.34,v=80); n(S['s38']+.9,3,62,70,.2); n(S['s38']+1.2,3,57,70,.2); groove(S['s39'],T('h2',-.1),.45,tune=False,drum=False)
groove(T('i1'),e_('i2',-.5),.8,up=0); 
t0=e_('i2',.10); [n(t0+i*.045,1,86-i,70,.05) for i in range(20)]
stab(S['s44']+.34,v=80); groove(S['s44']+.6,S['s45'],.7,tune=False); [n(S['s45']+i*B*2,3,p,64,.12) for i,p in enumerate((62,57,62,57))]
# silence for "nobody comes"; then it opens up
w=e_('j4',.18); [n(w,5,p,64,T('k1')-w+.5) for p in(50,57,62,66,69)]; [n(w+i*.07,3,p,70,.3) for i,p in enumerate((62,66,69,74,78,81))]
ch_=[(0,'7'),(5,'7'),(0,'7'),(7,'7')]; TUNE=[(0,74),(1,78),(1.67,76),(2,74),(3,69),(4,71),(4.67,74),(6,71),(8,74),(8.67,78),(9,81),(10,78),(11,74),(12,76),(12.67,79),(13,76),(14,73)]
groove(T('k1'),T('k2',-.1),.9); groove(T('k2'),T('k3',-.30),.4,tune=False,drum=False)
stab(e_('k3',.02),(50,57,62,66,71),100,.3); stab(e_('k3',.42)+.36,(50,57,62,66,71),110,.5)
EV.sort(key=lambda e:(e[0],e[1])); out=[]; cur=0
for t,on,c,k,v in EV:
    m=int(t*SR)-cur
    if m>0: out.append(np.frombuffer(bytes(syn.generate(m)),np.float32).reshape(-1,2)); cur+=m
    syn.noteon(c,k,min(127,v)) if on else syn.noteoff(c,k)
out.append(np.frombuffer(bytes(syn.generate(SR*2)),np.float32).reshape(-1,2)); mu=np.concatenate(out); mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]
lp=sg.butter(2,6500,'low',fs=SR,output='sos'); mu=sg.sosfilt(lp,mu,axis=0); mu/=np.percentile(np.abs(mu),99.5); mu[int((T('j2')+.9)*SR):int((e_('j4',.16))*SR)]*=.0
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
put(0,air(1.2),.30); put(S['s2'],FXS['planeby'](1.1),.45); put(S['s2']+.3,pop(),.5); put(S['s2']+.34,fall(.7),.22); put(S['s3'],air(dur('s3')),.34)
[put(S['s4']+i*.09,pop(),.28,(-.4,0,.4)[i]) for i in range(3)]
c=.62*dur('s5'); put(S['s5'],chew(c),.30,.4); put(S['s5']+c,FXS['creak'](),.45,.3); put(S['s5']+c+.34,thud(80),.9,.2); put(S['s5']+c+.34,FXS['leaves'](),.3,.2)
[put(S['s6']+i*.26,tok(.7),.4) for i in range(3)]; put(S['s6']+.1,wh(),.4,.4); put(S['s7']+.25,tok(.8),.6); put(S['s7']+.05,boing(),.16)
put(S['s8']+.1,wh(),.4); put(S['s8']+.42,thud(),.7); b=.42*dur('s9'); put(S['s9']+b,boing(),.4); put(S['s9']+b+.05,rise(.35),.2,-.5); put(S['s9']+b+.1,rise(.35),.2,.5); put(S['s9']+b+.42,thud(110),.5); put(at_('c2','everybody'),thud(70),.6)
put(S['s11'],rise(.18),.3); put(S['s11']+.12,pop(),.6); [put(S['s12']+.05*i+.1,Y.cloth(),.35) for i in range(6)]; put(S['s12']+.3,rise(.16),.25)
put(S['s13'],wh(),.7); put(S['s13']+.1,chew(dur('s13')-.4),.16); put(S['s14'],tok(.5),.6); put(S['s15'],pop(),.5)
[put(S['s16']+.06+i*.143,tok(.9+.1*(i%2)),.65) for i in range(4)]; put(S['s17'],fall(.22),.25); put(S['s17']+.24,wood(),1.); put(S['s17']+.3,boing(),.2); [put(S['s18']+i*.35,tok(1.3),.3,.3) for i in range(4)]
put(S['s19'],tok(.5),.6); g=at_('e3','geronimo'); put(g-.24,fall(.22),.2); put(g,FXS['clang'](),.20); put(g,thud(),.6)
def kk(a): put(a,FXS['planeby'](.5),.3); put(a+.10,pop(),.55)
def ld(a,g=.8): put(a,wood(),g); put(a+.05,boing(),.12)
kk(S['s21']); put(S['s22'],air(dur('s22')),.34); put(S['s22'],fall(1.4),.14); put(S['s23'],Y.cloth(.3),.5); ld(S['s23']+.52,1.); put(S['s24'],FXS['cheer'](),.12)
put(S['s25'],run(.6),.5); put(S['s26'],wh(),.5); put(S['s26']+.13,tok(.6),.9); put(S['s26']+.17,rise(.15),.25,-.5)
kk(S['s28']); ld(S['s29']+.16); put(S['s30'],run(.55),.5); put(S['s31'],wh(),.5); put(S['s31']+.13,Y.cloth(),.8); put(S['s31']+.17,rise(.15),.25,-.5)
kk(S['s33']-.05); ld(S['s34']+.10); put(S['s35'],FXS['leaves'](),.3); put(S['s35'],run(.4),.4); put(S['s36'],rise(.12),.3); put(S['s36']+.08,pop(),.7)
for i in range(4): a=S[f's37_{i}']; put(a,pop() if i%2==0 else wood(),.55)
ld(S['s38']+.34); b=at_('h1','back',-.1); [put(S['s39']+i*.22,tok(.6),.3) for i in range(int((b-S['s39'])/.22))]; put(b,rise(.16),.15); put(b+.22,thud(120),.5); put(at_('h1','box',.05),wood(),.7)
[put(S['s41']+i*.24,tok(.7),.28) for i in range(4)]; put(at_('i1','with',-.1),wh(),.4); g=e_('i2',.10); put(g,FXS['creak'](),.4); put(g+.12,wh(),.6); put(g+.15,fall(.5),.25)
ld(S['s44']+.34); r=at_('j1','ladies',-.1); [(put(r+i*.13,rise(.14),.22,.3),put(r+i*.13+.05,run(.3),.35,.5)) for i in range(3)]
w_=S['s46']+1.0; put(w_,Y.wind(e_('j4',.2)-w_),.16); put(S['s47']+.3,FXS['leaves'](),.06)
[put(S['s49']+i*.045,pop(),.16,(i%5-2)*.3) for i in range(10)]; [(put(at_('k1',q,-.02),wood(),.6)) for q in('houses','dams')]; [put(at_('k1','babies')+i*.04,pop(),.25,(i%5-2)*.3) for i in range(7)]
put(S['s52']+.16,tok(1.2),.6); v=e_('k3',.42); put(v-.05,FXS['planeby'](1.3),.6); put(v+.20,rise(.1),.25); put(v+.34,wood(),1.); put(v+.74,FXS['creak'](),.3)
# ------------------------------------------------- mix
v,sr=sf.read(F.V+'vo.wav'); v=sg.resample_poly(v,SR,sr); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),v**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=v[:,None]*1.05+mu*.105*dk+fx*.30*(1-.35*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.12*SR):]=np.linspace(1,0,int(.12*SR)); o*=f[:,None]
sf.write('/tmp/bm.wav',np.tanh(o*1.2)/1.2,SR); sf.write('/tmp/mu.wav',mu*.3,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/bm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
