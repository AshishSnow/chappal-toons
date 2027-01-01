"""music (own swing tune, rendered from the free TimGM6mb soundfont) + effects + voices -> mix.wav"""
import sys,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink','/home/claude/ink/brick']
from cut import FXS,j,Y,SR
import film as F
from film import at_,e_,SH,END
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}
# ------------------------------------------------- music: our own piano rag, F major, honky-tonk piano + tuba + banjo + clarinet
def dur_(k): a=S[k]; return min([b for b,_ in SH if b>a+1e-6]+[END])-a
BPM=196; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,58),(1,3),(2,3),(3,71),(4,105),(5,48),(6,13),(7,70)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0)
EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,v)); EV.append((t+d,0,ch,k,0))
CH=[(0,'M'),(0,'M'),(7,'7'),(7,'7'),(0,'M'),(9,'7'),(2,'7'),(7,'7')]
# the ragged tune: accents fall between the beats
TUNE=[(0,69),(.5,72),(1,77),(1.5,69),(2.5,72),(3,77),(3.5,74),(4,76),(4.5,70),(5,72),(5.5,76),(6.5,79),(7,76),(7.5,72),(8,77),(8.5,76),(9,77),(9.5,81),(10.5,78),(11,74),(11.5,78),(12,79),(12.5,77),(13,74),(13.5,71),(14,70),(14.5,72),(15,76)]
SLY=[(0,65),(1,64),(1.5,65),(3,60),(4,58),(5,57),(5.5,58),(7,55),(8,57),(9,56),(9.5,57),(11,62),(12,59),(13,62),(14,60),(15,58)]
def groove(a,b,lv=1.,tune=True,drum=True,bass=True,start=0,up=0,lead=2,chop=True,sly=False):
    t=a; k=start
    while t<b-.05:
        r,q=CH[(k//2)%8]; R0=41+r+up; R0-=12*(R0>48)
        if bass: n(t,0,(R0 if k%2==0 else R0+(7 if R0<42 else -5)),int(98*lv),B*.55)
        if chop: [n(t+B*.5,1,x,int(60*lv),B*.25) for x in (R0+12+4,R0+12+7,R0+12+(10 if q=='7' else 12))]; n(t+B*.5,4,R0+24+4,int(44*lv),B*.2)
        if drum: n(t,9,76 if k%2==0 else 77,int(46*lv),.05); n(t+B*.5,9,38,int(34*lv),.05); k%2==0 and n(t,9,36,int(62*lv),.05)
        if tune and k%16==0:
            for o,p in(SLY if sly else TUNE): t+o*B<b-.1 and (n(t+o*B,7 if sly else lead,p+up,int(84*lv),B*.45),(not sly) and n(t+o*B,3,p+up,int(46*lv),B*.4),(not sly) and n(t+o*B,2,p-12+up,int(50*lv),B*.4))
        t+=B; k+=1
def stab(t,ps=(53,57,60,65,69),v=96,d=.16): [n(t,1,p,v,d) for p in ps]; n(t,9,49,52,.3); n(t,9,36,105,.05); n(t,0,ps[0]-12,105,.3)
def roll(a,b,v0=30,v1=90,ps=(57,60,63)): 
    t=a; i=0
    while t<b: n(t,2,ps[i%3]+12,int(v0+(v1-v0)*(t-a)/max(.01,b-a)),.05); t+=.055; i+=1
T=lambda k,o=0.:at_(k,None,o)
stab(.22); groove(.22+B,T('a2',-.10),1.); n(S['s3']+.16,0,29,110,.4)
# the counter talk is dry; one low note each
[n(T('a4',.1)+i*.28,7,p,62,.2) for i,p in enumerate((53,52,51))]; stab(T('a5',-.02),(53,57,60,65,72),112,.6)
roll(T('b1',-.12),T('b1',.1)); groove(T('b1',.1),T('b3',-.10),.85); 
[n(T('b3')+i*B*2,0,p,92,B*1.2) for i,p in enumerate((38,33,38,33,38))]; [n(T('b3')+i*B*2+B,4,p,60,B) for i,p in enumerate((62,60,62,57))]; n(T('b5',-.02),0,26,115,.8); [n(T('b5',-.02),5,p,64,.7) for p in(50,53,57)]
groove(T('c1',-.05),T('c2',-.08),.72,sly=True); groove(T('c3',-.05),S['s19'],.5,tune=False,drum=False); [n(S['s19']+.1+i*.06,6,p,56,.3) for i,p in enumerate((65,69,72,77,81))]
groove(T('d1',-.06),T('d3',-.05),1.05,up=2); groove(T('d3',.0),S['s26'],.7,up=2,tune=False); 
[n(S['s26']+i*.07,2,86-i,int(60+i),.07) for i in range(20)]; roll(S['s27'],S['s28'],60,105,(56,59,62)); stab(S['s28'],(41,47,50,53,56),118,.6)
# deadpan: sign here = silence
groove(T('e1',-.02),T('e2',-.05),.72,sly=True,start=0); stab(at_('e2','no'),(53,57,60,65,69),100,.14)
roll(at_('e4','comes',-.05),S['s35'],30,90,(53,56,59)); [n(S['s35']+i*.05,2,48+i*2,92,.06) for i in range(9)]; stab(T('e5',-.16),(41,47,50,53,56),110,.25)
stab(T('e6',.02),(53,57,60,65,69),84,.12); stab(at_('e6','monday',.0),(53,57,60,65,72),110,.4)
[n(T('f1')+o,5,p,56,.8) for o,ps in((0,(53,56,60)),(.85,(51,56,60))) for p in ps]; [n(T('f1',.05)+i*.22,3,p,58,.2) for i,p in enumerate((72,68,65,63,60,56))]
[n(T('f2',.05)+i*.3,0,p,80,.2) for i,p in enumerate((41,36,41))]
[n(T('g1')+i*.085,6,(81,81,84)[i%3],46,.05) for i in range(18) if i%5!=4]; groove(T('g1'),T('g2',-.05),.7,up=0,tune=False); groove(T('g2'),e_('g2',-.02),1.1,up=3)
stab(e_('g2',.0),(41,48,53,57,60),90,.1)
# the silence, then two dry bassoon notes
n(T('g3',.05),7,41,62,.2); n(T('g4',.1),7,48,60,.15); n(e_('g4',.02),7,53,66,.2)
groove(T('h1',-.03),S['s47']+.40,.8,tune=False,up=2); stab(S['s47']+.43,(55,59,62,67,71),112,.3); groove(S['s48'],T('h3',-.1),.8,up=2,tune=False); stab(at_('h1','ask'),(50,54,57,60,66),96,.14)
groove(T('h3',-.02),S['s51'],1.05,up=2); roll(S['s51'],S['s51']+.55,40,100,(59,62,67)); stab(S['s51']+.57,(55,59,62,67,74),114,.6)
groove(T('i1',-.05),T('i2',-.05),.95,up=0,start=0); stab(T('i2'),(53,57,60,65,69),84,.12)
stab(T('i3',-.04),(41,47,50,53,59),108,.2); n(T('i4'),7,53,56,.15)
w=e_('i4',.10); [n(w+i*.11,6,p,54,.3) for i,p in enumerate((77,74,72,69))]; stab(w+.50,(53,57,60,65,69),104,.14); stab(w+.50+B,(53,57,60,65,77),112,.5)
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
P('s1',0,wh(),.5); P('s1',.22,thud(80),1.1); P('s1',.23,tok(.5),.7); P('s1',.24,boing(),.12); P('s2',0,pop(),.4)
P('s3',0,fall(.16),.25); P('s3',.16,crash(),1.); P('s3',.20,ding(),.16); P('s4',0,tok(.6),.4); P('s5',.1,FXS['creak'](),.12)
P('s6',0,wh(),.6); P('s6',.08,crash(),.8)
P('s7',0,steps(1.5,.16),.4); P('s7',.10,pop(),.5); z=at_('b1','bank',-.1); put(z,pop(),.6); put(z,rise(.25),.18); P('s9',0,ding(1200),.16); P('s9',0,boing(),.1)
z=at_('b2','behind',-.10); [put(z+i*.07,thud(70+12*i,.3),.9) for i in range(5)]; P('s11',0,thud(80),.6); [P('s12',.05+i*.10,tok(.7+.1*i),.8) for i in range(4)]; P('s12',.1,pop(),.4)
P('s13',0,boing(),.12); P('s14',0,Y.wind(1.0),.14); P('s14',.05,thud(60,.6),.9)
P('s15',0,steps(.3,.14),.4); P('s16',0,thud(110),.8); P('s16',.05,paper(),.5); P('s17',0,tok(.6),.4); P('s18',0,paper(),.6); P('s18',.1,pop(),.5); P('s19',.15,rise(.3),.22); P('s19',.42,ding(1350),.14)
[P('s20',dur('s20')*.8*(i+1)/10,tok(.55+.04*i),.8) for i in range(10)]; P('s21',0,paper(.5),.6); P('s21',dur('s21')*.62,pop(),.6)
P('s22',0,chug(dur('s22')+.1),.6); P('s22',.1,(lambda t:Y.norm(np.sin(2*np.pi*620*t)+np.sin(2*np.pi*740*t)+.6*np.sin(2*np.pi*930*t))*np.minimum(1,t/.04)*np.minimum(1,(.5-t)/.1))(tt(.5)),.12)
P('s23',0,j(*[(i*.09,thud(75,.1),.7) for i in range(8)]),.6); P('s24',.2,pop(),.5); [P('s24',i*.07,tok(1.1),.22) for i in range(10)]
P('s25',0,j(*[(i*.09,thud(75,.1),.7) for i in range(4)]),.5); P('s25',.35,FXS['clang'](),.16); P('s25',.35,boing(),.25)
P('s26',0,sweep(900,260,dur('s26')),.22); P('s26',0,j(*[(i*.06,thud(90,.08),.7) for i in range(11)]),.5); P('s27',0,wh(),.7); P('s27',.1,sweep(300,1000,.5),.18); P('s28',0,crash(),1.3); P('s28',0,thud(50,.8),1.2); P('s28',.05,fire(dur('s28')+dur('s29')-.1),.36)
P('s29',.0,tok(.5),.5)
P('s30',0,tok(.6),.5); [P('s31',i*.24,ding(),.14) for i in range(4)]; P('s32',0,thud(110),.7); P('s33',0,tok(.5),.25)
z=at_('e4','comes',-.1); put(z,ding(),.14); put(z,thud(45,1.0),.9); put(z+.1,roar(.7,.6),.12); P('s35',0,crash(),1.2); P('s35',.16,crash(),1.1); P('s35',.3,crash(),.8); P('s37',0,thud(60),.7); P('s37',.5,tok(.5),.4)
P('s38',0,pop(),.5); P('s38',.5,tok(.45),.5); P('s39',0,thud(120),.5); P('s40',0,FXS['creak'](),.35); P('s40',.1,steps(.8,.15),.4)
[P('s42',i*.085,ding(1250)[:int(.07*SR)],.12) for i in range(int(dur('s42')/.085)) if i%5!=4]; P('s42b',0,wh(),.4); P('s42b',.3,tok(.7),.6); [P('s43',i*.13,tok(1.0),.5) for i in range(int(dur('s43')/.13))]
P('s44',.05,Y.wind(.95),.07); P('s44',.58,tok(.5),.2); P('s45',0,tok(.5),.25); P('s46',.0,paper(),.4); P('s47',0,rise(.35),.2); P('s47',.42,crash(),1.); P('s47',.42,thud(55,.6),1.); z=at_('h1','ask',-.08); put(z,thud(110),.8); put(z,pop(),.4)
P('s50',0,steps(.7,.1),.5); P('s50',.0,paper(),.4); P('s51',0,sweep(300,900,.6),.22); P('s51',.56,thud(90),.8); P('s51',.56,FXS['cheer'](),.18)
P('s52',0,boing(),.12); P('s52',.2,wh(),.3); P('s52',.5,j((0,Y.norm(np.sin(2*np.pi*440*tt(.12))+np.sin(2*np.pi*554*tt(.12))),1.),(.18,Y.norm(np.sin(2*np.pi*440*tt(.12))+np.sin(2*np.pi*554*tt(.12))),1.)),.08)
P('s53',0,steps(1.,.2),.4); P('s54',.14,thud(110),.9); P('s54',.14,tok(.5),.7); P('s55',0,boing(),.28); P('s55',0,thud(80),.9); P('s55',.1,FXS['creak'](),.3); P('s57',0,pop(),.4); P('s58',.08,air(.5,300,1100),.3); P('s58',.5,FXS['creak'](),.5)
# ------------------------------------------------- mix
v,sr=sf.read(F.V+'vo.wav'); v=sg.resample_poly(v,SR,sr); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),v**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=v[:,None]*1.05+mu*.105*dk+fx*.30*(1-.35*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.12*SR):]=np.linspace(1,0,int(.12*SR)); o*=f[:,None]
sf.write('/tmp/bm.wav',np.tanh(o*1.2)/1.2,SR); sf.write('/tmp/mu.wav',mu*.3,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/bm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
