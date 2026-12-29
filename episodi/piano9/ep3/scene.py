import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
# colori, scarpe, cifre e metallo vengono da ep1 ed ep2
_p2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ep2/scene.py'); _s2=open(_p2,encoding='utf8').read().split('\n')
_f=__file__; __file__=_p2; exec('\n'.join(_s2[:max(i for i,l in enumerate(_s2) if l.startswith('run('))])); __file__=_f
SK=hx('E3B48C'); HA=hx('2A1A14'); NVY=hx('27324A')
def wall(c,t,y=1180):
    f=flick(t); vgrad(c,-600,y,[(0,hx('0F130C')),(.6,hx('2F3827')),(1,hx('4A5540'))],-1200,3500); vgrad(c,y,2800,[(0,hx('4A1D17')),(.5,hx('260D0A')),(1,hx('120504'))],-1200,3500)
    c.rectangle(-1200,y-20,3500,22); c.set_source_rgb(*hx('1A1F14')); c.fill(); return f
def uomo(c,x,y,k,t,ph=0,mouth=0,turn=0,lit=1):
    """busto di fronte, y = piano del tavolo; tutti identici"""
    c.save(); c.translate(x,y+3*math.sin(t*1.5+ph)); c.scale(k,k); D=lambda q:mix(hx('0B0D09'),q,lit)
    c.move_to(-128,60); c.curve_to(-132,-70,-92,-112,-34,-124); c.line_to(34,-124); c.curve_to(92,-112,132,-70,128,60); c.close_path(); c.set_source_rgb(*D(NVY)); c.fill()
    c.rectangle(-24,-158,48,48); c.set_source_rgb(*D(mix(SK,HA,.3))); c.fill(); c.set_source_rgb(*D(RD)); c.set_line_width(12); c.arc(0,-134,36,.12*math.pi,.88*math.pi); c.stroke()
    c.translate(0,-226); c.save(); c.scale(.82,1); c.arc(0,0,80,0,7); c.restore(); c.set_source_rgb(*D(SK)); c.fill()
    for s in(-1,1): c.arc(s*66,6,14,0,7); c.set_source_rgb(*D(SK)); c.fill()
    c.move_to(-69,2); c.curve_to(-78,-74,-40,-98,4,-96); c.curve_to(52,-96,78,-66,69,2); c.curve_to(62,-22,56,-38,44,-46); c.curve_to(10,-32,-30,-36,-50,-46); c.curve_to(-60,-34,-64,-20,-69,2); c.close_path(); c.set_source_rgb(*D(HA)); c.fill()
    bl=1 if (t*.37+.0)%1>.045 else .1      # battono le palpebre insieme
    for s in(-1,1):
        X=s*27+turn*7; c.save(); c.translate(X,0); c.scale(1,bl); c.arc(0,0,12,0,7); c.restore(); c.set_source_rgb(*D(hx('F7F3E6'))); c.fill()
        if bl>.5: c.arc(X+turn*4,1,6.5,0,7); c.set_source_rgb(*D(INK)); c.fill()
        c.set_source_rgb(*D(HA)); c.set_line_width(6); c.move_to(X-14,-20); c.line_to(X+14,-20); c.stroke()
    c.set_source_rgb(*D(mix(SK,HA,.35))); c.set_line_width(4); c.move_to(turn*8,6); c.line_to(turn*8+6,22); c.line_to(turn*8-3,24); c.stroke()
    c.save(); c.translate(turn*6,45); c.scale(1,.16+.6*mouth); c.arc(0,0,20,0,7); c.restore(); c.set_source_rgb(*D(hx('6B2A22'))); c.fill(); c.restore()
def lampada(c,x,y,k=1,f=1):
    c.rectangle(x-3,-600,6,y+560); c.set_source_rgb(*hx('0A0C08')); c.fill(); poly(c,[(x-38*k,y-60*k),(x+38*k,y-60*k),(x+120*k,y+20*k),(x-120*k,y+20*k)],hx('8A2A1E'))
    c.save(); c.translate(x,y+22*k); c.scale(1,.2); c.arc(0,0,112*k,0,7); c.restore(); c.set_source_rgb(*hx('FFE9A8')); c.fill(); glow(c,x,y+60*k,620*k,YL,.40*f)
