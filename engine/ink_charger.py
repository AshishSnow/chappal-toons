"""INK 4/5: "1%." (CHARGER) - MOM'S RULES #2. Dinner time: the kid is crouched nose-to-the-wall at the outlet, his phone on a cable
30 cm long, a red 1% badge blinking: "ONE more level!" Mom calls "Dinner's READY!" - he stands up, walks off... YOINK! the short
cable rips the phone out of his hands and it dangles from the outlet: "NOOOO!" He crawls back, has an idea: the orange extension
reel from the sideboard. Plug, plug, and he walks to the table, the cord unrolling behind him: "HA! Charging!" Re-hook: Mom
points the ladle: "No phones at the TABLE." He hides it under the table... Dad walks in from the hall, eyes on HIS phone, catches
his foot in the cord - FWUMP!! - the cord yanks the phone out of the kid's lap, it flies over the table and lands in the
spaghetti pot: SPLOOSH!! (impact frame + hit-stop), bread rolls fly, the picture on the wall drops on Dad's back: CLONK. Dad holds
his own phone up off the floor: "Saved it!" Mom fishes the kid's phone out with the ladle - dripping, 0%. Kid: "...my LEVEL."
Dad looks at his phone: 1%. "...I'm at 1%." - he scuttles to the outlet and crouches nose-to-the-wall in the kid's frame-1 pose ->
loop. One take. Hall door (-1150) | outlet + sideboard (-800..-380) | sunset window (0..560) | dining table (260..980) | kitchen
arch (1150..1380). Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Toolkit: ink4.py."""
import sys, subprocess, os
from ink3 import *
import ink4 as K
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 24.4; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -2000; X0, X1 = -1400, 1500; SC = 1.25
WIN = (120, -1480, 520, 760); OUTX, OUTY = -800, -190; SBX = -470; REELX = -730; TBL0, TBL1, TTOP = 260, 980, -250; CHX = 430; POTX, POTRIM = 720, -372; MD0 = 860; MCALL = -110
KX0 = -600; DIN = -1250; TRIPX = -260; DADF = -150; DEND = -640; FRX = -110
STAND, YW1, YANK, SITF, CRAWL0, GRAB2, IDEA, RUN0, RUN1, GRABR, BACK1, PLUG1, PLUG2 = 2.0, 2.65, 2.75, 2.95, 4.2, 4.85, 5.3, 5.6, 6.0, 6.1, 6.6, 6.8, 7.25
WALK0, WALK1, SIT, RULE, HIDE, DWALK0, TRIP, FWUMP, SPL, KNEEL, FISH0, FISH1, LOOK, ONE, SCUT0, SCUT1 = 7.45, 9.0, 9.25, 11.0, 12.6, 12.3, 14.0, 14.45, 14.85, 15.35, 17.0, 17.9, 19.55, 19.75, 21.6, 23.0
MW0, MW1, MB0, MB1 = .0, 1.15, 3.0, 4.2
BUBBLES = [('KID', -.3, 1.3, 'ONE more level!', 0), ('MOM', 1.25, 2.55, "Dinner's READY!", 1), ('KID', 3.0, 4.1, 'NOOOO!', 1), ('KID', 9.4, 10.8, 'HA! Charging!', 1),
           ('MOM', RULE, RULE + 1.6, 'No phones at the TABLE.', 0), ('DAD', KNEEL + .15, KNEEL + 1.45, 'Saved it!', 1), ('KID', FISH1, FISH1 + 1.4, '...my LEVEL.', 0), ('DAD', ONE + .25, ONE + 1.75, "...I'm at 1%.", 0)]
SFXW = [(YANK, YANK + .55, 'YOINK!', 'yk', -.08, 100), (FWUMP, FWUMP + .5, 'FWUMP!', 'fw', .08, 96), (SPL, SPL + .6, 'SPLOOSH!!', 'sp', -.07, 118), (15.12, 15.6, 'CLONK!', 'ck', .1, 90)]
TAGS = [(-.3, 2.6, 'DINNER TIME'), (SCUT0 - .4, T + .2, "MOM'S RULES #2")]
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
WHITE = mix('paper', (1, 1, 1), .55); WOOD = mix('orange', 'brick', .5); MINT = mix(mix('teal', 'yellow', .25), (1, 1, 1), .72); MINT2 = mix(mix('teal', 'yellow', .25), (1, 1, 1), .62)
BAND = mix(mix('teal', 'navy', .2), (1, 1, 1), .62); FLOORC = mix(mix('paper', 'orange', .18), (1, 1, 1), .25); CLOTH = mix('paper', (1, 1, 1), .3); SAUCE = mix('brick', 'orange', .3); NOOD = mix('yellow', 'paper', .45)

# ============================================================ props
def phone(c, x, y, a=0., s=1.0, scr='on'):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); w, h = 54, 92
    inked(c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], 'orange', 6, k=.25)
    rect(c, -w / 2 + 8, -h / 2 + 9, w - 16, h - 22, mix('teal', (1, 1, 1), .35) if scr == 'on' else 'ink')
    if scr == 'on': rect(c, -w / 2 + 12, -h / 2 + 16, w - 24, 10, 'yellow'); rect(c, -w / 2 + 12, -h / 2 + 34, (w - 24) * .6, 10, 'paper')
    ell(c, 0, h / 2 - 7, 4, 4); fill(c, 'ink'); c.restore()
def badge(c, x, y, pct, t, mode='low', s=1.0):
    """a big battery pop-up: mode low (red sliver, blinking), dead (black, 0%), charge (yellow bolt)"""
    on = mode != 'low' or (t * 2.5) % 1 < .62
    c.save(); c.translate(x, y); c.scale(s, s); w, h = 190, 92
    c.new_path(); c.rectangle(-w / 2 + 7, -h / 2 + 9, w + 26, h); c.set_source_rgba(*C['ink'], .3); c.fill()
    box(c, -w / 2, -h / 2, w, h, WHITE if mode != 'dead' else mix('navy', 'ink', .5), 8); box(c, w / 2, -18, 22, 36, 'ink', 6)
    if mode == 'low' and on: rect(c, -w / 2 + 10, -h / 2 + 10, 16, h - 20, 'brick')
    if mode == 'charge': rect(c, -w / 2 + 10, -h / 2 + 10, 16, h - 20, 'brick'); poly(c, [(w / 2 - 50, -36), (w / 2 - 72, 4), (w / 2 - 56, 4), (w / 2 - 66, 38), (w / 2 - 34, -6), (w / 2 - 50, -6), (w / 2 - 40, -36)]); fill(c, 'yellow', keep=True); stroke(c, 4)
    c.select_font_face('Anton'); c.set_font_size(62); s_ = f'{pct}%'; e = c.text_extents(s_); c.move_to(-e.width / 2 - e.x_bearing - (14 if mode == 'charge' else 0), e.height / 2)
    c.text_path(s_); c.set_line_width(8); c.set_source_rgb(*col('ink' if mode != 'dead' else 'paper')); c.stroke_preserve(); c.set_source_rgb(*col('brick' if mode != 'dead' else 'paper')); c.fill()
    if mode == 'dead': ln(c, [(-w / 2 - 6, -h / 2 - 6), (w / 2 + 6, h / 2 + 6)], 10, 'brick'); ln(c, [(-w / 2 - 6, h / 2 + 6), (w / 2 + 6, -h / 2 - 6)], 10, 'brick')
    c.restore()
