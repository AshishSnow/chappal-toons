"""1930s banjo, tuba and clarinet tune (ours, TimGM6mb soundfont) + effects + voices"""
import sys,subprocess,numpy as np,soundfile as sf,scipy.signal as sg
sys.path[:0]=['/home/claude/ink/corrigan','/home/claude/ink']
import film as F; from film import at_,e_,SH,END
from cut import FXS,j,Y,SR
import tinysoundfont as ts
N=int((END+.1)*SR); S={f.__name__:a for a,f in SH}; names=[f.__name__ for _,f in SH]; dur=lambda k:([a for a,_ in SH]+[END])[names.index(k)+1]-S[k]
BPM=172; B=60/BPM; syn=ts.Synth(samplerate=SR,gain=-6); sid=syn.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for ch,p in((0,58),(1,105),(2,71),(3,45),(4,56),(5,48),(6,0),(7,11)): syn.program_select(ch,sid,0,p)
syn.program_select(9,sid,128,0); EV=[]
def n(t,ch,k,v,d): EV.append((t,1,ch,k,int(v))); EV.append((t+d,0,ch,k,0))
MAJ=dict(pr=[(0,'M'),(0,'M'),(5,'M'),(0,'M'),(7,'7'),(7,'7'),(0,'M'),(7,'7')],tune=[(0,72),(.67,74),(1,76),(2,79),(3,76),(4,77),(5,76),(6,74),(7,72),(8,77),(8.67,79),(9,81),(10,84),(11,81),(12,79),(13,76),(14,72),(16,74),(17,79),(18,77),(18.67,76),(19,74),(20,71),(21,74),(22,77),(24,76),(25,72),(26,74),(26.67,76),(27,79),(28,77),(29,74),(30,71)])
MIN=dict(pr=[(0,'m'),(0,'m'),(5,'m'),(0,'m'),(7,'7'),(7,'7'),(0,'m'),(7,'7')],tune=[(0,72),(1,75),(2,79),(3,75),(4,74),(5,72),(6,71),(8,77),(9,80),(10,79),(10.67,77),(11,75),(12,74),(14,72),(16,71),(17,74),(18,79),(19,77),(20,75),(21,74),(22,71),(24,72),(25,75),(26,79),(28,77),(29,74),(30,71)])
def groove(a,b,lv=1.,mode=MAJ,key=0,tune=True,drum=True,lead=2,banjo=True,start=0,sp=1.):
    t=a; k=start; Bb=B/sp
    while t<b-.06:
        r,q=mode['pr'][(k//4)%8]; R0=36+r+key; R0-=12 if R0>43 else 0; th=3 if q=='m' else 4
        if k%2==0: n(t,0,R0+(7 if k%4==2 else 0),86*lv,Bb*.7)
        elif banjo: [n(t+i*.006,1,R0+24+x,60*lv,Bb*.30) for i,x in enumerate((0,th,7,10 if q=='7' else 12))]
        if banjo and k%4==3: [n(t+Bb*.667,1,R0+24+x,44*lv,Bb*.25) for x in(th,7)]
        if drum:
            k%2==0 and n(t,9,36,60*lv,.05); n(t,9,42,40*lv,.05); k%2==1 and n(t,9,37 if (k//32)%2==0 else 38,46*lv,.05)
        if tune and k%32==start%32:
            for i,(o,p) in enumerate(mode['tune']): nx=(mode['tune']+[(32,0)])[i+1][0]; t+o*Bb<b-.12 and n(t+o*Bb,lead,p+key,70*lv,min(1.6,(nx-o))*Bb*.86)
        t+=Bb; k+=1
def stab(t,root=48,q='M',v=92,d=.16): [n(t,4,root+x,v,d) for x in((0,4,7,12,16) if q=='M' else (0,3,7,12,15) if q=='m' else (0,3,6,9,12))]; n(t,9,38,80,.05); n(t,9,36,96,.05); n(t,0,root-12,96,.3)
T=lambda k,o=0.:at_(k,None,o)
groove(0,T('a2'),.8,key=0); stab(T('a3',.0),55,'M',64); groove(T('a5'),T('a7'),.55,tune=False); [n(T('a7')+i*B*2,3,p,70,.15) for i,p in enumerate((60,63,66,69))]; [n(at_('a7','or')+i*B*2,3,p,70,.15) for i,p in enumerate((60,64,67,72))]
stab(S['title'],53,'M',112,.4); stab(S['title']+B*2,53,'M',90,.15); stab(S['title']+B*3,55,'M',90,.15)
groove(T('b1'),T('b4'),.8,key=5); groove(T('b4'),T('b5'),.5,key=5,tune=False); groove(T('b6'),S['b7']+1.2,.75,key=5); n(at_('b7','this',.5),0,29,90,.5); stab(at_('b8','used'),48,'M',70); [n(T('b9')+i*.34,7,p,60,.5) for i,p in enumerate((76,79,84))]
groove(T('c1'),T('c3'),.8,key=0); groove(T('c3'),at_('c3','he'),.8,key=0,tune=False); groove(T('c4'),T('d1'),.7,key=0)
groove(T('d1'),T('d2'),.7,MIN,key=2,lead=2); stab(T('d4'),45,'d',90); groove(T('d5'),T('d6'),.9,MAJ,key=2,tune=False,sp=1.25); stab(T('d6'),46,'d',92); stab(T('d8'),47,'d',96); stab(T('d10'),48,'d',104,.3)
groove(T('d11'),T('d12'),.6,MIN,key=2,tune=False); groove(T('d14'),T('d15'),.7,MIN,key=2); [n(T('d15')+i*B*2,3,p,66,.12) for i,p in enumerate((62,57,62,57,62,57,62,57))]; stab(T('d19',.34),50,'M',84)
groove(T('e1'),T('e2'),.85,key=3); groove(T('e2'),T('e3'),.5,key=3,tune=False); 
groove(T('f1'),T('f2'),.5,MIN,key=0,lead=2,drum=False); groove(T('f4'),T('f5'),.45,MIN,key=0,tune=False,drum=False); stab(at_('f5','west'),51,'M',90); groove(T('f6'),at_('f7','everybody'),.95,key=5,sp=1.1)
[n(at_('f7','everybody')+i*B*2,3,p,62,.12) for i,p in enumerate((65,60,65,60,65,60))]; stab(at_('f8','not'),49,'d',80,.4)
groove(T('g1'),T('g3'),.75,key=-2); [n(T('g4')+i*B*2,5,p,56,B*1.9) for i,p in enumerate((48,51,48,51))]; 
def trem(a,b,ks=(48,51,54),v=58):
    t=a
    while t<b: [n(t,5,k_,v+18*(t-a)/(b-a),.09) for k_ in ks]; t+=.105
trem(T('g6'),T('g8')-.05); stab(T('g8'),47,'d',110,.35); groove(T('g9'),at_('g9','so'),.8,MIN,key=0,tune=False,sp=1.3); trem(at_('g9','so'),at_('g9','hole')-.05,(50,53,56)); groove(T('g10'),T('g11'),.9,key=0,start=0)
groove(T('h1'),T('h2'),.6,key=-2,lead=2,drum=False); stab(at_('h3','pacific'),51,'M',80); groove(T('h4'),T('h5')-.2,.8,key=3)
groove(T('j1'),T('j2'),.9,key=7-12); groove(T('j5'),T('j6'),.6,key=-5,tune=False)
groove(T('k1'),T('k2'),.55,MIN,key=-3); [n(T('k2')+i*B*2,3,(57,52)[i%2],58,.12) for i in range(int((T('k7')-T('k2'))/(B*2)))]; stab(T('k7',.1),48,'M',90)
groove(T('l1'),T('l2'),.7,MIN,key=2); trem(T('l2'),T('l3')-.08,(45,48,51)); stab(T('l3'),48,'d',112,.3); n(at_('l3','for'),4,60,70,.2); n(at_('l3','for',.22),4,55,70,.5); groove(T('l4'),T('l5'),.7,key=5); groove(T('l5'),at_('l7','mostly',-.05),1.1,key=5,lead=4,sp=1.06); groove(T('l8'),T('m1'),.85,key=5)
groove(T('m1'),T('m2'),.55,key=0,tune=False); groove(T('m8'),T('p1'),.0,tune=False); [n(T('m8')+i*.30,6,p,58,.9) for i,p in enumerate((60,64,67,72,76,79))]
groove(T('p1'),T('p2'),.7,key=0); stab(at_('p2','guards')+.08,48,'d',84); [n(T('p3')+.1+i*B*1.2,3,p,64,.1) for i,p in enumerate((60,62,64,65,67,69))]
v=S['p6']; stab(e_('p5',.06),48,'M',112,.35); groove(v+.42,END-.25,1.0,key=0,sp=1.1); stab(END-.30,48,'M',112,.25)
EV.sort(key=lambda e:(e[0],e[1])); out=[]; cur=0
for t,on,c,k,vv in EV:
    m=int(t*SR)-cur
    if m>0: out.append(np.frombuffer(bytes(syn.generate(m)),np.float32).reshape(-1,2)); cur+=m
    syn.noteon(c,int(k),max(1,min(127,vv))) if on else syn.noteoff(c,int(k))
out.append(np.frombuffer(bytes(syn.generate(SR*2)),np.float32).reshape(-1,2)); mu=np.concatenate(out); mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]; mu=sg.sosfilt(sg.butter(2,6500,'low',fs=SR,output='sos'),mu,axis=0); mu/=np.percentile(np.abs(mu),99.5)
# ---------------------------------------------------------- effects
tt=lambda d:np.arange(int(d*SR))/SR
def sweep(a,b,d): t=tt(d); f=a*(b/a)**(t/d); p=2*np.pi*np.cumsum(f)/SR; return Y.norm((np.sin(p)+.25*np.sin(2*p))*np.sin(np.pi*np.minimum(1,t/d))**.5)
tok=lambda f=1.:(lambda t:Y.norm(np.sin(2*np.pi*310*f*t)*np.exp(-t*60)+.6*np.sin(2*np.pi*740*f*t)*np.exp(-t*90)+.3*Y.lp(Y.nz(.12)[:len(t)],2500)*np.exp(-t*80)))(tt(.12))
thud=lambda f=90,d=.35:(lambda t:Y.norm(np.sin(2*np.pi*(f*np.exp(-t*8)+30)*t)*np.exp(-t*12)+.6*Y.lp(Y.nz(d)[:len(t)],900)*np.exp(-t*26)))(tt(d))
metal=lambda d=.5:(lambda t:Y.norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*e) for f,e in((210,9),(347,11),(533,14),(811,18)))+.5*Y.lp(Y.nz(d)[:len(t)],1500)*np.exp(-t*40)))(tt(d))
def eng(d,rough=1.,f0=34):
    """an old engine that is not sure about it"""
    t=tt(d); f=f0*(1+.05*np.sin(2*np.pi*1.3*t)); ph=np.cumsum(f)/SR; p=(ph%1); x=np.exp(-p*9)*np.sin(2*np.pi*p*3.2)+.5*np.exp(-p*16)*Y.lp(Y.nz(d)[:len(t)],1200); miss=1-.7*rough*((np.sin(2*np.pi*2.1*t)>.86)*1.); return Y.norm(Y.lp(x*miss,1100)*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.10))
