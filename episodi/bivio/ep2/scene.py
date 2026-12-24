import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
# strada, cruscotto, chiavi e colori vengono dall'ep1
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ep1/scene.py'); _s=open(_p,encoding='utf8').read().split('\n')
exec('\n'.join(_s[:max(i for i,l in enumerate(_s) if l.startswith('run('))]))
WL=hx('3A3F55'); DK=hx('0A0E1B'); T='IL NAVIGATORE'
def cam(c,z,x,y,sy=1000): c.translate(540,sy); c.scale(z,z); c.translate(-x,-y)
def me(c,x,y,k,t,face=0):
    """sagoma alla finestra che saluta; x,y = base del collo"""
    c.save(); c.translate(x,y); c.scale(k,k); col=hx('14121C'); c.set_source_rgb(*col)
    c.save(); c.translate(40,22); c.rotate(.42+.26*math.sin(t*5)); rr(c,-11,-112,22,118,11); c.fill(); c.arc(0,-122,17,0,7); c.fill()
    for i in range(4): c.save(); c.translate(0,-122); c.rotate(-.5+i*.33); rr(c,-4,-36,8,30,4); c.fill(); c.restore()
    c.restore()
    c.move_to(-66,150); c.curve_to(-70,20,-40,12,-14,4); c.line_to(14,4); c.curve_to(44,12,70,20,66,150); c.close_path(); c.fill()
    c.rectangle(-13,-22,26,34); c.fill(); c.save(); c.translate(0,-52); c.scale(.8,1); c.arc(0,0,44,0,7); c.restore(); c.fill()
    poly(c,[(-37,-58),(-34,-92),(-8,-108),(20,-104),(38,-84),(36,-54),(26,-78),(-20,-80)],col)
    if face>0:
        for e in(-14,14): c.arc(e,-54,4.2,0,7); c.set_source_rgba(*TL,face); c.fill()
        c.set_source_rgba(*TL,face*.9); c.set_line_width(3.4); c.set_line_cap(C.LINE_CAP_ROUND); c.arc(0,-46,18,.18*math.pi,.82*math.pi); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
    c.restore()
def window(c,x,y,w,h,lit=1):
    c.rectangle(x-12,y-12,w+24,h+24); c.set_source_rgb(*hx('C9BFA6')); c.fill()
    g=C.LinearGradient(0,y,0,y+h); g.add_color_stop_rgb(0,*mix(DK,hx('FFD58A'),lit)); g.add_color_stop_rgb(1,*mix(DK,hx('E8913A'),lit)); c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def crack(c,a=1):
    p=[(462,770),(446,812),(474,846),(452,892),(480,930),(462,972),(486,1016),(474,1060)]
    c.set_line_join(C.LINE_JOIN_MITER)
    for w,col in((9,hx('10131F')),(3,hx('05060B'))):
        c.set_source_rgba(*col,a); c.set_line_width(w); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
        for i,dx,dy in((2,40,22),(4,34,-24),(5,-38,26)): c.move_to(*p[i]); c.line_to(p[i][0]+dx,p[i][1]+dy)
        c.stroke()
