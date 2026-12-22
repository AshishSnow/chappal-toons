"""INK 3: "I FORGOT MOM!!" (forgot_mom). Christmas Eve, 11:52 PM: Dad sprints to the all-night mini-mart for Mom's present.
Scraper? NO. Fuzzy dice? NO. A hot dog with a bow? ...Then he and somebody else grab the LAST bouquet. It's Mom. She forgot him too.
One take. Snowy street (x -800..360) | store front + automatic door (360..520) | mini-mart (520..2420). Floor y = 0, wall seam y = -80.
Rig + light: ink3.py. Comic words: bubble / sfx_word / tag from ink_stayup."""
import sys, subprocess, os
from ink3 import *
from ink_hide3 import present, frame_
from ink_stayup import bubble, sfx_word, tag
# SLOWF: Ashish 22 Dec 'scenes are fast, make them slow' -> the whole take plays 1.3x slower (32 s)
FPS = 30; T = 24.8; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1760; X0, X1 = -820, 2480; SC = 1.25
DOORX, DOORW, DOORH = 440, 130, 600; IN0 = 520; ROOF = -1150; WALLR = 2420
PEG = (600, 1080); FRIDGE = (1110, 1370); ROLL = 1475; PYR = 1720; CNT = 1890; BUCK = 1995; RACK = 2265; CLK = (1700, -960, 62)
REACH, REL, LAND, CATCH, SEE, GIVE, CHOMP = 11.45, 12.85, 13.25, 14.0, 14.95, 20.85, 23.45
LINES = [('DAD', -.3, [.2, .2, .22, .5], [1, 1, 1, 1.2]), ('DAD', 3.65, [.22, .4], [.9, 1]), ('KID', 4.55, [.4], [.7]), ('DAD', 6.1, [.16, .18, .4], [.9, .9, 1]),
         ('KID', 7.05, [.5], [1.1]), ('DAD', 9.45, [.16, .14, .42], [.8, .7, 1]), ('KID', 10.05, [.18, .36], [.4, .6]), ('DAD', 11.7, [.4], [1]), ('MOM', 12.2, [.5], [1.1]),
         ('DAD', 15.05, [.24, .4], [.4, .6]), ('MOM', 16.0, [.14, .22, .2, .4], [.4, .5, .6, .7]), ('KID', 20.75, [.2, .22, .16, .36], [.6, .7, .6, .8]), ('MOM', 22.3, [.5], [.4])]
BUBBLES = [('DAD', -.35, 1.45, 'I FORGOT MOM!!', 1), ('DAD', 3.6, 4.45, 'PERFECT!', 0), ('KID', 4.5, 5.3, 'NO.', 0), ('DAD', 6.05, 6.95, 'ROMANTIC!', 0), ('KID', 7.0, 7.75, 'NO!!', 1),
           ('DAD', 9.4, 10.0, 'With a BOW!', 0), ('KID', 10.0, 10.75, '...LOOK.', 0), ('DAD', 11.65, 12.3, 'MINE!', 1), ('MOM', 12.4, 13.0, 'MINE!!', 1),
           ('DAD', 15.0, 15.85, '...HONEY?!', 0), ('MOM', 15.95, 17.2, 'I forgot YOU too.', 0), ('KID', 20.7, 22.0, 'From EACH OTHER.', 0), ('MOM', 22.25, 23.0, 'aww.', 0)]
SFXW = [(2.2, 2.95, 'DING-DONG!', 'door', -.1, 80), (REL + .2, REL + .95, 'CRASH!!', 'pyr', .12, 110), (CHOMP, CHOMP + .7, 'CHOMP!', 'DAD', -.1, 92)]
TAGS = [(-.3, 1.9, '11:52 PM'), (10.55, 11.5, '11:58 PM'), (CHOMP - .1, T, 'MIDNIGHT')]
SLOW = .5                                        # Ashish 22 Dec: 'fonts are fast, make it slow' -> words pop in/out at half speed and stay longer
BUBBLES2 = [(w, a, max(b, min(a + 1.5, ([q[1] for q in BUBBLES if q[1] > a + .3] + [T])[0] + .15)), s_, sh) for w, a, b, s_, sh in BUBBLES]
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
BUBBLES2 = [(w, a, {'MINE!': 12.4, 'With a BOW!': 10.4}.get(s_, b), s_, sh) for w, a, b, s_, sh in BUBBLES2]
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def box(c, x, y, w, h, cl, ink=7): inked(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cl, ink, hard=True)
def rect(c, x, y, w, h, cl, a=1): c.new_path(); c.rectangle(x, y, w, h); fill(c, cl, a)
def ln(c, pts, w, cl='ink', a=1): c.new_path(); [c.line_to(*p) for p in pts]; stroke(c, w, cl, a)
def vgrad(c, x, y, w, h, a, b): g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *col(a)); g.add_color_stop_rgb(1, *col(b)); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def shade_r(c, x, y, w, h, a=.25): g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgba(0, *C['ink'], 0); g.add_color_stop_rgba(1, *C['ink'], a); c.new_path(); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def word(c, s, x, y, size, cl='ink', font='Anton', rot=0, outline=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face(font); c.set_font_size(size); e = c.text_extents(s); c.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing)
    if outline: c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, outline, 'ink', keep=True); fill(c, cl)
    else: c.set_source_rgb(*col(cl)); c.show_text(s)
    c.restore()

# ============================================================ props
def scraper(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); inked(c, [(-12, 0), (12, 0), (10, 90), (-10, 90)], 'yellow', 6, hard=True); [ln(c, [(-9, 30 + 14 * k), (9, 30 + 14 * k)], 3, 'ink', .5) for k in range(3)]
    inked(c, [(-40, -4), (40, -4), (34, -36), (-34, -36)], 'navy', 6, hard=True); ln(c, [(-36, -30), (36, -30)], 3, 'paper', .6); ell(c, 0, 80, 4, 4); fill(c, 'ink'); c.restore()
def dice(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); ln(c, [(-22, -40), (0, -62), (22, -40)], 4)
    for d, r in ((-24, -.2), (24, .25)):
        c.save(); c.translate(d, -6); c.rotate(r); inked(c, [(-24, -24), (24, -24), (24, 24), (-24, 24)], 'yellow', 6, k=.15)
        for u, v in ((-10, -10), (10, 10), (0, 0), (10, -10), (-10, 10)): ell(c, u, v, 4, 4); fill(c, 'ink')
        c.restore()
    c.restore()
def bow(c, x, y, s=1, cl='orange'):
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-1, 1): inked(c, [(0, 0), (d * 22, -20), (d * 34, -6), (d * 26, 10), (d * 8, 6)], cl, 5, k=.4); inked(c, [(d * 4, 4), (d * 16, 26), (d * 8, 28)], cl, 4, hard=True)
    ell(c, 0, 2, 9, 8); fill(c, 'ink'); ell(c, 0, 2, 6, 5); fill(c, mix(cl, 'brick', .3)); c.restore()
def hotdog(c, x, y, a=0, s=1, bw=0, bite=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); L = 52 * (1 - .45 * bite)
    inked(c, [(-L - 12, 2), (L + 14, 2), (L + 18, -10), (-L - 16, -10)] if not bite else [(-L - 12, 2), (L, 2), (L + 6, -12), (L - 4, -6), (L + 4, -18), (-L - 16, -10)], mix('brick', 'ink', .1), 6, k=.5)
    inked(c, [(-L, 0), (L, 0), (L - 4, 18), (-L + 4, 18)], mix('skin', 'yellow', .3), 6, k=.6); inked(c, [(-L - 4, -8), (L - 2, -8), (L - 6, 4), (-L + 2, 4)], mix('skin', 'yellow', .45), 5, k=.6)
    c.new_path(); [c.line_to(-L + 14 + k * (2 * L - 28) / 8, -12 + 5 * (k % 2)) for k in range(9)]; stroke(c, 5, 'yellow')
    if bw: bow(c, (L * .2), -16, .9 * bw)
    c.restore()
