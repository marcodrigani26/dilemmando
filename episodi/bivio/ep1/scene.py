import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
F='Anton'; AM=hx('FFB648'); CR=hx('FFF1D6'); NV=hx('070B18'); TL=hx('4FD1C5'); RD=hx('FF5A4D')
R=random.Random(4); TR=[(R.uniform(0,90),(-1 if i%2 else 1)*R.uniform(5.2,15),R.uniform(4,8.5)) for i in range(90)]
ST=[(R.uniform(0,W),R.uniform(0,820),R.uniform(.8,2.4),R.random()*6) for _ in range(130)]
HZ=900; FO=950
def road(c,t,d=0,speed=15,fork=None,dash=True):
    vgrad(c,0,HZ+4,[(0,hx('050816')),(.65,hx('0F1A36')),(1,hx('27355A'))])
    for x,y,r,p in ST: c.arc(x,y,r,0,7); c.set_source_rgba(.85,.9,1,.35+.3*math.sin(t*2+p)); c.fill()
    # hills
    poly(c,[(0,HZ+2)]+[(x,HZ-40-55*math.sin(x*.004+1)-22*math.sin(x*.013)) for x in range(0,W+30,30)]+[(W,HZ+2)],hx('0B1226'))
    vgrad(c,HZ,H,[(0,hx('0C1220')),(1,hx('05070D'))])
    bend=lambda z,s=0:(.0016*math.sin(t*.5)*z*z if fork is None else s*.013*max(0,z-7)**1.75)
    P=lambda X,z,s=0,h=0:(W/2+(X+bend(z,s))*FO/z, HZ+(1.25-h)*FO/z)
    zs=[1.1*1.13**i for i in range(37)]
    for s in ((0,) if fork is None else (-1,1)):
        L=[P(-3.1,z,s) for z in zs]; Q=[P(3.1,z,s) for z in zs]
        poly(c,L+Q[::-1]); g=C.LinearGradient(0,HZ,0,1500)
        for o,k in((0,'141a2b'),(.12,'3a3a3e'),(.45,'5b5044'),(1,'2a2524')): g.add_color_stop_rgb(o,*hx(k))
        c.set_source(g); c.fill()
        for e in(-2.8,2.8): poly(c,[P(e-.07,z,s) for z in zs]+[P(e+.07,z,s) for z in zs[::-1]],CR,.5)
    off=(speed*t)%6
    for i in range(16):
        z=i*6-off+1.5
        if z<1.3 or(fork is not None and z>8): continue
        poly(c,[P(-.09,z),P(.09,z),P(.09,z+2.4),P(-.09,z+2.4)],CR,.8)
    # trees, far to near
    for z,X,h in sorted([((z-speed*t)%90+1.6,X,h) for z,X,h in TR],reverse=True):
        if fork is not None and z>7:
            if X<0: 
                if z>18: continue
            X=X*1.0+(0 if abs(X)>6 else 2)
        near=cl(1-z/34); col=mix(hx('0A1122'),hx('5A4A2A'),near**1.6*.8)
        x,y=P(X,z); k=FO/z
        if x<-500 or x>W+500: continue
        c.rectangle(x-.12*k,y-1.0*k,.24*k,1.0*k); c.set_source_rgb(*mix(col,(0,0,0),.4)); c.fill()
        for j in range(3):
            b=y-(.7+j*h*.24)*k; w=(1.5-.38*j)*k; poly(c,[(x-w,b),(x+w,b),(x,b-h*.45*k)],mix(col,(0,0,0),.18*j))
    if fork is None or True:
        glow(c,W/2-150,1330,620,AM,.30,.55); glow(c,W/2+150,1330,620,AM,.30,.55); glow(c,W/2,1010,420,AM,.18,.4)
