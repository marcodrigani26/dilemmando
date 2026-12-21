import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
HW='Comic Relief'; F='Bitter'; B=True; CR=hx('FFF4DC'); INK=hx('0E2A3A'); CO=hx('FF7A59'); YE=hx('FFD166'); TE=hx('3EC7C2')
T='NON SALIRE'; R=random.Random(8)
def sky(c,t,hz=1000,stage=0):
    A=[('17406B','F08A6B','FFD9A0'),('101F42','A8506B','F7A072')][stage]
    vgrad(c,0,hz,[(0,hx(A[0])),(.72,hx(A[1])),(1,hx(A[2]))])
    glow(c,720,hz-70,560,hx('FFC978'),.5); c.arc(720,hz-70,92,0,7); c.set_source_rgb(*hx('FFE7B0')); c.fill()
    for k,(x,y,w) in enumerate(((150,760,330),(820,700,260),(420,850,420))):
        X=(x+t*7*(k+1))%1500-200
        for j in range(4): rr(c,X+j*w*.13,y+j*13-(10 if j%2 else 0),w*(.9-.2*j),20,10); c.set_source_rgba(*mix(CO,CR,.55),.5); c.fill()
def sea(c,t,hz,bot,dark=0):
    vgrad(c,hz,bot,[(0,mix(hx('E79A76'),hx('6A3A5A'),dark)),(.15,mix(hx('3E93A0'),hx('274A68'),dark)),(1,mix(hx('176477'),hx('10283F'),dark))])
    for i in range(70):
        k=((i*.6180339)%1); y=hz+4+(bot-hz)*k**1.6; w=14+150*k; x=(R2[i]*1300+math.sin(t*.8+i)*30*(1+k))-100
        near=abs(x-720)<130+60*k; c.set_source_rgba(*(hx('FFE7B0') if near else CR),(.55 if near else .16)*(.6+.4*math.sin(t*2.3+i*2))); rr(c,x,y,w,3+6*k,1.5+3*k); c.fill()
R2=[R.random() for _ in range(70)]
def sand(c,t,y0,amp=26):
    e=lambda x,o:y0+o+amp*math.sin(x*.006+.5)+34*math.sin(t*1.25)
    poly(c,[(0,H)]+[(x,e(x,0)) for x in range(0,W+20,20)]+[(W,H)],CR)
    poly(c,[(0,H)]+[(x,e(x,26)+6*math.sin(x*.03+t)) for x in range(0,W+20,20)]+[(W,H)],hx('B98A5E'))
    poly(c,[(0,H)]+[(x,y0+95+amp*math.sin(x*.006+.5)) for x in range(0,W+20,20)]+[(W,H)],hx('E3B983'))
def bottle(c,s=1):
    c.save(); c.scale(s,s); c.move_to(-170,-62); c.curve_to(-200,-62,-200,62,-170,62); c.line_to(70,62); c.curve_to(120,62,120,28,160,26); c.line_to(225,26); c.line_to(225,-26); c.line_to(160,-26); c.curve_to(120,-28,120,-62,70,-62); c.close_path()
    c.set_source_rgba(*hx('4FA58F'),.88); c.fill_preserve(); c.set_source_rgba(*hx('17564F'),1); c.set_line_width(7); c.stroke()
    c.save(); c.rotate(-.06); rr(c,-140,-26,200,54,24); c.set_source_rgb(*hx('FFF0CC')); c.fill(); c.rectangle(-52,-27,16,56); c.set_source_rgb(*CO); c.fill(); c.restore()
    rr(c,212,-30,56,60,10); c.set_source_rgb(*hx('8A5A34')); c.fill(); rr(c,-150,-48,190,13,6); c.set_source_rgba(1,1,1,.5); c.fill(); c.restore()