def flowers(c, x, y, a=0, s=1, lose=0):
    """cone of paper with five blooms; lose 0..1 drops the top bloom"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    for k, (u, v) in enumerate(((-30, -78), (28, -82), (-12, -104), (14, -66), (2, -128))):
        if k == 4 and lose > .5: continue
        ln(c, [(0, 0), (u * .6, v * .7)], 5, 'teal');
    for u, v, r_ in ((-44, -70, .5), (40, -64, -.6)): inked(c, [(0, -40), (u, v - 10), (u * .6, v + 14)], 'teal', 5, k=.5)
    for k, (u, v, cl) in enumerate(((-30, -78, 'orange'), (28, -82, 'yellow'), (-12, -104, 'brick'), (14, -66, 'orange'), (2, -128, 'yellow'))):
        if k == 4 and lose > .5: continue
        for j in range(6): q = j * math.pi / 3; ell(c, u + 13 * math.cos(q), v + 13 * math.sin(q), 11, 11); fill(c, 'ink')
        for j in range(6): q = j * math.pi / 3; ell(c, u + 13 * math.cos(q), v + 13 * math.sin(q), 8, 8); fill(c, cl)
        ell(c, u, v, 7, 7); fill(c, 'ink'); ell(c, u, v, 4.5, 4.5); fill(c, 'yellow' if cl != 'yellow' else 'orange')
    inked(c, [(-40, -48), (40, -48), (8, 40), (-8, 40)], 'paper', 6, hard=True); ln(c, [(-20, -46), (2, 30)], 3, 'ink', .25); bow(c, 0, -2, .55, 'brick'); c.restore()
def can(c, x, y, a=0):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-27, -34), (27, -34), (27, 34), (-27, 34)], 'teal', 5, hard=True); rect(c, -24, -14, 48, 26, 'yellow'); ell(c, 0, -1, 9, 9); fill(c, 'orange')
    ln(c, [(-27, -26), (27, -26)], 3, 'ink', .6); ln(c, [(-27, 26), (27, 26)], 3, 'ink', .6); rect(c, 12, -32, 8, 64, 'paper', .35); c.restore()
def card(c, x, y, a, k):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-22, -30), (22, -30), (22, 30), (-22, 30)], ('paper', 'yellow', 'orange', 'teal')[k % 4], 4, hard=True)
    if k % 2: star5_(c, 0, -2, 12, 'brick')
    else: ell(c, -6, -4, 8, 8); fill(c, 'brick'); ell(c, 6, -4, 8, 8); fill(c, 'brick'); poly(c, [(-13, 0), (13, 0), (0, 14)]); fill(c, 'brick')
    c.restore()
def star5_(c, x, y, r, cl, a=1): P = [(x + (r if k % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + k * math.pi / 5), y + (r if k % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]; poly(c, P); fill(c, cl, a)

# ============================================================ the painted world (static)
def paint_world():
    w, h = int((X1 - X0) * SC), int((560 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60)); r = random.Random(4)
    # ---- night sky over everything
    vgrad(c, X0, TOP - 60, X1 - X0, 1800, mix('navy', 'teal', .3), mix(mix('teal', 'paper', .35), 'yellow', .12))   # lighter early-night sky
    for k in range(90): ell(c, X0 + r.random() * (X1 - X0), TOP + r.random() * 900, 2.2, 2.2); fill(c, 'paper', .5 + .4 * r.random())
    ell(c, -380, -1250, 58, 58); fill(c, mix('paper', 'yellow', .35)); ell(c, -356, -1262, 50, 50); fill(c, mix(mix('ink', 'navy', .55), 'navy', .5))
    # far hills + pines + little houses with lit windows (street side)
    c.new_path(); c.move_to(X0, SEAM); [c.line_to(x, -560 - 60 * math.sin(x / 260) - 30 * math.sin(x / 90)) for x in range(X0, 400, 20)]; c.line_to(400, SEAM); fill(c, mix('navy', 'teal', .5))
    for k, x in enumerate(range(X0 + 300, 340, 170)):
        hh = 180 + 60 * (k % 3); y0 = -330; box(c, x - 70, y0 - hh, 140, hh + 260, mix(('brick', 'teal', 'navy')[k % 3], 'ink', .45), 5); poly(c, [(x - 90, y0 - hh), (x, y0 - hh - 90), (x + 90, y0 - hh)]); fill(c, mix('paper', 'navy', .15)); ln(c, [(x - 90, y0 - hh), (x, y0 - hh - 90), (x + 90, y0 - hh)], 6)
        for j in range(2): rect(c, x - 44 + 58 * j, y0 - hh + 50, 30, 36, 'yellow', .9 if (k + j) % 3 else .25)
    for k, x in enumerate(range(X0 + 60, 360, 115)):
        b = -240 + 20 * (k % 2); q = 150 + 40 * (k % 3)
        for m in range(3): poly(c, [(x - q * (.32 - .08 * m), b - q * .55 * m), (x, b - q * (.75 + .55 * m) * .7 - 40), (x + q * (.32 - .08 * m), b - q * .55 * m)]); fill(c, mix('teal', 'ink', .62)); ln(c, [(x - q * (.32 - .08 * m), b - q * .55 * m), (x + q * (.32 - .08 * m), b - q * .55 * m)], 7, 'paper', .7)
    # home (far left): porch, warm door with a wreath
    hx = -700; box(c, hx - 140, -760, 300, 700, mix('brick', 'ink', .25)); poly(c, [(hx - 170, -760), (hx + 10, -940), (hx + 190, -760)]); fill(c, mix('paper', 'navy', .1)); ln(c, [(hx - 170, -760), (hx + 10, -940), (hx + 190, -760)], 9)
    box(c, hx - 40, -420, 120, 340, mix('yellow', 'orange', .3)); ell(c, hx + 20, -360, 34, 34); stroke(c, 13, 'teal'); [(ell(c, hx + 20 + 34 * math.cos(q), -360 + 34 * math.sin(q), 5, 5), fill(c, 'brick')) for q in np.linspace(0, 6.28, 9)]
    box(c, hx + 100, -640, 60, 80, 'yellow'); box(c, hx - 120, -640, 60, 80, 'yellow'); box(c, hx - 70, -80, 180, 30, 'paper', 6); box(c, hx - 90, -50, 220, 30, 'paper', 6)
    # street lamp
    x = -40; ln(c, [(x, 10), (x, -820)], 16); ln(c, [(x, 10), (x, -820)], 7, 'navy'); ln(c, [(x, -820), (x + 70, -860)], 12); inked(c, [(x + 40, -872), (x + 110, -872), (x + 96, -836), (x + 54, -836)], 'ink', 5, hard=True); ell(c, x + 75, -832, 22, 10); fill(c, (1, .95, .75))
    # sidewalk snow + snowbanks
    vgrad(c, X0, SEAM, IN0 - X0, 640, mix('paper', 'navy', .25), mix('paper', 'teal', .15))
    for k in range(40): ell(c, X0 + r.random() * (IN0 - 40 - X0), SEAM + 40 + r.random() * 500, 30 + 40 * r.random(), 5); fill(c, 'navy', .12)
    for x0, x1 in ((X0, -560), (-300, -120), (150, 330)): smooth(c, [(x0, SEAM + 4), (x0 + 40, SEAM - 70), ((x0 + x1) / 2, SEAM - 110), (x1 - 40, SEAM - 60), (x1, SEAM + 4)], closed=True, k=.5); fill(c, (.96, .97, 1), keep=True); stroke(c, 7)
    ln(c, [(X0, SEAM), (360, SEAM)], 7, 'ink', .7)
    # ---- the mini-mart: roof slab with snow, store front column + header, awning, neon OPEN
    rect(c, 360, ROOF - 60, X1 - 360, SEAM - ROOF + 60, 'ink')
    smooth(c, [(340, ROOF - 56), (600, ROOF - 104), (1100, ROOF - 92), (1700, ROOF - 110), (2300, ROOF - 96), (X1, ROOF - 60), (X1, ROOF - 40), (340, ROOF - 40)], k=.4); fill(c, (.96, .97, 1), keep=True); stroke(c, 7)
    box(c, 360, ROOF - 50, X1 - 360, 60, mix('brick', 'ink', .2), 7)
    box(c, 360, ROOF, IN0 - 360, SEAM - DOORH - ROOF, mix('brick', 'orange', .15), 8); [ln(c, [(360, y), (IN0, y)], 3, 'ink', .4) for y in range(ROOF + 40, SEAM - DOORH, 40)]
    for k, y in enumerate(range(ROOF + 40, SEAM - DOORH, 40)): [ln(c, [(x + 40 * (k % 2), y - 40), (x + 40 * (k % 2), y)], 3, 'ink', .4) for x in range(360, IN0, 80)]
    rr = 0
    for k in range(7): x0 = 120 + 37 * k; poly(c, [(x0, SEAM - DOORH - 60), (x0 + 37, SEAM - DOORH - 60), (x0 + 37, SEAM - DOORH + 30), (x0, SEAM - DOORH + 20)]); fill(c, ('orange', 'paper')[k % 2])
    ln(c, [(120, SEAM - DOORH - 60), (380, SEAM - DOORH - 60)], 8); [ln(c, [(120 + 37 * k, SEAM - DOORH - 60), (120 + 37 * k, SEAM - DOORH + 25)], 4) for k in range(8)]; ln(c, [(120, SEAM - DOORH + 25), (380, SEAM - DOORH + 30)], 7)
    box(c, 170, -1060, 180, 120, mix('ink', 'navy', .4), 7); word(c, 'OPEN', 260, -1018, 54, 'orange'); word(c, 'ALL NIGHT', 260, -966, 30, 'yellow')
    # door frame (the glass panels are live)
    box(c, DOORX - DOORW / 2 - 16, SEAM - DOORH - 16, DOORW + 32, 16, 'navy', 6); box(c, DOORX - DOORW / 2 - 16, SEAM - DOORH, 16, DOORH, 'navy', 6); box(c, DOORX + DOORW / 2, SEAM - DOORH, 16, DOORH, 'navy', 6)
    rect(c, DOORX - DOORW / 2, SEAM - DOORH, DOORW, DOORH, mix('paper', 'teal', .35)); rect(c, DOORX - DOORW / 2, SEAM - 140, DOORW, 140, mix('paper', 'teal', .5))
    # ---- inside: back wall (cream above, teal tiles below), ceiling with tubes
    vgrad(c, IN0, ROOF, WALLR - IN0, SEAM - ROOF, mix('paper', 'yellow', .12), mix('paper', 'teal', .12))
    rect(c, IN0, -470, WALLR - IN0, 390, mix('teal', 'paper', .45)); [ln(c, [(IN0, y), (WALLR, y)], 2.5, 'ink', .25) for y in range(-430, SEAM, 40)]; [ln(c, [(x, -470), (x, SEAM)], 2.5, 'ink', .25) for x in range(IN0, WALLR, 40)]
    ln(c, [(IN0, -470), (WALLR, -470)], 12); ln(c, [(IN0, -472), (WALLR, -472)], 5, 'orange')
    rect(c, IN0, ROOF, WALLR - IN0, 70, mix('paper', 'ink', .12)); ln(c, [(IN0, ROOF + 70), (WALLR, ROOF + 70)], 6)
    for x in range(640, WALLR - 100, 330): box(c, x - 110, ROOF + 70, 220, 24, (1, .99, .94), 5)
    # pegboard "CAR STUFF"
    a, b = PEG; box(c, a, -880, b - a, 480, mix('orange', 'skin', .45), 8); [(ell(c, x, y, 3, 3), fill(c, 'ink', .35)) for x in range(a + 20, b - 10, 30) for y in range(-860, -410, 30)]
    box(c, a + 130, -960, 220, 66, 'navy', 6); word(c, 'CAR STUFF', a + 240, -927, 40, 'yellow')
    for k, x in enumerate((650, 790)): ln(c, [(x, -600), (x, -580)], 5); scraper(c, x, -560, 0, .95)
    for x in (860, 1040): ln(c, [(x, -640), (x, -626)], 5); dice(c, x, -590, 0, .9)
    for k, x in enumerate(range(640, 1070, 72)): y = -760; ln(c, [(x, y - 30), (x, y - 14)], 4); inked(c, [(x, y - 16), (x + 22, y + 34), (x + 8, y + 30), (x + 26, y + 66), (x - 26, y + 66), (x - 8, y + 30), (x - 22, y + 34)], ('teal', 'yellow', 'orange')[k % 3], 4, k=.1)
    box(c, a - 10, -400, b - a + 20, 22, 'paper', 6); box(c, a - 10, -230, b - a + 20, 22, 'paper', 6)
    for k, x in enumerate(range(a + 10, b - 40, 66)):
        if k % 2: box(c, x, -470, 50, 70, 'brick', 5); rect(c, x + 6, -450, 38, 22, 'yellow')
        else: inked(c, [(x, -400), (x + 54, -400), (x + 54, -460), (x + 34, -480), (x + 10, -480), (x, -460)], 'teal', 5, k=.2); rect(c, x + 8, -450, 38, 24, 'paper')
        box(c, x + 4, -330, 46, 100, ('yellow', 'navy', 'orange')[k % 3], 5)
    # cooler with glass doors (glow is live)
    a, b = FRIDGE; box(c, a - 14, -960, b - a + 28, 900, mix('paper', 'ink', .15), 8)
    for k in range(3):
        x = a + (b - a) * k / 3; box(c, x + 4, -930, (b - a) / 3 - 8, 830, mix('teal', 'paper', .55), 6)
        for j, y in enumerate(range(-880, -160, 150)):
            ln(c, [(x + 8, y + 108), (x + (b - a) / 3 - 8, y + 108)], 6, 'ink', .6)
            for m in range(4): bx = x + 18 + m * 19; cl = ('orange', 'teal', 'yellow', 'brick')[(j + k + m) % 4]; inked(c, [(bx - 7, y + 106), (bx + 7, y + 106), (bx + 7, y + 44), (bx + 3, y + 30), (bx + 3, y + 18), (bx - 3, y + 18), (bx - 3, y + 30), (bx - 7, y + 44)], cl, 3, k=.1)
        ln(c, [(x + (b - a) / 3 - 22, -560), (x + (b - a) / 3 - 22, -460)], 8, 'paper')
    # hot dog station
    box(c, ROLL - 110, -300, 250, 230, mix('brick', 'ink', .15), 7); box(c, ROLL - 120, -310, 270, 24, 'paper', 6)
    box(c, ROLL - 90, -410, 170, 100, mix('paper', 'ink', .2), 6); rect(c, ROLL - 78, -396, 146, 76, mix('ink', 'brick', .3)); [ln(c, [(ROLL - 78, -384 + 18 * k), (ROLL + 68, -384 + 18 * k)], 7, mix('paper', 'ink', .4)) for k in range(4)]
    for k in range(3): c.save(); c.translate(ROLL - 40 + 40 * k, -366 + 18 * (k % 2)); inked(c, [(-34, -6), (34, -6), (36, 6), (-34, 6)], 'brick', 4, k=.5); c.restore()
    box(c, ROLL - 70, -520, 140, 54, 'yellow', 6); word(c, 'HOT DOGS', ROLL, -493, 32, 'ink')
    box(c, ROLL + 92, -350, 50, 40, 'navy', 5); bow(c, ROLL + 104, -362, .5, 'orange'); bow(c, ROLL + 128, -358, .5, 'yellow'); bow(c, ROLL + 116, -376, .5, 'brick')
    # wall clock (hands live) + framed snowman + shelves of boxes behind the counter
    x, y, R = CLK; ell(c, x, y, R + 12, R + 12); fill(c, 'ink'); ell(c, x, y, R + 4, R + 4); fill(c, 'brick'); ell(c, x, y, R - 6, R - 6); fill(c, 'paper')
    for k in range(12): q = k * math.pi / 6; ln(c, [(x + (R - 17) * math.cos(q), y + (R - 17) * math.sin(q)), (x + (R - 9) * math.cos(q), y + (R - 9) * math.sin(q))], 6 if k % 3 == 0 else 3.5)
    frame_(c, 1500, -820, 120, 150, 2)
    for y in (-860, -680): box(c, 1900, y, 480, 20, 'paper', 6)
    for k, x in enumerate(range(1915, 2360, 56)):
        for y in (-860, -680): hh = 60 + 18 * ((k + y) % 3); box(c, x, y - hh, 44, hh, ('orange', 'teal', 'yellow', 'brick', 'navy')[(k + y // 10) % 5], 5); rect(c, x + 8, y - hh + 14, 28, 10, 'paper', .8)
    # counter, register, bell, sign
    box(c, CNT, -330, WALLR - CNT, 260, mix('orange', 'brick', .4), 8); [box(c, x, -300, 120, 190, mix('orange', 'brick', .55), 5) for x in range(CNT + 30, WALLR - 120, 150)]; box(c, CNT - 12, -346, WALLR - CNT + 24, 26, 'paper', 7)
    box(c, 2160, -470, 150, 124, 'navy', 7); box(c, 2175, -455, 120, 40, mix('teal', 'paper', .5), 5); [rect(c, 2180 + 24 * (k % 5), -400 + 20 * (k // 5), 16, 12, 'yellow') for k in range(10)]; box(c, 2150, -360, 170, 18, 'navy', 5)
    ell(c, 2090, -356, 22, 14); fill(c, 'yellow', keep=True); stroke(c, 5); ell(c, 2090, -372, 5, 5); fill(c, 'ink')
    box(c, 2330, -470, 74, 120, 'paper', 6); word(c, 'BACK', 2367, -440, 24); word(c, 'IN 5', 2367, -410, 24, 'brick'); word(c, 'MIN', 2367, -380, 24)
    # bucket for the bouquet + "LAST ONE!" tag
    inked(c, [(BUCK - 44, -440), (BUCK + 44, -440), (BUCK + 34, -346), (BUCK - 34, -346)], 'navy', 6, hard=True); ln(c, [(BUCK - 44, -426), (BUCK + 44, -426)], 4, 'paper', .5)
    c.save(); c.translate(BUCK + 6, -385); c.rotate(.08); box(c, -40, -18, 80, 36, 'yellow', 5); word(c, 'LAST ONE!', 0, 0, 20); c.restore()
    # wet-floor sign near the door, store floor tiles
    vgrad(c, IN0, SEAM, X1 - IN0, 640, mix('paper', 'teal', .25), mix('paper', 'teal', .45)); ys = [SEAM + 640 * (k / 10) ** 1.6 for k in range(11)]
    c.save(); c.rectangle(IN0, SEAM, X1 - IN0, 700); c.clip()
    for j in range(10):
        for i in range(-2, 40):
            x_ = IN0 + 120 * i + (j % 2) * 60 - 40 * j; c.new_path(); c.rectangle(x_, ys[j], 120, ys[j + 1] - ys[j])
            if (i + j) % 2: fill(c, mix('paper', 'teal', .55), .8)
            else: c.new_path()
        ln(c, [(IN0, ys[j]), (X1, ys[j])], 3, 'ink', .35)
    c.restore(); box(c, DOORX - 90, SEAM - 6, 180, 40, mix('navy', 'ink', .3), 5)
    ln(c, [(IN0, SEAM), (WALLR, SEAM)], 8); box(c, WALLR, ROOF, X1 - WALLR, SEAM - ROOF + 640, mix('brick', 'ink', .3), 8)
    x = 610; inked(c, [(x - 40, 10), (x, -170), (x + 40, 10)], 'yellow', 6, hard=True); poly(c, [(x - 12, -60), (x + 8, -100), (x + 16, -60)]); fill(c, 'ink'); ell(c, x + 6, -112, 8, 8); fill(c, 'ink')
    # the store-front wall cutaway edge (clean line between inside and outside)
    rect(c, IN0 - 6, ROOF, 12, SEAM - DOORH - ROOF, 'ink')
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: cold moonlit street + warm lamp, bright fluorescent store
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32)
    inside = ((gx > IN0) & (gy > ROOF) & (gx < WALLR)).astype(np.float32); L[:] = (.9, .82, .8); L += inside[..., None] * np.array([.36, .45, .44], np.float32)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(35, -830, 300, 300, .35, (1, .85, .55)); pool(35, 40, 420, 200, .4, (1, .82, .5)); pool(260, -1000, 260, 200, .3, (1, .5, .3)); pool(-680, -250, 300, 380, .35, (1, .8, .45))
    pool(DOORX, -300, 200, 420, .3, (.9, 1, 1)); pool(1240, -500, 260, 600, .25, (.7, .95, 1)); pool(ROLL, -380, 260, 220, .3, (1, .75, .4))
    L *= (1 - .35 * np.clip((ROOF + 360 - gy) / 360, 0, 1) * inside)[..., None]; L *= (1 - .22 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_forgot.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
dad_x = lambda t: glide(t, [(0, -540), (2.3, 330), (2.85, 560), (3.3, 680), (5.6, 680), (6.15, 905), (7.85, 905), (8.45, 1405), (10.55, 1405), (11.4, 1865), (REL, 1880), (LAND, 1735), (17.35, 1735), (17.95, 1830), (T, 1830)])
mom_x = lambda t: glide(t, [(0, 2260), (11.1, 2260), (11.45, 2095), (REL, 2090), (LAND, 2205), (17.35, 2205), (17.95, 2130), (T, 2130)])
kid_x = lambda t: glide(t, [(0, -740), (2.55, 205), (3.4, 520), (5.75, 520), (6.3, 745), (8.0, 745), (8.6, 1265), (10.7, 1265), (11.6, 1430), (13.15, 1430), (13.75, 1570), (19.35, 1570), (20.25, 1980), (T, 1980)])
def dad_y(t):
    if REL < t < LAND: u = (t - REL) / (LAND - REL); return -70 * math.sin(math.pi * u)
    return 0
def mom_y(t):
    if REL < t < LAND: u = (t - REL) / (LAND - REL); return -60 * math.sin(math.pi * u)
    if t < 11.1: return 0
    return 0
def kid_y(t):
    if 13.6 < t < 14.0: return -40 * math.sin(math.pi * (t - 13.6) / .4)
    return 0
WD, WM, WK = Walker(dad_x, T, DAD['cyc']), Walker(mom_x, T, MOM['cyc']), Walker(kid_x, T, 118)
SIT = dict(crouch=.86, fw=62, lean=0, bend=0)
DK = Track({**BASE, 'yaw': .88, 'lean': .26, 'open': 1.3, 'px': .9, 'py': 0, 'brow': -.7, 'bh': .6, 'ms': -.45, 'mw': .32, 'mo': .5, 'lx': -80, 'ly': 60, 'rx': 80, 'ry': 60, 'lg': .7, 'rg': .7}, [
    (1.5, dict(mo=.15, ms=-.2), .3), (2.3, dict(lean=.08, open=1.05, mo=0, brow=-.2, bh=.2, ms=.1), .35), (3.2, dict(yaw=.3, lean=0, px=.6, py=-.6, ms=.3), .3),
    (3.4, dict(rx=60, ry=-160, rg=.9), .2), (3.75, dict(yaw=-.45, px=-.85, py=.2, ms=.85, mw=.38, open=1.15, brow=.35, bh=.4), .25),
    (4.6, dict(ms=-.25, open=.8, brow=-.45, bh=0, mw=.26), .25), (5.2, dict(rx=140, ry=-150, rg=.2), .14), (5.5, dict(yaw=.85, px=.9, py=0, rx=80, ry=60, rg=.7, ms=0, open=1), .3),
    (6.05, dict(yaw=.3, px=.6, py=-.5), .25), (6.4, dict(yaw=-.45, px=-.85, py=.2, ms=.95, mw=.4, brow=.6, bh=.5, blush=.6, tilt=.12, open=1.05), .25),
    (7.1, dict(ms=-.3, blush=0, open=.75, tilt=0, brow=-.4, bh=0), .2), (7.5, dict(rx=140, ry=-150, rg=.2), .14), (7.8, dict(yaw=.85, px=.9, py=0, rx=80, ry=60, rg=.7, ms=0, open=1), .3),
    (8.4, dict(yaw=.2, px=.4, py=.5, lx=70, ly=10, lg=.9), .25), (8.8, dict(yaw=-.2, lx=40, ly=-40, px=0, py=.4), .3), (9.05, dict(rx=60, ry=-20, rg=.9, yaw=.1), .2), (9.35, dict(rx=80, ry=60, rg=.6), .25),
    (9.45, dict(yaw=-.45, px=-.85, py=.1, ms=.9, mw=.4, brow=.5, bh=.4, open=1.1, lx=10, ly=-90), .25), (10.15, dict(ms=0, open=1, brow=0, bh=0, lx=40, ly=20), .3),
    (10.55, dict(yaw=.6, px=1, py=-.2, open=1.5, brow=-.6, bh=1, ms=-.3, mw=.2, mo=.45, sq=.06), .14, .45), (10.85, dict(mo=0, sq=0, lean=.14, crouch=.1, ms=.5, mw=.3, open=1.2, brow=-.3, bh=.3, yaw=.85, px=1, py=-.1), .3),
    (REACH - .1, dict(lean=-.05, crouch=0, rx=110, ry=-90, rg=.9, brow=-.85, bh=0, ms=-.5, mw=.3, open=.95), .25), (11.6, dict(lean=-.2, sq=-.03), .2), (12.35, dict(lean=-.3, brow=-.95), .2),
    (REL, dict({**SIT, "fw": 62}, lean=-.25, open=1.45, brow=-.4, bh=.9, ms=-.4, mo=.5, mw=.2, lx=-120, ly=-140, rx=60, ry=-190, rg=.2, sq=.04), .16, .45),
    (LAND + .05, dict(lean=0, sq=0, lx=-90, ly=40, rx=80, ry=40, mo=.1, open=1.2, py=-.6, px=.3), .3), (13.4, dict(py=-.9, px=-.6, open=1.3, mo=.2), .35),
    (SEE - .15, dict(yaw=.7, px=1, py=0, open=1.25, brow=.3, bh=.5, mo=0, ms=0, mw=.26), .25), (16.0, dict(open=1.05, ms=-.15, brow=.5, bh=.6), .3), (16.9, dict(ms=.35, blush=.5, open=.9, tilt=.1), .4),
    (17.35, dict(crouch=0, fw=0, lean=.05, yaw=.85, tilt=0), .3), (18.0, dict(lean=0, yaw=.5, px=1, lx=130, ly=-30), .3), (18.65, dict(lx=-30, ly=50), .3), (18.9, dict(tilt=.16, ms=.4), .25), (19.25, dict(tilt=0), .3),
    (19.5, dict(px=-.7, py=.5, yaw=.2), .3), (20.3, dict(px=0, py=.7, yaw=0), .3), (GIVE + .1, dict(rx=60, ry=30, rg=.9, open=1.1, ms=.6, blush=.7, brow=.4, bh=.5), .3),
    (21.9, dict(yaw=.45, px=.9, py=0, ms=.8, mw=.36, open=.8, tilt=.12), .4), (CHOMP - .4, dict(yaw=.35, px=.3, py=.3, lx=80, ly=-44, mo=.75, mw=.28, open=.9, tilt=0, ms=.3), .3),
    (CHOMP, dict(mo=0, ms=.9, mw=.36, open=.15, blush=.8, sq=.05), .12, .5), (CHOMP + .5, dict(lx=60, ly=20, sq=0), .4)])
MK = Track({**BASE, **SIT, 'crouch': .3, 'fw': 0, 'yaw': -.35, 'px': -.6, 'py': .4, 'open': .9, 'ms': .2, 'brow': -.3, 'lx': -60, 'ly': 70, 'rx': 40, 'ry': 10, 'rg': .9}, [
    (11.05, dict(crouch=0, yaw=-.85, px=-1, py=0, open=1.1, brow=-.5), .25), (REACH - .1, dict(lx=-110, ly=-100, lg=.9, lean=0, brow=-.85, ms=-.5, open=.95), .22), (11.6, dict(lean=.18, sq=-.03), .2), (12.35, dict(lean=.3, brow=-.95), .2),
    (REL, dict({**SIT, "fw": 62}, lean=.25, open=1.45, brow=-.4, bh=.9, ms=-.4, mo=.5, mw=.2, lx=-80, ly=-190, rx=110, ry=-140, lg=.2, sq=.04), .16, .45),
    (LAND + .05, dict(lean=0, sq=0, lx=-90, ly=40, rx=40, ry=20, mo=.1, open=1.2, py=-.6), .3), (13.5, dict(py=-.9, px=-.7, open=1.3, mo=.15), .35),
    (SEE - .1, dict(yaw=-.7, px=-1, py=0, mo=0, ms=-.1, open=1.2, brow=.3, bh=.6), .25), (15.95, dict(ms=-.3, brow=.6, bh=.5, blush=.4, tilt=-.1, open=1.0), .3), (16.9, dict(ms=.35, blush=.6, open=.9), .4),
    (17.35, dict(crouch=0, fw=0, lean=-.05, yaw=-.85, tilt=0), .3), (18.0, dict(lean=0, yaw=-.5, px=-1, rx=-130, ry=-30), .3), (18.65, dict(rx=30, ry=50), .3), (18.9, dict(tilt=-.16, ms=.4), .25), (19.25, dict(tilt=0), .3),
    (19.5, dict(px=-.8, py=.5, yaw=-.2), .3), (20.3, dict(px=0, py=.7, yaw=0), .3), (GIVE, dict(lx=-50, ly=70, lg=.9, open=1.1, ms=.6, blush=.8, brow=.4, bh=.5), .3),
    (22.2, dict(tilt=-.18, ms=.8, mw=.34, open=.6, blush=1), .4), (CHOMP - .3, dict(yaw=-.45, px=-1, py=0, tilt=0, ms=-.1, mw=.24, open=.55, brow=-.3, bh=-.2, blush=.2), .3)])
KK = Track({**BASE, 'yaw': .88, 'lean': .2, 'open': 1.1, 'px': .9, 'ms': .1, 'brow': -.3, 'lx': -60, 'ly': 50, 'rx': 60, 'ry': 50}, [
    (2.6, dict(lean=.05), .3), (3.4, dict(yaw=.6, px=.9, py=-.2, lean=0, open=1), .3), (4.45, dict(ms=-.35, brow=-.5, bh=-.2, open=.75, lx=36, ly=10, rx=-36, ry=10, lg=.6, rg=.6), .25),
    (5.75, dict(yaw=.85, ms=.1, brow=-.2, open=1, lx=-60, ly=50, rx=60, ry=50), .3), (6.4, dict(yaw=.6, py=-.2), .3), (6.95, dict(lx=-90, ly=-130, rx=90, ry=-130, lg=.1, rg=.1, open=1.25, ms=-.4, brow=-.7, bh=.3, sq=.05), .2),
    (7.8, dict(sq=0, lx=-60, ly=50, rx=60, ry=50, open=1, ms=0, yaw=.85, brow=-.2, bh=0), .3), (8.6, dict(yaw=.6, py=0), .3),
    (9.55, dict(rx=26, ry=-96, rg=.2, open=.35, ms=-.4, mw=.24, brow=-.6, tilt=.1), .25), (10.0, dict(rx=150, ry=-80, rg=.95, open=1.1, ms=.2, brow=-.2, tilt=0, yaw=.7, px=1, py=-.2), .2),
    (10.8, dict(rx=60, ry=50, rg=.5, yaw=.85), .3), (11.7, dict(yaw=.6, px=1, py=-.1, open=1.3, ms=-.2, mw=.2, mo=.2), .3),
    (REL + .05, dict(py=-1, px=.4, open=1.45, mo=.35), .2), (13.3, dict(yaw=.8, lx=-50, ly=-180, rx=50, ry=-180, lg=.2, rg=.2, lean=.1), .2),
    (CATCH, dict(lx=-34, ly=-60, rx=34, ry=-60, lg=.9, rg=.9, yaw=.3, py=.2, px=.3, open=1.2, mo=0, ms=.5, mw=.3, lean=0, sq=.05), .2, .5), (CATCH + .3, dict(sq=0), .2),
    (14.4, dict(lx=-60, ly=50, rx=110, ry=30, lg=.5), .35), (14.6, dict(open=.12, ms=.8, tilt=-.15, yaw=.1), .4), (SEE, dict(open=1.1, tilt=0, yaw=.5, px=1, py=0, ms=.2), .3), (16.2, dict(px=1, yaw=.6), .4),
    (19.35, dict(yaw=.85, lean=.06), .3), (20.25, dict(yaw=0, px=0, py=.1, lean=0, lx=-40, ly=40, rx=40, ry=10), .3),
    (20.6, dict(lx=-130, ly=-20, rx=130, ry=-20, lg=.9, rg=.9, ms=.8, mw=.36, open=1.0, brow=.3), .25), (21.5, dict(lx=-46, ly=60, rx=46, ry=60, lg=.5, rg=.5, open=.6, ms=.75, tilt=.1), .35),
    (CHOMP + .2, dict(yaw=-.5, px=-1, py=-.4, open=.6, ms=-.35, mw=.24, tilt=0, rx=24, ry=-92, rg=.2), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['crouch'] += .035 * w; p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
SITTING = lambda t: REL < t < 17.4
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD)
    if t < 2.35: p['lean'] += .05 * math.sin(t * 9)
    if 11.5 < t < REL: k = math.sin((t - 11.5) * 9); p['lean'] += .05 * k; p['dy'] += 3 * k
    if SITTING(t) or 3.3 < t < 5.6 or 6.1 < t < 7.9 or 8.4 < t < 10.6: ft = [(0, 0), (0, 0)] if SITTING(t) else ft
    if CHOMP < t < CHOMP + 1.1: p['sq'] += .02 * math.sin((t - CHOMP) * 20); p['mo'] = .1 * max(0, math.sin((t - CHOMP) * 20))
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM)
    if 11.5 < t < REL: k = math.sin((t - 11.5) * 9); p['lean'] -= .05 * k
    if SITTING(t): ft = [(0, 0), (0, 0)]
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if t < 2.6: p['lean'] += .04 * math.sin(t * 10)
    if 4.5 < t < 5.15: p['yaw'] += .3 * math.sin((t - 4.5) * 15) * (1 - seg(t, 4.95, 5.15))
    if 7.0 < t < 7.7: p['dy'] -= 18 * abs(math.sin((t - 7.0) * 9))
    return p, ft
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def head_of(ch, pf, xf, yf, t): return geom(ch, pf(t)[0], xf(t), yf(t))['head']
def dhead(t): return head_of(DAD, dad_p, dad_x, dad_y, t)
def mhead(t): return head_of(MOM, mom_p, mom_x, mom_y, t)
def khead(t): return head_of(KID, kid_p, kid_x, kid_y, t)
def dhands(t): return hands_world(DAD, dad_p(t)[0], dad_x(t), dad_y(t))
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), mom_y(t))
def khands(t): return hands_world(KID, kid_p(t)[0], kid_x(t), kid_y(t))

# ------------------------------------------------------------ props in motion: (x, y, angle) in world units
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def scraper_pos(t):
    """hook -> Dad's hand -> tossed over his shoulder -> floor"""
    if t < 3.45: return 790, -560, 0, None
    if t < 3.75: u = seg(t, 3.45, 3.75); return lerp(790, 820, u), lerp(-560, -640, u), .2 * u, 'r'
    if t < 5.25: h = dhands(t)[1]; return h[0], h[1] + 4, .2 + .05 * math.sin(t * 5), 'r'
    h = dhands(5.25)[1]; x, y, u = arc(t, 5.25, 5.75, (h[0], h[1]), (560, 26), 260); return x, y, .2 + 9 * u + (u >= 1) * 0, None
