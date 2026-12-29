import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
# colori, mare, barca, nebbia, assi vengono da ep1 ed ep2
_p2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ep2/scene.py'); _s2=open(_p2,encoding='utf8').read().split('\n')
_f=__file__; __file__=_p2; exec('\n'.join(_s2[:max(i for i,l in enumerate(_s2) if l.startswith('run('))])); __file__=_f
SK=hx('C3D2CC'); SH=hx('7F9A9C'); HA=hx('0F1C24'); JK=hx('24505A'); ML=hx('DCEBEA'); WD=hx('5A2A20'); DK=hx('060D14')
def cap(c,k0=0,k1=0): c.set_line_cap(C.LINE_CAP_ROUND)
def caps(c,x0,y0,x1,y1,w,col):
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(w); c.set_source_rgb(*col); c.move_to(x0,y0); c.line_to(x1,y1); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
def quad(c,r,lab,t,sec=1,wet=0):
    """lo stesso orologio dell'ep2, raggio r"""
    c.save(); c.scale(r/300,r/300)
    rr(c,285,-34,56,68,12); c.set_source_rgb(*hx('B98A3C')); c.fill()
    c.arc(0,0,300,0,7); c.set_source_rgb(*hx('D8A94B')); c.fill(); c.arc(0,0,262,0,7); c.set_source_rgb(*(hx('FFF4DC') if not wet else hx('C9D8CF'))); c.fill()
    for i in range(60):
        a=i*math.pi/30; r0=222 if i%5==0 else 240; c.set_source_rgb(*INK); c.set_line_width(11 if i%5==0 else 3); c.move_to(r0*math.sin(a),-r0*math.cos(a)); c.line_to(250*math.sin(a),-250*math.cos(a)); c.stroke()
    if lab: rr(c,-122,62,244,78,12); c.set_source_rgb(*(CO if not wet else TE)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); text(c,lab,0,120,F,52,INK,1,B)
    def hand(a,l,w,col): c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(-28*math.sin(a),28*math.cos(a)); c.line_to(l*math.sin(a),-l*math.cos(a)); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
    hand(math.radians(307),125,18,INK); hand(math.radians(48),190,11,INK)
    if sec: q=math.floor(t*2); u=ss(0,.12,t*2%1); hand(-(q+u)*math.pi/30-.4,205,5,CO)
    else: hand(-1.9+.03*math.sin(t*30)*(t*1.3%1<.2),205,5,CO)     # fermo, trema
    c.arc(0,0,15,0,7); c.set_source_rgb(*CO); c.fill()
    if wet:
        for x,y,q in((-150,-120,30),(120,-150,22),(170,40,34),(-90,190,26),(30,-60,18),(-190,40,16)): c.arc(x,y,q,0,7); c.set_source_rgba(1,1,1,.28); c.fill(); c.arc(x-q*.3,y-q*.3,q*.3,0,7); c.set_source_rgba(1,1,1,.8); c.fill()
        c.set_source_rgba(*INK,.55); c.set_line_width(4); c.move_to(-250,-60); c.line_to(-120,-20); c.line_to(-60,-90); c.line_to(40,-230); c.move_to(-120,-20); c.line_to(-140,80); c.stroke()   # vetro crepato
    c.restore()
def acqua(c,t,y0,y1):
    vgrad(c,y0,y1,[(0,hx('0C1B2C')),(.5,hx('17384A')),(1,hx('0D2330'))],-600,2300)
    for i in range(46):
        k=((i*.6180339)%1); y=y0+(y1-y0)*k; w=40+130*((i*.37)%1); x=(i*223+math.sin(t*.7+i)*36)%1500-250; c.set_source_rgba(*ML,.13*(.6+.4*math.sin(t*2+i*2))); rr(c,x,y,w,7,3.5); c.fill()