def reel(c, x, y, a):
    c.save(); c.translate(x, y); ell(c, 0, 0, 58, 58); fill(c, 'orange', keep=True); stroke(c, 7); c.rotate(a)
    for k in range(3): ln(c, [(0, 0), (40 * math.cos(k * 2.09), 40 * math.sin(k * 2.09))], 9, mix('orange', 'brick', .5))
    ell(c, 0, 0, 40, 40); stroke(c, 5, 'ink', .5); ell(c, 0, 0, 14, 14); fill(c, 'yellow', keep=True); stroke(c, 5); c.restore()
def ladle(c, x, y, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); ln(c, [(0, -26), (0, 170)], 18); ln(c, [(0, -26), (0, 170)], 9, mix('paper', 'navy', .3))
    c.new_path(); c.arc(0, 196, 38, 0, math.pi); c.close_path(); fill(c, mix('paper', 'navy', .3), keep=True); stroke(c, 6); c.restore()
def roll(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, 36, 24); fill(c, mix('orange', 'yellow', .45), keep=True); stroke(c, 5); ln(c, [(-12, -16), (-4, 8)], 4, 'brick', .7); ln(c, [(6, -16), (14, 8)], 4, 'brick', .7); c.restore()
def frame_pic(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); box(c, -70, -58, 140, 116, WOOD, 7); rect(c, -54, -42, 108, 84, mix('yellow', 'paper', .4))
    poly(c, [(-54, 42), (-20, -4), (6, 24), (26, 6), (54, 42)]); fill(c, mix('teal', 'paper', .2)); ell(c, 30, -18, 11, 11); fill(c, 'orange'); c.restore()
def pot_back(c):
    x = POTX; ell(c, x, POTRIM, 120, 26); fill(c, mix('navy', 'ink', .3))
    for k in range(9): r = random.Random(k); c.new_path(); [c.line_to(x - 100 + r.uniform(0, 200) + 22 * math.sin(i * .9 + k), POTRIM - 10 + i * 3 - 14 * math.sin(i * .5)) for i in range(8)]; stroke(c, 6, NOOD)
    ell(c, x - 20, POTRIM - 8, 30, 12); fill(c, SAUCE)
def pot_front(c):
    x = POTX; inked(c, [(x - 124, POTRIM), (x + 124, POTRIM), (x + 108, TTOP), (x - 108, TTOP)], 'teal', 8, hard=True); ln(c, [(x - 116, POTRIM + 30), (x + 116, POTRIM + 30)], 7, 'yellow')
    for e in (-1, 1): ln(c, [(x + e * 124, POTRIM + 14), (x + e * 158, POTRIM + 10)], 14); ln(c, [(x + e * 124, POTRIM + 14), (x + e * 156, POTRIM + 10)], 6, 'teal')
    ell(c, x, POTRIM, 124, 28); stroke(c, 8)
def table_front(c):
    for e in (TBL0 + 40, TBL1 - 40): box(c, e - 18, TTOP, 36, -TTOP, WOOD, 6)
    inked(c, [(TBL0 - 20, TTOP - 14), (TBL1 + 20, TTOP - 14), (TBL1 + 30, -96), (TBL0 - 30, -96)], CLOTH, 8, hard=True)
    for i in range(12): x = lerp(TBL0 - 20, TBL1 + 10, i / 11); ln(c, [(x, TTOP), (x + 10, -100)], 3, 'teal', .35)
    c.new_path(); [c.line_to(lerp(TBL0 - 30, TBL1 + 30, i / 40), -96 + 10 * abs(math.sin(i * math.pi / 4))) for i in range(41)]; stroke(c, 7, 'brick')
    for x in (430, 600): ell(c, x, TTOP - 8, 66, 12); fill(c, WHITE, keep=True); stroke(c, 5); ell(c, x, TTOP - 10, 40, 7); stroke(c, 3, 'teal')
    inked(c, [(510, TTOP - 4), (650, TTOP - 4), (630, TTOP - 50), (530, TTOP - 50)], WOOD, 6, hard=True)                     # the bread basket
def chair_back(c, x):
    box(c, x - 80, -540, 24, 400, WOOD, 6); box(c, x + 56, -540, 24, 400, WOOD, 6); box(c, x - 84, -560, 168, 40, WOOD, 6); box(c, x - 70, -470, 140, 22, mix(WOOD, 'paper', .2), 5)

# ============================================================ the painted world (static)
def window_sky(c, x, y, w, h):
    vgrad(c, x, y, w, h, mix('teal', 'paper', .5), mix('orange', 'paper', .45))
def window(c):
    x, y, w, h = WIN; box(c, x - 40, y - 40, w + 80, h + 80, WHITE, 8); window_sky(c, x, y, w, h)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    for k in range(7):                                                                     # rooftops of the houses over the street
        r = random.Random(k + 70); bx = x - 30 + k * 85; bh = r.uniform(110, 240); poly(c, [(bx, y + h), (bx, y + h - bh), (bx + 40, y + h - bh - 50), (bx + 80, y + h - bh), (bx + 80, y + h)]); fill(c, mix('navy', 'brick', .4), .85)
        rect(c, bx + 26, y + h - bh + 30, 26, 30, mix('yellow', 'paper', .3), .9)
    c.restore()
    for xx in (x + w / 2,): ln(c, [(xx, y), (xx, y + h)], 14); ln(c, [(xx, y), (xx, y + h)], 7, WHITE)
    ln(c, [(x, y + h * .42), (x + w, y + h * .42)], 14); ln(c, [(x, y + h * .42), (x + w, y + h * .42)], 7, WHITE); box(c, x - 70, y + h + 20, w + 140, 30, WHITE, 7)
    for e in (-1, 1):                                                                      # curtains
        cx = x - 60 if e < 0 else x + w + 60; inked(c, [(cx - 70, y - 70), (cx + 70, y - 70), (cx + 40 + 30 * e, y + h + 100), (cx - 40 + 30 * e, y + h + 100)], mix('orange', 'paper', .35), 7, k=.3)
        for i in range(3): ln(c, [(cx - 40 + 40 * i, y - 60), (cx - 30 + 40 * i + 20 * e, y + h + 90)], 4, mix('orange', 'brick', .4), .5)
    ln(c, [(x - 160, y - 80), (x + w + 160, y - 80)], 12)