air=lambda d,a=250,b=1400:(lambda t:Y.norm(Y.bp(Y.nz(d),a,b)[:len(t)]*(.7+.3*np.sin(2*np.pi*3*t))*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.1)))(tt(d))
drip=lambda:sweep(700,1300,.05); cough=lambda:j((0,thud(70,.2),1),(.16,thud(60,.2),.8),(.40,thud(80,.3),1)); stampx=lambda:j((0,thud(120,.25),1),(.01,tok(.4),.8)); cheer=FXS['cheer']; wh=FXS['whoosh']; pop=FXS['pop']; creak=FXS['creak']
baa=lambda:(lambda t:Y.norm(Y.lp(sg.sawtooth(2*np.pi*np.cumsum(330*(1+.05*np.sin(2*np.pi*9*t)))/SR),1300)*(.6+.4*np.sin(2*np.pi*9*t))*np.sin(np.pi*t/.5)**.6))(tt(.5))
fx=np.zeros((N,2))
def put(t,x,g,pan=0.):
    i=max(0,int(t*SR)); x=x[:max(0,N-i)]*g; fx[i:i+len(x),0]+=x*(1-max(0,pan)); fx[i:i+len(x),1]+=x*(1+min(0,pan))
fly=lambda k,g=.30,r=1.:put(S[k],eng(dur(k)+.05,r),g)
put(0,eng(1.9),.5); [put(a,j((0,thud(),1),(.03,creak(),.4)),.7) for a in(.22,.67,1.1)]; put(.35,baa(),.16,.6); put(.8,baa(),.12,.8); put(2.05,creak(),.4); put(2.25,metal(),.5); fly('a6',.2); put(S['a5']+.02,wh(),.4); put(at_('a7','or',-.06),wh(),.5); put(S['title'],metal(.8),.35); put(S['title'],eng(1.4),.35)
[put(S['b1']+i*.196,tok(1.1),.22,.2) for i in range(12)]; [put(S['b2']+.13+i*.262,tok(.9),.35,-.3) for i in range(12)]; put(at_('b2','guy'),wh(),.35,.5); put(S['b3'],eng(1.4,0),.25); put(S['b3b'],cheer(),.16); [put(S['b3b']+.1+i*.19,tok(2.2),.18,(-.5,.5)[i%2]) for i in range(8)]; fly('b4',.28); put(S['b6'],wh(),.3); put(S['b6']+.9,pop(),.5); r=at_('b7','this',.06); put(r,Y.cloth(.4),.8); put(r,wh(),.5); put(r+.25,cough(),.9); put(S['b8'],creak(),.25); put(at_('b8','used'),stampx(),.8); put(S['b9']+.75,metal(),.6); put(S['b9']+.9,tok(.6),.4)
put(S['c1']+.2,sweep(200,600,.9),.14); put(S['c1']+1.1,metal(.9),.9); put(S['c1']+1.1,thud(),.8); put(S['c1b']+.41,metal(.6),.8); [put(S['c2']+.1+i*.55+.16,metal(.6),.85) for i in(0,1)]; fly('c3',.3); put(S['c3b'],eng(dur('c3b')),.34); put(S['c3b']+.5,sweep(900,1300,.12),.2,.5); [put(S['c4']+.2+i*.12,tok(1.6),.3) for i in range(5)]; put(S['c4b'],Y.brush(1.2),.35)
[put(S['d1']+i*.24,tok(.7),.28) for i in range(9)]; put(S['d2']+.42,metal(),.5); [put(S[k]+.05,stampx(),.9) for k in('d4','d6','d8','d10')]; [put(S['d5']+i*.15,tok(.8+.3*(i%3)),.4) for i in range(12)]; put(at_('d11','away'),Y.cloth(.35),.9); put(S['d11b']+.95,creak(),.4); put(S['d11b']+1.05,metal(.8),.9); put(S['d11b']+1.05,thud(),.9); put(S['d14'],Y.cloth(.3),.4); put(at_('d14','experimental'),stampx(),.9); put(at_('d15','all',-.06),stampx(),.8); put(S['d15']+.05,Y.brush(.7),.3)
fly('e1',.22); [put(S['e1b']+i*.31,drip(),.5,.3) for i in range(6)]; [put(S['e2']+.1+i*.13,tok(1.4),.3) for i in range(8)]; [put(S['e3']+i*.12,drip(),.35,.3) for i in range(11)]; fly('f1',.32); put(at_('f4','there',-.06),thud(60,.5),.8,-.5); put(S['f5'],Y.brush(.6),.3); put(at_('f5','west'),stampx(),.6); put(S['f7'],eng(1.7,.6,40),.55); put(S['f7b'],eng(2.9,.3,44)*np.linspace(1,0,int(2.9*SR))**1.5,.35,.4); [put(S['f7b']+1.3+i*.5,sweep(3000,3050,.05)*1,.05,-.5) for i in range(4)]; put(S['f8']+1.05,sweep(1800,2200,.10),.10,.4)
c=at_('g1','chocolate',-.15); b=at_('g1','boxes',-.2); q=at_('g1','water',-.3); [put(a,tok(.7),.7,p) for a,p in((c,-.5),(c+.12,-.5),(b,0),(b+.12,.1),(q,.5))]; [put(S['g2']+.35+i*.1,tok(1.2),.4) for i in(0,1)]; put(at_('g2','compass'),creak(),.3); put(S['g2b'],Y.cloth(.3),.6); fly('g4',.3); [put(S[k],air(dur(k),150,700),.16) for k in('g3','g5','g9b','g11','h4b')]; put(S['g4b'],Y.norm(Y.bp(Y.nz(1.),200,900)),.22); put(S['g6'],Y.norm(Y.bp(Y.nz(dur('g6')),200,900))*np.linspace(.4,1,len(Y.nz(dur('g6')))),.25); put(S['g7'],eng(dur('g7'),.3,48),.45); put(at_('g9','screwdriver',-.1),sweep(900,1900,.18),.14); h=at_('g9','hole',-.06); put(h-.25,wh(),.5); put(h,metal(.7),1.); put(h,thud(),1.); put(S['g9c'],sweep(500,1300,.3),.25); fly('g10',.3); put(S['g10'],Y.norm(Y.bp(Y.nz(dur('g10')),400,2200)),.14); [put(S['g11']+.1+i*.26,tok(.6),.35,.3) for i in range(5)]
fly('h1',.28,.4); put(S['h1b'],air(dur('h1b')),.25); put(at_('h1','water'),sweep(400,900,.14),.12); put(S['h3']+.3,Y.brush(.25),.5); fly('h4',.18,.3); put(S['h4'],Y.norm(Y.lp(Y.nz(dur('h4')),500)),.14); [put(S['h5']+.32+i*.24,Y.norm(Y.bp(Y.nz(.09),500,2200)),.28) for i in range(5)]
put(S['j1'],eng(1.85),.4); put(S['j1']+1.1,thud(),.6); put(S['j1']+1.12,creak(),.3); put(S['j1']+1.4,baa(),.16,.6); [put(S['j1b']+i*.2,tok(.6),.3,.4) for i in range(3)]; put(S['j3b']+.42,baa(),.20); put(S['j4']+.12,tok(2.),.35); put(S['j5']+.25,Y.cloth(),.6); put(at_('j5','permission',-.25),Y.cloth(),.6); put(at_('j5','cookies',-.45),pop(),.6); [put(S['j6']+.15+i*.14,Y.norm(Y.bp(Y.nz(.07),900,2600)),.14) for i in range(5)]
[put(S['k1']+i*.24,tok(.6),.28) for i in range(4)]; [put(S['l1']+.5+i*.07,tok(1.5),.22) for i in range(30)]; put(S['l1b'],Y.cloth(.7),.6); put(S['l3'],j((0,stampx(),1),(.16,stampx(),.8)),1.); put(S['l4'],Y.norm(Y.lp(Y.nz(dur('l4')),500)),.16); put(S['l4']+.2,FXS['gull'](),.10,.5); [put(S['l4b']+i*.07,tok(1.5),.25) for i in range(14)]; put(S['l4b']+1.1,pop(),.6); [put(S['l5']+i*1.1,cheer(),.24) for i in range(3)]; put(S['l6']+.5,thud(),.5); put(at_('l6','lindbergh',-.2),thud(),.4); c=at_('l7','mostly',-.02); [put(c+.3+i*.035,metal(.25),.22,(i%5-2)*.3) for i in range(26)]; [put(S['l8']+i*.25,tok(2.4 if i%2 else 2.),.25) for i in range(8)]; [put(at_('l9','money')+i*.07,Y.cloth(.12),.25,(i%5-2)*.3) for i in range(18)]
[put(S['m1']+i*.21,tok(2.2),.2,(-.5,.5)[i%2]) for i in range(12)]; put(S['p1'],creak(),.4); put(S['p1'],cheer(),.12); g=at_('p2','guards',-.12); put(g+.1,thud(),.8,-.6); put(g+.24,thud(),.8,.6); [put(S['p3']+.1+i*.39,tok(1.3),.3,-.3) for i in range(5)]; put(v+.0,sweep(900,1500,.12),.12); put(v+.42,cough(),.9); put(v+.55,eng(END-v-.6,.4,42),.5)
# ---------------------------------------------------------- mix
vo,sr=sf.read(F.V+'vo.wav'); vo=sg.resample_poly(vo,SR,sr); vo=np.r_[vo,np.zeros(max(0,N-len(vo)))][:N]; e=np.sqrt(sg.sosfiltfilt(sg.butter(1,6,'low',fs=SR,output='sos'),vo**2).clip(0)); dk=(1-.52*np.clip(e/.06,0,1))[:,None]
o=vo[:,None]*1.05+mu*.100*dk+fx*.28*(1-.40*np.clip(e/.06,0,1))[:,None]; f=np.ones(N); f[-int(.15*SR):]=np.linspace(1,0,int(.15*SR)); o*=f[:,None]; sf.write('/tmp/cm.wav',np.tanh(o*1.2)/1.2,SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/cm.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',F.V+'mix.wav'],check=True)