def goccia(c,x,y,r,a=1): c.move_to(x,y-r*2.1); c.curve_to(x+r*.4,y-r,x+r,y-r*.4,x+r,y+r*.1); c.arc(x,y+r*.1,r,0,math.pi); c.curve_to(x-r,y-r*.4,x-r*.4,y-r,x,y-r*2.1); c.close_path(); c.set_source_rgba(*hx('D6F1F2'),a); c.fill()
def dita(c,s=0,nails=1,col=SK,sh=SH):
    """dorso (o palmo) e quattro dita verso il basso; origine = nocche. s = stretta 0..1"""
    c.move_to(-82,-150); c.curve_to(-88,-90,-128,-60,-126,10); c.line_to(126,10); c.curve_to(128,-60,88,-90,82,-150); c.close_path(); c.set_source_rgb(*col); c.fill()
    for i,(x,l) in enumerate(((-94,112),(-32,150),(32,146),(92,104))):
        l*=1-.12*s; caps(c,x,8,x*1.05,l,64,sh); caps(c,x-3,4,x*1.05-3,l-5,56,col)
        c.set_source_rgba(*sh,.9); c.set_line_width(4)
        for q in(.0,.45): c.move_to(x-17,l*q+4); c.curve_to(x-6,l*q+11,x+6,l*q+11,x+17,l*q+4); c.stroke()
        if nails: rr(c,x*1.05-19,l-14,32,36,13); c.set_source_rgb(*mix(col,hx('5E7C8C'),.42)); c.fill(); rr(c,x*1.05-13,l-9,8,20,4); c.set_source_rgba(1,1,1,.35); c.fill()
    if nails:
        c.set_source_rgba(*sh,.55); c.set_line_width(7)
        for x in(-60,-20,22,62): c.move_to(x,-20); c.line_to(x*.6,-120); c.stroke()
def bordo(c,t,hand=1,off=0,lab='',tremo=0,impronta=0):
    """la mano sul bordo della barca, vista da dentro"""
    acqua(c,t,-300,1240); glow(c,300,820,700,ML,.16,.7)
    if hand:
        for i in range(3): u=(t*.5+i/3)%1; c.save(); c.translate(540,700); c.scale(1,.3); c.arc(0,0,90+190*u,0,7); c.restore(); c.set_source_rgba(*ML,.42*(1-u)); c.set_line_width(6); c.stroke()
        c.save(); c.translate(0,-off); poly(c,[(462,700),(618,700),(634,1090),(446,1090)],SH); poly(c,[(470,700),(600,700),(616,1090),(454,1090)],SK); c.save(); c.translate(540,704); c.scale(1,.26); c.arc(0,0,86,0,7); c.restore(); c.set_source_rgb(*hx('17384A')); c.fill(); c.restore()
    # bordo e interno
    c.rectangle(-600,1330,2300,900); c.set_source_rgb(*hx('2C1713')); c.fill()
    for i in range(9): c.rectangle(-300+i*200,1330,190,900); c.set_source_rgb(*mix(hx('2C1713'),hx('4F2C23'),(i*37%10)/10)); c.fill()
    c.rectangle(-600,1180,2300,160); c.set_source_rgb(*hx('9A3B2B')); c.fill(); c.rectangle(-600,1172,2300,22); c.set_source_rgb(*CR); c.fill(); c.rectangle(-600,1326,2300,26); c.set_source_rgb(*DK); c.fill()
    if impronta>0:
        a=impronta
        c.save(); c.translate(540,1195); 
        for x,l in((-94,112),(-32,150),(32,146),(92,104)): c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(50); c.set_source_rgba(*hx('4E1A14'),.8*a); c.move_to(x,10); c.line_to(x*1.05,l); c.stroke(); u=(t*.8+x*.01)%1; goccia(c,x*1.05,l+30+110*u,9,.7*a*(1-u))
        c.set_line_cap(C.LINE_CAP_BUTT); c.restore()
    if hand:
        c.save(); c.translate(540+tremo*math.sin(t*42),1195-off); c.save(); c.translate(8,16); c.set_source_rgba(0,0,0,.35); rr(c,-128,-20,262,190,50); c.fill(); c.restore()
        dita(c,.5+.5*math.sin(t*2.2)); c.restore()
        c.save(); c.translate(540,930-off); c.rotate(-.05); rr(c,-98,-44,196,88,14); c.set_source_rgb(*hx('20343C')); c.fill(); quad(c,92,lab,t,0,1); c.restore()
        for i,x in enumerate((-94,-32,32,92)):
            u=(t*.9+i*.27)%1; goccia(c,540+x*1.05,1370-off+u*u*330,11,.85*(1-u*.6)*(1 if off<5 else 0))
