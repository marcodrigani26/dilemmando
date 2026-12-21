TITOLO=['IL','NAVIGATORE']; FONT='Anton'; CORPO=[130,205]; Y=[530,755]; COL=hx('FFF1D6'); ACC=hx('FFB648'); GRASSETTO=False
def sfondo(c,S):
    S.road(c,3.2); glow(c,540,1200,420,hx('4FD1C5'),.35)
    rr(c,350,1010,380,380,50); c.set_source_rgb(*hx('0B0D12')); c.fill(); rr(c,372,1032,336,336,36); c.set_source_rgb(*hx('12343A')); c.fill()
    c.move_to(540,1366); c.line_to(540,1240); c.curve_to(540,1170,630,1190,630,1120); c.line_to(630,1034); c.set_source_rgb(*hx('FFB648')); c.set_line_width(20); c.stroke(); poly(c,[(540,1200),(588,1306),(540,1280),(492,1306)],hx('FFF1D6'))