def dice_pos(t):
    if t < 6.2: return 1040, -590, 0, None
    if t < 7.5: h = dhands(t)[1]; return h[0], h[1] + 50, .1 * math.sin(t * 7), 'r'
    h = dhands(7.5)[1]; x, y, u = arc(t, 7.5, 8.0, (h[0], h[1] + 50), (780, 30), 300); return x, y, 7 * u, None
def hd_dad(t):
    """Dad's hot dog: roller -> left hand -> swapped to Mom at 18.4"""
    if t < 8.45: return ROLL, -366, 0
    if t < 8.65: h = dhands(t)[0]; u = seg(t, 8.45, 8.65); return lerp(ROLL, h[0], u), lerp(-366, h[1] - 10, u), 0
    if t < 18.4: h = dhands(t)[0]; return h[0] + 8, h[1] - 12, -.15
    h0 = dhands(t)[0]; h1 = mhands(t)[1]; u = seg(t, 18.4, 18.75); return lerp(h0[0] + 8, h1[0] - 8, u), lerp(h0[1] - 12, h1[1] - 12, u) - 40 * math.sin(math.pi * u), lerp(-.15, .15, u)
def hd_mom(t):
    h = mhands(t)[1]
    if t < 18.4: return h[0] - 8, h[1] - 12, .15
    h0 = h; h1 = dhands(t)[0]; u = seg(t, 18.4, 18.75); return lerp(h0[0] - 8, h1[0] + 8, u), lerp(h0[1] - 12, h1[1] - 12, u) - 60 * math.sin(math.pi * u), lerp(.15, -.15, u)
