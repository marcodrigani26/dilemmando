import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
# colori, metallo, ascensore e cifre a segmenti vengono dall'ep1
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ep1/scene.py'); _s=open(_p,encoding='utf8').read().split('\n')
exec('\n'.join(_s[:max(i for i,l in enumerate(_s) if l.startswith('run('))]))
GG=hx('3FE09A'); FH=620; X0,X1=330,750
def shade(c,y1=780,a=.6):
    g=C.LinearGradient(0,200,0,y1); g.add_color_stop_rgba(0,0,0,0,a); g.add_color_stop_rgba(.6,0,0,0,a*.8); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,y1); c.fill()
def man(c,x,y,ph,dr,mv):
    """sagoma che scende; x,y = piedi"""
    c.save(); c.translate(x,y); c.scale(dr*1.15,1.15); col=hx('0A0C08'); c.set_source_rgb(*col); c.set_line_cap(C.LINE_CAP_ROUND)
    b=5*abs(math.sin(ph))*mv
    for s in(1,-1):
        a=.55*math.sin(ph)*s*mv; kx,ky=42*math.sin(a),-46+0*a; fx=kx+38*math.sin(a-.35*mv*(s*math.cos(ph)>0)); c.set_line_width(20); c.move_to(0,-88+b); c.line_to(kx*.8,ky+b); c.line_to(fx,-8); c.stroke()
        c.set_line_width(13); c.move_to(fx-4,-6); c.line_to(fx+16,-6); c.stroke(); c.set_source_rgb(*RD); c.arc(fx-6,-8,5,0,7); c.fill(); c.set_source_rgb(*col)
        c.set_line_width(14); c.move_to(2,-150+b); c.line_to(-34*math.sin(a),-108+b); c.line_to(-34*math.sin(a)+14,-78+b); c.stroke()
    rr(c,-24,-168+b,48,90,20); c.fill(); c.arc(4,-196+b,25,0,7); c.fill(); c.set_line_cap(C.LINE_CAP_BUTT); c.restore()
KT=[(0,0),(.3,.02),(2.3,.30),(4.9,1.),(5.25,1.05),(6.05,2.),(6.3,2.06),(7.05,3.)]   # tempo -> piani scesi
def prog(t):
    for (a,p),(b,q) in zip(KT,KT[1:]):
        if t<=b: return p+(q-p)*cl((t-a)/(b-a))
    return KT[-1][1]
