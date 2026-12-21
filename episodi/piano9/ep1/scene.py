import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
F='Archivo Black'; CR=hx('F2EBD5'); GN=hx('9FB08A'); RD=hx('FF4B33'); YL=hx('F4C95D'); INK=hx('12160F')
T='IL NONO PIANO'
def seg(c,s,x,y,h,col):
    M={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
    w=h*.52; q=h*.11
    for i,ch in enumerate(s):
        X=x+i*w*1.45
        for k,(x0,y0,x1,y1) in dict(a=(0,0,1,0),b=(1,0,1,.5),c=(1,.5,1,1),d=(0,1,1,1),e=(0,.5,0,1),f=(0,0,0,.5),g=(0,.5,1,.5)).items():
            c.move_to(X+x0*w+(q*.6 if y0==y1 else 0),y+y0*h+(q*.6 if x0==x1 else 0)); c.line_to(X+x1*w-(q*.6 if y0==y1 else 0),y+y1*h-(q*.6 if x0==x1 else 0))
            c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(q); c.set_source_rgba(*col,1 if k in M[ch] else .08); c.stroke()
    c.set_line_cap(C.LINE_CAP_BUTT)
def metal(c,x,y,w,h,l='8C9682',d='4C5548'):
    g=C.LinearGradient(x,0,x+w,0)
    for o,k in((0,d),(.25,l),(.5,d),(.8,l),(1,d)): g.add_color_stop_rgb(o,*hx(k))
    c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def flick(t): return .55 if int(t*23)%19 in(0,2) else 1
def cab(c,t,op=0,top=700,edge=1):
    """lift frame with the two doors, op = opening 0..1"""
    w=390*(1-op)
    if w>2:
        metal(c,150,top,w,1760-top); metal(c,930-w,top,w,1760-top)
        c.set_source_rgba(0,0,0,.6); c.rectangle(150+w-3,top,3,1760-top); c.rectangle(930-w,top,3,1760-top); c.fill()
    for r in((0,0,W,top),(0,top,150,H-top),(930,top,150,H-top)): c.rectangle(*r)
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx('39422F')); g.add_color_stop_rgb(.5,*hx('4E5941')); g.add_color_stop_rgb(1,*hx('23291D')); c.set_source(g); c.fill()
    c.rectangle(0,1760,W,160); c.set_source_rgb(*hx('191D15')); c.fill()
    c.set_source_rgba(1,1,1,.12*edge); c.set_line_width(5); c.rectangle(147,top-3,786,1763-top); c.stroke()
def fl(c,t,d):
    n=min(9,3+int(t/.85)); sh=(4*math.sin(t*41) if n>5 else 1*math.sin(t*30))
    c.save(); c.translate(0,sh); cab(c,t,0,1095)
    glow(c,540,880,560,hx('C8D8A8'),.18*flick(t))
    rr(c,350,745,380,300,24); c.set_source_rgb(*hx('0D0A08')); c.fill(); glow(c,560,895,260,RD,.35)
    seg(c,str(n),585,800,190,RD); u=(t*1.6)%1
    for k in range(2): 
        y=960-(u+k*.5)%1*130; poly(c,[(430,y),(480,y+48),(380,y+48)],RD,math.sin(((u+k*.5)%1)*math.pi))
    # reflection of a person in the metal
    c.restore(); tag(c,T,1,F,CR)
    caption(c,t+1.2,['Il mio palazzo','ha *5* *piani.*'],F,84,CR,0,430,acc=YL)
    if n>5: caption(c,t,["L'ascensore *no.*"],F,84,CR,3.0,640,acc=RD)
