"""INK 4: "MY cookie." (the LAST cookie) - HOLIDAY CHAOS #1. Dec 28, 4 PM: the kid and Dad both have a hand on the last gingerbread
star on the plate. YANK - it squirts out of both hands and lands on top of the tall hutch. "I'm TALLER." - Dad stretches, jumps: short.
The kid pushes a chair over, climbs: shorter. Re-hook: "Teamwork?" "...Deal." - the kid rides on Dad's shoulders and grabs it, "GOT IT!",
then holds it away from Dad; Dad wobbles, the kid's flailing hand knocks the mug + teapot off the hutch, Dad steps on the plate from the
first yank - WHUMP - the kid flies off and the cookie comes down on Dad's face: CLONK!! Quiet: it wobbles on the floor like a coin.
Both dive, both bite it at the same time - CLINK. Teeth. Mom plucks it away by its ribbon: "That's an ORNAMENT." and hangs it back on the
tree (full of the same stars). Payoff: two hands slap onto it on the tree, the same glare as frame 1: "MY ornament." -> loops to frame 1.
One take. Door (-1250..-1040) | tree (-600) | window (-330..90) + table (0) | hutch (420..700) | clock + radiator (900..1200).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Toolkit: ink4.py."""
import sys, subprocess, os
from ink3 import *
import ink4 as K
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.0; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -2000; X0, X1 = -1350, 1350; SC = 1.25
TABLE = -260; HUT0, HUT1, HTOP = 420, 700, -800; TREE = -600; ORN = (-470, -330); DOOR = (-1250, -820, 210, 740); CHAIR0 = -330
YANK, LANDH, TALL, STRETCH, JUMP, LANDJ, TOCHAIR, PUSH, PUSHE, CLIMB, TEAM, DEAL, STEPIN, HOP, SHOULDER, GRAB, GOT, KNOCK, SLIP, FALL, BONK = \
    1.0, 1.9, 2.6, 3.5, 4.5, 5.0, 5.25, 5.8, 7.3, 7.45, 9.0, 10.5, 10.9, 11.5, 11.85, 12.9, 13.0, 14.35, 14.7, 15.05, 15.6
DIVE, BITE, MOMIN, PLUCK, ORNL, MWALK, HANG, LUNGE, GRIP, MYO = 17.8, 18.85, 17.0, 20.05, 20.2, 20.9, 22.4, 22.3, 23.25, 23.45
BUBBLES = [('KID', -.3, 1.5, 'MY cookie.', 0), ('DAD', TALL, TALL + 1.5, "I'm TALLER.", 0), ('KID', TEAM, TEAM + 1.5, 'Teamwork?', 0), ('DAD', DEAL, DEAL + 1.35, '...Deal.', 0),
           ('KID', GOT, GOT + 1.4, 'GOT IT!', 1), ('MOM', ORNL, ORNL + 1.7, "That's an ORNAMENT.", 0), ('KID', MYO, MYO + 1.7, 'MY ornament.', 0)]
SFXW = [(YANK + .05, YANK + .6, 'FWIP!', 'fw', -.1, 80), (LANDH, LANDH + .5, 'CLACK!', 'cl', .08, 70), (FALL, FALL + .45, 'WHUMP!', 'wh', -.06, 90),
        (BONK, BONK + .5, 'CLONK!!', 'bk', .1, 110), (BITE + .05, BITE + .6, 'CLINK!', 'ci', -.08, 84)]
TAGS = [(-.3, 2.6, 'DEC 28, 4 PM'), (HANG, T + .2, 'HOLIDAY CHAOS #1')]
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
def rotp(p, piv, r): dx, dy = p[0] - piv[0], p[1] - piv[1]; return piv[0] + dx * math.cos(r) - dy * math.sin(r), piv[1] + dx * math.sin(r) + dy * math.cos(r)
WHITE = mix('paper', (1, 1, 1), .55); WOOD = mix('orange', 'brick', .45); WOODL = mix(mix('orange', 'brick', .3), 'paper', .35)
WALL = mix(mix('brick', 'orange', .3), (1, 1, 1), .78); WALL2 = mix(mix('brick', 'orange', .3), 'paper', .66); AQUA = mix(mix('teal', 'paper', .62), (1, 1, 1), .25)
GB = mix('orange', 'brick', .55)          # gingerbread

