"""Original 128.57 BPM house track (1 beat = 14 frames @30fps), fully synthesised. No samples."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=44100; BT=14/30; NB=54; N=int(SR*(NB*BT+0.02)); rng=np.random.default_rng(5)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def put(buf,x,beat,g=1,pan=0):
    i=int(beat*BT*SR); 
    if i>=N: return
    x=x[:N-i]; buf[0,i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4)*1.414; buf[1,i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)*1.414
mk=lambda: np.zeros((2,N))
f0=lambda m: 440*2**((m-69)/12)
def kick():
    n=int(.34*SR); t=np.arange(n)/SR; f=47+120*np.exp(-t/.028)+500*np.exp(-t/.004)
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.13)*np.minimum(1,(n/SR-t)/.03); return np.tanh(1.7*x)+.12*hp(rng.normal(size=n),3000)*np.exp(-t/.004)
def clap():
    n=int(.3*SR); t=np.arange(n)/SR; x=bp(rng.normal(size=n),900,7000); e=np.exp(-t/.075)*.8
    for d in (0,.011,.022): e=e+(t>=d)*np.exp(-np.maximum(t-d,0)/.006)
    return x*e*.55
def hat(d): n=int(.25*SR); return hp(rng.normal(size=n),7500,4)*env(n,.0005,d)*.6
def perc(m,d=.11,bend=.5):   # tabla / conga style pitched drum
    n=int(.35*SR); t=np.arange(n)/SR; f=f0(m)*(1+bend*np.exp(-t/.02)); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+.35*np.sin(1.51*ph)*np.exp(-t/.04)+.18*np.sin(2.7*ph)*np.exp(-t/.02))*np.exp(-t/d)+.12*bp(rng.normal(size=n),1500,6000)*np.exp(-t/.006)
def pluck(m,d=.22,b=1.):     # marimba-like FM
    n=int(.9*SR); t=np.arange(n)/SR; f=f0(m); mod=b*2.4*np.exp(-t/.045)*np.sin(2*np.pi*f*4*t)
    return (np.sin(2*np.pi*f*t+mod)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/.08))*env(n,.002,d)
def saw(f,n,det=0): t=np.arange(n)/SR; p=(f*(1+det)*t+rng.random())%1; return 2*p-1
def stab(ms,ln,cut):
    n=int(ln*SR); x=np.zeros((2,n))
    for m in ms:
        for k,dt in enumerate((-.007,-.003,.0,.004,.008)): s=saw(f0(m),n,dt); x[k%2]+=s; x[(k+1)%2]+=.45*s
    x=np.stack([lp(c,cut) for c in x])/len(ms)/3; e=np.minimum(1,np.arange(n)/SR/.004)*np.minimum(1,(n-np.arange(n))/SR/.04); return x*e*np.exp(-np.arange(n)/SR/(ln*.9))
def puts(buf,x,beat,g):
    i=int(beat*BT*SR); x=x[:,:max(0,N-i)]; buf[:,i:i+x.shape[1]]+=x*g
CH=[(53,[65,69,72,76]),(55,[67,71,74,79]),(57,[64,69,72,76]),(52,[64,67,71,74])]   # F  G  Am  Em
K,C,H,P,B,S,L,FX=[mk() for _ in range(8)]
kicks=[b for b in range(NB) if (0<=b<4) or 8<=b<24 or 32<=b<44 or 48<=b<52]
for b in kicks: put(K,kick(),b)
for b in range(NB):
    drop=8<=b<24 or 32<=b<44
    if drop and b%2==1 or (24<=b<30 and b%2==1) or (0<=b<4 and b%2==1) or (48<=b<52 and b%2==1): put(C,clap(),b,.85)
    if drop or b in(44,45,46,47) : put(H,hat(.07),b+.5,.55,.15)
    if drop or b<4 or 24<=b<31 or 48<=b<52:
        for s in range(4): put(H,hat(.018),b+s/4+(.02 if s%2 else 0),[.22,.12,.3,.16][s],[-.4,.4,-.2,.3][s])
    # desi-style syncopated hand drums, 2 beat phrase
    if drop or 24<=b<30:
        ph=[(0,.5),(.75,.8)] if b%2==0 else [(.25,.55),(.5,.9),(.75,.6)]
        for i,(o,g) in enumerate(ph): put(P,perc([57,62,69,64,69][(b*2+i)%5],.1 if i else .16),b+o,g*(.55 if drop else .38),[-.35,.35,.1][i])
for r in range(16): put(C,clap(),6+r/8 if r<14 else 7.74,.12+.04*r) if r<14 else None      # snare roll into the drop
for r in range(8): put(C,clap(),30+r/4 if r<7 else 31.6,.15+.06*r) if r<7 else None
for bar in range(NB//4+1):
    b0=bar*4; root,ch=CH[bar%4]; drop=8<=b0<24 or 32<=b0<44
    if b0>=52: break
    for s in ([0,3,6,10,13] if drop else [0,6,12]):
        cut=4200 if drop else (900+260*(b0+s/4) if b0<8 else 2300)
        if 44<=b0<48: cut=1500
        puts(S,stab(ch,.26 if drop else .5,cut),b0+s/4,.5 if drop else .42)
    if drop or b0>=48:
        for s in [2,3,6,7,10,11,14,15]:
            n=int(BT/4*SR*1.05); m=root-24+(12 if s in(7,15) else 0); t=np.arange(n)/SR
            x=np.tanh(2.2*(np.sin(2*np.pi*f0(m)*t)+.35*lp(saw(f0(m),n),600)))*np.minimum(1,t/.004)*np.minimum(1,(n/SR-t)/.012); put(B,x,b0+s/4,.5)
HOOK=[[(0,76),(3,79),(6,81),(10,79),(12,76),(14,74)],[(0,74),(3,79),(6,76),(10,74),(12,71),(14,74)],[(0,72),(3,76),(6,81),(10,79),(12,76),(14,72)],[(0,71),(3,74),(6,79),(10,76),(12,74),(14,71)]]
for bar in range(13):
    b0=bar*4
    for s,m in HOOK[bar%4]:
        if b0>=48 and bar>12: break
        g=.62 if not(4<=b0<8) else .5
        put(L,pluck(m),b0+s/4,g,.12)
        if 32<=b0<44: put(L,pluck(m+12,.12),b0+s/4,.28,-.3)
put(L,pluck(69,.7),52,.8); put(L,pluck(76,.7),52,.6,.3); put(L,pluck(81,.7),52,.45,-.3); puts(S,stab([57,64,69,72,76],1.0,2200),52,.6); put(K,kick(),52)
def riser(ln,g):
    n=int(ln*BT*SR); t=np.arange(n)/n; x=rng.normal(size=n); out=np.zeros(n); 
    for k in range(12):
        a,b=int(k*n/12),int((k+1)*n/12); out[a:b]=bp(x,300*1.28**k,min(1200*1.28**k,19000))[a:b]
    return out*t**2*g
put(FX,riser(3.7,.36),4); put(FX,riser(3.6,.32),28)
def impact(): n=int(1.6*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(38+50*np.exp(-t/.08))/SR)*np.exp(-t/.4)*.8+lp(hp(rng.normal(size=n),400),9000)*np.exp(-t/.35)*.22
for b in (0,8,32,48): put(FX,impact(),b,.8)
def whoosh(ln=.42,g=.3): n=int(ln*SR); t=np.arange(n)/n; return bp(rng.normal(size=n),500,5000)*np.sin(np.pi*t**1.6)**2*g
for b in (12,16,17,20,24,28,36,38,44): put(FX,whoosh(),b-.55,1,rng.uniform(-.5,.5))
def latch(): n=int(.09*SR); t=np.arange(n)/SR; return (bp(rng.normal(size=n),1800,6500)*np.exp(-t/.006)+.5*np.sin(2*np.pi*320*t)*np.exp(-t/.014))
for b in (8.4,12,14,16.2,17.2,20.5,32,36.4): put(FX,latch(),b,.45)
n=int(3.8*BT*SR); t=np.arange(n)/SR; sh=bp(rng.normal(size=n),700,3800)*(.35+.65*(np.sin(2*np.pi*24*t)>.2))*np.minimum(1,t/.1)*.10    # shutter rattle
put(FX,sh*np.linspace(.4,1,n),4.2); put(FX,sh[::-1]*1.1,44); put(FX,latch(),47.8,.9)
# sidechain, reverb, mix
sc=np.ones(N)
for b in kicks:
    i=int(b*BT*SR); m=min(N-i,int(BT*SR)); t=np.arange(m)/SR; sc[i:i+m]=np.minimum(sc[i:i+m],1-.75*np.exp(-t/.11))
ir=rng.normal(size=(2,int(1.5*SR)))*np.exp(-np.arange(int(1.5*SR))/SR/.33); ir=np.stack([hp(lp(c,6500),350) for c in ir]); ir/=np.sqrt((ir**2).sum(1,keepdims=True))
rv=lambda x: np.stack([fftconvolve(x[c],ir[c])[:N] for c in(0,1)])
wet=rv(.35*S*sc+.5*L+.35*C+.15*P+.3*FX)
mix=.95*K+.62*C+.5*H+.55*P+.62*B*sc+.75*S*sc+.62*L*(.45+.55*sc)+.75*FX+.42*wet*(.5+.5*sc)
i7=int(7.55*BT*SR); i8=int(8*BT*SR); mix[:,i7:i8]*=np.linspace(1,.05,i8-i7)**1.5    # tiny breath before the drop
mix/=np.percentile(np.abs(mix),99.9); mix=np.tanh(1.25*mix)*.89
fo=int(.5*SR); mix[:,-fo:]*=np.linspace(1,0,fo)
wavfile.write('/tmp/claude-0/s/842192937780/scratchpad/beat/track.wav',SR,(mix.T*32767).astype(np.int16)); print('ok',N/SR)
