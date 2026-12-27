"""INK 4: "Arms UP." (the SNOWSUIT) - KID LOGIC #1. A snowy winter-break morning in the front hall: Mom zips the kid into a
giant yellow puffer suit (ZZZIP - he inflates), hat (PLOP), mittens, a scarf that spins him like a top. "Can't. Move." - he tips over
like a starfish and rocks on his back. Mom stands him up, opens the front door: "Have FUN!" Re-hook: in the doorway he turns round,
legs crossed: "...Mom?" "I need to PEE." Mom unzips - POP!! - he shoots out of the suit like a cork, the boot flies off and lands on
Mom's head (CLONK), the kid sprints into the bathroom: SLAM. Quiet: Mom, boot on head, the empty suit in the doorway. FLUSH.
"Ready!" - one whirl of speed-dressing, FWUMP, "GO." He waddles to the door... turns round, legs crossed: "...Mom?" -> loops to frame 1.
One take. Bathroom door (-420..-160) | coat hooks + bench + mirror (-60..560) | dressing spot (820) | front door (990..1260).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Toolkit: ink4.py."""
import sys, subprocess, os
from ink3 import *
import ink4 as K
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.0; SLOWF = 1.12; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -2000; X0, X1 = -900, 1560; SC = 1.25
BATH = (-420, -880, 260, 800); FDOOR = (990, -900, 270, 820); KD0, MD0 = 820, 590; THR = 1080
ZIP, HAT, MITT, SCARF0, SCARF1, CANT, TIP, TIPL, LIFT, LIFTE = .9, 1.9, 2.9, 3.8, 5.0, 5.3, 7.0, 7.4, 8.5, 8.9
FUN, MGO, OPEN, MBACK, WAD, WADE, STOP, MOM1, PEE, TWITCH, LUNGE, UNZIP, POP = 9.1, 9.25, 9.9, 10.2, 10.3, 11.1, 11.2, 11.3, 12.7, 13.95, 14.2, 14.55, 14.75
BONK, LANDK, RUN, RUNE, SLAM, BOOTOFF, FLUSH, BACK, BACKE, READY, WHIRL, FWUMP, GO, WAD2, WAD2E, STOP2, MOM2 = \
    15.25, 15.45, 15.6, 16.5, 16.65, 18.2, 18.5, 18.75, 19.65, 19.7, 20.95, 21.9, 22.0, 22.35, 23.2, 23.3, 23.5
BUBBLES = [('MOM', -.3, 1.5, 'Arms UP.', 0), ('KID', CANT, CANT + 1.5, "Can't. Move.", 0), ('MOM', FUN, FUN + 1.4, 'Have FUN!', 0), ('KID', MOM1, MOM1 + 1.3, '...Mom?', 0),
           ('KID', PEE, PEE + 1.4, 'I need to PEE.', 1), ('KID', READY, READY + 1.2, 'Ready!', 0), ('MOM', GO, GO + 1.1, 'GO.', 0), ('KID', MOM2, MOM2 + 1.6, '...Mom?', 0)]
SFXW = [(ZIP, ZIP + .55, 'ZZZIP!', 'zp', -.08, 84), (TIPL, TIPL + .5, 'BOOF!', 'bf', .08, 80), (POP, POP + .5, 'POP!!', 'pp', -.1, 110),
        (BONK, BONK + .5, 'CLONK!', 'bk', .1, 96), (SLAM, SLAM + .5, 'SLAM!', 'sl', -.06, 90), (FLUSH, FLUSH + .7, 'FLUSH...', 'fl', .05, 70), (FWUMP, FWUMP + .5, 'FWUMP!', 'fw', -.06, 90)]
TAGS = [(-.3, 2.6, 'SNOW DAY, 9 AM'), (MOM2 - .3, T + .2, 'KID LOGIC #1')]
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
MINT = mix(mix('teal', 'yellow', .28), (1, 1, 1), .72); MINT2 = mix(mix('teal', 'yellow', .28), 'paper', .62); AQUA = mix(mix('teal', 'paper', .6), (1, 1, 1), .22)
SUIT = 'yellow'; SUITD = mix('yellow', 'orange', .45); HATC = 'orange'

# ============================================================ props
def beanie(c, R, s=1.0):
    c.save(); c.scale(s, s); inked(c, [(-R * 1.04, -R * .3), (-R * .9, -R * 1.0), (-R * .3, -R * 1.36), (R * .3, -R * 1.36), (R * .9, -R * 1.0), (R * 1.04, -R * .3)], HATC, 7, k=.45)
    for k in range(3): ln(c, [(-R * .95 + k * 0, -R * (.62 + .22 * k)), (R * .95, -R * (.62 + .22 * k))], 6, 'yellow', .9)
    box(c, -R * 1.12, -R * .46, R * 2.24, R * .3, mix(HATC, 'brick', .35), 6); ell(c, 0, -R * 1.5, R * .3, R * .3); fill(c, 'yellow', keep=True); stroke(c, 6); c.restore()
def hat_on(c, R): beanie(c, R)
def mitten(c, x, y, a=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); inked(c, [(-18, 22), (-22, -6), (-12, -26), (10, -26), (20, -4), (18, 22)], 'brick', 6, k=.5)
    inked(c, [(14, -6), (30, -16), (32, 0), (18, 8)], 'brick', 5, k=.5); box(c, -22, 14, 42, 14, 'yellow', 5); c.restore()
def boot(c, x, y, a=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); inked(c, [(-26, -44), (16, -44), (18, 6), (44, 14), (46, 34), (-28, 34)], 'navy', 7, k=.2)
    box(c, -30, -52, 50, 16, WHITE, 5); ln(c, [(-28, 26), (44, 26)], 5, mix('navy', 'ink', .3)); c.restore()
