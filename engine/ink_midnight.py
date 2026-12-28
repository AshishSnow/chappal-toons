"""INK 4/5: "Resting my EYES." (MIDNIGHT) - HOLIDAY CHAOS #2. New Year's Eve, 11:58 PM: Dad is asleep on the sofa in a party hat, a party
horn in his mouth that unrolls with every snore. The kid blows his own horn in Dad's ear - PFWEEE! - "I'm UP!" ... he sags back.
Mom walks in with two pot lids: CLANG! CLANG! Dad, eyes shut, one finger up: "I'm resting my EYES." Re-hook: the TV countdown
starts - the kid runs to the toy box and drags out the BIG confetti cannon, Mom puts the lids on her ears: "Do it." 3, 2, 1 -
FWOOOMP!! The kid is blown back, Dad is launched off the sofa, the popcorn bowl flies up and lands on his head: BONK (impact frame +
hit-stop). Fireworks in the window. Dad, wide awake: "HAPPY NEW YEAR!!" ... the kid yawns, sleep-walks to the sofa and flops down,
Mom sits and nods off. Dad: "...Guys?" The kid, eyes shut: "I'm resting my eyes." -> loops to frame 1 (someone asleep on the sofa,
someone standing beside it). One take. TV + toy box (-900..-300) | the kid's spot (160) | sofa under the big window (270..850) |
clock + kitchen arch (1000..1500). Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Toolkit: ink4.py."""
import sys, subprocess, os
from ink3 import *
import ink4 as K
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.4; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -2000; X0, X1 = -1150, 1550; SC = 1.25
WIN = (220, -1460, 680, 680); TVX = -700; BOXX = -420; SOFA = 560; DADX = 500; DADY = -80; KD0 = 160; AIMX = -80; KREX = -280; MD0 = 760; DST = 160
HORN, JOLT, SAG0, SAG1, MW0, MW1, CL1, CL2, EYES, ECL, IDEA = 1.15, 1.42, 3.0, 3.6, 3.2, 4.5, 5.3, 5.75, 6.15, 8.0, 8.7
COUNT, KRUN0, KRUN1, GRAB, DRAG0, DRAG1, MUFF, DOIT, AIM = 10.2, 10.45, 11.15, 11.35, 11.75, 12.85, 12.6, 13.0, 13.3
BLAST, LAUNCH, KREC, LANDD, BONK, KUP, STAND0, STAND1, NY = 15.2, 15.25, 15.65, 15.95, 16.45, 16.9, 17.4, 17.8, 17.9
YAWN, KW0, MSIT0, MSIT1, KW1, FLOP0, FLOP, GUYS, KEYES = 19.05, 19.75, 19.8, 20.4, 21.0, 21.1, 21.35, 21.7, 23.15
BUBBLES = [('KID', -.3, 1.15, 'DAD! Wake UP!', 1), ('DAD', JOLT + .2, JOLT + 1.5, "I'm UP!", 1), ('DAD', EYES, EYES + 1.9, "I'm resting my EYES.", 0), ('MOM', DOIT, DOIT + 1.2, 'Do it.', 0),
           ('DAD', NY, NY + 1.5, 'HAPPY NEW YEAR!!', 1), ('DAD', GUYS, GUYS + 1.2, '...Guys?', 0), ('KID', KEYES, KEYES + 2.0, "I'm resting my eyes.", 0)]
SFXW = [(HORN, HORN + .55, 'PFWEEEE!', 'hn', -.08, 84), (CL1, CL2 + .5, 'CLANG! CLANG!', 'cl', .07, 88), (BLAST - 1.5, BLAST - 1.05, '3!', 'n3', -.1, 120), (BLAST - 1.0, BLAST - .55, '2!', 'n2', .08, 130),
        (BLAST - .5, BLAST - .05, '1!', 'n1', -.06, 140), (BLAST, BLAST + .55, 'FWOOOMP!!', 'fw', -.08, 112), (BONK, BONK + .5, 'BONK!', 'bk', .1, 96)]
TAGS = [(-.3, 2.6, "NEW YEAR'S EVE, 11:58 PM"), (BLAST + .1, BLAST + 2.3, '12:00 AM'), (KEYES - .3, T + .2, 'HOLIDAY CHAOS #2')]
SLOW = .5
SFXW = [(a, b + .5 * (w not in ('n3', 'n2', 'n1')), s_, w, r, z) for a, b, s_, w, r, z in SFXW]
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
def rotp(p, piv, r): dx, dy = p[0] - piv[0], p[1] - piv[1]; return piv[0] + dx * math.cos(r) - dy * math.sin(r), piv[1] + dx * math.sin(r) + dy * math.cos(r)
WHITE = mix('paper', (1, 1, 1), .55); WOOD = mix('orange', 'brick', .45); LAV = mix(mix('navy', 'brick', .48), (1, 1, 1), .6); LAV2 = mix(mix('navy', 'brick', .48), (1, 1, 1), .5)
BAND = mix(mix('navy', 'teal', .45), (1, 1, 1), .68); SOFAC = mix('yellow', 'paper', .22); FLOORC = mix(mix('yellow', 'orange', .3), 'paper', .5); RUGC = mix('teal', 'paper', .45)
NIGHT0 = mix('navy', 'ink', .35); NIGHT1 = mix('navy', 'teal', .35)

# ============================================================ props
def party_hat(c, R, rot=.22, cl='orange', st='yellow'):
    c.save(); c.rotate(rot); P = [(-R * .5, -R * .78), (R * .5, -R * .78), (0, -R * 2.0)]; poly(c, P); fill(c, cl, keep=True); stroke(c, 6)
    c.save(); poly(c, P); c.clip()
    for k in range(4): y = -R * (.95 + .27 * k); ln(c, [(-R * .6, y + 14), (R * .6, y - 14)], 9, st)
    c.restore(); poly(c, P); stroke(c, 6); ell(c, 0, -R * 2.05, R * .17, R * .17); fill(c, st, keep=True); stroke(c, 5); c.restore()
def bowl(c, x, y, a=0., full=True):
    """popcorn bowl, (x, y) = centre, upright"""
    c.save(); c.translate(x, y); c.rotate(a)
    if full:
        for k in range(9): r = random.Random(k + 7); px, py = r.uniform(-48, 48), -26 - r.uniform(0, 26) * (1 - abs(r.uniform(-1, 1)) * .4); ell(c, px, py, 16, 13); fill(c, mix('paper', (1, 1, 1), .5), keep=True); stroke(c, 4)
    inked(c, [(-66, -24), (66, -24), (46, 28), (-46, 28)], 'teal', 7, hard=True); ln(c, [(-60, -10), (60, -10)], 6, 'yellow'); c.restore()
def bowl_hat(c, R):
    c.save(); c.rotate(-.12); inked(c, [(-R * .98, -R * .55), (R * .98, -R * .55), (R * .7, -R * 1.25), (-R * .7, -R * 1.25)], 'teal', 7, hard=True); ln(c, [(-R * .9, -R * .7), (R * .9, -R * .7)], 6, 'yellow')
    for k, (px, py) in enumerate(((-R * .9, -R * .45), (R * .5, -R * .4), (R * .95, -R * .2), (-R * .3, -R * 1.33))): ell(c, px, py, 14, 12); fill(c, mix('paper', (1, 1, 1), .5), keep=True); stroke(c, 4)
    c.restore()