def house(c,t,face=0,gate=True):
    vgrad(c,-900,1240,[(0,hx('050816')),(.7,hx('0F1A36')),(1,hx('27355A'))],-1200,3600)
    for x,y,r,p in ST: c.arc(x,y,r,0,7); c.set_source_rgba(.85,.9,1,.35+.3*math.sin(t*2+p)); c.fill()
    for i in range(17):
        x=-420+i*118; h=300+90*math.sin(i*2.3); poly(c,[(x-95,1240),(x+95,1240),(x,1240-h)],hx('070C1A'))
    vgrad(c,1230,2600,[(0,hx('10172A')),(.3,hx('0A0E1A')),(1,hx('05070D'))],-1200,3600)
    c.rectangle(740,560,70,150); c.set_source_rgb(*hx('23263A')); c.fill()
    g=C.LinearGradient(0,740,0,1240); g.add_color_stop_rgb(0,*mix(WL,DK,.35)); g.add_color_stop_rgb(1,*hx('6A6258')); c.set_source(g); c.rectangle(230,740,620,500); c.fill()
    poly(c,[(180,752),(900,752),(540,520)],hx('171A2A')); c.set_source_rgb(*hx('2E3247')); c.set_line_width(12); c.move_to(180,752); c.line_to(540,520); c.line_to(900,752); c.stroke()
    c.arc(540,672,34,0,7); c.set_source_rgb(*hx('0A0E1B')); c.fill()
    crack(c)
    window(c,276,850,130,190,.0); c.set_source_rgb(*hx('C9BFA6')); c.set_line_width(8); c.move_to(341,850); c.line_to(341,1040); c.move_to(276,945); c.line_to(406,945); c.stroke()
    c.rectangle(498,966,124,274); c.set_source_rgb(*hx('C9BFA6')); c.fill(); c.rectangle(510,978,100,262); c.set_source_rgb(*hx('5B2A2A')); c.fill()
    for y in(996,1112): c.rectangle(526,y,68,96); c.set_source_rgb(*hx('472020')); c.fill()
    c.arc(596,1106,6,0,7); c.set_source_rgb(*AM); c.fill()
    window(c,664,830,150,220); c.save(); c.rectangle(664,830,150,220); c.clip()
    for x,s in((664,1),(814,-1)): poly(c,[(x,830),(x+s*26,830),(x+s*10,1050),(x,1050)],hx('8A3D2E'),.9)
    me(c,722,966,.80,t,face)
    c.restore(); glow(c,739,940,330,AM,.38)
    poly(c,[(505,1240),(615,1240),(1080,2700),(40,2700)],hx('3A3A40'))
    if gate:
        c.set_source_rgb(*hx('0B0D14')); c.set_line_width(12)
        for x0,x1 in((-700,400),(690,1700)):
            for x in range(x0,x1,46): c.move_to(x,1420); c.line_to(x,1262); c.stroke(); poly(c,[(x-12,1264),(x+12,1264),(x,1234)],hx('0B0D14'))
            c.rectangle(x0,1290,x1-x0,12); c.rectangle(x0,1380,x1-x0,12); c.fill()
        for x in(392,656): c.rectangle(x,1200,42,236); c.set_source_rgb(*hx('4A463F')); c.fill(); c.rectangle(x-7,1186,56,20); c.set_source_rgb(*hx('6E675A')); c.fill()
        # anta sinistra chiusa, anta destra socchiusa
        sw=.06*math.sin(t*1.3)
        c.save(); c.translate(434,0)
        for q in range(2):
            c.save()
            if q: c.translate(222,0); c.scale(-(.62+sw),1)
            c.set_source_rgb(*hx('1A1D28')); c.set_line_width(9); c.rectangle(4,1250,104,170); c.stroke()
            for x in range(26,108,21): c.move_to(x,1250-26*math.sin(x/108*math.pi/2)); c.line_to(x,1420)
            c.set_line_width(6); c.stroke(); c.restore()
        c.restore(); rr(c,404,1300,20,46,4); c.set_source_rgb(*AM); c.fill()
def lights(c,a=1): glow(c,300,1380,560,AM,.20*a,.6); glow(c,780,1380,560,AM,.20*a,.6)
def strada(c,t,d):
    road(c,t+3); dashboard(c,t,'03:16'); tag(c,T,2,F,CR)
    caption(c,t+1.2,['AVETE SCELTO','IL *NAVIGATORE*'],F,104,CR,0,450,acc=AM)
def casa(c,t,d):
    a=ss(2.35,2.85,t); b=ss(4.05,4.5,t); z0=.86+.10*cl(t/2.6)
    z=z0+(2.0-z0)*a+(.35)*b; x=540+(-10)*a+(-62)*b; y=990+(320)*a+(-400)*b
    c.save(); cam(c,z,x,y,1000+60*a); house(c,t); c.restore(); lights(c,1-.4*b)
    if t<2.4: dashboard(c,t*.3,'03:20')
    g=C.LinearGradient(0,200,0,820); g.add_color_stop_rgba(0,0,0,0,.6+.25*a*(1-b)); g.add_color_stop_rgba(.55,0,0,0,.4+.4*a*(1-b)); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,820); c.fill()
    tag(c,T,2,F,CR)
    if t<2.55: caption(c,t,['4 MINUTI DOPO:','*CASA* *MIA*'],F,100,CR,.05,440,acc=AM)
    elif t<4.2: caption(c,t,['STESSO *CANCELLO*'],F,100,CR,2.85,450,acc=AM)
    else: caption(c,t,['STESSA *CREPA*'],F,100,CR,4.5,450,acc=AM)
def finestra(c,t,d):
    k=ss(2.3,2.95,t); c.save(); cam(c,2.3+.25*t/d+1.3*k,736,936-22*k,1080); house(c,t,ss(2.7,3.0,t),False); c.restore()
    g=C.LinearGradient(0,200,0,760); g.add_color_stop_rgba(0,0,0,0,.75); g.add_color_stop_rgba(.6,0,0,0,.6); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,760); c.fill()
    tag(c,T,2,F,CR)
    if t<2.7: caption(c,t,['QUALCUNO MI *SALUTA*'],F,96,CR,.35,450,acc=AM)
    else: caption(c,t,['E SONO *IO*'],F,130,CR,2.78,470,acc=RD)