def outlet(c):
    box(c, OUTX - 34, OUTY - 46, 68, 92, WHITE, 6); [ell(c, OUTX + e, OUTY - 16, 4, 9) or fill(c, 'ink') for e in (-10, 10)]; [ell(c, OUTX + e, OUTY + 22, 4, 9) or fill(c, 'ink') for e in (-10, 10)]
def sideboard(c):
    x = SBX; box(c, x - 150, -330, 300, 330, WOOD, 8); [box(c, x - 134 + 140 * i, -310, 128, 280, mix(WOOD, 'paper', .25), 5) for i in range(2)]; [ell(c, x - 20 + 40 * i, -170, 9, 9) or fill(c, 'yellow') for i in range(2)]
    box(c, x + 60, -440, 70, 110, 'teal', 6); [inked(c, [(x + 95, -440), (x + 95 + 90 * math.cos(a), -440 - 110 * math.sin(a)), (x + 95 + 40 * math.cos(a + .3), -440 - 60 * math.sin(a + .3))], mix('teal', 'ink', .2), 5) for a in np.linspace(.6, 2.5, 5)]
def door(c):
    x = -1150; box(c, x - 150, -1060, 300, 1060, WHITE, 8); vgrad(c, x - 126, -1036, 252, 1036, mix('yellow', 'paper', .55), mix('paper', 'orange', .25))
    for i in range(4): box(c, x - 90 + 60 * (i % 2), -900 + 120 * i, 40, 70, mix('teal', 'paper', .4), 4)      # coats on hooks in the hall
    box(c, x - 126, -100, 252, 100, mix('orange', 'paper', .5), 4)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: pale mint with thin cream stripes, a cleaner aqua band behind the cast, white rail
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, MINT, MINT2)
    for i in range(int((X1 - X0) / 110) + 1): ln(c, [(X0 + 110 * i, TOP - 60), (X0 + 110 * i, -580)], 10, (1, 1, 1), .3)
    rect(c, X0, -580, X1 - X0, 500, BAND); ln(c, [(X0, -586), (X1, -586)], 12); ln(c, [(X0, -588), (X1, -588)], 5, WHITE)
    for i in range(int((X1 - X0) / 150) + 1): box(c, X0 + 150 * i + 18, -540, 114, 420, mix(BAND, (1, 1, 1), .2), 3)
    window(c); door(c)
    # ---- wall clock (6:00) + two framed pictures + a shelf
    x, y = 820, -1250; ell(c, x, y, 92, 92); fill(c, 'ink'); ell(c, x, y, 80, 80); fill(c, WHITE); ln(c, [(x, y), (x, y - 58)], 7); ln(c, [(x, y), (x, y + 42)], 10); ell(c, x, y, 9, 9); fill(c, 'orange')
    for k, (px, py, pw, ph, cl) in enumerate(((-560, -1050, 150, 120, 'orange'), (-330, -1130, 120, 160, 'teal'), (1180 - 280, -880, 130, 100, 'brick'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, WHITE, 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .35)); ell(c, px, py + 6, pw * .22, ph * .22); fill(c, mix(cl, 'paper', .1))
    box(c, -720, -1360, 300, 24, WOOD, 6); [box(c, -700 + 70 * i, -1450, 46, 90, ('yellow', 'brick', 'teal', 'orange')[i], 5) for i in range(4)]
    ell(c, FRX, -760 - 72, 6, 6); fill(c, 'ink')                                          # the nail the falling picture hangs on
    # ---- right: the kitchen arch
    ax = 1150; box(c, ax - 20, -1100, 290, 1040, WHITE, 8); vgrad(c, ax, -1080, 250, 1020, mix('yellow', 'paper', .45), mix('orange', 'paper', .55))
    box(c, ax + 30, -640, 190, 24, WOOD, 6); [box(c, ax + 50 + 52 * i, -720, 36, 80, ('teal', 'brick', 'yellow')[i], 5) for i in range(3)]
    # ---- floor: pale ash planks, an orange rug under the table
    vgrad(c, X0, SEAM, X1 - X0, 700, mix(FLOORC, (1, 1, 1), .15), FLOORC)
    for j in range(9): yy = SEAM + 700 * (j / 9) ** 1.45; ln(c, [(X0, yy), (X1, yy)], 3, mix(FLOORC, 'brick', .3), .6)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, 640, 30, 560, 64); fill(c, mix('orange', 'paper', .45), keep=True); stroke(c, 7); ell(c, 640, 30, 480, 48); stroke(c, 5, 'yellow')
    outlet(c); sideboard(c)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: warm sunset from the window, warm kitchen glow on the right, a little warm hall light on the left
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.03, 1.02, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(280, -700, 700, 900, .1, (1, .86, .62)); pool(1270, -500, 450, 600, .08, (1, .9, .7)); pool(-1150, -500, 300, 600, .06, (1, .9, .7))
    L *= (1 - .07 * np.clip((-1300 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_charger.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
def kid_x(t): return glide(t, [(0, KX0), (STAND, KX0), (YW1, -530), (YANK, -530), (SITF, -505), (CRAWL0, -505), (GRAB2 - .1, KX0), (RUN0, KX0), (RUN1, SBX + 10), (GRABR + .1, SBX + 10), (BACK1, KX0), (WALK0, KX0), (WALK1, CHX - 70), (SIT, CHX), (T, CHX)])
def kid_y(t):
    if t < WALK1: return 0
    u = clamp((t - WALK1) / (SIT - WALK1)); return -150 * ease(u) - 90 * math.sin(math.pi * u)
def kid_seated(t): return t >= SIT - .05
def kid_walking(t): return STAND + .15 < t < YW1 + .05 or CRAWL0 < t < GRAB2 or RUN0 - .05 < t < RUN1 + .05 or GRABR + .1 < t < BACK1 + .05 or WALK0 - .05 < t < WALK1 + .02
def mom_x(t): return glide(t, [(0, 480), (MW1, MCALL), (MB0, MCALL), (MB1, MD0), (T, MD0)])
def mom_walking(t): return t < MW1 + .1 or MB0 - .05 < t < MB1 + .1
def dad_pos(t):
    if t < DWALK0: return DIN - 300, 0
    if t < TRIP: return glide(t, [(DWALK0, DIN), (TRIP, TRIPX)]), 0
    if t < FWUMP: x, y, u = arc(t, TRIP, FWUMP, (TRIPX, 0), (DADF, 0), 40); return x, y
    if t < SCUT0: return DADF, 0
    return glide(t, [(SCUT0, DADF), (SCUT1, DEND)]), 0
def dad_x(t): return dad_pos(t)[0]
def dad_y(t): return dad_pos(t)[1]
def dad_walking(t): return DWALK0 < t < TRIP or SCUT0 - .05 < t < SCUT1 + .05
WK = Walker(kid_x, T, KID['cyc']); WM = Walker(mom_x, T, MOM['cyc']); WD = Walker(dad_x, T, DAD['cyc'])
KK = Track({**BASE, **L_, 'crouch': .55, 'lean': -.28, 'open': 1.25, 'ms': .6, 'mw': .45, 'brow': .7, 'bh': .4, 'py': .35, 'lg': .2, 'rg': .2}, [
    (MW1 + .2, dict(brow=.4, bh=.8, open=1.35, py=0), .2), (STAND, dict(**R_, crouch=0, lean=.06, ms=.5, py=0, open=1.2, brow=.3), .25),
    (YANK, dict(open=1.85, brow=1, bh=1, mo=.45, lean=-.3, lx=-150, ly=-150, rx=150, ry=-160, lg=.1, rg=.1, py=-.6), .08),
    (SITF, dict(crouch=.72, lean=-.1, **L_), .12), (SITF + .1, dict(ms=-.7, mw=.4, open=1.3, brow=.9, bh=1, mo=.3, py=-.7), .2),
    (CRAWL0, dict(crouch=.55, lean=-.32, mo=0, lx=-140, ly=40, rx=-90, ry=40, lg=.6, rg=.6, py=.2, brow=.6, bh=.6, ms=-.2), .25),
    (GRAB2, dict(ms=.3, open=1.1, brow=.5, bh=.3, py=.35), .2), (IDEA, dict(**R_, py=-.1, ms=1, mw=.55, brow=.5, bh=1, open=1.35), .25),
    (RUN0, dict(crouch=0, lean=.14), .15), (RUN1 - .05, dict(crouch=.2, lean=.05), .12), (GRABR + .15, dict(**L_, crouch=0, lean=-.14), .15),
    (BACK1, dict(crouch=.55, lean=-.3, py=.3, ms=.7), .15), (WALK0, dict(**R_, crouch=0, lean=.08, ms=.9, mw=.5, open=1.2, brow=.4, bh=.6, py=.25), .2),
    (WALK1, dict(crouch=.3, lean=0), .1), (SIT, dict(yaw=.25, px=.4, crouch=.45, lean=0, py=.2), .2), (SIT + .2, dict(open=1.35, ms=1, mw=.55, brow=.6, bh=.8, py=-.1), .25),
    (RULE + .15, dict(yaw=.55, px=1, open=1.5, brow=1, bh=1, ms=-.2, mw=.35, py=-.2), .15), (HIDE, dict(yaw=.3, px=.3, open=.85, brow=-.4, bh=.2, ms=.9, mw=.5, py=.4), .25),
    (TRIP + .05, dict(**F_, open=1.85, mo=.5, brow=1, bh=1, lx=-150, ly=-170, rx=150, ry=-180, lg=.1, rg=.1, lean=-.12, py=-.5), .08),
    (SPL + .25, dict(yaw=.55, px=1, mo=.2, lean=0), .2), (KNEEL, dict(lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, mo=0, open=1.3, py=0), .4),
    (FISH0 + .5, dict(py=-.3, open=1.2), .3), (FISH1 - .1, dict(open=.7, brow=.7, bh=1, ms=-.6, mw=.35, py=.2), .35), (LOOK, dict(yaw=-.5, px=-1, open=.9, brow=-.3, bh=.3, ms=-.3), .35),
    (SCUT0 + .3, dict(open=.6, brow=-.8, bh=0, ms=-.4, mw=.3), .3)])
MK = Track({**BASE, **L_, 'open': 1, 'ms': .5, 'mw': .45, 'brow': .2, 'bh': .3, 'rx': 70, 'ry': 40, 'rg': .9, 'lx': -70, 'ly': 70}, [
    (MW1 - .1, dict(lx=-120, ly=-150, lg=.5, open=1.2, brow=.4, bh=.6, ms=.9, mw=.55, rx=110, ry=-40, lean=-.05), .2), (MB0, dict(**R_, lx=-70, ly=70, rx=70, ry=40, lean=0, ms=.5), .3),
    (MB1, dict(**L_, open=1.0, ms=.6, brow=.2), .3), (RULE - .2, dict(lean=-.08, rx=-170, ry=-70, open=.7, brow=-.9, bh=0, ms=-.1, mw=.35), .15), (HIDE + .2, dict(rx=70, ry=40, lean=0, open=.6), .35),
    (TRIP + .1, dict(open=1.5, brow=.9, bh=.9, ms=-.2, mo=.2, px=-1), .2), (SPL, dict(open=1.85, brow=1, bh=1, mo=.45, lean=.12, lx=-160, ly=-160, rx=150, ry=-170, lg=.1, py=-.4), .08),
    (SPL + 1.0, dict(open=.55, brow=-.8, bh=0, mo=0, ms=-.3, mw=.32, lean=0, lx=-70, ly=70, rx=70, ry=40, lg=.6, py=0), .45),
    (FISH0, dict(py=.3, px=0, yaw=-.5), .3), (FISH1, dict(py=-.1, px=-1, yaw=-.75, open=.6), .3), (LOOK, dict(px=-1, py=.2, open=.45, brow=-.9), .4)])
DK = Track({**BASE, **R_, 'open': 1, 'ms': .4, 'mw': .45, 'py': .5, 'rx': 100, 'ry': -40, 'rg': .2, 'brow': .2, 'bh': .3}, [
    (TRIP, dict(lean=.55, open=1.85, brow=1, bh=1, mo=.5, py=-.4, lx=170, ly=-150, rx=150, ry=-200, lg=.1), .08),
    (FWUMP, dict(crouch=.8, lean=1.3, open=.25, mo=0, ms=-.4, mw=.4, brow=.6, bh=0, lx=150, ly=40, rx=10, ry=-230, py=.6), .07),
    (KNEEL, dict(crouch=.55, lean=.12, open=1.3, ms=1, mw=.55, brow=.5, bh=.8, py=-.3, lx=-60, ly=80, rx=30, ry=-250), .25),
    (KNEEL + 1.6, dict(open=1.05, ms=.6, rx=90, ry=20, py=.2, lx=-40, ly=90), .4), (LOOK, dict(rx=110, ry=-60, py=.4, open=1.0, ms=.3), .3),
    (ONE, dict(open=1.7, brow=1, bh=1, mo=.25), .08), (ONE + .3, dict(open=.6, brow=-.2, bh=.7, ms=-.4, mw=.32, mo=0), .3),
    (SCUT0, dict(**L_, crouch=.45, lean=-.35, rx=-110, ry=-30, py=.4, open=1.1, brow=.5, bh=.5, ms=.2), .2), (SCUT1, dict(crouch=.55, lean=-.32, ms=.7, mw=.5, brow=.7, bh=.4, open=1.25, py=.35), .25)])
def fin(P, who, t, W_, sw=1.0):
    ft, w_, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w_) * (1 if who != 'KID' else .8); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w_)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft, sg
def land(t, ts, a=.15):
    return sum(-a * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 26) for t0 in ts if t0 < t < t0 + .6)