def suit_pile(c, x, a=1.0):
    """the empty puffer suit flopped in the doorway"""
    smooth(c, [(x - 150, 0), (x - 120, -60), (x - 40, -86), (x + 30, -70), (x + 90, -92), (x + 150, -40), (x + 160, 0)], k=.45); fill(c, SUIT, keep=True); stroke(c, 7)
    for e in (-1, 1): smooth(c, [(x + 40 * e, -60), (x + 120 * e, -50), (x + 200 * e, -20), (x + 210 * e, 0), (x + 60 * e, 0)], k=.5); fill(c, SUIT, keep=True); stroke(c, 7)
    ln(c, [(x - 110, -40), (x + 120, -48)], 5, SUITD); ln(c, [(x - 20, -84), (x - 10, -6)], 6, 'orange')
    ln(c, [(x - 60, -78), (x - 200, -70), (x - 260, -30)], 26, 'ink'); ln(c, [(x - 60, -78), (x - 200, -70), (x - 260, -30)], 16, 'teal')            # the scarf
    boot(c, x + 70, -36, .3, .9)
def bench(c):
    box(c, 40, -230, 440, 30, WOOD, 7)
    for e in (60, 430): box(c, e, -200, 26, 200, mix(WOOD, 'ink', .2), 6)
    for k, bx in enumerate((110, 230)): boot(c, bx, -12, 0, .9) if k == 0 else boot(c, bx, -12, 0, .9)
    box(c, 330, -300, 120, 70, 'teal', 6); box(c, 340, -310, 100, 16, mix('teal', 'paper', .4), 4)             # a basket of mittens
def coats(c):
    ln(c, [(-40, -1000), (560, -1000)], 18); ln(c, [(-40, -1000), (560, -1000)], 10, WOOD)
    for k, (x, cl) in enumerate(((40, 'orange'), (200, 'brick'), (360, 'navy'), (480, 'teal'))):
        ln(c, [(x, -1000), (x, -970)], 8)
        if k < 3: inked(c, [(x - 50, -960), (x + 50, -960), (x + 74, -620 - 30 * (k == 1)), (x - 74, -620 - 30 * (k == 1))], cl, 7, k=.35); ln(c, [(x, -955), (x, -680)], 4, mix(cl, 'ink', .3))
        else: inked(c, [(x - 6, -960), (x + 6, -960), (x + 12, -700), (x - 12, -700)], cl, 5, hard=True); [ln(c, [(x - 12 + 6 * i, -700), (x - 14 + 7 * i, -660)], 4, cl) for i in range(5)]
def mirror(c):
    x, y = 120, -1450; ell(c, x, y, 130, 170); fill(c, WOOD, keep=True); stroke(c, 8); ell(c, x, y, 108, 148); fill(c, mix(AQUA, (1, 1, 1), .4), keep=True); stroke(c, 5)
    ln(c, [(x - 50, y - 80), (x + 10, y - 130)], 10, (1, 1, 1), .8); ln(c, [(x - 40, y - 30), (x + 40, y - 100)], 6, (1, 1, 1), .6)

# ============================================================ the painted world (static)
def bath_door(c):
    x, y, ww, hh = BATH; box(c, x - 24, y - 24, ww + 48, hh + 24, WHITE, 8); rect(c, x, y, ww, hh, mix('orange', 'paper', .5))
    ell(c, x + ww / 2, y + 160, 54, 54); fill(c, 'yellow', keep=True); stroke(c, 6); ell(c, x + ww / 2 + 10, y + 150, 7, 7); fill(c, 'ink'); poly(c, [(x + ww / 2 + 40, y + 160), (x + ww / 2 + 66, y + 168), (x + ww / 2 + 40, y + 176)]); fill(c, 'orange')