def lid(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, 52, 13); fill(c, mix('paper', 'navy', .25), keep=True); stroke(c, 6); ell(c, 0, -14, 13, 8); fill(c, 'ink'); ln(c, [(-30, -4), (14, -8)], 4, (1, 1, 1), .8); c.restore()
CL_ = 270
def cannon(c, x, y, a, spent=False):
    """(x, y) = the back end (twist ring), a = direction it points"""
    c.save(); c.translate(x, y); c.rotate(a); r = 44; inked(c, [(0, -r), (CL_, -r - 6), (CL_, r + 6), (0, r)], 'yellow', 7, hard=True)
    c.save(); poly(c, [(0, -r), (CL_, -r - 6), (CL_, r + 6), (0, r)]); c.clip()
    for k in range(6): ln(c, [(40 + 48 * k, r + 10), (70 + 48 * k, -r - 10)], 12, 'orange')
    c.restore(); poly(c, [(0, -r), (CL_, -r - 6), (CL_, r + 6), (0, r)]); stroke(c, 7)
    box(c, -34, -r - 4, 40, 2 * r + 8, 'brick', 6); ell(c, CL_, 0, 14, r + 6); fill(c, 'ink' if spent else 'paper', keep=True); stroke(c, 6)
    if not spent:
        for k in range(3): ln(c, [(CL_ - 4, -24 + 22 * k), (CL_ + 6, -20 + 22 * k)], 5, ('orange', 'teal', 'brick')[k])
    c.restore()
def horn_curl(c, p0, ang, ext, s=1.0, cl='orange'):
    """a party blower: ext 0 = curled up, 1 = fully out"""
    L = (24 + 230 * ext) * s; pts = [p0]; a = ang; seg_ = 8 * s; rem = (1 - ext) * 3.2
    n = int(L / seg_)
    for i in range(n): pts.append((pts[-1][0] + seg_ * math.cos(a), pts[-1][1] + seg_ * math.sin(a)))
    k = 0
    while rem > 0 and k < 40: a += .32; rem -= .1; pts.append((pts[-1][0] + seg_ * .85 * math.cos(a), pts[-1][1] + seg_ * .85 * math.sin(a))); k += 1
    c.new_path(); [c.line_to(*p) for p in pts]; stroke(c, 22 * s); c.new_path(); [c.line_to(*p) for p in pts]; stroke(c, 13 * s, cl)
    box(c, p0[0] - 12 * s, p0[1] - 7 * s, 24 * s, 14 * s, 'yellow', 4)
    if ext > .85: e = pts[-1]; [ln(c, [(e[0] + 18 * math.cos(ang + d), e[1] + 18 * math.sin(ang + d)), (e[0] + 40 * math.cos(ang + d), e[1] + 40 * math.sin(ang + d))], 5) for d in (-.6, 0, .6)]

# ============================================================ the painted world (static)
def window_sky(c, x, y, w, h):
    vgrad(c, x, y, w, h, NIGHT0, NIGHT1)
def window(c):
    x, y, w, h = WIN; box(c, x - 40, y - 40, w + 80, h + 80, WHITE, 8); window_sky(c, x, y, w, h)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    for k in range(40): r = random.Random(k + 300); ell(c, x + r.uniform(0, w), y + r.uniform(0, h * .6), 3, 3); fill(c, (1, 1, 1), .75)
    ell(c, x + w - 120, y + 120, 46, 46); fill(c, mix('paper', (1, 1, 1), .5)); ell(c, x + w - 100, y + 110, 40, 40); fill(c, NIGHT0, .9)          # a crescent moon
    for k in range(9):                                                                     # the city skyline with lit windows
        r = random.Random(k + 40); bx = x - 20 + k * 85; bh = r.uniform(140, 330); rect(c, bx, y + h - bh, 80, bh, mix('navy', 'ink', .55))
        for i in range(2):
            for j in range(int(bh / 50)):
                if r.random() < .45: rect(c, bx + 14 + 34 * i, y + h - bh + 18 + 50 * j, 18, 22, mix('yellow', 'paper', .3), .9)
    c.restore()
    ln(c, [(x + w / 2, y), (x + w / 2, y + h)], 14); ln(c, [(x + w / 2, y), (x + w / 2, y + h)], 7, WHITE); ln(c, [(x, y + h * .45), (x + w, y + h * .45)], 14); ln(c, [(x, y + h * .45), (x + w, y + h * .45)], 7, WHITE)
    box(c, x - 70, y + h + 20, w + 140, 30, WHITE, 7)
def garland(c):
    """pennants over the window, one letter each, and streamers"""
    s_ = 'HAPPY NEW YEAR'; x0, x1, y0 = WIN[0] - 120, WIN[0] + WIN[2] + 120, WIN[1] - 110; n = len(s_)
    c.new_path(); [c.line_to(lerp(x0, x1, i / 40), y0 + 60 * math.sin(math.pi * i / 40)) for i in range(41)]; stroke(c, 5)
    c.select_font_face('Anton'); c.set_font_size(40)
    for i, ch in enumerate(s_):
        if ch == ' ': continue
        u = (i + .5) / n; px = lerp(x0, x1, u); py = y0 + 60 * math.sin(math.pi * u); poly(c, [(px - 30, py), (px + 30, py), (px, py + 78)]); fill(c, ('orange', 'teal', 'yellow', 'brick')[i % 4], keep=True); stroke(c, 5)
        e = c.text_extents(ch); c.move_to(px - e.width / 2 - e.x_bearing, py + 42); c.set_source_rgb(*col('paper' if i % 4 != 2 else 'ink')); c.show_text(ch)
    for k, sx in enumerate((-850, -520, 1080, 1380)):                                         # curly streamers from the ceiling
        c.new_path(); [c.line_to(sx + 26 * math.sin(i * .7), TOP + 200 + i * 22) for i in range(26)]; stroke(c, 14); c.new_path(); [c.line_to(sx + 26 * math.sin(i * .7), TOP + 200 + i * 22) for i in range(26)]; stroke(c, 7, ('orange', 'teal', 'yellow', 'brick')[k])
def tv(c):
    box(c, TVX - 190, -330, 380, 330, WOOD, 8); [box(c, TVX - 170 + 185 * i, -300, 155, 270, mix(WOOD, 'paper', .25), 5) for i in range(2)]; [ell(c, TVX - 30 + 60 * i, -170, 9, 9) or fill(c, 'yellow') for i in range(2)]
    box(c, TVX - 190, -700, 380, 300, 'ink', 8); ln(c, [(TVX - 40, -400), (TVX - 60, -332)], 10); ln(c, [(TVX + 40, -400), (TVX + 60, -332)], 10)
def toybox(c):
    x = BOXX; box(c, x - 120, -230, 240, 230, 'orange', 8); rect(c, x - 120, -230, 240, 50, 'brick'); box(c, x - 120, -230, 240, 50, 'brick', 7); star5_(c, x, -110, 40, 'yellow')
    inked(c, [(x - 90, -228), (x - 60, -300), (x - 20, -250)], 'teal', 6); ell(c, x + 50, -262, 36, 36); fill(c, 'yellow', keep=True); stroke(c, 6)        # toys sticking out
def lamp(c):
    x = -1000; ln(c, [(x, -20), (x, -900)], 12); ell(c, x, -10, 70, 16); fill(c, 'ink'); inked(c, [(x - 110, -900), (x + 110, -900), (x + 70, -1060), (x - 70, -1060)], mix('yellow', 'paper', .35), 7, hard=True)
