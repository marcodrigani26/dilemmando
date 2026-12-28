"""python3 motore/copertina.py <storia> <n>  -> episodi/<storia>/ep<n>/copertina.jpg
Ogni storia ha episodi/<storia>/copertina.py con TITOLO, FONT, CORPO, COL, ACC, GRASSETTO, Y e sfondo(c,S), dove S contiene le funzioni di ep1/scene.py.
Stessa grafica per tutti gli episodi, cambia solo il numero. Tutto cio' che conta sta fra y 260 e 1660 (ritaglio 3:4 della griglia)."""
import sys,os,types
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,os.path.join(R,'motore'))
st,n=sys.argv[1],sys.argv[2]; sys.argv=['x']   # facoltativi in copertina.py della storia: ETICHETTA='ENIGMA', AB=False
from eng import *
src=open(f'{R}/episodi/{st}/ep1/scene.py',encoding='utf8').read().split('\n'); k=max(i for i,l in enumerate(src) if l.startswith('run('))
S={'__file__':os.path.abspath(f'{R}/episodi/{st}/ep1/scene.py'),'__name__':'s'}; exec('\n'.join(src[:k]),S); S=types.SimpleNamespace(**S)
K={}; exec("from eng import *\n"+open(f'{R}/episodi/{st}/copertina.py',encoding='utf8').read(),K); K=types.SimpleNamespace(**K)
s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); c.save(); K.sfondo(c,S); c.restore()
g=C.LinearGradient(0,200,0,1150); g.add_color_stop_rgba(0,0,0,0,.5); g.add_color_stop_rgba(.7,0,0,0,.35); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,1150); c.fill()
text(c,'DILEMMANDO',540,350,'Archivo Black',44,(1,1,1),.92)
for i,l in enumerate(K.TITOLO):
    font(c,K.FONT,K.CORPO[i],K.GRASSETTO); w=c.text_extents(l)[4]; y=K.Y[i]; c.move_to(540-w/2,y); c.text_path(l); c.set_source_rgba(0,0,0,.6); c.set_line_width(K.CORPO[i]*.12); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    text(c,l,540,y,K.FONT,K.CORPO[i],K.ACC if i==len(K.TITOLO)-1 else K.COL,1,K.GRASSETTO)
rr(c,390,K.Y[-1]+60,300,84,42); c.set_source_rgba(*K.ACC,1); c.fill(); text(c,f"{getattr(K,'ETICHETTA','EPISODIO')} {n}",540,K.Y[-1]+116,'Archivo Black',36,(.05,.05,.08))
for l,x,col in(('A',450,hx('FFB648')),('B',630,hx('4FD1C5'))) if getattr(K,'AB',True) else (): c.arc(x,1570,66,0,7); c.set_source_rgb(*col); c.fill(); text(c,l,x,1604,'Archivo Black',92,(.05,.06,.1))
s.flush(); o=f'{R}/episodi/{st}/ep{n}'; os.makedirs(o,exist_ok=True); cv2.imwrite(f'{o}/copertina.jpg',finish(s,0),[cv2.IMWRITE_JPEG_QUALITY,92]); print(o)