def bq_pos(t):
    """the last bouquet: bucket -> tug of war -> flies -> the kid -> Mom"""
    if t < REACH: return BUCK, -430, 0
    if t < REL: k = math.sin((t - 11.5) * 9) if t > 11.5 else 0; return BUCK + 22 * k, -446 - 10 * abs(k), .12 * k
    if t < CATCH:
        k = khands(CATCH); tg = ((k[0][0] + k[1][0]) / 2, (k[0][1] + k[1][1]) / 2 - 10); u = (t - REL) / (CATCH - REL); return lerp(BUCK, tg[0], u), lerp(-446, tg[1], u) - 720 * math.sin(math.pi * u) * (1 - .25 * u), -7 * u
    if t < GIVE: k = khands(t); u = seg(t, 14.2, 14.5); return lerp((k[0][0] + k[1][0]) / 2, k[1][0] + 6, u), lerp((k[0][1] + k[1][1]) / 2 - 10, k[1][1] + 10, u), .25 * u
    if t < GIVE + .25: k = khands(t)[1]; m = mhands(t)[0]; u = seg(t, GIVE, GIVE + .25); return lerp(k[0] + 6, m[0], u), lerp(k[1] + 10, m[1] + 10, u), lerp(.25, -.2, u)
    m = mhands(t)[0]; return m[0], m[1] + 10, -.2
