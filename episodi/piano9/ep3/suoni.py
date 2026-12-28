import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from suoni import *
D=18.8; m=M(D); t=T(D); n=r.normal(size=len(t))
m.add(.20*np.sin(2*np.pi*50*t)+.10*np.sin(2*np.pi*100*t)+lp(n,200)*.9,0,.4,0,.1)   # ronzio della lampada
m.add(pad((55,82.4,110,116.5),7.0,750,.2),0,.85,0,.5); m.add(pad((51.9,77.8,103.8,110),12.4,700,.4),6.4,.9,0,.5)
m.add(boom(),0,1.1); m.add(bell(311,2.2,1.6),.03,.3,0,.7); m.add(bell(330,2.2,1.6),.03,.22,.2,.7)   # colpo in apertura
for i,a in enumerate((3.72,3.86,4.0,4.14)): m.add(lp(r.normal(size=int(.08*S)),600)*np.exp(-T(.08)*50)*3,a,.55,-.4+.27*i,.4)   # piedi nudi
m.add(boom(),5.1,.7); m.add(bell(466,2,2),5.12,.26,.1,.7)
ct=T(.6); m.add(bp(r.normal(size=len(ct)),300,1200)*np.linspace(.1,1,len(ct))**2*.6+.12*np.sin(2*np.pi*(240*ct+120*ct*ct))*np.linspace(0,1,len(ct)),6.52,.5,0,.5)   # cigolio
m.add(boom(),7.14,1.3,0,.6); m.add(lp(r.normal(size=int(.25*S)),900)*np.exp(-T(.25)*22),7.14,1.3,0,.6); m.add(tone(1200,.12,40),7.32,.25,.2,.4)   # sbatte, serratura
m.add(whoosh(),7.6,.35); m.add(rise(1.6),9.75,.32); end(m,11.35,D,(233,155.6),.75,2.5)
m.save('out/v.wav',[('out/voce48.wav',.1)])
