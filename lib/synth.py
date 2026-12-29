import numpy as np,scipy.signal as S,math
SR=48000; r=np.random.default_rng(3)
T=lambda d: np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return S.sosfilt(S.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return S.sosfilt(S.butter(o,a,'low',fs=SR,output='sos'),x)
nz=lambda d: r.standard_normal(int(d*SR))
def norm(x): return x/(np.abs(x).max()+1e-9)
def fade(x,a=.05,b=.1): n=len(x); e=np.minimum(1,np.minimum(np.arange(n)/(a*SR+1),(n-np.arange(n))/(b*SR+1))); return x*e
def pencil(d=.5): t=T(d); return norm(bp(nz(d),1700,6500)[:len(t)]*np.abs(np.sin(2*np.pi*(6.5+2*t)*t))**1.6*np.sin(np.pi*t/d))
def brush(d=.9): t=T(d); return norm(bp(nz(d),450,3000)[:len(t)]*np.sin(np.pi*t/d)**1.4)
def step(h=1.): d=.13; t=T(d); return norm(bp(nz(d),110,900/h)[:len(t)]*np.exp(-t*42)+.8*np.sin(2*np.pi*78/h*t)*np.exp(-t*34))
def cloth(d=.22): t=T(d); return norm(bp(nz(d),700,4200)[:len(t)]*np.sin(np.pi*t/d)**2)
def snap(): t=T(.09); return norm(bp(nz(.09),900,5200)[:len(t)]*np.exp(-t*70))
def growl(d=.7,f=74,up=0,m=1.): t=T(d); ph=2*np.pi*np.cumsum(f*(1+up*t/d+.06*np.sin(2*np.pi*5*t)))/SR; x=S.sawtooth(ph)*(.65+.35*np.sin(2*np.pi*27*t))+.35*nz(d)[:len(t)]; return norm((bp(x,180,520)+.7*bp(x,650,1150)*m)*np.sin(np.pi*np.minimum(1,t/d))**.8)
def cubcry(d=.4,f=430): t=T(d); ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/d)+.02*np.sin(2*np.pi*22*t)))/SR; x=S.sawtooth(ph); return norm((bp(x,500,1400)+.5*bp(x,2000,3200))*np.sin(np.pi*t/d)**1.1)
def boom(): t=T(2.6); return norm(np.sin(2*np.pi*(46*t+30*(1-np.exp(-t*9))/9*4))*np.exp(-t*2.6)+1.3*lp(nz(2.6),420)[:len(t)]*np.exp(-t*3.2)*2+bp(nz(2.6),500,2600)[:len(t)]*np.exp(-t*22)*.7)
def stamp(): t=T(.4); return norm(np.sin(2*np.pi*92*t)*np.exp(-t*20)+.6*bp(nz(.4),250,1900)[:len(t)]*np.exp(-t*42))
def horn(d=1.9): t=T(d); x=sum(a*S.sawtooth(2*np.pi*f*t) for f,a in((98,1),(123.5,.7),(147,.5))); return fade(norm(lp(x,620)),.14,.5)
def wind(d,a=220,b=900): t=T(d); return fade(norm(bp(nz(d),a,b)[:len(t)]*(.6+.4*np.sin(2*np.pi*.23*t+1))),.4,.4)
def crickets(d): t=T(d); return fade(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*19*t)>.1)*(np.sin(2*np.pi*.9*t)>-.2)*.6+np.sin(2*np.pi*3850*t)*(np.sin(2*np.pi*16*t+1)>.2)*(np.sin(2*np.pi*.7*t+2)>0)*.4,.3,.3)
def fire(d): x=lp(nz(d),380)*.8; q=np.zeros(len(x)); 
for _ in(): pass
def fire(d):
    x=lp(nz(d),320)*1.2
    for _ in range(int(d*13)): i=r.integers(0,len(x)-900); n=r.integers(80,700); x[i:i+n]+=r.standard_normal(n)*np.exp(-np.arange(n)/n*6)*r.uniform(.4,1.5)
    return fade(norm(x),.3,.3)
