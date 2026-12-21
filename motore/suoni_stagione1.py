import numpy as np, sys
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from scipy.io import wavfile
S=48000; r=np.random.default_rng(1)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=S,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=S,output='sos'),x)
def T(d): return np.arange(int(d*S))/S
class M:
    def __init__(s,d,mp=((0,99),(0,99))): s.mp=mp; s.b=np.zeros((int(d*S),2)); s.w=np.zeros_like(s.b)
    def add(s,x,t,g=1,p=0,rev=.25,raw=0):
        t=t if raw else np.interp(t,*s.mp)
        i=int(t*S); x=x[:max(0,len(s.b)-i)]; q=np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)*g; s.b[i:i+len(x)]+=q; s.w[i:i+len(x)]+=q*rev
    def save(s,f,lines):
        t=T(2.2); ir=r.normal(size=(len(t),2))*np.exp(-t*3.2)[:,None]; ir=np.stack([lp(ir[:,k],3500) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
        N=len(s.b); cv=lambda w:np.stack([fftconvolve(w[:,k],ir[:,k])[:N] for k in(0,1)],1)
        x=s.b+cv(s.w)*1.3; x=np.tanh(x/np.abs(x).max()*1.8)*.62
        v=np.zeros(N); wh=np.zeros(N); en=np.zeros(N); pre=np.zeros((N,2))
        for q,at in lines:
            R,y=wavfile.read(f'/home/claude/tts/v4/{q}.wav'); y=sosfilt(butter(2,70,'high',fs=S,output='sos'),y/32768.)
            i=int(at*S); assert R==S and i+len(y)<N,(q,at); v[i:i+len(y)]+=y; w=np.convolve(np.abs(y)[::480]>.012,np.ones(45),'same')>0; en[i:i+len(y)]=np.repeat(w,480)[:len(y)]
        g=1-.55*np.clip(lp(np.r_[en[int(.08*S):],np.zeros(int(.08*S))],3),0,1)
        z=np.stack([v,v],1); x=x*.8*g[:,None]+z*1.75+cv(z)*.02
        n=int(.02*S); x[:n]*=np.linspace(0,1,n)[:,None]; m=int(.6*S); x[-m:]*=np.linspace(1,0,m)[:,None]**1.5
        x=np.where(np.abs(x)>.7,np.sign(x)*(.7+.3*np.tanh((np.abs(x)-.7)/.3)),x); x=x/np.abs(x).max()*.9; wavfile.write(f,S,(x*32767).astype(np.int16))
def tone(f,d,dec=4,h=(1,.4,.2)): t=T(d); return sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t/.004)
def bell(f,d,dec=2): t=T(d); return sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*dec*(1+k)) for k,(q,a) in enumerate(((1,1),(2.76,.5),(5.4,.25),(8.9,.1))))
def pad(fs,d,cut=900,at=1.5):
    t=T(d); x=sum(((f*(1+e)*t+.3*k)%1-.5) for k,f in enumerate(fs) for e in(-.003,0,.004)); return lp(lp(x,cut),cut)*np.minimum(1,t/at)*np.minimum(1,(d-t)/.6)/len(fs)/2
def boom(d=1.6): t=T(d); return np.sin(2*np.pi*(38*t+16*(1-np.exp(-t*9))/3))*np.exp(-t*3)
def heart(): return np.concatenate([boom(.22)*.9,boom(.6)*.65])
def whoosh(d=.7): t=T(d); return bp(r.normal(size=len(t)),300,2600)*np.sin(np.pi*t/d)**3
def rise(d): t=T(d); return (bp(r.normal(size=len(t)),500,3000)*.5+.3*np.sin(2*np.pi*(180*t+60*t*t/d)))*(t/d)**2.5
def end(m,t0,D,chord,ta=2.2,tb=4.4):   # shared choice section: hit, A, B, heartbeat
    m.add(boom(),t0,1.0,raw=1); m.add(tone(chord[0]*2,1,4),t0+ta,.28,-.5,.6,1); m.add(tone(chord[1]*2,1,4),t0+tb,.28,.5,.6,1)
    k=t0+1.7; g=.95
    while k<D-.7: m.add(heart(),k,.75,0,.08,1); k+=g; g=max(.62,g*.92)
