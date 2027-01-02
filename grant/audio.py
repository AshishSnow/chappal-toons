"""music (own swing tune, rendered from the free TimGM6mb soundfont) + effects + voices -> mix.wav"""
import sys,math,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink','/home/claude/ink/grant']
from cut import FXS,j,Y,SR
import film as F
from film import at_,e_,SH,END
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}
# ------------------------------------------------- music: our own galop, A major: banjo, fiddle, tuba, piccolo, snare. Two rising notes answer every "Did I?"
def dur_(k): a=S[k]; return min([b for b,_ in SH if b>a+1e-6]+[END])-a
BPM=216; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,58),(1,105),(2,110),(3,72),(4,61),(5,48),(6,45),(7,70)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0)
EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,v)); EV.append((t+d,0,ch,k,0))
CH=[(0,'M'),(0,'M'),(5,'M'),(7,'7'),(0,'M'),(5,'M'),(7,'7'),(0,'M')]
TUNE=[(0,69),(.5,71),(1,73),(1.5,76),(2,81),(2.5,76),(3,73),(4,74),(4.5,76),(5,78),(5.5,81),(6,80),(6.5,78),(7,76),(8,73),(8.5,76),(9,81),(9.5,76),(10,78),(10.5,81),(11,78),(12,76),(12.5,74),(13,71),(13.5,68),(14,69),(15,76)]
WALK=[(0,57),(1,61),(2,64),(3,61),(4,62),(5,66),(6,64),(7,59),(8,57),(9,61),(10,62),(11,66),(12,64),(13,68),(14,69)]
def groove(a,b,lv=1.,tune=TUNE,drum=True,bass=True,start=0,up=0,lead=2,chop=True):
    t=a; k=start
    while t<b-.05:
        r,q=CH[(k//2)%8]; R0=45+r+up; R0-=12*(R0>50)
        if bass: n(t,0,R0 if k%2==0 else R0+(7 if R0<44 else -5),int(100*lv),B*.5)
        if chop: [n(t+B*o,1,R0+24+x,int(62*lv),B*.22) for o,x in((.5,4),(.75,7),(0,12))]
        if drum: n(t,9,38,int(44*lv),.05); n(t+B*.5,9,38,int(28*lv),.05); n(t+B*.75,9,38,int(34*lv),.05); k%2==0 and n(t,9,36,int(70*lv),.05)
        if tune and k%16==0:
            for o,p in tune: t+o*B<b-.1 and (n(t+o*B,lead,p+up,int((96 if lead!=7 else 84)*lv),B*.45),tune is TUNE and n(t+o*B,3,p+12+up,int(34*lv),B*.35))
        t+=B; k+=1
A_=(45,52,57,61,64)
def stab(t,ps=A_,v=96,d=.16): [n(t,4,p,v,d) for p in ps]; n(t,9,49,50,.3); n(t,9,36,105,.05); n(t,0,ps[0]-12,105,.3)
def roll(a,b,v0=30,v1=90):
    t=a; i=0
    while t<b: n(t,9,38,int(v0+(v1-v0)*(t-a)/max(.01,b-a)),.05); t+=.05; i+=1
T=lambda k,o=0.:at_(k,None,o)
def didi(k,v=74): t=e_(k,.06); n(t,7,52,v,.10); n(t+.13,7,57,v,.2); n(t,6,64,v,.1); n(t+.13,6,69,v,.2)
def slow(a,b,lv=.7,up=0):
    t=a; k=0
    while t<b-.1: n(t,0,(33,40)[k%2]+12+up,int(90*lv),.2); o,p=WALK[k%15]; n(t,7,p-0+up,int(80*lv),.18); n(t+.2,1,69+up,int(40*lv),.1); t+=.40; k+=1
groove(.02,T('a3',-.08),1.); n(T('a3',.35),7,45,60,.3); n(T('a4',.55),7,52,64,.14)
[n(T('b1')+i*B*2,4,p,70,B*1.6) for i,p in enumerate((57,57,61,64,61,64,69))]; [n(T('b1')+i*B,9,38,50,.05) for i in range(13)]; [n(S['s7']+.1+i*.10,6,p,60,.3) for i,p in enumerate((69,73,76,81,85))]
groove(T('b2',-.05),S['s9']+1.55,1.1,start=0); stab(at_('b3','cop',.05),v=70); slow(S['s9b'],T('b4',-.1),.6); n(T('b4',.2),7,57,60,.2); didi('b5')
groove(T('b6',-.05),T('b8',-.05),1.08,up=2); stab(T('b8'),v=84,d=.1); didi('b9')
roll(T('c1',-.08),S['s16']+.5,30,100); stab(S['s16']+.55,(45,52,57,61,69),118,.6); groove(T('c2',-.05),T('d1',-.1),1.1,up=3)
slow(T('d1',-.02),T('d2',-.1),.75); [n(T('d2')+.05,5,p,50,1.6) for p in(57,61,64,69)]
[n(T('d3')+i*.11,6,p,66,.12) for i,p in enumerate((81,80,78,76,74,73,71,69,68,69))]; groove(T('d4',-.25),S['s23'],1.15,up=3); stab(S['s23'],(41,47,53,56,59),118,.3)
[n(S['s25']+i*.11,2,88-i,int(80-i*3),.12) for i in range(14)]; n(S['s26']-.12,0,33,90,.3)
n(T('d6',.3),7,45,58,.2)
didi('d7',90); stab(T('d7',-.05),(45,52,57,61,64),60,.08)
[n(T('d8')+.05+i*.30,4,p,64,.26) for i,p in enumerate((69,73,76,73,76,81))]; n(T('d9'),0,33,84,.5); n(at_('d9','you'),0,32,84,.5); stab(at_('d9','arrest',-.0),(41,47,53,56,62),110,.5)
didi('e1',60); slow(T('e2',-.02),S['s34'],.85); groove(S['s34'],T('e3',-.08),.9); n(T('e3',.35),7,45,66,.3)
groove(T('f1',-.02),T('f2',-.1),.7,tune=WALK,lead=7); 
# the empty chair: one far away banjo for the carriage in the window
[n(S['s39']+.34+i*.07,1,(81,85,88)[i%3],int(20+18*math.sin(math.pi*i/8)),.06) for i in range(9)] if 'math' in globals() else None
[n(T('g1',.05)+i*.42,5,p,46,.6) for i,ps in enumerate(((57,61,64),(57,62,66),(56,59,64),(57,61,64))) for p in ps]; stab(at_('g1','but',-.02),(41,47,53,56,62),80,.3)
slow(T('g2',-.02),T('h1',-.1),.7,up=-2); stab(S['s45']+.3,(45,52,57,61,69),110,.5); groove(S['s45']+.5,T('h2',-.08),.85); [n(at_('h2','hide',-.1)+i*.16,7,p,64,.12) for i,p in enumerate((57,56,55,54))]
z=e_('h3',0); didi('h3',90); n(z+.40,6,88,70,.1); [n(z+.85+i*.05,6,(81,76,73,69)[i],70,.05) for i in range(4)]; stab(z+1.14,A_,104,.12); stab(z+1.14+B,(45,52,57,61,69),114,.5)
EV.sort(key=lambda e:(e[0],e[1])); out=[]; cur=0
for t,on,c,k,v in EV:
    m=int(t*SR)-cur
    if m>0: out.append(np.frombuffer(bytes(syn.generate(m)),np.float32).reshape(-1,2)); cur+=m
    syn.noteon(c,k,min(127,v)) if on else syn.noteoff(c,k)
out.append(np.frombuffer(bytes(syn.generate(SR*2)),np.float32).reshape(-1,2)); mu=np.concatenate(out); mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]
lp=sg.butter(2,6500,'low',fs=SR,output='sos'); mu=sg.sosfilt(lp,mu,axis=0); mu/=np.percentile(np.abs(mu),99.5); 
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
P=lambda s_,o,x,g,pan=0.:put(S[s_]+o,x,g,pan)
paper=lambda d=.25:Y.cloth(d)
fire=lambda d:(lambda t:Y.norm(Y.bp(Y.nz(d),200,1400)[:len(t)]*(.6+.4*np.sin(2*np.pi*7*t))+.9*Y.lp(Y.nz(d),500)[:len(t)])*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.1))(tt(d))
chug=lambda d:j(*[(i*.13,Y.bp(Y.nz(.1),250,1400)[:int(.1*SR)]*np.exp(-tt(.1)*26)[:int(.1*SR)],.9 if i%4==0 else .5) for i in range(max(1,int(d/.13)))])
crash=lambda:j((0,thud(70,.5),1),(.05,tok(.5),.8),(.10,tok(.7),.7),(.17,tok(.45),.8),(.26,tok(.6),.6),(.36,tok(.8),.4))
ding=lambda f=1500:(lambda t:Y.norm(np.sin(2*np.pi*f*t)*np.exp(-t*9)+.4*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*14)))(tt(.5))
plink=lambda f=1900:(lambda t:Y.norm(np.sin(2*np.pi*f*t)*np.exp(-t*16)+.3*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*24)))(tt(.35))
splash=lambda d=.8:(lambda t:Y.norm((Y.bp(Y.nz(d),500,3200)[:len(t)]*np.exp(-t*4)+.8*Y.lp(Y.nz(d),500)[:len(t)]*np.exp(-t*6))*np.minimum(1,t/.02)))(tt(d))
flow=lambda d:(lambda t:Y.norm(Y.bp(Y.nz(d),250,1500)[:len(t)]*(.7+.3*np.sin(2*np.pi*5*t+2*np.sin(2*np.pi*1.3*t)))*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.1)))(tt(d))
blub=lambda f=260:sweep(f,f*2.2,.11)
glug=lambda d:j(*[(i*.13,blub(200+40*(i%3)),.8) for i in range(max(1,int(d/.13)))])
clink=lambda:FXS['clang']()
snore=lambda d=.6:(lambda t:Y.norm(Y.bp(Y.nz(d),120,700)[:len(t)]*(np.sin(2*np.pi*28*t)>-.2)*np.sin(np.pi*t/d)))(tt(d))
bell=lambda d:(lambda t:Y.norm(np.sin(2*np.pi*1500*t)*(np.sin(2*np.pi*22*t)>0)+.5*np.sin(2*np.pi*2100*t)*(np.sin(2*np.pi*22*t)<0))*np.minimum(1,(d-t)/.05))(tt(d))
clop=lambda d,r=.10:j(*[(i*r+(.03 if i%4==3 else 0),tok(.62+.12*(i%4==0)),.8) for i in range(max(1,int(d/r)))])
squeal=lambda d:(lambda t:Y.norm((np.sin(2*np.pi*(1150-330*t/d+40*np.sin(2*np.pi*19*t))*t)*.6+Y.bp(Y.nz(d),900,2600)[:len(t)]*.5)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.15)))(tt(d))
neigh=lambda d=.6:(lambda t:Y.norm((lambda f:np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(4*np.pi*np.cumsum(f)/SR)+.25*np.sin(6*np.pi*np.cumsum(f)/SR))(820-430*(t/d)**1.4+70*np.sin(2*np.pi*13*t))*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.12)))(tt(d))
snort=lambda:air(.28,180,900)
ride=lambda k,g=.5,r=.085:(P(k,0,clop(dur(k),r),g),P(k,0,thud_(dur(k)),g*.4))
thud_=lambda d:j(*[(i*.17,thud(70,.12),.6) for i in range(max(1,int(d/.17)))])
ride('s1',.55); P('s1',.1,neigh(.5),.10); P('s2',0,thud(100),.6); P('s3',0,air(.7),.4); ride('s3',.35); P('s4',0,tok(.5),.5); P('s5',0,pop(),.3)
P('s6',0,ding(1100),.10); P('s7',0,thud(90),.5); P('s7',.1,snort(),.3); [P('s7',.2+i*.14,pop(),.3) for i in range(4)]; ride('s8',.6); P('s8',0,wh(),.5)
ride('s9',.45); z=at_('b3','cop',-.05); put(z,whistle(.45),.16); put(z+.1,snort(),.3); P('s9b',.1,tok(.6),.3); P('s10',0,tok(.6),.3); P('s11',0,pop(),.25)
P('s12',0,wh(),.7); ride('s12',.6); P('s12',.1,neigh(.5),.14); ride('s13',.6); P('s14',0,whistle(.25),.13); P('s15',0,pop(),.25)
P('s16',.5,thud(110),.9); P('s16',.55,FXS['cheer'](),.30); P('s16',.55,pop(),.6); ride('s17',.65); P('s17',0,neigh(.45),.10)
P('s18',0,wh(),.3); P('s18',.1,pop(),.45); P('s19',0,snort(),.2); P('s19',.1,paper(.3),.3); P('s20',0,tok(.5),.2); P('s21',0,sweep(300,900,.9),.16); P('s21',.35,pop(),.5); ride('s22',.75,.07); P('s22',0,neigh(.5),.14)
P('s23',0,thud(60,.6),1.3); P('s23',0,tok(.4),.8); P('s24',0,neigh(.55),.24); P('s25',0,squeal(1.35),.15); P('s25',0,air(1.4,200,900),.4); P('s25',1.3,crash(),.4); P('s26',0,snort(),.2)
P('s27',0,thud(110),.6); P('s27',0,boing(),.16); P('s28',0,ding(1400),.13); P('s28',.3,snort(),.25); P('s29',.1,tok(.7),.3); P('s30',0,thud(80),.5); P('s30b',0,clink(),.10); P('s31',0,neigh(.5),.16)
P('s32',0,FXS['creak'](),.25); [P('s32',.4+i*.21,thud(150,.12),.45) for i in range(3)]; P('s33',0,clop(1.3,.18),.45); ride('s34',.5,.11); P('s35',0,thud(90),.4)
z=at_('f1','20',-.06); put(z,pop(),.6); put(z+.05,thud(100),.7); P('s36',0,roar(1.2,.6),.10); P('s37',0,paper(.3),.35); P('s38',0,tok(.5),.3); P('s39',.3,clop(.6,.08),.13,.4); P('s39',0,Y.wind(.8),.06); P('s40',0,tok(.6),.25)
P('s41',0,FXS['creak'](),.2); [P('s41',.3+i*.19,tok(1.6),.12) for i in range(8)]; P('s42',0,thud(70),.5); [P('s43',i*.13,paper(.15),.45) for i in range(7)]; P('s44',0,FXS['creak'](),.45); P('s44',.1,thud(90),.6)
P('s45',0,wh(),.5); P('s45',.3,thud(90),.8); P('s45',.35,ding(1500),.14); P('s46',0,paper(.3),.3); z=e_('h3',0); put(z+.35,pop(),.7); put(z+.35,paper(.2),.5); put(z+.98,wood(),.7); put(z+1.14,boing(),.14)
# ------------------------------------------------- mix
v,sr=sf.read(F.V+'vo.wav'); v=sg.resample_poly(v,SR,sr); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),v**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=v[:,None]*1.05+mu*.105*dk+fx*.30*(1-.35*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.12*SR):]=np.linspace(1,0,int(.12*SR)); o*=f[:,None]
sf.write('/tmp/bm.wav',np.tanh(o*1.2)/1.2,SR); sf.write('/tmp/mu.wav',mu*.3,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/bm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