def scale_(c,t,d):
    f=flick(t); p=prog(t); k=int(min(2.999,p)); u=p-k; e=cl((u-.06)/.94)
    side=lambda k:(X0,X1) if k%2==0 else (X1,X0)
    a,b=side(k); x=a+(b-a)*e; N=9; y=k*FH+(math.floor(e*N)/N+ .6*ss(.3,1,e*N%1)/N)*FH if e<1 else (k+1)*FH
    cy=(p+.0)*FH; c.set_source_rgb(*hx('4B573E')); c.paint()
    c.save(); c.translate(0,1240-cy)
    for q in range(-2,6):
        Y=q*FH; g=C.LinearGradient(0,Y-FH,0,Y); g.add_color_stop_rgb(0,*mix(hx('11150D'),hx('56634A'),.75*f)); g.add_color_stop_rgb(1,*mix(hx('11150D'),hx('6D7B5C'),.95*f)); c.set_source(g); c.rectangle(0,Y-FH,W,FH+1); c.fill()
        c.set_source_rgba(0,0,0,.14); c.rectangle(0,Y-150,W,150); c.fill()
    for q in range(-1,5):
        Y=q*FH; a,b=side(q%2); s=1 if b>a else -1; n=9+q
        # numero dipinto sul muro, dal lato del pianerottolo
        tx=(a-s*40)+0; act=ss(.25,.02,abs(p-q)) if q>0 else 0
        nx=230 if a==X0 else 850
        if 9<=n<=12:
            vis=ss(780,900,1240-cy+Y-385); glow(c,nx,Y-300,300,RD if act>.05 else hx('C8D8A8'),(.12+.42*act)*vis); text(c,str(n),nx,Y-235,F,210,mix(CR,RD,act),.92*vis)
        # rampa verso il piano sotto
        N=9; dx=(b-a)/N; dy=FH/N; pts=[(a-s*600,Y)]
        for i in range(N): pts+=[(a+dx*i,Y),(a+dx*i,Y)] if i==0 else [(a+dx*i,Y+dy*i)]; pts+=[(a+dx*(i+1),Y+dy*i)] if i<N else []; pts+=[(a+dx*(i+1),Y+dy*(i+1))]
        low=[(b+s*0,Y+FH+46),(a+dx*.2,Y+70),(a-s*600,Y+46)]
        poly(c,pts+low,hx('1B2016'))
        c.set_source_rgb(*hx('A9B58F')); c.set_line_width(6); c.move_to(*pts[0]); [c.line_to(*z) for z in pts[1:]]; c.stroke()
        # corrimano
        c.set_source_rgba(*hx('12160F'),.75); c.set_line_width(9); c.move_to(a,Y-120); c.line_to(b,Y+FH-120); c.stroke(); c.set_line_width(5)
        for i in range(0,N+1): c.move_to(a+dx*i,Y+dy*i-120); c.line_to(a+dx*i,Y+dy*i); c.stroke()
    mv=1 if .02<u<.995 and t>.3 else 0
    man(c,x,y,p*26,1 if b0(k) else -1,1 if t>.3 else 0); c.restore()
    shade(c,800,.8); tag(c,T,2,F,CR)
    if t<2.2: caption(c,t+1.2,['Avete scelto','*le* *scale.*'],F,92,CR,0,430,acc=GG)
    elif t<4.85: caption(c,t,['Scendo, ma i','numeri *salgono.*'],F,84,CR,2.35,430,acc=RD)
    else: caption(c,t,['*10...*'],F,120,CR,4.95,460,acc=RD) if t<6 else caption(c,t,['*11...*'],F,120,CR,6.02,460,acc=RD)
def b0(k): return k%2==0
def shoe(c,x,y,k,a=1):
    """un paio di scarpe viste da dietro: tallone rosso, uguale per tutti"""
    for s in(-1,1):
        c.save(); c.translate(x+s*31*k,y); c.scale(k,k); c.rotate(s*.05)
        c.save(); c.translate(0,2); c.scale(1,.25); c.arc(0,0,38,0,7); c.restore(); c.set_source_rgba(0,0,0,.45*a); c.fill()
        c.move_to(-23,-6); c.curve_to(-26,-44,-19,-62,-15,-66); c.line_to(15,-66); c.curve_to(19,-62,26,-44,23,-6); c.close_path(); c.set_source_rgba(*hx('20242F'),a); c.fill()
        c.save(); c.translate(0,-64); c.scale(1,.38); c.arc(0,0,16,0,7); c.restore(); c.set_source_rgba(*hx('07080C'),a); c.fill()
        rr(c,-26,-13,52,15,5); c.set_source_rgba(*hx('EFEBDD'),a); c.fill(); rr(c,-8,-52,16,34,5); c.set_source_rgba(*RD,a); c.fill(); c.restore()
