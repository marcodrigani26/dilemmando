import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
# colori, cielo, mare, barca vengono dall'ep1
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ep1/scene.py'); _s=open(_p,encoding='utf8').read().split('\n')
exec('\n'.join(_s[:max(i for i,l in enumerate(_s) if l.startswith('run('))]))
FOG=hx('9FB4BD'); BK=hx('0B1520')
def shade(c,y1=780,a=.55):
    g=C.LinearGradient(0,200,0,y1); g.add_color_stop_rgba(0,*INK,a); g.add_color_stop_rgba(.6,*INK,a*.8); g.add_color_stop_rgba(1,*INK,0); c.set_source(g); c.rectangle(0,0,W,y1); c.fill()
def man(c,x,y,s,col=BK,ph=0,arm=0,rim=None):
    """sagoma in piedi, x,y = piedi; arm 0..1 alza un braccio"""
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND)
    for dx,cc in (([(5,rim)] if rim else [])+[(0,col)]):
        c.save(); c.translate(dx,0); c.set_source_rgb(*cc); c.set_line_width(20); w=26*math.sin(ph)
        for q in(1,-1): c.move_to(q*8,-86); c.line_to(q*(9+w*.4)+w*q*.4,-44); c.line_to(q*9+q*w,0); c.stroke()
        rr(c,-27,-172,54,96,20); c.fill(); c.arc(0,-200,26,0,7); c.fill(); c.set_line_width(14)
        c.move_to(-22,-156); c.line_to(-32,-118); c.line_to(-28,-82); c.stroke()
        a=arm; c.move_to(22,-156); c.line_to(34+22*a,-118-42*a); c.line_to(30+42*a,-82-150*a); c.stroke(); c.restore()
    c.set_line_cap(C.LINE_CAP_BUTT); c.restore()
def far(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-190,0),(-150,-50),(-60,-90),(60,-95),(150,-45),(230,0)],hx('1B2A3C'))
    poly(c,[(-40,-300),(40,-300),(60,-88),(-60,-88)],CR); poly(c,[(-46,-240),(46,-240),(51,-190),(-51,-190)],CO); poly(c,[(-56,-140),(57,-140),(60,-100),(-60,-100)],CO)
    c.rectangle(-30,-370,60,66); c.set_source_rgb(*hx('FFF0B8')); c.fill(); poly(c,[(-42,-368),(42,-368),(0,-410)],CO); glow(c,0,-338,230,YE,.6); c.restore()
def salgo(c,t,d):
    sky(c,t,1000,1); sea(c,t,1000,1560,1); far(c,890,1004,.62)
    bx,by=560,1290+8*math.sin(t*1.9); k=ss(1.7,3.35,t); hop=math.sin(math.pi*cl((t-2.55)/.7))
    mx=mix((130,),(535,),k)[0]; my=mix((1500,),(by+22,),ss(2.45,3.2,t))[0]-75*hop; s=1.35
    if t>=2.92: man(c,mx,my,s,BK,0,0,CO)
    c.save(); c.translate(bx,by+10*ss(3.1,3.3,t)*(1-ss(3.3,3.7,t))); boat(c,1.45,t); c.restore()
    sand(c,t,1450,20)
    if t<2.92: man(c,mx,my+(0 if k<=0 else -6*abs(math.sin(k*18))),s,BK,math.sin(k*18)*.9 if 0<k<1 else 0,0,CO)
    shade(c,760,.35); tag(c,T,2,F,CR,B)
    if t<2.05:
        caption(c,t+1.2,['*2* voti a *2.*'],F,104,CR,0,440,B,YE)
        for l,x,col in(('A',400,CO),('B',650,TE)):
            q=ss(-.4,.1,t); c.save(); c.translate(x,590); c.scale(q,q); c.new_path(); c.arc(0,0,66,0,7); c.set_source_rgb(*col); c.fill(); font(c,F,84,B); e=c.text_extents(l); c.move_to(-e[0]-e[2]/2,-e[1]-e[3]/2); c.set_source_rgb(*INK); c.show_text(l); c.restore()
        text(c,'=',CX,612,F,80,CR,1,B)
    else: caption(c,t,['Decido *io:*'],F,88,CR,2.1,430,B,YE); caption(c,t,['*salgo.*'],F,112,CR,3.02,555,B,CO)
