"""INK 3: "Just MOPPED." (wet_floor). Dec 28, 11 AM: Mom has just mopped the whole kitchen. The kid, on the door mat, lowers ONE sock onto
the shiny floor - SQUEAK! - Mom's mop wipes the print away and shoos him back. "ONE step?" No. He throws three cushions onto the floor as
stepping stones and hops across... Mom hooks the last cushion away with the mop: he windmills on his island. "Nice TRY." He takes a
running start and SURFS a cushion across the whole kitchen. Mom lunges - "DON'T!!" - he ducks, she steps on the cushion she flung away,
spins and skids into her own mop bucket - SPLOOSH!! - dirty water over the whole floor, the bucket lands on her head. The kid glides
to the fridge, takes a juice box: "No footprints." Mom lifts the bucket: "Just... MOPPED." The back door opens: Dad, in huge muddy snow
boots - STOMP STOMP - straight across everything: "What's for LUNCH?" He takes the kid's juice. Mom holds out the mop... Dad looks at the
trail: "Who made this MESS?" Mom and the kid point at his boots.
One take. Hall arch + bench with cushions (-1500..-1200) | back door + door mat (-1180..-780) | jar shelf, WET FLOOR sign (-900..-560)
| sink counter under the sunny window (-700..520) | mop bucket (400) | fridge with a sleeping cat on top (860..1160) | calendar + plant (..1400).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 24.4; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1500, 1400; SC = 1.25
WIN = (-520, -1180, 560, 520); DOOR = (-1180, -620, 240, 540); FR0, FR1, FRT = 860, 1160, -720; BUCK = 400
STEP, WIPE, ONE, TOSS0, HOP1, HOP2, YANK, NICE, BACK1, BACK2, RUN, SURF, DUCK, LUNGE, SPIN, CRASH, SIT, HAT, STOP, OPEN, JUICE, SHUT, NOFP, LIFT, MOPD, DOORO, DIN, LUNCH, ARR, TAKE, MOPOUT, MOPTAKE, MESS, POINT = \
    1.0, 1.45, 2.2, 3.7, 5.1, 5.6, 5.85, 6.25, 7.4, 7.8, 8.7, 9.05, 9.38, 9.45, 9.62, 10.35, 10.55, 10.95, 10.9, 11.2, 11.65, 11.95, 12.45, 14.0, 14.55, 16.55, 16.85, 17.75, 19.6, 19.7, 20.3, 21.4, 22.0, 22.6
TOSS = [TOSS0, TOSS0 + .4, TOSS0 + .8]; CUSHX = [-600, -350, -100]
BUBBLES = [('MOM', -.3, 1.45, 'Just MOPPED.', 0), ('KID', ONE, ONE + 1.5, 'ONE step?', 0), ('MOM', NICE, NICE + 1.55, 'Nice TRY.', 0), ('MOM', 9.15, LUNGE + .95, "DON'T!!", 1),
           ('KID', NOFP, NOFP + 1.55, 'No footprints.', 0), ('MOM', MOPD, MOPD + 1.6, 'Just... MOPPED.', 0), ('DAD', LUNCH, LUNCH + 1.6, "What's for LUNCH?", 0),
           ('DAD', MESS, MESS + 1.7, 'Who made this MESS?', 0)]
SFXW = [(STEP, STEP + .6, 'SQUEAK!', 'sq', .1, 78), (CRASH, CRASH + .7, 'SPLOOSH!!', 'spl', -.08, 104), (DIN + .45, DIN + 1.05, 'STOMP!', 'st1', -.1, 80), (DIN + 1.25, DIN + 1.85, 'STOMP!', 'st2', .1, 80)]
TAGS = [(-.3, 2.4, 'DEC 28, 11 AM')]
SLOW = .5
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace("'", '').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, max(0, a) + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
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
WHITE = mix('paper', (1, 1, 1), .55); MUD = mix('brick', 'ink', .5); WOOD = mix('orange', 'brick', .45); WATER = mix(mix('teal', 'paper', .45), 'navy', .12)
CUSHC = ['orange', 'teal', 'yellow']
LIVE = False                                                                          # v4: pans + cups are physics bodies instead of paint
EXTRA = []                                                                            # v4: [(draw(c, t), x0, y0, x1, y1)] behind the cast

# ============================================================ props
def cushion(c, x, y, rot=0., k=0):
    """a square sofa cushion seen from the front, bottom-middle at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(rot); cl = CUSHC[k]
    inked(c, [(-78, 0), (-84, -18), (-76, -40), (0, -46), (76, -40), (84, -18), (78, 0), (0, 6)], cl, 7, k=.5)
    ln(c, [(-60, -22), (60, -22)], 4, mix(cl, 'ink', .3), .6); ell(c, 0, -22, 7, 5); fill(c, mix(cl, 'ink', .35))
    for e in (-1, 1): ln(c, [(e * 80, -10), (e * 96, -2)], 6); ln(c, [(e * 80, -32), (e * 96, -40)], 6)
    c.restore()