def s1(c,t,d):
    z=1.10+.10*ss(0,d,t); hit=9*max(0,1-t/.35)
    c.save(); cam(c,z,540+hit*math.sin(t*90),1120,1120); bordo(c,t,1,0,'',3*(t<.5)); c.restore()
    shade(c,900,.93); tag(c,T,3,F,CR,B); caption(c,t+1.6,['Una mano *bagnata*','sulla mia barca'],F,92,CR,0,435,B,TE)
def cam(c,z,x,y,Y): c.translate(540,Y); c.scale(z,z); c.translate(-x,-y)
def s2(c,t,d):
    z=1.3+1.35*ss(0,1.5,t)+.08*ss(1.5,d,t); c.save(); cam(c,z,540,930,1060); bordo(c,t+3); c.restore()
    shade(c,860,.95); tag(c,T,3,F,CR,B); caption(c,t,['Al polso ha','*il* *mio* *orologio*'],F,92,CR,.05,435,B,YE)
def s3(c,t,d):
    assi(c,-20,W+20,0,H); c.set_source_rgba(*DK,.45); c.paint(); glow(c,290,1000,520,YE,.35)
    k=ss(1.25,1.55,t)
    c.save(); c.translate(285,1010); c.rotate(-.08); rr(c,-66,-900,132,1800,0); c.set_source_rgb(*hx('20343C')); c.fill(); quad(c,215,'DOMANI',t,1,0); c.restore()
    if k>0:
        c.save(); c.rectangle(540,0,540,H); c.clip(); c.translate(540*(1-k),0); acqua(c,t,0,H); glow(c,800,1000,520,TE,.25); c.translate(805,1010); c.rotate(.07); rr(c,-66,-900,132,1800,0); c.set_source_rgb(*hx('17282F')); c.fill(); quad(c,215,'IERI',t,0,1); c.restore()
        c.rectangle(535,0,10,H); c.set_source_rgba(*CR,k); c.fill()
    for i in range(5): 
        u=(t*.8+i*.2)%1
        if k==1: goccia(c,640+i*85,1240+u*u*500,12,.8*(1-u))
    shade(c,800,.95); tag(c,T,3,F,CR,B)
    if t<1.3: caption(c,t,['Il mio segna','*domani*'],F,100,CR,.05,435,B,CO)
    else: caption(c,t,['Il suo?','*Ieri*'],F,100,CR,1.4,435,B,TE)
def cielo(c,t,k=1,mx=540,my=860,mr=130):
    """notte; k = quanto la luna e' scoperta"""
    vgrad(c,0,1040,[(0,hx('050B16')),(.6,mix(hx('0A1424'),hx('1C3350'),k)),(1,mix(hx('0E1B2A'),hx('45657A'),k))],-400,1900)
    c.rectangle(-400,1039,2300,500); c.set_source_rgb(*mix(hx('0E1B2A'),hx('45657A'),k)); c.fill()
    for i in range(40): c.arc((i*397)%1200-60,(i*211)%860,1.5+i%3*.6,0,7); c.set_source_rgba(*ML,.4*k); c.fill()
    glow(c,mx,my,mr*5,ML,.55*k); c.arc(mx,my,mr,0,7); c.set_source_rgb(*mix(hx('0E1B2A'),hx('EEF4E4'),.12+.88*k)); c.fill()
    for x,y,r in((-40,-30,24),(35,20,34),(-20,55,18),(60,-50,15)): c.arc(mx+x*mr/130,my+y*mr/130,r*mr/130,0,7); c.set_source_rgba(*hx('AFC2BE'),.5*k); c.fill()
def onde(c,t,hz=1040,k=1,mx=540):
    vgrad(c,hz,H+300,[(0,mix(hx('0C1722'),hx('2C4F62'),k)),(.3,mix(hx('08121C'),hx('16303F'),k)),(1,hx('07131D'))],-400,1900)
    for i in range(70):
        q=((i*.6180339)%1); y=hz+6+860*q**1.6; w=14+150*q; x=(R2[i]*1300+math.sin(t*.8+i)*30*(1+q))-100; near=abs(x+w/2-mx)<90+170*q
        c.set_source_rgba(*ML,k*(.5 if near else .10)*(.6+.4*math.sin(t*2.3+i*2))); rr(c,x,y,w,3+6*q,1.5+3*q); c.fill()