def kid_p(t):
    p, ft, sg = fin(KK(t), 'KID', t, WK if kid_walking(t) else None, 0 if t < WALK1 else .6)
    if CRAWL0 < t < GRAB2: ft = [(f[0] * .6, f[1] * .5) for f in ft]
    p['sq'] += land(t, (SITF, SIT), .16); return p, ft
def mom_p(t):
    p, ft, sg = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, .3); return p, ft
def dad_p(t):
    p, ft, sg = fin(DK(t), 'DAD', t, WD if dad_walking(t) else None, .3)
    if SCUT0 < t < SCUT1: ft = [(f[0] * .7, f[1] * .5) for f in ft]
    p['sq'] += land(t, (FWUMP, KNEEL), .17); return p, ft
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def dhead(t): return geom(DAD, dad_p(t)[0], dad_x(t), dad_y(t))['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), kid_y(t))['head']
def dhands(t): return hands_world(DAD, dad_p(t)[0], dad_x(t), dad_y(t))
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), 0)

# ============================================================ the kid's phone, the cord, the ladle
def kid_hold(t):
    """phone centre while the kid has it (or None)"""
    if YANK <= t < GRAB2 or t >= TRIP + .05: return None
    h = khead(t); kx = kid_x(t)
    if t < STAND: return h[0] - 72, h[1] + 70
    if t < YANK: u = ease((t - STAND) / .3); return lerp(h[0] - 92, h[0] + 70, u), h[1] + 100
    if t < GRABR: return h[0] - 92, h[1] + 70
    if t < PLUG2: return h[0] - 70, h[1] + 120
    if t < WALK1: return h[0] + 80, h[1] + 95
    if t < HIDE: return kx + 50, lerp(-330, -320, 0)
    u = ease((t - HIDE) / .3); return kx + 50 + 10 * u, lerp(-320, -200, u)