def gift_pos(t):
    if t < 20.35: return None
    if t < GIVE + .1: k = khands(t)[0]; return k[0], k[1] - 16, -.05
    if t < GIVE + .4: k = khands(t)[0]; d = dhands(t)[1]; u = seg(t, GIVE + .1, GIVE + .4); return lerp(k[0], d[0], u), lerp(k[1] - 16, d[1] - 16, u), -.05
    d = dhands(t)[1]; return d[0], d[1] - 16, .05
# the can pyramid: rest spots, then one burst when Dad lands in it
PYRC = [(PYR + (i - (5 - row - 1) / 2) * 58, -40 - 34 - row * 70) for row in range(5) for i in range(5 - row)]
def _can_path(i):
    r = random.Random(i * 7 + 3); x0, y0 = PYRC[i]; side = -1 if r.random() < .78 else 1; vx = side * r.uniform(150, 620); vy = -r.uniform(200, 520); fl = r.uniform(-10, 38); return x0, y0, vx, vy, fl, r.uniform(.0, .12)
CANP = [_can_path(i) for i in range(len(PYRC))]
def can_pos(i, t):
    x0, y0, vx, vy, fl, dl = CANP[i]; t0 = REL + .12 + dl * (1 + (PYRC[i][1] < -250))
    if t < t0: return x0, y0, 0
    e = t - t0; g = 2600; th = (-vy + math.sqrt(vy * vy + 2 * g * (fl - y0))) / g
    if e < th: return x0 + vx * e, y0 + vy * e + g * e * e / 2, vx * e / 30
    x1 = x0 + vx * th; e2 = e - th; vb = -.28 * (vy + g * th); tb = -2 * vb / g
    yb = fl + vb * e2 + g * e2 * e2 / 2 if e2 < tb else fl; d = vx * .7 * (1 - math.exp(-2.6 * e2)) / 2.6; return x1 + d, yb, (vx * th + d) / 30