def clock(c):
    x, y = 1080, -1160; ell(c, x, y, 92, 92); fill(c, 'ink'); ell(c, x, y, 80, 80); fill(c, WHITE)
    for k in range(12): a = k * math.pi / 6; ell(c, x + 64 * math.cos(a), y + 64 * math.sin(a), 5, 5); fill(c, 'ink')
def sofa_back(c):
    x = SOFA; inked(c, [(x - 270, -170), (x - 285, -520), (x - 240, -560), (x + 240, -560), (x + 285, -520), (x + 270, -170)], SOFAC, 8, k=.3)
    for e in (-1, 1): inked(c, [(x + e * 125 - 110, -520), (x + e * 125 + 110, -520), (x + e * 125 + 105, -250), (x + e * 125 - 105, -250)], mix(SOFAC, 'paper', .1), 6, k=.4)
    inked(c, [(x + 120, -470), (x + 240, -480), (x + 250, -360), (x + 130, -350)], 'teal', 6, k=.4); star5_(c, x + 190, -415, 34, 'yellow')
def sofa_front(c):
    x = SOFA; cl = mix(SOFAC, 'paper', .08)
    inked(c, [(x - 260, -240), (x + 260, -240), (x + 260, -40), (x - 260, -40)], cl, 8, hard=True); ln(c, [(x, -236), (x, -60)], 5, 'ink', .4)
    for e in (-1, 1): inked(c, [(x + e * 290 - 50, -360), (x + e * 290 + 50, -360), (x + e * 290 + 52, -40), (x + e * 290 - 52, -40)], mix(cl, 'orange', .12), 8, k=.25); ell(c, x + e * 290, -360, 52, 22); fill(c, mix(cl, 'paper', .12)); stroke(c, 6)
    for e in (-1, 1): ln(c, [(x + e * 280, -40), (x + e * 280, -10)], 14)