def nubi(c,t,k):
    """nuvole che si aprono: k 0 chiuse, 1 aperte"""
    for i,(x,y,r) in enumerate(((-330,-60,250),(-120,40,230),(90,-40,250),(300,50,240),(-220,130,200),(200,-130,210))):
        s=-1 if x<0 else 1; X=540+x+s*620*k+10*math.sin(t+i); c.save(); c.translate(X,860+y); c.scale(1,.55); g=C.RadialGradient(0,0,0,0,0,r); g.add_color_stop_rgba(0,*hx('0D1826'),1); g.add_color_stop_rgba(.6,*hx('0D1826'),.9); g.add_color_stop_rgba(1,*hx('0D1826'),0); c.set_source(g); c.rectangle(-r,-r,2*r,2*r); c.fill(); c.restore()
def barca2(c,x,y,s,t,vuoto=1,uomo=0,col=None):
    """barca vista di lato; gancio a prua, senza lampada"""
    col=col or hx('122433'); c.save(); c.translate(x,y+6*s*math.sin(t*1.6)); c.scale(s,s); c.rotate(.03*math.sin(t*1.5+1))
    if uomo: man(c,-30,20,.95,DK)
    c.move_to(-210,-40); c.curve_to(-170,70,-110,85,0,85); c.curve_to(110,85,180,70,235,-62); c.curve_to(120,-20,-100,-15,-210,-40); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_source_rgb(*mix(col,ML,.45)); c.set_line_width(8); c.move_to(-210,-40); c.curve_to(-100,-15,120,-20,235,-62); c.stroke()
    c.set_source_rgb(*mix(col,ML,.2)); c.set_line_width(12); c.move_to(170,-45); c.line_to(170,-215); c.line_to(222,-215); c.line_to(222,-190); c.stroke(); c.restore()
def s4(c,t,d):
    z=1.45-.45*ss(0,d,t); c.save(); cam(c,z,540,1150,1150); cielo(c,t,.45,780,820,80); onde(c,t,1000,.55,780); barca2(c,500,1190,.62,t,1,1,hx('4A1F1B')); c.restore(); fog(c,t,.22,2,1060,160)
    shade(c,760,.8); tag(c,T,3,F,CR,B); caption(c,t,['Sono *solo*','in mezzo al mare'],F,92,CR,.05,435,B,YE)
def lanterna(c,x,y,s,t,on=0,sw=1):
    """la lampada della barca, spenta"""
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.06*sw*math.sin(t*1.9)); c.set_source_rgb(*hx('B07B3C')); c.set_line_width(8); c.arc(0,-4,30,math.pi,0); c.stroke()
    poly(c,[(-52,40),(52,40),(24,4),(-24,4)],hx('7A5128')); rr(c,-50,38,100,126,14); c.set_source_rgb(*mix(hx('2B4048'),hx('FFE9A0'),on)); c.fill()
    rr(c,-36,50,14,96,7); c.set_source_rgba(1,1,1,.22); c.fill()
    c.set_source_rgb(*hx('0B1217')); c.set_line_width(7); c.move_to(0,158); c.line_to(0,128); c.stroke()
    if on>0: c.arc(0,120,9+16*on,0,7); c.set_source_rgba(*CO,on); c.fill(); glow(c,0,110,420,YE,.6*on)
    c.set_source_rgb(*hx('7A5128')); c.set_line_width(7)
    for q in(-48,48): c.move_to(q,40); c.line_to(q,164); c.stroke()
    rr(c,-58,160,116,24,6); c.fill(); c.restore()