def dashboard(c,t,time='03:12'):
    b=2*math.sin(t*9)+1.5*math.sin(t*5.3); c.save(); c.translate(0,b)
    c.move_to(-10,1620); c.curve_to(250,1490,830,1490,W+10,1590); c.line_to(W+10,H+20); c.line_to(-10,H+20); c.close_path(); c.set_source_rgb(*hx('06070C')); c.fill_preserve()
    c.set_source_rgba(*AM,.25); c.set_line_width(3); c.stroke()
    c.arc(330,1960,330,math.pi,2*math.pi); c.set_source_rgb(*hx('15171F')); c.set_line_width(46); c.stroke()
    c.arc(330,1960,350,math.pi*1.1,1.9*math.pi); c.set_source_rgba(1,1,1,.08); c.set_line_width(4); c.stroke()
    rr(c,640,1580,270,112,18); c.set_source_rgb(*hx('0A1418')); c.fill()
    glow(c,775,1636,230,TL,.28,.6); text(c,time if (t%1)<.6 else time.replace(':',' '),775,1668,'Inter Display',88,TL,1,True); c.restore()
def a(c,t,d):
    road(c,t); dashboard(c,t); tag(c,'IL NAVIGATORE',1,F,CR)
    caption(c,t+1.2,['IL *NAVIGATORE* MI HA','CHIAMATO PER *NOME.*'],F,94,CR,0,450,acc=AM)
def nav(c,t,d):
    road(c,t+4.5); c.set_source_rgba(0,0,0,.62); c.paint()
    z=1+.05*t/d; c.save(); c.translate(W/2,1080); c.scale(z,z); c.translate(-W/2,-1080)
    glow(c,W/2,1080,900,TL,.22); rr(c,120,730,840,700,54); c.set_source_rgb(*hx('0B0D12')); c.fill()
    c.save(); rr(c,150,760,780,640,34); c.clip(); c.set_source_rgb(*hx('12343A')); c.paint()
    c.save(); c.translate(540,1200); c.rotate(-.1+.02*t); o=(t*70)%130
    c.set_source_rgba(1,1,1,.10); c.set_line_width(16)
    for i in range(-9,10): c.move_to(i*130,-900); c.line_to(i*130,900); c.move_to(-900,i*130+o); c.line_to(900,i*130+o)
    c.stroke(); c.restore()
    c.move_to(540,1400); c.line_to(540,1090); c.curve_to(540,1000,740,1030,740,930); c.line_to(740,700); c.set_source_rgb(*AM); c.set_line_width(26); c.stroke()
    pu=(t*1.2)%1; c.arc(540,1215,50+80*pu,0,7); c.set_source_rgba(*CR,.35*(1-pu)); c.fill()
    poly(c,[(540,1150),(592,1262),(540,1236),(488,1262)],CR)
    g=t>2.5 and int(t*17)%9==0; rr(c,180,790,470,190,26); c.set_source_rgb(*hx('071A1E')); c.fill()
    text(c,'CASA' if not g else 'C4S4',215,862,'Inter Display',56,TL,1,True,'l'); text(c,'4 min',215,950,'Inter Display',84,CR,1,True,'l')
    a_=ss(.3,.5,t); rr(c,180,1290,720,86,24); c.set_source_rgba(*AM,a_); c.fill(); text(c,'Bentornato. Ti aspettavamo.',540,1348,'Inter Display',46,NV,a_,True); c.restore(); c.restore()
    tag(c,'IL NAVIGATORE',1,F,CR)
    caption(c,t,['DICE: «CASA, *4* *MINUTI*»'],F,88,CR,.1,430,acc=AM); caption(c,t,['MA CASA MIA È A *300* *KM*'],F,88,CR,3.6,560,acc=RD)
def key(c,L,kind,col):
    c.set_line_width(26); c.set_source_rgb(*col); c.arc(0,66,52,0,7); c.stroke(); c.rectangle(-15,116,30,L); c.fill()
    for i in range(3+kind): c.rectangle(12,116+L-30-i*34,24+12*((i+kind)%2),20); c.fill()