def balloons(c, t):
    for k, (bx, by, cl) in enumerate(((SOFA + 300, -980, 'brick'), (SOFA + 360, -900, 'teal'), (SOFA + 250, -860, 'yellow'))):
        sx, sy = bx + 14 * math.sin(t * 1.3 + k), by + 10 * math.sin(t * 1.7 + 2 * k); c.new_path(); [c.line_to(lerp(sx, SOFA + 290, i / 12) + 10 * math.sin(i * .9 + t), lerp(sy + 80, -380, i / 12)) for i in range(13)]; stroke(c, 3)
        ell(c, sx, sy, 62, 76); fill(c, cl, keep=True); stroke(c, 6); ell(c, sx - 22, sy - 30, 10, 18, -.4); fill(c, (1, 1, 1), .6); poly(c, [(sx - 9, sy + 80), (sx + 9, sy + 80), (sx, sy + 70)]); fill(c, cl, keep=True); stroke(c, 4)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: pale lavender with soft dots, a clean cool-blue band behind the cast, white rail
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, LAV, LAV2)
    for i in range(int((X1 - X0) / 80) + 1):
        for j in range(int((-560 - TOP) / 80)): ell(c, X0 + 80 * i + 40 * (j % 2), TOP + 80 * j, 5, 5); fill(c, (1, 1, 1), .5)
    rect(c, X0, -560, X1 - X0, 480, BAND); ln(c, [(X0, -566), (X1, -566)], 12); ln(c, [(X0, -568), (X1, -568)], 5, WHITE)
    for i in range(int((X1 - X0) / 150) + 1): box(c, X0 + 150 * i + 18, -520, 114, 400, mix(BAND, (1, 1, 1), .22), 3)
    window(c); garland(c); lamp(c); clock(c)
    # ---- right: the kitchen arch (warm light), a little shelf with a plant
    ax = 1300; box(c, ax - 20, -1060, 290, 1000, WHITE, 8); vgrad(c, ax, -1040, 250, 980, mix('yellow', 'paper', .45), mix('orange', 'paper', .55))
    box(c, ax + 40, -620, 180, 24, WOOD, 6); [box(c, ax + 60 + 52 * i, -700, 36, 80, ('teal', 'brick', 'yellow')[i], 5) for i in range(3)]
    box(c, 860, -800, 200, 26, WOOD, 6); box(c, 900, -900, 90, 100, 'brick', 6); [inked(c, [(945, -900), (945 + 120 * math.cos(a), -900 - 140 * math.sin(a)), (945 + 50 * math.cos(a + .3), -900 - 80 * math.sin(a + .3))], mix('teal', 'ink', .15), 5) for a in np.linspace(.5, 2.6, 5)]
    # ---- left: framed photos over the TV
    for k, (px, py, pw, ph, cl) in enumerate(((-820, -1150, 150, 120, 'teal'), (-620, -1200, 120, 170, 'orange'), (-450, -1120, 110, 90, 'brick'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, WHITE, 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .35))
        ell(c, px - pw * .15, py, 14, 14); fill(c, 'skin'); ell(c, px + pw * .15, py + 6, 11, 11); fill(c, 'skin')
    # ---- floor: honey planks, a round teal rug
    vgrad(c, X0, SEAM, X1 - X0, 700, mix(FLOORC, (1, 1, 1), .15), FLOORC)
    for j in range(9): yy = SEAM + 700 * (j / 9) ** 1.45; ln(c, [(X0, yy), (X1, yy)], 3, mix(FLOORC, 'brick', .3), .6)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, 300, 30, 620, 70); fill(c, RUGC, keep=True); stroke(c, 7); ell(c, 300, 30, 540, 52); stroke(c, 5, 'yellow')
    tv(c); toybox(c); sofa_back(c)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: warm lamp on the left, warm kitchen glow on the right, cool night from the window
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.02, 1.01, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-1000, -900, 500, 600, .12, (1, .88, .66)); pool(1400, -500, 450, 600, .1, (1, .9, .7)); pool(560, -1100, 500, 400, .05, (.85, .9, 1))
    L *= (1 - .07 * np.clip((-1300 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_midnight.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
def dad_pos(t):
    """feet (x, y), seated?"""
    if t < LAUNCH: return DADX, DADY, True
    if t < LANDD: x, y, u = arc(t, LAUNCH, LANDD, (DADX, DADY), (DADX, DADY), 380); return x, y, False
    if t < STAND0: return DADX, DADY, True
    if t < STAND1: x, y, u = arc(t, STAND0, STAND1, (DADX, DADY), (DST, 0), 150); return x, y, False
    return DST, 0, False
def kid_x(t): return glide(t, [(0, KD0), (KRUN0, KD0), (KRUN1, BOXX - 10), (DRAG0, BOXX - 10), (DRAG1, AIMX), (BLAST, AIMX), (BLAST + .45, KREX), (KW0, KREX), (KW1, DADX), (T, DADX)])
def kid_y(t):
    if BLAST < t < BLAST + .45: return -50 * math.sin(math.pi * (t - BLAST) / .45)
    if t < FLOP0: return 0
    u = clamp((t - FLOP0) / (FLOP - FLOP0)); return -150 * ease(u) - 70 * math.sin(math.pi * u)
def kid_seated(t): return t >= FLOP0 + .12
def kid_walking(t): return KRUN0 - .05 < t < KRUN1 + .1 or DRAG0 - .05 < t < DRAG1 + .1 or KW0 - .05 < t < KW1 + .1
def mom_x(t): return glide(t, [(0, 1500), (MW0, 1500), (MW1, MD0), (MSIT0, MD0), (MSIT1, 720), (T, 720)])
def mom_y(t): return -80 * ease((t - MSIT0) / (MSIT1 - MSIT0))
def mom_seated(t): return t >= MSIT0 + .3
def mom_walking(t): return MW0 - .05 < t < MW1 + .1
WK = Walker(kid_x, T, KID['cyc']); WM = Walker(mom_x, T, MOM['cyc'])
ASLEEP = dict(crouch=.4, lean=-.12, tilt=.25, yaw=-.2, px=-.2, open=.06, ms=.2, mw=.3, mo=.1, brow=.2, bh=.1, py=.3, lx=-60, ly=95, rx=70, ry=95, lg=.6, rg=.6)
DK = Track({**BASE, **ASLEEP}, [
    (JOLT, dict(open=1.6, brow=1, bh=1, lean=.06, tilt=0, mo=.3, lx=-150, ly=-120, rx=150, ry=-130, lg=.2, rg=.2, py=-.6, yaw=-.5, px=-.8), .1),
    (JOLT + .35, dict(ms=.6, mw=.45, open=1.15, mo=0, lx=-90, ly=40, rx=90, ry=40, lg=.6, rg=.6, py=0), .3),
    (SAG0, dict(open=.45, ms=.1, brow=-.2, tilt=.1, lean=-.05), .5), (SAG1, dict(ASLEEP), .5),
    (CL1, dict(brow=.6, tilt=.12, py=-.2), .08), (CL2 + .2, dict(brow=.3), .3),
    (EYES - .1, dict(rx=130, ry=-70, rg=.25, ms=.7, mw=.42, brow=.8, bh=.6, tilt=.05, lean=-.05), .25), (ECL, dict(rx=70, ry=95, rg=.6, ms=.2, brow=.2, bh=.1, tilt=.25, lean=-.12), .5),
    (LAUNCH, dict(open=1.8, brow=1, bh=1, mo=.5, lx=-170, ly=-200, rx=170, ry=-210, lg=.1, rg=.1, crouch=.12, lean=0, tilt=0, yaw=0, px=0, py=-1), .08),
    (LANDD, dict(crouch=.4, open=1.5, mo=.2, lx=-110, ly=40, rx=110, ry=40, lg=.6, rg=.6, py=0), .12),
    (BONK, dict(open=1.0, brow=-.4, bh=0, mo=0, ms=-.3, mw=.3), .08), (BONK + .8, dict(open=1.35, brow=.5, bh=.6, yaw=-.4, px=-.6), .4),
    (STAND0, dict(crouch=.15, lean=-.05, yaw=0, px=0), .15), (STAND1, dict(crouch=0, lean=0), .2),
    (NY - .05, dict(**F_, lx=-170, ly=-230, rx=170, ry=-240, lg=.2, rg=.2, open=1.4, ms=1, mw=.55, mo=.3, brow=.8, bh=.8, py=-.6), .15),
    (NY + 1.6, dict(lx=-90, ly=40, rx=90, ry=30, lg=.6, rg=.6, ms=.6, mo=0, py=0), .4), (20.6, dict(**R_, open=1.1, ms=.4, brow=.3), .4),
    (GUYS, dict(open=1.1, brow=.5, bh=.7, ms=-.1, mw=.35, lean=.05, rx=150, ry=-50, rg=.3), .3),
    (KEYES + .3, dict(open=.55, brow=-.6, bh=0, ms=-.3, mw=.3, lean=0), .3), (24.6, dict(rx=90, ry=30, rg=.6), .4)])
MK = Track({**BASE, **L_, 'open': 1, 'ms': .4, 'mw': .4, 'brow': .2, 'bh': .2, 'lx': -80, 'ly': 70, 'rx': 80, 'ry': 70, 'lg': .9, 'rg': .9}, [
    (CL1 - .25, dict(lx=-150, ly=-110, rx=130, ry=-100, brow=-.6, open=.85, ms=.6, mw=.45, lean=-.05), .1), (CL1, dict(lx=-30, ly=-100, rx=30, ry=-95, lean=.04), .05), (CL1 + .17, dict(lx=-150, ly=-110, rx=130, ry=-100, lean=-.04), .08),
    (CL2, dict(lx=-30, ly=-100, rx=30, ry=-95, lean=.04), .05), (CL2 + .25, dict(lx=-80, ly=70, rx=80, ry=70, lean=0), .3),
    (EYES + .7, dict(open=.45, brow=-.8, bh=0, ms=-.4, mw=.3), .3), (IDEA - .3, dict(lean=.1, py=.3), .5),
    (MUFF, dict(lx=-110, ly=-150, rx=-40, ry=-150, lg=.9, rg=.9, ms=.9, mw=.5, open=.9, brow=.4, bh=.5, lean=0, py=0), .3),
    (BLAST, dict(open=1.7, brow=1, bh=1, mo=.4, lean=-.2, lx=-150, ly=-180, rx=150, ry=-190, lg=.2, rg=.2, py=-.6), .08),
    (BLAST + 1.3, dict(open=1.15, mo=0, lean=0, lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, ms=.3, py=0), .4),
    (NY + .2, dict(ms=.6, mw=.45, open=.8, brow=.3), .4), (YAWN + .2, dict(open=.25, mo=.6, brow=.4), .3), (YAWN + 1.0, dict(mo=0, open=.4), .3),
    (MSIT0, dict(**F_, crouch=.45, lean=-.1, lx=-50, ly=60, rx=50, ry=60, lg=.6, rg=.6), .4), (MSIT1, dict(open=.05, tilt=.3, ms=.2, mo=.1, brow=.2, bh=.1, py=.3), .5)])
KK = Track({**BASE, **R_, 'open': 1.25, 'ms': -.2, 'mw': .42, 'brow': .8, 'bh': .6, 'lx': -60, 'ly': 70, 'rx': 40, 'ry': -50, 'lg': .55, 'rg': .9, 'lean': .08, 'py': -.3}, [
    (HORN - .12, dict(lean=-.06), .06), (HORN, dict(lean=.22, open=.6, brow=.2), .06), (HORN + .6, dict(lean=.05, open=1.3, ms=.8, mw=.5, brow=.6, bh=.8), .25),
    (SAG1, dict(brow=-.6, bh=0, open=.8, ms=-.4, mw=.35), .3), (CL1 - .1, dict(lx=-30, ly=-160, rx=30, ry=-160, lg=.4, rg=.4, open=.6, ms=-.5), .1), (EYES + .4, dict(lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55, open=.75, brow=-.8), .3),
    (IDEA, dict(yaw=-.2, px=-.3, py=0, ms=1, mw=.55, brow=.5, bh=.9, open=1.0), .3), (COUNT, dict(**L_, open=1.45, brow=1, bh=1, ms=-.2), .15),
    (KRUN0, dict(lean=-.18), .15), (KRUN1, dict(lean=0), .2), (GRAB - .15, dict(crouch=.3, lean=-.15), .12), (GRAB + .25, dict(crouch=0, lean=0), .2),
    (DRAG0 - .1, dict(**R_, lean=-.14, ms=.8, mw=.5, open=1.1, brow=.4), .2), (AIM, dict(crouch=.18, lean=-.08, brow=-.9, bh=0, open=.85, ms=.7, mw=.5, py=-.1), .3),
    (BLAST, dict(crouch=.45, lean=-.4, open=1.7, brow=1, bh=1, mo=.4, py=-.6), .08), (KREC, dict(crouch=.62, lean=-.1, lx=-100, ly=60, rx=100, ry=60, lg=.55, rg=.55, open=.8, mo=0, ms=.2), .15),
    (KUP, dict(crouch=0, lean=0, open=1.1, ms=.5, mw=.45, brow=.3, bh=.5, py=0, lx=-60, ly=70, rx=60, ry=70), .35),
    (YAWN, dict(**F_, open=.15, mo=1, brow=.4, bh=.6, lx=-100, ly=-160, rx=100, ry=-170, lg=.3, rg=.3, lean=-.05), .3), (YAWN + .7, dict(mo=0, open=.25, lx=-40, ly=90, rx=40, ry=90, lg=.55, rg=.55, lean=0), .35),
    (KW0 - .1, dict(**R_, lean=.12, open=.22, ms=.3, brow=.1, bh=.2), .3), (FLOP0, dict(**F_, crouch=.35, lean=-.18, tilt=-.3, open=.04, ms=.3, mo=.12, lx=-70, ly=50, rx=70, ry=50, py=.3), .2)])
def fin(P, who, t, W_, sw=1.0):
    ft, w_, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w_) * (1 if who != 'KID' else .8); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w_)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft, sg
def land(t, ts, a=.15):
    return sum(-a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 26) for t0 in ts if t0 < t < t0 + .6)