def card_pos(i, t):
    r = random.Random(i * 13 + 1); x0, y0 = RACK + r.uniform(-60, 60), -560 + r.uniform(0, 240); t0 = REL + .05 + r.uniform(0, .15)
    if t < t0: return None
    e = t - t0; vx = r.uniform(80, 340); up = r.uniform(380, 640); top = y0 - up * .35; land = r.uniform(10, 40)
    if e < .35: return x0 + vx * e, y0 - up * e + 900 * e * e, 4 * e * r.choice((-1, 1)) * 3
    q = e - .35; y = min(land, top + 330 * q); x = x0 + vx * .35 + 60 * q + 30 * math.sin(q * 5 + i) * (y < land); return x, y, (1.2 * math.sin(q * 4 + i) if y < land else r.uniform(-1.4, 1.4))
def rack_tilt(t): return .16 * spring(t - REL - .05, .4, .35) * (1 - seg(t, REL + .9, REL + 1.6) * .3) if t > REL else 0
def door_open(t): return seg(t, 2.15, 2.45) * (1 - seg(t, 3.45, 3.8))
def clock_h(t): return lin(t, [(0, 11 + 52 / 60), (11.0, 11 + 58 / 60), (17.0, 11 + 59 / 60), (CHOMP - .2, 11 + 59.7 / 60), (CHOMP, 12), (T, 12 + .3 / 60)])

