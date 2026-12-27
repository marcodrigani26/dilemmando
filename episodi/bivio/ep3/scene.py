import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
# strada, casa, sagoma, chiavi e colori vengono da ep1 ed ep2
_p2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ep2/scene.py'); _s2=open(_p2,encoding='utf8').read().split('\n')
exec('\n'.join(_s2[:max(i for i,l in enumerate(_s2) if l.startswith('run('))]))
CT=hx('8A3D2E'); FR=hx('C9BFA6')
def shade(c,a=.6,h=780):
    g=C.LinearGradient(0,180,0,h); g.add_color_stop_rgba(0,0,0,0,a); g.add_color_stop_rgba(.6,0,0,0,a*.8); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.rectangle(0,0,W,h); c.fill()
def car(c,x,y,k,on=1):
    """auto vista da dietro; x,y = centro a terra"""
    c.save(); c.translate(x,y); c.scale(k,k)
    c.save(); c.scale(1,.12); c.arc(0,0,270,0,7); c.restore(); c.set_source_rgba(0,0,0,.55); c.fill()
    for s in(-1,1): rr(c,s*165-34,-70,68,76,14); c.set_source_rgb(*hx('07080C')); c.fill()
    poly(c,[(-165,-190),(-120,-312),(120,-312),(165,-190)],hx('33405E')); poly(c,[(-138,-196),(-104,-294),(104,-294),(138,-196)],hx('0D1424'))
    rr(c,-222,-204,444,160,40); c.set_source_rgb(*hx('42517A')); c.fill(); rr(c,-222,-84,444,44,18); c.set_source_rgb(*hx('222A42')); c.fill()
    rr(c,-60,-140,120,34,5); c.set_source_rgb(*hx('D9D6C8')); c.fill()
    for s in(-1,1): rr(c,s*172-34,-170,68,42,12); c.set_source_rgb(*mix(hx('4A1518'),RD,on)); c.fill()
    c.restore()
    if on>0:
        for s in(-1,1): glow(c,x+s*172*k,y-150*k,230*k+30,RD,.65*on)
def yard(c,t,u=None,far=0):
    """vista dalla finestra: u = secondi della scena in cui lui se ne va; far = fari che si avvicinano"""
    vgrad(c,-300,1000,[(0,hx('050816')),(.65,hx('0F1A36')),(1,hx('2B3B66'))],-600,2280)
    for x,y,r,p in ST: c.arc(x,y,r*1.2,0,7); c.set_source_rgba(.85,.9,1,.35+.3*math.sin(t*2+p)); c.fill()
    for i in range(21):
        x=-500+i*105; h=230+90*math.sin(i*2.3)-150*math.exp(-((x-540)/170)**2); poly(c,[(x-85,1004),(x+85,1004),(x,1004-h)],hx('070C1A'))
    vgrad(c,1000,2300,[(0,hx('141D33')),(.4,hx('0C111F')),(1,hx('05070D'))],-600,2280)
    poly(c,[(528,1000),(552,1000),(1010,1900),(70,1900)],hx('3A3D4A'))
    for z in(1.0,1.5,2.4,4.2): y=1000+640/z; poly(c,[(540-9/z,y),(540+9/z,y),(540+7/z,y-60/z),(540-7/z,y-60/z)],CR,.45)
    if far>0:
        for s in(-1,1): glow(c,540+s*(7+9*far),1000-4+22*far,60+110*far,CR,.9); c.arc(540+s*(7+9*far),1000-4+22*far,3+4*far,0,7); c.set_source_rgb(1,1,.92); c.fill()
    if u is not None:
        go=cl((u-2.05)/1.75)**1.7; q=1/(1+7*go); y=1000+500*q; k=1.12*q; dn=ss(1.15,1.75,u)
        if go<=0 and dn<1: glow(c,440,y-440+230*dn,300,hx('6F8CD8'),.6*(1-dn)); me(c,440,y-395+230*dn,1.15,t,1)
        car(c,540,y,k,ss(1.75,1.95,u))
    c.set_source_rgb(*hx('0B0D14'))
    for x0,x1 in((-600,190),(890,1680)):
        for x in range(x0,x1,58): c.rectangle(x,1190,14,220); c.fill(); poly(c,[(x-7,1192),(x+21,1192),(x+7,1160)],hx('0B0D14'))
        c.rectangle(x0,1226,x1-x0,14); c.rectangle(x0,1350,x1-x0,14); c.fill()
    for x in(180,846): c.rectangle(x,1110,54,320); c.set_source_rgb(*hx('4A463F')); c.fill(); c.rectangle(x-8,1092,70,26); c.set_source_rgb(*hx('6E675A')); c.fill()