def dad_asleep(t): return t < JOLT or SAG1 + .3 < t < LAUNCH
def kid_asleep(t): return t > FLOP
def snore(t, ph=0): return max(0, math.sin(t * 2.1 + ph))
def dad_p(t):
    p, ft, sg = fin(DK(t), 'DAD', t, None, 0)
    if dad_asleep(t): s_ = math.sin(t * 2.1); p['sq'] += .02 * s_; p['dy'] -= 3 * s_
    p['sq'] += land(t, (LANDD, BONK, STAND1), .15)
    if NY < t < NY + 1.4: p['dy'] -= 14 * abs(math.sin((t - NY) * 7))                                    # jumping for joy
    return p, ft
def mom_p(t):
    p, ft, sg = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, .6)
    if MSIT1 < t: s_ = math.sin(t * 1.9 + 1); p['sq'] += .015 * s_; p['dy'] -= 2 * s_
    return p, ft
def kid_p(t):
    p, ft, sg = fin(KK(t), 'KID', t, WK if kid_walking(t) else None, .6)
    if DRAG0 < t < DRAG1: p['dy'] -= 4 * abs(math.sin(t * 9))                                            # heavy!
    if KW0 < t < KW1: p['tilt'] += .12 * math.sin(t * 4); p['lean'] += .05 * math.sin(t * 2.5)               # sleep-walking
    if kid_asleep(t): s_ = math.sin(t * 2.3); p['sq'] += .02 * s_; p['dy'] -= 2 * s_
    p['sq'] += land(t, (KREC, FLOP), .16); return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dad_x(t): return dad_pos(t)[0]
def dad_y(t): return dad_pos(t)[1]
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), dad_y(t))['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), mom_y(t))['head']
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), mom_y(t))
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t))['head']
def mouth_of(ch, hd, p): return hd[0] + ch['R'] * .55 * clamp(p['yaw'], -1, 1), hd[1] + ch['R'] * .42

# ============================================================ the confetti cannon
CANNON0 = (BOXX - 70, -8, -1.2); AIMA = -.45
def cannon_at(t):
    """(back x, back y, angle, held?)"""
    kx, ky = kid_x(t), kid_y(t)
    if t < GRAB: return (*CANNON0, False)
    carry = (kx - 110, ky - 112, -.08)
    if t < GRAB + .3: u = ease((t - GRAB) / .3); return lerp(CANNON0[0], carry[0], u), lerp(CANNON0[1], carry[1], u), lerp(CANNON0[2], carry[2], u), True
    if t < AIM: return (*carry, True)
    if t < BLAST: u = ease((t - AIM) / .5); return kx - 110 - 10 * u, ky - 112 - 6 * u, lerp(-.08, AIMA, u), True
    if t < KREC + .1: r = 1 - spring(t - BLAST, .5, .4); return kx - 120, ky - 118 + 30 * (t - BLAST), AIMA - .55 * math.sin(math.pi * clamp((t - BLAST) / .35)), True
    if t < KREC + .35: u = ease((t - KREC - .1) / .25); a0 = (kid_x(KREC + .1) - 120, kid_y(KREC + .1) - 118 + 30 * (KREC + .1 - BLAST), AIMA); return lerp(a0[0], KREX + 40, u), lerp(a0[1], -40, u), lerp(a0[2], -.04, u), False
    return KREX + 40, -40, -.04, False
def cannon_mouth(t): x, y, a, _ = cannon_at(t); return x + CL_ * math.cos(a), y + CL_ * math.sin(a)
def cannon_hands(t):
    x, y, a, held = cannon_at(t)
    if not held: return None
    return {'l': (x + 55 * math.cos(a) + 40 * math.sin(a), y + 55 * math.sin(a) - 40 * math.cos(a) + 50), 'r': (x + 175 * math.cos(a), y + 175 * math.sin(a) + 40)}

# ============================================================ physics props (live from frame 1): the popcorn bowl, Dad's party hat, Mom's two lids
import pymunk
w = K.World(T, floor=10)
for xw in (X0 + 30, X1 - 30): _wl = pymunk.Segment(w.s.static_body, (xw, -2400), (xw, 100), 20); _wl.elasticity = .3; w.s.add(_wl)
_seat = pymunk.Segment(w.s.static_body, (SOFA - 250, -235), (SOFA + 250, -235), 6); _seat.friction = .9; _seat.elasticity = .2; w.s.add(_seat)
BOWL0 = (SOFA - 290, -398)
w.body('bowl', [(-66, -24), (66, -24), (46, 28), (-46, 28)], *BOWL0, .5, .2, rough=.9, hold=True)
w.body('dhat', [(-36, 30), (36, 30), (0, -70)], 0, -3000, .15, .35, rough=.9, hold=True)
w.body('lidL', [(-52, -12), (52, -12), (52, 12), (-52, 12)], 0, -3200, .3, .45, rough=.6, hold=True)
w.body('lidR', [(-52, -12), (52, -12), (52, 12), (-52, 12)], 0, -3400, .3, .45, rough=.6, hold=True)
for b_ in w.b.values():
    for q_ in b_.shapes: q_.filter = pymunk.ShapeFilter(group=1)
def _aim_bowl():
    hd = dhead(BONK); ft = BONK - (BLAST + .03); tgt = (hd[0] - 4, hd[1] - DAD['R'] * .9); return (tgt[0] - BOWL0[0]) / ft, (tgt[1] - BOWL0[1] - 1600 * ft * ft) / ft
def _go_bowl(): vx, vy = _aim_bowl(); b = w.b['bowl']; b.hold = False; b.velocity = (vx, vy); b.angular_velocity = 7.2
def _go_hat():
    b = w.b['dhat']; h = dhead(LAUNCH + .12); b.hold = False; b.position = (h[0], h[1] - DAD['R'] * 1.4); b.velocity = (-520, -900); b.angular_velocity = -8
def _go_lid(k, vx):
    def f(): b = w.b['lidL' if k == 0 else 'lidR']; h = mhands(BLAST + .12)[k]; b.hold = False; b.position = h; b.velocity = (vx, -300); b.angular_velocity = 6 * (1 if vx > 0 else -1)
    return f
