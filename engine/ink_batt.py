"""INK 3: "BATTERIES NOT INCLUDED." (batteries). Christmas morning. The kid's big present - a toy robot - is dead: "It's DEAD?!"
Dad: "I GOT THIS!" He steals the 2 batteries out of Mom's TV remote (POP! - Mom clicks: "HEY!!") -> robot twitches, "Needs 2 MORE."
He pulls one out of the wall clock (the hands droop) -> "1 MORE..." He sprints across the whole house to the smoke alarm by the
kitchen (CHIRP!) and back -> the robot comes alive: BEEP-BOOP! "TA-DA!!" ...but the kid is sitting in the empty robot BOX, driving
it like a car: "Best box EVER!" The robot marches off across the room, bumps into the TV stand -> the drawer flies open: a
CLATTER of batteries pours out over the floor. Mom, deadpan: "The battery DRAWER." Dad: "...since WHEN?!"
One take. Kitchen (x -1000..-380) | arch + smoke alarm (-260) | TV stand + junk drawer (0..330) | sofa (420..820, Mom) |
wall clock (1010) | big window (1250..1550) | robot box + tree (1800 / 1960). Floor y = 0, wall seam y = -80. Rig + light: ink3.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 26.2; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1000, 2250; SC = 1.25
STAND = (0, 330); TVY = -440; SOFA = (420, 820); MOMX = 600; CLOCK = (1010, -585); ALARM = (-262, -565); WIN = (1250, -1250, 300, 820); BOXX = 1800; TREE = 1990; KARCH = -380
REMOTE0 = (705, -238); ROBX = 1335
GOT, W1, GRAB, POP, GIVE, CLICK, BACK1, LOAD1, TWITCH, CLK0, CLKG, CLUNK, BACK2, LOAD2, RUN0, ALRM, CHIRP, RUN1, LOAD3, ALIVE, WALK0, BUMP = \
    1.9, 3.4, 4.75, 5.3, 5.75, 6.0, 6.0, 7.25, 7.6, 8.9, 9.7, 10.05, 10.4, 11.25, 12.9, 14.95, 15.25, 15.6, 17.55, 18.0, 18.6, 22.1
BUBBLES = [('KID', -.3, 1.8, "It's DEAD?!", 1), ('DAD', 1.95, 3.45, 'I GOT THIS!', 1), ('MOM', 6.05, 7.55, 'HEY!!', 1), ('KID', 7.8, 9.3, 'Needs 2 MORE.', 0),
           ('KID', 11.55, 13.05, '1 MORE...', 0), ('DAD', 18.1, 19.6, 'TA-DA!!', 1), ('KID', 19.85, 21.35, 'Best box EVER!', 0),
           ('MOM', 22.8, 24.3, 'The battery DRAWER.', 0), ('DAD', 24.5, T + 2, '...since WHEN?!', 0)]
SFXW = [(POP, POP + .9, 'POP!', 'remote', -.12, 92), (CHIRP, CHIRP + 1.0, 'CHIRP!', 'alarm', .1, 88), (ALIVE, ALIVE + 1.0, 'BEEP-BOOP!', 'robot', -.08, 84), (BUMP, BUMP + 1.1, 'CLATTER!!', 'drawer', .08, 100)]
TAGS = [(-.3, 2.6, 'DEC 25, 8 AM')]
SLOW = .5
BUBBLES2 = BUBBLES
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('-', ' ').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, a + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def blend(a, b, w): return (lerp(a[0], b[0], w), lerp(a[1], b[1], w))
def win(t, a, b, d=.22): return seg(t, a - d, a) * (1 - seg(t, b, b + d))

# ============================================================ props
def batt(c, x, y, a=0, s=1.0):
    """one AA battery, centre (x, y)"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    inked(c, [(-11, -24), (11, -24), (11, 24), (-11, 24)], 'orange', 4, hard=True); rect(c, -9, -22, 18, 14, 'yellow'); box(c, -5, -31, 10, 7, 'paper', 3); c.restore()
