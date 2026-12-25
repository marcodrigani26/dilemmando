import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=26.9; m=M(D); t=T(D); n=r.normal(size=len(t))
m.add(.22*np.sin(2*np.pi*50*t)+.10*np.sin(2*np.pi*100*t)+lp(n,220)*1.0,0,.40,0,.1)
m.add(bp((np.sin(2*np.pi*100*t)>0)*1.-.5,1200,5000),0,.05,0,.2)
m.add(pad((58.3,87.3,116.5,123.5),12.6,700),0,.8,0,.5); m.add(pad((55,82.4,110,116.5),14.6,750,.4),12.3,.9,0,.5)
m.add(boom(),0,.7)
def passo(): return lp(r.normal(size=int(.09*S)),700)*np.exp(-T(.09)*45)*3+boom(.09)*.25
q=.35; k=0
while q<7.0: m.add(passo(),q,.42,(-1)**k*.25,.7); k+=1; q+=.40 if q<4.6 else (.5 if 4.8<q<5.2 else .2)   # passi, poi corre
for a,f in((5.0,466),(6.05,494),(7.05,523)): m.add(boom(),a,.6); m.add(bell(f,1.8,2),a,.26,.1,.7)
m.add(whoosh(),6.8,.45)
for i in range(8): m.add(passo(),9.05+i*.17,.55,-.35+.1*i,.3); m.add(tone(130+7*i,.25,14),9.05+i*.17,.16,0,.4)
m.add(boom(),11.2,.9); m.add(bell(311,2.2,1.8),11.22,.26,0,.7); m.add(bell(330,2.2,1.8),11.22,.18,.2,.7)
for a in(12.8,13.12,13.44,14.95): m.add(tone(95,.3,18,(1,.6,.35)),a,1.0,0,.5); m.add(lp(r.normal(size=int(.05*S)),900)*np.exp(-T(.05)*80)*3,a,.8,0,.5)   # colpi alla porta
m.add(rise(1.6),14.9,.28); m.add(boom(),16.5,.8)
m.add(bell(784,2,2),16.95,.34,-.2,.6); m.add(bell(622,2.2,2),17.22,.34,.2,.6); dt=T(1.1); m.add(bp(r.normal(size=len(dt)),120,900)*np.sin(np.pi*dt/1.1),17.2,.6,0,.4)
m.add(tone(660,.5,8),18.45,.3,0,.4); m.add(rise(1.0),18.55,.32)
end(m,19.6,D,(233,155.6),1.12,2.75)
m.save('out/v.wav',[('out/voce48.wav',.3)])
