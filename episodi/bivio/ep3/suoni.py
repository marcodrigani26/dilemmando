import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=19.4; m=M(D); t=T(D); n=r.normal(size=len(t))
m.add(lp(n,120)*1.1+.05*np.sin(2*np.pi*50*t),0,.4,0,.1)
m.add(pad((55,82.4,110,130.8),6.0,800,.2),0,.8,0,.5); m.add(pad((51.9,77.8,123.5),13.6,700,.5),5.7,.85,0,.5)
m.add(boom(),0,1.0); m.add(bell(311,2.2,1.6),.05,.28,0,.7); m.add(bell(330,2.2,1.6),.05,.2,.2,.7)   # colpo in apertura
m.add(lp(r.normal(size=int(.14*S)),1200)*np.exp(-T(.14)*30),1.72,.9,0,.3)   # portiera
et=T(2.2); en=np.minimum(1,et/.12)*np.exp(-et*.9); m.add((lp(r.normal(size=len(et)),220)*2.4+.3*np.sin(2*np.pi*(46*et+14*et*et)))*en,1.85,.8,0,.2)   # motore
m.add(boom(),4.0,1.2,-.2,.5); m.add(lp(r.normal(size=int(.25*S)),900)*np.exp(-T(.25)*22),4.0,1.2,-.2,.6)   # la porta sbatte
for q,f in((0,660),(.16,880),(.32,1174)): m.add(tone(f,.5,7),6.75+q,.28,.2,.5)
for q,f in((0,660),(.18,622)): m.add(tone(f,.6,6),10.75+q,.3,.2,.6)
m.add(rise(1.5),10.4,.32); m.add(whoosh(),11.6,.4); end(m,11.9,D,(220,164.8),.9,3.0)
m.save('out/v.wav',[('out/voce48.wav',.1)])
