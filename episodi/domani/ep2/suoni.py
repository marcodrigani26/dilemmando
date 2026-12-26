import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=25.7; m=M(D); t=T(D); n=r.normal(size=len(t)); w=(.5+.5*np.sin(2*np.pi*t/5-1))**2
nb=np.clip((t-13)/1.5,0,1)   # nella nebbia il mare si spegne
m.add((bp(n,300,2500)*(.15+.6*w)+lp(n,250)*.9)*(1-.6*nb),0,.40,-.2,.05); m.add((bp(r.normal(size=len(t)),500,4000)*(.08+.4*np.roll(w,S*2)))*(1-.7*nb),0,.33,.4,.05)
m.add(pad((73.4,110,146.8,174.6),9.6,1200,.6),0,.75,0,.5); m.add(pad((69.3,103.8,138.6,164.8),4.8,900,.4),9.2,.75,0,.5); m.add(pad((55,82.4,110,116.5),D-13.4,750,.6),13.4,.9,0,.5)
m.add(boom(),0,.7)
for q,f in((.05,587),(.35,587),(.9,698)): m.add(tone(f,1.2,3,(1,.15,.05)),q,.22,.2,.7)
def passo(): return bp(r.normal(size=int(.11*S)),400,2600)*np.hanning(int(.11*S))
for i in range(5): m.add(passo(),1.75+i*.17,.4,-.5+.1*i,.1)
m.add(whoosh(.5),2.6,.35); m.add(lp(r.normal(size=int(.3*S)),500)*np.exp(-T(.3)*14)*3,3.2,.7,0,.4); m.add(boom(),3.2,.8)
def legno(f=95,d=.9): ct=T(d); return bp(((np.cumsum(f+30*np.sin(ct*7))/S)%1<.05)*1.,400,2200)*np.sin(np.pi*ct/d)
m.add(legno(),3.8,.35,-.3,.5); m.add(whoosh(1.4),3.9,.4); m.add(legno(80),7.2,.2,.4,.5)
for i in range(7): m.add(bp(r.normal(size=int(.02*S)),2500,7000)*np.exp(-T(.02)*200),5.65+i*.5,.55 if i%2 else .4,.1,.25); m.add(bell(2300 if i%2 else 1900,.12,40),5.65+i*.5,.10,.1,.2)   # ticchettio
m.add(boom(),5.65,.6); m.add(boom(),8.1,.9); m.add(bell(311,2.2,1.8),8.1,.26,0,.7); m.add(bell(330,2.2,1.8),8.1,.18,.2,.7)
for i in range(16): d=T(.12); f=r.uniform(900,1700); m.add(np.sin(2*np.pi*(f*d+2500*d*d))*np.exp(-d*38),9.4+r.uniform(0,2.6),.16,r.uniform(-.6,.6),.5)   # gocce
m.add(rise(1.5),11.05,.3); m.add(boom(),12.6,.9); m.add(bell(440,2.4,1.6),12.6,.28,-.2,.7); m.add(bell(466,2.4,1.6),12.6,.18,.2,.7)
ft=T(2.0)
for a in(13.6,): m.add(lp(((ft*73)%1-.5)+((ft*110)%1-.5)*.6,420)*np.sin(np.pi*ft/2)**.7,a,.75,-.5,.9)   # corno da nebbia
m.add(legno(70,1.1),15.3,.3,-.5,.6); m.add(rise(1.2),15.5,.3); m.add(boom(),17.4,1.0)
end(m,19.0,D,(220,277.2),1.14,2.53)
m.save('out/v.wav',[('out/voce48.wav',.3)])
