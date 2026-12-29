import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=41.0; m=M(D); t=T(D); n=r.normal(size=len(t)); w=(.5+.5*np.sin(2*np.pi*t/5-1))**2
mare=np.interp(t,[0,14.5,15.6,18.6,19.0,19.9,20.3,21.5,D],[1,1,.35,.3,.08,.08,.8,1,.8])   # al buio il mare tace
m.add((bp(n,250,2200)*(.15+.55*w)+lp(n,240)*.9)*mare,0,.40,-.2,.05); m.add(bp(r.normal(size=len(t)),500,4000)*(.06+.3*np.roll(w,S*2))*mare,0,.28,.4,.05)
m.add(pad((55,82.4,110,116.5),15.6,800,.2),0,.85,0,.5); m.add(pad((36.7,38.9,55),4.2,380,1.0),15.3,1.0,0,.5)
m.add(pad((69.3,103.8,138.6,146.8),12.0,800,.05),21.6,.95,0,.5); m.add(pad((51.9,77.8,103.8,110),8.6,650,.5),32.4,.9,0,.5)
def legno(f=95,d=.9): ct=T(d); return bp(((np.cumsum(f+30*np.sin(ct*7))/S)%1<.05)*1.,400,2200)*np.sin(np.pi*ct/d)
def goccia(a,v,p,f=None): d=T(.13); f=f or r.uniform(850,1500); m.add(np.sin(2*np.pi*(f*d+2600*d*d))*np.exp(-d*34),a,v,p,.6)
def tonfo(a,v): m.add(lp(r.normal(size=int(.25*S)),900)*np.exp(-T(.25)*22),a,v,0,.6)
def splash(a,v): e=T(.9); m.add(bp(r.normal(size=len(e)),350,3800)*np.exp(-e*5)*np.minimum(1,e/.02),a,v,0,.5)
# mano sul bordo: colpo bagnato
m.add(boom(),0,1.3); tonfo(0,1.1); splash(.02,.5); m.add(bell(311,2.2,1.6),.03,.28,0,.7); m.add(bell(330,2.2,1.6),.03,.2,.2,.7); m.add(legno(80,1.1),.7,.35,-.3,.5)
for i in range(9): goccia(.5+i*.55,.16,r.uniform(-.5,.5))
m.add(whoosh(.8),2.75,.35); m.add(boom(),3.0,.6)
for i in range(6): m.add(bp(r.normal(size=int(.02*S)),2500,7000)*np.exp(-T(.02)*200),5.75+i*.5,.55 if i%2 else .42,-.2,.25); m.add(bell(2300 if i%2 else 1900,.12,40),5.75+i*.5,.10,-.2,.2)   # il suo ticchetta, l'altro no
m.add(boom(),6.98,.9); m.add(bell(233,2.2,1.8),7.0,.3,.3,.7)
ft=T(2.0); m.add(lp(((ft*73)%1-.5)+((ft*110)%1-.5)*.6,420)*np.sin(np.pi*ft/2)**.7,8.8,.5,-.5,.9)   # corno lontano
m.add(tone(700,.12,30),11.0,.3,0,.4); e=T(1.0); m.add(bp(r.normal(size=len(e)),2000,6000)*np.exp(-e*4),11.1,.18,0,.4)
for a in(12.43,12.83,13.18): m.add(bp(r.normal(size=int(.07*S)),1800,7000)*np.exp(-T(.07)*45),a,.5,.1,.3)   # prova a riaccenderla
m.add(whoosh(.4),14.05,.5); splash(14.32,.9); m.add(boom(),14.32,.9)
for i,(a,p) in enumerate(((.30,.1),(.75,-.3),(1.2,.35),(1.62,-.2),(2.0,.3),(2.33,-.45),(2.62,.4),(2.88,-.2),(3.1,.1))): goccia(15.32+a,.30+.09*i,p,1250-70*i); tonfo(15.32+a,.06+.075*i)
for a in(16.4,17.2,18.0,18.7): m.add(heart(),a,.5,0,.1)
m.add(legno(62,.8),19.0,.55,0,.6)     # silenzio, poi un solo scricchiolio
m.add(rise(1.5),20.0,.5); m.add(bell(440,2,1.6),20.1,.2,0,.7)
m.add(boom(),21.52,1.7,0,.6); tonfo(21.52,1.2); m.add(lp(r.normal(size=int(.5*S)),2600)*np.exp(-T(.5)*9),21.52,.8,0,.7)
for f in(311,330,466,494): m.add(bell(f,2.6,1.3),21.52,.25,.1,.8)
m.add(boom(),23.55,1.0); m.add(pad((622,659,698),2.0,3000,1.0),23.4,.32,0,.7)
for i in range(16): goccia(22.0+i*.62,.13,r.uniform(-.4,.4))
m.add(whoosh(.6),25.7,.4); m.add(legno(75,1.0),28.4,.3,.3,.5); m.add(whoosh(.5),29.25,.4,-.4)
m.add(boom(),30.7,1.1,0,.6); gt=T(2.0); m.add(np.sin(2*np.pi*(880+22*np.sin(2*np.pi*.5*gt))*gt)*np.sin(np.pi*gt/2)**2*(.5+.5*np.sin(2*np.pi*3*gt)),30.8,.05,.2,.7); m.add(legno(190,.5),30.95,.35,.1,.5); m.add(legno(170,.5),31.95,.3,-.1,.5)   # il gancio cigola
m.add(rise(1.5),31.4,.3); end(m,32.9,D,(220,277.2),1.05,3.18)
m.save('out/v.wav',[('out/voce48.wav',.1)])
