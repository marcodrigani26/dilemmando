import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=24.2; m=M(D); t=T(D)
m.add(pad((61.7,92.5,123.5,146.8),D,800,.6),0,.8,0,.5); m.add(.2*np.sin(2*np.pi*50*t)+lp(r.normal(size=len(t)),200),0,.4,0,.1)
m.add(boom(),.35,1.); m.add(bell(500,.6,9),.5,.2)
for q in np.arange(4.8,7.6,.12): m.add(bp(r.normal(size=int(.06*S)),2000,7000)*np.hanning(int(.06*S)),q,.18,.2,.05)
for q in np.arange(8.4,23.5,1.): m.add(tone(1200,.08,30),q,.14,0,.2)
m.add(boom(),11.6,.8); m.add(rise(1.8),11.9,.3); end(m,13.75,D,(246.9,185),1.8,4.9)
m.save('out/v.wav',[('out/voce48.wav',.3)])