def s5(c,t,d):
    cielo(c,t+3,.22,860,840,70); onde(c,t+3,1040,.3,860)
    sc=0
    for a in(1.45,1.85,2.2): sc=max(sc,max(0,1-(t-a)/.16) if t>=a else 0)      # prova a riaccenderla
    c.save(); cam(c,1+.08*ss(0,d,t),540,1100,1100)
    c.set_source_rgb(*hx('3C2418')); c.set_line_width(34); c.move_to(250,2000); c.line_to(250,790); c.line_to(560,790); c.stroke()
    glow(c,540,1080,560,ML,.13); lanterna(c,540,815,2.7,t,.55*sc)
    if sc>0: glow(c,540,1140,500,YE,.5*sc)
    for i in range(9):
        u=(t*.28+i/9)%1; c.arc(540+34*math.sin(u*8+i)*u,1090-330*u,8+26*u,0,7); c.set_source_rgba(*FOG,.16*(1-u)); c.fill()
    c.restore(); shade(c,800,.85); tag(c,T,3,F,CR,B)
    if t<1.15: caption(c,t,['Ho spento','la *lampada*'],F,96,CR,.05,435,B,YE)
    else: caption(c,t,['e *non* *si*','*riaccende* più'],F,96,CR,1.2,435,B,CO)
    text(c,'Ha vinto la A: ho spento la lampada',CX,650,F,36,CR,.85*ss(.5,.8,t),B)
def s6(c,t,d):
    q=ss(.42,.72,t); c.save(); cam(c,1.16,540,1120,1120)
    if q<=0: bordo(c,t+5)
    if q>0:
        bordo(c,t+5,0,0,'',0,1)
        # la mano scivola via oltre il bordo
        if q<1:
            c.save(); c.rectangle(-600,-300,2300,1478); c.clip(); c.translate(540,1195+420*q); poly(c,[(-70,-495),(60,-495),(76,-105),(-86,-105)],SK); dita(c,1); c.translate(0,-265); quad(c,92,'',t,0,1); c.restore()
        u=ss(.66,1.6,t)
        for i in range(3): c.save(); c.translate(540,1000); c.scale(1,.3); c.arc(0,0,60+(170+90*i)*u,0,7); c.restore(); c.set_source_rgba(*ML,.6*(1-u)*(t>.62)); c.set_line_width(7); c.stroke()
    c.restore(); shade(c,900,.93); tag(c,T,3,F,CR,B); caption(c,t,['Poi la mano','*sparisce*'],F,104,CR,.03,435,B,CO)
GO=[(.30,560,1010,.35),(.75,470,1050,.45),(1.2,610,1095,.55),(1.62,500,1150,.68),(2.0,600,1215,.85),(2.33,450,1290,1.05),(2.62,620,1370,1.3),(2.88,500,1470,1.6),(3.1,580,1590,2.0)]   # gocce che si avvicinano
def buio(c,t,d):
    c.set_source_rgb(*hx('02060A')); c.paint()
    k=1-ss(3.2,3.6,t)
    for i in range(10):      # tavole del fondo, appena visibili
        x=-1.0+i*.222; c.move_to(540+130*x,960); c.line_to(540+1050*x,1960); c.set_source_rgba(*hx('34505C'),.30*k+.05); c.set_line_width(4); c.stroke()
    for t0,x,y,q in GO:
        u=t-t0
        if u<0:
            v=1+u/.16
            if v>0: goccia(c,x,y-260*q*(1-v*v),9*q,.8)
            continue
        c.save(); c.translate(x,y); c.scale(1,.34); c.arc(0,0,58*q,0,7); c.set_source_rgba(*hx('6E98A6'),.34*k+.04); c.fill(); c.arc(-14*q,-10*q,20*q,0,7); c.set_source_rgba(*ML,.5*k); c.fill()
        if u<.6: c.arc(0,0,(60+190*u/.6)*q,0,7); c.set_source_rgba(*ML,.75*(1-u/.6)); c.set_line_width(7*q); c.stroke()
        c.restore()
    e=ss(3.75,3.9,t)*(0 if 4.28<t<4.36 else 1)      # due occhi, vicinissimi
    if e>0:
        for s in(-1,1): c.save(); c.translate(540+s*74,1120); c.scale(1,.8*e); c.arc(0,0,25,0,7); c.restore(); c.set_source_rgb(*mix(DK,hx('E9F3EC'),.8)); c.fill(); c.arc(540+s*74,1120,11,0,7); c.set_source_rgb(*DK); c.fill(); glow(c,540+s*74,1120,90,ML,.16)
    tag(c,T,3,F,CR,B)
    if t<1.72: caption(c,t,['Sento','*gocciolare*'],F,104,CR,.15,435,B,TE)
    elif t<3.3: caption(c,t,['Sempre','*più* *vicino*'],F,104,CR,1.82,435,B,CO)
