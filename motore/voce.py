"""Genera voce.wav per ogni episodio che ha testo.txt e non ha ancora voce.wav (gira su GitHub Actions)."""
import glob,os,sys,time
from google import genai
STILE="Un uomo italiano sui 35 anni legge ad alta voce un foglio, con calma. Voce normale, colloquiale, accento italiano neutro. Pause naturali, nessuna enfasi da attore o da spot."
c=genai.Client(api_key=os.environ['GEMINI_API_KEY'],http_options={'api_version':'v1beta'}); err=0
for t in sorted(glob.glob('episodi/*/*/testo.txt')):
    o=os.path.join(os.path.dirname(t),'voce.wav')
    if os.path.exists(o): continue
    for k in range(4):
        try:
            r=c.models.generate_content(model='gemini-3.8-flash-tts',contents=[{'role':'user','parts':[{'text':open(t,encoding='utf8').read().strip(),'speech_metadata':{'style':STILE}}]}],config={'response_modalities':['AUDIO'],'speech_config':{'voice_config':{'voice':'Schedar'}}})
            d=r.candidates[0].content.parts[0].inline_data.data; assert len(d)>100000; open(o,'wb').write(d); print('ok',o,len(d)); break
        except Exception as x: print('tentativo',k+1,type(x).__name__,str(x)[:300]); time.sleep(20*(k+1))
    else: err=1
sys.exit(err)