# ============================================================ props
def cookie(c, x, y, a=0., s=1., ribbon=1., bite=0.):
    """gingerbread star ornament: icing zigzag, a hole + a yellow ribbon loop on the top point (the twist is visible from frame 1)"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); r = 40
    if ribbon: c.new_path(); c.move_to(-3, -r + 8); c.curve_to(-26, -r - 34, 26, -r - 34, 3, -r + 8); stroke(c, 9); c.new_path(); c.move_to(-3, -r + 8); c.curve_to(-26, -r - 34, 26, -r - 34, 3, -r + 8); stroke(c, 5, 'yellow')
    P = [((r if k % 2 == 0 else r * .52) * math.cos(-math.pi / 2 + k * math.pi / 5), (r if k % 2 == 0 else r * .52) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]
    inked(c, P, GB, 6, k=.25)
    Q = [(px * .72, py * .72) for px, py in P]; smooth(c, Q, k=.25); stroke(c, 4, WHITE)
    for k in range(5): a_ = -math.pi / 2 + k * 2 * math.pi / 5; ell(c, 13 * math.cos(a_ + .6), 13 * math.sin(a_ + .6), 3, 3); fill(c, 'brick')
    ell(c, 0, -r + 14, 5, 5); fill(c, 'ink'); c.restore()
def plate(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, 74, 14); fill(c, WHITE, keep=True); stroke(c, 6); ell(c, 0, -2, 50, 7); stroke(c, 3, mix('teal', 'paper', .4)); c.restore()
def mug(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); c.new_path(); c.arc(28, 0, 16, -1.3, 1.3); stroke(c, 13); c.new_path(); c.arc(28, 0, 16, -1.3, 1.3); stroke(c, 6, 'yellow')
    inked(c, [(-25, -28), (25, -28), (22, 28), (-22, 28)], 'yellow', 6, hard=True); ln(c, [(-24, -10), (24, -10)], 5, 'orange'); c.restore()
def teapot(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); ln(c, [(30, 6), (62, -22)], 16); ln(c, [(30, 6), (62, -22)], 8, 'teal'); c.new_path(); c.arc(-40, -2, 18, 1.6, 4.7); stroke(c, 14); c.new_path(); c.arc(-40, -2, 18, 1.6, 4.7); stroke(c, 7, 'teal')
    smooth(c, [(-40, 30), (-44, -6), (-20, -30), (20, -30), (44, -6), (40, 30)], k=.5); fill(c, 'teal', keep=True); stroke(c, 6); box(c, -14, -44, 28, 14, 'yellow', 4); ln(c, [(-40, 4), (40, 4)], 4, WHITE, .8); c.restore()
def chair(c, x, y=0):
    """side view, back on the left"""
    ln(c, [(x - 60, y), (x - 60, y - 340)], 16); ln(c, [(x - 60, y), (x - 60, y - 340)], 8, WOODL)
    for e in (-56, 56): ln(c, [(x + e, y), (x + e, y - 150)], 14); ln(c, [(x + e, y), (x + e, y - 150)], 7, WOODL)
    box(c, x - 74, y - 166, 148, 22, WOOD, 6); box(c, x - 74, y - 330, 30, 120, 'teal', 5)
def table(c):
    box(c, -240, TABLE, 480, 26, WOOD, 7)
    for e in (-200, 180): box(c, e, TABLE + 26, 22, -TABLE - 26, mix(WOOD, 'ink', .2), 6)
    rect(c, -238, TABLE + 26, 476, 10, 'ink', .25)

# ============================================================ the painted world (static)
def window(c):
    x, y, ww, wh = -330, -1180, 420, 600; box(c, x - 30, y - 30, ww + 60, wh + 60, WHITE, 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .55), (1, 1, 1), .3), mix(mix('yellow', 'paper', .5), (1, 1, 1), .2))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k, (hx_, hw_, hh) in enumerate(((x + 20, 150, 170), (x + 200, 190, 220))):
        rect(c, hx_, y + wh - hh, hw_, hh, mix('brick', 'paper', .45)); poly(c, [(hx_ - 20, y + wh - hh), (hx_ + hw_ / 2, y + wh - hh - 90), (hx_ + hw_ + 20, y + wh - hh)]); fill(c, (.98, .98, 1))
        box(c, hx_ + 40, y + wh - hh + 40, 40, 50, mix('yellow', 'paper', .3), 4)
    for k in range(26): r = random.Random(k); ell(c, x + r.uniform(0, ww), y + r.uniform(0, wh), 5, 5); fill(c, (1, 1, 1), .9)
    smooth(c, [(x - 40, y + wh + 20), (x + 120, y + wh - 50), (x + 300, y + wh - 30), (x + ww + 40, y + wh - 60), (x + ww + 40, y + wh + 20)]); fill(c, (.98, .98, 1))
    c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 12); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 6, WHITE); ln(c, [(x, y + wh / 2), (x + ww, y + wh / 2)], 12); ln(c, [(x, y + wh / 2), (x + ww, y + wh / 2)], 6, WHITE)
    box(c, x - 50, y + wh + 30, ww + 100, 26, WHITE, 7)
    for e in (-1, 1): inked(c, [(x + ww / 2 + e * (ww / 2 + 30), y - 60), (x + ww / 2 + e * (ww / 2 + 110), y - 60), (x + ww / 2 + e * (ww / 2 + 130), y + wh + 60), (x + ww / 2 + e * (ww / 2 + 20), y + wh + 60)], mix('teal', 'paper', .2), 7, hard=True)
    ln(c, [(x - 140, y - 64), (x + ww + 140, y - 64)], 10)
def hutch(c):
    x0, x1 = HUT0, HUT1; B = mix('teal', 'navy', .25); BL = mix('teal', 'paper', .25)
    box(c, x0 - 16, HTOP, x1 - x0 + 32, 30, B, 7); box(c, x0, HTOP + 30, x1 - x0, -HTOP - 30, BL, 8)
    box(c, x0 + 22, HTOP + 60, x1 - x0 - 44, 360, mix(mix('teal', 'paper', .6), (1, 1, 1), .3), 6)
    for k, yy in enumerate((HTOP + 200, HTOP + 330)):
        rect(c, x0 + 26, yy, x1 - x0 - 52, 12, B)
        for j in range(4): ell(c, x0 + 66 + 50 * j, yy - 46, 24, 44); fill(c, WHITE if (j + k) % 2 else mix('yellow', 'paper', .4), keep=True); stroke(c, 5); ell(c, x0 + 66 + 50 * j, yy - 46, 12, 24); stroke(c, 3, 'brick')
    ell(c, x0 + 66, HTOP + 106, 24, 44); fill(c, WHITE, keep=True); stroke(c, 5)
    box(c, x0 - 10, HTOP + 440, x1 - x0 + 20, 26, B, 6)
    for e in (0, 1): box(c, x0 + 22 + e * (x1 - x0 - 44) / 2, HTOP + 500, (x1 - x0 - 60) / 2, 260, mix(BL, 'navy', .08), 6); ell(c, x0 + 22 + e * (x1 - x0 - 44) / 2 + (x1 - x0 - 60) / 2 * (1 - e) - 20 + 40 * e, HTOP + 630, 8, 8); fill(c, 'yellow', keep=True); stroke(c, 3)
    box(c, x0 - 6, -30, x1 - x0 + 12, 30, B, 6)
def tree(c):
    x, y = TREE, SEAM + 30; box(c, x - 50, y - 70, 100, 80, 'brick', 6)
    for m, (w, h) in enumerate(((380, 330), (300, 300), (210, 270))):
        yy = y - 70 - 190 * m; inked(c, [(x - w / 2, yy), (x, yy - h), (x + w / 2, yy)], mix('teal', 'ink', .25 + .05 * m), 7, k=.3)
    star5_(c, x, y - 690 - 120, 50, 'ink'); star5_(c, x, y - 690 - 120, 40, 'yellow')
    for k, (ox, oy) in enumerate(((-110, -150), (90, -200), (-40, -330), (60, -420), (-80, -500), (20, -600), (150, -110))):
        ell(c, x + ox, y + oy, 14, 14); fill(c, ('orange', 'yellow', 'brick', 'paper')[k % 4], keep=True); stroke(c, 4)
    for k, (ox, oy) in enumerate(((0, -250), (-120, -380), (40, -520), (-160, -150))):          # the same gingerbread stars hang on the tree
        ln(c, [(x + ox, y + oy - 46), (x + ox, y + oy - 30)], 3, 'yellow'); cookie(c, x + ox, y + oy, .1 * (k - 1.5), .7, 1)
    ln(c, [(x - 180, y - 60), (x + 160, y - 240), (x - 140, y - 380), (x + 110, y - 520)], 4, 'yellow', .8)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: pale peach with tiny white dots; clean aqua wainscot behind the cast
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, WALL, WALL2)
    for j in range(int((SEAM - TOP) / 90) + 1):
        for i in range(int((X1 - X0) / 90) + 1):
            x_, y_ = X0 + 90 * i + 45 * (j % 2), TOP + 90 * j
            if y_ < -540: ell(c, x_, y_, 5, 5); fill(c, (1, 1, 1), .55)
    rect(c, X0, -520, X1 - X0, 440, AQUA)
    for i in range(int((X1 - X0) / 110) + 1): box(c, X0 + 110 * i + 14, -480, 82, 360, mix(AQUA, (1, 1, 1), .25), 3)
    ln(c, [(X0, -526), (X1, -526)], 10); ln(c, [(X0, -528), (X1, -528)], 4, WHITE)
    window(c)
    # ---- left: the hall door with warm light, a coat hook; the tree
    x, y, ww, hh = DOOR; box(c, x - 26, y - 26, ww + 52, hh + 26, WHITE, 8); vgrad(c, x, y, ww, hh, mix('yellow', 'paper', .4), mix('orange', 'paper', .55))
    box(c, x + 30, y + 120, 60, 380, mix('navy', 'paper', .5), 5); box(c, x + 120, y + 200, 50, 300, mix('brick', 'paper', .45), 5)
    tree(c)
    box(c, -900, -1120, 170, 210, WHITE, 7); rect(c, -884, -1104, 138, 178, mix('yellow', 'paper', .45)); star5_(c, -815, -1015, 50, 'orange')
    # ---- the pendant lamp over the table
    ln(c, [(-120, TOP), (-120, -1300)], 5); inked(c, [(-200, -1210), (-40, -1210), (-80, -1310), (-160, -1310)], 'orange', 7, hard=True); ell(c, -120, -1205, 30, 12); fill(c, mix('yellow', (1, 1, 1), .5))
    # ---- right: the hutch, a clock, the radiator, a plant
    hutch(c)
    ell(c, 1000, -1050, 70, 70); fill(c, 'ink'); ell(c, 1000, -1050, 60, 60); fill(c, WHITE); ln(c, [(1000, -1050), (1000, -1002)], 6); ln(c, [(1000, -1050), (1040, -1050)], 7)
    for k in range(12): a = k * math.pi / 6; ell(c, 1000 + 46 * math.cos(a), -1050 + 46 * math.sin(a), 3, 3); fill(c, 'ink')
    box(c, 860, -420, 300, 300, mix('paper', (1, 1, 1), .5), 7)
    for k in range(7): ln(c, [(890 + 40 * k, -400), (890 + 40 * k, -140)], 10, mix('paper', 'navy', .25))
    box(c, 1180, -360, 110, 110, 'brick', 6); [inked(c, [(1235, -360), (1235 + 70 * math.cos(a), -360 - 150 * abs(math.sin(a))), (1235 + 30 * math.cos(a), -360 - 60 * abs(math.sin(a)))], mix('teal', 'ink', .2), 5, k=.3) for a in (1.0, 1.6, 2.2)]
    table(c)
    # ---- floor: honey planks + an oval rug under the table
    vgrad(c, X0, SEAM, X1 - X0, 700, mix(mix('yellow', 'paper', .72), 'orange', .1), mix(mix('orange', 'paper', .7), 'brick', .05)); ys = [SEAM + 700 * (k / 9) ** 1.45 for k in range(10)]
    for j in range(10): ln(c, [(X0, ys[j]), (X1, ys[j])], 3, mix('brick', 'ink', .3), .3)
    for j in range(9):
        for i in range(12): r = random.Random(i * 7 + j); x_ = X0 + 240 * i + 120 * (j % 2) + r.uniform(-40, 40); ln(c, [(x_, ys[j]), (x_, ys[j + 1])], 3, mix('brick', 'ink', .3), .3)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, -20, 40, 520, 64); fill(c, mix('teal', 'paper', .35), keep=True); stroke(c, 7); ell(c, -20, 40, 440, 48); stroke(c, 6, mix('orange', 'paper', .2))
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: soft snowy daylight from the window, warm lamp + hall glow
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.03, 1.02, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-120, -900, 600, 600, .10, (.95, .98, 1)); pool(-120, -250, 600, 300, .08, (1, .9, .7)); pool(-1150, -450, 300, 450, .08, (1, .9, .7))
    L *= (1 - .07 * np.clip((-1300 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    A = np.clip(A, 0, 255)
    yy = np.arange(A.shape[0]) / SC + TOP - 60; b = np.clip((yy + 1100) / 420, 0, 1) * (yy < SEAM); hi, lo = A.max(2), A.min(2)
    pale = np.clip(1 - ((hi - lo) / (hi + 1) - .16) / .16, 0, 1) * np.clip((lo - 120) / 50, 0, 1); kk = (pale * b[:, None])[..., None]
    return np.clip(A * (1 - kk * np.array([.03, .07, .14], np.float32)), 0, 255).astype(np.uint8)
def world():
    f = 'out/world_cookie.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ physics props (live from frame 1)
w = K.World(T, floor=10)
PL0 = (40, TABLE - 12)
w.body('plate', [(-70, -8), (70, -8), (70, 8), (-70, 8)], *PL0, .5, .25, rough=.5, hold=True)
w.body('mug', [(-24, -28), (24, -28), (24, 28), (-24, 28)], 470, HTOP - 28, .4, .35, hold=True)
w.body('pot', [(-42, -30), (42, -30), (42, 30), (-42, 30)], 640, HTOP - 30, .6, .3, hold=True)
w.body('ck', [(-34, -30), (34, -30), (34, 30), (-34, 30)], 0, -2000, .2, .45, rough=.9, hold=True)
import pymunk
for xw in (X0 + 30, X1 - 30): _wl = pymunk.Segment(w.s.static_body, (xw, -2000), (xw, 100), 20); _wl.elasticity = .3; w.s.add(_wl)
_tb = pymunk.Segment(w.s.static_body, (-240, TABLE + 4), (240, TABLE + 4), 4); _tb.friction = .7; w.s.add(_tb)
w.kick(YANK + .05, 'plate', 900, -500, 7)
w.kick(KNOCK, 'mug', -120, -300, -6); w.kick(KNOCK + .04, 'pot', 160, -200, 5)
PX = None                                                                                  # where the plate stops (Dad slips on it)
def _plate_rest():
    w2 = K.World(T, floor=10); w2.body('plate', [(-70, -8), (70, -8), (70, 8), (-70, 8)], *PL0, .5, .25, rough=.5, hold=True)
    for xw in (X0 + 30, X1 - 30): q = pymunk.Segment(w2.s.static_body, (xw, -2000), (xw, 100), 20); q.elasticity = .3; w2.s.add(q)
    q = pymunk.Segment(w2.s.static_body, (-240, TABLE + 4), (240, TABLE + 4), 4); q.friction = .7; w2.s.add(q); w2.kick(YANK + .05, 'plate', 900, -500, 7); w2.T = 8; w2.bake(); return w2.at('plate', 7.9)[0]
PX = _plate_rest()

# ============================================================ where everybody is
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
DAD0, DADH = 195, 500
SLIPX = PX - 70                                                                             # Dad's feet when he steps on the plate
PIV = (SLIPX + 90, -46)                                                                      # Dad lies on his back, head to the left
def dad_x_up(t): return glide(t, [(0, DAD0), (TALL - .1, DAD0), (TALL + .7, DADH), (6.6, DADH), (7.2, 860), (STEPIN, 860), (STEPIN + .5, 560), (13.8, 560), (KNOCK, 600), (SLIP, SLIPX)])
KNEELX = 0
def dad_pos(t):
    """(x, y, rot) - rot about PIV while he falls / lies / sits up"""
    if t < SLIP: x = dad_x_up(t); y = -90 * math.sin(math.pi * clamp((t - JUMP) / (LANDJ - JUMP))) if JUMP < t < LANDJ else 0; return x, y, 0
    if t < FALL: u = ease((t - SLIP) / (FALL - SLIP)); return SLIPX + 90 * u, 0, -math.pi / 2 * u ** 1.4
    if t < DIVE: return SLIPX + 90, 0, -math.pi / 2
    if t < DIVE + .5: u = ease((t - DIVE) / .5); return lerp(SLIPX + 90, KNEELX, u), 0, -math.pi / 2 * (1 - u)
    if t < LUNGE: return KNEELX, 0, 0
    return glide(t, [(LUNGE, KNEELX), (GRIP, -270), (T, -270)]), 0, 0
def dad_x(t): return dad_pos(t)[0]
def dad_y(t): return dad_pos(t)[1]
WD = None
def dad_walking(t): return TALL - .2 < t < TALL + .8 or 6.5 < t < 7.3 or STEPIN - .1 < t < STEPIN + .6 or 13.7 < t < SLIP or LUNGE < t < GRIP + .1
KIDL = 0; CKX = 0
def kid_pos(t):
    """(x, y, rot, mode) mode: stand | chair | ride | fly | sit | kneel"""
    if t < TOCHAIR: return -185, 0, 0, 'stand'
    if t < PUSH: return glide(t, [(TOCHAIR, -185), (PUSH - .05, -450)]), 0, 0, 'stand'
    if t < CLIMB: return glide(t, [(PUSH, -450), (PUSHE, 310)]), 0, 0, 'stand'
    if t < CLIMB + .35: x, y, u = arc(t, CLIMB, CLIMB + .35, (310, 0), (430, -160), 110); return x, y, 0, 'stand'
    if t < HOP: return 430, -160, 0, 'chair'
    if t < SHOULDER: s = ride_xy(SHOULDER); x, y, u = arc(t, HOP, SHOULDER, (430, -160), s, 130); return x, y, 0, 'stand'
    if t < SLIP + .05: x, y = ride_xy(t); return x, y, 0, 'ride'
    if t < FALL + .2: s = ride_xy(SLIP + .05); x, y, u = arc(t, SLIP + .05, FALL + .2, s, (KIDL, 0), 160); return x, y, -2.4 * u, 'fly'
    if t < DIVE: return KIDL, 0, 0, 'sit'
    if t < LUNGE: return glide(t, [(DIVE, KIDL), (DIVE + .55, CKX - 100), (T, CKX - 100)]), 0, 0, 'kneel'
    return glide(t, [(LUNGE, CKX - 100), (GRIP, -380), (T, -380)]), 0, 0, 'stand'
def kid_x(t): return kid_pos(t)[0]
def kid_y(t): return kid_pos(t)[1]
WK = None
def kid_walking(t): return TOCHAIR - .1 < t < PUSHE + .1 or LUNGE < t < GRIP + .1
def mom_x(t): return glide(t, [(0, -1350), (MOMIN, -1350), (PLUCK - .25, CKX - 290), (MWALK, CKX - 290), (HANG - .1, -720), (HANG + .45, -720), (HANG + 1.9, -1420), (T, -1420)])
def mom_walking(t): return MOMIN - .1 < t < PLUCK - .15 or MWALK - .1 < t < HANG or HANG + .4 < t < HANG + 2.0
WM = None

DK = Track({**BASE, **L_, 'open': 1.1, 'ms': -.3, 'mw': .38, 'brow': .9, 'bh': .1, 'lean': -.18, 'lx': -195, 'ly': 30, 'lg': .9, 'rx': 60, 'ry': 70, 'py': .1}, [
    (YANK - .15, dict(lean=-.06, lx=-120), .1), (YANK, dict(lean=.12, lx=40, ly=40, lg=.95, open=1.5, brow=1, bh=1, ms=-.3, mo=.4), .1),
    (YANK + .35, dict(**R_, py=-1, lean=0, lx=-60, ly=70, lg=.55, open=1.4, mo=.2), .2), (TALL - .2, dict(mo=0, ms=.8, mw=.5, open=1, brow=.4, bh=.2, py=-.6), .3),
    (STRETCH, dict(px=.6, py=-1, lx=-20, ly=-260, rx=60, ry=-270, lg=.2, rg=.2, open=1.2, lean=.06, dy=-14), .25), (STRETCH + .8, dict(ms=-.2, mo=.15, brow=.6), .2),
    (LANDJ, dict(lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, dy=0, lean=0, open=.8, ms=-.4, brow=-.4, py=.2), .3),
    (7.4, dict(**L_, lx=-20, ly=20, rx=30, ry=10, lg=.9, rg=.9, open=.7, ms=.7, mw=.42, brow=-.2, py=-.6), .3),
    (DEAL - .2, dict(lx=-110, ly=-40, lg=.3, ms=.6, open=.9, brow=.2), .25), (STEPIN + .4, dict(**R_, py=-.5, lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, open=1), .3),
    (SHOULDER, dict(crouch=.12, open=1.4, mo=.3, ms=-.2), .1), (SHOULDER + .3, dict(crouch=0, mo=0, py=-1, ms=.4, open=1.1), .3),
    (13.5, dict(lx=-40, ly=-240, rx=60, ry=-250, lg=.3, rg=.3, open=1.4, brow=1, bh=.8, ms=-.3, mo=.35, py=-1), .2),
    (KNOCK, dict(lean=.1, open=1.6, mo=.5), .12), (SLIP, dict(lx=-160, ly=-180, rx=160, ry=-200, lg=.1, rg=.1, open=1.7, mo=.6, ms=-.5, brow=1, bh=1, yaw=0, px=0), .1),
    (BONK, dict(open=.05, ms=-.6, mo=.0, brow=-.6, bh=0, lx=-170, ly=40, rx=170, ry=40, lg=.6, rg=.6), .08), (BONK + 1.2, dict(open=.45, py=.4), .4),
    (DIVE, dict(**L_, open=1.3, crouch=.5, lean=-.2, lx=-120, ly=-10, rx=120, ry=-20, ms=.3), .2), (BITE - .15, dict(lean=-.05), .08), (BITE, dict(lean=.3, open=1.7, brow=1, bh=1, ms=-.4, mo=.2), .07),
    (PLUCK, dict(yaw=-.75, px=-1, lean=0, open=1.3, mo=.0, ms=-.3, py=-.6, lx=-70, ly=80, rx=70, ry=80), .3),
    (LUNGE, dict(crouch=0, open=1.4, brow=.8), .2), (GRIP - .1, dict(lean=-.28, lx=-200, ly=-20, lg=.9, open=1.1, ms=-.3, brow=.9, bh=.1, mo=0, px=-1, py=.3), .15),
    (MYO + .3, dict(yaw=.75, px=-.2, py=.6, ms=-.4), .3)])
KK = Track({**BASE, **R_, 'open': 1.1, 'ms': -.3, 'mw': .38, 'brow': .9, 'bh': .1, 'lean': .25, 'rx': 160, 'ry': -105, 'rg': .9, 'py': -.3}, [
    (YANK - .15, dict(lean=.1, rx=80), .1), (YANK, dict(lean=-.12, rx=-20, ry=-40, open=1.5, brow=1, bh=1, mo=.4), .1),
    (YANK + .35, dict(py=-1, lean=0, rx=60, ry=70, rg=.55, open=1.4, mo=.2), .2), (TALL, dict(mo=0, ms=.2, open=1, brow=.3, py=-.8), .3),
    (LANDJ, dict(ms=1, mw=.52, open=.2, mo=.5, brow=.5, bh=.8), .15), (LANDJ + .3, dict(mo=.2), .2), (TOCHAIR - .05, dict(**L_, mo=0), .2),
    (PUSH, dict(**R_, lean=.25, lx=110, ly=-20, rx=140, ry=-10, lg=.8, rg=.8, ms=.4, open=1, py=0), .2), (PUSHE, dict(lean=0, lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55), .2),
    (CLIMB + .5, dict(py=-1, rx=60, ry=-200, rg=.2, open=1.2, ms=-.1, brow=.6), .2), (8.5, dict(rx=80, ry=-230), .2), (8.8, dict(rx=60, ry=70, rg=.55, ms=-.3, brow=.2), .3),
    (TEAM - .2, dict(**R_, ms=.9, mw=.5, open=1.05, brow=.8, bh=.9, py=-.2), .25), (HOP - .1, dict(crouch=.25), .08), (HOP + .1, dict(crouch=0, lx=-150, ly=-100, rx=150, ry=-100), .15),
    (SHOULDER + .2, dict(lx=-80, ly=60, rx=80, ry=60, py=-1, open=1.2), .2), (12.5, dict(rx=70, ry=-250, rg=.2), .2), (GRAB, dict(rg=1, ms=1, mw=.5, open=1.2, brow=.8, bh=1), .1),
    (13.6, dict(yaw=-.75, rx=-40, ry=-260, lx=-60, ly=-40, ms=.9, py=0, px=1, open=.85), .25), (KNOCK - .1, dict(lx=150, ly=-160, lg=.1, open=1.6, ms=-.4, mo=.4), .1),
    (SLIP, dict(open=1.7, lx=-150, ly=-150, rx=150, ry=-160, mo=.6, brow=1, bh=1), .1), (FALL + .2, dict(crouch=.6, lean=-.2, open=.3, ms=-.4, mo=0, lx=-90, ly=20, rx=90, ry=20, lg=.6, rg=.6, py=.4, yaw=0, px=0), .15),
    (DIVE, dict(yaw=.75, px=1, crouch=.32, lean=.25, open=1.3, rx=90, ry=-40, rg=.9, ms=.3), .2), (BITE - .15, dict(lean=.05), .08), (BITE, dict(lean=.35, open=1.7, brow=1, bh=1, ms=-.4, mo=.2), .07),
    (PLUCK, dict(yaw=-.75, px=-1, lean=0, crouch=.2, open=1.3, mo=0, py=-.7, rx=60, ry=70, rg=.55), .3), (LUNGE, dict(crouch=0, open=1.3), .2),
    (GRIP - .1, dict(lean=-.18, lx=-110, ly=-150, lg=.9, open=1.1, ms=-.3, brow=.9, bh=.1, px=.6, py=-.8, yaw=-.45), .15)])
MK = Track({**BASE, **R_, 'open': 1, 'ms': .4, 'mw': .44, 'brow': .2, 'bh': .3}, [
    (PLUCK - .2, dict(rx=150, ry=-60, rg=.2), .2), (PLUCK, dict(rg=.9, rx=60, ry=-230, open=.75, ms=.1, mw=.4, brow=-.4, bh=.1), .25),
    (MWALK, dict(**L_, rx=-60, ry=-180), .3), (HANG - .4, dict(**R_, rx=230, ry=-10, rg=.9, lean=.15), .25), (HANG + .05, dict(rg=.3, lean=0, rx=70, ry=80), .3),
    (HANG + .5, dict(**R_, open=.7, ms=.3, mw=.36, brow=-.3, py=.1), .3), (MYO, dict(open=.55, ms=.2, brow=-.5), .3)])
def fin(P, who, t, W_, sw=1.0):
    ft, w_, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w_) * (1 if who != 'KID' else .8); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w_)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft, sg
def land(t, ts, a=.15):
    return sum(-a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 26) for t0 in ts if t0 < t < t0 + .6)
def dad_p(t):
    p, ft, sg = fin(DK(t), 'DAD', t, WD if dad_walking(t) else None, .7)
    p['sq'] += land(t, (LANDJ, SHOULDER), .15) + land(t, (BONK,), .12)
    if SHOULDER < t < SLIP: p['lean'] += .07 * math.sin((t - SHOULDER) * 5.5) * (1 + 1.5 * (t > 13.6)); p['dy'] += 4 * math.sin(t * 11)
    if BITE < t < BITE + .9: p['dy'] += 3 * math.sin(t * 90) * (1 - (t - BITE) / .9)
    if FALL < t < DIVE: p['yaw'] = 0
    return p, ft
def kid_p(t):
    p, ft, sg = fin(KK(t), 'KID', t, WK if kid_walking(t) else None, .6); m = kid_pos(t)[3]
    if m == 'ride': p['crouch'] = max(p['crouch'], .5)
    if m == 'kneel': p['crouch'] = max(p['crouch'], .3)
    if LANDJ < t < TOCHAIR: p['dy'] += -6 * abs(math.sin((t - LANDJ) * 14))                 # giggling
    if BITE < t < BITE + .9: p['dy'] += 3 * math.sin(t * 90 + 1) * (1 - (t - BITE) / .9)
    p['sq'] += land(t, (CLIMB + .35, FALL + .2), .15); return p, ft
def mom_p(t):
    p, ft, sg = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, .6); return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dad_geom(t):
    """dad's head / hands in the world, with the fall rotation"""
    x, y, r = dad_pos(t); p = dad_p(t)[0]; g = geom(DAD, p, x, y); hl, hr = hands_world(DAD, p, x, y)
    if r: pv = PIV if t < DIVE + .5 else (x, -46); return rotp(g['head'], pv, r), rotp(hl, pv, r), rotp(hr, pv, r), g
    return g['head'], hl, hr, g