def schermo(c,t,d):
    c.save(); cam(c,.96,540,990); house(c,t+12); c.restore(); c.set_source_rgba(0,0,0,.66); c.paint()
    z=1+.05*t/d; c.save(); c.translate(W/2,1080); c.scale(z,z); c.translate(-W/2,-1080)
    glow(c,W/2,1080,900,TL,.22); rr(c,120,730,840,700,54); c.set_source_rgb(*hx('0B0D12')); c.fill()
    c.save(); rr(c,150,760,780,640,34); c.clip(); c.set_source_rgb(*hx('12343A')); c.paint()
    c.set_source_rgba(1,1,1,.10); c.set_line_width(16)
    for i in range(-3,10): c.move_to(i*130,700); c.line_to(i*130+60,1450); c.move_to(100,700+i*130); c.line_to(980,660+i*130)
    c.stroke(); c.move_to(540,1400); c.line_to(540,1120); c.set_source_rgb(*AM); c.set_line_width(26); c.stroke()
    pu=(t*1.2)%1; c.arc(540,1090,60+110*pu,0,7); c.set_source_rgba(*AM,.4*(1-pu)); c.fill()
    c.arc(540,1090,66,0,7); c.set_source_rgb(*AM); c.fill(); poly(c,[(500,1092),(540,1052),(580,1092)],NV); c.rectangle(511,1090,58,34); c.set_source_rgb(*NV); c.fill()
    g=t>3 and int(t*17)%7==0; rr(c,180,790,470,190,26); c.set_source_rgb(*hx('071A1E')); c.fill()
    text(c,'CASA' if not g else 'C4S4',215,862,'Inter Display',56,TL,1,True,'l'); text(c,'0 min',215,950,'Inter Display',84,CR,1,True,'l')
    s='Sei arrivato.' if t<3.05 else 'Entra. Ti dà il cambio.'; a_=ss(1.6,1.8,t) if t<3.05 else ss(3.05,3.25,t)
    rr(c,180,1290,720,86,24); c.set_source_rgba(*(AM if t<3.05 else RD),a_); c.fill(); text(c,s,540,1349,'Inter Display',48,NV,a_,True); c.restore(); c.restore()
    tag(c,T,2,F,CR)
    if t<3.0: caption(c,t,['«SEI *ARRIVATO*»'],F,104,CR,1.65,450,acc=AM)
    else: caption(c,t,['«ENTRA.','TI DÀ IL *CAMBIO*»'],F,104,CR,3.02,450,acc=RD)
def scelta(c,t,d):
    c.save(); cam(c,.80+.012*t,540,900,900); house(c,t+20,.0 if (t%4)<3.6 else 1); c.restore(); lights(c,.8)
    g=C.LinearGradient(0,980,0,1300); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.62); c.set_source(g); c.rectangle(0,980,W,940); c.fill()
    g=C.LinearGradient(0,200,0,760); g.add_color_stop_rgba(0,0,0,0,.5); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,760); c.fill()
    dashboard(c,t*.3,'03:20')
    k=max(.01,ss(.9,1.3,t)); c.save(); c.translate(525,1085); c.scale(.62*k,.62*k); s_=.09*math.sin(t*2.2)
    glow(c,0,150,300,AM,.35); c.set_line_width(16); c.set_source_rgb(*hx('B9BCC8')); c.arc(0,0,60,0,7); c.stroke()
    for ang,L,q,col in((.34,220,0,hx('9A7B3C')),(-.05,260,1,hx('C9CCD6')),(-.42,200,0,hx('D8A94B'))): c.save(); c.rotate(ang+s_); c.translate(0,60); key(c,L,q,col); c.restore()
    c.restore(); tag(c,T,2,F,CR)
    caption(c,t,['CHE *FACCIO?*'],F,100,CR,.2,440,acc=AM)
    choices(c,t,['ENTRO CON','LE CHIAVI'],['BUTTO LE CHIAVI','E RIPARTO'],F,AM,TL,NV,ts=(1.35,3.75))
    if t>6: text(c,'Scrivi A o B nei commenti',CX,560,F,56,(1,1,1),ss(6,6.3,t)); text(c,'Il seguito tra 3 giorni',CX,630,F,42,CR,.8*ss(6.5,6.8,t))
run('v',[(2.3,strada),(6.3,casa),(3.7,finestra),(5.25,schermo),(8.75,scelta)])