def sedia(c,x,y,k,front=1):
    """sedia vuota vista di fronte; y = piedi"""
    c.save(); c.translate(x,y); c.scale(k,k); c.save(); c.scale(1,.16); c.arc(0,0,170,0,7); c.restore(); c.set_source_rgba(0,0,0,.5); c.fill()
    a,b=hx('8A5630'),hx('4E2E18')
    for s in(-1,1): c.rectangle(s*98-13,-520,26,330); c.set_source_rgb(*a); c.fill(); c.rectangle(s*92-10,-200,20,175); c.set_source_rgb(*b); c.fill()
    rr(c,-112,-530,224,170,18); c.set_source_rgb(*a); c.fill(); c.rectangle(-86,-320,172,24); c.fill()
    c.arc(0,-445,58,0,7); c.set_source_rgb(*YL); c.fill(); text(c,'9',0,-416,F,82,INK)
    poly(c,[(-104,-240),(104,-240),(136,-186),(-136,-186)],mix(a,YL,.18)); c.rectangle(-136,-186,272,24); c.set_source_rgb(*b); c.fill()
    for s in(-1,1): c.rectangle(s*122-13,-164,26,164); c.set_source_rgb(*a); c.fill()
    c.restore()
def piede(c,x,y,k,s,lit=1):
    c.save(); c.translate(x,y); c.scale(k*s,k); q=mix(hx('0B0D09'),SK,lit); d=mix(hx('0B0D09'),mix(SK,HA,.4),lit)
    c.save(); c.scale(1,.2); c.arc(0,14,52,0,7); c.restore(); c.set_source_rgba(0,0,0,.5); c.fill()
    rr(c,-21,-120,42,90,14); c.set_source_rgb(*q); c.fill(); c.move_to(-22,-62); c.curve_to(-30,-30,-42,-20,-40,-4); c.line_to(40,-4); c.curve_to(38,-26,26,-34,22,-62); c.close_path(); c.fill()
    for i,(X,r) in enumerate(((-29,14),(-9,10.5),(8,9.5),(22,8.5),(34,7.5))): c.arc(X,-5,r,0,7); c.set_source_rgb(*q); c.fill(); rr(c,X-r*.5,-9,r,r*.75,2); c.set_source_rgb(*mix(q,CR,.5)); c.fill()
    c.set_source_rgb(*d); c.set_line_width(3)
    for X in(-17,0,15): c.move_to(X,-16); c.line_to(X,-3); c.stroke()
    poly(c,[(-36,-330),(36,-330),(30,-98),(-30,-98)],mix(hx('0B0D09'),NVY,lit)); c.rectangle(-32,-112,64,16); c.set_source_rgb(*mix(hx('0B0D09'),hx('3A4866'),lit)); c.fill(); c.restore()
POS=[(1,.50,905),(2,.62,985),(3,.80,1105),(4,1.06,1285)]   # posto, scala, piano del tavolo
def tavola(c,t,sed=1):
    f=wall(c,t,960); lampada(c,540,800,.8,f)
    tb=[(430,900),(650,900),(1010,1580),(70,1580)]
    for i,k,y in POS:
        xh=540-(150+ (y-905)*.62+ 25*k)
        for s in(-1,1): X=540+s*(540-xh); c.save(); c.translate(X,0); c.restore(); uomo(c,X,y,k,t,i+s,0,-s,.62+.38*(1-abs(i-2)/3))
        # il tavolo copre i busti fila per fila
    poly(c,tb,hx('6A4326')); poly(c,[(70,1580),(1010,1580),(1010,1640),(70,1640)],hx('3A2212'))
    g=C.LinearGradient(0,900,0,1580); g.add_color_stop_rgba(0,*hx('FFE9A8'),.55); g.add_color_stop_rgba(1,*hx('FFE9A8'),.05); poly(c,tb); c.set_source(g); c.fill()
    for i,k,y in POS:
        for s in(-1,1):
            X=540+s*(86+(y-905)*.40+26*k); c.save(); c.translate(X,y+34*k); c.scale(1,.36); c.arc(0,0,62*k,0,7); c.set_source_rgb(*hx('D9D6C4')); c.fill(); c.arc(0,0,42*k,0,7); c.set_source_rgb(*hx('B8B49E')); c.fill(); c.restore()
    glow(c,540,1050,430,YL,.20*f,.7)