# ============================================================ camera
CAMX = [(0, -430), (1.2, -140), (2.3, 280), (3.3, 640), (5.5, 670), (6.2, 850), (7.8, 870), (8.5, 1360), (10.2, 1390), (10.65, 1640), (11.4, 1880), (12.8, 1985), (13.25, 1860), (14.3, 1880), (15.0, 1930), (17.3, 1935), (18.1, 1975), (20.3, 1980), (22.0, 1980), (T, 1975)]
CAMZ = [(0, 1.12), (2.3, 1.12), (3.3, 1.2), (5.5, 1.18), (6.2, 1.22), (7.8, 1.2), (8.5, 1.2), (10.2, 1.24), (10.65, 1.08), (11.4, 1.16), (12.8, 1.24), (13.25, 1.0), (14.3, 1.02), (15.0, 1.08), (17.3, 1.08), (18.1, 1.24), (20.3, 1.2), (22.0, 1.26), (CHOMP, 1.32), (T, 1.34)]
HITS = ((REL + .15, .5), (LAND, .25), (10.55, .12), (CHOMP, .15))
ZOOM = .84                                       # Ashish 22 Dec: 'too much zoom' -> the whole take sits ~16% wider
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z + (-60 * math.sin(math.pi * clamp((t - REL) / (CATCH - REL))) if REL < t < CATCH else 0)
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 6 * q * math.sin(t * 53), 6 * q * math.sin(t * 44 + 1))
FLAKES = [(random.Random(k).uniform(X0, IN0 + 20), random.Random(k + 99).uniform(0, 1), random.Random(k + 7).uniform(.5, 1.3)) for k in range(160)]
def snow(c, t, cam):
    for x, v, z in FLAKES:
        y = TOP + ((v * 1700 + t * 90 * z) % 1700); xx = x + 30 * math.sin(t * .9 + v * 20)
        if xx < IN0 - 4 or (door_open(t) > .3 and xx < IN0 + 160 * door_open(t) and y > SEAM - DOORH): ell(c, xx, y, 5 * z, 5 * z); fill(c, 'paper', .85)
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .9)
    d = dhead(t); m = mhead(t); k = khead(t)
    rays(.0, d[0], d[1] - 30, 110, 180, 9, 'yellow', .5); rays(10.55, d[0], d[1] - 30, 110, 190, 9); rays(SEE, (d[0] + m[0]) / 2, -520, 120, 220, 9, 'paper'); rays(CATCH, k[0], k[1] - 20, 100, 170, 7)
    dust(LAND, 1735, 20, 9, 1); dust(LAND, 2205, 20, 7, .8); dust(13.75, 1570, 20, 5, .5); dust(5.72, 560, 26, 4, .4); dust(7.95, 780, 30, 4, .4)
    # sweat drops while he runs, little hearts at the gift
    if t < 2.3:
        for j in range(2): u = ((t * 2.2 + j * .5) % 1); ell(c, d[0] - 70 - 50 * u, d[1] - 60 + 120 * u * u, 7, 10); fill(c, (.8, .92, 1), 1 - u)
    if GIVE + .3 < t < 23.0:
        for j, (hx, h0) in enumerate(((d[0], 0), (m[0], .4))):
            u = ((t - GIVE - .3) / 1.4 + h0) % 1; x = hx + 30 * math.sin(u * 6 + j); y = -620 - 160 * u; c.save(); c.translate(x, y); c.scale(.8 + .4 * u, .8 + .4 * u)
            for w_, cl in ((1.0, 'ink'), (.72, 'orange')): ell(c, -9 * w_, -4, 11 * w_, 11 * w_); fill(c, cl, 1 - u); ell(c, 9 * w_, -4, 11 * w_, 11 * w_); fill(c, cl, 1 - u); poly(c, [(-19 * w_, 0), (19 * w_, 0), (0, 22 * w_)]); fill(c, cl, 1 - u)
            c.restore()
def clock_hands(c, t):
    x, y, R = CLK; hrs = clock_h(t); a = (hrs % 12) / 12 * 2 * math.pi - math.pi / 2; m = (hrs % 1) * 2 * math.pi - math.pi / 2
    for w_, cl in ((11, 'ink'), (5, 'brick')): ln(c, [(x, y), (x + R * .5 * math.cos(a), y + R * .5 * math.sin(a))], w_ + 2, cl)
    for w_, cl in ((8, 'ink'), (3, 'brick')): ln(c, [(x, y), (x + R * .78 * math.cos(m), y + R * .78 * math.sin(m))], w_, cl)
    ell(c, x, y, 7, 7); fill(c, 'ink')
def glass_door(c, t):
    o = door_open(t); x0, y0 = DOORX - DOORW / 2, SEAM - DOORH
    for s in (-1, 1):
        w = DOORW / 2 * (1 - .9 * o); x = x0 if s < 0 else x0 + DOORW - w
        c.new_path(); c.rectangle(x, y0, w, DOORH); fill(c, (.8, .95, 1), .45); c.new_path(); c.rectangle(x, y0, w, DOORH); stroke(c, 6, 'navy'); ln(c, [(x + w * .25, y0 + 60), (x + w * .55, y0 + 160)], 5, (1, 1, 1), .6)
def cat(c, t):
    x, y = 1240, -972; b = .5 + .5 * math.sin(t * 2.1); wake = REL < t < REL + 1.4
    inked(c, [(x - 70, y + 4), (x - 66, y - 34 - 3 * b), (x - 20, y - 50 - 3 * b), (x + 40, y - 44 - 2 * b), (x + 66, y - 20), (x + 66, y + 4)], mix('orange', 'brick', .2), 6, k=.5)
    ell(c, x + 50, y - 40, 34, 28); fill(c, 'ink'); ell(c, x + 50, y - 40, 29, 23); fill(c, mix('orange', 'brick', .2)); [inked(c, [(x + 50 + e * 26, y - 54), (x + 50 + e * 22, y - 82), (x + 50 + e * 6, y - 62)], mix('orange', 'brick', .2), 4, hard=True) for e in (-1, 1)]
    if wake: ell(c, x + 62, y - 42, 6, 7); fill(c, (1, 1, .9)); ell(c, x + 62, y - 42, 3, 5); fill(c, 'ink'); ln(c, [(x + 32, y - 42), (x + 44, y - 42)], 3)
    else: [ln(c, [(x + 50 + e - 7, y - 42), (x + 50 + e + 7, y - 40)], 3) for e in (-12, 12)]
    sw = .3 * math.sin(t * 1.3); ln(c, [(x - 66, y - 4), (x - 100, y + 10), (x - 110 - 20 * sw, y + 50), (x - 96 - 30 * sw, y + 80)], 12); ln(c, [(x - 66, y - 4), (x - 100, y + 10), (x - 110 - 20 * sw, y + 50), (x - 96 - 30 * sw, y + 80)], 6, mix('orange', 'brick', .2))
