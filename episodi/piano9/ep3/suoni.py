import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=43.4; m=M(D); t=T(D); n=r.normal(size=len(t))
luce=np.where(t<12.4,1,np.where(t<20,.0,np.where(t<34.75,1,.8)))   # al buio il ronzio si spegne
m.add((.20*np.sin(2*np.pi*50*t)+.10*np.sin(2*np.pi*100*t))*lp(luce,20)+lp(n,200)*.9,0,.42,0,.1)
m.add(pad((55,82.4,110,116.5),12.6,750,.2),0,.85,0,.5)
m.add(pad((36.7,38.9,55),8.0,380,1.5),12.3,1.1,0,.5)   # buio: solo note basse
m.add(pad((51.9,77.8,103.8,110),15.0,700,.05),20.0,.95,0,.5); m.add(pad((51.9,77.8,103.8,110),9.0,650,.5),34.5,.9,0,.5)
m.add(boom(),0,1.1); m.add(bell(311,2.2,1.6),.03,.3,0,.7); m.add(bell(330,2.2,1.6),.03,.22,.2,.7)
def passo(a,v,p): m.add(lp(r.normal(size=int(.10*S)),520)*np.exp(-T(.10)*42)*3.2,a,v,p,.5)
for i,a in enumerate((4.2,4.35,4.5,4.65)): passo(a,.55,-.4+.27*i)
ct=T(.9); m.add(bp(r.normal(size=len(ct)),300,1200)*np.linspace(.1,1,len(ct))**2*.6+.12*np.sin(2*np.pi*(240*ct+100*ct*ct))*np.linspace(0,1,len(ct)),6.05,.5,0,.5)
m.add(boom(),6.95,1.4,0,.6); m.add(lp(r.normal(size=int(.25*S)),900)*np.exp(-T(.25)*22),6.95,1.4,0,.6)
for q,f in((0,2100),(.13,2500),(.21,2300)): m.add(bell(f,.4,12),8.35+q,.22,.3,.5)   # la maniglia cade
m.add(bell(466,2,2),11.15,.28,.1,.7); m.add(boom(),11.2,.7)
for q in(11.92,12.02,12.2): m.add(bp(r.normal(size=int(.04*S)),1800,6000)*np.exp(-T(.04)*60),q,.35,0,.3)   # luce che sfrigola
m.add(tone(900,.10,40),12.4,.5,0,.4); m.add(boom(),12.4,1.0)
for i,(a,p) in enumerate(((15.3,-.2),(15.75,.35),(16.2,-.6),(16.65,.6),(17.15,0),(17.6,-.4),(18.05,.45),(18.45,-.2),(18.8,.2))): passo(a,.5+.11*i,p); passo(a+.09,.3+.07*i,p)
m.add(rise(2.2),17.8,.5); 
for q in np.arange(16.0,19.9,.8): m.add(heart(),q,.55,0,.1)
m.add(boom(),20.0,1.7,0,.6); m.add(lp(r.normal(size=int(.5*S)),2600)*np.exp(-T(.5)*9),20.0,.9,0,.7)
for f in(311,330,466,494): m.add(bell(f,2.6,1.3),20.0,.26,.1,.8)   # colpo: sono tutti attorno
m.add(whoosh(),23.3,.35); m.add(pad((622,659,698),2.9,3000,1.8),27.2,.35,0,.7)   # sorrisi: archi stridenti
m.add(boom(),28.8,.9); m.add(bell(233,2.2,1.8),28.85,.3,0,.7)
m.add(whoosh(.4),31.75,.4,.4); 
gt=T(1.7); m.add(bp(r.normal(size=len(gt)),1500,5200)*(np.sin(2*np.pi*3.3*gt)>.35)*np.sin(np.pi*gt/1.7),32.75,.30,.2,.6)   # graffi sul muro
m.add(boom(),32.55,1.1,0,.6); m.add(rise(1.6),33.1,.30); end(m,34.75,D,(233,155.6),1.0,3.1)
m.save('out/v.wav',[('out/voce48.wav',.1)])