def s1(c,t,d):
    z=1.0+.10*ss(0,d,t); hit=8*max(0,1-t/.35)
    c.save(); cam(c,z,540+hit*math.sin(t*90),1130,1130); tavola(c,t+.6); c.restore()
    sh=ss(1.6,2.1,t); shade(c,760,.72); tag(c,T,3,F,CR); caption(c,t+1.6,['OTTO UOMINI','CON LA *MIA*','*FACCIA*'],F,100,CR,0,425,acc=RD)
def s2(c,t,d):
    c.save(); cam(c,1.0+.07*ss(0,d,t),540,1240,1240); f=wall(c,t,1060)
    for i in range(4): piede(c,190+i*205-42,1190,.78,1,.6); piede(c,190+i*205+42,1190,.78,-1,.6)
    for i in range(4): piede(c,165+i*250-58,1440,1.12,1); piede(c,165+i*250+58,1440,1.12,-1)
    c.rectangle(-200,860,1500,96); c.set_source_rgb(*hx('6A4326')); c.fill(); c.rectangle(-200,956,1500,26); c.set_source_rgb(*hx('2A180D')); c.fill()
    glow(c,540,1420,640,YL,.22*f,.5); c.restore(); shade(c,840,.75); tag(c,T,3,F,CR); caption(c,t,['TUTTI *SCALZI*'],F,108,CR,.02,450,acc=RD)
    
def bocca(c,x,y,k,t,ph,sm,turn=0,lit=1):
    """sorriso tirato sopra la bocca di uomo(); sm 0..1, negativo = angoli in giu'"""
    c.save(); c.translate(x,y+3*math.sin(t*1.5+ph)); c.scale(k,k); c.translate(turn*6,-226+45); D=lambda q:mix(hx('0B0D09'),q,lit)
    c.save(); c.scale(1,.6); c.arc(0,0,27,0,7); c.restore(); c.set_source_rgb(*D(SK)); c.fill()
    if sm>0:
        w=36*sm; c.move_to(-w,-9*sm); c.curve_to(-w*.6,24*sm,w*.6,24*sm,w,-9*sm); c.curve_to(w*.5,3,-w*.5,3,-w,-9*sm); c.close_path(); c.set_source_rgb(*D(hx('F4F0E2'))); c.fill_preserve(); c.set_source_rgb(*D(hx('6B2A22'))); c.set_line_width(3.5); c.stroke()
        for q in(-.5,-.17,.17,.5): c.move_to(w*q,1); c.line_to(w*q,13*sm); c.set_line_width(1.8); c.stroke()
    else: c.set_source_rgb(*D(hx('6B2A22'))); c.set_line_width(6); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(-17,6); c.curve_to(-8,-4,8,-4,17,6); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
    c.restore()
