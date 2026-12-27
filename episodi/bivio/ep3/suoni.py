import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=26.0; m=M(D); t=T(D); n=r.normal(size=len(t))
m.add(lp(n,120)*1.1+.05*np.sin(2*np.pi*50*t),0,.4,0,.1)   # ronzio della casa
m.add(pad((55,82.4,110,130.8),10.6,800),0,.75,0,.5); m.add(pad((51.9,77.8,123.5),15.4,700,.5),10.3,.85,0,.5)
m.add(boom(),0,.7)
for i in range(8): m.add(bell(r.uniform(2300,4600),.35,14),.1+.05*i,.09*np.exp(-i*.12),r.uniform(-.4,.4),.4)   # chiavi
for q in(.75,.95): m.add(bp(r.normal(size=int(.05*S)),800,4000)*np.exp(-T(.05)*70),q,.6,0,.2)   # serratura
ct=T(1.4); m.add(bp(((np.cumsum(90+50*np.sin(ct*4))/S)%1<.05)*1.,400,2200)*np.sin(np.pi*ct/1.4),2.5,.30,-.4,.6)   # cigolio
m.add(boom(),3.95,1.2,-.2,.5); m.add(lp(r.normal(size=int(.25*S)),900)*np.exp(-T(.25)*22),3.95,1.2,-.2,.6)   # la porta sbatte
m.add(whoosh(1.0),4.6,.35); m.add(boom(),6.5,.7); m.add(bell(311,2.4,1.6),6.7,.26,0,.7); m.add(bell(330,2.4,1.6),6.7,.18,.2,.7)
m.add(lp(r.normal(size=int(.14*S)),1200)*np.exp(-T(.14)*30),8.2,.9,0,.3)   # portiera
et=T(2.6); en=np.minimum(1,et/.12)*np.exp(-et*.85); m.add((lp(r.normal(size=len(et)),220)*2.4+.3*np.sin(2*np.pi*(46*et+14*et*et)))*en,8.35,.8,0,.2)   # motore che si allontana
for q,f in((0,660),(.16,880),(.32,1174)): m.add(tone(f,.5,7),11.35+q,.28,.2,.5)   # si accende
for q,f in((0,880),(.18,1174)): m.add(tone(f,.5,7),13.05+q,.22,.2,.5)
for q,f in((0,660),(.18,622)): m.add(tone(f,.6,6),16.0+q,.3,.2,.6)
m.add(rise(1.6),14.5,.32); m.add(whoosh(),17.0,.4); end(m,17.25,D,(220,164.8),1.2,3.8)
m.save('out/v.wav',[('out/voce48.wav',.3)])