def s8(c,t,d):
    k=ss(.1,1.3,t); c.save(); cam(c,1.0+.12*ss(0,d,t),540,900,900); cielo(c,t,k,540,860,150); nubi(c,t,k); onde(c,t,1180,.1+.9*k); c.restore()
    shade(c,720,.6); tag(c,T,3,F,CR,B); caption(c,t,['Quando torna','la *luna...*'],F,96,CR,.05,435,B,YE)
def lui(c,x,y,k,t,mouth=0,turn=0,lit=1,look=0):
    """lui, fradicio, di fronte; y = seduta"""
    c.save(); c.translate(x,y+3*math.sin(t*1.5)); c.scale(k,k); D=lambda q:mix(DK,q,lit)
    c.move_to(-130,90); c.curve_to(-136,-70,-94,-108,-36,-122); c.line_to(36,-122); c.curve_to(94,-108,136,-70,130,90); c.close_path(); c.set_source_rgb(*D(JK)); c.fill_preserve(); c.set_source_rgba(*ML,.35); c.set_line_width(4); c.stroke()
    poly(c,[(-34,-124),(0,-60),(34,-124)],D(hx('8FA9A6'))); c.set_source_rgb(*D(hx('17363E'))); c.set_line_width(5); c.move_to(0,-60); c.line_to(0,90); c.stroke()
    c.rectangle(-23,-160,46,50); c.set_source_rgb(*D(SH)); c.fill()
    c.translate(0,-226); c.save(); c.scale(.82,1); c.arc(0,0,80,0,7); c.restore(); c.set_source_rgb(*D(SK)); c.fill()
    for s in(-1,1): c.arc(s*66-turn*5,6,13,0,7); c.set_source_rgb(*D(SK)); c.fill()
    for s in(-1,1): c.save(); c.translate(s*27+turn*13,4); c.scale(1,.8); c.arc(0,0,22,0,7); c.restore(); c.set_source_rgba(*D(hx('5E7C86')),.75); c.fill()     # occhiaie
    # capelli bagnati, a ciocche
    c.move_to(-70,12); c.curve_to(-80,-76,-40,-100,4,-98); c.curve_to(54,-98,80,-66,70,12); c.line_to(60,-16)
    for px,py,qx,qy in((52,-6,42,-44),(33,-20,22,-48),(10,-12,-2,-48),(-16,-22,-28,-46),(-42,-4,-54,-38)): c.line_to(px+turn*7,py); c.line_to(qx+turn*7,qy)
    c.line_to(-62,-6); c.close_path(); c.set_source_rgb(*D(HA)); c.fill()
    c.set_source_rgba(*ML,.28*lit); c.set_line_width(4); c.move_to(-40,-74); c.curve_to(-20,-86,10,-88,30,-80); c.stroke()
    bl=.1 if 2.1<t%3.7<2.2 else 1
    for s in(-1,1):
        X=s*27+turn*12; c.save(); c.translate(X,2); c.scale(1,bl); c.arc(0,0,12,0,7); c.restore(); c.set_source_rgb(*mix(DK,hx('F1F6EC'),max(lit,.75))); c.fill()
        if bl>.5: c.arc(X+turn*6+look,3,5.5,0,7); c.set_source_rgb(*DK); c.fill()
    c.set_source_rgb(*D(mix(SK,HA,.35))); c.set_line_width(4); c.move_to(turn*14,10); c.line_to(turn*14+6,24); c.line_to(turn*14-3,26); c.stroke()
    c.save(); c.translate(turn*11,47); c.scale(1,.13+.6*mouth); c.arc(0,0,19,0,7); c.restore(); c.set_source_rgb(*D(hx('35505C'))); c.fill()
    for i,(gx,gy) in enumerate(((-62,20),(62,24),(0,80),(-104,-20+226),(100,226-10),(18,82))):
        u=(t*.75+i*.173)%1; goccia(c,gx,gy+u*u*150,6.5,.9*(1-u)*max(.4,lit))
    c.restore()