w.ev += [(BLAST + .03, _go_bowl), (LAUNCH + .12, _go_hat), (BLAST + .12, _go_lid(0, -240)), (BLAST + .13, _go_lid(1, 260))]
w.bake()
def prop_at(name, t):
    if name == 'bowl':
        if t < BONK + .02: return w.at('bowl', t)
        return None                                                                         # on Dad's head from now on (drawn as his hat)
    if name == 'dhat': return w.at('dhat', t) if t >= LAUNCH + .12 else None
    if name in ('lidL', 'lidR'): return w.at(name, t) if t >= BLAST + .12 else None

# ============================================================ confetti + popcorn (analytic, they stay where they land)
def _mk_conf():
    r = np.random.default_rng(11); n = 150; mx, my = cannon_mouth(BLAST)
    a = AIMA + r.normal(0, .22, n) - .1; v = r.uniform(900, 2300, n); t0 = BLAST + r.uniform(0, .08, n)
    return dict(n=n, x0=mx, y0=my, vx=v * np.cos(a), vy=v * np.sin(a), t0=t0, vt=r.uniform(150, 260, n), ph=r.uniform(0, 6.3, n), om=r.uniform(4, 11, n), cl=r.integers(0, 4, n), fy=r.uniform(-4, 40, n), sz=r.uniform(.7, 1.3, n))
CF = _mk_conf()
def conf_pos(t):
    tau = np.maximum(0, t - CF['t0']); k = 2.3; e = (1 - np.exp(-k * tau)) / k
    x = CF['x0'] + CF['vx'] * e + 26 * np.sin(tau * 3 + CF['ph']) * np.clip(tau - .4, 0, 1); y = CF['y0'] + CF['vy'] * e + CF['vt'] * (tau - e)
    fl = np.where((x > SOFA - 260) & (x < SOFA + 260), -238 + CF['fy'] * .1, CF['fy']); landed = y >= fl; y = np.minimum(y, fl)
    return x, y, landed, tau
def _mk_pop():
    r = np.random.default_rng(5); n = 16; return dict(vx=r.uniform(-420, 420, n), vy=r.uniform(-700, -250, n), ph=r.uniform(0, 6, n), fy=r.uniform(-4, 30, n))
PC = _mk_pop()
def pop_pos(t):
    hd = dhead(BONK); tau = max(0, t - BONK); x = hd[0] + PC['vx'] * tau; y = hd[1] - 80 + PC['vy'] * tau + 1500 * tau * tau
    fl = np.where((x > SOFA - 260) & (x < SOFA + 260), -238, PC['fy']); return x, np.minimum(y, fl)

# ============================================================ camera
CAMX = [(0, 360), (HORN, 365), (SAG1, 420), (MW0, 500), (MW1, 590), (CL1, 600), (EYES, 560), (IDEA, 470), (COUNT, 360), (KRUN1, -180), (GRAB, -240), (DRAG1, -60), (DOIT, 60), (AIM, 120),
        (BLAST - .2, 175), (BLAST + .3, 165), (LANDD, 300), (BONK, 420), (17.2, 380), (NY, 250), (YAWN, 120), (KW1, 330), (FLOP, 400), (GUYS, 370), (T, 360)]
CAMZ = [(0, 1.06), (HORN, 1.08), (SAG1, 1.02), (MW1, .97), (CL1, 1.0), (EYES, 1.06), (COUNT, .98), (KRUN1, .96), (DRAG1, .96), (AIM, .98), (BLAST, .84), (LANDD, .9), (BONK, 1.02), (NY, 1.0),
        (KW1, .96), (FLOP, 1.0), (GUYS, 1.04), (T, 1.06)]
HITS = ((HORN, .03), (CL1, .04), (CL2, .05), (BLAST, .1), (LANDD, .05), (BONK, .12), (FLOP, .03))
PUNCH = ((HORN, .05), (CL1, .04), (CL2, .05), (BLAST, .06), (BONK, .11), (NY, .05))
STOPS = [(BONK, .20), (BLAST, .10)]
IMPACT = (BONK,)
ZOOM = .96 * 1.12
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0)
    cy = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z); sx, sy = K.shake(t, ((CL2, .35), (BLAST, .8), (LANDD, .4), (BONK, .9), (FLOP, .25)))
    return Cam(cx, cy, z, sx, sy)

# ============================================================ live set pieces
def tv_screen(c, t):
    x0, y0, ww, hh = TVX - 170, -684, 340, 268; rect(c, x0, y0, ww, hh, mix('navy', 'teal', .25))
    c.save(); c.rectangle(x0, y0, ww, hh); c.clip()
    if t < COUNT:
        for k in range(14): r = random.Random(k); px, py = x0 + r.uniform(0, ww), y0 + ((r.uniform(0, hh) + t * 60) % hh); rect(c, px, py, 10, 6, ('yellow', 'orange', 'paper', 'brick')[k % 4])
        ell(c, TVX, y0 + 120, 60, 60); fill(c, mix('paper', (1, 1, 1), .5), keep=True); stroke(c, 5)                  # the big ball, waiting
        for k in range(6): a = k * math.pi / 3; ln(c, [(TVX + 30 * math.cos(a), y0 + 120 + 30 * math.sin(a)), (TVX + 58 * math.cos(a), y0 + 120 + 58 * math.sin(a))], 4, 'teal')
        ln(c, [(TVX, y0), (TVX, y0 + 60)], 6, 'paper')
    else:
        n = 10 - int((t - COUNT) / .5); s_ = str(n) if n > 0 else '2027'; e = (t - COUNT) % .5 if n > 0 else t - BLAST; k = 1 + .25 * math.exp(-e * 10)
        c.select_font_face('Anton'); sz = (200 if n > 0 else 120) * k; c.set_font_size(sz); ex = c.text_extents(s_); c.move_to(TVX - ex.width / 2 - ex.x_bearing, y0 + hh / 2 + ex.height / 2); c.text_path(s_)
        c.set_source_rgb(*col('ink')); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(*col('yellow')); c.fill()
        if n <= 0:
            for k in range(5): a = t * 2 + k * 1.25; star5_(c, TVX + 130 * math.cos(a), y0 + 134 + 100 * math.sin(a), 18, ('orange', 'yellow', 'paper', 'teal', 'brick')[k])
    c.restore(); ell(c, x0 + 60, y0 + 40, 40, 20, -.4); fill(c, (1, 1, 1), .12)
def clock_hands(c, t):
    x, y = 1080, -1160; m = 58 + clamp(t / BLAST) * 2; a = -math.pi / 2 + m / 60 * 2 * math.pi; ah = -math.pi / 2 + (11 + m / 60) / 12 * 2 * math.pi
    ln(c, [(x, y), (x + 42 * math.cos(ah), y + 42 * math.sin(ah))], 10); ln(c, [(x, y), (x + 64 * math.cos(a), y + 64 * math.sin(a))], 7); ell(c, x, y, 9, 9); fill(c, 'orange')