def beach(c,t,d):
    sky(c,t); sea(c,t,1000,1480); sand(c,t,1400)
    k=ss(-.6,2.2,t); x=mix((760,),(500,),k)[0]; y=1330+k*170+14*math.sin(t*1.25)*(1-k*.6)
    c.save(); c.translate(x,y+75); c.scale(1,.18); c.arc(0,0,270,0,7); c.set_source_rgba(0,0,0,.2*k); c.fill(); c.restore()
    c.save(); c.translate(x,y); c.rotate(-.5*(1-k)+.16+.03*math.sin(t*2)); bottle(c,1.45); c.restore()
    tag(c,T,1,F,CR,B); caption(c,t+1.2,['Il mare mi ha portato','un *messaggio.*'],F,82,CR,0,430,B,YE)
def letter(c,t,d):
    vgrad(c,0,H,[(0,hx('C8925F')),(1,hx('E3B983'))])
    for i in range(260): c.arc((i*397)%W,(i*911)%H,1.5+i%3,0,7); c.set_source_rgba(.35,.2,.1,.22); c.fill()
    z=.94+.07*ss(0,d,t); c.save(); c.translate(530,1130); c.scale(z,z); c.rotate(-.045); c.save(); c.translate(16,22); rr(c,-390,-370,780,740,10); c.set_source_rgba(.2,.1,.05,.3); c.fill(); c.restore()
    poly(c,[(-390,-370)]+[(x,-370+5*math.sin(x*.09)) for x in range(-370,390,20)]+[(390,-370),(384,360)]+[(x,368+6*math.sin(x*.07)) for x in range(370,-390,-20)]+[(-386,366)],hx('FFF1D2'))
    c.set_source_rgba(*hx('B07A45'),.25); c.set_line_width(3); c.move_to(-388,-120); c.line_to(388,-126); c.move_to(-388,125); c.line_to(388,120); c.stroke()
    def wr(s,x,y,sz,t0,sp=.035,col=hx('24407A')):
        n=int(cl((t-t0)/sp,0,len(s))); 
        if n: text(c,s[:n],x,y,HW,sz,col,1,True,'l')
    wr('Non salire',-300,-200,92,.9); wr('sulla barca.',-300,-60,92,1.35)
    a=ss(3.2,3.5,t); 
    wr('22 dicembre' if 0 else 'Scritto domani,',-300,90,54,2.3); wr('da te.',-300,170,54,2.75)
    if a>0: c.set_source_rgba(*CO,a); c.set_line_width(10); c.move_to(-300,195); c.curve_to(-240,212,-180,185,-300+230*a,200); c.stroke()
    c.arc(250,250,74,0,7); c.set_source_rgba(*hx('9B6A3C'),.16); c.set_line_width(14); c.stroke(); c.restore()
    g=C.LinearGradient(0,150,0,720); g.add_color_stop_rgba(0,*INK,.9); g.add_color_stop_rgba(.75,*INK,.65); g.add_color_stop_rgba(1,*INK,0); c.set_source(g); c.rectangle(0,0,W,720); c.fill()
    tag(c,T,1,F,CR,B); caption(c,t,['È la *mia* calligrafia.'],F,82,CR,3.0,430,B,YE); caption(c,t,['Ma io non l\'ho *scritto.*'],F,82,CR,4.6,555,B,CO)
def boat(c,s,t,lamp=True):
    c.save(); c.scale(s,s); c.rotate(.035*math.sin(t*1.7)); c.move_to(-210,-40); c.curve_to(-170,70,-110,85,0,85); c.curve_to(110,85,180,70,235,-62); c.curve_to(120,-20,-100,-15,-210,-40); c.close_path(); c.set_source_rgb(*hx('A8412F')); c.fill()
    c.move_to(-210,-40); c.curve_to(-100,-15,120,-20,235,-62); c.set_source_rgb(*CR); c.set_line_width(14); c.stroke()
    c.set_source_rgb(*hx('5B3A26')); c.set_line_width(12); c.move_to(170,-45); c.line_to(170,-175); c.line_to(210,-175); c.stroke()
    if lamp: glow(c,210,-140,210,YE,.65); rr(c,190,-170,40,58,10); c.set_source_rgb(*hx('FFF0B8')); c.fill()
    c.restore()