def curtain(c,x,y,w,h,s):
    """tenda; s=1 a sinistra, -1 a destra"""
    p=[(x,y),(x+s*w,y),(x+s*w*.86,y+h*.45),(x+s*w*.5,y+h)]; poly(c,p+[(x,y+h)],CT)
    for i in range(1,5): c.move_to(x+s*w*i/5,y); c.line_to(x+s*w*i/5*.6,y+h); c.set_source_rgba(0,0,0,.28); c.set_line_width(w*.035); c.stroke()
WX,WY,WW,WH=590,640,360,430
def room(c,t,op=0.,lamp=1.,far=0,nv=0):
    """stanza: porta a sinistra (op = apertura), finestra a destra"""
    vgrad(c,-300,1300,[(0,hx('1A1512')),(.45,hx('5A4330')),(1,hx('6E5238'))],-900,2900)
    for i in range(-15,34): c.rectangle(i*60,-300,26,1600); c.set_source_rgba(0,0,0,.09); c.fill()
    vgrad(c,1300,2500,[(0,hx('3B2A1E')),(1,hx('0F0A08'))],-900,2900)
    for i in range(-14,15): c.move_to(540+i*110,1300); c.line_to(540+i*330,2500)
    c.set_source_rgba(0,0,0,.35); c.set_line_width(5); c.stroke(); c.rectangle(-900,1270,2900,32); c.set_source_rgb(*hx('2A1D15')); c.fill()
    # porta
    c.rectangle(92,690,316,610); c.set_source_rgb(*FR); c.fill(); c.save(); c.rectangle(114,712,272,588); c.clip()
    c.save(); c.translate(-150,60); yard(c,t); c.restore()
    w=272*(1-.80*op); sk=70*op; poly(c,[(114,712),(114+w,712+sk*.6),(114+w,1300+sk*.2),(114,1300)],mix(hx('6B3030'),hx('3A1A1A'),op))
    for a_,b_ in((.07,.44),(.52,.93)): poly(c,[(114+w*.16,712+588*a_+sk*.2),(114+w*.84,712+588*a_+sk*.4),(114+w*.84,712+588*b_),(114+w*.16,712+588*b_)],hx('472020'))
    c.arc(114+w*.90,1020,9,0,7); c.set_source_rgb(*AM); c.fill(); c.restore()
    # quadro vuoto
    c.rectangle(448,760,100,130); c.set_source_rgb(*hx('8A6A3A')); c.fill(); c.rectangle(460,772,76,106); c.set_source_rgb(*hx('D8CBB0')); c.fill()
    # finestra
    c.rectangle(WX-20,WY-20,WW+40,WH+40); c.set_source_rgb(*FR); c.fill(); c.save(); c.rectangle(WX,WY,WW,WH); c.clip()
    c.translate(WX+WW/2,WY+WH*.62); c.scale(.47,.47); c.translate(-540,-1060); yard(c,t,None,far); c.restore()
    c.set_source_rgb(*FR); c.rectangle(WX+WW/2-6,WY,12,WH); c.rectangle(WX,WY+WH*.36,WW,11); c.fill()
    curtain(c,WX-34,WY-34,96,WH+90,1); curtain(c,WX+WW+34,WY-34,96,WH+90,-1); c.rectangle(WX-60,WY-48,WW+120,16); c.set_source_rgb(*hx('2A1D15')); c.fill()
    # lampada
    sw=.02*math.sin(t*1.6); c.save(); c.translate(500,-300); c.rotate(sw); c.rectangle(-3,0,6,850); c.set_source_rgb(*hx('0F0A08')); c.fill(); poly(c,[(-34,840),(34,840),(92,915),(-92,915)],hx('A8542F')); c.save(); c.translate(0,918); c.scale(1,.3); c.arc(0,0,60,0,7); c.restore(); c.set_source_rgb(*mix(hx('3A2A1A'),hx('FFC870'),lamp)); c.fill(); c.restore()
    glow(c,500,640,820,AM,.42*lamp); 