def pan(c,t,d):
    vgrad(c,0,H,[(0,hx('39422F')),(.5,hx('5A664B')),(1,hx('23291D'))])
    z=1+.08*ss(0,d,t); c.save(); c.translate(540,1500); c.scale(z,z); c.translate(-540,-1500)
    metal(c,200,760,680,900,'A6B09A','6E7866'); c.set_source_rgba(0,0,0,.35); c.set_line_width(6); c.rectangle(200,760,680,900); c.stroke()
    for x,y in((235,795),(845,795),(235,1625),(845,1625)): c.arc(x,y,12,0,7); c.set_source_rgb(*hx('3B4235')); c.fill()
    for i in range(6):
        x=370+(i%2)*340; y=900+(i//2)*190; c.arc(x,y+6,72,0,7); c.set_source_rgba(0,0,0,.35); c.fill()
        c.arc(x,y,72,0,7); c.set_source_rgb(*hx('D9D6C4')); c.fill_preserve(); c.set_source_rgb(*hx('4A5142')); c.set_line_width(8); c.stroke()
        text(c,str(5-i),x,y+24,F,66,INK)
    p=.6+.4*math.sin(t*6); glow(c,540,1500,300,RD,.55*p); c.arc(540,1500,92,0,7); c.set_source_rgb(*mix(hx('8A1E12'),RD,p)); c.fill_preserve(); c.set_source_rgb(*hx('2A0F0A')); c.set_line_width(10); c.stroke()
    text(c,'9',540,1536,F,100,CR); c.restore(); c.set_source_rgba(0,0,0,.25*(1-flick(t))*2); c.paint()
    tag(c,T,1,F,CR); caption(c,t,["C'è un pulsante",'*in* *più.*'],F,84,CR,0,430,acc=RD); caption(c,t,["Ieri non c'era."],F,72,CR,2.0,650)
def corr(c,t,cam=0,all9=True):
    c.set_source_rgb(*hx('0B0D09')); c.paint(); f=flick(t)
    P=lambda X,Y,z:(540+X*900/z,1130+Y*900/z)
    zs=[1.0,3,5,7,9,11,13.]
    for a_,b_ in list(zip(zs,zs[1:]))[::-1]:
        a1,b1=max(.7,a_-cam),max(.75,b_-cam); L=cl(1.05-a1/12)*f
        for sg in(-1,1): poly(c,[P(sg*1.3,-1.6,a1),P(sg*1.3,-1.6,b1),P(sg*1.3,1.4,b1),P(sg*1.3,1.4,a1)],mix(hx('0B0D09'),hx('7C8A5E') if sg<0 else hx('6B7852'),L))
        poly(c,[P(-1.3,1.4,a1),P(1.3,1.4,a1),P(1.3,1.4,b1),P(-1.3,1.4,b1)],mix(hx('0B0D09'),hx('7E2F26'),L))
        poly(c,[P(-1.3,-1.6,a1),P(1.3,-1.6,a1),P(1.3,-1.6,b1),P(-1.3,-1.6,b1)],mix(hx('0B0D09'),hx('4E5941'),L))
        m,n=a1+.55,a1+1.5
        poly(c,[P(-.4,-1.59,m),P(.4,-1.59,m),P(.4,-1.59,n),P(-.4,-1.59,n)],mix(hx('0B0D09'),hx('F6F3D0'),cl(L*1.4)),ss(.95,1.4,a1))
        for sg in(-1,1):
            X=sg*1.29; poly(c,[P(X,-.95,m),P(X,-.95,n),P(X,1.4,n),P(X,1.4,m)],mix(hx('0B0D09'),hx('4A2E1C'),cl(L*1.25)))
            x,y=P(X,-.35,(m+n)/2); k=900/((m+n)/2)
            c.save(); c.translate(x,y); c.scale(.42,1); c.arc(0,0,.21*k,0,7); c.set_source_rgba(*YL,cl(L*1.3)); c.fill(); text(c,'9',0,.12*k,F,.33*k,INK,cl(L*1.3)); c.restore()
    glow(c,540,1130,330,hx('C8D8A8'),.10*f)
def opn(c,t,d):
    op=ss(.1,1.5,t); corr(c,t,cam=-1.2+1.6*ss(1.2,d,t)); e=ss(1.6,d,t)
    c.save(); c.translate(540,1130); c.scale(1+.55*e,1+.55*e); c.translate(-540,-1130); cab(c,t,op,700,1-ss(0,.2,e)); c.restore()
    g=C.LinearGradient(0,200,0,820); g.add_color_stop_rgba(0,0,0,0,.6); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,820); c.fill()
    tag(c,T,1,F,CR); caption(c,t,['Ogni porta ha','il *mio* numero.'],F,84,CR,1.9,430,acc=YL); caption(c,t,['Una è *aperta.*'],F,84,CR,4.85,650,acc=RD)
def ch(c,t,d):
    vgrad(c,0,1560,[(0,hx('39422F')),(1,hx('66734F'))]); vgrad(c,1560,H,[(0,hx('5E241D')),(1,hx('250E0B'))]); f=flick(t)
    # A door ajar
    c.rectangle(105,720,370,840); c.set_source_rgb(*hx('2A1A10')); c.fill(); g=C.LinearGradient(130,0,450,0); g.add_color_stop_rgb(0,*hx('FFE9A8')); g.add_color_stop_rgb(1,*hx('E08A2C')); c.set_source(g); c.rectangle(130,745,320,815); c.fill()
    poly(c,[(130,1560),(450,1560),(560,1920),(20,1920)],YL,.28)
    # shadow of someone inside
    sx=290+10*math.sin(t*1.3); c.arc(sx-55,985,42,0,7); c.set_source_rgba(*hx('2A1206'),.8); c.fill(); rr(c,sx-118,1035,126,560,50); c.fill()
    w=ss(0,1.6,t)*150; poly(c,[(450,745),(290-w*.2,715),(290-w*.2,1610),(450,1560)],hx('5A3822')); 
    c.save(); c.translate(365,880); c.scale(.6,1); c.arc(0,0,52,0,7); c.set_source_rgb(*YL); c.fill(); text(c,'9',0,28,F,80,INK); c.restore()
    # B stairs going down
    c.rectangle(605,720,370,840); c.set_source_rgb(*hx('0A0C08')); c.fill()
    for i in range(8):
        k=i/8; x=630+k*70; y=1540-i*62; ww=320-k*140; c.rectangle(x,y-62*(1-k*.3),ww,62); c.set_source_rgb(*mix(hx('8C9874'),hx('0A0C08'),k**.7)); c.fill(); c.rectangle(x,y-62*(1-k*.3),ww,7); c.set_source_rgba(1,1,1,.18*(1-k)); c.fill()
    rr(c,680,755,220,70,10); c.set_source_rgb(*hx('1F8A55')); c.fill(); text(c,'USCITA',790,806,F,42,CR); glow(c,790,790,240,hx('2FD98A'),.28*f)
    g=C.LinearGradient(0,980,0,1400); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.6); c.set_source(g); c.rectangle(0,980,W,940); c.fill()
    tag(c,T,1,F,CR); caption(c,t,['Che *faccio?*'],F,80,CR,0,430,acc=YL)
    choices(c,t,['ENTRO'],['SCENDO','LE SCALE'],F,YL,hx('3FE09A'),INK,ts=(1.2,2.35))
    if t>3.4: text(c,'Scrivi A o B nei commenti',CX,540,F,46,(1,1,1),ss(3.4,3.7,t)); text(c,'Il seguito tra 3 giorni',CX,605,F,36,CR,.85*ss(3.9,4.2,t))
run('s2',[(6.45,fl),(2.75,pan),(6.1,opn),(6.7,ch)])