CABLE = 150; PIV = (OUTX + 4, OUTY + 6)
def dangle(t):
    tau = t - YANK; th = 1.5 * math.exp(-1.6 * tau) * math.cos(6.0 * tau); return PIV[0] + CABLE * math.sin(th), PIV[1] + CABLE * math.cos(th), -th
def ladle_hand(t):
    """Mom's right hand while she fishes the phone out (or None)"""
    if not FISH0 - .1 < t < LOOK + 1.5: return None
    a = mhands(FISH0 - .1)[1]
    if t < FISH0 + .35: u = ease((t - FISH0 + .1) / .45); return lerp(a[0], POTX - 10, u), lerp(a[1], POTRIM - 230 + 60 * u, u)
    if t < FISH1: u = ease((t - FISH0 - .35) / (FISH1 - FISH0 - .35)); return POTX - 10 + 20 * u, POTRIM - 170 - 260 * u
    if t < LOOK + 1.0: return POTX + 10 + 6 * math.sin(t * 3), POTRIM - 430
    u = ease((t - LOOK - 1.0) / .5); return lerp(POTX + 10, a[0], u), lerp(POTRIM - 430, a[1], u)
def ladle_at(t):
    """(hand x, hand y, angle) of the ladle in Mom's right hand"""
    lh = ladle_hand(t)
    if lh: return lh[0], lh[1], 0.
    h = mhands(t)[1]; pt = clamp((t - RULE + .2) / .2) * (1 - clamp((t - HIDE - .2) / .3)); return h[0], h[1], 1.4 * pt + .25 * (1 - pt)
import pymunk
w = K.World(T, floor=8)
for xw in (X0 + 30, X1 - 30): _wl = pymunk.Segment(w.s.static_body, (xw, -2400), (xw, 100), 20); _wl.elasticity = .3; w.s.add(_wl)
_top = pymunk.Segment(w.s.static_body, (TBL0 - 20, TTOP - 14), (TBL1 + 20, TTOP - 14), 4); _top.friction = .9; _top.elasticity = .3; w.s.add(_top)
w.body('kph', [(-27, -46), (27, -46), (27, 46), (-27, 46)], 0, -3500, .3, .3, hold=True)
for i, rx in enumerate((550, 585, 620)): w.body(f'roll{i}', [(-34, -20), (34, -20), (34, 20), (-34, 20)], rx, TTOP - 50 - 8 * (i == 1), .15, .5, rough=.7, hold=True)
w.body('frame', [(-70, -58), (70, -58), (70, 58), (-70, 58)], FRX, -760, .6, .25, rough=.8, hold=True)
for b_ in w.b.values():
    for q_ in b_.shapes: q_.filter = pymunk.ShapeFilter(group=1)