SH=[(225+i*210,1322) for i in range(4)]+[(225+i*210,1425) for i in range(4)]
def room12(c,t,feet=0,n=8,t0=0,shake=0,eye=1):
    f=flick(t); vgrad(c,-600,1235,[(0,hx('1A1F14')),(.55,hx('4B573E')),(1,hx('66734F'))],-1200,3500); vgrad(c,1235,2800,[(0,hx('6A2A22')),(.5,hx('3A1611')),(1,hx('1A0907'))],-1200,3500)
    c.rectangle(-1200,1212,3500,24); c.set_source_rgb(*hx('23291D')); c.fill()
    poly(c,[(345,1238),(735,1238),(960,1700),(120,1700)],YL,.10)
    c.save(); c.translate(shake,0)
    c.rectangle(322,640,436,596); c.set_source_rgb(*hx('1D120B')); c.fill(); c.rectangle(346,664,388,572); c.set_source_rgb(*hx('5A3822')); c.fill()
    for x,y,w,h in((376,870,150,130),(554,870,150,130),(376,1030,150,160),(554,1030,150,160)): c.rectangle(x,y,w,h); c.set_source_rgb(*hx('472A18')); c.fill(); c.set_source_rgba(1,1,1,.07); c.set_line_width(4); c.rectangle(x,y,w,h); c.stroke()
    c.arc(540,752,62,0,7); c.set_source_rgb(*YL); c.fill(); text(c,'12',540,777,F,68,INK)
    c.arc(540,842,11,0,7); c.set_source_rgb(*(hx('FFE9A8') if eye>.5 else hx('140A05'))); c.fill(); c.set_source_rgb(*hx('B98A3C')); c.set_line_width(5); c.arc(540,842,14,0,7); c.stroke()
    c.arc(706,1014,15,0,7); c.set_source_rgb(*hx('D8A94B')); c.fill()
    c.rectangle(348,1222,384,14); c.set_source_rgb(*hx('FFE9A8')); c.fill(); glow(c,540,1232,330,YL,.42*f,.35)
    if feet:
        for x in(478,560): c.rectangle(x,1220,48,18); c.set_source_rgba(*hx('1D0D05'),feet); c.fill()
    c.restore()
    for i,(x,y) in enumerate(SH[:n]):
        a=ss(0,.12,t-t0-i*.17); 
        if a>0: shoe(c,x,y-14*(1-a),1.12 if y<1400 else 1.25,a)
def cam(c,z,x,y,sy): c.translate(540,sy); c.scale(z,z); c.translate(-x,-y)
def porta(c,t,d):
    k=ss(1.95,2.6,t); k2=ss(4.15,4.6,t)
    c.save(); cam(c,1.0+.03*cl(t/1.95)-.13*k+.02*k2,540,1000+40*k,1040+15*k); room12(c,t,0,8,2.0)
    if k2>0: shoe(c,540,1630+60*(1-k2),2.0,k2)
    c.restore(); shade(c); tag(c,T,2,F,CR)
    if t<1.95: caption(c,t,['Al *12* c\'è','una porta *sola.*'],F,84,CR,.15,430,acc=YL)
    elif t<4.15: caption(c,t,['*8* *paia*','di scarpe.'],F,92,CR,2.05,430,acc=RD)
    else: caption(c,t,['Uguali','*alle* *mie.*'],F,92,CR,4.25,430,acc=RD)
KN=(.30,.62,.94,2.45)
def bussa(c,t,d):
    s=sum(9*math.exp(-(t-k)*14)*math.sin((t-k)*95) for k in KN if t>=k)
    z=1.36+.16*ss(1.4,d,t); c.save(); cam(c,z,540,960,1160); room12(c,t,ss(0,.3,t),8,-9,s,0 if t>1.45 and (t<2.75 or t>2.95) else 1)
    for k in KN:
        if 0<=t-k<.45:
            u=(t-k)/.45
            for q in(0,.35): c.arc(540,935,40+170*max(0,u-q),0,7); c.set_source_rgba(*CR,.55*(1-u)*(u>q or q==0)); c.set_line_width(6); c.stroke()
    c.restore(); shade(c,860,.85); tag(c,T,2,F,CR)
    if t<1.5: caption(c,t,['Da dentro','*bussano.*'],F,92,CR,.2,430,acc=RD)
    elif t<2.75: caption(c,t,['È la *mia*','voce.'],F,92,CR,1.62,430,acc=YL)
    else: caption(c,t,['«Apri.','*Tocca* *a* *te.»*'],F,96,CR,2.78,430,acc=RD)
