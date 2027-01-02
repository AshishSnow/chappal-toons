"""music (own swing tune, rendered from the free TimGM6mb soundfont) + effects + voices -> mix.wav"""
import sys,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink','/home/claude/ink/river']
from cut import FXS,j,Y,SR
import film as F
from film import at_,e_,SH,END
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}
# ------------------------------------------------- music: our own sneaky tune, G minor, plucked strings + walking bass + vibraphone + muted horn. When the river turns around, the tune is played BACKWARD.
def dur_(k): a=S[k]; return min([b for b,_ in SH if b>a+1e-6]+[END])-a
BPM=184; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,32),(1,45),(2,11),(3,59),(4,61),(5,48),(6,8),(7,70)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0)
EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,v)); EV.append((t+d,0,ch,k,0))
CH=[(0,'m'),(0,'m'),(5,'m'),(7,'7'),(0,'m'),(3,'M'),(8,'M'),(7,'7')]
TUNE=[(0,67),(1,70),(1.5,69),(2,67),(3,62),(4.5,66),(5,67),(6,70),(7,74),(8,75),(8.5,74),(9,72),(10,70),(11,69),(12,66),(12.5,69),(13,72),(14,69),(15,62)]
BACK=[(16-o-.5,p) for o,p in TUNE][::-1]
SUN=[(0,67),(.5,71),(1,74),(2,79),(3,78),(3.5,76),(4,74),(5,71),(6,72),(6.5,74),(7,76),(8,74),(9,71),(10,67),(11,69),(12,71),(13,69),(14,67)]
CS=[(0,'M'),(0,'M'),(5,'M'),(0,'M'),(0,'M'),(5,'M'),(7,'7'),(0,'M')]
def groove(a,b,lv=1.,tune=TUNE,drum=True,bass=True,start=0,up=0,ch=CH,lead=1,dbl=2):
    t=a; k=start
    while t<b-.05:
        r,q=ch[(k//2)%8]; R0=43+r+up; R0-=12*(R0>50); th=3 if q=='m' else 4
        if bass: n(t,0,R0+(0,7)[k%2]-(12 if k%2 and R0>44 else 0),int(100*lv),B*.8); k%4==3 and n(t+B*.5,0,R0+(1 if k%8==3 else -1),int(80*lv),B*.4)
        [n(t+B*.5,1,R0+24+x,int(46*lv),B*.2) for x in(0,th,7)]
        if drum: n(t,9,42,int(44*lv),.05); n(t+B*.62,9,42,int(30*lv),.05); k%2==1 and n(t,9,37,int(66*lv),.05); k%4==0 and n(t,9,36,int(72*lv),.05)
        if tune and k%16==0:
            for o,p in tune: t+o*B<b-.1 and (n(t+o*B,lead,p+12*(lead==1)+up,int(104*lv),B*.45),n(t+o*B,dbl,p+up,int(62*lv),B*.45))
        t+=B; k+=1
GM=(43,50,55,58,62); GX=(43,50,55,59,67)
def stab(t,ps=GM,v=96,d=.16): [n(t,4,p,v,d) for p in ps]; n(t,9,49,46,.3); n(t,9,36,105,.05); n(t,0,ps[0]-12,105,.3)
def roll(a,b,v0=30,v1=90):
    t=a; i=0
    while t<b: n(t,9,38,int(v0+(v1-v0)*(t-a)/max(.01,b-a)),.05); i%2==0 and n(t,5,55+i//2,int(v0+(v1-v0)*(t-a)/max(.01,b-a)),.1); t+=.055; i+=1
T=lambda k,o=0.:at_(k,None,o)
def dry(t,ps=(50,49,43),ch=7,g=.26,v=70): [n(t+i*g,ch,p,v,g*.8) for i,p in enumerate(ps)]
groove(.02,T('a2',-.05),.85,drum=False); groove(T('a2',-.03),T('a3',-.1),.6,tune=None); stab(T('a3',-.02),v=70); dry(T('a4',.25),(55,54))
groove(T('b1',-.05),T('b3',-.22),.85); dry(T('b3',.28),(43,),v=80)
groove(T('c1',-.05),T('c2',-.08),1.); [n(T('c2',.1)+i*.3,2,p,60,.3) for i,p in enumerate((62,66,69))]; stab(T('c3',-.02),(43,50,53,58,65),104,.5); stab(T('c4',-.03),GM,92,.12)
groove(T('c5',-.03),S['s16'],1.05,up=3); [n(S['s16']+i*.06,6,(91,86)[i%2],64,.05) for i in range(9)]; groove(S['s16']+.5,T('d1',-.1),.6,tune=None)
groove(T('d1',-.02),T('d2',-.08),.8,lead=2,dbl=6); groove(T('d2',-.05),T('d3',-.1),1.05,up=2); groove(T('d3',-.02),S['s22']+.2,.7,tune=None); dry(T('d4',.30),(50,43))
groove(T('d5a',-.02),S['s25']-.05,.9,up=0,lead=3); n(S['s25']+.05,3,54,90,.18); n(S['s25']+.24,3,50,90,.3); roll(T('d5',-.02),S['s27'],30,112)
# after the boom: nothing at all. one plink in the effects
n(T('d6',.55),7,50,64,.16); n(T('d6',.75),7,43,64,.25)
groove(T('d7',.02),S['s31']+.1,.85,ch=CS,tune=SUN); dry(S['s31']+.45,(55,54,53),7,.17); groove(T('d8',-.05),S['s33'],.9,tune=None,up=2); roll(S['s33'],S['s34'],50,110)
stab(S['s34'],GX,120,.6); groove(S['s34']+.02,T('e1',-.10),1.1,ch=CS,tune=SUN); stab(T('e1',-.06),(42,48,54,57,63),118,.7); roll(S['s37'],T('e2',-.05),50,100)
groove(T('e2',-.02),T('f1',-.05),1.15,tune=BACK,up=2)
[n(T('f1')+i*.05,6,67+(0,4,7,12,16,19,24,28)[i%8],60,.2) for i in range(8)]; groove(T('f1',-.02),T('f3',-.1),.95,ch=CS,tune=SUN); n(T('f3',.1),2,74,60,.2); n(T('f3',.36),2,79,64,.5)
groove(T('g1',-.02),T('g2',-.05),1.05,up=2); stab(S['s45']+.35,(45,52,57,61,69),100,.4); dry(T('g2',.30),(57,50),7,.16)
groove(T('h1',-.02),T('h3',-.08),.72,lead=7,dbl=2)
# silence for the question, and then Memphis
stab(T('h4b',-.05),(41,47,53,56,62),100,.3); stab(S['s53']+.26,GM,104,.4)
groove(T('i1',-.02),T('i2',-.10),1.0,ch=CS,tune=SUN); z=e_('i2',.12); n(z,7,55,68,.16); n(z+.22,7,54,68,.16); stab(z+.50,GX,108,.5)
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
P('s1',0,steps(.9,.14),.5); P('s1',0,Y.wind(.9),.12); P('s2',0,FXS['creak'](),.4); P('s2',.3,boing(),.14); P('s3',.05,snore(1.1),.30); P('s4',0,pop(),.4); P('s5',0,glug(.3),.5)
P('s6',0,splash(1.6),.35); P('s6',.1,glug(1.5),.5); P('s7',0,pop(),.4); P('s7',.1,flow(1.1),.3); P('s8',.05,flow(1.2),.4); P('s8',.1,glug(1.1),.4); [P('s9',.05+i*.12,tok(1.3+.2*(i%2)),.55) for i in range(5)]
[P('s10',i*.12,Y.cloth(.1) if i%2 else tok(.6),.6) for i in range(9)]; P('s11',0,sweep(300,900,1.0),.20); P('s12',0,glug(.25),.5); P('s13',0,wh(),.5); P('s13',.1,thud(90),1.); P('s13',.1,pop(),.5); P('s14',0,splash(.4),.5); P('s14',0,boing(),.16)
P('s15',0,steps(1.2,.1),.5); P('s15',0,paper(.5),.5); P('s16',0,bell(.85),.10); P('s16',.22,boing(),.25)
P('s17',0,Y.wind(1.6),.14); P('s17',.1,pop(),.5); P('s17b',0,thud(60,.6),.9); [P('s18',.05+i*.2,tok(1.5),.3) for i in range(4)]; P('s19',0,steps(.9,.09),.5); [P('s19',.05+i*.17,clink(),.07) for i in range(5)]; P('s20',0,clink(),.14)
[P('s21',.08+i*.165,clink(),.11) for i in range(7)]; P('s22',.24,clink(),.24); P('s22',.25,thud(120),.9); P('s22',.26,boing(),.35); P('s23',0,(lambda t:Y.norm(np.sin(2*np.pi*190*t)*(1+np.sin(2*np.pi*30*t))*np.exp(-t*4)))(tt(.6)),.25)
P('s24',0,chug(1.3),.5); P('s24',.28,sweep(600,250,.33),.2); P('s24',.62,crash(),1.); P('s24',.62,clink(),.25); P('s25',0,air(.4,300,1200),.3); [P('s25',.15+i*.06,tok(1.2),.5) for i in range(3)]
P('s26',0,FXS['creak'](),.35); P('s26',.3,rise(dur('s26')-.3),.22); P('s27',0,crash(),1.4); P('s27',0,thud(45,1.),1.7); P('s27',0,thud(70,.6),1.2); P('s27',.02,roar(.9),.5); P('s28',.50,plink(),.34)
P('s29',0,tok(.5),.2); P('s30',0,FXS['cheer'](),.30); [P('s30',i*.11,pop(),.3,(i%5-2)*.3) for i in range(9)]; P('s31',.35,wh(),.3); P('s32',0,thud(110),.6); P('s33',0,chug(.6),.6); P('s33',0,sweep(300,800,dur('s33')),.22)
P('s34',0,crash(),1.2); P('s34',0,splash(1.6),.9); P('s34',.05,flow(1.9),.5); P('s35',0,FXS['cheer'](),.34); P('s36',0,boing(),.3); P('s36',0,splash(.8),.6); P('s37',0,flow(1.1),.6); P('s37',.1,FXS['creak'](),.35); P('s37',dur('s37')*.62,wood(),.9); P('s37',dur('s37')*.62,fall(.4),.25)
P('s38',0,wh(),.7); P('s38',0,flow(1.3),.7); P('s38',.1,sweep(900,300,1.0),.16); P('s39',.1,flow(.9),.4); [P('s39',.15+i*.11,blub(300+60*i),.4) for i in range(7)]; P('s39',.75,plink(1600),.16)
P('s40',0,wh(),.6); P('s40',.3,paper(),.7); P('s41',0,pop(),.4); P('s42',0,thud(100),.9); P('s43',0,plink(1500),.14)
P('s44',0,steps(1.2,.1),.5); P('s45',0,tok(.5),.5); P('s45',.33,FXS['creak'](),.5); P('s45',.38,splash(1.5),1.); P('s45',.4,flow(1.7),.6); P('s45b',0,wh(),.4); P('s45b',.35,pop(),.5); P('s46',0,clink(),.10); P('s46',.05,pop(),.3)
P('s47',0,tok(.5),.5); P('s48',0,thud(110),.5); P('s49',0,FXS['creak'](),.15); P('s50',.32,tok(1.6),.2); P('s50',.62,tok(1.6),.2); P('s51',0,tok(.5),.2); P('s52',0,wh(),.5); P('s52',.05,boing(),.3); P('s53',.26,crash(),1.); P('s53',.26,tok(.4),1.)
P('s54',0,flow(1.1),.35); P('s55',0,chug(.9),.3); P('s55',.3,splash(1.),.5); put(at_('i1','green',-.05),pop(),.7); P('s56',0,glug(.3),.5); put(e_('i2',.45),blub(160),.5)
# ------------------------------------------------- mix
v,sr=sf.read(F.V+'vo.wav'); v=sg.resample_poly(v,SR,sr); v=np.r_[v,np.zeros(max(0,N-len(v)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),v**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=v[:,None]*1.05+mu*.105*dk+fx*.30*(1-.35*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.12*SR):]=np.linspace(1,0,int(.12*SR)); o*=f[:,None]
sf.write('/tmp/bm.wav',np.tanh(o*1.2)/1.2,SR); sf.write('/tmp/mu.wav',mu*.3,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/bm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
