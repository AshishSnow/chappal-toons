"""music (own swing tune, rendered from the free TimGM6mb soundfont) + effects + voices -> mix.wav"""
import sys,math,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink','/home/claude/ink/gatewood']
from cut import FXS,j,Y,SR
import film as F
from film import at_,e_,SH,END
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}
# ------------------------------------------------- music: our own walking song, F major swing: whistle, steel guitar, upright bass, harmonica, brushes. Her steps are the beat
def dur_(k): a=S[k]; return min([b for b,_ in SH if b>a+1e-6]+[END])-a
BPM=168; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,32),(1,25),(2,78),(3,22),(4,45),(5,11),(6,44),(7,57)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0)
EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,v)); EV.append((t+d,0,ch,k,0))
CH=[(0,4),(9,3),(5,4),(7,4),(0,4),(5,4),(7,4),(0,4)] # F Dm Bb C F Bb C F, two beats each
SW=.64
TUNE=[(0,72),(.64,74),(1,77),(2,81),(2.64,79),(3,77),(4,74),(4.64,77),(5,74),(6,72),(7,76),(8,72),(8.64,74),(9,77),(10,82),(10.64,81),(11,79),(12,77),(12.64,76),(13,74),(13.64,76),(14,77)]
LOWT=[(0,65),(1.64,69),(2,72),(4,70),(5.64,74),(6,67),(8,65),(9.64,69),(10,70),(12,72),(13.64,70),(14,69)]
def walk(a,b,lv=1.,tune=TUNE,lead=2,up=0,drum=True,start=0):
    t=a; k=start
    while t<b-.06:
        r_,q=CH[(k//2)%8]; R0=41+r_+up; R0-=12*(R0>47); n(t,0,R0 if k%2==0 else R0+7,int(104*lv),B*.7)
        if k%2: [n(t+x*.008,1,R0+24+x_,int(66*lv),B*.35) for x,x_ in enumerate((0,q,7))]
        n(t+SW*B,1,R0+24+(7 if k%2 else q),int(40*lv),B*.2)
        if drum: n(t,9,42,int(40*lv),.05); n(t+SW*B,9,42,int(24*lv),.05); k%2 and n(t,9,40,int(34*lv),.05); k%2==0 and n(t,9,36,int(62*lv),.05)
        if tune and k%16==0:
            for o,p in tune: t+o*B<b-.1 and (n(t+o*B,lead,p+up,int((88 if lead==2 else 78)*lv),B*.55),lead==2 and n(t+o*B,3,p-12+up,int(40*lv),B*.5))
        t+=B; k+=1
F_M=(41,53,57,60,65)
def stab(t,ps=F_M,v=96,d=.16): [n(t,7,p,int(v*.8),d) for p in ps[1:3]]; [n(t,1,p+12,v,d) for p in ps]; n(t,9,49,44,.3); n(t,9,36,100,.05); n(t,0,ps[0],105,.3)
def trem(a,b,ps,v0=40,v1=90):
    t=a; i=0
    while t<b: u=(t-a)/max(.01,b-a); [n(t,6,p,int(v0+(v1-v0)*u),.3) for p in ps]; i%2==0 and n(t,9,41,int(30+50*u),.1); t+=.12; i+=1
T=lambda k,o=0.:at_(k,None,o)
def huh(t,v=78): n(t,7,53,v,.14); n(t+.17,7,48,v,.3) # two low trombone notes: her deadpan
# lost: a slow creeping bass, night
[n(.05+i*.30,4,p,70,.12) for i,p in enumerate((53,56,59,56,53,56,60))]; [n(.05+i*.30,0,(29,35)[i%2]+12,80,.2) for i in range(7)]; stab(T('a2',-.05),(38,50,56,59,62),92,.3); huh(e_('a3',-.02)); stab(T('a4',-.02),(41,53,56,60,63),96,.2)
walk(T('b1',-.02),T('b2',-.05),.8,tune=LOWT,lead=3); [n(T('b2')+i*.10,5,p,60,.5) for i,p in enumerate((60,65,69,72,77,81,84,89))]; [n(T('b2')+.1,6,p,58,1.4) for p in(53,57,60)]
[n(T('b3')+i*.24,3,p,60,.24) for i,p in enumerate((69,68,67,65,64,62,60,57))]
walk(T('c1',-.02),T('c2',-.08),.75,tune=LOWT,lead=2); [n(T('c2')+.05,5,p,44,1.) for p in(65,69,72)]; stab(T('c3',-.05),v=70,d=.1); walk(S['s14b'],T('d2',-.06),1.05)
n(T('d2')+.05,0,41,90,.4); huh(e_('d3',.0),88); stab(S['s20']+.28,(39,51,54,57,60),110,.3); walk(S['s21'],T('e3',-.1),.8,tune=LOWT,lead=3)
[n(T('e3')+i*.09,6,53+i,int(50+i*5),.12) for i in range(9)]; n(T('e4')+.05,4,77,60,.1); huh(e_('e4',-.05),70); walk(S['s26'],at_('e5','hurricane',-.12),.8,tune=None)
h=at_('e5','hurricane',-.10); trem(h,S['s28']-.02,(41,47,50,56),60,100); stab(h,(38,44,50,53,59),118,.6); stab(S['s28'],(38,44,50,53,59),100,.15); n(S['s28']+.3,0,41,66,.3); trem(S['s29'],T('f1',-.1),(41,47,50,56),70,96); 
trem(T('f1'),S['s31']-.05,(43,49,52,58),50,84); [stab(S['s31']+i*.34,(38,50,53,57,60),92-8*i,.12) for i in range(3)]; stab(S['s32'],(41,53,57,60,65),104,.3); walk(S['s33'],T('h1',-.06),1.15,up=2)
[n(T('h1')+i*dur_('s37')*.13,5,p,86,.2) for i,p in enumerate((65,67,69,70,72,77))]; [n(T('h1')+i*dur_('s37')*.13,9,37,70,.05) for i in range(6)]
a_=T('h2'); [n(a_+i*.36,0,(41,36)[i%2],84,.3) for i in range(9)]; [n(a_+i*.72,3,p,62,.66) for i,p in enumerate((72,70,69,67,65))]
# the summit: wind and one harmonica
n(S['s42']+.30,3,77,44,.9); [n(T('h3')+.02,6,p,46,1.7) for p in(53,57,60,65)]; stab(at_('h3','done',-.03),(41,53,57,60,65),92,.9); [n(at_('h3','done')+i*.07,5,p,74,.5) for i,p in enumerate((65,69,72,77,81,84))]
walk(T('i1',-.06),T('i2',-.08),.9,tune=None,start=0); stab(at_('i2','nightmare',-.06),(38,44,50,53,59),112,.3); n(T('i3')+.05,0,41,70,.3); z=e_('i3',.04); n(z,5,84,70,.12); n(z+.1,5,89,74,.3)
walk(T('i4',-.05),T('j1',-.06),1.12); n(T('j1'),0,36,70,.4); [n(T('j2')+.05,4,p,50,.1) for p in(60,64)]; stab(T('j3',.02),(41,53,57,60,65),88,.2)
walk(T('j4',-.06),T('j5',-.08),1.,up=2); stab(T('j5',-.04),(39,51,54,57,60),104,.14); huh(e_('j6',-.02),86)
z=e_('j7',0); [n(T('j7')+.02+i*.3,1,p,54,.3) for i,p in enumerate((65,69,72))]; x=S['s55']+(at_('j7')-S['s55'])+(e_('j7')-at_('j7'))+.18; walk(x,x+B*2.9,1.05); stab(END-.34,(41,53,57,60,65),104,.3)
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
tramp=lambda d,r=.24:j(*[(i*r,j((0,thud(95,.14),.8),(.02,Y.bp(Y.nz(.09),700,2600)[:int(.09*SR)]*np.exp(-tt(.09)*40)[:int(.09*SR)],.35)),.8) for i in range(max(1,int(d/r)))])
crick=lambda d:(lambda t:Y.norm(np.sin(2*np.pi*3100*t)*(np.sin(2*np.pi*26*t)>.2)*(np.sin(2*np.pi*2.2*t)>0)))(tt(d))
hiss=lambda d=.5:(lambda t:Y.norm(Y.bp(Y.nz(d),2200,5200)[:len(t)]*np.sin(np.pi*t/d)))(tt(d))
ring=lambda d:(lambda t:Y.norm((np.sin(2*np.pi*1180*t)+.7*np.sin(2*np.pi*1490*t))*(.55+.45*np.sign(np.sin(2*np.pi*21*t)))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.1)))(tt(d))
moo=lambda d=.6:(lambda t:Y.norm((lambda f:np.sin(f)+.6*np.sin(2*f)+.4*np.sin(3*f)+.2*np.sin(5*f))(2*np.pi*np.cumsum(190-70*(t/d))/SR)*np.sin(np.pi*t/d)**.5))(tt(d))
shut=lambda:j((0,tok(1.9),.7),(.03,Y.bp(Y.nz(.12),900,5000)[:int(.12*SR)]*np.exp(-tt(.12)*26)[:int(.12*SR)],.9))
P('s1',0,crick(1.6),.05); P('s1',0,tramp(1.5,.21),.5); P('s2',0,tramp(.8,.21),.5); P('s2',.0,pop(),.3); P('s3',0,thud(100),.7); P('s3',0,boing(),.14); P('s4',0,tok(.5),.3); P('s5',0,thud(80),.8)
P('s6',0,wh(),.25); P('s6',.1,pop(),.4); P('s6',.3,FXS['creak'](),.2); P('s7',0,paper(.4),.6); P('s8',0,rise(1.0),.10); P('s8',.55,ding(1400),.12); [P('s9',.0+i*.10,thud(70+12*i,.3),.5) for i in range(5)]; P('s9',.15,pop(),.4)
P('s10',0,chug(dur('s10')),.45); P('s11',.25,tok(1.2),.25); P('s12',0,chew(1.4),.10); P('s12',.1,FXS['creak'](),.25); P('s13',0,pop(),.25); P('s13',.9,ding(1900),.08); P('s14',0,chew(.6),.10); P('s14b',0,thud(120),.7); P('s14b',0,FXS['creak'](),.35); P('s14b',0,wh(),.5)
P('s15',0,tramp(dur('s15')),.6); P('s15',.05,pop(),.4); P('s16',0,pop(),.5); P('s16',.16,wood(),.5); z=at_('d1','map',-.06); put(z,paper(.2),.5); put(z+.14,wood(),.5); [put(at_('d1',w,-.08),pop(),.55) for w in('sneakers','sack','shower')]; put(at_('d1','shower',-.05),FXS['clang'](),.05)
P('s18',0,FXS['creak'](),.4); P('s18',.5,FXS['creak'](),.3); P('s19',0,tok(.5),.25); P('s20',0,fall(.24),.16); P('s20',.28,thud(90),.8); P('s21',0,tramp(.3,.14),.6)
P('s22',0,crick(1.3),.05); P('s22',.1,snore(.9),.35); P('s24',0,hiss(.8),.22); P('s24',.1,sweep(200,700,.5),.14); P('s25',0,boing(),.16); P('s26',0,sweep(600,240,.2),.16); P('s26',0,tramp(.2,.1),.4)
z=at_('e5','hurricane',-.10); put(z,roar(S['s28']-z,1.),.50); put(z,thud(50,.7),1.2); put(z+.1,moo(),.34); P('s28',0,thud(70,.5),.8); P('s28',0,roar(dur('s28'),.5),.13); P('s28',.0,duckq() if 0 else pop(),.3); P('s29',0,roar(dur('s29'),1.),.45); P('s29',.3,wood(),.5); P('s29',0,tramp(.9,.2),.4)
P('s30',0,flow(dur('s30')),.5); P('s30',.2,rise(.6),.10); [P('s31',i*.34,thud(70,.3),.7) for i in range(3)]; P('s32',0,pop(),.6); P('s32',0,boing(),.12); P('s33',0,splash(.9),.6); P('s33',.4,splash(.6),.4); P('s34',0,flow(dur('s34')),.4); P('s34',.1,glug(.6),.2); P('s35',0,whistle(.2),.10); [P('s36',i*.10,splash(.3),.6) for i in range(3)]; P('s35',.2,flow(.6),.25)
[P('s37',i*dur('s37')*.13,thud(120+10*i,.2),.75) for i in range(6)]; P('s38',0,tramp(dur('s38'),.32),.5); P('s38',.05,pop(),.4); P('s39',0,FXS['clang'](),.14); P('s39',0,tok(1.6),.5); [P('s40',.05+i*.34,thud(85,.2),.8) for i in range(2)]; P('s40',0,boing(),.10); P('s41',0,thud(50,.8),.7)
P('s42',-.1,Y.wind(1.3),.34); [P('s42',.25+i*.11,paper(.08),.25) for i in range(5)]; P('s43',0,Y.wind(.9),.10); P('s44',0,FXS['cheer'](),.05); P('s44',0,wh(),.4)
P('s45',0,roar(1.2,.6),.16); [P('s45',a,shut(),.5) for a in(.05,.4,.8)]; P('s46',0,tok(.6),.25); put(at_('i2','nightmare',-.1),thud(60,.5),.9); [P('s47',.1+i*.08,tok(2.2),.10) for i in range(6)]; P('s47b',.06,tok(1.4),.3)
P('s48',0,wh(),.4); P('s48',0,tramp(dur('s48'),.19),.65); P('s48',.05,pop(),.4); P('s49',.05,pop(),.35); z=at_('j1','phone',-.1); put(z,ring(S['s50']-z),.16); P('s50',0,clink(),.05); P('s50',0,tok(.7),.4); P('s51',0,wh(),.4); P('s51',.1,thud(80),.7)
P('s52',0,tramp(dur('s52'),.13),.5); P('s52',dur('s52')*.7,ding(1400),.12); P('s53',0,thud(100),.7); P('s53',0,boing(),.12); P('s54',0,tok(.5),.25); put(x-.02,tok(.5),.7); put(x,ding(1100),.08); put(x+.05,tramp(1.0,.25),.65); put(END-.34,thud(100),.5)
# ------------------------------------------------- mix
v,sr=sf.read(F.V+'vo.wav'); v=sg.resample_poly(v,SR,sr); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),v**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=v[:,None]*1.05+mu*.105*dk+fx*.30*(1-.35*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.12*SR):]=np.linspace(1,0,int(.12*SR)); o*=f[:,None]
sf.write('/tmp/bm.wav',np.tanh(o*1.2)/1.2,SR); sf.write('/tmp/mu.wav',mu*.3,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/bm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