def remote_(c, x, y, a=0):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-15, -48), (15, -48), (17, 48), (-17, 48)], 'navy', 5, k=.3)
    ell(c, 0, -30, 7, 7); fill(c, 'orange'); [(ell(c, -6 + 12 * (k % 2), -10 + 14 * (k // 2), 4, 4), fill(c, 'paper', .8)) for k in range(4)]; c.restore()
def robot(c, x, y, on=0., arm=0., walk=0., a=0., look=-1, s=1.0):
    """the toy robot standing with its feet at (x, y); a = tip angle about the feet; on 0..1 lights it up"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s * (1 if look < 0 else -1), s)
    for e in (-1, 1):
        lift = max(0, math.sin(walk * math.pi * 2 + (e > 0) * math.pi)) * 18; box(c, e * 24 - 13, -44 - lift, 26, 44, mix('navy', 'teal', .3), 5); box(c, e * 24 - 20, -12 - lift, 40, 14, 'ink', 0)
    for e in (-1, 1):                                                          # arms (the near one waves when 'arm' > 0)
        ang = .25 + (1.9 * arm if e < 0 else -.2 * arm); c.save(); c.translate(e * 62, -115); c.rotate(e * ang); box(c, -9, 0, 18, 58, 'yellow', 5); ell(c, 0, 66, 14, 12); fill(c, 'ink'); ell(c, 0, 66, 9, 7); fill(c, 'paper'); c.restore()
    box(c, -58, -150, 116, 106, 'teal', 7)                                     # chest with the battery door + dial
    box(c, -36, -132, 72, 46, mix('teal', 'navy', .35), 4); [ell(c, -20 + 20 * k, -109, 6, 6) or fill(c, ('orange', 'yellow', 'paper')[k] if on > .5 or k == 0 and on > .1 else mix('ink', 'navy', .4)) for k in range(3)]
    ln(c, [(-12, -60), (12, -60)], 6, 'ink')
    box(c, -10, -168, 20, 20, 'ink', 0)                                         # neck
    inked(c, [(-50, -250), (50, -250), (54, -168), (-54, -168)], 'paper', 7, k=.25)   # head
    for e in (-1, 1):
        ell(c, e * 22 - 6, -212, 17, 17); fill(c, 'ink'); ell(c, e * 22 - 6, -212, 11, 11); fill(c, mix(mix('ink', 'navy', .5), 'yellow', clamp(on)))
        if on > .5: ell(c, e * 22 - 9, -216, 4, 4); fill(c, (1, 1, 1), .9)
    ln(c, [(-24, -184), (14, -184)], 6, 'ink'); ln(c, [(-20, -184), (10, -184)], 2.5, 'orange' if on > .5 else 'ink')
    ln(c, [(0, -250), (6, -290)], 6); ell(c, 7, -298, 12, 12); fill(c, 'ink'); ell(c, 7, -298, 8, 8); fill(c, 'orange' if on > .1 else mix('brick', 'ink', .4))
    c.restore()
def robot_box_back(c, x):
    inked(c, [(x - 150, -200), (x + 150, -200), (x + 150, 0), (x - 150, 0)], mix('orange', 'ink', .5), 7, hard=True)
def robot_box_front(c, x, t, car=False):
    """the big open cardboard box: 'BATTERIES NOT INCLUDED' on the side; becomes a car once the kid sits in it"""
    inked(c, [(x - 150, -190), (x + 150, -190), (x + 154, 0), (x - 154, 0)], mix('orange', 'paper', .45), 7, hard=True)
    for e in (-1, 1): inked(c, [(x + e * 150, -190), (x + e * 150 + e * 70, -250), (x + e * 150 + e * 60, -200)], mix('orange', 'paper', .55), 6, hard=True)
    c.save(); c.translate(x, -105); c.rotate(-.03); box(c, -122, -58, 244, 92, 'paper', 5); c.select_font_face('Anton'); c.set_source_rgb(*C['ink'])
    for k, s_ in enumerate(('BATTERIES', 'NOT INCLUDED')): c.set_font_size(38 - 8 * k); e = c.text_extents(s_); c.move_to(-e.width / 2 - e.x_bearing, -16 + 40 * k); c.show_text(s_)
    c.restore(); robot_icon = (x - 110, -160)
    if car:                                                                    # crayon wheels + a headlight + speed lines
        for e in (-1, 1): ell(c, x + e * 95, -6, 40, 40); fill(c, 'ink'); ell(c, x + e * 95, -6, 16, 16); fill(c, 'yellow')
        ell(c, x - 140, -60, 18, 18); fill(c, 'ink'); ell(c, x - 140, -60, 12, 12); fill(c, 'yellow')
        for k in range(3): ln(c, [(x + 170, -150 + 45 * k), (x + 225 + 15 * math.sin(t * 9 + k), -150 + 45 * k)], 6, 'ink', .7)

# ============================================================ the painted world (static)
def tree_body(c, x):
    for m in range(4):
        b = -50 - 175 * m; q = 270 - 55 * m; P = [(x - q, b), (x - q * .55, b - 90), (x - q * .2, b - 250), (x, b - 300), (x + q * .2, b - 250), (x + q * .55, b - 90), (x + q, b)]; inked(c, P, mix('teal', 'ink', .25 + .06 * m), 8, k=.45)
        c.new_path(); c.move_to(x - q * .9, b - 40); c.curve_to(x - q * .3, b + 10, x + q * .3, b - 30, x + q * .9, b - 110); stroke(c, 10); c.new_path(); c.move_to(x - q * .9, b - 40); c.curve_to(x - q * .3, b + 10, x + q * .3, b - 30, x + q * .9, b - 110); stroke(c, 5, 'paper')
    for k, (u, y) in enumerate(((-170, -150), (140, -190), (-80, -360), (100, -430), (-120, -560), (40, -600), (-40, -760), (70, -330))):
        ell(c, x + u, y, 22, 22); fill(c, 'ink'); ell(c, x + u, y, 17, 17); fill(c, ('orange', 'yellow', 'brick')[k % 3])
    c.save(); c.translate(x, -830); star5_(c, 0, 0, 62, 'ink'); star5_(c, 0, 0, 50, 'yellow'); c.restore()
    box(c, x - 50, -60, 100, 60, mix('brick', 'ink', .2), 6)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- living room wall: pale mint with a small cream diamond pattern, yellow picture rail, cream wainscot
    vgrad(c, KARCH, TOP - 60, X1 - KARCH, SEAM - TOP + 60, mix(mix('teal', 'paper', .78), (1, 1, 1), .25), mix(mix('teal', 'paper', .7), 'yellow', .06))
    for j in range(16):
        for i in range(30): x = KARCH + 30 + 100 * i + 50 * (j % 2); y = TOP - 20 + 100 * j; poly(c, [(x, y - 12), (x + 9, y), (x, y + 12), (x - 9, y)]); fill(c, (1, 1, 1), .45)
    box(c, KARCH, -1420, X1 - KARCH, 26, mix('yellow', 'orange', .3), 6)
    rect(c, KARCH, -430, X1 - KARCH, 350, mix('paper', (1, 1, 1), .3)); [box(c, x, -395, 180, 270, mix('paper', 'yellow', .12), 4) for x in range(KARCH + 40, X1, 220)]
    ln(c, [(KARCH, -430), (X1, -430)], 12); ln(c, [(KARCH, -434), (X1, -434)], 6, 'yellow')
    # ---- kitchen (left): warm yellow tiles, upper cabinets, fridge, snowy window, counter with drawers
    vgrad(c, X0, TOP - 60, KARCH - X0, SEAM - TOP + 60, mix('yellow', 'paper', .62), mix('yellow', 'paper', .5))
    for j in range(8):
        for i in range(8): box(c, -930 + 70 * i, -760 + 60 * j, 70, 60, mix('paper', (1, 1, 1), .35 if (i + j) % 2 else .15), 2)
    x, y, ww, wh = -790, -1250, 300, 330; box(c, x - 24, y - 24, ww + 48, wh + 48, 'paper', 7); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .55), (1, 1, 1), .25), mix((1, 1, 1), 'teal', .08))
    c.save(); c.rectangle(x, y, ww, wh); c.clip(); smooth(c, [(x - 40, y + wh + 10), (x + 80, y + wh - 90), (x + 220, y + wh - 60), (x + ww + 60, y + wh + 10)], k=.6); fill(c, (.98, .99, 1)); c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper')
    for k in range(4): box(c, -960 + 140 * k, -1480 + (k == 1) * 0, 130, 200, mix('teal', 'paper', .35), 6) if k != 1 and k != 2 else None
    box(c, -995, -1100, 170, 1020, mix('teal', 'paper', .25), 8); ln(c, [(-995, -780), (-825, -780)], 7); [box(c, -965 + 40 * k, -1000 + 60 * (k % 2), 50, 40, ('orange', 'yellow', 'paper')[k], 4) for k in range(3)]; box(c, -850, -950, 14, 120, 'paper', 4); box(c, -850, -690, 14, 120, 'paper', 4)
    box(c, -830, -330, 450, 260, mix('orange', 'brick', .35), 7); box(c, -845, -350, 480, 34, mix('paper', (1, 1, 1), .3), 6)
    for k in range(3): box(c, -810 + 145 * k, -290, 125, 80, mix('orange', 'paper', .35), 5); ell(c, -747 + 145 * k, -255, 8, 8); fill(c, 'ink')
    box(c, -700, -440, 90, 90, 'brick', 6); box(c, -580, -420, 70, 70, 'paper', 6); ln(c, [(-545, -420), (-545, -470)], 7)   # cookie tin + mug
    # ---- the arch between kitchen and living room + the smoke alarm on the wall
    box(c, KARCH - 40, TOP - 60, 70, SEAM - TOP + 60, mix('brick', 'paper', .45), 7)
    # ---- TV stand with the junk drawer (drawer + TV picture are live)
    a, b = STAND; box(c, a, -230, b - a, 230, mix('brick', 'ink', .15), 8); box(c, a - 15, -250, b - a + 30, 26, mix('brick', 'orange', .3), 6)
    for x_ in (a + 10, b - 40): box(c, x_, -12, 30, 12, 'ink', 0)
    box(c, (a + b) / 2 - 22, TVY + 200, 44, 30, 'ink', 4); box(c, (a + b) / 2 - 90, TVY + 220, 180, 14, 'ink', 4)
    # pictures + shelf
    for k, (px, py, pw, ph, cl) in enumerate(((200, -1050, 170, 130, 'orange'), (760, -1120, 140, 180, 'teal'), (560, -1000, 110, 110, 'yellow'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        if k == 0: [ell(c, px - 40 + 40 * i, py + 20, 22, 22 + 12 * i) or fill(c, 'ink', .8) for i in range(3)]
        elif k == 1: smooth(c, [(px - 70, py + 90), (px - 20, py - 30), (px + 30, py + 10), (px + 70, py + 90)], k=.5); fill(c, 'paper')
        else: star5_(c, px, py, 38, 'orange')
    # ---- the sofa (back + seat; the front panel is drawn over Mom)
    a, b = SOFA; inked(c, [(a + 10, -150), (a + 30, -430), (b - 30, -430), (b - 10, -150)], mix('orange', 'brick', .25), 8, k=.3)
    for k in range(3): box(c, a + 40 + 120 * k, -410, 110, 230, mix('orange', 'paper', .2), 6)
    box(c, a + 20, -180, b - a - 40, 70, mix('orange', 'brick', .15), 7)
    box(c, a + 200, -330, 90, 90, 'teal', 6); poly(c, [(a + 245, -320), (a + 280, -285), (a + 245, -250), (a + 210, -285)]); fill(c, 'yellow')   # cushion
    # ---- wall clock (hands are live) + the big window
    x, y = CLOCK; ell(c, x, y, 82, 82); fill(c, 'ink'); ell(c, x, y, 74, 74); fill(c, 'yellow'); ell(c, x, y, 60, 60); fill(c, 'ink'); ell(c, x, y, 54, 54); fill(c, (1, .98, .93))
    for k in range(12): q = k * math.pi / 6; ln(c, [(x + 42 * math.sin(q), y - 42 * math.cos(q)), (x + 50 * math.sin(q), y - 50 * math.cos(q))], 6 if k % 3 == 0 else 3)
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, 'paper', 8); vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .5), (1, 1, 1), .25), mix((1, 1, 1), 'yellow', .1))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k, (hx_, hy_) in enumerate(((x - 40, y + wh - 230), (x + 200, y + wh - 170))): smooth(c, [(hx_ - 220, y + wh + 20), (hx_ - 60, hy_), (hx_ + 120, hy_ + 20), (hx_ + 280, y + wh + 20)], k=.6); fill(c, mix((.97, .98, 1), 'teal', .1 * k))
    for px_, q in ((x + 60, 150), (x + 230, 110)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 120 - q * .55 * m), (px_, y + wh - 120 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 120 - q * .55 * m)]), fill(c, mix('teal', 'ink', .25))) for m in range(3)]
    c.restore(); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, 'paper'); ln(c, [(x, y + wh * .4), (x + ww, y + wh * .4)], 12); ln(c, [(x, y + wh * .4), (x + ww, y + wh * .4)], 6, 'paper')
    for e, x_ in ((-1, x - 30), (1, x + ww + 30)): inked(c, [(x_ - 45 * (e < 0) - 10, y - 50), (x_ + 45 * (e > 0) + 10, y - 50), (x_ + e * 18 + 26 * (e > 0), y + wh + 40), (x_ - 64 * (e < 0) + e * 10, y + wh + 50)], 'brick', 6, k=.25)
    box(c, x - 60, y - 60, ww + 120, 24, mix('yellow', 'orange', .3), 6); box(c, x - 46, y + wh + 18, ww + 92, 28, 'paper', 7)
    # ---- the tree (behind the robot box) + wrapping paper mess on the floor
    tree_body(c, TREE)
    # ---- floor: kitchen checker tiles | warm planks + a big striped rug
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .55), mix('orange', 'paper', .42)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(KARCH, ys[j]), (X1, ys[j])], 3, 'ink', .28)
        for i in range(-1, 14): x_ = KARCH + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .22)
    c.save(); c.rectangle(X0, SEAM, KARCH - X0, 700); c.clip()
    for j in range(10):
        for i in range(-2, 14): x_ = X0 + 90 * i - 30 * j; poly(c, [(x_, ys[j]), (x_ + 90, ys[j]), (x_ + 60, ys[j + 1]), (x_ - 30, ys[j + 1])]); fill(c, mix('paper', 'teal', .3) if (i + j) % 2 else mix('paper', (1, 1, 1), .4))
    [ln(c, [(X0 - 200, ys[j]), (KARCH, ys[j])], 2, 'ink', .2) for j in range(10)]; c.restore()
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    poly(c, [(120, 20), (1180, 20), (1260, 140), (60, 140)]); fill(c, 'ink'); poly(c, [(130, 26), (1170, 26), (1245, 132), (72, 132)]); fill(c, mix('yellow', 'paper', .5))
    for k in range(5): ln(c, [(150 + 10 * k, 40 + 22 * k), (1180 + 15 * k, 40 + 22 * k)], 5, 'orange', .5)
    for gx, gy, gr, cl in ((1630, 30, -.3, 'brick'), (2120, 20, .4, 'teal'), (1550, 60, .2, 'yellow')): c.save(); c.translate(gx, gy); c.rotate(gr); smooth(c, [(-60, 0), (-30, -30), (20, -20), (60, 5), (10, 25)], k=.5); fill(c, 'ink'); smooth(c, [(-52, 0), (-28, -24), (18, -15), (52, 3), (8, 18)], k=.5); fill(c, cl); c.restore()
    ell(c, TREE, 4, 300, 16); fill(c, 'ink', .14)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft daylight base, the window, the kitchen window, the tree
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, 1.0, .99)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(WIN[0] + WIN[2] / 2, -700, 650, 800, .16, (1, .95, .8)); pool(-640, -900, 500, 600, .12, (1, .95, .85)); pool(TREE, -450, 330, 480, .12, (1, .85, .5)); pool(165, -330, 300, 200, .08, (.8, .95, 1))
    L *= (1 - .08 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .14 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_batt.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
DKEYS = [(0, 1180), (W1, 1180), (GRAB - .15, 870), (BACK1, 870), (LOAD1 - .2, 1228), (CLK0, 1228), (CLKG - .15, 1080), (CLUNK + .2, 1080), (LOAD2 - .15, 1228), (RUN0, 1228),
         (ALRM - .1, -150), (RUN1, -150), (LOAD3 - .1, 1225), (21.2, 1225), (22.7, 905), (T, 905)]
def dad_x(t): return glide(t, DKEYS)
def dad_y(t): return 0
KIN = 14.55
def kid_x(t): return glide(t, [(0, 1430), (13.5, 1430), (14.2, 1745), (KIN - .02, 1745), (KIN + .35, BOXX), (T, BOXX)])
def kid_y(t):
    if KIN < t < KIN + .35: return -150 * math.sin(math.pi * seg(t, KIN, KIN + .35)) + 0 * seg(t, KIN, KIN + .35)
    return 0
def mom_x(t): return MOMX
def mom_y(t): return 0
def sprinting(t): return RUN0 + .1 < t < ALRM - .2 or RUN1 + .1 < t < LOAD3 - .3
WD, WK, WM = Walker(dad_x, T, DAD['cyc'] * .85), Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc'])
SIT = dict(crouch=.34, lean=.1, fw=8, flx=-95, frx=-110)
L_, R_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1)
DK = Track({**BASE, 'yaw': .5, 'px': 1, 'py': .2, 'open': 1.15, 'brow': .3, 'bh': .5, 'ms': .4, 'mw': .34, 'lean': -.04, 'lx': -60, 'ly': 60, 'rx': 60, 'ry': 60, 'lg': .6, 'rg': .6}, [
    (GOT - .1, dict(lean=-.1, rx=120, ry=-170, rg=.1, open=1.3, brow=.5, bh=.8, ms=.7, mw=.38, py=-.2), .2),           # thumb up: I GOT THIS!
    (W1 - .2, dict(**L_, lean=.05, rx=60, ry=60, rg=.6, open=1.0, ms=.5, py=0), .3),
    (GRAB - .3, dict(lean=.12, open=1.1, brow=.2, py=.4, ms=.6), .25), (POP, dict(open=1.35, brow=.6, bh=1, ms=.8), .12),
    (BACK1 + .1, dict(**R_, lean=.06, open=1.0, ms=.6, py=0, brow=.3), .3), (CLICK + .3, dict(yaw=-.2, px=-.6, py=-.1, open=1.25, brow=.4, bh=.8, ms=-.3), .2),
    (BACK1 + .7, dict(**R_, open=1.05, ms=.5), .3), (LOAD1, dict(lean=.1, open=1.1, ms=.6, py=.5), .25),
    (TWITCH + .05, dict(lean=-.02, open=1.3, brow=.5, bh=.8, ms=.7, py=0), .15), (8.0, dict(open=.8, brow=-.4, bh=0, ms=-.3, py=.2), .3),
    (8.55, dict(yaw=-.4, px=-.8, py=-.7, open=1.2, brow=.5, bh=.7, ms=.3), .25), (CLK0 + .1, dict(**L_, py=-.6, open=1.1, ms=.5), .3),
    (CLKG - .2, dict(lean=-.12, py=-1, open=1.2, brow=.3, ms=.4), .25), (CLUNK + .2, dict(**R_, lean=.04, py=0, open=1.15, ms=.7, brow=.4, bh=.6), .3),
    (LOAD2, dict(lean=.1, py=.5, open=1.1, ms=.5), .25), (11.9, dict(open=.8, brow=-.3, ms=-.1, py=.2, lean=0), .3),
    (12.45, dict(yaw=-.3, px=-.9, py=-.4, open=1.35, brow=.7, bh=1, ms=.3, mw=.38), .2),                          # the idea: the alarm!
    (RUN0, dict(**L_, lean=-.22, open=1.25, brow=.6, bh=.8, ms=.6, py=0), .2), (ALRM - .35, dict(lean=-.06, py=-.9, open=1.15, ms=.4), .25),
    (CHIRP, dict(open=1.4, brow=.7, bh=1, ms=-.2, mo=.2, lean=.06), .1), (CHIRP + .25, dict(mo=0, ms=.7, open=1.15), .2),
    (RUN1, dict(**R_, lean=.22, py=0, open=1.2, ms=.7, brow=.5), .2), (LOAD3 - .4, dict(lean=.35, crouch=.22, py=.8, open=1.1, ms=.6), .3),
    (ALIVE, dict(lean=-.08, crouch=0, py=-.3, open=1.35, brow=.7, bh=1, ms=.95, mw=.4, lx=-130, ly=-180, rx=130, ry=-180, lg=.1, rg=.1), .2),   # TA-DA!!
    (19.55, dict(lx=-60, ly=60, rx=60, ry=60, lg=.6, rg=.6, py=0, ms=.6, open=1.1), .3),
    (19.75, dict(yaw=.9, px=1, py=0, open=1.3, brow=.4, bh=.6, ms=-.3, mw=.3), .25), (20.6, dict(open=.75, brow=-.5, bh=0, ms=-.5), .3),
    (21.0, dict(**L_, py=.1, open=1.0, ms=-.2, brow=-.1), .3), (BUMP, dict(open=1.4, brow=.7, bh=1, ms=-.4, mo=.25, lean=-.08), .12), (BUMP + .5, dict(mo=0, open=1.15, ms=-.3), .3),
    (22.85, dict(yaw=-.4, px=-1, py=0, open=1.0, brow=.2, bh=.4, ms=-.2), .3), (24.4, dict(yaw=-.55, px=-1, py=-.1, open=1.3, brow=.6, bh=.9, ms=-.4, mw=.3, lx=-120, ly=-20, rx=110, ry=-10, lg=.1, rg=.1), .25)])
KK = Track({**BASE, 'yaw': -.6, 'px': -1, 'py': 0, 'open': 1.3, 'ms': -.4, 'mw': .34, 'brow': .5, 'bh': .9, 'lx': -70, 'ly': -20, 'rx': -60, 'ry': -30, 'lg': .9, 'rg': .9, 'lean': -.04}, [
    (1.7, dict(open=1.0, ms=-.2, brow=.1, bh=.4), .3), (GOT + .1, dict(yaw=-.7, py=-.3, open=1.2, ms=.4, brow=.4), .3), (3.6, dict(py=0, open=.95, ms=.1), .3),
    (TWITCH, dict(open=1.4, ms=.7, brow=.6, bh=.9, py=-.4), .15), (7.9, dict(open=.9, ms=-.3, brow=-.3, bh=.1, py=0), .3),
    (11.5, dict(open=1.1, ms=.2, brow=.2, bh=.4, py=-.2), .2), (12.6, dict(yaw=-.9, py=.3), .3),
    (13.05, dict(crouch=.3, lean=-.25, py=.8), .3), (13.4, dict(yaw=.8, px=1, py=0, crouch=0, lean=0, lx=-50, ly=80, rx=50, ry=80, lg=.5, rg=.5, open=1.25, ms=.6, brow=.5, bh=.7), .3),
    (KIN + .3, dict(crouch=.42, lean=-.08, yaw=-.5, px=-1, lx=-120, ly=40, rx=-80, ry=30, lg=.9, rg=.9, open=1.2, ms=.8, mw=.38, brow=.4, bh=.6), .25),
    (19.6, dict(yaw=-.2, px=-.6, py=-.2), .3), (21.5, dict(yaw=-.6, px=-1), .4)])
MK = Track({**BASE, **SIT, **L_, 'py': .1, 'open': .8, 'ms': .25, 'brow': -.1, 'bh': .2, 'lx': 50, 'ly': 70, 'rx': 80, 'ry': 60, 'lg': .9, 'rg': .9}, [
    (GRAB, dict(yaw=.5, px=1, py=.3, open=1.15, brow=.3, bh=.6, ms=-.1), .25), (GIVE + .05, dict(**L_, open=.9, ms=.1), .3),
    (CLICK + .1, dict(open=1.3, brow=-.8, bh=0, ms=-.6, mw=.38, yaw=.6, px=1, py=0), .2), (8.0, dict(**L_, open=.8, ms=.1, brow=-.2), .4),
    (BUMP, dict(yaw=-.3, px=-1, py=.8, open=1.3, brow=.5, bh=.8, ms=-.3), .15), (22.75, dict(yaw=.6, px=1, py=0, open=.6, brow=-.5, bh=.1, ms=-.1, mw=.28), .3),
    (24.6, dict(open=.5, ms=.35, brow=-.2), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD)
    if sprinting(t): p['lean'] += .1 * (1 if dad_x(t + .05) > dad_x(t) else -1); p['lx'] += 60 * math.sin(t * 14); p['rx'] -= 60 * math.sin(t * 14); p['ly'] = 30; p['ry'] = 30
    if CLKG - .3 < t < CLUNK + .2 or ALRM - .3 < t < CHIRP + .15: p['dy'] -= 16 * seg(t, CLKG - .3 if t < 12 else ALRM - .3, (CLKG if t < 12 else ALRM))   # tiptoe
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if t < 1.5: p['dy'] -= 6 * abs(math.sin(t * 13))                          # shaking the robot
    if t > KIN + .35: p['dy'] += 4 * math.sin(t * 9); p['tilt'] = .05 * math.sin(t * 4.5)   # VROOM VROOM
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM); p['dy'] += 2 * math.sin(t * 2.1); return p, ft
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def kid_off(t): return -32 if t > KIN + .3 else 0
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), dad_y(t))['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t) + kid_off(t))['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), mom_y(t))['head']

# ---- props over time
def robot_state(t):
    """feet x, y, tip angle, on, arm, walk phase"""
    if t < 12.95:
        sh = 9 * math.sin(t * 26) * (t < 1.5); tw = .4 * math.sin(math.pi * seg(t, TWITCH, TWITCH + .3)) + .3 * math.sin(math.pi * seg(t, LOAD2 + .3, LOAD2 + .6))
        return ROBX + sh, -105 + 10 * math.sin(t * 2), 0, .25 * win(t, TWITCH, TWITCH + .4, .05) + .3 * win(t, LOAD2 + .3, LOAD2 + .9, .05), tw, 0
    if t < 13.4: u = seg(t, 12.95, 13.4); return ROBX, lerp(-105, 0, u), 0, 0, 0, 0
    if t < WALK0: on = seg(t, ALIVE, ALIVE + .1); return ROBX, -14 * abs(math.sin(math.pi * seg(t, ALIVE, ALIVE + .3))), 0, on, .6 * math.sin(math.pi * seg(t, ALIVE, ALIVE + .5)), 0
    if t < BUMP: x = lerp(ROBX, STAND[1] + 52, ease(clamp((t - WALK0) / (BUMP - WALK0)) * .85 + (t - WALK0) / (BUMP - WALK0) * .15)); return x, -6 * abs(math.sin((t - WALK0) * 2 * math.pi)), .06 * math.sin((t - WALK0) * 2 * math.pi), 1, .3 * math.sin(t * 6), (t - WALK0) * 1.0
    u = spring(t - BUMP, .35, .55); return STAND[1] + 52 + 40 * min(1, u), 0, 1.45 * min(1.08, u), 1, .4 * math.sin(t * 7), (t - BUMP) * 1.4
def robot_hands(t):
    x, y = robot_state(t)[:2]; return (x - 66, y - 118), (x + 66, y - 118)
def remote_state(t):
    """remote centre x, y, angle"""
    if t < GRAB: return REMOTE0[0], REMOTE0[1] + 2 * math.sin(t * 2.1), .3
    if t < GIVE: u = seg(t, GRAB, GRAB + .25); return lerp(REMOTE0[0], 790, u), lerp(REMOTE0[1], -330, u), lerp(.3, -.25, u)
    if t < CLICK: u = seg(t, GIVE, GIVE + .25); return lerp(790, 560, u), lerp(-330, -215, u), lerp(-.25, -1.2, u)
    return 560 - 6 * math.sin(math.pi * seg(t, CLICK, CLICK + .15)) - 6 * math.sin(math.pi * seg(t, CLICK + .3, CLICK + .45)), -215, -1.2
def dad_holds(t):
    """batteries Dad carries (count)"""
    if POP + .25 < t < LOAD1 + .15: return 2
    if CLUNK < t < LOAD2 + .15 or CHIRP < t < LOAD3 + .2: return 1
    return 0
def dad_hold(t):
    p, _ = dad_p(t); nl, nr = hands_world(DAD, p, dad_x(t), dad_y(t)); out = {}
    def pin(k, tgt, a, b, d=.22):
        w = win(t, a, b, d)
        if w > 0: out[k] = blend(nl if k == 'l' else nr, tgt, w)
    rm = remote_state(t); pin('l', (rm[0] - 6, rm[1] + 20), GRAB, GIVE, .2); pin('r', (rm[0] + 26, rm[1] - 14), GRAB + .1, POP + .2, .15)
    for a, b in ((LOAD1, TWITCH - .05), (LOAD2, LOAD2 + .35)): l, r = robot_hands(t); pin('l', (l[0] - 6, l[1] + 12), a, b, .2); pin('r', (l[0] + 30, l[1] - 70), a, b, .2)
    pin('l', (CLOCK[0] + 22, CLOCK[1] + 30), CLKG, CLUNK, .25); pin('l', (ALARM[0] + 18, ALARM[1] + 22), ALRM, CHIRP, .25)
    x, y = robot_state(t)[:2]; pin('l', (x - 40, y - 140), LOAD3, ALIVE, .25); pin('r', (x + 10, y - 220), LOAD3, ALIVE, .25)
    return out
def kid_hold(t):
    p, _ = kid_p(t); nl, nr = hands_world(KID, p, kid_x(t), kid_y(t)); l, r = robot_hands(t); w = 1 - seg(t, 13.3, 13.5); out = {}
    if w > 0: out = {'l': blend(nl, l, w), 'r': blend(nr, r, w)}
    if t > KIN + .3: x = kid_x(t) - 105; out = {'l': (x, -175 + 3 * math.sin(t * 9)), 'r': (x + 20, -215 + 3 * math.sin(t * 9))}
    return out
def mom_hold(t):
    p, _ = mom_p(t); nl, nr = hands_world(MOM, p, mom_x(t), mom_y(t)); rm = remote_state(t); w = 1 - win(t, GRAB + .2, GIVE + .05, .2); return {'r': blend(nr, (rm[0] + 4, rm[1] + 28), w)}
NSP = 34
SPILL = [(random.Random(k).uniform(120, 860) * (1 if k % 5 else .4) + (0 if k % 5 else 160), random.Random(k + 99).uniform(-30, 75), random.Random(k + 7).uniform(.35, .8), random.Random(k + 3).uniform(150, 420), random.Random(k + 5).uniform(-3, 3), BUMP + .05 + .02 * k) for k in range(NSP)]
def spill_pos(t, k):
    ex, ey, d, hgt, rot, t0 = SPILL[k]
    if t < t0: return None
    x, y, u = arc(t, t0, t0 + d, (165, -110), (ex, ey), hgt); bounce = 18 * math.sin(math.pi * clamp((t - t0 - d) / .18)) if t0 + d < t < t0 + d + .18 else 0
    return x, y - bounce, rot * u + (1.57 if u >= 1 else 0) * (k % 3 == 0)

# ============================================================ camera
CAMX = [(0, 1340), (W1, 1270), (GRAB - .2, 790), (CLICK + .4, 760), (LOAD1 - .2, 1290), (CLK0, 1280), (CLKG, 1190), (CLUNK + .4, 1200), (LOAD2, 1290), (RUN0, 1290), (13.5, 1150),
        (ALRM - .25, -110), (RUN1 + .1, -100), (16.4, 420), (LOAD3 - .1, 1190), (ALIVE, 1200), (19.55, 1200), (20.0, 1560), (21.2, 1560), (BUMP, 530), (23.5, 520), (T, 540)]
CAMZ = [(0, 1.14), (W1, 1.12), (GRAB - .2, 1.16), (CLICK + .4, 1.18), (LOAD1 - .2, 1.15), (CLK0, 1.14), (CLKG, 1.1), (LOAD2, 1.16), (RUN0, 1.14), (13.5, 1.08), (ALRM - .25, 1.12),
        (RUN1 + .1, 1.12), (16.4, 1.04), (LOAD3, 1.16), (ALIVE, 1.22), (19.55, 1.2), (20.0, 1.14), (21.2, 1.14), (BUMP, 1.02), (23.5, 1.06), (T, 1.1)]
HITS = ((POP, .1), (CHIRP, .12), (ALIVE, .15), (BUMP, .35), (BUMP + .35, .25))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def tv_live(c, t):
    a, b = STAND; x, y, w, h = a + 15, TVY, b - a - 30, 200; box(c, x - 12, y - 12, w + 24, h + 24, 'ink', 0); vgrad(c, x, y, w, h, mix(mix('teal', 'paper', .45), (1, 1, 1), .2), mix('teal', 'paper', .6))
    c.save(); c.rectangle(x, y, w, h); c.clip(); smooth(c, [(x - 40, y + h + 10), (x + 70, y + h - 70), (x + 190, y + h - 40), (x + w + 40, y + h + 10)], k=.6); fill(c, (.98, .99, 1))
    sx = x + 60 + ((t * 60) % (w + 120)) - 60; sy = y + h - 75 + 30 * ((t * 60) % (w + 120)) / (w + 120); box(c, sx - 22, sy - 10, 44, 10, 'brick', 3); ell(c, sx, sy - 26, 12, 12); fill(c, 'orange')
    for k in range(14): r = random.Random(k); px = x + (r.uniform(0, w) + 15 * math.sin(t + k)) % w; py = y + (r.uniform(0, h) + t * 50) % h; ell(c, px, py, 3, 3); fill(c, (1, 1, 1), .9)
    c.restore(); ell(c, x + w - 14, y + h + 6, 4, 4); fill(c, 'orange')
def window_snow(c, t):
    x, y, ww, wh = WIN
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k in range(26): r = random.Random(k); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (40 + 30 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
    c.restore()
    x, y, ww, wh = -790, -1250, 300, 330; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k in range(12): r = random.Random(k + 50); px = x + (r.uniform(0, ww) + 20 * math.sin(t + k)) % ww; py = y + (r.uniform(0, wh) + t * 45) % wh; ell(c, px, py, 4, 4); fill(c, (1, 1, 1), .95)
    c.restore()
def clock_live(c, t):
    x, y = CLOCK
    if t < CLUNK: am = (2 + t * .2) / 60 * 2 * math.pi; ah = (8 + (2 + t * .2) / 60) / 12 * 2 * math.pi
    else: u = spring(t - CLUNK, .5, .35); am = lerp((2 + CLUNK * .2) / 60 * 2 * math.pi, math.pi, u); ah = lerp((8 + (2 + CLUNK * .2) / 60) / 12 * 2 * math.pi, math.pi + .08, u)
    ln(c, [(x, y), (x + 28 * math.sin(ah), y - 28 * math.cos(ah))], 8); ln(c, [(x, y), (x + 44 * math.sin(am), y - 44 * math.cos(am))], 5, 'brick'); ell(c, x, y, 7, 7); fill(c, 'ink')
def alarm_live(c, t):
    x, y = ALARM; ell(c, x, y, 52, 52); fill(c, 'ink'); ell(c, x, y, 45, 45); fill(c, (1, .99, .95)); ell(c, x, y, 26, 26); stroke(c, 4, 'ink', .4)
    for k in range(6): q = k * math.pi / 3; ell(c, x + 35 * math.cos(q), y + 35 * math.sin(q), 3, 3); fill(c, 'ink', .5)
    on = (t < CHIRP) and ((t % 1.6) < .15); ell(c, x + 14, y - 12, 6, 6); fill(c, 'orange' if on else mix('ink', 'paper', .5))
    if t > CHIRP: u = seg(t, CHIRP, CHIRP + .2); c.save(); c.translate(x - 40, y + 30); c.rotate(.9 * u); box(c, 0, -8, 50, 16, 'paper', 4); c.restore()
def drawer_live(c, t):
    a, b = STAND; u = spring(t - BUMP, .18, .45) if t > BUMP else 0; dy = 34 * u; sx = 1 + .12 * u
    if u > .05:                                                                # the open drawer: full of batteries
        box(c, (a + b) / 2 - 130 * sx, -150 + dy - 20 * u, 260 * sx, 40 * u + 6, mix('ink', 'brick', .3), 5)
        for k in range(14): batt(c, (a + b) / 2 - 110 * sx + 17 * k * sx, -150 + dy - 16 * u, 1.57 + .3 * math.sin(k), .8)
    box(c, (a + b) / 2 - 130 * sx, -150 + dy, 260 * sx, 90, mix('brick', 'orange', .25), 6); ell(c, (a + b) / 2, -105 + dy, 13, 13); fill(c, 'ink'); ell(c, (a + b) / 2, -105 + dy, 8, 8); fill(c, 'yellow')
def sofa_front(c):
    a, b = SOFA; col_ = mix('orange', 'brick', .35)
    inked(c, [(a - 5, -40), (a - 15, -260), (a + 25, -300), (a + 70, -270), (a + 70, -170), (b - 70, -170), (b - 70, -270), (b - 25, -300), (b + 15, -260), (b + 5, -40)], col_, 8, k=.25)
    for e in (a + 30, b - 30): ell(c, e, -268, 40, 28); fill(c, 'ink'); ell(c, e, -268, 32, 20); fill(c, mix(col_, 'paper', .25))
    for k in range(4): ln(c, [(a + 110 + 80 * k, -150), (a + 125 + 80 * k, -60)], 4, mix(col_, 'paper', .3), .6)
    for x in (a + 10, b - 30): box(c, x, -42, 22, 42, mix('ink', 'brick', .3), 5)

# ============================================================ effects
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
    rays(GOT, d[0], d[1] - 20, 100, 160, 7); rays(CLICK + .05, m[0], m[1] - 20, 90, 150, 7, 'paper'); rays(TWITCH, k[0], k[1] - 20, 90, 150, 7)
    rays(12.45, d[0], d[1] - 20, 100, 170, 9); rays(ALIVE + .05, d[0], d[1] - 20, 110, 180, 9); rays(BUMP + .05, d[0], d[1] - 20, 100, 160, 7, 'paper')
    dust(BUMP, STAND[1] + 60, -10, 8, .6); dust(BUMP + 1.4, STAND[1] + 140, -10, 5, .45); dust(ALRM - .05, -150, -10, 6, .5); dust(LOAD3 - .4, 1225, -10, 5, .5)
    if sprinting(t):                                                           # speed lines behind the running Dad
        dx = dad_x(t); dr = 1 if dad_x(t + .05) > dx else -1
        for j in range(4): y = -440 + 90 * j; ln(c, [(dx - dr * (170 + 30 * j), y), (dx - dr * (330 + 40 * j + 30 * math.sin(t * 20 + j)), y)], 7, 'ink', .55)
    rs = robot_state(t)
    if ALIVE < t < ALIVE + .6:                                                 # the robot lights up: little sparks
        u = seg(t, ALIVE, ALIVE + .6)
        for j in range(8): a = j * math.pi / 4; ln(c, [(rs[0] + (60 + 60 * u) * math.cos(a), rs[1] - 160 + (60 + 60 * u) * math.sin(a)), (rs[0] + (90 + 110 * u) * math.cos(a), rs[1] - 160 + (90 + 110 * u) * math.sin(a))], 9 * (1 - u) + 2, 'yellow')
    if CLUNK < t < CLUNK + .4: x, y = CLOCK; [ln(c, [(x - 100 - 14 * j, y + 40 * j - 40), (x - 130 - 14 * j, y + 40 * j - 46)], 6, 'ink', .8) for j in range(3)]
    if CHIRP < t < CHIRP + .6:                                                 # chirp waves from the alarm
        u = seg(t, CHIRP, CHIRP + .6)
        for j in range(3): c.new_path(); c.arc(ALARM[0], ALARM[1], 70 + 40 * j + 50 * u, -1.0, 1.0); stroke(c, 6 * (1 - u) + 1, 'ink', .8 * (1 - u))

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    for j in range(10): on = .5 + .5 * math.sin(t * 2.4 + j * 2.1); glow(out, cam, TREE + (j % 5 - 2) * 90 * (1 - j / 14), -150 - 70 * j, 36, ('yellow', 'orange', 'paper')[j % 3], .1 + .25 * on)
    glow(out, cam, TREE, -830, 150, 'yellow', .22 + .05 * math.sin(t * 4)); glow(out, cam, sum(STAND) / 2, TVY + 100, 230, (.8, .95, 1), .18 + .03 * math.sin(t * 5))
    lay(lambda c: tv_live(c, t), STAND[0] - 20, TVY - 30, STAND[1] + 20, TVY + 230, rim=0, shade=0, lit=1)
    lay(lambda c: window_snow(c, t), -800, WIN[1], WIN[0] + WIN[2] + 10, WIN[1] + WIN[3], rim=0, shade=0, lit=1)
    lay(lambda c: clock_live(c, t), CLOCK[0] - 60, CLOCK[1] - 60, CLOCK[0] + 60, CLOCK[1] + 60, rim=0, shade=0, lit=1)
    lay(lambda c: alarm_live(c, t), ALARM[0] - 120, ALARM[1] - 70, ALARM[0] + 70, ALARM[1] + 120, rim=.15, shade=.1, lit=1)
    lay(lambda c: drawer_live(c, t), STAND[0] - 40, -240, STAND[1] + 40, 0, **prop)
    # ---- Mom on the sofa (+ the remote) and the sofa front over her legs
    mp, mf = mom_p(t)
    def mom_layer(c):
        rm = remote_state(t)
        def mid(c_):
            if t < GRAB or t > GIVE: remote_(c_, *rm)
        draw_char(c, MOM, mp, mom_x(t), mom_y(t), mf, lag(MOM, mom_p, mom_x, mom_y, t), hold=mom_hold(t), mid=mid); sofa_front(c)
    lay(mom_layer, SOFA[0] - 60, -820, SOFA[1] + 60, 20, **prop)
    # ---- the robot box (back), the kid, the box front
    lay(lambda c: robot_box_back(c, BOXX), BOXX - 230, -270, BOXX + 240, 20, **prop)
    kp, kf = kid_p(t); kx, ky = kid_x(t), kid_y(t) + kid_off(t); kh = kid_hold(t); rs = robot_state(t)
    held = t < 13.4
    def kid_layer(c):
        def mid(c_):
            if held: robot(c_, rs[0], rs[1], rs[3], rs[4], 0, 0, -1, .82)
            if t > KIN + .3: x = kid_x(t) - 95; ell(c_, x, -195, 44, 44); fill(c_, 'ink'); ell(c_, x, -195, 37, 37); fill(c_, 'paper'); ell(c_, x, -195, 12, 12); fill(c_, 'ink', .6)   # paper-plate steering wheel
        draw_char(c, KID, kp, kx, ky, kf, lag(KID, kid_p, kid_x, kid_y, t), hold=kh or None, mid=mid)
    if t < KIN + .3: soft_shadow(out, cam, kx + 10, 6, 80, 18, .4)
    lay(kid_layer, kx - 400, ky - 700, kx + 420, 140)
    lay(lambda c: robot_box_front(c, BOXX, t, t > KIN + .3), BOXX - 240, -270, BOXX + 260, 60, **prop)
    # ---- the robot on the floor
    if not held: soft_shadow(out, cam, rs[0] + 30 * (rs[2] > .5), 4, 70, 14, .35); lay(lambda c: robot(c, rs[0], rs[1], rs[3], rs[4], rs[5], rs[2], -1, .82), rs[0] - 260, -300, rs[0] + 260, 30, **prop)
    # ---- spilled batteries
    if t > BUMP:
        def spill(c):
            for kk in range(NSP):
                p = spill_pos(t, kk)
                if p: batt(c, *p)
        lay(spill, 0, -600, 1100, 100, **prop)
    # ---- Dad (+ whatever he carries)
    dp_, df = dad_p(t); dx = dad_x(t); hold = dad_hold(t)
    def dad_layer(c):
        def mid(c_):
            if GRAB <= t <= GIVE: remote_(c_, *remote_state(t))
            n = dad_holds(t)
            if n:
                h = hold.get('r') or hands_world(DAD, dp_, dx, 0)[1]
                for j in range(n): batt(c_, h[0] - 8 + 18 * j, h[1] - 18, .2 - .3 * j)
            if POP < t < POP + .3:                                             # the two batteries pop out of the remote
                rm = remote_state(t); u = seg(t, POP, POP + .3)
                for j in range(2): batt(c_, rm[0] + 26 * u + 10 * j, rm[1] - 60 - 90 * math.sin(math.pi * u) * (1 + .3 * j), 4 * u + j)
        draw_char(c, DAD, dp_, dx, dad_y(t), df, lag(DAD, dad_p, dad_x, dad_y, t), hold=hold or None, mid=mid)
    soft_shadow(out, cam, dx, 6, 110, 22, .35); lay(dad_layer, dx - 480, -1000, dx + 480, 140, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'remote': x, y = cam.px(remote_state(POP)[0] + 60, -560)
            elif who == 'alarm': x, y = cam.px(ALARM[0] + 230, ALARM[1] - 150)
            elif who == 'robot': r = robot_state(t); x, y = cam.px(r[0] + 175, -330)
            else: x, y = cam.px(STAND[1] + 120, -480)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * 1.25); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if sprinting(t) or BUMP < t < BUMP + .8 or POP < t < POP + .3 or 21.25 < t < BUMP else 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 170, 0, 85).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .35
    x = A / 255; x = np.clip(x, 0, 1) ** .8; x = x * .9 + .08; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.18; x = x * (1 + .06 * (x - .4))
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/b{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_batt.mp4'.split(), check=True)
