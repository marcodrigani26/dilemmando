TITOLO=['Il nono','piano']; FONT='Archivo Black'; CORPO=[165,205]; Y=[560,765]; COL=hx('F2EBD5'); ACC=hx('FF4B33'); GRASSETTO=False
def sfondo(c,S): c.translate(0,60); S.corr(c,1.0,.4); glow(c,540,1200,420,hx('FF4B33'),.4); rr(c,400,1030,280,340,30); c.set_source_rgb(*hx('0D0A08')); c.fill(); S.seg(c,'9',473,1090,220,hx('FF4B33'))