def arr(c,t,d):
    sky(c,t,1000,1); sea(c,t,1000,H,1); k=ss(-.3,d+.6,t); s=.28+1.25*k**1.5; x=700-190*k; y=1015+330*k
    for i in range(7): rr(c,x-150*s+20*math.sin(t*2+i),y+(80+i*26)*s,(300-26*i)*s,9*s,4*s); c.set_source_rgba(*(YE if i%2 else INK),.35); c.fill()
    c.save(); c.translate(x,y+7*math.sin(t*1.9)); boat(c,s,t); c.restore()
    tag(c,T,1,F,CR,B); caption(c,t,['Poi è arrivata','una *barca.*'],F,86,CR,0,430,B,YE); caption(c,t,['*Vuota.*'],F,100,CR,2.0,665,B,CO)
def ch(c,t,d):
    sky(c,t,1000,1); sea(c,t,1000,1500,1)
    # cliff, lighthouse, turning beam
    lx,ly=860,560; an=t*1.1; w=math.cos(an)
    c.save(); c.set_operator(C.OPERATOR_ADD); L=700*w; g=C.LinearGradient(lx,0,lx+L,0) if abs(L)>5 else C.SolidPattern(0,0,0,0)
    if abs(L)>5: g.add_color_stop_rgba(0,*YE,.55); g.add_color_stop_rgba(1,*YE,0)
    c.set_source(g); c.move_to(lx,ly+118-8); c.line_to(lx+L,ly+40); c.line_to(lx+L,ly+210); c.line_to(lx,ly+126); c.fill(); c.restore()
    poly(c,[(560,1500),(610,1290),(690,1180),(740,1030),(800,960),(930,950),(1010,985),(1090,970),(1090,1500)],hx('1B2A3C'))
    poly(c,[(690,1180),(740,1030),(800,960),(850,955),(790,1080),(760,1200)],hx('33475A'))
    poly(c,[(820,730),(900,730),(922,960),(798,960)],CR); poly(c,[(814,790),(906,790),(911,845),(809,845)],CO); poly(c,[(804,900),(917,900),(920,945),(800,945)],CO)
    c.rectangle(808,712,104,18); c.set_source_rgb(*INK); c.fill(); c.rectangle(830,650,60,62); c.set_source_rgb(*hx('FFF0B8')); c.fill(); poly(c,[(818,650),(902,650),(860,608)],CO); glow(c,860,682,230,YE,.6)
    sand(c,t,1420,18)
    c.move_to(1000,1920); c.curve_to(850,1700,700,1560,800,1400); c.curve_to(850,1300,720,1200,830,1000); c.set_source_rgba(*hx('F3D3A0'),.75); c.set_line_width(26); c.set_dash([34,26]); c.stroke(); c.set_dash([])
    c.save(); c.translate(270,1080+7*math.sin(t*1.9)); boat(c,.95,t); c.restore()
    g=C.LinearGradient(0,1120,0,1420); g.add_color_stop_rgba(0,*INK,0); g.add_color_stop_rgba(1,*INK,.72); c.set_source(g); c.rectangle(0,1120,W,800); c.fill()
    tag(c,T,1,F,CR,B); caption(c,t,['Che *faccio?*'],F,88,CR,0,430,B,YE)
    choices(c,t,['SALGO'],['CORRO','AL FARO'],F,CO,TE,INK,B,1270,ts=(1.2,2.6))
    if t>3.7: text(c,'Scrivi A o B nei commenti',CX,530,F,52,(1,1,1),ss(3.7,4,t),B); text(c,'Il seguito tra 3 giorni',CX,592,F,38,CR,.85*ss(4.2,4.5,t),B)
run('s3',[(2.65,beach),(6.75,letter),(3.0,arr),(7.2,ch)])