def interno(c,x,y,w,h,t,k=1,yy=.40):
    """cabina vuota con la pulsantiera: il 9 acceso"""
    c.save(); c.rectangle(x,y,w,h); c.clip(); g=C.LinearGradient(x,0,x+w,0); [g.add_color_stop_rgb(o,*hx(q)) for o,q in((0,'59664A'),(.5,'A9B78E'),(1,'59664A'))]; c.set_source(g); c.paint()
    c.rectangle(x,y+h*.86,w,h*.14); c.set_source_rgb(*hx('3A1611')); c.fill(); X=x+w/2; Y=y+h*yy; p=.65+.35*math.sin(t*6)
    c.save(); c.translate(X,Y); c.scale(k,k); rr(c,-120,-190,240,400,18); c.set_source_rgb(*hx('6E7866')); c.fill_preserve(); c.set_source_rgba(0,0,0,.4); c.set_line_width(5); c.stroke()
    for i in range(6):
        a,b=-55+(i%2)*110,-140+(i//2)*82; c.arc(a,b,30,0,7); c.set_source_rgb(*hx('D9D6C4')); c.fill(); text(c,str(5-i),a,b+12,F,34,INK)
    glow(c,0,135,230,RD,.6*p); c.arc(0,135,56,0,7); c.set_source_rgb(*mix(hx('8A1E12'),RD,p)); c.fill(); text(c,'9',0,159,F,68,CR); c.restore(); c.restore()
def lift(c,t,d):
    z=1+.22*ss(1.5,d,t); c.save(); cam(c,z,540,1330,1330)
    interno(c,150,1095,780,665,t,1.25); cab(c,t,ss(.75,1.7,t),1095)
    rr(c,400,800,280,220,24); c.set_source_rgb(*hx('0D0A08')); c.fill(); glow(c,540,910,240,RD,.35); seg(c,'12' if t>.45 else '11',435,840,135,RD); c.restore()
    glow(c,540,1300,600,hx('C8D8A8'),.14*ss(.7,1.5,t)); shade(c,700,.6); tag(c,T,2,F,CR)
    caption(c,t,['Dietro di me,',"*l'ascensore.*"],F,84,CR,.2,430,acc=GG) if t<1.85 else caption(c,t,['Il *9* è già','*acceso.*'],F,92,CR,1.95,430,acc=RD)
def scelta(c,t,d):
    f=flick(t); vgrad(c,0,1560,[(0,hx('39422F')),(1,hx('66734F'))]); vgrad(c,1560,H,[(0,hx('5E241D')),(1,hx('250E0B'))])
    c.rectangle(105,720,370,840); c.set_source_rgb(*hx('1D120B')); c.fill(); c.rectangle(128,744,324,816); c.set_source_rgb(*hx('5A3822')); c.fill()
    for x in(155,302): 
        for y,h in((960,200),(1200,300)): c.rectangle(x,y,122,h); c.set_source_rgb(*hx('472A18')); c.fill()
    c.arc(290,840,54,0,7); c.set_source_rgb(*YL); c.fill(); text(c,'12',290,861,F,58,INK)
    c.rectangle(130,1546,320,14); c.set_source_rgb(*hx('FFE9A8')); c.fill(); glow(c,290,1556,280,YL,.45*f,.4)
    for x in(222,306): c.rectangle(x,1544,44,18); c.set_source_rgb(*hx('1D0D05')); c.fill()
    for i in range(8): shoe(c,130+(i%4)*107,1625+(i//4)*85,.72 if i<4 else .8)
    c.rectangle(605,720,370,840); c.set_source_rgb(*hx('0D0A08')); c.fill(); rr(c,705,735,170,100,12); c.set_source_rgb(*hx('1A0D0A')); c.fill(); seg(c,'12',728,752,64,RD)
    interno(c,625,850,330,710,t,.78,.23); metal(c,605,850,34,710); metal(c,941,850,34,710); glow(c,790,1150,360,RD,.22)
    g=C.LinearGradient(0,1060,0,1400); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.55); c.set_source(g); c.rectangle(0,1060,W,860); c.fill()
    tag(c,T,2,F,CR); caption(c,t,['Che *faccio?*'],F,92,CR,.2,430,acc=YL)
    choices(c,t,['APRO','LA PORTA'],['PRENDO',"L'ASCENSORE"],F,YL,GG,INK,y=1255,ts=(1.12,2.75))
    if t>4.2: text(c,'Scrivi A o B nei commenti',CX,540,F,46,(1,1,1),ss(4.2,4.5,t)); text(c,'Il seguito tra 3 giorni',CX,605,F,36,CR,.85*ss(4.6,4.9,t))
run('v',[(7.05,scale_),(5.45,porta),(4.0,bussa),(3.1,lift),(7.3,scelta)])