def chiavi(c,t,d):
    """primo piano della porta di casa, la chiave gira"""
    z=2.55+.28*t/d; c.save(); cam(c,z,566,1090,1120); house(c,t+8,0,False); c.restore()
    c.save(); c.translate(540+(596-566)*z,1120+(1106-1090)*z); q=ss(.45,1.0,t); c.scale(.62,.62); c.rotate(-math.pi/2+.0)
    glow(c,0,0,420,AM,.35); c.restore()
    c.save(); c.translate(540+30*z+205*(1-ss(0,.4,t)),1120+16*z+34); c.scale(1,1-.55*math.sin(math.pi*q)); c.rotate(math.pi/2); c.translate(0,-320); c.scale(.92,.92); key(c,210,1,hx('E3C173')); c.restore()
    shade(c,.72); tag(c,T,3,F,CR); caption(c,t+1.2,['AVETE SCELTO','LE *CHIAVI*'],F,110,CR,0,455,acc=AM)
def dentro(c,t,d):
    op=1-ss(1.55,2.02,t)**2; k=ss(2.55,3.7,t); hit=max(0,1-(t-2.02)/.35) if t>2.02 else 0
    z=1.36-.36*k+.03*t/d; x=300+240*k+7*hit*math.sin(t*90); y=1000-10*k
    fl=1-.6*hit*(int(t*30)%2); c.save(); cam(c,z,x,y,1060); room(c,t,op,fl); c.restore()
    shade(c,.72,820); tag(c,T,3,F,CR)
    if t<2.6: caption(c,t,['LA PORTA SI CHIUDE','*DA* *SOLA*'],F,100,CR,.75,445,acc=RD)
    else: caption(c,t,['DENTRO NON C\'È','*NESSUNO*'],F,104,CR,2.72,450,acc=AM)
def fuori(c,t,d):
    c.save(); z=1+.05*t/d; cam(c,z,540,1100,1100); yard(c,t,t); c.restore()
    c.set_source_rgb(*mix(FR,(0,0,0),.45))
    c.rectangle(0,1560,W,360); c.fill(); c.rectangle(0,1560,W,16); c.set_source_rgb(*FR); c.fill()
    c.save(); curtain(c,-30,-20,215,1640,1); curtain(c,W+30,-20,215,1640,-1); c.restore()
    glow(c,540,1900,900,AM,.16); shade(c,.7); tag(c,T,3,F,CR)
    if t<2.0: caption(c,t,['MA FUORI C\'È *LUI*'],F,112,CR,.12,460,acc=RD)
    else: caption(c,t,['SE NE VA CON LA','*MIA* *MACCHINA*'],F,104,CR,2.0,450,acc=AM)