def dhead(t): return dad_geom(t)[0]
def ride_xy(t):
    """kid's feet so that his hips sit just behind Dad's head"""
    h = dad_geom(min(t, SLIP))[0]; c_ = .5; return h[0] - 8, h[1] - 18 + KID['leg'] * (1 - c_)
def khead(t): x, y, r, m = kid_pos(t); return geom(KID, kid_p(t)[0], x, y)['head']
def khands(t): x, y, r, m = kid_pos(t); return hands_world(KID, kid_p(t)[0], x, y)
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), 0)

# ---- the cookie: scripted until the throw, physics after (CLONK on Dad's face), then hands
THROW = SLIP + .08
KIDL = SLIPX - 720
w.ball(*rotp(geom(DAD, dict(BASE), SLIPX + 90, 0)['head'], PIV, -math.pi / 2), 70, FALL, BONK + .3)
def _throw():
    hx_, hy_ = khands(THROW)[1]; hd = rotp(geom(DAD, dict(BASE), SLIPX + 90, 0)['head'], PIV, -math.pi / 2); ft = BONK - THROW
    tgt = (hd[0] + 10, hd[1] - 70 - 34); return hx_, hy_, (tgt[0] - hx_) / ft, (tgt[1] - hy_ - 1600 * ft * ft) / ft