for q_ in w.b['kph'].shapes: q_.filter = pymunk.ShapeFilter(group=1, mask=0)              # the phone flies through the table edge into the pot
FT = SPL - (TRIP + .05)
def _go_phone():
    b = w.b['kph']; p0 = kid_hold(TRIP + .049); b.hold = False; b.position = p0; b.velocity = ((POTX + 10 - p0[0]) / FT, (POTRIM - 6 - p0[1] - 1600 * FT * FT) / FT); b.angular_velocity = 9
w.ev.append((TRIP + .05, _go_phone))
for i, (vx, vy, av) in enumerate(((-520, -950, -7), (380, -1150, 6), (-120, -1350, 9))): w.kick(SPL + .02, f'roll{i}', vx, vy, av)
w.kick(FWUMP + .05, 'frame', 0, 30, 1.2)
def _back():
    p = DK(FWUMP + .6); g = geom(DAD, {**p}, DADF, 0); a, b = g['hip'], g['sp'][7]
    q = pymunk.Segment(w.s.static_body, (a[0], a[1] - DAD['hip'] * .9), (b[0], b[1] - DAD['sh'] * .7), 30); q.friction = .9; q.elasticity = .15; return q
_bk = _back(); w.ev += [(FWUMP + .02, lambda: w.s.add(_bk)), (KNEEL - .1, lambda: w.s.remove(_bk))]
w.bake()
def phone_at(t):
    """(x, y, angle, mode)"""
    h = kid_hold(t)
    if h: return h[0], h[1], 0., 'hand'
    if t < GRAB2: return (*dangle(t), 'dangle')
    if t < SPL: return (*w.at('kph', t), 'fly')
    lh = ladle_hand(t)
    if lh and t > FISH0 + .45: return lh[0] + 6, lh[1] + 160, .15, 'ladle'
    return POTX + 16, POTRIM - 14, .45, 'pot'
def reel_state(t):
    """(x, y, angle, where): carried by the kid, then on the floor next to the outlet"""
    if t < GRABR: return SBX, -388, 0., 'top'
    if t < PLUG1 - .1: h = khead(t); return h[0] - 50, h[1] + 150, 0., 'hand'
    if t < PLUG1 + .2: u = ease((t - PLUG1 + .1) / .3); h = khead(PLUG1 - .1); return lerp(h[0] - 50, REELX, u), lerp(h[1] + 150, -50, u), 0., 'floor'
    out = clamp((kid_x(t) - REELX) / 300 if t < WALK1 + .3 else 4.4) + (.25 if t > TRIP else 0); return REELX, -50, -out * 14, 'floor'
def cord_pts(t):
    """the cable(s) as polylines"""
    L = []; px, py, pa, md = phone_at(t)
    plug = (px - 40 * math.sin(pa) * 0, py + 46)
    if t < PLUG2:
        if md == 'dangle': L.append([PIV, (px, py)])
        elif t < PLUG1 + .05 or md == 'hand' and t < GRAB2 + 3:
            a = PIV; b = plug; m = ((a[0] + b[0]) / 2, max(a[1], b[1]) + 40 * (t < STAND or t > CRAWL0)); L.append([a, m, b])
    if t >= PLUG1:
        L.append([PIV, (OUTX + 10, -30), (REELX - 40, -46)])
    if t >= PLUG2:
        rx = REELX + 40; fy = -6
        if t < TRIP: L.append([(rx, -40), (rx + 40, fy), (px - 60, fy) if md == 'hand' and t < WALK1 else (CHX - 20, fy), plug] if t < WALK1 else [(rx, -40), (rx + 40, fy), (CHX - 30, fy), (CHX + 10, -150), plug])
        elif t < TRIP + .5:
            fx, fy_ = dhands(t)[0][0] * 0 + TRIPX + 70, -70 + 40 * clamp((t - TRIP) / .5); L.append([(rx, -40), (fx, fy_), (px, py + 30)])
        elif md == 'fly': L.append([(rx, -40), (TRIPX + 60, fy), (px, py)])
        else: L.append([(rx, -40), (TRIPX + 60, fy), (TBL0 + 60, fy), (TBL0 + 80, TTOP - 30), (px - 20, py + 20)])
    if t > SCUT1 - .1:                                                                    # Dad plugs into the reel too
        h = dhands(t)[1]; L.append([(REELX + 30, -70), (REELX + 60, -20), (h[0] - 20, h[1] + 40)])
    return L
def draw_cords(c, t):
    for P in cord_pts(t):
        c.new_path(); smooth(c, P, closed=False, k=.4) if len(P) > 2 else [c.line_to(*q) for q in P]; stroke(c, 13); c.new_path(); smooth(c, P, closed=False, k=.4) if len(P) > 2 else [c.line_to(*q) for q in P]; stroke(c, 6, WHITE)

# ============================================================ splash: sauce + noodles (analytic, they stay where they land)
def _mk_spl():
    r = np.random.default_rng(7); n = 26; return dict(vx=r.uniform(-650, 650, n), vy=r.uniform(-1300, -500, n), fy=r.uniform(-6, 30, n), nd=r.random(n) < .45, ph=r.uniform(0, 6, n))
SP = _mk_spl()
def spl_pos(t):
    tau = max(0, t - SPL); x = POTX + SP['vx'] * tau; y = POTRIM - 30 + SP['vy'] * tau + 1600 * tau * tau
    fl = np.where((x > TBL0) & (x < TBL1), TTOP - 14, SP['fy']); return x, np.minimum(y, fl), y >= fl
def draw_splash(c, t):
    if t < SPL: return
    x, y, ld = spl_pos(t)
    for i in range(len(x)):
        if SP['nd'][i]: c.new_path(); [c.line_to(x[i] + 30 * math.cos(SP['ph'][i] + k * .9) * (k / 5), y[i] + 10 * math.sin(k * 1.3 + SP['ph'][i])) for k in range(6)]; stroke(c, 10); c.new_path(); [c.line_to(x[i] + 30 * math.cos(SP['ph'][i] + k * .9) * (k / 5), y[i] + 10 * math.sin(k * 1.3 + SP['ph'][i])) for k in range(6)]; stroke(c, 5, NOOD)
        else: ell(c, x[i], y[i], 15 if not ld[i] else 20, 13 if not ld[i] else 7); fill(c, SAUCE, keep=True); stroke(c, 4)
