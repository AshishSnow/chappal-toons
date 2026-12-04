"""'DAD vs THE FIREPLACE'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (winner of the 10:00 UTC / 15:30 IST slot: neighbor's lights 2291, frozen turkey 1726, frozen car 1621):
Dad's confident 'EASY.' -> 3 escalating fails -> someone else does it in ONE move + twist.
Hook:   living-room medium shot: sooty Dad on his knees blowing into a cold fireplace, smoke puffing back into his
        face; the kid behind him with a marshmallow stick, deadpan. "COME... ON...!!" + caption 'DAD vs THE FIREPLACE:'
Beat 0: wide: kid "Can we roast MARSHMALLOWS?" -> clean Dad holds up a matchbox "A fire? EASY."
Beat 1: low-angle Dutch: #1 THE MATCH *FSST!* -> *pff.* out. NOPE!
Beat 2: medium: #2 THE NEWSPAPER - giant paper pile *WHOOSH!* -> smoke billows into the room -> smoke alarm
        *BEEP! BEEP!* (Mom bubble coughing). NOPE!
Insert: macro: #3 HIS OWN LUNGS - one tiny ember *PFFFFF...* -> *POOF!* ash cloud -> "...nothing."
Close-up (the one face shot): soot-black Dad "IT'S... BROKEN!!" (shout)
Twist:  wide: the kid strolls to the wall, flips a switch *click.* -> *FWOOMP!* perfect fire, Dad blown onto his back.
        PLOT TWIST: IT HAD A SWITCH. Dad "...a SWITCH?!" -> kid toasting a marshmallow "Marshmallow, Dad?"
        -> kid flips it OFF *click.* "Your turn." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes132 as S132
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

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
SMOKE = hx('8a8698')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff8a1f'), pants=hx('3d7bff'), shoes=hx('ffffff'), sleeve=1.0)
DADC = dict(doodle.DAD, shirt=hx('e8364f'), pants=hx('34477e'), shoes=hx('7a4a2c'), sleeve=1.0)
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'))
N = 660
GND, FLOORY = 1600, 1470
FX = 1300                  # fireplace centre
SWX, SWY = 1660, 1180      # wall switch
ALX, ALY = 900, 560        # smoke alarm
KD, KK = 1.1, 0.92

CAPS = {'p1': [[("DAD vs ", OUT), ("THE FIREPLACE:", ORANGE)]],
        'p2': [[("PLOT TWIST:", RED)], [("IT HAD A ", OUT), ("SWITCH.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


def mixc(a, b, t):
    return tuple(lerp(a[i], b[i], t) for i in range(3))


def sooty(s):
    return dict(DADC, shirt=mixc(DADC['shirt'], hx('6a3040'), s * 0.5), pants=mixc(DADC['pants'], hx('3a3440'), s * 0.4))


def smudge(ctx, hx_, hy, R, s, f_=1):
    """soot smudges on the face (no skin recolour - just smudges)"""
    if s <= 0:
        return
    for (dx, dy, rx, ry, a) in ((-0.35, 0.35, 0.22, 0.14, 0.75), (0.45, 0.3, 0.2, 0.13, 0.7), (0.05, -0.45, 0.3, 0.12, 0.6),
                                (0.12, 0.62, 0.14, 0.09, 0.6), (-0.55, -0.15, 0.1, 0.16, 0.5)):
        ellipse(ctx, hx_ + f_ * dx * R, hy + dy * R, rx * R, ry * R); setc(ctx, hx('4a4452') + (a * s,)); ctx.fill()


# ------------------------------------------------------------------ props / set
def flames(ctx, x, y, lf, fire, sc=1.0):
    if fire <= 0.02:
        return
    g = cairo.RadialGradient(x, y - 40, 10, x, y - 40, 260 * sc)
    g.add_color_stop_rgba(0, 1, 0.8, 0.3, 0.6 * fire); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
    ctx.set_source(g); ctx.arc(x, y - 40, 260 * sc, 0, 7); ctx.fill()
    for k, (dx, h_, c) in enumerate(((-50, 110, ORANGE), (10, 150, ORANGE), (60, 100, ORANGE), (0, 90, GOLD), (-30, 60, YEL), (40, 55, YEL))):
        fl_h = h_ * fire * sc * (0.85 + 0.15 * math.sin(lf * 0.4 + k * 1.7))
        sw = 12 * math.sin(lf * 0.3 + k)
        dx *= sc; w_ = h_ * sc * min(1, fire * 1.5)
        ctx.new_path(); ctx.move_to(x + dx - w_ * 0.32, y - 40)
        ctx.curve_to(x + dx - w_ * 0.35, y - 40 - fl_h * 0.5, x + dx + sw, y - 40 - fl_h * 0.7, x + dx + sw, y - 40 - fl_h)
        ctx.curve_to(x + dx + sw + 10, y - 40 - fl_h * 0.6, x + dx + w_ * 0.35, y - 40 - fl_h * 0.4, x + dx + w_ * 0.32, y - 40)
        ctx.close_path(); fl(ctx, c, 3 if k < 3 else 0.1)


def logs(ctx, x, y, s=1.0, ember=0.0, lf=0):
    for dx, a in ((-50, 0.15), (40, -0.15), (-5, 0.0)):
        ctx.save(); ctx.translate(x + dx * s, y - 26 * s - (22 * s if dx == -5 else 0)); ctx.rotate(a); ctx.scale(s, s)
        rect_r(ctx, -70, -18, 140, 36, 16); fl(ctx, hx('8a5a3a'), 4)
        ellipse(ctx, 66, 0, 12, 16); fl(ctx, hx('d9a46a'), 3)
        ctx.restore()
    if ember > 0:
        gl = ember * (0.75 + 0.25 * math.sin(lf * 0.9))
        g = cairo.RadialGradient(x, y - 30 * s, 2, x, y - 30 * s, 60 * s * (0.5 + gl))
        g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.9 * gl); g.add_color_stop_rgba(1, 1, 0.3, 0.1, 0)
        ctx.set_source(g); ctx.arc(x, y - 30 * s, 60 * s * (0.5 + gl), 0, 7); ctx.fill()
        ellipse(ctx, x, y - 30 * s, 9 * s * (0.6 + gl), 7 * s * (0.6 + gl)); setc(ctx, (1, 0.55 + 0.3 * gl, 0.2)); ctx.fill()


def smoke_cloud(ctx, x, y, r, a=1.0, seed=1, col=SMOKE):
    if r < 2 or a <= 0.01:
        return
    rnd = random.Random(seed)
    for j in range(7):
        ang = j * 0.9 + rnd.uniform(0, 0.5)
        ellipse(ctx, x + r * 0.55 * math.cos(ang), y + r * 0.4 * math.sin(ang), r * rnd.uniform(0.45, 0.65), r * rnd.uniform(0.4, 0.55))
        setc(ctx, col + (0.85 * a,)); ctx.fill()
    ellipse(ctx, x, y, r * 0.6, r * 0.5); setc(ctx, col + (0.9 * a,)); ctx.fill()


def fireplace(ctx, x, lf, fire=0.0, ember=0.0, paper=0.0, smoke=0.0):
    y = FLOORY
    rect_r(ctx, x - 300, y - 560, 600, 560, 6); fl(ctx, hx('f2c9a8'), 6)
    rect_r(ctx, x - 230, y - 330, 460, 330, 10); fl(ctx, hx('d0644a'), 6)
    for r_ in range(6):
        for c_ in range(5):
            bx = x - 220 + c_ * 92 + (46 if r_ % 2 else 0)
            if bx > x + 180:
                continue
            ctx.rectangle(bx, y - 320 + r_ * 54, 84, 46)
    setc(ctx, hx('e07a5c')); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 140, y); ctx.line_to(x - 140, y - 160); ctx.curve_to(x - 140, y - 250, x + 140, y - 250, x + 140, y - 160)
    ctx.line_to(x + 140, y); ctx.close_path(); fl(ctx, hx('3a2430'), 6)
    logs(ctx, x, y, 1.0, ember, lf)
    if paper > 0:   # crumpled newspaper heap
        rnd = random.Random(5)
        for j in range(int(9 * paper)):
            ellipse(ctx, x - 90 + rnd.uniform(0, 180), y - 40 - rnd.uniform(0, 140) * paper, 44, 36)
            fl(ctx, hx('f4f1e6'), 3)
    flames(ctx, x, y, lf, fire)
    # mantel + garland + stockings + candles + clock
    rect_r(ctx, x - 290, y - 360, 580, 44, 8); fl(ctx, hx('a8642e'), 6)
    ctx.new_path(); ctx.move_to(x - 280, y - 330)
    for j in range(4):
        ctx.curve_to(x - 280 + j * 140 + 40, y - 270, x - 280 + j * 140 + 100, y - 270, x - 280 + (j + 1) * 140, y - 330)
    setc(ctx, INK); ctx.set_line_width(30); ctx.stroke_preserve(); setc(ctx, hx('2fae5f')); ctx.set_line_width(22); ctx.stroke()
    for j, (c, cuff) in enumerate(((RED, WHITE), (BLUE, WHITE), (GREEN, WHITE))):
        sx = x - 170 + j * 170
        sw_ = 0.05 * math.sin(lf * 0.08 + j)
        ctx.save(); ctx.translate(sx, y - 300); ctx.rotate(sw_)
        ctx.new_path(); ctx.move_to(-30, 0); ctx.line_to(30, 0); ctx.line_to(30, 110); ctx.curve_to(30, 150, 10, 160, -20, 160)
        ctx.curve_to(-60, 160, -80, 140, -60, 120); ctx.line_to(-30, 100); ctx.close_path(); fl(ctx, c, 5)
        rect_r(ctx, -38, -16, 76, 36, 12); fl(ctx, cuff, 4)
        ctx.restore()
    ellipse(ctx, x - 190, y - 420, 52, 52); fl(ctx, hx('fffaf0'), 5)
    ctx.move_to(x - 190, y - 420); ctx.line_to(x - 190, y - 452); ctx.move_to(x - 190, y - 420); ctx.line_to(x - 168, y - 412); ink(ctx, 5); ctx.stroke()
    for j, h_ in enumerate((90, 120)):
        rect_r(ctx, x + 120 + j * 50, y - 360 - h_, 30, h_, 6); fl(ctx, WHITE, 4)
        ellipse(ctx, x + 135 + j * 50, y - 375 - h_ - 3 * math.sin(lf * 0.5 + j), 9, 16); fl(ctx, GOLD, 2)
    rect_r(ctx, x - 90, y - 540, 180, 120, 8); fl(ctx, GOLD, 6)
    rect_r(ctx, x - 72, y - 522, 144, 84, 4); fl(ctx, hx('bfe0ff'), 4)
    sparkle(ctx, x, y - 480, 24, WHITE)
    if smoke > 0:
        for j in range(6):
            ph = (lf * 0.02 + j / 6) % 1
            smoke_cloud(ctx, x - 60 - 520 * ph * smoke, y - 200 - 380 * ph * smoke - 40 * j % 80, (70 + 160 * ph) * smoke, smoke * (1 - 0.6 * ph), j)


def switch(ctx, on=False, glow=0.0):
    rect_r(ctx, SWX - 34, SWY - 52, 68, 104, 12); fl(ctx, hx('fffaf0'), 4)
    rect_r(ctx, SWX - 12, SWY - 28 if on else SWY - 4, 24, 32, 6); fl(ctx, ORANGE if on else hx('d9d4c8'), 3)
    if glow > 0:
        for j in range(3):
            sparkle(ctx, SWX - 60 + 60 * j, SWY - 90 - 16 * (j % 2), 14 * glow, GOLD)


def alarm(ctx, beep=0.0, lf=0):
    ellipse(ctx, ALX, ALY, 60, 22); fl(ctx, WHITE, 4)
    ellipse(ctx, ALX, ALY + 4, 12, 8); setc(ctx, RED if (beep > 0 and (lf // 4) % 2) else hx('6a6070')); ctx.fill()
    if beep > 0 and (lf // 4) % 2:
        for j in range(2):
            ctx.new_path(); ctx.arc(ALX, ALY, 90 + 40 * j, 0.3, 2.8); setc(ctx, RED + (0.8,)); ctx.set_line_width(8); ctx.stroke()


def room(ctx, lf, fire=0.0, ember=0.0, paper=0.0, smoke=0.0, sw_on=False, beep=0.0, haze=0.0):
    ctx.set_source(vgrad(ctx, 0, 300, 0, FLOORY, [(0, hx('e6f0ff')), (1, hx('d6e4ff'))]))
    ctx.rectangle(-2000, -2000, 6000, FLOORY + 2000); ctx.fill()
    rnd = random.Random(142)
    for k in range(80):
        sparkle(ctx, rnd.uniform(-600, 2600), rnd.uniform(-300, FLOORY - 80), 9, hx('ffffff'))
    for j in range(-20, 50):
        ctx.move_to(j * 160, -2000); ctx.line_to(j * 160, FLOORY)
    setc(ctx, hx('c8d8f8')); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source(vgrad(ctx, 0, FLOORY, 0, FLOORY + 900, [(0, hx('c98450')), (1, hx('b0703e'))]))
    ctx.rectangle(-2000, FLOORY, 6000, 2000); ctx.fill()
    for j in range(40):
        ctx.move_to(-1500 + j * 130, FLOORY); ctx.line_to(-1900 + j * 150, FLOORY + 1000)
    setc(ctx, hx('a8642e')); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-2000, FLOORY - 30, 6000, 36); fl(ctx, hx('fffaf0'), 5)
    S132.window(ctx, 560, 900, lf)
    life.light_shaft(ctx, [(440, FLOORY + 10), (760, FLOORY + 10), (980, FLOORY + 330), (560, FLOORY + 330)], 0.18)
    S132.little_tree(ctx, 160, lf)
    fireplace(ctx, FX, lf, fire, ember, paper, smoke)
    switch(ctx, sw_on)
    alarm(ctx, beep, lf)
    S132.armchair(ctx, 2140)
    # rug + marshmallow bag + cat bed
    ellipse(ctx, 1150, GND + 40, 620, 90); fl(ctx, hx('ffb347'), 6)
    ellipse(ctx, 1150, GND + 40, 500, 62); setc(ctx, hx('ffd98a')); ctx.fill()
    ellipse(ctx, 1150, GND + 40, 360, 40); setc(ctx, hx('ffb347')); ctx.fill()
    rect_r(ctx, 1850, GND - 40, 110, 120, 20); fl(ctx, hx('dff4ff'), 4)
    for j in range(3):
        rect_r(ctx, 1866 + 28 * j, GND - 10 + 12 * (j % 2), 26, 22, 8); fl(ctx, WHITE, 2)
    ellipse(ctx, 640, GND + 70, 120, 32); fl(ctx, hx('c7a2ff'), 5)
    # sleeping cat with a swishing tail
    ellipse(ctx, 640, GND + 40, 76, 40); fl(ctx, hx('9a9aa8'), 4)
    ellipse(ctx, 580, GND + 26, 36, 32); fl(ctx, hx('9a9aa8'), 4)
    for s_ in (-1, 1):
        poly(ctx, [(580 + s_ * 26 - 10, GND + 4), (580 + s_ * 26 + 10, GND + 4), (580 + s_ * 30, GND - 22)]); fl(ctx, hx('9a9aa8'), 3)
    ctx.move_to(568, GND + 28); ctx.line_to(578, GND + 26); ctx.move_to(586, GND + 26); ctx.line_to(596, GND + 28); ink(ctx, 3); ctx.stroke()
    tw = 30 * math.sin(lf * 0.12)
    ctx.move_to(710, GND + 50); ctx.curve_to(760, GND + 40, 770, GND - 10 + tw, 740, GND - 30 + tw); ink(ctx, 22); ctx.stroke()
    ctx.move_to(710, GND + 50); ctx.curve_to(760, GND + 40, 770, GND - 10 + tw, 740, GND - 30 + tw); setc(ctx, hx('9a9aa8')); ctx.set_line_width(14); ctx.stroke()
    if haze > 0:
        ctx.rectangle(-2000, -2000, 6000, 6000); setc(ctx, SMOKE + (0.35 * haze,)); ctx.fill()


def fg_props(c):
    # out-of-focus foreground: floor lamp left + footstool right
    rect_r(c, 140, 1500, 40, 1200, 16); c.set_source_rgba(0.55, 0.38, 0.25, 1); c.fill()
    poly(c, [(20, 1520), (300, 1520), (240, 1340), (80, 1340)]); c.set_source_rgba(1.0, 0.8, 0.4, 1); c.fill()
    rect_r(c, 1560, 2010, 420, 260, 50); c.set_source_rgba(0.24, 0.75, 0.55, 1); c.fill()


def blurred_room(ctx, cx, cy, z, lf, **kw):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf, **kw)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def matchbox(ctx, x, y, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    rect_r(ctx, -46, -30, 92, 60, 8); fl(ctx, RED, 4)
    rect_r(ctx, -34, -14, 68, 28, 4); fl(ctx, GOLD, 3)
    ctx.restore()


def match(ctx, x, y, a=-0.6, flame=0.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.move_to(0, 0); ctx.line_to(0, -90); ink(ctx, 14); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -90); setc(ctx, hx('f0d2a0')); ctx.set_line_width(8); ctx.stroke()
    ellipse(ctx, 0, -96, 10, 13); fl(ctx, RED if flame >= 0 else hx('3a2430'), 3)
    if flame > 0:
        fh = 50 * flame * (0.85 + 0.15 * math.sin(lf * 0.9))
        ctx.new_path(); ctx.move_to(-14 * flame, -96); ctx.curve_to(-16 * flame, -96 - fh * 0.6, 0, -96 - fh * 0.8, 0, -96 - fh)
        ctx.curve_to(4, -96 - fh * 0.6, 16 * flame, -96 - fh * 0.4, 14 * flame, -96); ctx.close_path(); fl(ctx, ORANGE, 3)
        ellipse(ctx, 0, -104, 5 * flame, 9 * flame); setc(ctx, YEL); ctx.fill()
    ctx.restore()


def stick(ctx, x0, y0, x1, y1, mallow=True, toast=0.0):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ink(ctx, 12); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); setc(ctx, hx('b8794a')); ctx.set_line_width(6); ctx.stroke()
    if mallow:
        ellipse(ctx, x1, y1, 24, 20); fl(ctx, mixc(WHITE, hx('d9a46a'), toast), 3)


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad(ctx, lf, eye='happy', mouth='grin', p=None, x=900, f_=1, soot=0.0, g=GND):
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    d = stand(ctx, sooty(soot), x, KD, P(**q), f_, g)
    smudge(ctx, d['head'][0], d['head'][1], d['R'], soot, f_)
    return d


def kneel(ctx, lf, eye='glare', mouth='o', p=None, x=1000, soot=0.0, lean=1.0):
    """Dad on his knees at the fireplace, leaning in (faces right)"""
    q = dict(torso=lerp(4, 34, lean), head=lerp(0, 10, lean), lhip=80, lkn=-95, rhip=70, rkn=-85, lsh=60, lel=-30, rsh=80, rel=-40)
    q.update(p or {})
    return dad(ctx, lf, eye, mouth, q, x=x, f_=1, soot=soot, g=GND + 70)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=1650, f_=-1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def blow(ctx, d, lf, s=1.0):
    """air puff lines from the mouth, pointing right"""
    hx_, hy = d['head'][0] + d['R'] * 1.0, d['head'][1] + d['R'] * 0.35
    for j in range(3):
        ph = (lf * 0.15 + j / 3) % 1
        ctx.move_to(hx_ + 30 + 120 * ph * s, hy - 26 + 26 * j); ctx.line_to(hx_ + 80 + 160 * ph * s, hy - 26 + 26 * j + 6)
    setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def soot_marks(ctx, d, lf):
    for j in range(3):
        ph = (lf * 0.04 + j / 3) % 1
        ellipse(ctx, d['head'][0] - 30 + 40 * j, d['head'][1] - d['R'] * 1.2 - 80 * ph, 16 + 20 * ph, 14 + 16 * ph)
        setc(ctx, SMOKE + (0.8 * (1 - ph),)); ctx.fill()


def nope(ctx, t, y=1440):
    label(ctx, "NOPE!", 540, y, 150, RED, -0.06, t)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1300, 1250, 1.0)


def hook_scene(ctx, lf):
    room(ctx, lf, ember=0.3, smoke=0.0)
    k = kid(ctx, lf, 'flat', 'flat', x=1640, p=dict(rsh=70, rel=-60))
    stick(ctx, k['front'][0] - 20, k['front'][1] + 10, k['front'][0] - 190, k['front'][1] - 140)
    puff = (lf % 22) / 22
    d = kneel(ctx, lf, 'glare' if puff < 0.6 else 'shock', 'o', x=1020, soot=0.75, lean=1.0)
    if puff < 0.6:
        blow(ctx, d, lf)
    else:   # smoke puffs back into his face
        smoke_cloud(ctx, d['head'][0] + 60, d['head'][1], 90 * (puff - 0.5) * 3, 1.0, int(lf // 22))
    soot_marks(ctx, d, lf)
    sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, lf, 0.7)
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 66))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"COME...", "ON...!!\"", WHITE, t, 130, col2=ORANGE, y=1400)
    return cam_


# ------------------------------------------------------------------ shot 2: wide - "A fire? EASY."
EASY2 = 40


def s2(ctx, f):
    c = f - 66   # 0..83
    cam_ = (1200, 1200, 0.84 + 0.05 * eio(c / 84))
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    room(ctx, c)
    k = kid(ctx, c, 'happy' if c < EASY2 else 'normal', 'grin' if c < EASY2 else 'smile', x=1720,
            p=dict(rsh=70, rel=-60, torso=4 * math.sin(c * 0.5) if c < EASY2 else 0))
    stick(ctx, k['front'][0] - 20, k['front'][1] + 10, k['front'][0] - 190, k['front'][1] - 140)
    up = spring(c, EASY2, 6) if c >= EASY2 else 0
    d = dad(ctx, c, 'smug' if c >= EASY2 else 'normal', 'grin' if c >= EASY2 else 'smile', x=880, f_=1,
            p=dict(rsh=lerp(14, 150, up), rel=lerp(-10, -20, up), lsh=30, lel=-90))
    if c >= EASY2:
        matchbox(ctx, d['front'][0] + 60 * up, d['front'][1] - 200 * up, 0.2)
        for j in range(3):
            sparkle(ctx, d['head'][0] - 120 + 120 * j, d['head'][1] - d['R'] * 1.6 - 16 * (j % 2), 16, GOLD)
    ctx.restore()
    if c < EASY2:
        label2(ctx, "\"Can we roast", "MARSHMALLOWS?\"", WHITE, pop(c, 4, 7), 110, col2=PINK, y=1400)
    else:
        label2(ctx, "\"A fire?", "EASY.\"", WHITE, pop(c, EASY2, EASY2 + 3), 140, col2=GOLD, y=1400)
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #1 THE MATCH
STRIKE3, OUT3 = 16, 44


def s3(ctx, f):
    c = f - 150   # 0..79
    cam_ = (1180, 1300, 1.25 + 0.05 * c / 80)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [STRIKE3], 4, 5), f, sy=H / 2 + 80)
    room(ctx, c)
    flame = clamp((c - STRIKE3) / 4) if c < OUT3 else -1 + 0 * c
    d = kneel(ctx, c, 'smug' if c < OUT3 else 'flat', 'grin' if c < OUT3 else 'flat', x=1020, lean=0.6,
              p=dict(rsh=lerp(60, 95, spring(c, STRIKE3 - 4, 5)), rel=-20))
    mx, my = d['front'][0] + 120, d['front'][1] - 30
    match(ctx, mx, my, -0.5, flame if c >= STRIKE3 else 0, c)
    if c >= OUT3:   # smoke curl
        u = clamp((c - OUT3) / 20)
        ctx.new_path(); ctx.move_to(mx + 50, my - 100)
        ctx.curve_to(mx + 80, my - 150 - 60 * u, mx + 20, my - 190 - 80 * u, mx + 60, my - 240 - 100 * u)
        setc(ctx, SMOKE + (1 - 0.5 * u,)); ctx.set_line_width(12); ctx.stroke()
        sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, c, 0.6)
    ctx.restore()
    label(ctx, "#1: THE MATCH", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < STRIKE3:
        label(ctx, "*scritch...*", 540, 1440, 120, WHITE, -0.03, pop(c, 4, 7))
    elif c < OUT3:
        label(ctx, "*FSST!*", 540, 1440, 160, ORANGE, 0.03, pop(c, STRIKE3, STRIKE3 + 3))
    elif c < OUT3 + 14:
        label(ctx, "*pff.*", 540, 1440, 150, CYAN, -0.03, pop(c, OUT3, OUT3 + 3))
    else:
        nope(ctx, pop(c, OUT3 + 14, OUT3 + 17))
    return cam_


# ------------------------------------------------------------------ shot 4: medium - #2 THE NEWSPAPER
LIGHT4, SMOKE4, BEEP4, NOPE4 = 22, 32, 50, 76


def s4(ctx, f):
    c = f - 230   # 0..99
    cam_ = (1150, 1120, 0.92 + 0.04 * eio(c / 100))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [LIGHT4, BEEP4], 6, 7), f)
    paper = clamp(c / 16) if c < LIGHT4 + 8 else 1 - clamp((c - LIGHT4 - 8) / 10)
    fire = (0.7 * math.sin(math.pi * clamp((c - LIGHT4) / 14))) if c >= LIGHT4 else 0
    sm = clamp((c - SMOKE4) / 16)
    room(ctx, c, fire=fire, paper=paper, smoke=sm, beep=1.0 if c >= BEEP4 else 0, haze=sm * 0.8)
    if c < LIGHT4:
        d = kneel(ctx, c, 'smug', 'grin', x=1020, soot=0.15, lean=0.8, p=dict(rsh=lerp(40, 100, (c % 8) / 8), rel=-30))
    elif c < SMOKE4:
        d = kneel(ctx, c, 'happy', 'grin', x=1020, soot=0.15, lean=0.4, p=dict(rsh=150, rel=-10, lsh=140, lel=-10))
    else:
        cough = (c // 5) % 2
        d = dad(ctx, c, 'closed', 'open' if cough else 'frown', x=900, f_=1, soot=0.45,
                p=dict(torso=18 * cough, rsh=130, rel=-120, lsh=110, lel=-110, head=10 * cough))
        smoke_cloud(ctx, d['head'][0] + 30, d['head'][1] - 40, 120 * sm, 0.9, int(c // 6))
    ctx.restore()
    if c >= BEEP4:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='open' if (c // 5) % 2 else 'frown', head=4), c, BEEP4 + 4, x=220, y=760, r=120, ring=PINK)
    label(ctx, "#2: THE NEWSPAPER", 540, 340, 92, WHITE, -0.03, pop(c, 0, 4))
    if c < LIGHT4:
        label(ctx, "*scrunch scrunch*", 540, 1440, 112, WHITE, 0.03, pop(c, 3, 6))
    elif c < BEEP4:
        label(ctx, "*WHOOOSH!*", 540, 1440, 150, ORANGE, -0.03, pop(c, LIGHT4, LIGHT4 + 3))
    elif c < NOPE4:
        label(ctx, "*BEEP! BEEP!*", 540, 1440, 140, RED, 0.03, pop(c, BEEP4, BEEP4 + 3))
    else:
        nope(ctx, pop(c, NOPE4, NOPE4 + 3))
    return cam_


# ------------------------------------------------------------------ shot 5: macro insert - #3 HIS OWN LUNGS
POOF5, NOTH5 = 34, 50


def s5(ctx, f):
    c = f - 330   # 0..69
    blurred_room(ctx, FX, 1400, 2.2, c)
    ctx.save(); cam(ctx, 540, 1000, 1.0 + 0.06 * c / 70, 2, shake_at(c, [POOF5], 8, 9), f)
    # the dark fire hole filling the frame
    ctx.new_path(); ctx.move_to(40, 1500); ctx.line_to(40, 760); ctx.curve_to(40, 380, 1040, 380, 1040, 760); ctx.line_to(1040, 1500); ctx.close_path()
    fl(ctx, hx('3a2430'), 8)
    for r_ in range(3):
        ctx.rectangle(40, 1500 - r_ * 6, 1000, 3)
    ember = (0.4 + 0.6 * clamp(c / 30)) if c < POOF5 else 0.0
    logs(ctx, 540, 1420, 3.6, ember, c)
    if c < POOF5:   # air stream from the left
        for j in range(5):
            ph = (c * 0.12 + j / 5) % 1
            yy = 1000 + 50 * j
            ctx.move_to(-40 + 500 * ph, yy); ctx.line_to(140 + 500 * ph, yy + 10)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    else:
        u = clamp((c - POOF5) / 8)
        a = 1 - clamp((c - POOF5 - 16) / 18)
        smoke_cloud(ctx, 520, 1180, 200 + 360 * u, a, 7, hx('a09aa8'))
        rnd = random.Random(3)
        for j in range(14):   # flying ash flecks
            ang = rnd.uniform(0, 6.28); dd = 200 + 600 * u * rnd.uniform(0.6, 1)
            ellipse(ctx, 520 + dd * math.cos(ang), 1180 + dd * math.sin(ang), 10, 8); setc(ctx, hx('4a4452') + (a,)); ctx.fill()
    ctx.restore()
    label(ctx, "#3: HIS OWN LUNGS", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < POOF5:
        label(ctx, "*PFFFFFFF...*", 540, 1440, 130, CYAN, -0.03, pop(c, 3, 6))
    elif c < NOTH5:
        label(ctx, "*POOF!*", 540, 1440, 170, hx('c8c2d0'), 0.03, pop(c, POOF5, POOF5 + 3))
    else:
        label(ctx, "\"...nothing.\"", 540, 1440, 140, WHITE, -0.03, pop(c, NOTH5, NOTH5 + 3))
    return (540, 1000, 1.0)


# ------------------------------------------------------------------ shot 6: close-up - IT'S BROKEN!!
YELL6 = 16


def s6(ctx, f):
    c = f - 400   # 0..54
    blurred_room(ctx, 1150, 1150, 1.7, c, ember=0.2)
    sh = spring(c, YELL6, 6)
    ctx.save(); cam(ctx, 540, 900, 1.06 + 0.06 * c / 55, 0, shake_at(c, [YELL6], 8, 10), f)
    p = P(eye=blink('shock', c, 5) if c < YELL6 else 'glare', mouth='flat' if c < YELL6 else 'shout', head=-6 * sh)
    face(ctx, sooty(0.9), p, 540, 900 - 20 * sh, 200 + 10 * sh, 0, 1)
    smudge(ctx, 540, 900 - 20 * sh, 200 + 10 * sh, 0.9)
    for j in range(4):   # ash puffs drifting off his hair
        ph = (c * 0.03 + j / 4) % 1
        ellipse(ctx, 400 + 90 * j, 640 - 160 * ph, 20 + 20 * ph, 18 + 16 * ph); setc(ctx, SMOKE + (0.8 * (1 - ph),)); ctx.fill()
    if c >= YELL6:
        twitch(ctx, 780, 700, c, 1.2)
    else:
        sweat(ctx, 770, 760, c, 1.0)
    ctx.restore()
    if c < YELL6:
        label(ctx, "*cough.*", 540, 1440, 130, hx('c8c2d0'), -0.03, pop(c, 2, 5))
    else:
        label2(ctx, "\"IT'S...", "BROKEN!!\"", WHITE, pop(c, YELL6, YELL6 + 3), 140, col2=RED, y=1400)
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 7: twist - the switch
WALK7, CLICK7, FWOOMP7, WHAT7, MALLOW7, OFF7, TURN7 = 0, 26, 30, 50, 86, 124, 132


def s7(ctx, f):
    c = f - 455   # 0..159
    cam_ = (1320, 1220, 0.86 + 0.05 * eio(c / 160))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [FWOOMP7], 9, 10), f)
    on = CLICK7 <= c < OFF7
    fire = spring(c, FWOOMP7, 5) if FWOOMP7 <= c < OFF7 else (0 if c < FWOOMP7 else 1 - clamp((c - OFF7) / 4))
    room(ctx, c, fire=fire, ember=0.2 if c < FWOOMP7 else 0, sw_on=on)
    if on:
        switch(ctx, True, 1.0 if c < CLICK7 + 14 else 0)
    if FWOOMP7 <= c < FWOOMP7 + 16:
        rays(ctx, FX, FLOORY - 120, 80, 420, 1 - (c - FWOOMP7) / 16, (1, 0.8, 0.4), 0.6)
    # Dad
    if c < FWOOMP7:
        d = kneel(ctx, c, 'closed', 'frown', x=1000, soot=0.9, lean=0.2, p=dict(lsh=20, lel=-10, rsh=20, rel=-10, head=14))
    else:
        bl = spring(c, FWOOMP7, 5)
        d = dad(ctx, c, 'shock' if c < MALLOW7 else 'flat', 'open' if c < MALLOW7 else 'flat', x=lerp(1000, 900, bl), f_=1, soot=0.9,
                g=GND + 40, p=dict(rot=-lerp(0, 60, bl) if c < WHAT7 else -10, lhip=80, lkn=-10, rhip=70, rkn=-10,
                                   rsh=130, rel=-20, lsh=120, lel=-20))
        if c < WHAT7 + 30:
            sweat(ctx, d['head'][0] - d['R'] * 1.1, d['head'][1] - d['R'] * 0.3, c, 0.8)
    # kid
    if c < CLICK7:
        u = eio(c / 22)
        k = kid(ctx, c, 'flat', 'flat', x=lerp(1500, SWX + 70, u), f_=1, p=dict(lhip=14 * math.sin(c * 0.6), rhip=-14 * math.sin(c * 0.6)))
    elif c < MALLOW7:
        k = kid(ctx, c, 'smug', 'smile', x=SWX + 50, f_=-1, p=dict(rsh=lerp(20, 120, spring(c, CLICK7 - 4, 4)) if c < CLICK7 + 10 else 30, rel=-20))
    elif c < OFF7 - 6:
        k = kid(ctx, c, 'happy', 'grin', x=1560, f_=-1, p=dict(rsh=70, rel=-40))
        stick(ctx, k['front'][0] - 20, k['front'][1] + 10, k['front'][0] - 190, k['front'][1] - 130, True, clamp((c - MALLOW7) / 30))
        stick(ctx, k['front'][0] + 10, k['front'][1] - 10, d['front'][0] + 90, d['front'][1] - 90, True, 0.6)
    else:
        k = kid(ctx, c, 'smug', 'grin', x=SWX + 50, f_=-1, p=dict(rsh=lerp(20, 120, spring(c, OFF7 - 4, 4)), rel=-20))
    ctx.restore()
    if FWOOMP7 + 6 <= c < MALLOW7:
        card(ctx, 'p2', c, FWOOMP7 + 6, MALLOW7)
    if c < CLICK7:
        label(ctx, "*tap. tap. tap.*", 540, 1440, 112, WHITE, 0.03, pop(c, 2, 5))
    elif c < WHAT7:
        label(ctx, "*click.* *FWOOMP!*", 540, 1440, 120, ORANGE, -0.03, pop(c, CLICK7, CLICK7 + 3))
    elif c < MALLOW7:
        label(ctx, "\"...a SWITCH?!\"", 540, 1440, 150, RED, 0.03, pop(c, WHAT7, WHAT7 + 3))
    elif c < OFF7:
        label2(ctx, "\"Marshmallow,", "Dad?\"", WHITE, pop(c, MALLOW7, MALLOW7 + 3), 120, col2=PINK, y=1400)
    elif c < TURN7:
        label(ctx, "*click.*", 540, 1440, 150, CYAN, -0.03, pop(c, OFF7, OFF7 + 3))
    else:
        label(ctx, "\"Your turn.\"", 540, 1440, 150, GOLD, 0.03, pop(c, TURN7, TURN7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (66, s2), (150, s3), (230, s4), (330, s5), (400, s6), (455, s7), (615, s_loop)]
CUTS = [66, 150, 230, 330, 400, 455, 615]
FG = (s1, s2, s4, s7, s_loop)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    cam_ = fn(ctx, f)
    if fn in FG:
        life.fg_layer(s, fg_props, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/dad_vs_fireplace_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