def navi(c,t,d):
    on=ss(1.0,1.25,t)*(1 if t>1.5 or int(t*24)%3 else .35)
    c.save(); cam(c,1.25,540,900,760); room(c,t+9); c.restore(); c.set_source_rgba(0,0,0,.66); c.paint()
    vgrad(c,1330,H,[(0,hx('4A3220')),(1,hx('120B07'))]); c.rectangle(0,1330,W,10); c.set_source_rgb(*hx('7A5636')); c.fill()
    z=1+.05*t/d; c.save(); c.translate(W/2,1080); c.scale(z,z); c.translate(-W/2,-1080)
    glow(c,W/2,1080,900,TL,.26*on); poly(c,[(400,1400),(680,1400),(760,1500),(320,1500)],hx('07080C')); rr(c,120,730,840,700,54); c.set_source_rgb(*hx('0B0D12')); c.fill()
    c.save(); rr(c,150,760,780,640,34); c.clip(); c.set_source_rgb(*mix(hx('05070A'),hx('12343A'),on)); c.paint()
    c.push_group(); c.set_source_rgba(1,1,1,.10); c.set_line_width(16)
    for i in range(-3,10): c.move_to(i*130,700); c.line_to(i*130+60,1450); c.move_to(100,700+i*130); c.line_to(980,660+i*130)
    c.stroke(); c.move_to(250,1250); c.line_to(480,1210); c.line_to(560,1080); c.line_to(790,1040); c.set_source_rgb(*AM); c.set_line_width(24); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    pu=(t*1.2)%1; c.arc(790,1040,50+90*pu,0,7); c.set_source_rgba(*AM,.4*(1-pu)); c.fill()
    c.arc(790,1040,56,0,7); c.set_source_rgb(*AM); c.fill(); poly(c,[(756,1042),(790,1008),(824,1042)],NV); c.rectangle(766,1040,48,28); c.set_source_rgb(*NV); c.fill()
    u=cl((t-1.2)/6); X,Y=250+190*u,1250-34*u; c.arc(X,Y,34+30*pu,0,7); c.set_source_rgba(*RD,.45*(1-pu)); c.fill(); c.arc(X,Y,28,0,7); c.set_source_rgb(*RD); c.fill(); c.arc(X,Y,12,0,7); c.set_source_rgb(*CR); c.fill()
    rr(c,180,790,470,190,26); c.set_source_rgb(*hx('071A1E')); c.fill(); text(c,'IL PROSSIMO',215,862,'Inter Display',54,TL,1,True,'l'); text(c,'3 min',215,950,'Inter Display',84,CR,1,True,'l')
    a_=ss(5.95,6.15,t); rr(c,180,1296,720,86,24); c.set_source_rgba(*RD,a_); c.fill(); text(c,'Fatti vedere.',540,1355,'Inter Display',48,NV,a_,True)
    c.pop_group_to_source(); c.paint_with_alpha(on); c.restore(); c.restore()
    shade(c,.6,700); tag(c,T,3,F,CR)
    if t<2.75: caption(c,t,['SUL TAVOLO SI ACCENDE','UN *NAVIGATORE*'],F,92,CR,.15,440,acc=AM)
    elif t<5.85: caption(c,t,['«IL *PROSSIMO*','TRA 3 *MINUTI*»'],F,108,CR,3.05,450,acc=AM)
    else: caption(c,t,['«FATTI *VEDERE*»'],F,122,CR,5.92,465,acc=RD)
def scelta(c,t,d):
    fl=.35 if 3.8<t<4.7 and int(t*14)%4==0 else 1
    c.save(); cam(c,1.02+.012*t,560,940,930); room(c,t+18,0,fl,.15+.85*cl(t/d)); c.restore()
    if fl<1: c.set_source_rgba(0,0,0,.45); c.paint()
    g=C.LinearGradient(0,1020,0,1330); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,.70); c.set_source(g); c.rectangle(0,1020,W,900); c.fill()
    shade(c,.72,800); tag(c,T,3,F,CR); caption(c,t,['CHE *FACCIO?*'],F,100,CR,.18,440,acc=AM)
    # navigatore sul tavolo
    vgrad(c,1560,H,[(0,hx('4A3220')),(1,hx('120B07'))]); glow(c,540,1610,420,TL,.3,.6); rr(c,390,1510,300,190,24); c.set_source_rgb(*hx('0B0D12')); c.fill(); rr(c,404,1524,272,162,16); c.set_source_rgb(*hx('12343A')); c.fill(); text(c,'2 min',540,1632,'Inter Display',78,CR,1,True)
    choices(c,t,['VADO ALLA','FINESTRA E SALUTO'],['SPENGO TUTTE','LE LUCI'],F,AM,TL,NV,ts=(1.2,3.8))
    if t>5.6: text(c,'Scrivi A o B nei commenti',CX,560,F,56,(1,1,1),ss(5.6,5.9,t)); text(c,'Il seguito tra 3 giorni',CX,630,F,42,CR,.8*ss(6.0,6.3,t))
run('v',[(1.95,chiavi),(4.55,dentro),(3.8,fuori),(6.95,navi),(8.75,scelta)])