def gull(): t=T(.5); return norm(np.sin(2*np.pi*np.cumsum(1500-700*(t/.5)+160*np.sin(2*np.pi*11*t))/SR)*np.sin(np.pi*t/.5)**1.4)
def bird(): t=T(.32); return np.sin(2*np.pi*np.cumsum(2900+600*np.sin(2*np.pi*13*t))/SR)*np.sin(np.pi*t/.32)**2
def rain(d): return fade(norm(bp(nz(d),800,7000)*.6+lp(nz(d),500)*.3),.4,.4)
def sea(d): t=T(d); return fade(norm(bp(nz(d),160,1500)[:len(t)]*(.45+.55*np.sin(2*np.pi*.21*t)**2)),.4,.4)
def cheer(d=1.5,n=16): 
    t=T(d); x=np.zeros(len(t))
    for _ in range(n): f=r.uniform(150,320); o=r.uniform(0,.3); ph=2*np.pi*np.cumsum(f*(1+.18*np.sin(np.pi*t/d)+.02*np.sin(2*np.pi*r.uniform(4,7)*t)))/SR; v=S.sawtooth(ph); F1=r.uniform(600,850); x+=(bp(v,F1*.8,F1*1.2)+.6*bp(v,1050,1500))*np.clip((t-o)/.15,0,1)
    return fade(norm(x+.25*bp(nz(d),500,3000)[:len(t)]*np.abs(x).max()),.1,.7)
def clap(d=1.6,n=5):
    x=np.zeros(int(d*SR)+4000)
    for k in range(n):
        t0=r.uniform(0,.2)
        while t0<d: q=snap(); i=int(t0*SR); x[i:i+len(q)]+=q*r.uniform(.5,1); t0+=r.uniform(.19,.27)
    return fade(norm(x),.05,.4)
def creak(d=1.1,f=190): t=T(d); x=S.square(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/d)+.04*r.standard_normal(len(t)).cumsum()/200))/SR,.12); return norm(bp(x,500,2700)*np.sin(np.pi*t/d)**.6)
def clang(): t=T(1.3); return norm(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((310,1,4),(523,.8,5),(887,.7,7),(1430,.5,9),(2210,.3,13)))+bp(nz(1.3),700,4000)[:len(t)]*np.exp(-t*60))
def woodk(): t=T(.16); return norm(np.sin(2*np.pi*240*t)*np.exp(-t*40)+.7*np.sin(2*np.pi*415*t)*np.exp(-t*60)+.4*bp(nz(.16),400,2500)[:len(t)]*np.exp(-t*90))
def glug(): t=T(.13); return np.sin(2*np.pi*np.cumsum(260+420*t/.13)/SR)*np.sin(np.pi*t/.13)
def shing(): t=T(1.4); return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((1318,4),(1976,5),(2637,6),(3951,8))))
def engine(d): t=T(d); return fade(norm(lp(S.sawtooth(2*np.pi*38*t)*(.7+.3*np.sin(2*np.pi*12.7*t)),240)),.3,.5)
def snore(d=1.5): t=T(d); return norm(bp(S.sawtooth(2*np.pi*46*t)*(.4+.6*np.sin(2*np.pi*23*t)**2)+.5*nz(d)[:len(t)],120,560)*np.sin(np.pi*t/d)**1.5)

def whoosh(d=.35): t=T(d); return norm(bp(nz(d),300,3200)[:len(t)]*np.sin(np.pi*t/d)**2)
def pop(): t=T(.10); return np.sin(2*np.pi*np.cumsum(420+900*t/.10)/SR)*np.exp(-t*30)
def sub(d=1.2,f=52): t=T(d); return np.sin(2*np.pi*(f*t+16*(1-np.exp(-t*8))/8))*np.exp(-t*3.4)
def boing(): t=T(.4); return norm(np.sin(2*np.pi*np.cumsum(180+120*np.sin(2*np.pi*13*t)*np.exp(-t*5)+260*t)/SR)*np.exp(-t*8))
def shot(): t=T(.16); return norm(bp(nz(.16),200,3800)[:len(t)]*np.exp(-t*34)+.7*np.sin(2*np.pi*95*t)*np.exp(-t*30))
def burst(n=8): x=np.zeros(int((n*.095+.25)*SR)); [x.__setitem__(slice(int(i*.095*SR),int(i*.095*SR)+len(q)),x[int(i*.095*SR):int(i*.095*SR)+len(q)]+q) for i in range(n) for q in [shot()]]; return norm(x)
def run(d=1.5,p=.09): x=np.zeros(int(d*SR)+9000); [x.__setitem__(slice(i,i+len(q)),x[i:i+len(q)]+q*.8) for k in range(int(d/p)) for i,q in [(int((k*p+r.uniform(0,.03))*SR),step(1.3))]]; return norm(x)
def drumm(d=.6,f=70): t=T(d); return norm(np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*20))/20))*np.exp(-t*9)*(1+.2*np.sin(2*np.pi*11*t)))
def click(): return snap()
def coin(): t=T(.5); return norm((np.sin(2*np.pi*2100*t)+.7*np.sin(2*np.pi*3170*t))*np.exp(-t*12))