_TH = None
def _setup_ck():
    global _TH; hx_, hy_, vx, vy = _throw(); _TH = (hx_, hy_)
    def go(): b = w.b['ck']; b.hold = False; b.position = (hx_, hy_); b.velocity = (vx, vy); b.angular_velocity = 7
    w.ev.append((THROW, go))
_setup_ck(); w.bake()
CKX = w.at('ck', DIVE)[0]; KNEELX = CKX + 115
WD = Walker(lambda t: dad_x_up(t) if t < SLIP else (dad_x(t) if t > LUNGE else KNEELX), T, DAD['cyc'])
WK = Walker(kid_x, T, KID['cyc'])
WM = Walker(mom_x, T, MOM['cyc'])
def ck_at(t):
    """(x, y, angle)"""
    if t < YANK + .05: return 0, TABLE - 60, 0
    if t < LANDH: x, y, u = arc(t, YANK + .05, LANDH, (0, TABLE - 60), (560, HTOP - 40), 520); return x, y, 4 * math.pi * ease(u)
    if t < GRAB: return 560, HTOP - 40, .15 * math.exp(-(t - LANDH) * 5) * math.sin((t - LANDH) * 30)
    if t < THROW: h = khands(t)[1]; return h[0], h[1] - 30, 0
    if t < BITE - .25: return w.at('ck', t)
    if t < PLUCK: a = w.at('ck', BITE - .25); hd = (dhead(t)[0] + khead(t)[0]) / 2; u = ease((t - BITE + .25) / .25); return lerp(a[0], hd, u), lerp(a[1], (dhead(t)[1] + khead(t)[1]) / 2 + 30, u), lerp(a[2] % (2 * math.pi), 0, u)
    if t < HANG: h = mhands(t)[1]; return h[0], h[1] + 50, .1 * math.sin(t * 6)
    return ORN[0], ORN[1], .25 * math.exp(-(t - HANG) * 3) * math.sin((t - HANG) * 9)