def s3(c,t,d):
    q=ss(.15,1.05,t)**1.6; bang=12*math.exp(-max(0,t-1.05)*12)*math.sin((t-1.05)*90) if t>1.05 else 0; via=ss(2.25,2.5,t)
    z=1.06+.75*ss(1.7,3.3,t); c.save(); cam(c,z,540+170*ss(1.7,3.3,t),1100,1100); c.translate(bang,0); f=wall(c,t,1500)
    c.rectangle(300,690,480,820); c.set_source_rgb(*hx('1D120B')); c.fill(); c.rectangle(328,718,424,792); c.set_source_rgb(*hx('66734F')); c.fill(); c.rectangle(328,1380,424,130); c.set_source_rgb(*hx('7E2F26')); c.fill()
    glow(c,540,1100,420,hx('C8D8A8'),.35*(1-q))
    if q<1: poly(c,[(328+424*q,1500),(752,1500),(1000,1920),(260+600*q,1920)],hx('C8D8A8'),.20)
    w=70+354*q; sk=90*(1-q); poly(c,[(328,718),(328+w,718-sk*.5),(328+w,1510+sk),(328,1510)],hx('5A3822'))
    for y0,y1 in((800,1060),(1140,1430)): poly(c,[(328+w*.14,y0-sk*.1),(328+w*.86,y0-sk*.4),(328+w*.86,y1+sk*.6),(328+w*.14,y1+sk*.2)],hx('472A18'))
    X=328+w*.9; c.arc(X,1100,17,0,7); c.set_source_rgb(*hx('2E1B0F')); c.fill(); c.arc(X,1100,6,0,7); c.set_source_rgb(*hx('0A0503')); c.fill()
    if via<1: c.arc(X,1100+260*via*via,15,0,7); c.set_source_rgba(*hx('E0B050'),1-via**4); c.fill()
    c.restore()
    if t>1.05: c.set_source_rgba(0,0,0,.28*ss(1.05,1.15,t)); c.paint()
    shade(c,760,.78); tag(c,T,3,F,CR)
    if t<2.0: caption(c,t,['LA PORTA SI CHIUDE','*DA* *SOLA*'],F,82,CR,.12,440,acc=RD)
    else: caption(c,t,['E LA *MANIGLIA*','NON C\'È PIÙ'],F,92,CR,2.05,440,acc=RD)
def s4(c,t,d):
    fl=1 if t<d-.5 else (.25 if int(t*22)%3 else 1)
    c.save(); cam(c,1.0+.12*ss(0,d,t),540,1250,1250); f=wall(c,t,1200)
    poly(c,[(470,700),(610,700),(900,1640),(180,1640)],YL,.13*fl); uomo(c,60,1330,1.25,t,0,0,1,.45); uomo(c,1020,1330,1.25,t,1,0,-1,.45)
    sedia(c,540,1540,1.45); lampada(c,540,680,.7,f*fl); c.restore()
    if fl<1: c.set_source_rgba(0,0,0,.6); c.paint()
    shade(c,700,.75); tag(c,T,3,F,CR)
    if t<1.5: caption(c,t,['RESTA UNA','SEDIA LIBERA'],F,96,CR,.1,440,acc=YL)
    else: caption(c,t,['LA *NONA*'],F,140,CR,1.55,480,acc=YL)
OCCHI=[(1.2,540,1010,.55),(2.9,360,1060,.65),(3.35,745,1050,.7),(3.8,190,1190,.95),(4.25,890,1200,1.0),(4.75,560,1290,1.35),(5.2,300,1430,1.75),(5.65,800,1440,1.9)]   # passi che si avvicinano
def buio(c,t,d):
    c.set_source_rgb(.012,.014,.012); c.paint(); glow(c,540,1250,900,hx('2F3827'),.16)
    for i,(t0,x,y,k) in enumerate(OCCHI):
        a=ss(t0,t0+.10,t)
        if a<=0: continue
        k*=1+.10*(t-t0)/3; bl=.1 if (t*.41+i*.17)%1<.035 else 1
        for s in(-1,1):
            c.save(); c.translate(x+s*32*k,y); c.scale(k,k*bl); c.arc(0,0,15,0,7); c.restore(); c.set_source_rgba(*hx('F3EFD8'),a); c.fill(); c.arc(x+s*32*k,y,7.5*k*min(1,bl*1.5),0,7); c.set_source_rgba(.02,.02,.02,a); c.fill(); glow(c,x+s*32*k,y,60*k,hx('F3EFD8'),.16*a)
    tag(c,T,3,F,CR)
    if t<2.35: caption(c,t,['POI SI SPEGNE','*LA* *LUCE*'],F,100,CR,.1,440,acc=YL)
    elif t<6.35: caption(c,t,['PIEDI NUDI CHE','*SI* *AVVICINANO*'],F,86,CR,2.75,440,acc=RD)
    else: caption(c,t,['QUANDO TORNA','LA LUCE...'],F,92,CR,6.5,440)
