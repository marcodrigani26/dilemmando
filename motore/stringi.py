"""python3 motore/stringi.py voce.wav [pausa_max=0.32]  -> accorcia le pause troppo lunghe (sovrascrive il file, il parlato non cambia)"""
import sys,subprocess,numpy as np
from scipy.io import wavfile
f=sys.argv[1]; mx=float(sys.argv[2]) if len(sys.argv)>2 else .32
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-c:a','pcm_s16le','/tmp/st.wav'],check=True)
r,y=wavfile.read('/tmp/st.wav'); z=y.astype('float32'); n=r//100
e=np.array([np.sqrt((z[i:i+n]**2).mean()) for i in range(0,len(z)-n,n)]); v=e>e.max()*.05
out=[]; i=0; m=int(mx*100)
while i<len(v):
    j=i
    while j<len(v) and v[j]==v[i]: j+=1
    a,b=i*n,j*n
    if not v[i] and j-i>m:
        k=m*n//2; f1=np.linspace(1,0,k//2); s1=z[a:a+k].copy(); s1[-len(f1):]*=f1; s2=z[b-k:b].copy(); s2[:len(f1)]*=f1[::-1]; out+=[s1,s2]
    else: out.append(z[a:b])
    i=j
o=np.concatenate(out); wavfile.write(f,r,o.astype('int16')); print(f'{len(y)/r:.2f} s -> {len(o)/r:.2f} s')
