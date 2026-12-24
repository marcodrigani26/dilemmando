import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=26.3; m=M(D); t=T(D); n=r.normal(size=len(t))
car=np.where(t<2.3,1,np.where(t<4.4,1-.55*(t-2.3)/2.1,.45))*np.where(t>17.55,.7,1)   # l'auto rallenta e resta accesa
m.add((lp(n,160)*2.2+.12*np.sin(2*np.pi*47*t)*(1+.3*np.sin(2*np.pi*11*t))+bp(n,500,1400)*.10)*car,0,.5,0,.05)
m.add(pad((55,82.4,110,130.8),12.4,800),0,.8,0,.5); m.add(pad((51.9,77.8,123.5),14.0,700,.4),12.3,.9,0,.5)
m.add(boom(),0,.7); m.add(whoosh(),2.0,.5); m.add(boom(),2.4,.6)
ct=T(1.1); m.add(bp(((np.cumsum(120+60*np.sin(ct*5))/S)%1<.05)*1.,500,2600)*np.sin(np.pi*ct/1.1),5.0,.32,-.4,.6)   # cancello
for i in range(12): m.add(bp(r.normal(size=int(.03*S)),1500,6000)*np.exp(-T(.03)*90),6.8+i*.045+r.uniform(0,.02),.22*np.exp(-i*.12),r.uniform(-.3,.3),.2)   # crepa
m.add(whoosh(),8.4,.45); m.add(rise(2.0),9.2,.3); m.add(boom(),11.3,1.); m.add(bell(311,2.4,1.6),11.35,.3,0,.7); m.add(bell(330,2.4,1.6),11.35,.2,.2,.7)
for a in(13.85,15.15):
    for q,f in((0,880),(.18,1174)): m.add(tone(f if a<15 else f*.75,.5,7),a+q,.28,.2,.5)
m.add(rise(1.7),15.9,.32); m.add(whoosh(),17.3,.4)
for i in range(12): m.add(bell(r.uniform(2300,4600),.35,14),18.5+.05*i+r.uniform(0,.03),.09*np.exp(-i*.12),r.uniform(-.4,.4),.4)   # chiavi
end(m,17.55,D,(220,164.8),1.35,3.75)
m.save('out/v.wav',[('out/voce48.wav',.3)])