def s1():
    D=26.4; m=M(D,((0,4.5,6.7,10,12.4,15,99),(0,4.6,8.2,11.25,14.3,16.95,99))); t=T(D); n=r.normal(size=len(t)); car=np.where(t<16.95,1,np.exp(-np.maximum(0,t-16.95)*.7))
    m.add((lp(n,160)*2.2+.12*np.sin(2*np.pi*47*t)*(1+.3*np.sin(2*np.pi*11*t))+bp(n,500,1400)*.10)*car,0,.55,0,.05)
    m.add(pad((55,82.4,110,130.8),16.8),0,.8,0,.5); m.add(pad((51.9,77.8,123.5),9.6,700,.4),15,.9,0,.5); m.add(boom(),0,.6)
    for q,f in((.15,880),(.33,1174)): m.add(tone(f,.5,7),q,.30,.3,.6)
    m.add(whoosh(),4.2,.5); 
    for q,f in((4.8,880),(4.98,1174)): m.add(tone(f,.5,7),q,.32,.2,.5)
    m.add(boom(),6.7,.9); m.add(bp(r.normal(size=int(.12*S)),1500,6000),7.0,.12); m.add(whoosh(),9.7,.5)
    for i in range(14): m.add(bell(r.uniform(2300,4600),.35,14),10.02+.05*i+r.uniform(0,.03),.10*np.exp(-i*.12),r.uniform(-.4,.4),.4)
    m.add(boom(),12.4,.9); m.add(rise(2),13,.35); end(m,16.95,D,(220,164.8),1.6,3.9); return m
def s2():
    D=22.0; m=M(D,((0,1.95,4.6,6.5,9,12,14.6,99),(0,3.0,6.45,8.5,9.2,14.05,15.3,99))); t=T(D); n=r.normal(size=len(t)); L=np.where(t<6.45,1,np.where(t<9.2,.55,.0))
    m.add((.25*np.sin(2*np.pi*50*t)+.12*np.sin(2*np.pi*100*t)+lp(n,220)*1.2)*L,0,.5,0,.1); m.add(bp((np.sin(2*np.pi*100*t)>0)*1.-.5,1200,5000)*np.where(t>9.2,1,.35),0,.10,0,.2)
    m.add(pad((58.3,87.3,116.5,123.5),D,700),0,.8,0,.5); m.add(boom(),0,.5)
    for i in range(1,7): m.add(tone(660 if i<3 else 660*2**(-(i-2)/12),.5,8),i*.85,.28,0,.4,1)
    m.add(boom(),1.95,.8); m.add(whoosh(),4.35,.45); m.add(boom(),6.5,.8)
    for i in range(4): m.add(tone(92,.7,3),4.8+i*1.05,.25,0,.3)
    m.add(bell(784,2,2),8.98,.35,-.2,.6); m.add(bell(622,2.2,2),9.3,.35,.2,.6); dt=T(1.4); m.add(bp(r.normal(size=len(dt)),120,900)*np.sin(np.pi*dt/1.4),9.1,.6,0,.4)
    m.add(boom(),12,.9); m.add(rise(.95),12.8,.35); end(m,15.3,D,(233,155.6),1.2,2.35)
    ct=T(1.6); m.add(bp(((np.cumsum(70+45*np.sin(ct*5))/S)%1<.06)*1.,500,2600)*np.sin(np.pi*ct/1.6),14.8,.35,-.6,.7); return m
def s3():
    D=19.6; m=M(D,((0,4.4,6.9,9.6,12,14.4,99),(0,2.65,7.2,9.4,11.4,12.4,99))); t=T(D); n=r.normal(size=len(t)); w=(.5+.5*np.sin(2*np.pi*t/5-1))**2
    m.add((bp(n,300,2500)*(.15+.6*w)+lp(n,250)*.9),0,.42,-.2,.05); m.add((bp(r.normal(size=len(t)),500,4000)*(.08+.4*np.roll(w,S*2))),0,.35,.4,.05)
    m.add(pad((73.4,110,146.8,174.6),9.4,1300,.6),0,.75,0,.5); m.add(pad((58.3,87.3,116.5,146.8),3.0,1000,.3),9.6,.75,0,.5); m.add(pad((55,82.4,138.6),7.2,900,.3),14.4,.85,0,.5)
    for i,f in enumerate((587,698,880,784,698,587)): m.add(tone(f,1.4,3,(1,.15,.05)),.05+i*.62,.20,(-1)**i*.35,.8)
    m.add(bell(1900,.4,12),1.9,.12); m.add(whoosh(),4.15,.4)
    for a,b in((4.95,5.6),(5.7,6.2)):
        while a<b: m.add(bp(r.normal(size=int(.07*S)),2000,7000)*np.hanning(int(.07*S)),a,.28,.1,.05); a+=.085
    m.add(boom(),6.9,.9); m.add(whoosh(),9.35,.4)
    for q in(9.8,12.0,14.8,17.8): m.add(bell(330,3,1.1),q,.30,.4,.8)
    ct=T(.9); 
    for q in(10.8,13.1): m.add(bp(((np.cumsum(95+30*np.sin(ct*7))/S)%1<.05)*1.,400,2200)*np.sin(np.pi*ct/.9),q,.3,-.4,.5)
    m.add(boom(),12.0,.9); m.add(rise(.75),12.6,.3); end(m,12.4,D,(220,277.2),1.2,2.6); return m
V={'s1':.3,'s2':.3,'s3':.07}
for k in V: globals()[k]().save(f'out/{k}.wav',[(k,V[k])])