def bucket(c, x, y, rot=0., up=False, s=1.):
    """yellow mop bucket with a wringer; (x, y) = middle of its bottom (or of its rim when up=True: worn upside down)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if up: c.scale(1, -1)
    inked(c, [(-82, 0), (-96, -150), (96, -150), (82, 0)], 'yellow', 8, hard=True); ln(c, [(-92, -120), (92, -120)], 6, mix('yellow', 'orange', .4))
    box(c, -100, -168, 200, 20, mix('yellow', 'orange', .3), 6)
    if not up:
        for e in (-1, 1): ell(c, e * 62, 4, 14, 14); fill(c, 'ink'); ell(c, e * 62, 4, 6, 6); fill(c, 'paper')
        box(c, 20, -230, 70, 64, mix('navy', 'teal', .4), 6); ln(c, [(55, -230), (90, -300)], 9)
    c.restore()
def bucket_water(c, x, y):
    ell(c, x, y - 152, 84, 12); fill(c, WATER); ell(c, x, y - 152, 84, 12); stroke(c, 4, 'ink', .5)
def mop_draw(c, hx, hy, tx, ty):
    """wooden pole from the head (hx, hy) to the top (tx, ty), a fluffy string head"""
    ln(c, [(hx, hy), (tx, ty)], 17); ln(c, [(hx, hy), (tx, ty)], 9, WOOD)
    a = math.atan2(ty - hy, tx - hx); c.save(); c.translate(hx, hy); c.rotate(a + math.pi / 2)
    for k in range(9):
        q = (k - 4) / 4; c.new_path(); c.move_to(q * 30, -10); c.curve_to(q * 46, 20, q * 60, 40, q * 70 + 6 * math.sin(k), 56); stroke(c, 16)
    for k in range(9):
        q = (k - 4) / 4; c.new_path(); c.move_to(q * 30, -10); c.curve_to(q * 46, 20, q * 60, 40, q * 70 + 6 * math.sin(k), 56); stroke(c, 9, mix('paper', 'teal', .2 + .12 * (k % 2)))
    box(c, -26, -26, 52, 22, mix('navy', 'teal', .3), 5); c.restore()
def juice(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); box(c, -20, -30, 40, 56, 'teal', 5); rect(c, -14, -6, 28, 18, 'yellow'); ell(c, 0, 3, 8, 6); fill(c, 'orange')
    ln(c, [(8, -30), (14, -56), (28, -60)], 9); ln(c, [(8, -30), (14, -56), (28, -60)], 4, 'orange'); c.restore()
def caution(c, x, y):
    """yellow A-frame WET FLOOR sign with a slipping figure"""
    inked(c, [(x - 70, y), (x - 40, y - 250), (x + 40, y - 250), (x + 70, y)], 'yellow', 7, hard=True); ln(c, [(x - 52, y - 70), (x + 52, y - 70)], 5)
    c.save(); c.translate(x, y - 170); ell(c, 8, -42, 10, 10); fill(c, 'ink'); ln(c, [(4, -30), (-8, 6)], 9); ln(c, [(-8, 6), (14, 26)], 8); ln(c, [(-8, 6), (-30, 18)], 8); ln(c, [(2, -20), (26, -30)], 7); ln(c, [(0, -18), (-24, -6)], 7)
    ln(c, [(-40, 36), (40, 36)], 5); c.restore()
    c.select_font_face('Anton'); c.set_font_size(30); e = c.text_extents('WET FLOOR'); c.move_to(x - e.width / 2 - e.x_bearing, y - 20); c.set_source_rgb(*C['ink']); c.show_text('WET FLOOR')

# ============================================================ the painted world (static)
def back_door_hole(c):
    x, y, w, h = DOOR; vgrad(c, x, y, w, h, mix(mix('teal', 'paper', .55), (1, 1, 1), .35), (.98, .99, 1))
    smooth(c, [(x - 20, y + h - 120), (x + 80, y + h - 200), (x + w + 30, y + h - 160), (x + w + 30, y + h + 10), (x - 20, y + h + 10)], k=.6); fill(c, (.97, .98, 1))
    for px_, q in ((x + 60, 90), (x + 190, 120)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + h - 170 - q * .55 * m), (px_, y + h - 170 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + h - 170 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
def counter(c):
    x0, x1, top = -720, 520, -400
    inked(c, [(x0, SEAM), (x0, top), (x1, top), (x1, SEAM)], mix('teal', 'paper', .42), 8, hard=True)
    for i, xa in enumerate(range(x0 + 20, x1 - 60, 155)):
        box(c, xa, top + 70, 135, 220, mix('teal', 'paper', .5), 6); ell(c, xa + 112, top + 120, 8, 8); fill(c, 'ink')
    box(c, x0 - 20, top - 26, x1 - x0 + 40, 30, WHITE, 7)
    box(c, -380, top - 20, 300, 14, mix('navy', 'paper', .55), 5)                                                    # the sink
    ln(c, [(-230, top - 20), (-230, top - 120), (-180, top - 130), (-160, top - 100)], 16); ln(c, [(-230, top - 20), (-230, top - 120), (-180, top - 130), (-160, top - 100)], 8, mix('paper', 'navy', .2))
    for k, cl in enumerate(() if LIVE else ('yellow', 'teal', 'brick', 'orange')): inked(c, [(40 + 40 * k, top - 26), (36 + 40 * k, top - 110 - 20 * (k % 2)), (64 + 40 * k, top - 110 - 20 * (k % 2)), (60 + 40 * k, top - 26)], mix(cl, 'paper', .2), 5, hard=True)   # a dish rack
    box(c, 260, top - 100, 120, 74, mix('brick', 'paper', .25), 6); ell(c, 320, top - 104, 54, 12); fill(c, mix('paper', 'brick', .2), keep=True); stroke(c, 5)   # bread box
def window(c):
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, WHITE, 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .5), (1, 1, 1), .3), mix(mix('yellow', 'paper', .45), (1, 1, 1), .35))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + 120, y + 110, 52, 52); fill(c, mix('yellow', (1, 1, 1), .4)); ell(c, x + 120, y + 110, 90, 90); fill(c, 'yellow', .16)
    smooth(c, [(x - 60, y + wh + 30), (x + 120, y + wh - 200), (x + 360, y + wh - 150), (x + ww + 80, y + wh - 240), (x + ww + 80, y + wh + 30)], k=.6); fill(c, mix('teal', 'paper', .7))
    for px_, q in ((x + 300, 120), (x + 440, 150)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 150 - q * .55 * m), (px_, y + wh - 150 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 150 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    smooth(c, [(x - 60, y + wh + 30), (x + 140, y + wh - 90), (x + 380, y + wh - 60), (x + ww + 80, y + wh - 110), (x + ww + 80, y + wh + 30)], k=.6); fill(c, (.97, .98, 1))
    sx = x + 160; ell(c, sx, y + wh - 70, 62, 52); fill(c, (1, 1, 1), keep=True); stroke(c, 6); ell(c, sx, y + wh - 150, 44, 40); fill(c, (1, 1, 1), keep=True); stroke(c, 6)   # a snowman
    poly(c, [(sx + 6, y + wh - 154), (sx + 46, y + wh - 148), (sx + 6, y + wh - 142)]); fill(c, 'orange'); ell(c, sx - 12, y + wh - 162, 4, 4); fill(c, 'ink'); ell(c, sx + 12, y + wh - 162, 4, 4); fill(c, 'ink')
    ln(c, [(sx - 50, y + wh - 70), (sx - 110, y + wh - 120)], 6); ln(c, [(sx + 50, y + wh - 70), (sx + 110, y + wh - 115)], 6); box(c, sx - 30, y + wh - 212, 60, 20, 'brick', 5)
    c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, WHITE)
    for e in (-1, 1):                                                                       # yellow cafe curtains
        cx_ = x + ww / 2 + e * (ww / 2 - 70); inked(c, [(cx_ - 90, y - 30), (cx_ + 90, y - 30), (cx_ + 70 + 30 * e, y + 200), (cx_ - 70 + 30 * e, y + 200)], mix('yellow', 'paper', .25), 6, k=.3)
        for k in range(4): ell(c, cx_ - 60 + 40 * k + 10 * e, y + 60 + 30 * (k % 2), 8, 8); fill(c, 'orange', .7)
    ln(c, [(x - 60, y - 34), (x + ww + 60, y - 34)], 12)
    for k in range(5): ell(c, x + 30 + k * 125, y + wh + 2, 26, 18); fill(c, mix('teal', 'ink', .1 * (k % 2)), keep=True); stroke(c, 5); box(c, x + 12 + k * 125, y + wh - 6, 36, 34, 'brick', 5)   # herb pots
def fridge_back(c):
    """fridge body + the inside (the door is drawn live)"""
    inked(c, [(FR0 - 10, SEAM + 6), (FR0 - 10, FRT), (FR1 + 10, FRT), (FR1 + 10, SEAM + 6)], mix('paper', (1, 1, 1), .35), 8, hard=True)
    rect(c, FR0 + 12, FRT + 26, FR1 - FR0 - 24, SEAM - FRT - 40, mix('yellow', (1, 1, 1), .62))
    for y_ in (-560, -420, -280): box(c, FR0 + 12, y_, FR1 - FR0 - 24, 10, mix('teal', 'paper', .6), 4)
    box(c, FR0 + 40, -650, 60, 90, WHITE, 5); rect(c, FR0 + 40, -620, 60, 22, 'teal')                                      # milk
    inked(c, [(FR0 + 130, -560), (FR0 + 140, -640), (FR0 + 250, -640), (FR0 + 260, -560)], mix('brick', 'paper', .35), 6)         # a cake
    for k in range(4): juice(c, FR0 + 70 + 45 * k, -446, .9)
    for k in range(5): ell(c, FR0 + 60 + 40 * k, -300, 22, 20); fill(c, ('orange', 'yellow', 'brick')[k % 3], keep=True); stroke(c, 5)
    box(c, FR0 + 40, -250, 220, 120, mix('teal', 'paper', .55), 5)
def cat_on_fridge(c):
    x, y = 1010, FRT; smooth(c, [(x - 90, y), (x - 80, y - 50), (x - 20, y - 70), (x + 50, y - 60), (x + 90, y - 20), (x + 85, y)], k=.6); fill(c, 'orange', keep=True); stroke(c, 7)
    ell(c, x + 70, y - 58, 36, 30); fill(c, 'orange', keep=True); stroke(c, 7)
    for e in (-1, 1): poly(c, [(x + 70 + e * 30, y - 70), (x + 70 + e * 20, y - 104), (x + 70 + e * 6, y - 82)]); fill(c, 'orange', keep=True); stroke(c, 5)
    for e in (-1, 1): c.new_path(); c.arc(x + 70 + e * 13, y - 56, 7, 0, math.pi); stroke(c, 4)
    c.new_path(); c.move_to(x - 85, y - 10); c.curve_to(x - 140, y - 10, x - 150, y + 30, x - 110, y + 60); stroke(c, 18); c.new_path(); c.move_to(x - 85, y - 10); c.curve_to(x - 140, y - 10, x - 150, y + 30, x - 110, y + 60); stroke(c, 10, 'orange')
    for k in range(3): ln(c, [(x - 40 + 28 * k, y - 60), (x - 34 + 28 * k, y - 30)], 4, mix('orange', 'brick', .5))
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: sunny mint with cream dots, white wainscot tiles behind the counter
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('teal', 'paper', .78), (1, 1, 1), .3), mix(mix('teal', 'paper', .7), 'yellow', .06))
    for j in range(int((SEAM - TOP) / 110) + 1):
        for i in range(int((X1 - X0) / 110) + 1): ell(c, X0 + 110 * i + 55 * (j % 2), TOP + 110 * j, 7, 7); fill(c, WHITE, .8)
    for j in range(5):
        for i in range(int((X1 - X0) / 70) + 1): box(c, X0 + 70 * i + 35 * (j % 2), -600 + 70 * j, 70, 70, mix('paper', (1, 1, 1), .4), 3)
    ln(c, [(X0, -606), (X1, -606)], 8); ln(c, [(X0, -608), (X1, -608)], 4, 'orange')
    # ---- left: hall arch, bench, coat hooks, the back door (its hole: the door panel is live)
    inked(c, [(X0 - 40, SEAM + 4), (X0 - 40, -820), (-1360, -900), (-1250, -820), (-1250, SEAM + 4)], mix('yellow', 'paper', .45), 8)
    rect(c, X0, -780, 230, 700, mix(mix('brick', 'paper', .55), 'ink', .08)); ln(c, [(X0 + 60, -520), (X0 + 60, -300)], 5, 'ink', .4); box(c, X0 + 90, -560, 120, 150, mix('teal', 'paper', .4), 5)
    box(c, -1420, -195, 230, 26, WOOD, 6); [ln(c, [(x_, -170), (x_, SEAM + 8)], 12) for x_ in (-1400, -1210)]
    ln(c, [(-1420, -860), (-1200, -860)], 10, WOOD)
    for k, cl in enumerate(('brick', 'navy', 'yellow')): hx_ = -1390 + 85 * k; ell(c, hx_, -860, 8, 8); fill(c, 'ink'); inked(c, [(hx_ - 34, -850), (hx_ + 34, -850), (hx_ + 44, -560 - 60 * (k == 2)), (hx_ - 44, -560 - 60 * (k == 2))], mix(cl, 'paper', .15), 6, k=.4)
    box(c, DOOR[0] - 26, DOOR[1] - 26, DOOR[2] + 52, DOOR[3] + 26 + (SEAM - DOOR[1] - DOOR[3]), WHITE, 8); back_door_hole(c)
    ell(c, -1060, -1080, 60, 60); fill(c, 'ink'); ell(c, -1060, -1080, 50, 50); fill(c, WHITE); ln(c, [(-1060, -1080), (-1060, -1120)], 6); ln(c, [(-1060, -1080), (-1040, -1068)], 6)   # 11 o'clock
    for k in range(12): a = k * math.pi / 6; ell(c, -1060 + 40 * math.cos(a), -1080 + 40 * math.sin(a), 3, 3); fill(c, 'ink')
    # ---- jar shelf, the counter, the window
    box(c, -920, -880, 300, 20, WOOD, 6)
    for k, cl in enumerate(('orange', 'yellow', 'brick', 'teal')): box(c, -900 + 70 * k, -980 + 10 * (k % 2), 54, 100 - 10 * (k % 2), mix(cl, 'paper', .35), 5); rect(c, -896 + 70 * k, -990 + 10 * (k % 2), 46, 14, mix(cl, 'ink', .2))
    window(c); counter(c)
    for k in range(0 if LIVE else 4): x_ = 100 + 70 * k; ln(c, [(x_, -1300), (x_, -1220 + 20 * (k % 2))], 4); ell(c, x_, -1180 + 20 * (k % 2), 30, 34); fill(c, ('orange', 'teal', 'yellow', 'brick')[k], keep=True); stroke(c, 6)   # hanging pans
    ln(c, [(70, -1300), (350, -1300)], 10)
    fridge_back(c); cat_on_fridge(c)
    # ---- right: calendar, plant, kitchen phone
    box(c, 1210, -1080, 160, 200, WHITE, 6); rect(c, 1210, -1080, 160, 46, 'brick')
    for j in range(4):
        for i in range(5): rect(c, 1222 + 30 * i, -1020 + 32 * j, 20, 20, mix('teal', 'paper', .6) if (i + j) % 7 else 'orange')
    box(c, 1230, -200, 120, 120, 'brick', 7); [inked(c, [(1290, -200), (1290 + 150 * math.cos(a), -200 - 300 * math.sin(a) * .9), (1290 + 80 * math.cos(a + .25), -200 - 180 * math.sin(a + .25))], mix('teal', 'ink', .2 + .1 * (k % 2)), 6, k=.5) for k, a in enumerate(np.linspace(.6, 2.5, 5))]
    # ---- floor: cream + mint checker tiles, glossy where it is wet
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('paper', (1, 1, 1), .3), mix('paper', 'orange', .08)); ys = [SEAM + 700 * (k / 9) ** 1.45 for k in range(10)]
    for j in range(9):
        for i in range(-2, 22):
            xa = lambda y_: X0 + (i * 150 - 700) * (1 + (y_ - SEAM) / 900) + 700 + 300
            if (i + j) % 2: poly(c, [(xa(ys[j]), ys[j]), (xa(ys[j]) + 150 * (1 + (ys[j] - SEAM) / 900), ys[j]), (xa(ys[j + 1]) + 150 * (1 + (ys[j + 1] - SEAM) / 900), ys[j + 1]), (xa(ys[j + 1]), ys[j + 1])]); fill(c, mix('teal', 'paper', .68))
    for j in range(10): ln(c, [(X0, ys[j]), (X1, ys[j])], 2.5, 'ink', .18)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    c.save(); c.rectangle(-770, SEAM + 4, 1790, 700); c.clip()                                  # the wet shine
    for k in range(9): r = random.Random(k); x_ = -700 + 210 * k + r.uniform(-40, 40); poly(c, [(x_, SEAM + 20), (x_ + 60, SEAM + 20), (x_ + 10, 600), (x_ - 90, 600)]); fill(c, (1, 1, 1), .22)
    smooth(c, [(-560, SEAM + 10), (80, SEAM + 10), (180, 300), (-660, 300)], k=.4); fill(c, mix('yellow', (1, 1, 1), .5), .22)     # the window's reflection
    c.restore()
    inked(c, [(-1200, -50), (-780, -50), (-760, 70), (-1220, 70)], mix('brick', 'paper', .25), 7, hard=True)           # the door mat (dry land)
    for k in range(6): ln(c, [(-1160 + 70 * k, -40), (-1170 + 72 * k, 60)], 5, mix('brick', 'ink', .2), .6)
    caution(c, -680, -60)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: bright late morning through the window
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.03, 1.02, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-240, -900, 600, 560, .12, (1, .97, .85)); pool(-200, 100, 900, 300, .08, (1, .95, .8)); pool(-1060, -400, 300, 400, .05, (.9, .97, 1))
    L *= (1 - .07 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_mop.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
CY = 20; CT = 34                                                                       # cushions lie at y = 20, 34 thick
def surf_x(t): u = clamp((t - SURF) / (STOP - SURF)); return lerp(-600, 960, 1 - (1 - u) ** 2)
def kid_pos(t):
    """(x, y, mode)  mode: walk | air | stand"""
    if t < STEP - .3: return -880, 0, 'stand'
    if t < STEP: return lerp(-880, -830, ease((t - STEP + .3) / .3)), 0, 'walk'
    if t < WIPE: return -830, 0, 'stand'
    if t < WIPE + .4: x, y, u = arc(t, WIPE, WIPE + .4, (-830, 0), (-960, 0), 70); return x, y, 'air'
    if t < 3.3: return -960, 0, 'stand'
    if t < 4.6: return glide(t, [(3.3, -960), (3.6, -1060), (4.6, -1060)]), 0, 'walk'
    if t < HOP1: return glide(t, [(4.6, -1060), (4.95, -880), (HOP1, -880)]), 0, 'walk'
    if t < HOP1 + .3: x, y, u = arc(t, HOP1, HOP1 + .3, (-880, 0), (-600, CY - CT), 110); return x, y, 'air'
    if t < HOP2: return -600, CY - CT, 'stand'
    if t < HOP2 + .3: x, y, u = arc(t, HOP2, HOP2 + .3, (-600, CY - CT), (-350, CY - CT), 110); return x, y, 'air'
    if t < BACK1: return -350, CY - CT, 'stand'
    if t < BACK1 + .3: x, y, u = arc(t, BACK1, BACK1 + .3, (-350, CY - CT), (-600, CY - CT), 100); return x, y, 'air'
    if t < BACK2: return -600, CY - CT, 'stand'
    if t < BACK2 + .3: x, y, u = arc(t, BACK2, BACK2 + .3, (-600, CY - CT), (-880, 0), 100); return x, y, 'air'
    if t < 8.45: return glide(t, [(BACK2 + .3, -880), (8.45, -1040)]), 0, 'walk'
    if t < RUN: return -1040, 0, 'stand'
    if t < SURF: return lerp(-1040, -600, ((t - RUN) / (SURF - RUN)) ** 1.2), 0, 'walk'
    if t < STOP:
        x = surf_x(t); y = CY - CT - 70 * math.sin(math.pi * clamp((t - 9.1) / .22)); return x, y, 'air'
    if t < 11.05: return 960, lerp(CY - CT, 0, ease((t - STOP) / .15)), 'stand'
    return 960, 0, 'stand'
def kid_x(t): return kid_pos(t)[0]
def kid_y(t): return kid_pos(t)[1]
WK = Walker(kid_x, T, 118)
def mom_x(t):
    if t < LUNGE: return glide(t, [(0, -560), (2.2, -560), (5.4, 60), (T, 60)])
    if t < SPIN: return lerp(60, 20, ease((t - LUNGE) / (SPIN - LUNGE)))
    if t < CRASH: return lerp(20, 300, ease((t - SPIN) / (CRASH - SPIN)) ** .8)
    return lerp(300, 320, ease((t - CRASH) / .2))
def mom_walking(t): return 2.2 < t < 5.5
WM = Walker(lambda t: glide(t, [(0, -560), (2.2, -560), (5.4, 60), (T, 60)]), T, MOM['cyc'])
def dad_x(t): return glide(t, [(0, -1060), (DIN, -1060), (ARR, 760), (T, 760)])
DADY = -40
WD = Walker(dad_x, T, DAD['cyc'])
DADM = dict(DAD, shoe=MUD)
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)

KK = Track({**BASE, **R_, 'frx': 40, 'fry': -50, 'lx': -120, 'ly': -60, 'rx': 120, 'ry': -70, 'lg': .3, 'rg': .3, 'lean': .08, 'ms': .6, 'mw': .42, 'brow': .4, 'bh': .4, 'open': 1.05, 'py': .25}, [
    (STEP - .3, dict(frx=70, fry=-20), .25), (STEP, dict(frx=0, fry=0, lean=.15, ms=-.2, open=1.35, brow=.9, bh=1, lx=-100, ly=-120, rx=100, ry=-130), .12),
    (WIPE, dict(lean=-.3, open=1.4, mo=.3, lx=-60, ly=-200, rx=60, ry=-200, crouch=.15), .12),
    (WIPE + .45, dict(lean=0, crouch=0, mo=0, lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55, open=1, brow=.2, bh=.2, ms=.3, py=0), .25),
    (ONE - .1, dict(lx=-25, ly=-55, rx=25, ry=-55, lg=.2, rg=.2, brow=.8, bh=.9, ms=.1, mw=.32, py=-.3, open=1.15), .25),
    (3.3, dict(**L_, lx=-60, ly=70, rx=60, ry=70, brow=.2, bh=.2, ms=.6, py=0, open=1), .25), (3.62, dict(**R_), .2),
    *[k for tt_ in TOSS for k in ((tt_ - .22, dict(lx=-170, ly=-40, lean=-.12, ms=.9, mw=.45), .12), (tt_, dict(lx=140, ly=-170, lean=.15), .1))],
    (4.6, dict(lx=-60, ly=70, rx=60, ry=70, lean=0, ms=.6), .2),
    (HOP1 - .15, dict(crouch=.25, lean=.2, lx=-120, ly=-40, rx=60, ry=-60), .12), (HOP1, dict(crouch=0, lean=.1, lx=-100, ly=-180, rx=100, ry=-180), .1), (HOP1 + .3, dict(crouch=.2, lx=-140, ly=-30, rx=140, ry=-40), .1),
    (HOP2 - .1, dict(crouch=.25, lean=.2), .1), (HOP2, dict(crouch=0, lean=.1, lx=-100, ly=-180, rx=100, ry=-180), .1), (HOP2 + .3, dict(crouch=.2, lx=-140, ly=-30, rx=140, ry=-40), .1),
    (YANK - .05, dict(crouch=.28, lean=.22), .12), (YANK + .2, dict(crouch=0, lean=0, open=1.45, brow=1, bh=1, mo=.35, ms=-.5), .15),
    (BACK1 - .1, dict(mo=0, open=1, brow=.2, bh=.3, ms=.2, crouch=.2, lean=-.1, lx=-120, ly=-40, rx=60, ry=-60), .15), (BACK1, dict(crouch=0, lx=-100, ly=-180, rx=100, ry=-180), .1), (BACK1 + .3, dict(crouch=.15), .1),
    (BACK2, dict(crouch=0), .1), (BACK2 + .3, dict(crouch=0, lx=-60, ly=70, rx=60, ry=70, lean=0), .2),
    (8.45, dict(crouch=.35, lean=.38, lx=-130, ly=40, rx=80, ry=-90, brow=-.7, bh=0, ms=.5, mw=.4, open=.8), .25),
    (RUN, dict(crouch=.12, lean=.35), .12),
    (SURF, dict(crouch=.35, lean=.05, lx=-170, ly=-30, rx=170, ry=-40, lg=.1, rg=.1, open=1.2, ms=1, mw=.46, mo=.35, brow=.5, bh=.5), .12),
    (DUCK, dict(crouch=.62, lean=.3, lx=-150, ly=60, rx=150, ry=40), .1), (DUCK + .3, dict(crouch=.35, lean=.05, lx=-170, ly=-30, rx=170, ry=-40), .15),
    (STOP, dict(crouch=.15, lean=-.08, mo=0, ms=.8), .2), (11.05, dict(**F_, crouch=0, lean=0, lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55, open=1), .25),
    (OPEN, dict(rx=130, ry=-70, rg=.5), .15), (OPEN + .3, dict(rx=80, ry=10), .2), (JUICE - .1, dict(rx=120, ry=-110, rg=.2), .15), (JUICE + .15, dict(rx=60, ry=-40, rg=.7), .2),
    (SHUT + .15, dict(**L_, rx=24, ry=-150, open=.55, ms=.5, mw=.36, brow=.2, bh=.2, py=.3), .25), (NOFP, dict(rx=70, ry=-40, open=.6, py=.2), .25),
    (13.95, dict(rx=24, ry=-150), .25), (14.3, dict(rx=70, ry=-40), .25), (16.4, dict(py=0, open=1), .3),
    (TAKE - .05, dict(open=1.35, brow=.9, bh=1, ms=-.2, mo=.25), .15), (TAKE + .7, dict(rx=60, ry=70, rg=.55, mo=0, open=1.1, brow=.5), .3),
    (POINT, dict(rx=-150, ry=50, rg=.1, open=.55, brow=-.5, bh=0, ms=-.2, mw=.3, py=.6), .25)])
MK = Track({**BASE, **L_, 'open': .85, 'brow': -.5, 'bh': 0, 'ms': -.15, 'mw': .34, 'lean': -.05}, [
    (STEP, dict(open=1.35, brow=.9, bh=1, py=.4), .12), (WIPE, dict(brow=-.8, open=.75, ms=-.3, lean=-.15, py=.2), .15), (2.2, dict(open=.9, brow=-.3, lean=-.05), .3),
    (YANK - .25, dict(lean=-.22), .15), (YANK, dict(lean=.12), .1), (NICE - .1, dict(ms=.85, mw=.42, open=.62, brow=.3, bh=.35, lean=0, py=0), .25),
    (8.4, dict(brow=-.4, ms=-.15, open=1, bh=0), .3), (9.15, dict(open=1.5, brow=1, bh=1, py=-.2, ms=-.5), .12),
    (LUNGE, dict(lean=-.55, crouch=.25, lx=-170, ly=-60, rx=-120, ry=-30, lg=.2, rg=.2), .1),
    (SPIN, dict(lean=.1, crouch=.05, lx=-150, ly=-220, rx=150, ry=-230, lg=.1, rg=.1, open=1.45, mo=.4), .12),
    (CRASH, dict(lean=.25, crouch=.3), .1), (SIT, dict(crouch=.86, lean=-.12, lx=-160, ly=60, rx=160, ry=60, fly=0, py=.3), .12),
    (HAT + .5, dict(lx=-90, ly=90, rx=90, ry=90, lg=.55, rg=.55, mo=0, open=.5, ms=-.4, brow=-.5, bh=0), .3),
    (LIFT - .15, dict(lx=-70, ly=-250, rx=70, ry=-250, lg=.3, rg=.3), .2), (LIFT + .35, dict(**R_, lx=120, ly=40, rx=170, ry=30), .2), (LIFT + .7, dict(lx=-80, ly=90, rx=80, ry=90, lg=.55, rg=.55), .25),
    (MOPD - .1, dict(**L_, open=.42, brow=-.8, ms=-.45, mw=.3, py=.2), .3), (DIN + .2, dict(py=-.1, open=.8, brow=-.2), .3), (18.5, dict(**R_, py=0), .4),
    (POINT, dict(lx=-60, ly=90, rx=190, ry=70, rg=.1, open=.45, brow=-.7, ms=-.35, py=.6), .25)])
DK = Track({**BASE, **R_, 'open': 1, 'ms': .9, 'mw': .46, 'brow': .35, 'bh': .4, 'lean': .04}, [
    (ARR, dict(lean=0), .3), (TAKE - .1, dict(rx=150, ry=-30, rg=.3), .12), (TAKE + .15, dict(rx=70, ry=-40, rg=.7), .2),
    (19.95, dict(rx=26, ry=-185, open=.4, ms=.6), .2), (20.7, dict(rx=70, ry=-40, open=1), .25),
    (20.95, dict(**L_, ms=.4), .3), (MOPTAKE - .25, dict(lx=-150, ly=-50, lg=.3), .2),
    (21.75, dict(py=.7, px=-1, open=.9, ms=-.2, brow=-.4, bh=0), .3), (MESS - .05, dict(rx=-200, ry=50, rg=.1, brow=-.7, ms=-.4, mw=.36), .2),
    (23.65, dict(py=1, px=0, open=1.35, brow=.8, bh=1, ms=-.3, rx=60, ry=60, rg=.55), .25)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def kid_p(t):
    walking = kid_pos(t)[2] == 'walk'; p, ft = fin(KK(t), 'KID', t, WK if walking else None, 1.0 if walking else 0)
    if YANK + .15 < t < BACK1 - .1:                                                     # windmilling on his island
        a = (t - YANK) * 13; p['lx'] = -130 + 70 * math.cos(a); p['ly'] = -90 + 80 * math.sin(a); p['rx'] = 130 + 70 * math.cos(a + 1); p['ry'] = -90 + 80 * math.sin(a + 1); p['lean'] += .12 * math.sin((t - YANK) * 6)
        p['frx'] = 30 * max(0, math.sin((t - YANK) * 6)); p['fry'] = -30 * max(0, math.sin((t - YANK) * 6))
    if SURF < t < STOP: p['lean'] += .06 * math.sin(t * 9); p['dy'] += 4 * math.sin(t * 13)
    return p, ft
def mom_held_mop(t): return t < SPIN or MOPOUT < t < MOPTAKE
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, 0)
    if 2.2 < t < 5.6: p['lean'] += .05 * math.sin(t * 4)                                  # mopping
    if SPIN < t < CRASH:
        a = (t - SPIN) / (CRASH - SPIN) * 4 * math.pi; p['yaw'] = math.sin(a) * .95; p['px'] = math.sin(a); p['frx'] = 40 * math.sin(a * .5); p['fry'] = -40 * abs(math.sin(a * .5))
    if HAT < t < LIFT: p['open'] = .35                                                    # (hidden under the bucket anyway)
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD, 1.0)
    if 20.0 < t < 21.3 and t > 20.7: p['mo'] = max(p['mo'], .12 + .1 * math.sin(t * 16))   # chewing nothing: slurp
    return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t))['head']
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), DADY)['head']
def khands(t): return hands_world(KID, kid_p(t)[0], kid_x(t), kid_y(t))
def dhands(t): return hands_world(DAD, dad_p(t)[0], dad_x(t), DADY)

# ============================================================ the mop, cushions, bucket, juice, water, footprints
MOPL = 400
def mop_at(t):
    """(head, top) of the mop pole"""
    mx = mom_x(t)
    if t < SPIN:
        if t < WIPE - .1: hx = mx - 210 + 40 * math.sin(t * 5)
        elif t < WIPE + .45: u = (t - WIPE + .1) / .55; hx = mx - 210 - 140 * math.sin(math.pi * u)
        elif t < YANK - .3: hx = mx - 200 + 60 * math.sin((t - WIPE - .45) * 4)
        elif t < YANK: hx = lerp(mx - 200 + 60 * math.sin((YANK - .3 - WIPE - .45) * 4), -100, ease((t - YANK + .3) / .3))
        elif t < NICE: u = (t - YANK) / (NICE - YANK); hx = lerp(-100, mx - 120, ease(u)); return (hx, -140 * math.sin(math.pi * min(1, u * 1.3))), (mx - 40, -400)
        else: hx = mx - 120
        if LUNGE < t: hx = lerp(mx - 120, mx - 260, ease((t - LUNGE) / .15))
        hy = 0; d = (mx - 30 - hx, -360); l = math.hypot(*d); return (hx, hy), (hx + d[0] / l * MOPL, hy + d[1] / l * MOPL)
    LAND = (470, 50)
    if t < SPIN + .55:
        u = (t - SPIN) / .55; h0, t0 = mop_at(SPIN - 1e-4); cx_, cy_ = blend(((h0[0] + t0[0]) / 2, (h0[1] + t0[1]) / 2), (LAND[0], LAND[1] - 30), u); cy_ -= 260 * math.sin(math.pi * u); a0 = math.atan2(t0[1] - h0[1], t0[0] - h0[0]); a = lerp(a0, -.06 + 2 * math.pi, ease(u))
        return (cx_ - MOPL / 2 * math.cos(a), cy_ - MOPL / 2 * math.sin(a)), (cx_ + MOPL / 2 * math.cos(a), cy_ + MOPL / 2 * math.sin(a))
    lying = ((LAND[0] - MOPL / 2 * math.cos(-.06), LAND[1] - 30 - MOPL / 2 * math.sin(-.06)), (LAND[0] + MOPL / 2 * math.cos(-.06), LAND[1] - 30 + MOPL / 2 * math.sin(-.06)))
    held = ((420, -10), (700, -300)); dadh = ((430, 20), None)
    if t < MOPOUT: return lying
    if t < MOPOUT + .5: w = ease((t - MOPOUT) / .5); return blend(lying[0], held[0], w), blend(lying[1], held[1], w)
    if t < MOPTAKE: return held
    dh = dhands(t)[0]; w = ease((t - MOPTAKE) / .4); hd = blend(held[0], (500, 30), w); return hd, dh
def mom_hold(t):
    if not mom_held_mop(t): return None
    h, tp = mop_at(t); P = lambda u: (lerp(h[0], tp[0], u), lerp(h[1], tp[1], u))
    if t > MOPOUT: return {'l': P(.08), 'r': P(.2)}
    return {'l': P(.55), 'r': P(.82)}
def cushion_at(i, t):
    """(x, y, rot) of cushion i"""
    bench = (-1310, -195 - CT * i)
    t0 = TOSS[i]
    if t < t0 - .05: return bench[0], bench[1] + 0, 0
    if t < t0 + .45:
        u = clamp((t - t0 + .05) / .5); x, y, _ = arc(t, t0 - .05, t0 + .45, bench, (CUSHX[i], CY), 260); return x, y, 2 * math.pi * ease(u) * (1 if i % 2 else -1)
    if i == 0:
        if t < SURF: return CUSHX[0], CY, 0
        if t < STOP: return surf_x(t), CY - 70 * math.sin(math.pi * clamp((t - 9.1) / .22)), .05 * math.sin(t * 9)
        return 960, CY, 0
    if i == 1: return CUSHX[1], CY, 0
    if t < YANK: return CUSHX[2], CY, 0
    if t < YANK + .5: x, y, u = arc(t, YANK, YANK + .5, (CUSHX[2], CY), (290, CY), 300); return x, y, -2 * math.pi * ease(u)
    if t < SPIN + .1: return 290, CY, 0
    if t < CRASH + .1: u = ease((t - SPIN - .1) / (CRASH - SPIN)); return lerp(290, 330, u), CY, .2 * u
    if t < CRASH + .5: x, y, u = arc(t, CRASH + .1, CRASH + .5, (330, CY), (150, CY + 30), 120); return x, y, .2 + 3 * u
    return 150, CY + 30, .2 + 3
def bucket_at(t):
    """(x, y, rot, upside_down) or None (on Mom's head)"""
    if t < CRASH: return BUCK, 10, 0, False
    if t < HAT:
        hd = mhead(HAT); x, y, u = arc(t, CRASH, HAT, (BUCK, 10), (hd[0], hd[1] + MOM['R'] * .3), 330); return x, y - 75 * (1 - u), math.pi * ease(u) * .999 + .3 * math.sin(math.pi * u), False
    if t < LIFT: return None
    if t < LIFT + .45:
        hd = mhead(LIFT); x, y, u = arc(t, LIFT, LIFT + .45, (hd[0], hd[1] - 20), (480, 30), 120); return x, y, math.pi * (1 - ease(u)) * 0, True
    return 480, 30, 0, True
def bucket_hat(t):
    if not HAT <= t < LIFT: return None
    def h(c, R): c.save(); c.translate(0, R * .55); c.scale(.98, .98); bucket(c, 0, 0, 0, True); c.restore()
    return h
def water(c, t):
    """the dirty-water flood after SPLOOSH (stays), drips"""
    if t < CRASH: return
    u = ease(clamp((t - CRASH) / 1.1)); rx, ry = lerp(60, 640, u), lerp(20, 120, u)
    smooth(c, [(BUCK + rx * math.cos(a) * (1 + .1 * math.sin(3 * a)), 40 + ry * math.sin(a) * (1 + .12 * math.cos(5 * a))) for a in np.linspace(0, 2 * math.pi, 25)[:-1]], k=.6); fill(c, WATER, .5)
    for k in range(3):
        v = ((t - CRASH) * .4 + k / 3) % 1; ell(c, BUCK + 40 * k - 40, 40, rx * v * .8, ry * v * .8); stroke(c, 3, (1, 1, 1), .5 * (1 - v) * min(1, (t - CRASH) / .8))
def splash_drops(c, t):
    s_ = t - CRASH
    if not 0 < s_ < .9: return
    for k in range(16):
        r = random.Random(k + 40); a = -math.pi * r.uniform(.1, .9); v = r.uniform(400, 820); x = BUCK + math.cos(a) * v * s_; y = -100 + math.sin(a) * v * s_ + 900 * s_ * s_
        if y < 60: ell(c, x, y, 13, 16); fill(c, 'ink', .8); ell(c, x, y, 9, 12); fill(c, WATER)
def dad_steps():
    ph = WD.d / WD.cyc; k = np.floor(ph * 2); idx = np.where(np.diff(k) > 0)[0]; out = []
    for j, i in enumerate(idx):
        t = i * WD.dt - .5
        if DIN + .1 < t < ARR + .1 and WD.w[i] > .3: out.append((t, dad_x(t) + (24 if j % 2 else -24), DADY + (10 if j % 2 else -6)))
    return out
DSTEPS = dad_steps()
def prints(c, t):
    if STEP < t < WIPE + .35:                                                              # the kid's one wet sock print, wiped
        a = 1 - clamp((t - WIPE - .05) / .25); c.save(); c.translate(-770, 6); ell(c, 0, 0, 34, 12, -.05); fill(c, mix('paper', 'ink', .35), .55 * a); ell(c, 26, -2, 12, 9); fill(c, mix('paper', 'ink', .35), .55 * a); c.restore()
    for ts, x, y in DSTEPS:
        if t > ts:
            c.save(); c.translate(x + 30, y + 34); c.scale(1.35, 1.35); ell(c, 0, 0, 52, 17); fill(c, MUD, .9); ell(c, -44, -1, 20, 14); fill(c, MUD, .9)
            for k in range(5): ell(c, -30 + 14 * k, -14 + 3 * (k % 2), 6, 4); fill(c, mix('paper', 'ink', .15), .9)
            for k in range(4): r = random.Random(int(ts * 100) + k); ell(c, r.uniform(-40, 30), r.uniform(-8, 8), 7, 5); fill(c, (1, 1, 1), .9)
            c.restore()
def sparkles(c, t):
    for k in range(14):
        r = random.Random(k + 7); x = r.uniform(-740, 980); y = r.uniform(-50, 300); ph = (t * .6 + r.random()) % 1
        if ph < .3 and not (t > CRASH + .3 and abs(x - BUCK) < 560): a = math.sin(math.pi * ph / .3); star5_(c, x, y, 18 * a + 2, (1, 1, 1), .9 * a)
def juice_at(t):
    """(x, y, holder)"""
    kh = khands(t)
    if t < JUICE: return FR0 + 70 + 45 * 3, -446, 'fridge'
    if t < TAKE: return kh[1][0] + 8, kh[1][1] - 10, 'kid'
    dh = dhands(t); return dh[1][0] + 8, dh[1][1] - 10, 'dad'
def door_open(t): return 1.85 * ease((t - OPEN) / .3) * (1 - ease((t - SHUT) / .3)) if OPEN < t < SHUT + .3 else 0
def fridge_door(c, t):
    a = door_open(t); w = (FR1 - FR0 - 4) * math.cos(a); sk = 30 * math.sin(a); xe = FR1 - w
    P = [(FR1, FRT + 22), (xe, FRT + 22 - sk), (xe, SEAM - 4 + sk), (FR1, SEAM - 4)]
    inked(c, P, mix('paper', (1, 1, 1), .55) if a < math.pi / 2 else mix('paper', 'teal', .15), 8, hard=True)
    if a < 1.2:
        hx_ = lerp(FR1, xe, .9); ln(c, [(hx_, -520), (hx_, -360)], 18); ln(c, [(hx_, -520), (hx_, -360)], 9, mix('teal', 'paper', .4))
        k = math.cos(a)
        for j, (mx_, my_, cl) in enumerate(((60, -620, 'orange'), (150, -600, 'yellow'), (230, -640, 'teal'))): ell(c, lerp(FR1, xe, (300 - mx_) / 300), my_, 16 * k + 1, 16); fill(c, cl, keep=True); stroke(c, 4)
        dx0 = lerp(FR1, xe, .25); box(c, min(dx0, lerp(FR1, xe, .65)), -480, abs(lerp(FR1, xe, .65) - dx0) + 1, 150, WHITE, 5)        # the kid's drawing on the door
        if k > .3: ell(c, lerp(FR1, xe, .45), -420, 22 * k, 22); fill(c, 'yellow'); ln(c, [(lerp(FR1, xe, .32), -350), (lerp(FR1, xe, .58), -350)], 5, 'teal')
    else:
        for y_ in (-560, -420): ln(c, [(FR1, y_), (xe, y_ - sk * .5)], 8, mix('teal', 'paper', .5))
def back_door(c, t):
    a = 1.7 * ease((t - DOORO) / .3) * (1 - ease((t - 17.4) / .3)) if DOORO < t < 17.7 else 0
    x, y, w, h = DOOR; ww = w * math.cos(a); sk = 26 * math.sin(a)
    inked(c, [(x, y), (x + ww, y - sk), (x + ww, y + h + sk), (x, y + h)], 'teal', 8, hard=True)
    if a < 1.2:
        k = math.cos(a); box(c, x + 30 * k, y + 40, (w - 60) * k + 1, 200, mix(mix('teal', 'paper', .55), (1, 1, 1), .4), 6); ln(c, [(x + w / 2 * k, y + 40), (x + w / 2 * k, y + 240)], 6)
        ell(c, x + (w - 34) * k, y + 300, 14 * k + 1, 14); fill(c, 'yellow', keep=True); stroke(c, 5)
        ell(c, x + w / 2 * k, y - 4, 70 * k + 1, 70); stroke(c, 22, mix('teal', 'ink', .3)); ell(c, x + w / 2 * k, y - 4, 70 * k + 1, 70); stroke(c, 12, 'teal'); ell(c, x + w / 2 * k, y + 60, 14 * k + 1, 10); fill(c, 'brick')
def door_snow(c, t):
    x, y, w, h = DOOR; c.save(); c.rectangle(x, y, w, h); c.clip()
    for k in range(10): r = random.Random(k + 3); px = x + (r.uniform(0, w) + 20 * math.sin(t * .8 + k)) % w; py = y + (r.uniform(0, h) + t * (30 + 25 * r.random())) % h; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
    c.restore()
def window_snow(c, t):
    x, y, ww, wh = WIN; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k in range(14): r = random.Random(k + 9); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (30 + 25 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
    c.restore()
def boots_snow(c, t):
    """snow clumps on Dad's muddy boots"""
    ft = WD(t)[0]; x = dad_x(t); hw = DAD['hip']
    for i, e in enumerate((-1, 1)):
        fx_ = x + e * hw * .55 + ft[i][0]; fy = DADY + ft[i][1]
        for k in range(3): ell(c, fx_ - 14 + 16 * k, fy - 26 + 4 * (k % 2), 9, 7); fill(c, (1, 1, 1), keep=True); stroke(c, 3)

# ============================================================ camera
CAMX = [(0, -660), (STEP, -660), (WIPE + .3, -720), (ONE + 1.0, -720), (TOSS0 + .3, -870), (TOSS[2] + .45, -560), (HOP2 + .3, -360), (NICE, -260), (NICE + 1.4, -330),
        (BACK2 + .3, -620), (RUN, -720), (SURF, -480), (LUNGE, -60), (CRASH, 280), (STOP + .2, 560), (NOFP, 640), (NOFP + 1.4, 640), (MOPD - .2, 440), (MOPD + 1.5, -120),
        (DIN - .05, -720), (DIN + .35, -700), (LUNCH, -420), (LUNCH + 1.4, 320), (ARR, 560), (TAKE + 1.0, 600), (MOPTAKE, 560), (MESS, 470), (T, 470)]
CAMZ = [(0, 1.08), (STEP, 1.1), (WIPE + .3, 1.06), (ONE + 1.0, 1.08), (TOSS0 + .4, 1.0), (TOSS[2] + .45, .96), (HOP2 + .3, 1.0), (NICE, 1.06), (NICE + 1.4, 1.04),
        (BACK2 + .3, 1.0), (RUN, 1.02), (SURF, .96), (LUNGE, .94), (CRASH, .94), (STOP + .2, .94), (NOFP, 1.06), (NOFP + 1.4, 1.06), (MOPD - .2, 1.08), (MOPD + 1.5, 1.0),
        (DIN - .05, 1.0), (DIN + .35, 1.0), (LUNCH, .98), (LUNCH + 1.4, .96), (ARR, .96), (TAKE + 1.0, 1.02), (MOPTAKE, .98), (MESS, .94), (T, .96)]
HITS = ((STEP, .04), (CRASH, .12), (SIT, .08), (HAT, .08), (DIN + .45, .05), (DIN + 1.25, .05))
PUNCH = ((STEP, .05), (CRASH, .11), (DIN + .45, .04), (DIN + 1.25, .04), (POINT, .06))       # v3: quick camera punch-in on every hit
IMPACT = (CRASH,)                                                                     # v3: 2-frame two-tone impact frame
ZOOM = .96
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0); y = -540 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ fx
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    rays(CRASH, BUCK, -220, 120, 230, 11, 'yellow', .4, -3.1, -.05); rays(YANK + .1, *khead(YANK + .2), 90, 150, 7, 'paper', .35)
    rays(TAKE, khead(TAKE)[0], khead(TAKE)[1] - 40, 80, 130, 7, 'paper', .35); rays(23.65, dhead(23.65)[0], dhead(23.65)[1] - 40, 90, 150, 9, 'yellow', .35)
    dust(SIT, 320, 20, 9, .9, cl=WATER); dust(STOP, 960, 20, 6, .6)
    if SURF < t < STOP:                                                                    # speed lines behind the surfer
        x = surf_x(t)
        for k in range(4): ln(c, [(x - 140 - 30 * k, -60 - 50 * k), (x - 300 - 50 * k, -60 - 50 * k)], 7, 'ink', .5)
    if SIT < t < MOPD + 1.6:                                                               # Mom drips
        h = mhead(t)
        for k in range(3): v = ((t - SIT) * 1.3 + k / 3) % 1; ell(c, h[0] - 60 + 60 * k, h[1] + 40 + 260 * v, 7, 10); fill(c, WATER, 1 - v)

# ============================================================ frame
BG = None
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    lay(lambda c: window_snow(c, t), WIN[0], WIN[1], WIN[0] + WIN[2], WIN[1] + WIN[3], rim=0, shade=0, lit=1)
    lay(lambda c: door_snow(c, t), DOOR[0], DOOR[1], DOOR[0] + DOOR[2], DOOR[1] + DOOR[3], rim=0, shade=0, lit=1)
    glow(out, cam, WIN[0] + 120, WIN[1] + 110, 160, 'yellow', .18)
    lay(lambda c: (water(c, t), prints(c, t), sparkles(c, t)), -800, -80, 1100, 400, rim=0, shade=0, lit=1)
    lay(lambda c: back_door(c, t), DOOR[0] - 60, DOOR[1] - 120, DOOR[0] + DOOR[2] + 60, SEAM + 40, **prop)
    if door_open(t) > .05: glow(out, cam, 1010, -400, 300, 'yellow', .14 * min(1, door_open(t)))
    lay(lambda c: fridge_door(c, t), FR0 - 40, FRT - 20, FR1 + 120, SEAM + 40, **prop)
    for fn_, xa_, ya_, xb_, yb_ in EXTRA: lay(lambda c, fn_=fn_: fn_(c, t), xa_, ya_, xb_, yb_, **prop)
    # ---- the bucket (on the floor), cushions on the bench / floor, the mop when it lies on the floor
    b = bucket_at(t)
    if b and not (b[3] is False and CRASH < t < HAT):
        lay(lambda c: (bucket(c, b[0], b[1], b[2], b[3]), (bucket_water(c, b[0], b[1]) if t < CRASH else None)), b[0] - 200, b[1] - 300, b[0] + 200, b[1] + 60, **prop)
    for i in range(3):
        x, y, r = cushion_at(i, t)
        if not (i == 0 and SURF <= t): lay(lambda c, x=x, y=y, r=r, i=i: cushion(c, x, y, r, i), x - 140, y - 140, x + 140, y + 60, **prop)
    if SPIN + .55 <= t < MOPOUT: h, tp = mop_at(t); lay(lambda c: mop_draw(c, *h, *tp), min(h[0], tp[0]) - 120, min(h[1], tp[1]) - 120, max(h[0], tp[0]) + 120, max(h[1], tp[1]) + 120, **prop)
    # ---- Dad (furthest back)
    if t > DIN - .05:
        dp_, df_ = dad_p(t); dx_ = dad_x(t)
        soft_shadow(out, cam, dx_, DADY + 6, 120, 18, .3)
        lay(lambda c: (draw_char(c, DADM, dp_, dx_, DADY, df_, lag(DAD, dad_p, dad_x, t, lambda t_: DADY)), boots_snow(c, t)), dx_ - 480, DADY - 1000, dx_ + 480, DADY + 140, **prop)
    # ---- Mom
    mp, mf = mom_p(t); mx = mom_x(t); soft_shadow(out, cam, mx, 6, 110, 18, .3)
    hold = mom_hold(t)
    def mom_draw(c):
        if mom_held_mop(t) and t < SPIN: h, tp = mop_at(t); mop_draw(c, *h, *tp)
        draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t), hat=bucket_hat(t), hold=hold, back=LIFT - .2 < t < LIFT + .1)
        if MOPOUT < t: h, tp = mop_at(t); mop_draw(c, *h, *tp)
    lay(mom_draw, mx - 520, -1150, mx + 560, 140, **prop)
    # ---- flying things behind the kid: bucket in the air
    if b and CRASH < t < HAT: lay(lambda c: bucket(c, b[0], b[1], b[2]), b[0] - 220, b[1] - 260, b[0] + 220, b[1] + 220, **prop)
    if SPIN <= t < SPIN + .55: h, tp = mop_at(t); lay(lambda c: mop_draw(c, *h, *tp), min(h[0], tp[0]) - 120, min(h[1], tp[1]) - 120, max(h[0], tp[0]) + 120, max(h[1], tp[1]) + 120, **prop)
    # ---- the kid (+ cushion 0 when he surfs it)
    if SURF <= t:
        x, y, r = cushion_at(0, t); lay(lambda c: cushion(c, x, y, r, 0), x - 140, y - 140, x + 140, y + 60, **prop)
    kp, kf_ = kid_p(t); kx, ky = kid_x(t), kid_y(t); soft_shadow(out, cam, kx + 10, 6, 80, 18, .35 if ky > -40 else .2)
    jx, jy, who = juice_at(t)
    lay(lambda c: (draw_char(c, KID, kp, kx, ky, kf_, lag(KID, kid_p, kid_x, t, kid_y)), juice(c, jx, jy) if who == 'kid' else None), kx - 420, ky - 800, kx + 440, ky + 140, **prop)
    if who == 'dad': lay(lambda c: juice(c, jx, jy), jx - 80, jy - 100, jx + 80, jy + 60, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); splash_drops(L.c, t); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'sq': x, y = cam.px(-700, -260)
            elif who == 'spl': x, y = cam.px(BUCK + 60, -520)
            elif who == 'st1': x, y = cam.px(dad_x(a) + 40, -260)
            else: x, y = cam.px(dad_x(a) + 40, -300)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (90 if who == 'MOM' and HAT < t < LIFT else 0); x, y = cam.px(h[0], h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t):
    if WIPE - .05 < t < WIPE + .45 or SPIN - .1 < t < HAT + .1 or YANK - .05 < t < YANK + .5: return 5
    if any(a < t < a + .32 for a in (HOP1, HOP2, BACK1, BACK2)) or RUN < t < STOP or TOSS0 - .1 < t < TOSS[2] + .5 or LIFT < t < LIFT + .45: return 3
    return 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; tc = (f // 2) * 2 / FPS / SLOWF; n = blur_amt(t)
    A = render_t(t, tc) if n == 1 else sum(render_t(t, max(0, tc + (i / (n - 1) - .5) * 1.0 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 170, 0, 85).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .35
    x = A / 255; x = np.clip(x, 0, 1) ** .86; x = x * .95 + .035; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.3; x = x * (1 + .06 * (x - .4))
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    for t0 in IMPACT:                                                                  # v3 impact frame: ink + paper silhouettes, yellow burst
        if 0 <= f - int(round(t0 * FPS * SLOWF)) < 2:
            g = cv2.GaussianBlur(A.mean(2), (0, 0), 1.5); k = g < np.percentile(g, 13); A = np.where(k[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    for t0 in IMPACT:
        if 0 <= f - int(round(t0 * FPS * SLOWF)) < 2:
            cam = camera(t); px, py = cam.px(BUCK, -200); c.set_source_rgb(*C['ink'])
            for k_ in range(28): a = k_ / 28 * 2 * math.pi + .1 * (k_ % 3); c.move_to(px + 430 * math.cos(a), py + 430 * math.sin(a)); c.line_to(px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)); c.line_to(px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018)); c.close_path(); c.fill()
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/t{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_mop.mp4'.split(), check=True)
