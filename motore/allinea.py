"""python3 allinea.py voce.wav  -> frasi con inizio, fine e testo riconosciuto.
Prima volta: scarica il riconoscitore da github.com/k2-fsa/sherpa-onnx (release asr-models, sherpa-onnx-whisper-small.tar.bz2) in /tmp/w e pip install sherpa-onnx."""
import sys,glob,subprocess,numpy as np,sherpa_onnx as so
from scipy.io import wavfile
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar','48000','-c:a','pcm_s16le','/tmp/v.wav'],check=True)
W=glob.glob('/tmp/w/*/')[0]
asr=so.OfflineRecognizer.from_whisper(encoder=W+'small-encoder.int8.onnx',decoder=W+'small-decoder.int8.onnx',tokens=W+'small-tokens.txt',language='it',num_threads=2)
r,y=wavfile.read('/tmp/v.wav'); y=(y/32768).astype('float32'); n=r//100
e=np.array([np.sqrt((y[i:i+n]**2).mean()) for i in range(0,len(y)-n,n)]); v=e>e.max()*.03; i=0
while i<len(v):
    if v[i]:
        j=i
        while j<len(v) and v[j:j+18].any(): j+=1
        p=np.zeros(r//4,'float32'); s=asr.create_stream(); s.accept_waveform(r,np.r_[p,y[max(0,i-5)*n:(j+10)*n],p]); asr.decode_stream(s)
        print(f'>> {i/100:.2f} {j/100:.2f} {s.result.text.strip()}'); i=j
    i+=1