# ============================================================ camera
CAMX = [(0, 0), (YANK, 0), (LANDH, 260), (TALL + .6, 380), (LANDJ + .2, 380), (PUSH + .4, 60), (PUSHE, 380), (TEAM, 520), (SHOULDER, 520), (13.5, 540), (SLIP, 520),
        (BONK, 340), (DIVE - .3, 330), (BITE, CKX + 20), (PLUCK + .2, CKX - 120), (HANG - .3, -420), (GRIP, -420), (T, -400)]
CAMZ = [(0, 1.08), (YANK, 1.06), (LANDH, .96), (TALL + .6, .98), (LANDJ + .2, 1.0), (PUSH + .4, .9), (PUSHE, .94), (TEAM, .96), (SHOULDER, .95), (13.5, .96), (SLIP, .95),
        (BONK, 1.0), (DIVE - .3, 1.0), (BITE, 1.1), (PLUCK + .2, 1.0), (HANG - .3, .98), (GRIP, 1.08), (T, 1.1)]
HITS = ((YANK, .04), (LANDH, .03), (FALL, .1), (BONK, .12), (BITE, .05))
PUNCH = ((YANK, .05), (FALL, .07), (BONK, .11), (BITE, .06), (GRIP, .04))
STOPS = [(BONK, .20), (BITE, .10)]
ZOOM = .96 * 1.12
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0)
    cy = -560 / z + (40 if BONK - .4 < t < BITE + 1 else 0)
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z); sx, sy = K.shake(t, ((FALL, .6), (BONK, .9), (BITE, .4), (YANK, .25)))
    return Cam(cx, cy, z, sx, sy)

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
    rays(YANK, 0, TABLE - 60, 50, 120, 7, 'paper', .3); rays(LANDH, 560, HTOP - 40, 50, 110, 7, 'paper', .3)
    hd = dhead(BONK); rays(BONK, hd[0], hd[1] - 30, 80, 170, 11, 'yellow', .4, -3.1, -.05)
    hb = ((dhead(BITE)[0] + khead(BITE)[0]) / 2, (dhead(BITE)[1] + khead(BITE)[1]) / 2 + 20); rays(BITE, hb[0], hb[1], 50, 110, 7, 'paper', .3, -3.0, 0)
    dust(FALL, SLIPX - 100, 0, 10, 1.1); dust(FALL + .2, KIDL, 0, 6, .7); rays(GRIP, ORN[0], ORN[1], 50, 100, 7, 'yellow', .3)
    if BONK + .3 < t < DIVE:                                                                # little stars round Dad's head
        h = dhead(t)
        for k in range(3): a = t * 4 + k * 2.1; star5_(c, h[0] + 90 * math.cos(a), h[1] - 70 + 26 * math.sin(a), 20, 'ink'); star5_(c, h[0] + 90 * math.cos(a), h[1] - 70 + 26 * math.sin(a), 14, 'yellow')
    if BITE < t < BITE + .8:                                                                # teeth vibration lines
        for e, h in ((-1, khead(t)), (1, dhead(t))):
            for k in range(2): ln(c, [(h[0] + e * (110 + 24 * k), h[1] - 30 + 30 * k), (h[0] + e * (130 + 24 * k), h[1] - 10 + 30 * k)], 6, 'ink', .7)

