import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore'))
from eng import *
F='Archivo Black'; CR=hx('F4EFE6'); INK=hx('17131F'); PK=hx('FF5C8A'); CY=hx('58D6FF'); T='CHIUSO DENTRO'
def room(c,t,light=1):
    vgrad(c,0,1500,[(0,hx('241B36')),(1,hx('4A3768'))]); vgrad(c,1500,H,[(0,hx('2B2140')),(1,hx('120D1C'))])
    c.set_source_rgba(0,0,0,.16); c.set_line_width(4)
    for r in range(13):
        for k in range(7): c.rectangle(k*180-(90 if r%2 else 0),r*116,180,116)
    c.stroke(); sw=30*math.sin(t*1.6); c.move_to(540,0); c.line_to(540+sw,150); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); glow(c,540+sw,180,760,hx('FFD9A0'),.34*light); c.arc(540+sw,180,34,0,7); c.set_source_rgb(*hx('FFE9BE')); c.fill()
def door(c,t,d):
    room(c,t); o=1-ss(0,.5,t); c.rectangle(300,760,480,740); c.set_source_rgb(*INK); c.fill()
    poly(c,[(320,780),(760-150*o,780+40*o),(760-150*o,1500+50*o),(320,1500)],hx('7A3E5C')); c.arc(715-150*o,1150,20,0,7); c.set_source_rgb(*hx('FFD166')); c.fill()
    tag(c,T,1,F,CR); caption(c,t+1.2,['La porta si è','*chiusa.*'],F,88,CR,0,430,acc=PK)
def wall(c,t,d):
    room(c,t); tag(c,T,1,F,CR); caption(c,t,['Sul muro è scritto:'],F,72,CR,.2,430)
    for k,(s,t0) in enumerate((('più mi togli,',2.2),('più divento',3.5),('grande',4.1))):
        n=int(cl((t-t0)/.05,0,len(s))); text(c,s[:n],160,860+k*170,'Comic Relief',118,PK,.95,True,'l')
def panel(c,t,ts=9,big=1):
    rr(c,130,780,820,640,40); c.set_source_rgb(*hx('1C1628')); c.fill_preserve(); c.set_source_rgba(1,1,1,.15); c.set_line_width(5); c.stroke()
    rr(c,390,820,300,150,20); c.set_source_rgb(*hx('0C0912')); c.fill(); text(c,f'00:{ts:02d}',540,925,F,86,PK if int(t*2)%2==0 else hx('B23A60'))
    for x,col in((330,CY),(750,PK)): c.arc(x,1190,140,0,7); c.set_source_rgb(*mix(col,(0,0,0),.55)); c.fill(); c.arc(x,1180,130,0,7); c.set_source_rgb(*col); c.fill()
    c.save(); c.translate(330,1180); c.scale(1,.5); c.arc(0,0,78,0,7); c.set_source_rgb(*INK); c.fill(); c.restore(); poly(c,[(660,1235),(735,1105),(775,1165),(800,1130),(845,1235)],INK)
def but(c,t,d):
    room(c,t); panel(c,t,10-int(t/ d*3)); tag(c,T,1,F,CR); caption(c,t,['Due pulsanti','e un *timer.*'],F,84,CR,.7,430,acc=PK); caption(c,t,['*10* secondi.'],F,84,CR,3.6,660,acc=CY)
def ch(c,t,d):
    room(c,t); c.save(); c.translate(0,-60); panel(c,t,max(0,7-int(t*.65))); c.restore(); tag(c,T,1,F,CR); caption(c,t,['Che *faccio?*'],F,92,CR,.2,430,acc=PK)
    choices(c,t,['IL BUCO'],['LA MONTAGNA'],F,CY,PK,INK,y=1330,ts=(1.8,4.9))
    if t>7.8: text(c,'Scrivi A o B nei commenti',CX,550,F,46,(1,1,1),ss(7.8,8.1,t)); text(c,'Il seguito tra 3 giorni',CX,615,F,36,CR,.85*ss(8.3,8.6,t))
run('v',[(2.6,door),(5.6,wall),(5.55,but),(10.45,ch)])