def scafo(c,t,y=1330):
    """interno della barca, dalla nostra panca verso prua"""
    poly(c,[(230,y),(850,y),(1330,1980),(-250,1980)],hx('24130F')); c.save(); c.move_to(230,y); c.line_to(850,y); c.line_to(1330,1980); c.line_to(-250,1980); c.close_path(); c.clip()
    for i in range(9): q=(i/9)**1.5; c.rectangle(-300,y+650*q,1700,650*((i+1)/9)**1.5-650*q-6); c.set_source_rgb(*mix(hx('2A1713'),hx('55302A'),(i*37%10)/10)); c.fill()
    c.restore(); c.set_line_width(30); c.set_source_rgb(*hx('8A3427')); c.move_to(-265,1980); c.line_to(230,y); c.line_to(850,y); c.line_to(1345,1980); c.stroke(); c.set_line_width(9); c.set_source_rgb(*ML); c.move_to(-265,1964); c.line_to(230,y-15); c.line_to(850,y-15); c.line_to(1345,1964); c.stroke()
def fronte(c,t,k,lit,mouth=0,turn=0,y=1500,altra_=1):
    cielo(c,t,1,540,900,250); onde(c,t,1090,1)
    if altra_: barca2(c,150,1170,.72,t)
    scafo(c,t); lui(c,540,y,k,t,mouth,turn,lit); yb=y+90*k-75; w=310+480*(yb-1330)/650   # panca davanti
    c.rectangle(540-w,yb,2*w,34); c.set_source_rgb(*hx('A0644A')); c.fill(); c.rectangle(540-w,yb+34,2*w,78); c.set_source_rgb(*hx('5E3428')); c.fill()
def s9(c,t,d):
    hit=15*max(0,1-t/.4); c.save(); cam(c,1.14-.10*ss(0,.4,t)+.10*ss(.4,d,t),540+hit*math.sin(t*95),1180,1180); fronte(c,t,1.75,.30+.5*ss(.7,d,t)); c.restore()
    if t<.10: c.set_source_rgba(.9,1,1,.6*(1-t/.10)); c.paint()
    shade(c,800,.8); tag(c,T,3,F,CR,B); caption(c,t+.35,['Lui è seduto','*davanti* *a* *me*'],F,98,CR,0,435,B,CO)
def s10(c,t,d):
    c.save(); cam(c,1+.09*ss(0,d,t),540,1150,1150); cielo(c,t,1,540,1000,420); onde(c,t,1420,1); lui(c,540,1830,3.15,t+1,0,0,.95); c.restore()
    shade(c,800,.85); tag(c,T,3,F,CR,B); caption(c,t,['Ha la *mia*','*faccia*'],F,108,CR,.03,435,B,TE)
def s11(c,t,d):
    v=(.10<t<.65 or .85<t<1.85 or 2.15<t<3.35); mo=(.35+.5*abs(math.sin(t*13)))*v
    c.save(); cam(c,1+.10*ss(0,d,t),540,1180,1180); fronte(c,t+2,2.05,.92,mo,0,1580)
    k=ss(.65,1.25,t); c.save(); c.translate(540,1960-310*k); c.scale(1.15,1.15); caps(c,175,-235,30,-175,150,hx('1B3F48')); caps(c,175,-235,22,-172,136,hx('2B5C67')); dita(c,0,0,mix(SK,hx('E8D9CF'),.15),SH); caps(c,-118,-50,-176,20,54,SK); c.set_source_rgba(*SH,.9); c.set_line_width(5); c.move_to(-90,-70); c.curve_to(-30,-20,40,-30,100,-60); c.move_to(-60,-120); c.curve_to(-30,-70,-40,-30,-66,-2); c.stroke(); c.restore(); c.restore()
    shade(c,800,.85); tag(c,T,3,F,CR,B)
    if t<2.05: caption(c,t,['«Dammi','la *lampada*'],F,104,CR,.75,435,B,YE)
    else: caption(c,t,['e ti riporto','*a* *riva*»'],F,104,CR,2.1,435,B,TE)
def s12(c,t,d):
    q=ss(.25,.6,t); c.save(); cam(c,1+.35*ss(.7,d,t),540-150*ss(.7,d,t),1160,1160); fronte(c,t+6,1.75,.85,0,-1.5*q); c.restore()
    shade(c,800,.82); tag(c,T,3,F,CR,B); caption(c,t,['Poi guarda','*la* *sua* *barca*'],F,96,CR,.03,435,B,YE)