# ============================================================ frame
BG = None
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    glow(out, cam, -120, -1190, 260, 'yellow', .14); glow(out, cam, DOOR[0] + 105, -450, 300, 'yellow', .10)
    # ---- props on the hutch + table, the chair
    def top_props(c):
        x, y, a = w.at('mug', t); mug(c, x, y, a); x, y, a = w.at('pot', t); teapot(c, x, y, a)
        if t < YANK + .05: x, y, a = w.at('plate', t); plate(c, x, y, a)
    lay(top_props, cam.cx - 700, -1300, cam.cx + 700, 200, **prop)
    cx_ = CHAIR0 if t < PUSH else (kid_x(t) + 120 if t < PUSHE else 430)
    lay(lambda c: chair(c, cx_), cx_ - 100, -360, cx_ + 100, 20, **prop)
    kx, ky, kr, km = kid_pos(t); kp, kf = kid_p(t)
    def kid_draw(c):
        if kr: g = geom(KID, kp, kx, ky); px_, py_ = g['sp'][3]; c.save(); c.translate(px_, py_); c.rotate(kr); c.translate(-px_, -py_)
        draw_char(c, KID, kp, kx, ky, kf if km in ('stand',) else None, lag(KID, kid_p, kid_x, t, kid_y))
        if kr: c.restore()
    # ---- Mom (back)
    if t > MOMIN:
        mp, mf, mx = *mom_p(t), mom_x(t); soft_shadow(out, cam, mx, 6, 110, 18, .3)
        lay(lambda c: draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t)), mx - 520, -1150, mx + 560, 140, **prop)
    # ---- the kid rides BEHIND Dad's head (legs hidden), otherwise in front
    if km == 'ride': lay(kid_draw, kx - 420, ky - 800, kx + 440, ky + 200, **prop)
    dx_, dy_, dr = dad_pos(t); dp_, df_ = dad_p(t)
    def dad_draw(c):
        if dr: pv = PIV if t < DIVE + .5 else (dx_, -46); c.save(); c.translate(*pv); c.rotate(dr); c.translate(-pv[0], -pv[1])
        hold = None
        if km == 'ride': h = geom(DAD, dp_, dx_, dy_)['head']; hold = {'l': (h[0] - 75, h[1] + 30), 'r': (h[0] + 75, h[1] + 30)} if t < 13.5 else None
        draw_char(c, DAD, dp_, dx_, dy_, df_ if dad_walking(t) else None, lag(DAD, dad_p, dad_x, t, dad_y), hold=hold, back=(STRETCH < t < LANDJ) or (13.5 < t < SLIP))
        if dr: c.restore()
    if dr == 0: soft_shadow(out, cam, dx_, 6, 120, 18, .3)
    else: soft_shadow(out, cam, dx_ - 200, 6, 300, 20, .3)
    lay(dad_draw, dx_ - 800, dy_ - 1100, dx_ + 700, dy_ + 600, **prop)
    if km != 'ride': soft_shadow(out, cam, kx, 6, 80, 16, .3); lay(kid_draw, kx - 420, ky - 800, kx + 440, ky + 200, **prop)
    # ---- loose things: the plate, the cookie
    if t >= YANK + .05:
        def pl(c):
            if t < SLIP: x, y, a = w.at('plate', t); plate(c, x, y, a)
            else: u = clamp((t - SLIP) / .7); x, y, a = w.at('plate', SLIP); plate(c, x + 520 * (1 - (1 - u) ** 2), y, a + 6 * u)    # Dad's foot shoots the plate away
        lay(pl, cam.cx - 700, -600, cam.cx + 700, 100, **prop)
    lay(lambda c: cookie(c, *ck_at(t)), cam.cx - 700, -1300, cam.cx + 700, 100, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b:
            c.select_font_face('Anton'); c.set_font_size(66); dx = max(0, (c.text_extents(s).width + 60) / 2 + 90 - 220); c.save(); c.translate(dx, 0); tag(c, s, (t - a) * SLOW, (b - a) * SLOW); c.restore()
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'fw': x, y = cam.px(140, -700)
            elif who == 'cl': x, y = cam.px(560, HTOP - 220)
            elif who == 'wh': x, y = cam.px(SLIPX - 150, -330)
            elif who == 'bk': h = dhead(BONK); x, y = cam.px(h[0] + 60, h[1] - 300)
            else: h = khead(BITE); x, y = cam.px(h[0] + 60, h[1] - 280)
            sfx_word(c, clamp(x, 220, 860), clamp(y, 420, 1400), s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (60 if who == 'DAD' and SHOULDER < t < SLIP else 0); x, y = cam.px(h[0], h[1] - up)
            if who == 'DAD' and SHOULDER < t < SLIP: x += 200
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
FASTS = ((YANK, LANDH), (JUMP, LANDJ + .2), (HOP, SHOULDER + .1), (KNOCK, FALL + .3), (THROW, BONK + .1), (DIVE, DIVE + .6), (BITE - .2, BITE + .1), (LUNGE, GRIP + .1))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / SLOWF; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / SLOWF; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / SLOWF))
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - 11) / 3) * (t < FALL + .3); dead = clamp((t - BONK - .5) / .8) * (t < DIVE); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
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
    if os.path.exists('vo/cookie/0.wav'):
        VO = [(w_, max(.06, a * SLOWF + .10), sf.read(f'vo/cookie/{i}.wav')[0]) for i, (w_, a, *_) in enumerate(BUBBLES)]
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
        from scipy.signal import butter, sosfilt
        a = sf.read('out/ck_raw.wav')[0]; SR = 48000; y = np.zeros(len(a)); d = np.zeros(len(a))
        for w_, t0, q in VO: i = int(t0 * SR); q = q[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
        d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/ckv_raw.wav', x, SR)
        for w_, t0, q in VO:
            i, j = int(t0 * SR), int(t0 * SR) + len(q); v = 20 * np.log10(np.sqrt((y[i:j] ** 2).mean()) * 1.25); b = 20 * np.log10(np.sqrt(((a[i:j] * .6 * .5) ** 2).mean()) + 1e-9); print(w_, round(t0, 2), round(t0 + len(q) / SR, 2), 'voice over bed dB', round(v - b, 1))
        I = float(subprocess.run('ffmpeg -nostdin -i out/ckv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0])
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/ckv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/COOKIE_audio.wav'], check=True); print('gain', -18 - I)
    elif m == 'check':
        print('plate rest x', round(PX), 'slipx', round(SLIPX), 'kid lands', round(KIDL), 'cookie at dive', [round(v) for v in w.at('ck', DIVE)], 'hits', len(w.hits))
        hd = dhead(BONK); print('dad head at bonk', [round(v) for v in hd])
        for tt in np.arange(THROW, BONK + 1.0, .08): x, y, a = w.at('ck', tt); print(round(tt, 2), 'cookie', round(x), round(y))
        for nm in ('mug', 'pot'): print(nm, [round(v) for v in w.at(nm, T - .1)])
    elif m == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * SLOWF)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/ck_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -tune animation -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n))
        subprocess.run(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_c.txt -i out/COOKIE_audio.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {sys.argv[2]}'.split(), check=True); print('done')