def fireworks(c, t):
    x, y, ww, hh = WIN; c.save(); c.rectangle(x, y, ww, hh); c.clip()
    for k in range(9):
        t0 = BLAST + .15 + .75 * k + .2 * (k % 2); u = (t - t0) / 1.1
        if 0 < u < 1:
            r = random.Random(k + 90); cx_, cy_ = x + r.uniform(80, ww - 80), y + r.uniform(80, hh * .5); R = 150 * (1 - (1 - u) ** 3); cl = ('yellow', 'orange', 'teal', 'paper', 'brick')[k % 5]
            for i in range(14): a = i / 14 * 6.283 + k; p0 = R * .55; ln(c, [(cx_ + p0 * math.cos(a), cy_ + p0 * math.sin(a) + 30 * u * u), (cx_ + R * math.cos(a), cy_ + R * math.sin(a) + 30 * u * u)], 7 * (1 - u) + 2, cl, 1 - u * u)
            ell(c, cx_, cy_, 20 * (1 - u), 20 * (1 - u)); fill(c, (1, 1, 1), 1 - u)
    c.restore(); ln(c, [(x + ww / 2, y), (x + ww / 2, y + hh)], 14); ln(c, [(x + ww / 2, y), (x + ww / 2, y + hh)], 7, WHITE); ln(c, [(x, y + hh * .45), (x + ww, y + hh * .45)], 14); ln(c, [(x, y + hh * .45), (x + ww, y + hh * .45)], 7, WHITE)

# ============================================================ fx
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w_ * (1 - u * .6), q) for w_, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    hd = dhead(JOLT); rays(JOLT, hd[0], hd[1] - 40, 90, 170, 9, 'paper', .3, -3.1, -.05)
    for tt in (CL1, CL2): mh = mhands(tt); rays(tt, (mh[0][0] + mh[1][0]) / 2, (mh[0][1] + mh[1][1]) / 2, 50, 130, 8, 'yellow', .28, -3.14, 3.0)
    mx, my = cannon_mouth(BLAST); rays(BLAST, mx, my, 60, 230, 11, 'yellow', .4, -1.8, 1.0); dust(KREC, KREX, 0, 7, .8)
    hd = dhead(BONK); rays(BONK, hd[0], hd[1] - 90, 80, 170, 9, 'yellow', .4, -3.1, -.05); dust(STAND1, DST, 0, 6, .7)
    if BLAST < t < BLAST + .7:                                                             # the smoke puff at the mouth
        u = (t - BLAST) / .7
        for k in range(6): r = random.Random(k + 3); px = mx + 60 * u * math.cos(AIMA + r.uniform(-.8, .8)) * r.uniform(1, 2.5); py = my + 60 * u * math.sin(AIMA + r.uniform(-.8, .8)) * r.uniform(1, 2.5) - 30 * u; R = 50 * (.4 + u) * r.uniform(.7, 1.1)
        for k in range(6): r = random.Random(k + 3); px = mx + 70 * u * r.uniform(-1, 2); py = my - 40 * u * r.uniform(0, 2); R = 46 * (.4 + u) * r.uniform(.7, 1.1); ell(c, px, py, R + 5, R + 5); fill(c, 'ink', .5 * (1 - u)); ell(c, px, py, R, R); fill(c, mix('paper', (1, 1, 1), .5), .9 * (1 - u))
    if BONK + .3 < t < NY - .2:                                                            # little stars round Dad's bowl
        h = dhead(t)
        for k in range(3): a = t * 4 + k * 2.1; star5_(c, h[0] + 110 * math.cos(a), h[1] - 150 + 26 * math.sin(a), 20, 'ink'); star5_(c, h[0] + 110 * math.cos(a), h[1] - 150 + 26 * math.sin(a), 14, 'yellow')
    for who, on, hf in (('DAD', dad_asleep, dhead), ('KID', kid_asleep, khead), ('MOM', lambda t: t > MSIT1 + .2, mhead)):     # zzz
        if on(t) and not (who == 'DAD' and EYES - .2 < t < ECL + .3):
            h = hf(t)
            for k in range(2):
                u = ((t * .5 + k * .5 + len(who) * .2) % 1); x, y = h[0] + 70 + 60 * u + 12 * math.sin(u * 9), h[1] - 90 - 120 * u; c.select_font_face('Anton'); c.set_font_size(36 + 22 * u); c.move_to(x, y); c.text_path('z')
                c.set_source_rgba(*col('ink'), math.sin(math.pi * u)); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgba(*col('paper'), math.sin(math.pi * u)); c.fill()

def draw_confetti(c, t):
    if t < BLAST: return
    x, y, ld, tau = conf_pos(t); cls = ('yellow', 'orange', 'teal', 'brick')
    for i in range(CF['n']):
        if tau[i] <= 0: continue
        a = CF['ph'][i] + (CF['om'][i] * min(tau[i], 3) if not ld[i] else 0); sq = abs(math.cos(CF['ph'][i] + tau[i] * CF['om'][i] * .7)) if not ld[i] else .45; s = CF['sz'][i]
        c.save(); c.translate(x[i], y[i]); c.rotate(a); c.rectangle(-13 * s, -7 * s * max(.15, sq), 26 * s, 14 * s * max(.15, sq)); c.set_source_rgb(*col('ink')); c.set_line_width(3); c.stroke_preserve(); c.set_source_rgb(*col(cls[CF['cl'][i]])); c.fill(); c.restore()
def draw_popcorn(c, t):
    if t < BONK: return
    x, y = pop_pos(t)
    for i in range(len(x)): ell(c, x[i], y[i], 13, 11, PC['ph'][i]); fill(c, mix('paper', (1, 1, 1), .5), keep=True); stroke(c, 4)

# ============================================================ frame
BG = None
def dad_hat_fn(t):
    if t < LAUNCH + .12: return lambda c, R: party_hat(c, R, .3)
    if t >= BONK: return bowl_hat
    return None