def front_view(c):
    """outside the front door: snowy yard, a sled, a snowman"""
    x, y, ww, hh = FDOOR; vgrad(c, x, y, ww, hh, mix(mix('teal', 'paper', .5), (1, 1, 1), .35), mix(mix('yellow', 'paper', .5), (1, 1, 1), .4))
    c.save(); c.rectangle(x, y, ww, hh); c.clip()
    poly(c, [(x - 20, y + 420), (x + 130, y + 360), (x + 300, y + 400), (x + 300, y + hh), (x - 20, y + hh)]); fill(c, (.98, .98, 1))
    ell(c, x + 200, y + 470, 56, 52); fill(c, (1, 1, 1), keep=True); stroke(c, 6); ell(c, x + 200, y + 390, 38, 36); fill(c, (1, 1, 1), keep=True); stroke(c, 6); ell(c, x + 200, y + 390, 6, 6); fill(c, 'orange')
    box(c, x + 30, y + 640, 150, 26, 'brick', 6); ln(c, [(x + 30, y + 680), (x + 200, y + 680), (x + 220, y + 650)], 7)
    for k in range(30): r = random.Random(k); ell(c, x + r.uniform(0, ww), y + r.uniform(0, hh), 5, 5); fill(c, (1, 1, 1), .9)
    c.restore()
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: pale mint with thin white stripes; clean aqua wainscot behind the cast
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, MINT, MINT2)
    for i in range(int((X1 - X0) / 120) + 1): rect(c, X0 + 120 * i, TOP - 60, 22, -560 - TOP + 60, (1, 1, 1), .35)
    rect(c, X0, -520, X1 - X0, 440, AQUA)
    for i in range(int((X1 - X0) / 110) + 1): box(c, X0 + 110 * i + 14, -480, 82, 360, mix(AQUA, (1, 1, 1), .25), 3)
    ln(c, [(X0, -526), (X1, -526)], 10); ln(c, [(X0, -528), (X1, -528)], 4, WHITE)
    bath_door(c); coats(c); mirror(c); bench(c)
    # ---- the front door frame (the door itself is drawn live), a window beside it, a wall lamp
    front_view(c); x, y, ww, hh = FDOOR; box(c, x - 30, y - 30, 30, hh + 30, WHITE, 7); box(c, x + ww, y - 30, 30, hh + 30, WHITE, 7); box(c, x - 30, y - 60, ww + 60, 34, WHITE, 7)
    box(c, 660, -1300, 220, 300, WHITE, 8); vgrad(c, 676, -1284, 188, 268, mix(mix('teal', 'paper', .5), (1, 1, 1), .35), mix('paper', (1, 1, 1), .5))
    for k in range(10): r = random.Random(k + 50); ell(c, 676 + r.uniform(0, 188), -1284 + r.uniform(0, 268), 4, 4); fill(c, (1, 1, 1), .9)
    ln(c, [(770, -1284), (770, -1016)], 8, WHITE); ln(c, [(676, -1150), (864, -1150)], 8, WHITE); ln(c, [(640, -990), (900, -990)], 10, WOOD)
    ln(c, [(-620, -1250), (-620, -1180)], 6); inked(c, [(-680, -1180), (-560, -1180), (-590, -1100), (-650, -1100)], 'yellow', 6, hard=True)
    box(c, -800, -1550, 200, 160, WHITE, 7); rect(c, -786, -1536, 172, 132, mix('teal', 'paper', .5)); star5_(c, -700, -1470, 40, 'yellow')
    box(c, 1300, -420, 200, 300, mix('paper', (1, 1, 1), .5), 7)
    for k in range(5): ln(c, [(1325 + 38 * k, -400), (1325 + 38 * k, -140)], 10, mix('paper', 'navy', .25))
    ell(c, 1420, -1150, 70, 70); fill(c, 'ink'); ell(c, 1420, -1150, 60, 60); fill(c, WHITE); ln(c, [(1420, -1150), (1420, -1104)], 6); ln(c, [(1420, -1150), (1450, -1170)], 7)
    # ---- floor: cream + pale-teal checker tiles, a doormat at the front door
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('paper', (1, 1, 1), .45), mix('paper', 'teal', .12)); ys = [SEAM + 700 * (k / 9) ** 1.45 for k in range(10)]
    for j in range(9):
        for i in range(-2, 30):
            if (i + j) % 2: q = lambda yy, ii: X0 + 120 * ii + (yy - SEAM) * (ii * 120 + X0 - 330) / 900; poly(c, [(q(ys[j], i), ys[j]), (q(ys[j], i + 1), ys[j]), (q(ys[j + 1], i + 1), ys[j + 1]), (q(ys[j + 1], i), ys[j + 1])]); fill(c, mix('teal', 'paper', .72))
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    inked(c, [(960, -30), (1300, -30), (1340, 40), (920, 40)], 'brick', 7, hard=True); inked(c, [(990, -16), (1270, -16), (1300, 26), (960, 26)], mix('brick', 'orange', .4), 4, hard=True)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: cold bright snow light from the door + window, warm lamp by the bathroom
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.03, 1.02, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(1120, -500, 600, 600, .10, (.95, .98, 1)); pool(770, -1150, 400, 400, .06, (.95, .98, 1)); pool(-620, -1000, 400, 500, .08, (1, .9, .7))
    L *= (1 - .07 * np.clip((-1300 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    A = np.clip(A, 0, 255)
    yy = np.arange(A.shape[0]) / SC + TOP - 60; b = np.clip((yy + 1100) / 420, 0, 1) * (yy < SEAM); hi, lo = A.max(2), A.min(2)
    pale = np.clip(1 - ((hi - lo) / (hi + 1) - .16) / .16, 0, 1) * np.clip((lo - 120) / 50, 0, 1); kk = (pale * b[:, None])[..., None]
    return np.clip(A * (1 - kk * np.array([.03, .07, .14], np.float32)), 0, 255).astype(np.uint8)
def world():
    f = 'out/world_snowsuit.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
KLAND = 520; BX = -290
def kid_pos(t):
    """(x, y, rot about the feet, mode) mode: stand | fly | hide"""
    if t < TIP: return KD0, 0, 0, 'stand'
    if t < TIPL: u = clamp((t - TIP) / (TIPL - TIP)) ** 2; return KD0, 0, math.pi / 2 * u, 'stand'
    if t < LIFT: return KD0, 0, math.pi / 2 - .12 * abs(math.sin((t - TIPL) * 9)) * math.exp(-(t - TIPL) * 1.2), 'stand'
    if t < LIFTE: return KD0, 0, math.pi / 2 * (1 - ease((t - LIFT) / (LIFTE - LIFT))), 'stand'
    if t < POP: return glide(t, [(LIFTE, KD0), (WAD, KD0), (WADE, THR), (POP, THR)]), 0, 0, 'stand'
    if t < LANDK: x, y, u = arc(t, POP, LANDK, (THR, 0), (KLAND, 0), 460); return x, y, -6.28 * ease(u), 'fly'
    if t < RUNE: return glide(t, [(LANDK, KLAND), (RUN, KLAND), (RUNE, BX)]), 0, 0, 'stand'
    if t < BACK: return BX, 0, 0, 'hide'
    if t < WHIRL: return glide(t, [(BACK, BX), (BACKE, 600), (WHIRL, 600)]), 0, 0, 'stand'
    if t < FWUMP: return 680, 0, 0, 'hide'
    return glide(t, [(FWUMP, 760), (WAD2, 760), (WAD2E, THR), (T, THR)]), 0, 0, 'stand'
def kid_x(t): return kid_pos(t)[0]
def kid_y(t): return kid_pos(t)[1]
def kid_walking(t): return LANDK + .1 < t < RUNE or BACK < t < BACKE + .1 or WAD - .1 < t < WADE + .1 or WAD2 - .1 < t < WAD2E + .1
def puff(t):
    """0 = his own sweater, 1 = the full puffer suit (springs on ZIP / FWUMP)"""
    if t < ZIP: return .45
    if t < POP: return .45 + .55 * spring(t - ZIP, .35, .35)
    if t < FWUMP: return 0
    return spring(t - FWUMP, .35, .35)
def dressed(t, a, b): return (a <= t < POP) or (t >= FWUMP and b)
def has_hat(t): return dressed(t, HAT, 1)
def has_mitt(t): return dressed(t, MITT, 1)
def has_scarf(t): return dressed(t, SCARF0, 1)
MBONK = 870
def mom_x(t): return glide(t, [(0, MD0), (MGO, MD0), (MGO + .55, 930), (OPEN + .15, 930), (MBACK + .5, 640), (LUNGE, 640), (LUNGE + .3, MBONK), (BONK, MBONK), (BONK + .5, 830),
                               (WHIRL - .4, 830), (WHIRL, 700), (FWUMP, 560), (WAD2 + .2, 560), (WAD2E + .1, 850), (T, 850)])
def mom_walking(t): return MGO - .1 < t < MGO + .6 or OPEN + .15 < t < MBACK + .6 or BONK + .05 < t < BONK + .55 or WAD2 + .1 < t < WAD2E + .2
WK = Walker(kid_x, T, KID['cyc']); WM = Walker(mom_x, T, MOM['cyc'])
def door_open(t): return ease((t - OPEN) / .35)

KK = Track({**BASE, **R_, 'open': 1.1, 'ms': -.2, 'mw': .38, 'brow': .5, 'bh': .4, 'lx': -150, 'ly': -10, 'rx': 150, 'ry': -10, 'lg': .2, 'rg': .2, 'py': -.2, 'px': -.3, 'yaw': -.35}, [
    (ZIP, dict(open=1.5, brow=1, bh=1, mo=.3, ms=-.4, py=-.6), .12), (ZIP + .5, dict(mo=0, open=1.15, ms=-.2), .3),
    (HAT, dict(open=.3, ms=-.5, brow=-.3), .08), (HAT + .5, dict(open=1.1, ms=-.1, brow=.4), .3), (MITT, dict(lg=.9, rg=.9, open=1.3, brow=.7), .15),
    (SCARF1, dict(open=.6, ms=-.3, brow=-.2, mw=.3), .3), (CANT - .2, dict(yaw=-.3, px=-.4, py=-.1, open=1, ms=-.5, mw=.42, brow=.9, bh=.6), .3),
    (TIP + .1, dict(open=1.6, brow=1, bh=1, mo=.4), .12), (TIPL, dict(open=1.3, mo=.1, ms=-.4, rx=-120, ry=-80), .3),
    (LIFTE, dict(yaw=-.2, open=1.1, ms=.3, brow=.3, mo=0, rx=150, ry=-10), .3), (WAD - .1, dict(**R_, ms=.6, mw=.45), .3),
    (STOP, dict(yaw=-.75, px=-1, py=-.4, open=1.2, ms=-.2, brow=.8, bh=.9), .3), (12.0, dict(crouch=.1, lx=-30, ly=95, rx=30, ry=95, lg=.9, rg=.9, flx=26, frx=-26, open=1.3, ms=-.5, mw=.36), .2),
    (POP - .05, dict(crouch=.25), .06), (POP + .03, dict(crouch=0, lx=-140, ly=-200, rx=140, ry=-210, lg=.1, rg=.1, flx=0, frx=0, open=1.7, mo=.5, brow=1, bh=1, yaw=-.75, px=-1), .08),
    (LANDK, dict(lx=-70, ly=80, rx=70, ry=80, lg=.55, rg=.55, open=1.4, mo=.2, py=0), .15), (RUN - .1, dict(lean=-.2, crouch=.08), .15), (RUNE, dict(lean=0, crouch=0), .2),
    (BACK, dict(**R_, open=1.2, mo=0, ms=1, mw=.52, brow=.3, bh=.6, py=-.5), .1), (READY - .1, dict(lx=-150, ly=-10, rx=150, ry=-10, lg=.2, rg=.2, yaw=-.35, px=-.3, ms=1, mw=.55), .2),
    (FWUMP, dict(open=1.5, ms=-.2, mo=.2, brow=.8, bh=.8), .1), (FWUMP + .5, dict(mo=0, open=1.1, ms=.3), .3), (WAD2 - .1, dict(**R_, ms=.6, mw=.45, py=-.2), .3),
    (STOP2, dict(yaw=-.75, px=-1, py=-.4, open=1.2, ms=-.2, brow=.8, bh=.9), .3), (STOP2 + .2, dict(crouch=.1, lx=-30, ly=95, rx=30, ry=95, lg=.9, rg=.9, flx=26, frx=-26, open=1.3, ms=-.5, mw=.36), .2)])
MK = Track({**BASE, **R_, 'open': 1, 'ms': .3, 'mw': .4, 'brow': .4, 'bh': .2, 'crouch': .12, 'lean': .18, 'rx': 210, 'ry': 120, 'rg': .9, 'lx': 150, 'ly': 140, 'lg': .9, 'py': .2}, [
    (ZIP - .12, dict(ry=150), .08), (ZIP, dict(ry=10, rx=200), .1), (ZIP + .3, dict(lx=60, ly=-160, lg=.9, ry=60), .3),
    (HAT, dict(lx=190, ly=-130), .1), (HAT + .3, dict(lx=60, ly=80, lg=.55), .3), (MITT - .1, dict(rx=210, ry=90, lx=180, ly=100), .1), (MITT + .4, dict(rx=60, ry=70, lx=-60, ly=80, rg=.55, lg=.55, lean=0, crouch=0), .3),
    (SCARF0, dict(rx=200, ry=0, rg=.9, lean=.15), .15), (SCARF0 + .3, dict(rx=230, ry=-40), .1), (SCARF1, dict(rx=70, ry=80, rg=.55, lean=0, ms=.5, mw=.45, brow=-.2), .3),
    (TIP + .1, dict(open=1.4, brow=.8, bh=.8, mo=.3), .15), (LIFT - .1, dict(crouch=.2, lean=.25, rx=200, ry=110, lx=160, ly=120, mo=0, ms=-.1), .2), (LIFTE, dict(crouch=0, lean=0, rx=70, ry=80, lx=-70, ly=80), .3),
    (FUN - .1, dict(ms=.8, mw=.5, open=1.05, brow=.6, bh=.8, rx=200, ry=-120, rg=.2), .2), (OPEN - .1, dict(rx=90, ry=10, rg=.9), .15), (OPEN + .4, dict(rx=60, ry=80, rg=.55), .3),
    (MBACK + .55, dict(ms=.7, lx=-60, ly=70, rx=60, ry=70), .3), (MOM1 + .2, dict(ms=0, open=1, brow=.3), .3),
    (PEE + .3, dict(open=1.55, ms=-.5, mw=.3, brow=1, bh=1, py=-.4), .05), (TWITCH, dict(open=.4, brow=-.8, bh=0, ms=-.6), .06),
    (LUNGE, dict(lean=.3, crouch=.15, rx=210, ry=100, lx=170, ly=110, lg=.9, rg=.9, open=1.2, brow=.8), .12), (UNZIP, dict(ry=220, rx=200), .08),
    (POP, dict(lean=-.15, crouch=0, rx=150, ry=-150, lx=-150, ly=-160, rg=.2, lg=.2, open=1.6, mo=.4, py=-1), .08),
    (BONK, dict(open=.05, ms=-.6, mo=0, brow=-.7, bh=0, lean=0, lx=-90, ly=60, rx=90, ry=60, lg=.55, rg=.55, py=0), .08), (BONK + .9, dict(open=.45, ms=-.4, yaw=-.3, px=-.6), .4),
    (BOOTOFF - .2, dict(rx=40, ry=-260, rg=.9), .2), (BOOTOFF + .25, dict(rx=150, ry=20, rg=.2), .15), (BOOTOFF + .6, dict(rx=60, ry=80, rg=.55, open=.5), .3),
    (FLUSH + .2, dict(yaw=-.75, px=-1, py=0, open=.4, ms=-.5), .4), (BACKE, dict(yaw=-.4, open=.55, ms=-.3), .3),
    (FWUMP, dict(**R_, open=1.1, ms=.6, mw=.45, brow=.2, bh=.6, lean=0, rx=210, ry=-140, rg=.2, py=-.2), .2), (GO + 1.1, dict(rx=60, ry=80, rg=.55), .3),
    (WAD2E + .2, dict(open=1.4, ms=.2, brow=.6, py=-.3), .3), (MOM2 + .5, dict(open=.45, ms=-.6, brow=-.8, bh=0, crouch=.12, lean=.18, rx=200, ry=120, rg=.9, lx=150, ly=140, lg=.9), .3)])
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
    p, ft, sg = fin(KK(t), 'KID', t, WK if kid_walking(t) else None, .6); pf = puff(t)
    if pf > .5 and kid_walking(t): p['lean'] += .1 * math.sin(t * 13); ft = [(fx_ * .6, fy * .5) for fx_, fy in ft]   # stiff waddle
    if SCARF0 < t < SCARF1: u = (t - SCARF0) / (SCARF1 - SCARF0); p['yaw'] = math.sin(2 * math.pi * 3 * ease(u)) * .9; p['px'] = p['yaw']; p['open'] = .5
    if SCARF1 < t < CANT + .3: p['lean'] += .08 * math.sin((t - SCARF1) * 8) * (1 - (t - SCARF1) / .6)
    for a, b in ((12.0, POP - .1), (STOP2 + .2, T + 1)):                                   # the pee dance
        if a < t < b: q = (t - a) * 9; p['dy'] += -10 * abs(math.sin(q)); p['flx'] += 8 * math.sin(q); p['frx'] -= 8 * math.sin(q)
    p['sq'] += land(t, (ZIP + .05, HAT, LANDK, FWUMP), .14) + (.18 * math.exp(-(t - HAT) * 7) * (t > HAT) * -1 if HAT < t < HAT + .5 else 0)
    if BACK < t < BACKE + .2: p['lean'] = -.22 * (BACKE - t > .1)
    return p, ft
def mom_p(t):
    p, ft, sg = fin(MK(t), 'MOM', t, WM if mom_walking(t) else None, .6)
    if TWITCH < t < LUNGE: p['dy'] += 2 * math.sin(t * 80)
    if MOM2 + .5 < t: p['open'] = .45 * (1 + .25 * math.sin(t * 40) * (t % .7 < .2))
    p['sq'] += land(t, (BONK,), .14); return p, ft
def kid_ch(t):
    pf = clamp(puff(t), 0, 1.25)
    if pf <= 0: return KID
    return dict(KID, shirt=SUIT, trim='orange', pants=SUIT, shoe='navy', aw=KID['aw'] + 34 * pf, lw=KID['lw'] + 34 * pf, sh=KID['sh'] + 30 * pf, hip=KID['hip'] + 30 * pf)
def lag(ch, pf, xf, t, yf=lambda t: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def kid_geom(t):
    x, y, r, m = kid_pos(t); p = kid_p(t)[0]; g = geom(KID, p, x, y); hl, hr = hands_world(KID, p, x, y); pv = (x, y - 95 * min(1, abs(r) / 1.57)) if m == 'stand' else g['sp'][3]
    return rotp(g['head'], pv, r), rotp(hl, pv, r), rotp(hr, pv, r), pv, r
def khead(t): return kid_geom(t)[0]
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def mhands(t): return hands_world(MOM, mom_p(t)[0], mom_x(t), 0)

# ============================================================ physics props (live from frame 1): hat, two mittens, a boot
w = K.World(T, floor=10)
import pymunk
for xw in (X0 + 30, X1 - 30): _wl = pymunk.Segment(w.s.static_body, (xw, -2000), (xw, 100), 20); _wl.elasticity = .3; w.s.add(_wl)
_bn = pymunk.Segment(w.s.static_body, (40, -224), (480, -224), 6); _bn.friction = .8; w.s.add(_bn)                                  # the bench top
w.body('hat', [(-60, -40), (60, -40), (60, 30), (-60, 30)], 380, -340, .3, .3, rough=.9, hold=True)                                 # in the basket on the bench
w.body('mitL', [(-22, -26), (22, -26), (22, 26), (-22, 26)], 360, -330, .15, .35, rough=.9, hold=True)
w.body('mitR', [(-22, -26), (22, -26), (22, 26), (-22, 26)], 410, -330, .15, .35, rough=.9, hold=True)
w.body('boot', [(-28, -44), (44, -44), (44, 34), (-28, 34)], 0, -3000, .4, .3, rough=.9, hold=True)
BOOT0 = (THR + 40, -40)
def _aim():
    hd = mhead(BONK); ft = BONK - POP; tgt = (hd[0] + 4, hd[1] - MOM['R'] * 1.05); return (tgt[0] - BOOT0[0]) / ft, (tgt[1] - BOOT0[1] - 1600 * ft * ft) / ft
def _go_boot():
    vx, vy = _aim(); b = w.b['boot']; b.hold = False; b.position = BOOT0; b.velocity = (vx, vy); b.angular_velocity = -9
w.ev.append((POP, _go_boot))
_hat_spot = lambda t: (KD0 + 10, -420)
def _go(name, vx, vy, av):
    def f(): b = w.b[name]; b.hold = False; b.position = (THR + {'hat': 0, 'mitL': -60, 'mitR': 60}[name], {'hat': -340, 'mitL': -200, 'mitR': -200}[name]); b.velocity = (vx, vy); b.angular_velocity = av
    return f
w.ev += [(POP, _go('hat', -260, -1500, 8)), (POP + .01, _go('mitL', -700, -1100, -11)), (POP + .02, _go('mitR', 300, -1300, 13))]
w.bake()
def prop_at(name, t):
    """where the hat / mittens / boot are: worn, flying (physics), lying, picked up, sucked into the whirl"""
    if name == 'boot':
        if t < POP: return None
        if t < BONK + .02: return w.at('boot', t)
        if t < BOOTOFF: h = mhead(t); return h[0] - 6, h[1] - MOM['R'] * 1.05, -.15 + .05 * math.sin(t * 3)
        if t < BOOTOFF + .25: h = mhands(t)[1]; return h[0], h[1] - 30, -.4
        if t < BOOTOFF + .75: x, y, u = arc(t, BOOTOFF + .25, BOOTOFF + .75, mhands(BOOTOFF + .25)[1], (MBONK + 130, -36), 60); return x, y, -.4 + 2 * u
        p = (MBONK + 130, -36, 1.6)
    else:
        if t < POP: return None
        p = w.at(name, min(t, WHIRL))
    if t < WHIRL: return p
    u = ease((t - WHIRL) / .35)
    if u >= 1: return None
    return lerp(p[0], 690, u), lerp(p[1], -220, u), p[2] + 8 * u

# ============================================================ camera
CAMX = [(0, 700), (ZIP, 720), (SCARF0, 760), (TIP, 790), (TIPL, 860), (LIFT, 860), (LIFTE, 800), (FUN, 820), (OPEN, 900), (STOP, 930), (PEE, 940), (POP, 930), (BONK, 820), (LANDK, 760),
        (RUN + .2, 680), (RUNE, 60), (SLAM + .1, -140), (SLAM + .4, -140), (17.9, 700), (FLUSH, 740), (BACK + .1, 680), (BACKE, 640), (READY, 650), (WHIRL, 690), (FWUMP, 720), (WAD2E, 900), (T, 960)]
CAMZ = [(0, 1.08), (ZIP, 1.05), (SCARF0, 1.0), (TIP, .98), (LIFTE, 1.0), (FUN, .97), (STOP, 1.0), (PEE, 1.06), (POP, .98), (BONK, .96), (RUNE, .94), (SLAM + .4, .96),
        (17.9, 1.02), (BOOTOFF, 1.08), (FLUSH, 1.06), (BACKE, .98), (WHIRL, 1.0), (FWUMP, 1.02), (WAD2E, 1.0), (T, 1.08)]
HITS = ((ZIP, .03), (TIPL, .06), (POP, .08), (BONK, .12), (SLAM, .07), (FWUMP, .06))
PUNCH = ((ZIP, .05), (TIPL, .05), (POP, .07), (BONK, .11), (SLAM, .06), (FWUMP, .06), (PEE, .04))
STOPS = [(BONK, .20), (SLAM, .10)]
ZOOM = .96 * 1.12
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q + sum(a * spring(t - t0, .08, .5) * math.exp(-(t - t0) * 3.2) for t0, a in PUNCH if t >= t0)
    cy = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z); sx, sy = K.shake(t, ((TIPL, .4), (POP, .55), (BONK, .9), (SLAM, .6), (FWUMP, .4)))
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
    rays(ZIP, KD0, -330, 70, 150, 7, 'paper', .3); dust(TIPL, KD0 - 120, 0, 8, .9); rays(POP, THR, -260, 90, 200, 11, 'yellow', .4, -3.1, -.05)
    hd = mhead(BONK); rays(BONK, hd[0], hd[1] - 60, 80, 160, 9, 'yellow', .4, -3.1, -.05); dust(LANDK, KLAND, 0, 6, .7)
    rays(SLAM, BATH[0] + BATH[2] / 2, -500, 150, 260, 9, 'paper', .35, -3.1, -.05); dust(RUNE - .05, BX + 60, 0, 6, .7)
    if SCARF0 < t < SCARF1:                                                                # spin lines
        h = khead(t)
        for k in range(3): a = t * 9 + k * 2.1; c.new_path(); c.arc(h[0], h[1] + 100, 130 + 10 * k, a, a + 1.0); stroke(c, 7, 'ink', .55)
    if BONK + .3 < t < BOOTOFF:                                                            # little stars round Mom's head
        h = mhead(t)
        for k in range(3): a = t * 4 + k * 2.1; star5_(c, h[0] + 100 * math.cos(a), h[1] - 110 + 26 * math.sin(a), 20, 'ink'); star5_(c, h[0] + 100 * math.cos(a), h[1] - 110 + 26 * math.sin(a), 14, 'yellow')
    if WHIRL < t < FWUMP + .1:                                                             # ONE whirl of speed-dressing: a dust ball with limbs
        u = (t - WHIRL) / (FWUMP - WHIRL); cx_, cy_ = 690, -260; R = 230 * min(1, u * 5) * (1 + .06 * math.sin(t * 40))
        for k in range(9): r = random.Random(k); a = r.uniform(0, 6.3) + t * 7; ell(c, cx_ + R * .55 * math.cos(a), cy_ + R * .5 * math.sin(a), R * .5 + 6, R * .42 + 6); fill(c, 'ink')
        for k in range(9): r = random.Random(k); a = r.uniform(0, 6.3) + t * 7; ell(c, cx_ + R * .55 * math.cos(a), cy_ + R * .5 * math.sin(a), R * .5, R * .42); fill(c, mix('paper', (1, 1, 1), .5))
        for k in range(4): a = t * 11 + k * 1.57; ex, ey = cx_ + R * .95 * math.cos(a), cy_ + R * .8 * math.sin(a); ln(c, [(cx_ + R * .6 * math.cos(a), cy_ + R * .5 * math.sin(a)), (ex, ey)], 26); ln(c, [(cx_ + R * .6 * math.cos(a), cy_ + R * .5 * math.sin(a)), (ex, ey)], 14, ('yellow', 'brick', 'skin', 'orange')[k])
        for k in range(5): a = t * 5 + k * 1.3; c.new_path(); c.arc(cx_, cy_, R * 1.15, a, a + .6); stroke(c, 7, 'ink', .6)
    if t > OPEN:                                                                           # snow blowing in through the open door
        for k in range(14):
            r = random.Random(k); ph = (t * r.uniform(.25, .45) + r.random()) % 1; x = FDOOR[0] + 200 - ph * r.uniform(500, 900); y = -700 + r.uniform(0, 650) + 60 * math.sin(t * 2 + k) + ph * 120
            ell(c, x, y, 7, 7); fill(c, 'ink', .35 * math.sin(math.pi * ph)); ell(c, x, y, 5, 5); fill(c, (1, 1, 1), .95 * math.sin(math.pi * ph))

# ============================================================ frame
BG = None
def front_door(c, t):
    x, y, ww, hh = FDOOR; o = door_open(t)
    if o < 1: q = ww * (1 - o * .82); box(c, x + ww - q, y, q, hh, mix('brick', 'orange', .25), 7); [box(c, x + ww - q + q * .14, y + 80 + 330 * k, q * .72, 280, mix('brick', 'orange', .45), 5) for k in range(2)]; ell(c, x + ww - q + q * .12, y + 440, 12 * (1 - o) + 3, 12); fill(c, 'yellow', keep=True); stroke(c, 4)
    else: box(c, x + ww - 50, y, 50, hh, mix('brick', 'ink', .15), 7)
def bath_panel(c, t):
    x, y, ww, hh = BATH; o = ease((t - (RUNE - .3)) / .2) * (1 - ease((t - (SLAM - .05)) / .05)) + ease((t - (BACK - .25)) / .15) * (1 - ease((t - (BACKE + .3)) / .3))
    q = ww * (1 - o * .8); box(c, x, y, q, hh, WHITE, 7); box(c, x + q * .14, y + 80, q * .72, 300, mix(WHITE, 'teal', .08), 4); box(c, x + q * .14, y + 430, q * .72, 300, mix(WHITE, 'teal', .08), 4)
    if o < .5: ell(c, x + q - 30, y + 450, 12, 12); fill(c, 'yellow', keep=True); stroke(c, 4)
    if SLAM < t < SLAM + .4:
        for k in range(3): ln(c, [(x + ww + 30, y + 200 + 160 * k), (x + ww + 70, y + 190 + 160 * k)], 7, 'ink', .7 * (1 - (t - SLAM) / .4))
def render_t(t, tc=None):
    global BG
    if BG is None: BG = world()
    cam = camera(t); t = t if tc is None else tc; z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    glow(out, cam, -620, -1120, 260, 'yellow', .12); glow(out, cam, 1120, -500, 360, 'paper', .08)
    lay(lambda c: front_door(c, t), FDOOR[0] - 40, FDOOR[1] - 20, FDOOR[0] + FDOOR[2] + 20, 10, **prop)
    lay(lambda c: bath_panel(c, t), BATH[0] - 20, BATH[1] - 20, BATH[0] + BATH[2] + 120, 10, **prop)
    # ---- props still in the basket before they are worn
    def basket(c):
        if t < HAT - .25: beanie(c, 40, 1.0) if False else None
        if t < HAT - .3: c.save(); c.translate(380, -330); beanie(c, 44); c.restore()
        if t < MITT - .2: mitten(c, 360, -330, -.3); mitten(c, 410, -330, .3)
        if t < POP and not (SCARF0 - .3 < t): ln(c, [(250, -232), (300, -260), (340, -236)], 26); ln(c, [(250, -232), (300, -260), (340, -236)], 16, 'teal')
    lay(basket, 180, -420, 480, -200, **prop)
    if POP <= t < WHIRL + .3: lay(lambda c: suit_pile(c, THR, 1), THR - 300, -160, THR + 260, 20, **prop)
    # ---- Mom (back)
    mp, mf, mx = *mom_p(t), mom_x(t); soft_shadow(out, cam, mx, 6, 110, 18, .3)
    hold = None
    if t < ZIP + .35 or (MITT - .1 < t < MITT + .35): hold = {'r': (khead(t)[0] - 10, khead(t)[1] + 150 + 120 * (1 - ease((t - ZIP) / .2)) * (t < ZIP + .35))}
    if HAT - .3 < t < HAT + .15: hold = {'l': (khead(t)[0], khead(t)[1] - KID['R'] * 1.5)}
    if SCARF0 < t < SCARF1: a = (t - SCARF0) * 2 * math.pi * 3; h = khead(t); hold = {'r': (h[0] + 70 * math.cos(a), h[1] + 100 + 20 * math.sin(a))}
    if LUNGE + .25 < t < POP: g = geom(kid_ch(t), kid_p(t)[0], kid_x(t), 0); hold = {'r': (g['sp'][6][0] - 30, g['sp'][6][1] + 40 + 140 * ease((t - UNZIP) / .18))}
    if WHIRL < t < FWUMP: pass
    else: lay(lambda c: draw_char(c, MOM, mp, mx, 0, mf if mom_walking(t) else None, lag(MOM, mom_p, mom_x, t), hold=hold), mx - 560, -1150, mx + 560, 140, **prop)
    # ---- the kid
    kx, ky, kr, km = kid_pos(t); kp, kf = kid_p(t); ch = kid_ch(t)
    def kid_draw(c):
        g = geom(ch, kp, kx, ky); pv = (kx, ky - 95 * min(1, abs(kr) / 1.57)) if km == 'stand' else g['sp'][3]
        if kr: c.save(); c.translate(*pv); c.rotate(kr); c.translate(-pv[0], -pv[1])
        draw_char(c, ch, kp, kx, ky, kf if kid_walking(t) else None, lag(KID, kid_p, kid_x, t, kid_y), hat=hat_on if has_hat(t) else None)
        if has_mitt(t):
            for hd_ in hands_world(ch, kp, kx, ky): mitten(c, hd_[0], hd_[1], 0, 1.0)
        if has_scarf(t):
            tp = g['top']; ell(c, tp[0], tp[1] + 6, ch['sh'] * .78, 26); fill(c, 'teal', keep=True); stroke(c, 7); ln(c, [(tp[0] - ch['sh'] * .5, tp[1] + 2), (tp[0] + ch['sh'] * .5, tp[1] + 10)], 5, 'yellow')
            S = SCARFS(t); tail = [(tp[0] + 20 + (q[0] - S[0][0]), tp[1] + 20 + (q[1] - S[0][1])) for q in S]
            smooth(c, tail, closed=False); stroke(c, 30); smooth(c, tail, closed=False); stroke(c, 18, 'teal')
        if kr: c.restore()
    if km != 'hide' and not (WHIRL < t < FWUMP):
        if kr == 0 or km == 'fly': soft_shadow(out, cam, kx, 6, 80 + 50 * puff(t), 16, .3)
        else: soft_shadow(out, cam, kx + 120, 6, 200, 18, .3)
        lay(kid_draw, kx - 520, ky - 800, kx + 520, ky + 200, **prop)
    # ---- loose things
    def loose(c):
        for nm in ('hat', 'mitL', 'mitR', 'boot'):
            q = prop_at(nm, t)
            if q is None: continue
            if nm == 'hat': c.save(); c.translate(q[0], q[1] + 20); c.rotate(q[2]); beanie(c, 44); c.restore()
            elif nm == 'boot': boot(c, *q)
            else: mitten(c, *q)
    lay(loose, cam.cx - 700, -1500, cam.cx + 700, 100, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)
def _scarf_anchor(t):
    if not has_scarf(t): return KD0, -300, math.pi / 2
    g = geom(KID, kid_p(t)[0], kid_x(t), kid_y(t)); a = math.pi / 2 + .9 * math.sin(t * 3) * (SCARF0 < t < SCARF1 + .5)
    if SCARF0 < t < SCARF1: a = (t - SCARF0) * 2 * math.pi * 3 + math.pi
    return g['top'][0], g['top'][1], a
_SC = K.chains(_scarf_anchor, T, n=6, seg=18, strands=1, spread=0, floor=-10)
def SCARFS(t): return [tuple(p) for p in _SC(t)[0]]

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM))
    for a, b, s in TAGS:
        if a <= t < b:
            c.select_font_face('Anton'); c.set_font_size(66); dx = max(0, (c.text_extents(s).width + 60) / 2 + 90 - 220); c.save(); c.translate(dx, 0); tag(c, s, (t - a) * SLOW, (b - a) * SLOW); c.restore()
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'zp': x, y = cam.px(KD0 + 170, -600)
            elif who == 'bf': x, y = cam.px(KD0 + 330, -380)
            elif who == 'pp': x, y = cam.px(THR - 60, -820)
            elif who == 'bk': h = mhead(BONK); x, y = cam.px(h[0] - 160, h[1] - 330)
            elif who == 'sl': x, y = cam.px(BATH[0] + 130, -1050)
            elif who == 'fl': x, y = 300, 640
            else: x, y = cam.px(940, -760)
            sfx_word(c, clamp(x, 220, 860), clamp(y, 420, 1400), s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * 1.25 + (70 if who == 'KID' and has_hat(t) else 0); x, y = cam.px(h[0], h[1] - up)
            if who == 'KID' and TIPL < t < LIFTE: x, y = cam.px(h[0] - 40, h[1] - 220)
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
FASTS = ((ZIP - .05, ZIP + .3), (SCARF0, SCARF1), (TIP, TIPL + .2), (LUNGE, LANDK + .1), (RUN, RUNE + .1), (BACK, BACKE), (WHIRL, FWUMP + .2))
VIG = None
def render(f, subs=True):
    global VIG
    t = f / FPS / SLOWF; fast = any(a <= t < b for a, b in FASTS); st = 1 if fast else 2; q = (f // st) * st / FPS / SLOWF; tc = K.warp(q, STOPS); fz = K.frozen(t, STOPS)
    A = render_t(t, tc)
    if fast and not fz: A = .8 * A + .2 * render_t(t, max(0, tc - .8 / FPS / SLOWF))
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .16 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32)
    build = clamp((t - 11) / 3) * (t < POP + .3); dead = clamp((t - BONK - .5) / .8) * (t < BACK); G = K.grade(A, f, VIG, warm=build - .5 * dead, sat=1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(BONK * FPS * SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit:
        px, py = camera(t).px(*mhead(BONK)); c.set_source_rgb(*C['ink'])
        for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()
    if subs: comic_words(c, t)
    s.flush(); return out

# ============================================================ voices (English cast, Kokoro; see vo/make_vo.py)
VO = []
def load_vo():
    import soundfile as sf
    global VO
    if os.path.exists('vo/snowsuit/0.wav'):
        VO = [(w_, max(.06, a * SLOWF + .10), sf.read(f'vo/snowsuit/{i}.wav')[0]) for i, (w_, a, *_) in enumerate(BUBBLES)]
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
        a = sf.read('out/ss_raw.wav')[0]; SR = 48000; y = np.zeros(len(a)); d = np.zeros(len(a))
        for w_, t0, q in VO: i = int(t0 * SR); q = q[:len(y) - i]; y[i:i + len(q)] += q; d[i:i + len(q)] = 1
        d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/ssv_raw.wav', x, SR)
        for w_, t0, q in VO:
            i, j = int(t0 * SR), int(t0 * SR) + len(q); v = 20 * np.log10(np.sqrt((y[i:j] ** 2).mean()) * 1.25); b = 20 * np.log10(np.sqrt(((a[i:j] * .6 * .5) ** 2).mean()) + 1e-9); print(w_, round(t0, 2), round(t0 + len(q) / SR, 2), 'voice over bed dB', round(v - b, 1))
        I = float(subprocess.run('ffmpeg -nostdin -i out/ssv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0])
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/ssv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/SNOWSUIT_audio.wav'], check=True); print('gain', -18 - I)
    elif m == 'check':
        print('boot aim', [round(v) for v in _aim()], 'mom head at bonk', [round(v) for v in mhead(BONK)], 'hits', len(w.hits))
        for tt in np.arange(POP, BONK + .3, .05): x, y, a = w.at('boot', tt); print(round(tt, 2), 'boot', round(x), round(y))
        for nm in ('hat', 'mitL', 'mitR'): print(nm, [round(v) for v in w.at(nm, WHIRL - .1)])
    elif m == 'test':
        L = [cv2.resize(render(int(round(float(x) * FPS * SLOWF)))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/ss_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -tune animation -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n))
        subprocess.run(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_c.txt -i out/SNOWSUIT_audio.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {sys.argv[2]}'.split(), check=True); print('done')