GR8=[(300,1090,.98),(540,1070,.98),(780,1090,.98),(90,1240,1.28),(990,1240,1.28),(250,1560,1.95),(830,1560,1.95),(540,1390,1.42)]
def gruppo(c,t,sm=0,no=0,lit=1):
    f=wall(c,t,1500); lampada(c,540,650,.75,f)
    for i in(0,1,2,3,4,7,5,6):
        x,y,k=GR8[i]; tr=(540-x)/900
        if i==7 and no: tr=no if no!=9 else 0
        uomo(c,x,y+(330*k if k>1.9 else 300*k)*.55,k,t,i*1.7,0,tr,lit*(.62 if k<1 else .8 if k<1.4 else 1))
        if sm: bocca(c,x,y+(330*k if k>1.9 else 300*k)*.55,k,t,i*1.7,sm if i!=7 else -1,tr,lit*(.62 if k<1 else .8 if k<1.4 else 1))
def torna(c,t,d):
    hit=16*max(0,1-t/.4); z=1.16-.12*ss(0,.5,t)+.10*ss(.5,d,t)
    c.save(); cam(c,z,540+hit*math.sin(t*95),1200,1200); gruppo(c,t+3); c.restore()
    if t<.10: c.set_source_rgba(1,1,.9,.55*(1-t/.10)); c.paint()
    shade(c,820,.82); tag(c,T,3,F,CR)
    if t<1.75: caption(c,t+.6,['SONO TUTTI','*IN* *PIEDI*'],F,112,CR,0,445,acc=RD)
    else: caption(c,t,['*INTORNO* *A* *ME*'],F,100,CR,1.8,460,acc=RD)
def s5(c,t,d):
    v=(.10<t<.70 or .95<t<1.95 or 2.2<t<3.25); mo=(.35+.5*abs(math.sin(t*13)))*v
    c.save(); cam(c,1.0+.14*ss(0,d,t),540,1150,1150); f=wall(c,t,1500)
    for x,k in((130,1.05),(950,1.05),(330,.85),(750,.85)): uomo(c,x,1330 if k>1 else 1230,k,t,x,0,0,.42)
    glow(c,540,760,520,YL,.35*f); uomo(c,540,1800,2.35,t,0,mo,0); c.restore()
    shade(c,820,.8); tag(c,T,3,F,CR)
    if t<2.05: caption(c,t,['«TOGLITI','LE *SCARPE*'],F,112,CR,.85,450,acc=RD)
    else: caption(c,t,['E TI FACCIAMO','*USCIRE*»'],F,100,CR,2.1,450,acc=GG)
    text(c,'Ha vinto la A: ho aperto la porta',CX,650,F,34,CR,.8*ss(2.4,2.7,t))
def ride(c,t,d):
    k=ss(1.45,2.3,t); sm=ss(.05,.7,t)
    c.save(); cam(c,1.06+.75*k,540,1200+20*k,1200); gruppo(c,t+8,max(.02,sm)); c.restore()
    if k>0:
        g=C.RadialGradient(540,1190,230,540,1190,760); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.75*k); c.set_source(g); c.paint()
    shade(c,820,.82); tag(c,T,3,F,CR)
    if t<1.4: caption(c,t,['*SORRIDONO* TUTTI'],F,84,CR,.08,460,acc=RD)
    else: caption(c,t,['TRANNE *UNO*'],F,112,CR,1.5,470,acc=YL)