def mom_noodles(c, R):
    for k in range(4): c.new_path(); [c.line_to(-R * .8 + k * R * .45 + 10 * math.sin(i), -R * 1.05 + i * 16 + 6 * math.cos(i * 1.4 + k)) for i in range(6 if k % 2 else 4)]; stroke(c, 10); c.new_path(); [c.line_to(-R * .8 + k * R * .45 + 10 * math.sin(i), -R * 1.05 + i * 16 + 6 * math.cos(i * 1.4 + k)) for i in range(6 if k % 2 else 4)]; stroke(c, 5, NOOD)

# ============================================================ camera
CAMX = [(0, -440), (MW1, -420), (YANK, -420), (CRAWL0, -400), (RUN1, -360), (PLUG2, -380), (8.2, -20), (WALK1, 330), (SIT + .4, 560), (RULE, 600), (HIDE, 560), (13.3, -480), (TRIP - .15, -170),
        (SPL, 240), (KNEEL, 250), (16.6, 300), (FISH0 + .3, 560), (FISH1 + 1.0, 560), (LOOK, 220), (ONE + .3, 0), (SCUT0, -40), (SCUT1, -420), (T, -420)]
CAMZ = [(0, 1.0), (MW1, .98), (YANK, 1.03), (CRAWL0, 1.0), (PLUG2, 1.02), (WALK1, .98), (SIT + .4, 1.03), (RULE, 1.05), (HIDE, 1.02), (13.3, .92), (TRIP - .15, .88), (SPL, .78), (KNEEL, .88), (16.6, .92),
        (FISH0 + .3, 1.04), (FISH1 + 1.0, 1.04), (LOOK, .98), (ONE + .3, 1.04), (SCUT0, 1.0), (SCUT1, 1.0), (T, 1.0)]
HITS = ((YANK, .06), (SITF, .04), (FWUMP, .08), (SPL, .12), (15.12, .05), (KNEEL, .03))
PUNCH = ((YANK, .06), (SIT, .03), (RULE, .04), (FWUMP, .06), (SPL, .1), (15.12, .04), (ONE, .07))
STOPS = [(SPL, .20), (FWUMP, .10)]
IMPACT = (SPL,)
ZOOM = .96 * 1.12
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0)
    cy = -500 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z); sx, sy = K.shake(t, ((YANK, .35), (FWUMP, .6), (SPL, .9), (15.12, .35)))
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
    rays(YANK, PIV[0] + 60, PIV[1] - 20, 50, 140, 8, 'yellow', .3, -3.0, .6); dust(SITF, -505, 0, 6, .6)
    rays(PLUG1, PIV[0], PIV[1], 30, 90, 7, 'yellow', .25, -1.6, 1.6); rays(PLUG2, REELX, -50, 40, 100, 7, 'yellow', .25, -3.0, -.1)
    dust(FWUMP, DADF + 100, 0, 9, 1.0); rays(SPL, POTX, POTRIM - 40, 90, 230, 11, 'yellow', .4, -3.0, -.15)
    fp = w.at('frame', 15.15); rays(15.12, fp[0], fp[1] - 40, 60, 140, 8, 'paper', .3, -3.0, -.15)
    if 15.2 < t < KNEEL + 1.2:                                                            # little stars round Dad's head
        h = dhead(t)
        for k in range(3): a = t * 4 + k * 2.1; star5_(c, h[0] + 100 * math.cos(a), h[1] - 110 + 24 * math.sin(a), 20, 'ink'); star5_(c, h[0] + 100 * math.cos(a), h[1] - 110 + 24 * math.sin(a), 14, 'yellow')
    if FISH0 + .6 < t:                                                                    # drips from the rescued phone
        px, py, pa, md = phone_at(t)
        if md == 'ladle':
            for k in range(3): u = ((t - FISH0) * 1.3 + k / 3) % 1; ell(c, px - 20 + 20 * k, py + 70 + 220 * u * u, 7, 10); fill(c, SAUCE, keep=True); stroke(c, 3)
    if PLUG2 < t < WALK1 + .3:                                                            # motion lines off the spinning reel
        for k in range(3): a = t * 9 + k * 2.1; c.new_path(); c.arc(REELX, -50, 78, a, a + .7); stroke(c, 6, 'ink', .6)
def draw_badges(c, t):
    if t < STAND + .2: h = khead(t); badge(c, h[0] + 210, h[1] - 10, 1, t, 'low', .9)
    if SIT + .2 < t < RULE + .3: h = khead(t); badge(c, h[0] - 230, h[1] - 20, 1, t, 'charge', .85)
    if FISH1 - .2 < t < LOOK + .3: px, py, pa, md = phone_at(t); badge(c, px - 40, py - 230, 0, t, 'dead', .85)
    if ONE - .05 < t: h = dhead(t); x_ = h[0] + 230 if t < SCUT0 else h[0] + 240; badge(c, x_, h[1] - 10, 1, t, 'low', .9 * min(1, spring(t - ONE + .05, .2, .5)))