def rack(c, t, part):
    """spinning card rack in the foreground; part 'body' or 'cards'"""
    a = rack_tilt(t); c.save(); c.translate(RACK, 20); c.rotate(a)
    ln(c, [(0, 0), (0, -680)], 14); ln(c, [(0, 0), (0, -680)], 6, 'navy'); inked(c, [(-70, 6), (70, 6), (50, -16), (-50, -16)], 'navy', 6, hard=True)
    for j, y in enumerate((-640, -520, -400)):
        box(c, -118, y, 236, 14, 'navy', 5)
        gone = j < 2 and t > REL + .05
        for i in range(5):
            if gone and i % 2 == 0: continue
            card(c, -92 + 46 * i, y - 34, .04 * ((i + j) % 3 - 1), i + j)
    ell(c, 0, -700, 30, 30); fill(c, 'ink'); ell(c, 0, -700, 24, 24); fill(c, 'yellow'); word(c, 'CARDS', 0, -699, 16)
    c.restore()

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=.97)
    # live lights: street lamp, neon, ceiling tubes, cooler, the hot dog lamp
    glow(out, cam, 35, -832, 260, (1, .85, .55), .3 + .02 * math.sin(t * 3)); glow(out, cam, 260, -1000, 200, (1, .45, .25), .25 + .06 * (math.sin(t * 11) > -.8))
    for x in range(640, WALLR - 100, 330): glow(out, cam, x, ROOF + 96, 260, (.92, 1, 1), .22)
    glow(out, cam, 1240, -520, 300, (.7, .95, 1), .2); glow(out, cam, ROLL, -390, 140, (1, .7, .35), .3 + .03 * math.sin(t * 5))
    lay(lambda c: clock_hands(c, t), CLK[0] - 70, CLK[1] - 70, CLK[0] + 70, CLK[1] + 70, rim=0, shade=0, lit=.95)
    lay(lambda c: cat(c, t), 1100, -1080, 1340, -880, **prop)
    lay(lambda c: glass_door(c, t), DOORX - 80, SEAM - DOORH - 10, DOORX + 80, SEAM + 10, rim=0, shade=0, lit=1)
    # wall props that move
    sp = scraper_pos(t); dp = dice_pos(t)
    if sp[3] is None and t < 3.5: lay(lambda c: (ln(c, [(790, -600), (790, -580)], 5), scraper(c, *sp[:3], .95)), 720, -640, 860, -440, **prop)
    if dp[3] is None and t < 6.3: lay(lambda c: (ln(c, [(1040, -640), (1040, -626)], 5), dice(c, *dp[:3], .9)), 960, -680, 1120, -540, **prop)
    if t < 8.5: lay(lambda c: hotdog(c, ROLL, -366, 0, .8), ROLL - 70, -420, ROLL + 70, -320, **prop)
    # floor props behind the cast: the scraper and the dice once tossed, the cans
    if sp[3] is None and t >= 5.25: lay(lambda c: scraper(c, *sp[:3], .95), sp[0] - 110, sp[1] - 110, sp[0] + 110, sp[1] + 110, **prop)
    if dp[3] is None and t >= 7.5: lay(lambda c: dice(c, *dp[:3], .9), dp[0] - 110, dp[1] - 110, dp[0] + 110, dp[1] + 110, **prop)
    if vis(PYR - 700, PYR + 300):
        def cans(c):
            for i in range(len(PYRC)): can(c, *can_pos(i, t))
            if t < REL + .15: c.save(); c.translate(PYR, -40 - 5 * 70 - 50); box(c, -60, -30, 120, 56, 'yellow', 6); word(c, 'SALE!', 0, -2, 34, 'brick'); c.restore()
        lay(cans, PYR - 1200, -650, PYR + 400, 120, **prop)
        if t > REL + .15:
            u = clamp((t - REL - .15) / .5); x, y = PYR - 200 * u, -470 + 490 * u * u - 200 * math.sin(math.pi * u); lay(lambda c: (c.save(), c.translate(x, y), c.rotate(4 * u), box(c, -60, -30, 120, 56, 'yellow', 6), word(c, 'SALE!', 0, -2, 34, 'brick'), c.restore()), x - 100, y - 100, x + 100, y + 100, **prop)
    # the bouquet in its bucket (before anyone touches it)
    bq = bq_pos(t)
    if t < REACH: lay(lambda c: flowers(c, *bq), BUCK - 90, -620, BUCK + 90, -350, **prop)
    out_ = lambda x: x < IN0 and x < DOORX
    def lit_(x): return dict(ldir=(-.5, -1), lit=.9, warm=(1, .82, .5), tint=(.86, .92, 1.08), rim=.55) if x < IN0 - 40 else dict(ldir=(-.2, -1), lit=1.04, warm=(1, .95, .85), rim=.4)
    mp, mf = mom_p(t); dp_, df = dad_p(t); kp, kf = kid_p(t); mx, my, dx, dy, kx, ky = mom_x(t), mom_y(t), dad_x(t), dad_y(t), kid_x(t), kid_y(t)
    G = gift_pos(t)
    # ---- Dad
    def d_dad():
        hd = {}
        if sp[3] == 'r': hd['r'] = (sp[0], sp[1] - 4) if t > 3.75 or t < 3.45 else (sp[0], sp[1])
        if dp[3] == 'r': hd['r'] = (dp[0], dp[1] - 50)
        if 8.45 < t < 8.62: hd['l'] = (ROLL, -360)
        if REACH - .02 < t < REL: hd['r'] = (bq[0] - 34, bq[1] + 26)
        def mid(c):
            h = hd_dad(t) if t < 18.4 else hd_mom(t)
            if t > 8.45 and not (18.4 < t < 18.75): hotdog(c, h[0], h[1], h[2], .8, spring(t - 9.25, .2, .45) if t > 9.25 else 0, 1 if t > CHOMP else 0)
            if sp[3] == 'r': scraper(c, *sp[:3], .95)
            if dp[3] == 'r': dice(c, *dp[:3], .9)
            if G and t > GIVE + .1: present(c, G[0], G[1], G[2], .62)
        soft_shadow(out, cam, dx + 14, 6, 120, 24, .45)
        lay(lambda c: draw_char(c, DAD, dp_, dx, dy, df, lag(DAD, dad_p, dad_x, dad_y, t), hold=hd, mid=mid), dx - 360, dy - 820, dx + 360, dy + 140, **lit_(dx))
    def d_mom():
        hd = {}
        if REACH - .02 < t < REL: hd['l'] = (bq[0] + 30, bq[1] - 30)
        def mid(c):
            h = hd_mom(t) if t < 18.4 else hd_dad(t)
            if not (18.4 < t < 18.75): hotdog(c, h[0], h[1], h[2], .8, 1)
            if t > GIVE + .2: flowers(c, *bq_pos(t), .78)
        soft_shadow(out, cam, mx + 14, 6, 110, 24, .45)
        lay(lambda c: draw_char(c, MOM, mp, mx, my, mf, lag(MOM, mom_p, mom_x, mom_y, t), hold=hd, mid=mid), mx - 360, my - 820, mx + 360, my + 140, **lit_(mx))
    def d_kid():
        hd = {}
        def mid(c):
            if CATCH <= t <= GIVE + .2: flowers(c, *bq_pos(t), lerp(.9, .78, seg(t, 14.2, 14.5)))
            if G and t <= GIVE + .1: present(c, G[0], G[1], G[2], .62 * spring(t - 20.35, .2, .5))
        soft_shadow(out, cam, kx + 10, 6, 70, 18, .45)
        lay(lambda c: draw_char(c, KID, kp, kx, ky, kf, lag(KID, kid_p, kid_x, kid_y, t), hold=hd, mid=mid), kx - 300, ky - 640, kx + 300, ky + 140, **lit_(kx))
    after_fall = t > REL + .02
    if after_fall: lay(lambda c: rack(c, t, 'body'), RACK - 260, -800, RACK + 300, 120, **prop)
    if vis(mx - 300, mx + 300): d_mom()
    if not after_fall: lay(lambda c: rack(c, t, 'body'), RACK - 260, -800, RACK + 300, 120, **prop)
    # swapped hot dogs in flight
    if 18.4 < t < 18.75:
        for f_ in (hd_dad, hd_mom): h = f_(t); lay(lambda c: hotdog(c, h[0], h[1], h[2], .8, 1), h[0] - 90, h[1] - 90, h[0] + 90, h[1] + 90, **prop)
    d_dad(); d_kid()
    if REACH <= t < CATCH: lay(lambda c: flowers(c, *bq), bq[0] - 160, bq[1] - 200, bq[0] + 160, bq[1] + 120, **prop)
    if t > REL:
        def cards(c):
            for i in range(10):
                q = card_pos(i, t)
                if q: card(c, q[0], q[1], q[2], i)
        lay(cards, RACK - 200, -1000, RACK + 600, 120, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); snow(L.c, t, cam); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'door': x, y = cam.px(DOORX, SEAM - DOORH - 90)
            elif who == 'pyr': x, y = cam.px(PYR - 120, -560)
            else: h = hf[who][0](t); x, y = cam.px(h[0] - 220, h[1] - 120)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * 1.25); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if t < 2.4 or REL < t < CATCH + .1 or 5.2 < t < 5.7 or 7.45 < t < 7.95 or 18.4 < t < 18.75 else 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 160, 0, 95).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .45
    x = A / 255; x = np.clip(x, 0, 1) ** .8; x = x * .9 + .08; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.18; x = x * (1 + .06 * (x - .4));     # lighter, softer grade (Ashish: 'more lighter colour')
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/f{float(f):05.2f}.png', render(int(round(float(f) * FPS)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_f{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_f.txt', 'w').writelines(f"file '_f{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_f.txt -c copy out/_silent_forgot.mp4'.split(), check=True)