def nega(c,t,d):
    e=cl(t/.2)*(1-ss(1.55,1.75,t)); tr=1.25*math.sin(t*9.5)*e+1.5*ss(1.72,1.95,t)
    c.save(); cam(c,1.0+.06*ss(0,d,t),540,1200,1200); f=wall(c,t,1500); glow(c,540,800,560,YL,.30*f)
    for x in(80,1000): uomo(c,x,1420,1.5,t,x,0,(540-x)/500,.35); bocca(c,x,1420,1.5,t,x,1,(540-x)/500,.35)
    c.save(); c.translate(10*tr,0); uomo(c,540,1795,2.5,t,0,0,tr); bocca(c,540,1795,2.5,t,0,-1,tr); c.restore(); c.restore()
    shade(c,820,.8); tag(c,T,3,F,CR)
    if t<1.7: caption(c,t,['LUI FA *NO*','CON LA TESTA'],F,98,CR,.05,445,acc=YL)
    else: caption(c,t,['E GUARDA','*IL* *MURO*'],F,110,CR,1.8,450,acc=RD)
def muro(c,t,d):
    f=flick(t); R=random.Random(9); c.save(); cam(c,1.22-.20*ss(0,d,t),600-60*ss(0,d,t),1180,1180)
    vgrad(c,-600,2600,[(0,hx('1A1F14')),(.45,mix(hx('1A1F14'),hx('66734F'),f)),(1,hx('1D2316'))],-1200,3500); glow(c,540,1150,620,YL,.20*f)
    for r_ in range(13):
        for q in range(9):
            x=40+q*122+R.uniform(-9,9); y=640+r_*92+R.uniform(-8,8); a=R.uniform(.55,.95); c.set_source_rgba(*hx('E9E3CC'),a); c.set_line_cap(C.LINE_CAP_ROUND)
            n=4 if (r_,q)!=(12,8) else 2
            for i in range(n): c.set_line_width(R.uniform(4,6.5)); c.move_to(x+i*17+R.uniform(-3,3),y+R.uniform(-4,4)); c.line_to(x+i*17+R.uniform(-4,4),y+54+R.uniform(-5,5)); c.stroke()
            if n==4: c.set_line_width(5.5); c.move_to(x-12,y+42+R.uniform(-6,6)); c.line_to(x+66,y+12+R.uniform(-6,6)); c.stroke()
    c.set_line_cap(C.LINE_CAP_BUTT); c.restore(); g=C.RadialGradient(540,1150,300,540,1150,1050); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.8); c.set_source(g); c.paint()
    shade(c,760,.88); tag(c,T,3,F,CR); caption(c,t+2,['E GUARDA','*IL* *MURO*'],F,110,CR,0,450,acc=RD)
def s6(c,t,d):
    f=wall(c,t,990)
    for i in range(8): uomo(c,82+i*131,1000,.50,t,i,0,.0,.5)
    c.rectangle(-10,1000,1100,40); c.set_source_rgb(*hx('6A4326')); c.fill(); c.rectangle(-10,1040,1100,14); c.set_source_rgb(*hx('2A180D')); c.fill()
    glow(c,290,1560,330,YL,.30*f,.5); glow(c,770,1560,330,GG,.20*f,.5)
    g=C.LinearGradient(0,1060,0,1300); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.45); c.set_source(g); c.rectangle(0,1060,W,860); c.fill()
    shoe(c,290,1650,2.1); sedia(c,770,1690,.52); shoe(c,770,1700,1.0)
    shade(c,900,.72); tag(c,T,3,F,CR); caption(c,t,['CHE *FACCIO?*'],F,92,CR,0,425,acc=YL)
    choices(c,t,['MI TOLGO','LE SCARPE'],['MI SIEDO, MA','CON LE SCARPE'],F,YL,GG,INK,y=1165,ts=(1.0,3.1))
    if t<5.5: text(c,'Una delle due è una trappola',CX,520,F,46,hx('FF7A6B'),ss(.45,.7,t))
    else: text(c,'COMMENTA A o B',CX,545,F,80,(1,1,1),ss(5.5,5.7,t)); text(c,'Seguimi: il finale esce venerdì',CX,620,F,42,CR,.9*ss(5.9,6.2,t))
run('v',[(4.2,s1),(1.7,s2),(3.75,s3),(2.75,s4),(7.65,buio),(3.45,torna),(3.8,s5),(2.7,ride),(2.55,nega),(2.2,muro),(8.65,s6)])