# ============================================================ frame
BG = None
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    glow(out, cam, 280, -1100, 420, 'orange', .1); glow(out, cam, 1270, -560, 260, 'yellow', .08)
    kx, ky = kid_x(t), kid_y(t); kp, kf = kid_p(t); mx = mom_x(t); mp, mf = mom_p(t); dx, dy = dad_pos(t); dp, df = dad_p(t); ph = phone_at(t)
    def kid_hands():
        px, py, pa, md = ph
        if md == 'hand': return {'l': (px - 26, py + 20), 'r': (px + 26, py + 24)}
        rs = reel_state(t)
        if rs[3] == 'hand': return {'l': (rs[0] - 40, rs[1] + 10), 'r': (rs[0] + 40, rs[1] + 10)}
        if RUN1 < t < GRABR + .1: return {'l': (SBX - 30, -400), 'r': (SBX + 30, -400)}
        return None
    def mom_draw(c):
        la = ladle_at(t); hold = {'r': (la[0], la[1])} if ladle_hand(t) else None
        draw_char(c, MOM, mp, mx, 0, mf if mom_walking(t) else None, lag(MOM, mom_p, mom_x, t), hat=mom_noodles if t > SPL + .25 else None, hold=hold)
        if not (FISH0 + .2 < t < FISH1 + 1.6 and ph[3] == 'ladle'): ladle(c, *la)
    def kid_draw(c): draw_char(c, KID, kp, kx, ky, kf if kid_walking(t) else None, lag(KID, kid_p, kid_x, t, kid_y), hold=kid_hands())
    def dad_draw(c):
        hold = {'r': (ph[0] - 40, ph[1]) } if False else None
        draw_char(c, DAD, dp, dx, dy, df if dad_walking(t) else None, lag(DAD, dad_p, dad_x, t, dad_y))
        h = hands_world(DAD, dp, dx, dy)[1]; phone(c, h[0] + 8, h[1] - 20, .1 if t < TRIP else -.1, .95)
    # ---- the loose things behind the table (reel, cords, the picture, the rolls on the floor), then Mom + the kid at the table
    def back_props(c):
        rs = reel_state(t)
        if rs[3] != 'hand': reel(c, rs[0], rs[1], rs[2])
        draw_cords(c, t)
        if ph[3] == 'dangle': phone(c, ph[0], ph[1], ph[2], .95)
    lay(back_props, cam.cx - 700, -900, cam.cx + 700, 60, **prop)
    lay(lambda c: chair_back(c, CHX), CHX - 120, -600, CHX + 120, 0, **prop)
    lay(mom_draw, mx - 520, -1100, mx + 520, 140, **prop)
    if kid_seated(t):
        def kid_all(c):
            kid_draw(c)
            if ph[3] == 'hand': phone(c, ph[0], ph[1], ph[2], .95)
        lay(kid_all, kx - 420, ky - 700, kx + 420, ky + 160, **prop)
    def table_all(c):
        pot_back(c)
        if ph[3] == 'pot': phone(c, ph[0], ph[1], ph[2], .95, 'on')
        pot_front(c); table_front(c)
        for i in range(3):
            q = w.at(f'roll{i}', t); roll(c, *q)
        if ph[3] == 'ladle':
            la = ladle_at(t); ladle(c, *la); phone(c, ph[0], ph[1], ph[2], .95, 'off')
    lay(table_all, TBL0 - 80, -700, TBL1 + 220, 20, **prop)
    # ---- standing / walking / flying things
    if not kid_seated(t):
        soft_shadow(out, cam, kx, 6, 80, 16, .3)
        def kid_all(c):
            kid_draw(c)
            if ph[3] == 'hand': phone(c, ph[0], ph[1], ph[2], .95)
            rs = reel_state(t)
            if rs[3] == 'hand': reel(c, rs[0], rs[1], rs[2])
        lay(kid_all, kx - 520, ky - 800, kx + 560, ky + 200, **prop)
    if dx > X0 - 200: soft_shadow(out, cam, dx + (90 if FWUMP < t < SCUT0 else 0), 6, 150, 20, .3); lay(dad_draw, dx - 520, dy - 1100, dx + 560, dy + 140, **prop)
    def loose(c):
        q = w.at('frame', t); frame_pic(c, *q)
        if ph[3] == 'fly': phone(c, ph[0], ph[1], ph[2], .95)
    lay(loose, cam.cx - 700, -1500, cam.cx + 700, 100, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); draw_splash(L.c, t); fx(L.c, t); draw_badges(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b:
            c.select_font_face('Anton'); c.set_font_size(66); dx = max(0, (c.text_extents(s).width + 60) / 2 + 90 - 220); c.save(); c.translate(dx, 0); tag(c, s, (t - a) * SLOW, (b - a) * SLOW); c.restore()
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'yk': x, y = cam.px(PIV[0] + 150, PIV[1] - 330)
            elif who == 'fw': x, y = cam.px(DADF + 60, -330)
            elif who == 'sp': x, y = cam.px(POTX - 40, POTRIM - 420)
            else: fp = w.at('frame', 15.15); x, y = cam.px(fp[0] - 150, fp[1] - 200)
            sfx_word(c, clamp(x, 220, 860), clamp(y, 420, 1400), s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (70 if who == 'KID' else 0); x, y = cam.px(h[0], h[1] - up)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
FASTS = ((YANK - .1, SITF + .15), (RUN0, RUN1), (GRABR + .1, BACK1), (WALK1, SIT + .05), (TRIP - .05, SPL + .1), (SCUT0, SCUT1))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / SLOWF; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / SLOWF; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / SLOWF))
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - DWALK0) / 1.7) * (t < SPL + .3); dead = clamp((t - FISH1) / .8); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(SPL * FPS * SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit: impact(c, t)
    if subs: comic_words(c, t)
    s.flush(); return out
def impact(c, t):
    px, py = camera(t).px(POTX, POTRIM - 40); c.set_source_rgb(*C['ink'])
    for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()

# ============================================================ voices (English cast, Kokoro; see vo/make_vo.py)
VO = []
def load_vo():
    import soundfile as sf
    global VO
    if os.path.exists('vo/charger/0.wav'):
        VO = [(w_, max(.06, a * SLOWF + .10), sf.read(f'vo/charger/{i}.wav')[0]) for i, (w_, a, *_) in enumerate(BUBBLES)]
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
        a = sf.read('out/ch_raw.wav')[0]; SR = 48000; y = np.zeros(len(a)); d = np.zeros(len(a))
        from scipy.signal import butter, sosfilt
        for w_, t0, q in VO: i = int(t0 * SR); q = q[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
        d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/chv_raw.wav', x, SR)
        for w_, t0, q in VO:
            i, j = int(t0 * SR), int(t0 * SR) + len(q); v = 20 * np.log10(np.sqrt((y[i:j] ** 2).mean()) * 1.25); b = 20 * np.log10(np.sqrt(((a[i:j] * .6 * .5) ** 2).mean()) + 1e-9); print(w_, round(t0, 2), round(t0 + len(q) / SR, 2), 'voice over bed dB', round(v - b, 1))
        I = float(subprocess.run('ffmpeg -nostdin -i out/chv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0])
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/chv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/CHARGER_audio.wav'], check=True); print('gain', -18 - I)
    elif m == 'check':
        p0 = kid_hold(TRIP + .049); print('phone from', [round(v) for v in p0], 'lands', [round(v) for v in w.at('kph', SPL)], 'pot', POTX + 10, POTRIM - 6)
        for tt in np.arange(FWUMP, KNEEL + .4, .1): print(round(tt, 2), 'frame', [round(v, 1) for v in w.at('frame', tt)])
        print('frame end', [round(v) for v in w.at('frame', T - .1)], 'rolls', [[round(v) for v in w.at(f'roll{i}', T - .1)] for i in range(3)], 'dad head fwump', [round(v) for v in dhead(FWUMP + .5)], 'hits', len(w.hits))
    elif m == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * SLOWF)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/ch_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'big':
        cv2.imwrite('out/ch_big.jpg', render(int(round(float(sys.argv[2]) * FPS * SLOWF)))[..., :3])