def parte(c,t,d):
    k=ss(-.2,d+.3,t); sky(c,t+4,1000,1); sea(c,t+4,1000,H,1); far(c,890-60*k,1004,.62-.30*k)
    x=430+170*k; y=1330+30*k+8*math.sin(t*2.1); s=1.25
    for i in range(9):
        a=.4*(1-i/9); c.set_source_rgba(*CR,a); u=i*46+((t*90)%46); rr(c,x-250*s-u*1.1-60,y+62+i*7,120+10*i,7,3); c.fill()
    man(c,x-40,y+20,s,BK,0,0,CO); c.save(); c.translate(x,y); boat(c,s,t); c.restore()
    shade(c,760,.35); tag(c,T,2,F,CR,B); caption(c,t,['La barca parte','*da* *sola.*'],F,88,CR,.12,430,B,CO)
def assi(c,x0,x1,y0,y1):
    n=7; w=(x1-x0)/n
    for i in range(n):
        c.rectangle(x0+i*w,y0,w,y1-y0); c.set_source_rgb(*mix(hx('4A2A22'),hx('6B3B2C'),(i*37%10)/10)); c.fill(); c.set_source_rgba(0,0,0,.4); c.rectangle(x0+i*w,y0,6,y1-y0); c.fill()
        for j in range(5):
            c.set_source_rgba(0,0,0,.13); c.set_line_width(4); xx=x0+i*w+22+j*w/6; c.move_to(xx,y0); c.curve_to(xx+16,y0+(y1-y0)*.3,xx-14,y0+(y1-y0)*.6,xx+8,y1); c.stroke()