def keys(c,t,d):
    vgrad(c,0,H,[(0,hx('05060B')),(1,hx('0D0B10'))])
    c.save(); z=1.0+.07*t/d; c.translate(W/2,1100); c.scale(z,z); c.translate(-W/2,-1100)
    rr(c,90,380,900,900,150); c.set_source_rgb(*hx('1B1A24')); c.fill()
    c.move_to(20,1330); c.curve_to(60,1190,1020,1190,1060,1330); c.line_to(1120,2000); c.line_to(-40,2000); c.close_path(); c.set_source_rgb(*hx('262430')); c.fill()
    c.set_source_rgba(1,1,1,.07); c.set_line_width(5)
    for x in range(200,950,136): c.move_to(x,440); c.line_to(x,1200); c.move_to(x,1260); c.line_to(540+(x-540)*1.25,1900)
    c.stroke()
    for k in range(3):
        u=((t+.5)/1.9+k)%3; glow(c,-300+u*1500 if u<1.2 else -900,1050,720,AM,.42,1.2)
    glow(c,540,1330,520,AM,.35)
    sw=.10*math.exp(-t*.8)*math.sin(t*9)
    c.save(); c.translate(500,1060); c.set_source_rgba(0,0,0,.4)
    c.set_line_width(16); c.set_source_rgb(*hx('B9BCC8')); c.arc(0,0,74,0,7); c.stroke()
    for ang,L,k,col in((.75,220,0,hx('9A7B3C')),(.18,260,1,hx('C9CCD6')),(-.38,200,0,hx('D8A94B'))):
        c.save(); c.rotate(ang+sw); c.translate(0,74); key(c,L,k,col); c.restore()
    c.save(); c.rotate(-1.05-sw); c.translate(0,80); rr(c,-62,0,124,250,24); c.set_source_rgb(*hx('B23A32')); c.fill(); c.arc(0,30,12,0,7); c.set_source_rgb(*hx('1B1A24')); c.fill()
    c.translate(20,150); c.rotate(math.pi/2); text(c,'CASA',0,0,F,66,CR); c.restore(); c.restore(); c.restore()
    tag(c,'IL NAVIGATORE',1,F,CR)
    caption(c,t,['SUL SEDILE CI SONO','LE *MIE* CHIAVI'],F,92,CR,.05,440,acc=AM); caption(c,t,['PERSE NEL *2009*'],F,92,CR,3.05,680,acc=RD)
def fork(c,t,d):
    k=ss(0,1.2,t); road(c,6*(1-math.exp(-t*1.2)),speed=1,fork=1)
    # village left
    for i,(x,y,w,h) in enumerate(((20,850,80,70),(110,828,70,92),(190,862,90,58),(290,842,60,78))):
        c.rectangle(x,y,w,h); c.set_source_rgb(*hx('0A0F1C')); c.fill(); poly(c,[(x-8,y),(x+w+8,y),(x+w/2,y-34)],hx('0A0F1C'))
        for q in(0,1): c.rectangle(x+12+q*30,y+18,16,20); c.set_source_rgb(*AM); c.fill()
        glow(c,x+w/2,y+30,120,AM,.35)
    # forest right: two pale eyes
    for x in range(640,1120,42): poly(c,[(x-44,925),(x+44,925),(x,700-40*math.sin(x))],hx('050912'))
    if (t%3)<2.75:
        for x in(858,884): c.arc(x,868,5,0,7); c.set_source_rgba(*TL,ss(1.6,2.2,t)); c.fill()
    # sign
    c.rectangle(528,905,24,240); c.set_source_rgb(*hx('6B5535')); c.fill()
    poly(c,[(520,880),(400,880),(360,918),(400,956),(520,956)],hx('E9D9B0')); poly(c,[(560,880),(680,880),(720,918),(680,956),(560,956)],hx('E9D9B0'))
    text(c,'CASA',450,940,F,54,NV); text(c,'?',632,942,F,60,NV)
    g=C.LinearGradient(0,1000,0,1350); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.4); c.set_source(g); c.rectangle(0,1000,W,620); c.fill(); dashboard(c,t*.4,'03:16'); tag(c,'IL NAVIGATORE',1,F,CR)
    caption(c,t,['CHE *FACCIO?*'],F,100,CR,0,440,acc=AM)
    choices(c,t,['SEGUO IL','NAVIGATORE'],['LO SPENGO ED','ENTRO NEL BOSCO'],F,AM,TL,NV,ts=(1.6,3.9))
    if t>6.9: text(c,'Scrivi A o B nei commenti',CX,560,F,56,(1,1,1),ss(6.9,7.2,t)); text(c,'Il seguito tra 3 giorni',CX,630,F,42,CR,.8*ss(7.4,7.7,t))
run('s1',[(4.6,a),(6.65,nav),(5.7,keys),(9.45,fork)])