def s13(c,t,d):
    c.save(); cam(c,1.0+.16*ss(0,d,t),540,1040,1040); cielo(c,t+3,1,770,860,170); onde(c,t+3,1180,1,770)
    c.save(); c.translate(0,8*math.sin(t*1.6)); c.move_to(-200,1380); c.curve_to(80,1420,420,1400,700,1270); c.line_to(560,1990); c.line_to(-200,1990); c.close_path(); c.set_source_rgb(*hx('101F2B')); c.fill()
    c.set_source_rgb(*mix(hx('101F2B'),ML,.5)); c.set_line_width(14); c.move_to(-200,1380); c.curve_to(80,1420,420,1400,700,1270); c.stroke()
    c.set_source_rgb(*hx('0A151E')); c.set_line_width(38); c.move_to(300,1400); c.line_to(300,780); c.line_to(560,780); c.stroke(); c.set_source_rgba(*ML,.4); c.set_line_width(5); c.move_to(316,1390); c.line_to(316,798); c.line_to(560,798); c.stroke()
    c.translate(545,796); c.rotate(.22*math.sin(t*3.1)*math.exp(-t*.15)); c.set_source_rgb(*hx('C9D8D4')); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(0,0); c.line_to(0,96); c.arc_negative(-34,130,48,-.75,-3.6); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
    u=(t*.8)%1; goccia(c,-34,192+u*u*420,12,.9*(1-u)); c.restore(); c.restore()
    shade(c,760,.75); tag(c,T,3,F,CR,B); caption(c,t,['Il gancio della','lampada è *vuoto*'],F,90,CR,.03,435,B,CO)
def s14(c,t,d):
    cielo(c,t+4,.8,540,860,150); onde(c,t+4,1010,.8); barca2(c,150,1060,.5,t); lui(c,540,1120,.95,t,0,0,.8)
    poly(c,[(-10,1130),(1090,1130),(1090,1930),(-10,1930)],hx('140C0B')); 
    for i in range(8): c.rectangle(0,1140+i*100,W,92); c.set_source_rgb(*mix(hx('170E0D'),hx('2E1A16'),(i*37%10)/10)); c.fill()
    c.rectangle(0,1118,W,22); c.set_source_rgb(*hx('8A3427')); c.fill(); c.rectangle(0,1112,W,7); c.set_source_rgb(*ML); c.fill()
    shade(c,800,.8); tag(c,T,3,F,CR,B); caption(c,t,['Che *faccio?*'],F,92,CR,0,425,B,YE)
    choices(c,t,['GLI DO','LA LAMPADA'],['LA TENGO E','REMO DA SOLO'],F,TE,YE,INK,B,1265,ts=(1.05,3.18))
    a,b=ss(1.05,1.4,t),ss(3.18,3.5,t)
    if a>0: c.save(); c.translate(290,1690-20*(1-a)); c.scale(.62*a,.62*a); poly(c,[(-74,-230),(74,-230),(84,-130),(-84,-130)],JK); dita(c,0,0); caps(c,-118,-50,-170,16,54,SK); c.restore()
    if b>0:
        c.save(); c.translate(760,1715); c.scale(b,b); caps(c,-120,110,110,-110,16,hx('B07B3C')); c.save(); c.translate(122,-122); c.rotate(math.pi/4); c.scale(.5,1); c.arc(0,0,52,0,7); c.restore(); c.set_source_rgb(*hx('B07B3C')); c.fill(); lanterna(c,-34,-90,.85,t); c.restore()
    if t<5.6: text(c,'Una delle due è una trappola',CX,515,F,46,hx('FF9A80'),ss(.45,.7,t),B)
    else: text(c,'COMMENTA A o B',CX,540,F,84,(1,1,1),ss(5.6,5.8,t),B); text(c,'Seguimi: il finale esce sabato',CX,612,F,42,CR,.95*ss(6.0,6.3,t),B)
run('v',[(2.98,s1),(2.72,s2),(3.1,s3),(2.18,s4),(2.72,s5),(1.72,s6),(4.6,buio),(1.52,s8),(2.03,s9),(1.5,s10),(3.93,s11),(1.68,s12),(2.22,s13),(8.1,s14)])
