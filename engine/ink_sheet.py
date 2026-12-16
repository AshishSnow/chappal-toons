from ink import *
import ink
w, h = 1800, 2300
s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.set_source_rgb(*C['paper']); c.paint()
def t(x, y, st, z, col='ink'): c.select_font_face('Lilita One'); c.set_font_size(z); c.move_to(x, y); c.set_source_rgb(*C[col]); c.show_text(st)
t(60, 110, 'CHAPPAL TOONS', 84); t(690, 110, 'INK STYLE', 84, 'orange')
P = [(SON, dict(eyes='open', mth='smirk', brow=.2)), (MOM, dict(eyes='squint', mth='flat', brow=.6)), (DAD, dict(eyes='open', mth='smirk', brow=-.2)), (LIB, dict(eyes='angry', mth='frown', brow=1))]
for i, (ch, hd) in enumerate(P):
    x = 205 + i * 445
    for k, dx in ((0, -62), (1, 148)):
        f = lambda q, dx=dx, k=k: body(q, ch, x + dx * 1.1, 1050, (.86 if ch is not DAD else .8) if k == 0 else (.74 if ch is not DAD else .7), side=bool(k), hd=hd, w=11)
        cast(c, f, x + dx * 1.1, 1050, .35, .16, .3); f(c)
    n = {'SHHH': 'LIBRARIAN'}.get(ch['n'], ch['n']); t(x - 100, 1215, n, 46)
for i, (bg, n) in enumerate(((library, 'LIBRARY'), (living, 'LIVING ROOM'), (street, 'SNOWY STREET'))):
    x = 60 + i * 570; c.save(); c.translate(x, 1290); c.rectangle(0, 0, 540, 660); c.clip(); c.scale(.5, .5); c.translate(0, -290); bg(c); c.restore()
    c.rectangle(x, 1290, 540, 660); c.set_source_rgb(*C['ink']); c.set_line_width(12); c.stroke(); t(x, 2005, n, 42)
for i, (k, v) in enumerate(PAL.items()):
    x = 60 + i * 212; ink.shape(c, [(x, 2050), (x + 190, 2044), (x + 188, 2180), (x + 2, 2184)], k, 9, i); t(x + 4, 2236, '#' + v, 34)
    if k in ('yellow', 'orange'): t(x + 4, 2274, 'ACCENT', 28, 'orange')
grain(s); s.write_to_png('out/ink_sheet.png')