def orologio(c,t,d):
    assi(c,-20,W+20,0,H); sw=math.sin(t*1.7); glow(c,840+40*sw,760,900,YE,.35)
    z=.92+.10*ss(0,2.2,t)+.26*ss(2.35,2.95,t); c.save(); c.translate(530,1110); c.scale(z,z); c.translate(-40*ss(2.35,2.95,t),0); c.rotate(-.14+.012*sw)
    c.save(); c.translate(22,28); c.arc(0,0,300,0,7); c.set_source_rgba(0,0,0,.4); c.fill(); c.restore()
    for a in(-1,1):
        poly(c,[(-125,a*250),(125,a*250),(108,a*900),(-108,a*900)],hx('20343C')); c.set_source_rgba(*CR,.45); c.set_line_width(5); c.set_dash([22,16])
        for x in(-1,1): c.move_to(x*102,a*290); c.line_to(x*90,a*900); c.stroke()
        c.set_dash([])
    rr(c,285,-34,56,68,12); c.set_source_rgb(*hx('B98A3C')); c.fill()
    c.arc(0,0,300,0,7); c.set_source_rgb(*hx('D8A94B')); c.fill(); c.arc(0,0,262,0,7); c.set_source_rgb(*hx('FFF4DC')); c.fill(); c.arc(0,0,262,0,7); c.set_source_rgba(0,0,0,.25); c.set_line_width(8); c.stroke()
    for i in range(60):
        a=i*math.pi/30; r0=222 if i%5==0 else 240; c.set_source_rgb(*INK); c.set_line_width(11 if i%5==0 else 3); c.move_to(r0*math.sin(a),-r0*math.cos(a)); c.line_to(250*math.sin(a),-250*math.cos(a)); c.stroke()
    on=ss(2.45,2.7,t); rr(c,-122,62,244,78,12); c.set_source_rgb(*mix(hx('E7D9B6'),CO,on)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    text(c,'DOMANI',0,120,F,52,INK,1,B)
    def hand(a,l,w,col): c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(-28*math.sin(a),28*math.cos(a)); c.line_to(l*math.sin(a),-l*math.cos(a)); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
    hand(math.radians(307),125,18,INK); hand(math.radians(48),190,11,INK)
    q=math.floor(t*2); u=ss(0,.12,t*2%1); hand(-(q+u)*math.pi/30-.4,205,5,CO); c.arc(0,0,15,0,7); c.set_source_rgb(*CO); c.fill()
    c.arc(-70,-90,250,3.5,4.5); c.set_source_rgba(1,1,1,.0); c.new_path(); c.restore()
    shade(c,860,.92); tag(c,T,2,F,CR,B)
    if t<1.75: caption(c,t,["A bordo c'è","un *orologio.*"],F,88,CR,.15,430,B,YE)
    elif t<2.55: caption(c,t,['È il *mio.*'],F,104,CR,1.8,440,B,YE)
    else: caption(c,t,['E segna','*domani.*'],F,96,CR,2.6,430,B,CO)
DR=[(R.uniform(-350,330),R.uniform(-330,330),R.uniform(.1,2.2),R.uniform(26,70)) for _ in range(22)]
def biglietto(c,t,d):
    assi(c,-20,W+20,0,H); glow(c,840,760,900,YE,.28)
    z=.96+.05*ss(0,d,t)+.12*ss(2.9,3.6,t); c.save(); c.translate(530,1120); c.scale(z,z); c.rotate(-.045+.006*math.sin(t*1.7)); c.save(); c.translate(16,22); rr(c,-390,-370,780,740,10); c.set_source_rgba(0,0,0,.4); c.fill(); c.restore()
    def P(): 
        c.move_to(-390,-370); [c.line_to(x,-370+5*math.sin(x*.09)) for x in range(-370,390,20)]; c.line_to(390,-370); c.line_to(384,360); [c.line_to(x,368+6*math.sin(x*.07)) for x in range(370,-390,-20)]; c.line_to(-386,366); c.close_path()
    P(); c.set_source_rgb(*mix(hx('FFF1D2'),hx('D9CDB0'),ss(.2,2.6,t))); c.fill(); c.save(); P(); c.clip()
    for x,y,a,r in DR:
        u=ss(a,a+.7,t)
        if u>0: c.save(); c.translate(x,y); c.scale(1,.86); c.arc(0,0,r*(.5+.7*u),0,7); c.restore(); c.set_source_rgba(*hx('7E8F8C'),.17*u); c.fill()
    IK=hx('24407A'); wash=mix(IK,hx('6C7FA3'),ss(.8,2.8,t))
    text(c,'Non salire',-300,-200,HW,92,wash,1,True,'l'); text(c,'sulla barca',-300,-60,HW,92,wash,1,True,'l')
    # il punto finale si scioglie, sotto riaffiora la parola cancellata
    if t<2.2: c.arc(238,-68,8,0,7); c.set_source_rgba(*wash,1-ss(1.2,2.2,t)); c.fill()
    g=ss(1.7,2.6,t)*.28+.72*ss(3.28,3.6,t)
    if g>0:
        glow(c,-120,20,300,YE,.22*ss(3.28,3.7,t)); wd=text(c,'senza',-300,62,HW,104,mix(hx('6C7FA3'),hx('C23B22'),ss(3.28,3.6,t)),g,True,'l')
        for i in range(5): c.save(); c.translate(-300+wd+80+i*46,36+6*math.sin(i*2)); c.scale(1,.55); c.arc(0,0,46-3*i,0,7); c.restore(); c.set_source_rgba(*IK,.26*g); c.fill()
    text(c,'Scritto domani,',-300,178,HW,54,wash,1,True,'l'); text(c,'da te.',-300,250,HW,54,wash,1,True,'l'); c.restore()
    for x,y,a,r in DR:
        u=cl((t-a+.25)/.25)
        if 0<u<1: c.move_to(x+30*(1-u),y-500*(1-u)); c.line_to(x+30*(1-u)+4,y-500*(1-u)-46); c.set_source_rgba(*hx('CFE6EA'),.8); c.set_line_width(6); c.stroke()
    c.restore(); shade(c,860,.92); tag(c,T,2,F,CR,B)
    if t<1.4: caption(c,t,['Il biglietto','*si* *bagna.*'],F,88,CR,.18,430,B,TE)
    elif t<3.3: caption(c,t,['E riaffiora','una *parola:*'],F,88,CR,1.55,430,B,YE)
    else: caption(c,t,['*«senza...»*'],F,116,CR,3.3,470,B,CO)
def notte(c,t):
    vgrad(c,0,1000,[(0,hx('0B1630')),(.6,hx('27375A')),(1,hx('66788C'))]); vgrad(c,1000,H,[(0,hx('4A6272')),(.25,hx('203F52')),(1,hx('0B1C2B'))])
    for i in range(60):
        k=((i*.6180339)%1); y=1010+850*k**1.6; w=14+150*k; x=(R2[i]*1300+math.sin(t*.8+i)*30*(1+k))-100; c.set_source_rgba(*(YE if abs(x-650)<150+90*k else FOG),.22*(.6+.4*math.sin(t*2.3+i*2))); rr(c,x,y,w,3+6*k,1.5+3*k); c.fill()
def fog(c,t,a,seed=0,y0=900,sp=240):
    for i in range(9):
        x=(i*263+seed*170+t*(22+9*(i%3)))%1700-310; y=y0+((i*97+seed*50)%sp)-sp/2; r=300+40*(i%4)
        c.save(); c.translate(x,y); c.scale(1,.27); g=C.RadialGradient(0,0,0,0,0,r); g.add_color_stop_rgba(0,*FOG,a); g.add_color_stop_rgba(.5,*FOG,a*.55); g.add_color_stop_rgba(1,*FOG,0); c.set_source(g); c.rectangle(-r,-r,2*r,2*r); c.fill(); c.restore()
def altra(c,x,y,s,t,arm=0,dim=0):
    y+=6*s*math.sin(t*1.6); col=mix(BK,hx('4C5F70'),dim); man(c,x+10*s,y+20*s,s*1.05,col,0,arm)
    c.save(); c.translate(x,y); c.scale(-s,s); c.rotate(.03*math.sin(t*1.5+1)); c.move_to(-210,-40); c.curve_to(-170,70,-110,85,0,85); c.curve_to(110,85,180,70,235,-62); c.curve_to(120,-20,-100,-15,-210,-40); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_source_rgb(*mix(hx('24384A'),hx('60727F'),dim)); c.set_line_width(8); c.move_to(-210,-40); c.curve_to(-100,-15,120,-20,235,-62); c.stroke()
    c.set_source_rgb(*col); c.set_line_width(12); c.move_to(170,-45); c.line_to(170,-175); c.line_to(210,-175); c.stroke()   # gancio vuoto: niente lampada
    c.restore()
def prua(c,t,fl=1):
    """la nostra prua vista da dentro, con la lampada accesa"""
    o=6*math.sin(t*1.7); c.save(); c.translate(0,o)
    poly(c,[(560,1400),(1200,1960),(-90,1960)],hx('5A2A20')); c.save(); c.move_to(560,1440); c.line_to(1130,1960); c.line_to(-20,1960); c.close_path(); c.clip()
    for i in range(8): c.rectangle(0,1440+i*70,W,64); c.set_source_rgb(*mix(hx('4A2A22'),hx('7A4732'),(i*37%10)/10)); c.fill()
    c.restore()
    c.set_line_width(26); c.set_source_rgb(*hx('A8412F')); c.move_to(-90,1960); c.line_to(560,1400); c.line_to(1200,1960); c.stroke(); c.set_line_width(9); c.set_source_rgb(*CR); c.move_to(-90,1944); c.line_to(560,1384); c.line_to(1200,1944); c.stroke()
    c.set_source_rgb(*hx('3C2418')); c.set_line_width(22); c.move_to(560,1400); c.line_to(560,850); c.line_to(700,850); c.stroke()
    c.translate(692,858); c.rotate(.07*math.sin(t*1.9)); c.set_source_rgb(*hx('20140E')); c.set_line_width(6); c.move_to(0,0); c.line_to(0,34); c.stroke(); f=fl*(.88+.08*math.sin(t*11)+.05*math.sin(t*23))
    glow(c,0,120,560,YE,.55*f); poly(c,[(-52,66),(52,66),(24,32),(-24,32)],hx('20140E')); rr(c,-50,64,100,124,14); c.set_source_rgb(*mix(hx('8A5A20'),hx('FFE9A0'),f)); c.fill()
    c.save(); c.translate(0,160); c.scale(1+.06*math.sin(t*13),1+.1*math.sin(t*9)); c.move_to(0,-74); c.curve_to(34,-30,26,8,0,8); c.curve_to(-26,8,-34,-30,0,-74); c.set_source_rgb(*CO); c.fill(); c.move_to(0,-40); c.curve_to(16,-16,12,6,0,6); c.curve_to(-12,6,-16,-16,0,-40); c.set_source_rgb(1,1,.9); c.fill(); c.restore()
    c.set_source_rgb(*hx('20140E')); c.set_line_width(7)
    for x in(-48,48): c.move_to(x,66); c.line_to(x,190); c.stroke()
    rr(c,-58,186,116,22,6); c.fill(); c.restore()
def nebbia(c,t,d):
    k=ss(.1,3.6,t); z=1+.10*ss(3.1,3.9,t); c.save(); c.translate(330,960); c.scale(z,z); c.translate(-330,-960); notte(c,t); fog(c,t,.55,0,930); altra(c,290+40*k,1010+45*k,.55+.45*k,t,ss(3.1,3.45,t),1-ss(.3,2.0,t)*.95); fog(c,t*1.4,.42*(1-.35*k),1,1110,200); prua(c,t); c.restore()
    if t>3.2:
        for q in(0,.5,1.0,1.4):
            u=(t-3.3-q)/.6
            if 0<u<1:
                c.set_source_rgba(*CR,.6*(1-u)); c.set_line_width(7)
                for s in(-1,1): c.arc(345,770,60+130*u,(0 if s>0 else math.pi)-.5,(0 if s>0 else math.pi)+.5); c.stroke()
    shade(c,760,.5); tag(c,T,2,F,CR,B)
    if t<2.0: caption(c,t,['Nella nebbia,',"*un'altra* *barca.*"],F,86,CR,.25,430,B,YE)
    elif t<3.05: caption(c,t,['*Al* *buio.*'],F,108,CR,2.05,450,B,TE)
    elif t<4.0: caption(c,t,['Qualcuno','*grida:*'],F,96,CR,3.1,430,B,CO)
    else: caption(c,t,['«Spegni','*la* *lampada!»*'],F,100,CR,4.0,430,B,CO)
def scelta(c,t,d):
    notte(c,t+5); fog(c,t+5,.5,0,930); altra(c,330,1055,1.0,t+5,1,.05); fog(c,(t+5)*1.4,.27,1,1130,160); prua(c,t+5)
    g=C.LinearGradient(0,1080,0,1420); g.add_color_stop_rgba(0,*INK,0); g.add_color_stop_rgba(1,*INK,.75); c.set_source(g); c.rectangle(0,1080,W,860); c.fill()
    shade(c,760,.55); tag(c,T,2,F,CR,B); caption(c,t,['Che *faccio?*'],F,92,CR,.12,430,B,YE)
    choices(c,t,['LA SPENGO'],['LA TENGO','ACCESA'],F,TE,YE,INK,B,1290,ts=(1.14,2.53))
    if t>3.9: text(c,'Scrivi A o B nei commenti',CX,535,F,52,(1,1,1),ss(3.9,4.2,t),B); text(c,'Il seguito tra 3 giorni',CX,600,F,38,CR,.85*ss(4.4,4.7,t),B)
run('v',[(3.85,salgo),(1.8,parte),(3.7,orologio),(4.2,biglietto),(5.45,nebbia),(6.7,scelta)])