def kid_hat_fn(c, R): party_hat(c, R, -.15, 'teal', 'yellow')
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    glow(out, cam, -1000, -980, 260, 'yellow', .14); glow(out, cam, TVX, -560, 260, 'teal' if t < BLAST else 'yellow', .1)
    if t > BLAST: lay(lambda c: fireworks(c, t), WIN[0] - 10, WIN[1] - 10, WIN[0] + WIN[2] + 10, WIN[1] + WIN[3] + 10, rim=0, shade=0, lit=1)
    lay(lambda c: tv_screen(c, t), TVX - 180, -700, TVX + 180, -400, rim=0, shade=0, lit=1); lay(lambda c: clock_hands(c, t), 990, -1250, 1170, -1070, rim=0, shade=0, lit=1)
    lay(lambda c: balloons(c, t), SOFA + 150, -1100, SOFA + 460, -360, **prop)
    # ---- the seated ones (behind the sofa front)
    dx, dy, dseat = dad_pos(t); dp, _ = dad_p(t); kx, ky = kid_x(t), kid_y(t); kp, kf = kid_p(t); mx, my = mom_x(t), mom_y(t); mp, mf = mom_p(t)
    def dad_draw(c):
        draw_char(c, DAD, dp, dx, dy, None, lag(DAD, dad_p, dad_x, t, dad_y), hat=dad_hat_fn(t))
        if t < LAUNCH:                                                                     # his own party horn, unrolling with every snore
            hd = geom(DAD, dp, dx, dy)['head']; m = mouth_of(DAD, hd, dp); ext = .1 + .55 * snore(t) if dad_asleep(t) else (.05 if not (JOLT < t < JOLT + .3) else 1 - (t - JOLT) / .3)
            horn_curl(c, (m[0] - 6, m[1] + 4), math.pi * .62, ext, .8, 'teal')
    def kid_draw(c): draw_char(c, KID, kp, kx, ky, kf if kid_walking(t) else None, lag(KID, kid_p, kid_x, t, kid_y), hat=kid_hat_fn, hold=cannon_hands(t))
    def mom_draw(c):
        hold = None
        if t < BLAST + .12: g_ = mom_p(t)[0]
        draw_char(c, MOM, mp, mx, my, mf if mom_walking(t) else None, lag(MOM, mom_p, mom_x, t, mom_y))
        if t < BLAST + .12:
            for i, hd_ in enumerate(hands_world(MOM, mp, mx, my)): lid(c, hd_[0] + (-14 if i == 0 else 14), hd_[1] - 6, -.25 + .5 * i if MUFF + .2 < t else 0)
    if dseat: lay(dad_draw, dx - 460, -1050, dx + 460, 60, **prop)
    if kid_seated(t): lay(kid_draw, kx - 420, ky - 700, kx + 420, ky + 160, **prop)
    if mom_seated(t): lay(mom_draw, mx - 480, my - 1100, mx + 480, my + 140, **prop)
    lay(sofa_front, SOFA - 380, -420, SOFA + 380, 0, **prop)
    # ---- the cannon on the floor / the bowl on the armrest / loose things
    def loose(c):
        q = prop_at('bowl', t)
        if q: bowl(c, *q, full=t < BLAST + .3)
        for nm in ('dhat', 'lidL', 'lidR'):
            q = prop_at(nm, t)
            if q is None: continue
            if nm == 'dhat': c.save(); c.translate(q[0], q[1] + DAD['R'] * 1.4); c.rotate(q[2]); party_hat(c, DAD['R'], 0); c.restore()
            else: lid(c, *q)
        cb = cannon_at(t)
        if not cb[3]: cannon(c, cb[0], cb[1], cb[2], spent=t > BLAST)
        if KRUN0 < t: horn_curl(c, (KD0 + 70, -14), .1, .02, .9)                       # the kid's horn, dropped on the rug
    lay(loose, cam.cx - 700, -1500, cam.cx + 700, 100, **prop)
    # ---- the standing ones
    if not dseat: soft_shadow(out, cam, dx, 6, 120, 18, .3 if dy > -60 else .15); lay(dad_draw, dx - 460, dy - 1100, dx + 460, dy + 140, **prop)
    if not mom_seated(t): soft_shadow(out, cam, mx, 6, 110, 18, .3); lay(mom_draw, mx - 480, my - 1100, mx + 480, my + 140, **prop)
    if not kid_seated(t):
        soft_shadow(out, cam, kx, 6, 80, 16, .3)
        def kid_all(c):
            cb = cannon_at(t)
            kid_draw(c)
            if cb[3]: cannon(c, cb[0], cb[1], cb[2], spent=t > BLAST)
            if t < KRUN0:                                                                   # the kid's horn: PFWEEE into Dad's ear
                hd = geom(KID, kp, kx, ky)['head']; m = mouth_of(KID, hd, kp); tg = dhead(t); ang = math.atan2(tg[1] - 20 - m[1], tg[0] - 40 - m[0])
                ext = (1 - (t - HORN - .35) / .3 if t > HORN + .35 else (t - HORN + .08) / .15) if HORN - .08 < t < HORN + .65 else .02
                horn_curl(c, m, ang if HORN - .08 < t < HORN + .65 else .25, clamp(ext), 1.0, 'orange')
        lay(kid_all, kx - 520, ky - 800, kx + 560, ky + 200, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); draw_popcorn(L.c, t); draw_confetti(L.c, t); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b:
            c.select_font_face('Anton'); c.set_font_size(66); dx = max(0, (c.text_extents(s).width + 60) / 2 + 90 - 220); c.save(); c.translate(dx, 0); tag(c, s, (t - a) * SLOW, (b - a) * SLOW); c.restore()
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'hn': h = dhead(HORN); x, y = cam.px(h[0] - 240, h[1] - 260)
            elif who == 'cl': x, y = cam.px(MD0 - 60, -1000)
            elif who in ('n3', 'n2', 'n1'): x, y = 230, 620
            elif who == 'fw': x, y = cam.px(AIMX + 120, -760)
            else: h = dhead(BONK); x, y = cam.px(h[0] + 170, h[1] - 330)
            sfx_word(c, clamp(x, 220, 860), clamp(y, 420, 1400), s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (90 if who in ('KID',) or (who == 'DAD' and t < LAUNCH) else 0) + (60 if who == 'DAD' and t > BONK else 0); x, y = cam.px(h[0], h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
FASTS = ((HORN - .1, HORN + .3), (JOLT - .05, JOLT + .3), (CL1 - .2, CL2 + .2), (KRUN0, KRUN1 + .1), (BLAST - .05, LANDD + .15), (STAND0, STAND1 + .1), (FLOP0, FLOP + .1))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / SLOWF; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / SLOWF; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / SLOWF))
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - COUNT) / 4) * (t < BLAST + .3); dead = clamp((t - YAWN) / .8); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(BONK * FPS * SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit:
        px, py = camera(t).px(*dhead(BONK)); c.set_source_rgb(*C['ink'])
        for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()
    if subs: comic_words(c, t)
    s.flush(); return out

# ============================================================ voices (English cast, Kokoro; see vo/make_vo.py)
VO = []
def load_vo():
    import soundfile as sf
    global VO
    if os.path.exists('vo/midnight/0.wav'):
        VO = [(w_, max(.06, a * SLOWF + .10), sf.read(f'vo/midnight/{i}.wav')[0]) for i, (w_, a, *_) in enumerate(BUBBLES)]
        def talk2(who, t):
            m = 0
            for w_, t0, a in VO:
                i = int((t * SLOWF - t0 + .02) * 48000)
                if w_ == who and 0 <= i < len(a): m = max(m, min(1.1, (float(np.sqrt((a[max(0, i - 900):i + 900] ** 2).mean())) / .17) ** .8 * 1.1))
            return m
        globals()['talk'] = talk2
load_vo()
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'mix':
        import soundfile as sf
        a = sf.read('out/mn_raw.wav')[0]; SR = 48000; y = np.zeros(len(a)); d = np.zeros(len(a))
        from scipy.signal import butter, sosfilt
        for w_, t0, q in VO: i = int(t0 * SR); q = q[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
        d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/mnv_raw.wav', x, SR)
        for w_, t0, q in VO:
            i, j = int(t0 * SR), int(t0 * SR) + len(q); v = 20 * np.log10(np.sqrt((y[i:j] ** 2).mean()) * 1.25); b = 20 * np.log10(np.sqrt(((a[i:j] * .6 * .5) ** 2).mean()) + 1e-9); print(w_, round(t0, 2), round(t0 + len(q) / SR, 2), 'voice over bed dB', round(v - b, 1))
        I = float(subprocess.run('ffmpeg -nostdin -i out/mnv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0])
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/mnv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/MIDNIGHT_audio.wav'], check=True); print('gain', -18 - I)
    elif m == 'check':
        print('bowl aim', [round(v) for v in _aim_bowl()], 'dad head at bonk', [round(v) for v in dhead(BONK)], 'hits', len(w.hits))
        for tt in np.arange(BLAST, BONK + .1, .1): x, y, a = w.at('bowl', tt); print(round(tt, 2), 'bowl', round(x), round(y))
        for nm in ('dhat', 'lidL', 'lidR'): print(nm, [round(v) for v in w.at(nm, T - .1)])
        x, y, ld, _ = conf_pos(T); print('confetti landed', ld.sum(), 'x range', round(x.min()), round(x.max()))
    elif m == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * SLOWF)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/mn_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'big':
        cv2.imwrite('out/mn_big.jpg', render(int(round(float(sys.argv[2]) * FPS * SLOWF)))[..., :3])
