"""'LEAVING THE PLAYGROUND: THE BONELESS KID'. Original, general-audience comedy short, 22s (snowy winter park).
Hook:   snowy playground (yellow slide, swing set, pines, bench, lamp post, little snowman): Dad leaning back,
        pulling the kid's arm - the kid is MELTED into a puddle in the snow, his arm stretched like a noodle
        "NOOOOO!!" + caption 'LEAVING THE PLAYGROUND:'.
Beat 1: Dad on the bench "Time to go home!" -> lifts the kid under the arms -> the kid oozes through his hands
        *SHLOOOP!* puddle at his feet -> "...he has NO bones."
Beat 2: 'TRY #2:' low angle, over-the-shoulder carry: kid drapes like a wet towel "...like a WET TOWEL."
Beat 3: 'TRY #3:' kid clamped to the slide ladder, Dad pulls, the arm stretches across the playground
        *STRETCH...* -> *BOIIING!* the arm snaps back, Dad slingshots into a snow pile *WHUMP!*
Close-up (the one face shot): snowy Dad, sly: "Okay... who wants..." -> "...HOT CHOCOLATE?"
Twist:  kid SNAPS solid *SHING!* 'BONES: RESTORED.' -> Mom at the gate with mugs + a shovel: "And YOU...
        go shovel the car." -> Dad melts *SHLOOOP!* PLOT TWIST: DAD HAS NO BONES EITHER. -> kid sipping,
        deadpan "It runs in the family." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes85 import hat, snow_fall
from scenes101 import pine, snowman
import scenes13
from scenes13 import card as _card13

_F = [0.0]


def cam(ctx, cx, cy, z, rot=0, shake=0, f=0, sx=W / 2, sy=H / 2):
    t = _F[0]
    dx = 5 * math.sin(t * 0.045) + shake * 0.55 * (math.sin(t * 2.3) + math.sin(t * 3.9 + 1.3))
    dy = 4 * math.sin(t * 0.06 + 2) + shake * 0.55 * (math.sin(t * 2.9 + 0.7) + math.sin(t * 4.3))
    rr = rot + 0.25 * math.sin(t * 0.035)
    ctx.translate(sx + dx, sy + dy); ctx.rotate(math.radians(rr)); ctx.scale(z, z); ctx.translate(-cx, -cy)


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
SNOW = hx('f6fbff'); SNOWSH = hx('d4e6fb'); BROWN = hx('7a4a2c')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('3d7bff'), sleeve=1.0)
DAD = dict(doodle.DAD, shirt=hx('1fa0a0'), pants=hx('34477e'), sleeve=1.0)
MOM = dict(doodle.MOM_G, shirt=hx('9b4dff'), sleeve=1.0)
N = 660
GND = 1560
KK, KD, KM = 0.86, 1.12, 1.08

CAPS = {'p1': [[("LEAVING THE ", OUT), ("PLAYGROUND:", BLUE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD HAS ", OUT), ("NO BONES EITHER.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ set
def slide(ctx, x=1500):
    top = GND - 560
    # ladder (behind)
    for lx in (x - 70, x + 30):
        rect_r(ctx, lx, top - 40, 24, GND - top + 40, 10); fl(ctx, hx('e8323f'), 4)
    for k in range(7):
        yy = top + 40 + k * 72
        rect_r(ctx, x - 60, yy, 100, 16, 6); fl(ctx, hx('ffb02e'), 3)
    # platform + rails
    rect_r(ctx, x - 90, top - 20, 230, 34, 10); fl(ctx, hx('1f8bff'), 4)
    rect_r(ctx, x - 80, top - 20, 220, 24, 8); ctx.new_path()
    ctx.move_to(x - 85, top - 20); ctx.line_to(x - 85, top - 140); ctx.line_to(x + 130, top - 140); ctx.line_to(x + 130, top - 20)
    ink(ctx, 14); ctx.stroke_preserve(); setc(ctx, hx('e8323f')); ctx.set_line_width(8); ctx.stroke()
    # snow cap on the platform
    ctx.new_path(); ctx.move_to(x - 95, top - 18); ctx.curve_to(x - 40, top - 60, x + 80, top - 60, x + 145, top - 18); ctx.close_path(); fl(ctx, SNOW, 4)
    # chute
    ctx.new_path(); ctx.move_to(x + 130, top - 10)
    ctx.curve_to(x + 330, top + 60, x + 430, GND - 200, x + 560, GND - 70)
    ctx.line_to(x + 600, GND - 70); ctx.line_to(x + 600, GND - 20)
    ctx.line_to(x + 540, GND - 20)
    ctx.curve_to(x + 400, GND - 150, x + 300, top + 120, x + 110, top + 50); ctx.close_path(); fl(ctx, hx('ffd23f'), 6)
    ctx.new_path(); ctx.move_to(x + 140, top + 10); ctx.curve_to(x + 320, top + 80, x + 410, GND - 190, x + 545, GND - 62)
    setc(ctx, (1, 1, 1, 0.55)); ctx.set_line_width(10); ctx.stroke()
    rect_r(ctx, x + 580, GND - 70, 20, 70, 6); fl(ctx, hx('e8323f'), 3)


def swings(ctx, x=420, lf=0):
    top = GND - 640
    for sx_ in (-1, 1):
        for lx in (x - 330, x + 330):
            ctx.move_to(lx, top); ctx.line_to(lx + sx_ * 90, GND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ink(ctx, 26); ctx.stroke_preserve(); setc(ctx, hx('3fd6a0')); ctx.set_line_width(16); ctx.stroke()
    rect_r(ctx, x - 350, top - 18, 700, 36, 14); fl(ctx, hx('1fa0a0'), 5)
    ctx.new_path(); ctx.move_to(x - 350, top - 14); ctx.curve_to(x - 200, top - 50, x + 200, top - 50, x + 350, top - 14); ctx.close_path(); fl(ctx, SNOW, 4)
    for i, (sx_, col) in enumerate(((x - 160, PINK), (x + 160, PURPLE))):
        a = (0.22 * math.sin(lf * 0.07 + 1.3) if i == 1 else 0.05 * math.sin(lf * 0.05))
        ctx.save(); ctx.translate(sx_, top); ctx.rotate(a)
        for cx_ in (-55, 55):
            ctx.move_to(cx_, 0); ctx.line_to(cx_, 430)
        ctx.set_dash([10, 6]); ink(ctx, 6); ctx.stroke(); ctx.set_dash([])
        rect_r(ctx, -80, 420, 160, 28, 10); fl(ctx, col, 4)
        ctx.restore()


def bench(ctx, x=1000):
    for lx in (x - 210, x + 190):
        rect_r(ctx, lx, GND - 130, 22, 130, 6); fl(ctx, hx('3a3a4a'), 4)
    rect_r(ctx, x - 240, GND - 150, 480, 34, 10); fl(ctx, hx('c98450'), 5)
    for k in range(3):
        rect_r(ctx, x - 240, GND - 330 + k * 55, 480, 34, 10); fl(ctx, hx('b8743e'), 4)
    ctx.new_path(); ctx.move_to(x - 240, GND - 330); ctx.curve_to(x - 100, GND - 370, x + 100, GND - 370, x + 240, GND - 330); ctx.close_path(); fl(ctx, SNOW, 4)


def lamp(ctx, x, lf):
    rect_r(ctx, x - 14, GND - 760, 28, 760, 10); fl(ctx, hx('34477e'), 4)
    ellipse(ctx, x, GND - 790, 120, 120); setc(ctx, (1, 0.95, 0.6, 0.18)); ctx.fill()
    rect_r(ctx, x - 45, GND - 850, 90, 100, 18); fl(ctx, hx('fff2a8'), 5)
    poly(ctx, [(x - 65, GND - 850), (x, GND - 900), (x + 65, GND - 850)]); fl(ctx, hx('34477e'), 4)
    ellipse(ctx, x, GND - 905, 40, 16); fl(ctx, SNOW, 3)


def gate(ctx, x=-260):
    for lx in (x - 160, x + 160):
        rect_r(ctx, lx - 22, GND - 520, 44, 520, 10); fl(ctx, hx('a8642e'), 5)
        ellipse(ctx, lx, GND - 528, 34, 18); fl(ctx, SNOW, 3)
    ctx.save(); ctx.translate(x, GND - 600); ctx.rotate(-0.03)
    rect_r(ctx, -190, -60, 380, 110, 22); fl(ctx, hx('22b45a'), 6)
    text(ctx, "PARK", 0, 26, 78, WHITE, ow=8, shadow=False)
    ctx.new_path(); ctx.move_to(-190, -50); ctx.curve_to(-80, -90, 80, -90, 190, -50); ctx.close_path(); fl(ctx, SNOW, 4)
    ctx.restore()


def mug(ctx, x, y, s=1.0, col=PINK, lf=0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(38, 0, 20, -1.5, 1.5); ink(ctx, 18); ctx.stroke()
    ctx.new_path(); ctx.arc(38, 0, 20, -1.5, 1.5); setc(ctx, col); ctx.set_line_width(9); ctx.stroke()
    rect_r(ctx, -36, -42, 72, 84, 14); fl(ctx, col, 4)
    ellipse(ctx, 0, -38, 30, 8); fl(ctx, hx('7a4a2c'), 3)
    ellipse(ctx, -8, -48, 12, 9); fl(ctx, WHITE, 3); ellipse(ctx, 10, -46, 10, 8); fl(ctx, WHITE, 3)   # marshmallows
    ctx.restore()
    for k in range(2):
        ox = x - 12 * s + 24 * k * s
        ctx.new_path(); ctx.move_to(ox, y - 56 * s)
        ctx.curve_to(ox - 14 * s, y - 80 * s - 5 * math.sin(lf * 0.2 + k), ox + 14 * s, y - 94 * s, ox, y - 120 * s)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def snowpile(ctx, x, w, h, seed=1):
    rnd = random.Random(seed)
    ctx.new_path(); ctx.move_to(x - w, GND + 10)
    n = 5
    for i in range(n):
        x0 = x - w + 2 * w * i / n; x1 = x - w + 2 * w * (i + 1) / n
        hh = h * (0.7 + 0.3 * rnd.random()) * math.sin(math.pi * (i + 0.5) / n) ** 0.5
        ctx.curve_to(x0 + 10, GND - hh, x1 - 10, GND - hh, x1, GND - hh * 0.5 if i < n - 1 else GND + 10)
    ctx.close_path(); fl(ctx, SNOW, 5)


def park(ctx, lf):
    ctx.set_source(vgrad(ctx, 0, 0, 0, GND, [(0, hx('8fc4ff')), (0.7, hx('cfe3ff')), (1, hx('ffd9e8'))]))
    ctx.rectangle(-3000, -2000, 9000, 6000); ctx.fill()
    # sun + clouds
    ellipse(ctx, 1950, 420, 150, 150); setc(ctx, (1, 0.95, 0.7, 0.35)); ctx.fill()
    ellipse(ctx, 1950, 420, 90, 90); fl(ctx, hx('fff2a8'), 4)
    for cx_, cy_, s in ((200, 380, 1.0), (1180, 300, 0.8), (2500, 520, 0.9)):
        cloud(ctx, cx_ + 10 * math.sin(lf * 0.01), cy_, s)
    # far snowy hills
    ctx.new_path(); ctx.move_to(-3000, GND - 300)
    ctx.curve_to(-600, GND - 600, 400, GND - 420, 1100, GND - 520); ctx.curve_to(1800, GND - 640, 2600, GND - 400, 6000, GND - 380)
    ctx.line_to(6000, GND); ctx.line_to(-3000, GND); ctx.close_path(); fl(ctx, hx('e4efff'), 5)
    for px, s in ((-120, 1.3), (180, 1.0), (760, 1.15), (2250, 1.3), (2550, 1.0), (2850, 1.2)):
        pine(ctx, px, GND - 330, s)
    # picket fence
    for k in range(-14, 40):
        fx = k * 90
        poly(ctx, [(fx - 26, GND - 60), (fx - 26, GND - 250), (fx, GND - 285), (fx + 26, GND - 250), (fx + 26, GND - 60)]); fl(ctx, hx('fffaf0'), 3)
        ellipse(ctx, fx, GND - 280, 24, 10); setc(ctx, SNOW); ctx.fill()
    ctx.rectangle(-3000, GND - 220, 9000, 20); fl(ctx, hx('fffaf0'), 3)
    # bird on the fence
    bx = 2050
    ellipse(ctx, bx, GND - 320, 34, 28); fl(ctx, RED, 4)
    ellipse(ctx, bx + 26, GND - 344, 20, 20); fl(ctx, RED, 4)
    poly(ctx, [(bx + 44, GND - 348), (bx + 62, GND - 342), (bx + 44, GND - 336)]); fl(ctx, ORANGE, 2)
    ellipse(ctx, bx + 30, GND - 350, 4, 5); setc(ctx, INK); ctx.fill()
    # ground
    ctx.rectangle(-3000, GND - 60, 9000, 3000); setc(ctx, SNOW); ctx.fill()
    ctx.move_to(-3000, GND - 60); ctx.line_to(6000, GND - 60); ink(ctx, 5); ctx.stroke()
    rnd = random.Random(126)
    for k in range(40):     # footprints + sparkles in the snow
        x = rnd.uniform(-800, 3000); y = rnd.uniform(GND - 30, GND + 420)
        ellipse(ctx, x, y, 14, 7); setc(ctx, SNOWSH); ctx.fill()
    gate(ctx)
    lamp(ctx, 760, lf)
    swings(ctx, 260, lf)
    snowman(ctx, 2560, GND + 10, lf)
    slide(ctx)
    bench(ctx)
    # cute details: a lost mitten + a sled
    ellipse(ctx, 1240, GND + 70, 34, 24); fl(ctx, GREEN, 4)
    rect_r(ctx, 2160, GND + 20, 260, 34, 14); fl(ctx, hx('e8323f'), 5)
    ctx.new_path(); ctx.move_to(2150, GND + 70); ctx.line_to(2440, GND + 70); ctx.curve_to(2470, GND + 70, 2480, GND + 40, 2460, GND + 20); ink(ctx, 6); ctx.stroke()


# ------------------------------------------------------------------ characters
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def noodle(ctx, a, b, lf, wig=26, col=None, w=24):
    """stretchy rubber arm from a to b with a jelly wobble"""
    col = col or KID['skin']
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    ctx.new_path()
    for i in range(41):
        t = i / 40
        o = wig * math.sin(math.pi * t) * math.sin(t * 9 + lf * 0.6)
        sag = 40 * math.sin(math.pi * t) * min(1, L / 600)
        px, py = x0 + (x1 - x0) * t + nx * o, y0 + (y1 - y0) * t + ny * o + sag
        (ctx.move_to if i == 0 else ctx.line_to)(px, py)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    path = ctx.copy_path()
    setc(ctx, INK); ctx.set_line_width(w + 7); ctx.stroke()
    ctx.append_path(path); setc(ctx, col); ctx.set_line_width(w); ctx.stroke()
    ellipse(ctx, x1, y1, w * 0.85, w * 0.85); fl(ctx, col, 3)


def kid(ctx, x, gy, u, lf, f_=1, eye='shock', mouth='scream', k=KK, arm=None, hat_on=True, sx=None, sy=None, anchor=None, **kw):
    """the kid. u = melt 0 (solid) .. 1 (puddle). arm = (ax, ay) to stretch the front arm toward (noodle).
    sx/sy override the squash; anchor = point the squash scales around (default the feet)."""
    wob = math.sin(lf * 0.45) * 0.05 * u
    sx_ = sx if sx is not None else 1 + 0.55 * u + wob
    sy_ = sy if sy is not None else 1 - 0.5 * u - wob
    ax_, ay_ = anchor or (x, gy)
    if u > 0.05 and anchor is None:
        ellipse(ctx, x, gy + 4, 120 * k * sx_, 22 * k); setc(ctx, SNOWSH); ctx.fill()
    q = dict(torso=-38 * u, head=-22 * u, lsh=lerp(12, 70, u), lel=lerp(-15, 10, u), rsh=lerp(-12, -60, u), rel=lerp(-15, 10, u),
             lhip=lerp(6, 80, u), lkn=lerp(-4, -8, u), rhip=lerp(-6, 75, u), rkn=lerp(-4, -6, u), eye=eye, mouth=mouth)
    if arm is not None:
        q['rsh'] = 100
        q['rel'] = 0
    q.update(kw)
    ctx.save(); ctx.translate(ax_, ay_); ctx.scale(sx_, sy_); ctx.translate(-ax_, -ay_)
    hip_y = lerp(gy - (186 - 68 * 1.35) * k, gy - 40 * k, u)
    d = draw_hip(ctx, x, hip_y, k, f_, KID, P(**q))
    if hat_on:
        hat(ctx, d, hx('1f8bff'))
    ctx.restore()
    tr = lambda p: (ax_ + (p[0] - ax_) * sx_, ay_ + (p[1] - ay_) * sy_)
    out = {kk: tr(v) for kk, v in d.items() if kk != 'R'}
    out['R'] = d['R'] * sy_
    if arm is not None:
        noodle(ctx, out['front'], arm, lf)
    return out


def dad(ctx, x, lf, p, f_=1, g=GND, beanie=True):
    d = stand(ctx, DAD, x, KD, p, f_, g)
    if beanie:
        hat(ctx, d, hx('ff8a1f'))
    return d


# ------------------------------------------------------------------ shot 1: hook
DX, KX = 900, 1140


def hook_scene(ctx, lf):
    park(ctx, lf)
    j = math.sin(lf * 0.5)
    dd = dad(ctx, DX + 6 * j, lf, P(eye='glare', mouth='scream', torso=-16, head=-6, rsh=78, rel=-6, lsh=70, lel=-10,
                                      lhip=-14, lkn=10, rhip=18, rkn=-8))
    grip = dd['front']
    kid(ctx, KX, GND + 60, 0.85, lf, -1, 'shock', 'scream', arm=(grip[0] + 6, grip[1] + 4))
    sweat(ctx, dd['head'][0] - dd['R'] * 1.05, dd['head'][1] - dd['R'] * 0.4, lf, 0.8)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.14 + 0.05 * eio(pop(lf, 0, 54))
    ty = 160 if os.environ.get('THUMB') else 0
    ctx.save(); cam(ctx, 1080, 1250 - ty, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    snow_fall(ctx, lf, 20, 0.7)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"NOOOOO!!\"", 540, 1460, 150, WHITE, -0.03 + 0.02 * math.sin(lf * 0.4), t)


# ------------------------------------------------------------------ shot 2: time to go -> lift -> SHLOOP
def s2(ctx, f):
    il = f - 60   # 0..110
    z = 1.12 + 0.06 * eio(il / 110)
    ctx.save(); cam(ctx, 1080, 1230, z, -1.0, shake_at(il, [74], 6, 9), f)
    park(ctx, f)
    if il < 36:     # Dad at the bench calls; kid happy on the snow
        dad(ctx, 900, il, P(eye='happy', mouth='open', rsh=150, rel=-20, lsh=20, lel=-30, head=4))
        kid(ctx, 1260, GND + 40, 0.0, il, -1, 'happy', 'grin', lsh=150, lel=-20, rsh=-150, rel=20)
        ctx.restore()
        label2(ctx, "\"Time to go", "home, buddy!\"", WHITE, pop(il, 3, 7), 112, col2=GOLD, y=1440)
        return
    c = il - 36     # 0..74 lift + ooze
    dd = dad(ctx, 960, il, P(eye='happy' if c < 20 else 'shock', mouth='grin' if c < 20 else 'flat', rsh=88, rel=-8, lsh=80, lel=-10,
                              torso=-4, head=-4))
    hx_, hy_ = dd['front']
    ooze = eio(pop(c, 18, 40))
    top = hy_ - 20
    if c < 40:
        # kid held up under the arms, slowly stretching down like jelly
        st = ooze
        kx = hx_ + 40
        kid(ctx, kx, top + 200 * KK, 0.0, c, -1, 'shock', 'scream' if c > 10 else 'flat', lsh=160, lel=0, rsh=-160, rel=0,
            sx=1 - 0.3 * st, sy=1 + 0.9 * st + 0.04 * math.sin(c * 0.7) * st, anchor=(kx, top - 60), hat_on=True)
    else:
        kid(ctx, 1180, GND + 60, 1.0, c, -1, 'shock', 'scream')
    ctx.restore()
    if c < 40:
        label(ctx, "*LIFT!*", 540, 1460, 130, GOLD, -0.03, pop(c, 2, 5))
    elif c < 56:
        label(ctx, "*SHLOOOP!*", 540, 1460, 150, MINT, 0.04, pop(c, 38, 41))
    else:
        label2(ctx, "\"...he has", "NO bones.\"", WHITE, pop(c, 56, 60), 116, col2=MINT, y=1440)


# ------------------------------------------------------------------ shot 3: wet towel / noodle stretch
def s3(ctx, f):
    il = f - 170   # 0..130
    if il < 62:    # TRY #2: low angle over-the-shoulder carry, kid drapes like a towel
        c = il
        z = 1.22
        walk = 120 * eio(c / 62)
        ctx.save(); cam(ctx, 1000 + walk, 1150, z, 3.5, 0, f)
        park(ctx, f)
        sw = math.sin(c * 0.35)
        x = 940 + walk
        dd = dad(ctx, x, c, P(eye='glare', mouth='flat', rsh=40, rel=-120, lsh=30, lel=-110, torso=6,
                              lhip=12 * sw, lkn=-10, rhip=-12 * sw, rkn=-10))
        hx_, hy_ = dd['head']; R = dd['R']
        sh = (hx_ - R * 0.15, hy_ + R * 1.08)
        ctx.save(); ctx.translate(*sh); ctx.rotate(math.radians(-150 + 5 * sw))
        d = draw_hip(ctx, 0, 0, KK, 1, KID, P(eye='closed', mouth='wavy', torso=0, head=10 * sw, lsh=-150 + 10 * sw, lel=0,
                                              rsh=-145 - 10 * sw, rel=0, lhip=-120 - 6 * sw, lkn=0, rhip=-130 + 6 * sw, rkn=0))
        hat(ctx, d, hx('1f8bff'))
        ctx.restore()
        ctx.restore()
        label(ctx, "TRY #2:", 540, 470, 110, GOLD, -0.03, pop(c, 0, 4))
        label2(ctx, "\"...like a", "WET TOWEL.\"", WHITE, pop(c, 10, 14), 104, col2=CYAN, y=670)
        return
    c = il - 62    # 0..68 TRY #3 noodle stretch at the slide ladder
    snap = c >= 44
    z = 0.95
    ctx.save(); cam(ctx, 1040, 1200, z, -1.5, shake_at(c, [44, 54], 10, 22), f)
    park(ctx, f)
    lad = (1436, GND - 330)
    kpos = 1180
    if not snap:
        pull = eio(c / 40)
        dxp = 960 - 220 * pull
        j = math.sin(c * 0.8) * 4
        dd = dad(ctx, dxp + j, c, P(eye='glare', mouth='scream', torso=-24, head=-6, rsh=80, rel=-4, lsh=72, lel=-8,
                                     lhip=-16, lkn=12, rhip=20, rkn=-8))
        k = kid(ctx, kpos, GND + 60, 0.9, c, -1, 'glare', 'flat', lsh=170, lel=-10, arm=(dd['front'][0] + 6, dd['front'][1]))
        noodle(ctx, k['back'], lad, c, 6, KID['skin'], 22)    # clamped onto the ladder
        ctx.restore()
        label(ctx, "TRY #3:", 540, 560, 110, GOLD, -0.03, pop(c, 0, 4))
        label(ctx, "*STREEETCH...*", 540, 1460, 120, PINK, -0.02, pop(c, 10, 14))
        return
    s = c - 44     # Dad slingshots into a snow pile, the arm snaps home
    fly = eio(s / 10)
    dxp = 780 - 120 * fly
    dy = -380 * math.sin(math.pi * min(1, s / 10))
    snowpile(ctx, 660, 220, 200, 3)
    if s < 10:
        ctx.save(); ctx.translate(dxp, GND - 300 + dy); ctx.rotate(-1.2 * fly); ctx.translate(-dxp, -(GND - 300 + dy))
        dad(ctx, dxp, s, P(eye='shock', mouth='scream', rsh=160, rel=0, lsh=150, lel=0, lhip=-40, rhip=40), g=GND + dy)
        ctx.restore()
    else:
        # legs sticking out of the snow pile
        for lx, a in ((620, -0.3), (700, 0.25)):
            ctx.save(); ctx.translate(lx, GND - 120); ctx.rotate(a + 0.06 * math.sin(s * 0.9))
            rect_r(ctx, -20, -170, 40, 170, 18); fl(ctx, DAD['pants'], 4)
            ellipse(ctx, 0, -175, 34, 18); fl(ctx, DAD['shoes'], 4)
            ctx.restore()
        snowpile(ctx, 660, 220, 150, 5)
        stars_ko(ctx, 660, GND - 240, s * 0.1, 3, 70)
    rb = eio(pop(s, 0, 6))
    k = kid(ctx, kpos, GND + 60, 0.9, c, -1, 'shock', 'flat', lsh=170, lel=-10,
            arm=(lerp(660, 1240, rb), lerp(GND - 300, GND - 200, rb)) if s < 6 else None)
    noodle(ctx, k['back'], lad, c, 6, KID['skin'], 22)
    ctx.restore()
    label(ctx, "*BOIIING!*", 540, 1430, 150, ORANGE, 0.05, pop(s, 0, 3))
    if s >= 10:
        label(ctx, "*WHUMP!*", 540, 600, 120, WHITE, -0.04, pop(s, 10, 13))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 300   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('9fd8ff')), (1, hx('ffd0e0'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, 0, f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.015, (1, 1, 1), 0.25, 16)
    Rt = 200
    sly = il >= 36
    p = P(eye='smug' if sly else 'glare', mouth='grin' if sly else 'flat', head=0)
    face(ctx, DAD, p, 540, 1000, Rt, 0, 1)
    # snowy beanie on top
    hat(ctx, {'head': (540, 1000), 'R': Rt}, hx('ff8a1f'))
    if not sly:
        sweat(ctx, 540 - Rt * 1.05, 1000 - Rt * 0.6, il, 2.0)
    else:
        sparkle(ctx, 540 + Rt * 1.1, 1000 - Rt * 0.9, 34 + 6 * math.sin(il * 0.5), GOLD)
    ctx.restore()
    snow_fall(ctx, il, 16, 0.6)
    if il < 36:
        label2(ctx, "\"Okay...", "who wants...\"", WHITE, pop(il, 3, 7), 116, y=1440)
    else:
        label2(ctx, "\"...HOT", "CHOCOLATE?\"", GOLD, pop(il, 36, 40), 140, y=1440)


# ------------------------------------------------------------------ shot 5: bones restored -> Mom -> Dad melts
MX = 470


def s5(ctx, f):
    lf = f - 370
    if lf >= 260:
        return s1(ctx, f, f - 630)
    if lf < 46:   # kid snaps solid
        il = lf
        solid = eio(pop(il, 0, 5))
        z = 1.3
        ctx.save(); cam(ctx, 1150, 1250, z, 2.0, shake_at(il, [2], 6, 10), f)
        park(ctx, f)
        if il > 4:
            speed_lines(ctx, 1150, 1250, 7, 0.35, 40, 260, (1, 1, 1))
        u = 1 - solid
        k = kid(ctx, 1150, GND + 40, u, il, -1, 'happy' if il > 4 else 'shock', 'grin' if il > 4 else 'scream',
                rsh=-170 if il > 4 else -60, rel=-10, torso=0)
        if il > 4:
            for j in range(4):
                a = j * 1.6 + il * 0.1
                sparkle(ctx, 1150 + 210 * math.cos(a), GND - 260 + 180 * math.sin(a), 26 + 8 * math.sin(il * 0.6 + j), GOLD)
        ctx.restore()
        label(ctx, "*SHING!*", 540, 560, 130, GOLD, -0.04, pop(il, 1, 4))
        if il > 12:
            label2(ctx, "BONES:", "RESTORED.", WHITE, pop(il, 12, 16), 130, col2=MINT, y=1440)
        return
    if lf < 104:  # Mom at the gate with mugs + a shovel
        il = lf - 46
        z = 1.06
        ctx.save(); cam(ctx, 720, 1250, z, -1.0, 0, f)
        park(ctx, f)
        sn = ((7, 1.0), (-260, 0.3))
        # shovel leaning on the gate post
        ctx.save(); ctx.translate(250, GND); ctx.rotate(-0.18)
        rect_r(ctx, -10, -560, 20, 470, 8); fl(ctx, hx('c98a4a'), 4)
        rect_r(ctx, -40, -580, 80, 30, 12); fl(ctx, hx('2a2840'), 4)
        poly(ctx, [(-70, -100), (70, -100), (80, 30), (-80, 30)]); fl(ctx, ORANGE, 5)
        ctx.restore()
        m = stand(ctx, MOM, MX, KM, P(eye='happy' if il < 28 else 'glare', mouth='smile' if il < 28 else 'flat',
                                         rsh=60 if il < 28 else 95, rel=-70 if il < 28 else -5, lsh=50, lel=-80, head=-4), 1)
        if il < 28:
            mug(ctx, m['front'][0] + 10, m['front'][1] - 10, 0.85, PINK, il)
        mug(ctx, m['back'][0] - 10, m['back'][1] - 14, 0.8, GOLD, il + 9)
        kx = lerp(1150, 720, eio(il / 14))
        k = kid(ctx, kx, GND + 40, 0.0, il, -1, 'happy', 'grin', rsh=100 if il >= 16 else -30, rel=-60 if il >= 16 else -20, lsh=-20)
        if il >= 28:
            mug(ctx, k['front'][0] - 6, k['front'][1] - 14, 0.75, PINK, il)
        dad(ctx, 960, il, P(eye='happy', mouth='grin', rsh=-30, rel=-20, lsh=20, lel=-30, head=4), -1)
        ctx.restore()
        if il < 28:
            label(ctx, "*SLURP!*", 540, 1460, 130, PINK, -0.03, pop(il, 16, 19))
        else:
            label2(ctx, "\"And YOU... go", "shovel the CAR.\"", WHITE, pop(il, 28, 32), 104, col2=ORANGE, y=1440)
        return
    if lf < 190:  # Dad melts into a puddle
        il = lf - 104
        z = 1.0 + 0.06 * eio(il / 86)
        ctx.save(); cam(ctx, 830, 1250, z, 1.5, shake_at(il, [16], 6, 10), f)
        park(ctx, f)
        m = stand(ctx, MOM, MX, KM, P(eye='glare', mouth='flat', rsh=95, rel=-5, lsh=50, lel=-80, head=-4), 1)
        mug(ctx, m['back'][0] - 10, m['back'][1] - 14, 0.8, GOLD, il + 9)
        u = eio(pop(il, 4, 20))
        wob = math.sin(il * 0.45) * 0.05 * u
        sx_, sy_ = 1 + 0.35 * u + wob, 1 - 0.55 * u - wob
        x = 930
        if u > 0.05:
            ellipse(ctx, x, GND + 4, 150 * sx_, 26); setc(ctx, SNOWSH); ctx.fill()
        ctx.save(); ctx.translate(x, GND + 30); ctx.scale(sx_, sy_); ctx.translate(-x, -(GND + 30))
        q = P(eye='shock', mouth='scream' if il > 8 else 'flat', torso=-38 * u, head=-22 * u, lsh=lerp(12, 70, u), lel=10 * u, rsh=lerp(-12, -60, u),
              rel=10 * u, lhip=lerp(6, 80, u), lkn=-8 * u, rhip=lerp(-6, 75, u), rkn=-6 * u)
        hip_y = lerp(GND + 30 - (186 - 68 * 1.35) * KD, GND + 30 - 40 * KD, u)
        d = draw_hip(ctx, x, hip_y, KD, -1, DAD, q)
        hat(ctx, d, hx('ff8a1f'))
        ctx.restore()
        k = kid(ctx, 690, GND + 40, 0.0, il, -1, 'shock', 'flat', rsh=100, rel=-60, lsh=-20)
        mug(ctx, k['front'][0] - 6, k['front'][1] - 14, 0.75, PINK, il)
        ctx.restore()
        if il < 34:
            label(ctx, "*SHLOOOP!*", 540, 1460, 150, MINT, 0.04, pop(il, 8, 11))
        if il >= 16:
            card(ctx, 'p2', il, 16)
        if il >= 34:
            label(ctx, "\"...I'm too WEAK.\"", 540, 1460, 112, WHITE, -0.03, pop(il, 34, 38))
        return
    il = lf - 190   # 0..70 kid sipping, deadpan
    z = 1.06
    ctx.save(); cam(ctx, 845, 1260, z, 0, 0, f)
    park(ctx, f)
    m = stand(ctx, MOM, MX, KM, P(eye='glare', mouth='flat', rsh=95, rel=-5, lsh=50, lel=-80, head=-4), 1)
    mug(ctx, m['back'][0] - 10, m['back'][1] - 14, 0.8, GOLD, il + 9)
    x = 930
    sx_, sy_ = 1.35 + 0.04 * math.sin(il * 0.45), 0.45
    ellipse(ctx, x, GND + 4, 150 * sx_, 26); setc(ctx, SNOWSH); ctx.fill()
    ctx.save(); ctx.translate(x, GND + 30); ctx.scale(sx_, sy_); ctx.translate(-x, -(GND + 30))
    d = draw_hip(ctx, x, GND + 30 - 40 * KD, KD, -1, DAD, P(eye='closed', mouth='wavy', torso=-38, head=-22, lsh=70, lel=10, rsh=-60, rel=10,
                                                         lhip=80, lkn=-8, rhip=75, rkn=-6))
    hat(ctx, d, hx('ff8a1f'))
    ctx.restore()
    sip = il < 26
    k = kid(ctx, 690, GND + 40, 0.0, il, 1 if il >= 26 else -1, 'closed' if sip else 'glare', 'smile' if sip else 'flat',
            rsh=150 if sip else 100, rel=-150 if sip else -60, lsh=-20)
    mug(ctx, k['front'][0] - 6 * (1 if il >= 26 else -1), k['front'][1] - 14, 0.75, PINK, il, -0.4 if sip else 0)
    ctx.restore()
    card(ctx, 'p2', 100, 0)
    if sip:
        label(ctx, "*sip...*", 540, 1460, 120, PINK, -0.03, pop(il, 3, 7))
    else:
        label2(ctx, "\"It runs in", "the family.\"", WHITE, pop(il, 26, 30), 116, col2=GOLD, y=1440)


SHOTS = [(0, s1), (60, s2), (170, s3), (300, s4), (370, s5)]
CUTS = (60, 170, 232, 300, 370, 416, 474, 560, 630)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.22 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


CUTSET = set(CUTS) | {s_ for s_, _ in SHOTS}


def render(f):
    a = render1(f)
    if (f + 1) in CUTSET or f == N - 1:
        return a
    b = render1(f + 0.5)
    import numpy as np
    A = np.ndarray((H, a.get_stride() // 4, 4), np.uint8, a.get_data())
    B = np.ndarray((H, b.get_stride() // 4, 4), np.uint8, b.get_data())
    A[...] = ((A.astype(np.uint16) * 3 + B.astype(np.uint16)) // 4).astype(np.uint8)
    a.mark_dirty()
    return a


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/boneless_kid_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
