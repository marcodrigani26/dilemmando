"""Suoni: m=M(durata); m.add(suono,secondo,volume,pan,riverbero); end(m,inizio_scelta,durata,(nota1,nota2),ta,tb); m.save(file,[(voce48k.wav,0.3)]). Esempi: suoni_stagione1.py e episodi/prova/ep0."""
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
            R,y=wavfile.read(q); y=y/32768.; y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.14; y=sosfilt(butter(2,70,'high',fs=S,output='sos'),y)
            i=int(at*S); assert R==S and i+len(y)<N,'voce a 48 kHz mono e video piu\' lungo della voce'; v[i:i+len(y)]+=y; w=np.convolve(np.abs(y)[::480]>.012,np.ones(45),'same')>0; en[i:i+len(y)]=np.repeat(w,480)[:len(y)]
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
