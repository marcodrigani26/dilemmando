import cairocffi as C, numpy as np, cv2, math, random, subprocess, os, sys
W,H,FPS=1080,1920,30
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ss(a,b,x):
    x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def mix(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
def poly(c,p,col=None,a=1):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
    if col: c.set_source_rgba(*col,a); c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def vgrad(c,y0,y1,stops,x=0,w=W):
    g=C.LinearGradient(0,y0,0,y1); [g.add_color_stop_rgb(o,*k) for o,k in stops]
    c.set_source(g); c.rectangle(x,y0,w,y1-y0); c.fill()
def glow(c,x,y,r,col,a,sy=1.):
    c.save(); c.translate(x,y); c.scale(1,sy); c.set_operator(C.OPERATOR_ADD)
    g=C.RadialGradient(0,0,0,0,0,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.35,*col,a*.38); g.add_color_stop_rgba(1,*col,0)
    c.set_source(g); c.rectangle(-r,-r,2*r,2*r); c.fill(); c.restore()
def font(c,f,s,b=False): c.select_font_face(f,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL); c.set_font_size(s)
def text(c,s,x,y,f,sz,col,a=1,b=False,al='c'):
    font(c,f,sz,b); e=c.text_extents(s); w=e[4]
    c.move_to(x-(w/2 if al=='c' else w if al=='r' else 0),y); c.set_source_rgba(*col,a); c.show_text(s); c.new_path(); return w
CX=525   # text centre, clear of Instagram's right-hand buttons
def caption(c,t,lines,f,sz,col,t0=0,y=440,b=False,acc=None):
    """word by word; words wrapped in * use the accent colour"""
    font(c,f,sz,b); sp=c.text_extents('a a')[4]-c.text_extents('aa')[4]; i=0
    for k,l in enumerate(lines):
        ws=l.split(' '); w=[c.text_extents(v.replace('*',''))[4] for v in ws]; x=CX-(sum(w)+sp*(len(ws)-1))/2
        yy=y+k*sz*1.2
        for v,wd in zip(ws,w):
            a=ss(0,.16,t-t0-i*.085); 
            if a>0:
                s=v.replace('*',''); dy=(1-a)*16
                c.move_to(x,yy+dy); c.text_path(s); c.set_source_rgba(0,0,0,.55*a); c.set_line_width(sz*.13); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
                c.move_to(x,yy+dy); c.set_source_rgba(*(acc if '*' in v else col),a); c.show_text(s)
            x+=wd+sp; i+=1
def tag(c,name,ep,f,col,b=False):
    text(c,f"{name}  ·  EPISODIO {ep}",CX,300,f,34,col,.85,b)
def choices(c,t,A,B,f,cola,colb,ink,b=False,y=1215,ts=(2.2,4.4)):
    for k,(l,s,col,x) in enumerate((('A',A,cola,290),('B',B,colb,760))):
        a=ss(ts[k],ts[k]+.35,t)
        if a<=0: continue
        q=1+.045*max(0,math.sin(t*4.2-k*math.pi))*(t>ts[1]+1)
        c.save(); c.translate(x,y); c.scale(a*q,a*q)
        glow(c,0,0,210,col,.45); c.arc(0,0,92,0,7); c.set_source_rgba(*col,1); c.fill()
        font(c,f,120,b); e=c.text_extents(l); c.move_to(-e[0]-e[2]/2,-e[1]-e[3]/2); c.set_source_rgb(*ink); c.show_text(l); c.restore()
        for j,z in enumerate(s):
            font(c,f,50,b); w=c.text_extents(z)[4]; c.move_to(x-w/2,y+165+j*60); c.text_path(z)
            c.set_source_rgba(0,0,0,.7*a); c.set_line_width(9); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
            text(c,z,x,y+165+j*60,f,50,(1,1,1),a,b)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
_v=1-np.clip((np.hypot((xx-W/2)/(W*.95),(yy-H/2)/(H*.78))-.45)*.95,0,.6)
VIG=cv2.merge([(_v*255).astype(np.uint8)]*3); rng=np.random.default_rng(3)
GR=[cv2.merge([cv2.GaussianBlur(rng.normal(9,8,(H,W)).clip(0,40).astype(np.uint8),(0,0),.8)]*3) for _ in range(6)]
def finish(s,n,vig=True):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); a=cv2.cvtColor(a,cv2.COLOR_BGRA2BGR)
    if vig: a=cv2.multiply(a,VIG,scale=1/255)
    return cv2.subtract(cv2.add(a,GR[n%6]),(8,8,8,0))
def frame(scenes,t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); t0=0
    for d,fn in scenes:
        if t<t0+d or fn is scenes[-1][1]: break
        t0+=d
    c.save(); fn(c,t-t0,d); c.restore()
    k=min(ss(0,.18,t-t0) if t0 else 1, 1)     # quick dip between scenes
    if k<1: c.set_source_rgba(0,0,0,1-k); c.paint()
    s.flush(); return finish(s,int(t*FPS+.5))
def run(name,scenes):
    T=sum(d for d,_ in scenes)
    if len(sys.argv)>1 and sys.argv[1]=='still':
        ts=[float(v) for v in sys.argv[2:]]
        cv2.imwrite(f'out/{name}_sheet.jpg',np.hstack([cv2.resize(frame(scenes,t),(540,960),interpolation=cv2.INTER_AREA) for t in ts])); return
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f'out/{name}_v.tmp.mp4'],stdin=subprocess.PIPE)
    for n in range(round(T*FPS)): p.stdin.write(frame(scenes,n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(f'out/{name}_v.tmp.mp4',f'out/{name}_v.mp4')
