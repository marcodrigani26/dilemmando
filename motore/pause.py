"""Rimonta la voce con pause scelte (silenzi di suspense).
python3 motore/pause.py in.wav out.wav "0.56-4.45+.25 4.67-6.05+.35 ..."   ogni pezzo: inizio-fine+pausa dopo. Tempi da allinea.py, con 0,04 s di margine prima e 0,07 dopo.
Stampa inizio e fine di ogni pezzo nel nuovo file."""
import sys,subprocess,re,numpy as np
from scipy.io import wavfile
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ac','1','-c:a','pcm_s16le','/tmp/pa.wav'],check=True)
r,y=wavfile.read('/tmp/pa.wav'); y=y.astype('float32'); out=[]; p=0; k=int(.012*r)
for i,m in enumerate(re.findall(r'([\d.]+)-([\d.]+)\+([\d.]+)',sys.argv[3])):
    a,b,g=map(float,m); s=y[int(a*r):int(b*r)].copy(); s[:k]*=np.linspace(0,1,k); s[-k:]*=np.linspace(1,0,k); out+=[s,np.zeros(int(g*r),'float32')]
    print(f'{i+1:2d}  {p:6.2f} {p+len(s)/r:6.2f}'); p+=len(s)/r+int(g*r)/r
wavfile.write(sys.argv[2],r,np.concatenate(out).astype('int16')); print('totale',round(p,2))
