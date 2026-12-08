"""'WHEN GRANDMA GIVES YOU SOCKS'. Original, general-audience comedy short, 22s (cosy Grandma's living room, December).
Shape (winners in the 06:00 UTC slot: We ONLY need milk 1423, ice skating 1242, kid wrapped gift 1101, Grandma's house
1147; 'parent secretly does the same thing': Santa is WATCHING 1169, Mom on phone 1119): kid's polite act escalates 3x
-> backfires (TEN MORE PAIRS) -> twist: Mom does the exact same fake smile -> loop.
Hook:   medium: Grandma beaming in her armchair; the kid holding up a pair of knitted socks with a HUGE terrifying fake
        grin (twitch + sweat), Mom behind with two nervous thumbs up + caption 'WHEN GRANDMA GIVES YOU SOCKS:'
Beat 0: medium  "A TOY?!" -> *RRRIP!* -> "...SOCKS." face drops -> Mom bubble "*whisper* SMILE!!"
Beat 1: low-angle Dutch #1 A LITTLE SMILE  wobbly smile -> Grandma's face falls "You don't... like them?" -> *gulp.*
Beat 2: close-up (the one face shot) #2 A BIGGER SMILE  grin -> giant forced grin "THANK... YOU... GRANDMA!!"
Insert: macro #3 THE HUG  the socks squeezed to his cheek, hearts + fake tears "BEST. GIFT. EVER!!" (Grandma bubble)
Wide:   Grandma "I KNEW you'd love them!" -> lifts a huge knitting bag "...so I made TEN MORE PAIRS!" -> *FWUMP!* sock
        avalanche buries the kid -> "...TEN?!"
Twist:  medium: "And one for YOU, dear!" -> Mom *RRRIP!* -> pink socks -> the SAME giant fake grin "I... LOVE... THEM!!"
        PLOT TWIST: MOM DOES IT TOO.  kid in the sock pile: "...same face." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes141 as GL
from scenes141 import GND, FLOOR, ARMX
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = GL._F
cam = GL.cam
eio = GL.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
KID = GL.KID
GRAN = GL.GRAN
MOM = dict(doodle.MOM_G, shirt=hx('22b45a'), pants=hx('3d5a9e'), shoes=hx('8a3cff'))
N = 660
KK, KM = 0.95, 1.05
KIDX, MOMX, BAGX = 1170, 1530, 985
SOCK_K = (hx('f2b62c'), GREEN)       # kid's socks: mustard with green stripes
SOCK_M = (PINK, WHITE)                # Mom's socks

CAPS = {'p1': [[("WHEN GRANDMA ", OUT)], [("GIVES YOU ", OUT), ("SOCKS:", ORANGE)]],
        'p2': [[("PLOT TWIST:", RED)], [("MOM DOES IT ", OUT), ("TOO.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def sock(ctx, x, y, s=1.0, a=0.0, cols=SOCK_K, f_=1):
    """knitted sock; (x, y) = centre of the cuff top, hangs down"""
    col, st = cols
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s * f_, s)
    ctx.new_path(); ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.line_to(42, 120); ctx.line_to(105, 132)
    ctx.curve_to(150, 138, 150, 214, 106, 214); ctx.line_to(-8, 214); ctx.curve_to(-46, 214, -42, 178, -42, 150); ctx.close_path()
    pth = ctx.copy_path()
    fl(ctx, col, 4)
    ctx.save(); ctx.new_path(); ctx.append_path(pth); ctx.clip()
    for yy in (34, 78):
        ctx.rectangle(-60, yy, 220, 18); setc(ctx, st); ctx.fill()
    ctx.rectangle(-60, -4, 220, 26); setc(ctx, hx('fff6e6')); ctx.fill()
    ellipse(ctx, 120, 176, 34, 40); setc(ctx, st); ctx.fill()           # toe
    ellipse(ctx, -36, 196, 30, 30); setc(ctx, st); ctx.fill()           # heel
    LH = getattr(GL.LR, 'heart', None)
    if LH:
        LH(ctx, 2, 112, 14, RED if st != RED else WHITE)
    ctx.restore()
    ctx.new_path(); ctx.append_path(pth); ink(ctx, 4); ctx.stroke()
    ellipse(ctx, 0, -10, 14, 14); fl(ctx, st, 3)                         # pom-pom
    ctx.restore()


def gift(ctx, x, y, s=1.0, a=0.0, rip=0.0, col=RED, rib=GOLD):
    """wrapped present; (x, y) = centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -90, -70, 180, 140, 10); fl(ctx, hx('f4e6c8') if rip > 0.5 else col, 5)
    if rip < 0.5:
        ctx.rectangle(-14, -70, 28, 140); setc(ctx, rib); ctx.fill()
        ctx.rectangle(-90, -12, 180, 24); setc(ctx, rib); ctx.fill()
        for sd in (-1, 1):
            ellipse(ctx, sd * 30, -84, 30, 18, sd * 0.4); fl(ctx, rib, 4)
        for j in range(5):
            sparkle(ctx, -60 + 30 * j, 40 - 70 * (j % 2), 7, WHITE)
    else:
        rect_r(ctx, -90, -70, 180, 140, 10); ink(ctx, 5); ctx.stroke()
        for j in range(3):   # torn paper still stuck on
            poly(ctx, [(-90, 20 + 16 * j), (-40, 30 + 10 * j), (-60, 70), (-90, 70)]); fl(ctx, col, 3)
    ctx.restore()


def scraps(ctx, x, y, u, n=7, col=RED, seed=3):
    rnd = random.Random(seed)
    for j in range(n):
        vx, vy = rnd.uniform(-1, 1) * 420, -rnd.uniform(300, 600)
        uu = clamp(u)
        px, py = x + vx * uu, y + vy * uu + 900 * uu * uu
        ctx.save(); ctx.translate(px, py); ctx.rotate(uu * rnd.uniform(-9, 9))
        poly(ctx, [(-30, -16), (26, -22), (34, 14), (-24, 20)]); fl(ctx, (col, GOLD)[j % 2], 3)
        ctx.restore()


def knit_bag(ctx, x, y, s=1.0, lf=0, open_=0.0):
    """big purple knitting bag full of socks; (x, y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for j in range(5):   # socks peeking out
        sock(ctx, -70 + 35 * j, -230 - 30 * open_ - 12 * (j % 2), 0.55, -0.5 + 0.25 * j + 0.05 * math.sin(lf * 0.3 + j),
             (SOCK_K, ((hx('7fe3ff'), RED)), (PINK, WHITE), ((MINT, PURPLE)), (hx('ff8a1f'), WHITE))[j])
    ctx.new_path(); ctx.move_to(-130, -210); ctx.curve_to(-170, -90, -140, 0, -100, 0); ctx.line_to(100, 0)
    ctx.curve_to(140, 0, 170, -90, 130, -210); ctx.close_path(); fl(ctx, PURPLE, 6)
    for j in range(4):
        ctx.new_path(); ctx.move_to(-130 + 6 * j, -170 + 40 * j); ctx.line_to(130 - 6 * j, -170 + 40 * j)
        setc(ctx, hx('b98cff')); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -210, 100, math.pi, 2 * math.pi); setc(ctx, hx('6a2ad0')); ctx.set_line_width(14); ctx.stroke()
    text(ctx, "x10", 0, -80, 44, WHITE, ow=0, shadow=False)
    ctx.restore()


def sock_pile(ctx, x, top, w, seed=5, n=26):
    """mound of socks from the floor up to `top`"""
    rnd = random.Random(seed)
    h = GND + 30 - top
    ctx.new_path(); ctx.move_to(x - w, GND + 30); ctx.curve_to(x - w * 0.8, top, x + w * 0.8, top, x + w, GND + 30); ctx.close_path()
    fl(ctx, hx('ffd9a8'), 4)
    pal = (SOCK_K, (CYAN, RED), (PINK, WHITE), (MINT, PURPLE), (ORANGE, WHITE), (hx('b98cff'), GOLD))
    for j in range(n):
        u = rnd.uniform(-0.85, 0.85)
        yy = GND + 20 - rnd.uniform(0, 1) * h * (1 - u * u) * 0.95
        sock(ctx, x + u * w, yy - 60, 0.5, rnd.uniform(-2.5, 2.5), pal[j % 6], 1 if j % 2 else -1)


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=-1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def mom(ctx, lf, eye='smug', mouth='smile', p=None, x=MOMX, f_=-1, g=GND):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 4, lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_, g)


def gran(ctx, lf, eye='happy', mouth='grin', p=None):
    q = dict(lsh=30, lel=-120, rsh=40, rel=-120)
    q.update(p or {})
    return GL.gran(ctx, lf, eye, mouth, q, snore=False)


def socks_up(ctx, d, lf, cols=SOCK_K, s=0.8):
    """a pair of socks hanging from both raised hands"""
    for j, key in enumerate(('front', 'back')):
        hx_, hy = d[key]
        sock(ctx, hx_, hy - 6, s, 0.12 * math.sin(lf * 0.4 + j * 2), cols, 1 if j else -1)


def thumbs(ctx, d, s=1.0):
    for key in ('front', 'back'):
        x, y = d[key]
        ellipse(ctx, x, y, 22 * s, 20 * s); fl(ctx, MOM['skin'], 3)
        rect_r(ctx, x - 7 * s, y - 46 * s, 14 * s, 34 * s, 7 * s); fl(ctx, MOM['skin'], 3)


def room(ctx, lf, bag=False, bag_y=0.0, floor_bits=True):
    GL.living(ctx, lf, tin_on=True)
    GL.cat_(ctx, lf)
    if floor_bits:   # torn wrapping paper on the rug
        for (px, py, a, c) in ((1010, GND + 60, 0.3, RED), (1330, GND + 90, -0.5, GOLD), (1240, GND + 40, 1.0, RED)):
            ctx.save(); ctx.translate(px, py); ctx.rotate(a)
            poly(ctx, [(-44, -18), (36, -26), (48, 16), (-36, 22)]); fl(ctx, c, 4)
            ctx.restore()
    if bag:
        knit_bag(ctx, BAGX, GND + 20 - bag_y, 1.0, lf, min(1, bag_y / 200))


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = GL.fg_props


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1170, 1190, 1.0)


def hook_scene(ctx, lf):
    room(ctx, lf)
    g = gran(ctx, lf, 'happy', 'grin', dict(head=4 * math.sin(lf * 0.3)))
    sparkle(ctx, g['head'][0] + 120, g['head'][1] - 120, 18 + 5 * math.sin(lf * 0.6), GOLD)
    m = mom(ctx, lf, 'shock', 'grin', dict(rsh=95 + 6 * math.sin(lf * 0.8), rel=-70, lsh=95 - 6 * math.sin(lf * 0.8), lel=-70, head=-4))
    thumbs(ctx, m)
    sweat(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.4, lf, 0.5)
    jit = 2.5 * math.sin(lf * 1.7)
    k = kid(ctx, lf, 'shock', 'forced', dict(rsh=112 + jit, rel=-30, lsh=106 - jit, lel=-30, head=jit, torso=jit * 0.4))
    socks_up(ctx, k, lf)
    sweat(ctx, k['head'][0] - k['R'] * 1.05, k['head'][1] - k['R'] * 0.3, lf, 0.8)
    twitch(ctx, k['head'][0] + k['R'] * 0.75, k['head'][1] - k['R'] * 0.75, lf, 1.0)
    return k


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"I... LOVE...", "THEM!!\"", WHITE, t, 130, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: medium - the reveal
RIP2, SOCKS2, SMILE2 = 22, 40, 62


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1040, 1240, 1.22 + 0.05 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [RIP2], 6, 7), f)
    room(ctx, c, floor_bits=c >= RIP2)
    gran(ctx, c, 'happy', 'smile' if c < SOCKS2 else 'grin', dict(head=3 * math.sin(c * 0.4)))
    up = spring(c, SOCKS2, 7)
    if c < SOCKS2:
        bounce = 14 * abs(math.sin(c * 0.45)) if c < RIP2 else 0
        k = kid(ctx, c, 'sparkle', 'grin', dict(rsh=60, rel=-80, lsh=60, lel=-80), g=GND - bounce)
        gift(ctx, k['front'][0] - 10, k['front'][1] - 30, 0.8, 0.05 * math.sin(c), 1.0 if c >= RIP2 + 4 else 0.0)
        if c >= RIP2:
            scraps(ctx, k['front'][0], k['front'][1] - 60, (c - RIP2) / 18)
    else:
        sad = c >= SOCKS2 + 6
        k = kid(ctx, c, 'normal' if not sad else 'closed', 'smile' if not sad else 'flat',
                dict(rsh=lerp(60, 120, up), rel=-30, lsh=lerp(60, 110, up), lel=-30, head=6 if sad else 0, torso=4 if sad else 0))
        socks_up(ctx, k, c, s=0.7)
        gift(ctx, KIDX - 150, GND - 40, 0.8, 0.2, 1.0)
    ctx.restore()
    if c >= SMILE2:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='grin', head=-4), c, SMILE2, x=820, y=640, r=120, ring=GREEN)
    if c < RIP2:
        label(ctx, "\"A TOY?!\"", 540, 1440, 160, GOLD, -0.03, pop(c, 2, 5))
    elif c < SOCKS2:
        label(ctx, "*RRRIP!*", 540, 1440, 170, RED, 0.03, pop(c, RIP2, RIP2 + 3))
    elif c < SMILE2:
        label(ctx, "\"...socks.\"", 540, 1440, 150, WHITE, -0.03, pop(c, SOCKS2 + 6, SOCKS2 + 9))
    else:
        label2(ctx, "*whisper*", "\"SMILE!!\"", WHITE, pop(c, SMILE2, SMILE2 + 3), 120, col2=PINK, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #1 A LITTLE SMILE
SAD3, GULP3 = 30, 66


def s3(ctx, f):
    c = f - 150   # 0..89
    cam_ = (990, 1230, 1.12 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [GULP3], 5, 6), f, sy=H / 2 + 80)
    room(ctx, c)
    sad = c >= SAD3
    gran(ctx, c, 'normal' if sad else 'happy', 'frown' if sad else 'smile',
         dict(head=(10 if sad else 0) + 2 * math.sin(c * 0.3), lsh=20, lel=-110, rsh=30, rel=-110))
    if sad:
        ellipse(ctx, ARMX + 95, 1060 + (c - SAD3) * 1.5 % 40, 7, 10); setc(ctx, CYAN); ctx.fill()
    panic = c >= GULP3
    w = 3 * math.sin(c * 0.9)
    k = kid(ctx, c, 'shock' if panic else 'normal', 'wavy', dict(rsh=110 + w, rel=-30, lsh=104 - w, lel=-30, head=w))
    socks_up(ctx, k, c, s=0.7)
    if panic:
        sweat(ctx, k['head'][0] - k['R'] * 1.05, k['head'][1] - k['R'] * 0.3, c, 0.9)
    ctx.restore()
    label(ctx, "#1: A LITTLE SMILE", 540, 340, 92, WHITE, -0.03, pop(c, 0, 4))
    if c < SAD3:
        label(ctx, "*smile...?*", 540, 1440, 140, WHITE, 0.03, pop(c, 3, 6))
    elif c < GULP3:
        label2(ctx, "\"You don't...", "...like them?\"", WHITE, pop(c, SAD3, SAD3 + 3), 110, col2=PURPLE, y=1420)
    else:
        label(ctx, "*gulp.*", 540, 1440, 160, CYAN, -0.03, pop(c, GULP3, GULP3 + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: close-up - #2 A BIGGER SMILE
BIG4 = 20


def s4(ctx, f):
    c = f - 240   # 0..69
    blurred(ctx, KIDX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.08 * eio(clamp((c - BIG4) / 30)), 0, shake_at(c, [BIG4], 8, 8), f)
    rect_r(ctx, 540 - 46, 990, 92, 140, 20); fl(ctx, KID['skin'], 6)
    rect_r(ctx, 540 - 300, 1090, 600, 1000, 220); fl(ctx, KID['shirt'], 7)
    R = 200
    big = c >= BIG4
    ctx.save(); ctx.translate(540, 870); ctx.rotate(math.radians(2 * math.sin(c * 1.9) if big else -3))
    doodle.head(ctx, R, KID, P(eye='shock' if big else blink('normal', c, 3), mouth='forced' if big else 'grin'), 1, 6)
    ctx.restore()
    # the socks held up under his chin
    for j, sx in enumerate((330, 750)):
        sock(ctx, sx, 1150, 1.05, 0.15 * (1 if j else -1) + 0.05 * math.sin(c * 0.7), SOCK_K, 1 if j else -1)
    if big:
        twitch(ctx, 540 + R * 0.78, 870 - R * 0.95, c, 1.3)
        sweat(ctx, 540 - R * 1.05, 870 - R * 0.35, c, 1.2)
        rays(ctx, 540, 870, 250, 440, 0.45 + 0.15 * math.sin(c), GOLD, 0.3)
    ctx.restore()
    label(ctx, "#2: A BIGGER SMILE", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < BIG4:
        label(ctx, "*stretch...*", 540, 1440, 140, WHITE, -0.03, pop(c, 3, 6))
    else:
        label2(ctx, "\"THANK... YOU...", "GRANDMA!!\"", WHITE, pop(c, BIG4, BIG4 + 3), 120, col2=GOLD, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: macro insert - #3 THE HUG
HUG5, EVER5 = 10, 30


def s5(ctx, f):
    c = f - 310   # 0..69
    blurred(ctx, KIDX + 100, 1300, 2.2, c)
    sq = spring(c, HUG5, 6)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, -3, shake_at(c, [HUG5], 6, 8), f)
    # the kid's cheek pressed into the socks from the right
    ctx.save(); ctx.translate(lerp(1250, 1010, sq), 900)
    ctx.scale(1.0 - 0.06 * sq, 1.0)
    ellipse(ctx, 0, 0, 380, 420); fl(ctx, KID['skin'], 8)
    for j in range(3):
        ctx.move_to(-220 + 30 * j, 60); ctx.line_to(-180 + 30 * j, 20)
    setc(ctx, hx('ff7d9a')); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.arc(-160, -120, 46, math.pi * 1.1, math.pi * 1.9); ink(ctx, 9); ctx.stroke()   # squeezed-shut eye
    for j in range(2):   # fake tears
        ph = (c * 0.05 + j * 0.5) % 1
        ellipse(ctx, -200 - 20 * j, -60 + 260 * ph, 16, 22); setc(ctx, CYAN + (1 - ph,)); ctx.fill()
    ctx.restore()
    # the socks, squished
    wob = 0.05 * math.sin(c * 1.3) * sq
    ctx.save(); ctx.translate(520, 960); ctx.scale(1 - 0.12 * sq, 1 + 0.06 * sq)
    sock(ctx, -120, -420, 2.9, -0.15 + wob, SOCK_K, 1)
    sock(ctx, 60, -380, 2.7, 0.1 - wob, SOCK_K, 1)
    ctx.restore()
    # hands squeezing
    for (hx_, hy) in ((240, 1260), (640, 1300)):
        ellipse(ctx, hx_, hy, 100, 86); fl(ctx, KID['skin'], 6)
        rect_r(ctx, hx_ - 90, hy + 60, 180, 600, 60); fl(ctx, KID['shirt'], 6)
    if c >= HUG5:
        for j in range(4):   # hearts popping
            ph = ((c - HUG5) * 0.04 + j / 4) % 1
            GL.LR.heart(ctx, 200 + 230 * j, 760 - 380 * ph, 30 + 20 * ph, PINK)
    ctx.restore()
    if c >= EVER5 + 8:
        life.react_bubble(ctx, GRAN, P(eye='happy', mouth='grin', head=4 * math.sin(c * 0.5)), c, EVER5 + 8, x=230, y=660, r=110, ring=PURPLE)
    label(ctx, "#3: THE HUG", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < EVER5:
        label(ctx, "*squeeeeze!*", 540, 1440, 140, PINK, -0.03, pop(c, HUG5, HUG5 + 3))
    else:
        label2(ctx, "\"BEST. GIFT.", "EVER!!\"", WHITE, pop(c, EVER5, EVER5 + 3), 130, col2=PINK, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - TEN MORE PAIRS
BAG6, FWUMP6, TEN6 = 34, 66, 92


def s6(ctx, f):
    c = f - 380   # 0..119
    cam_ = (1150, 1180, 0.9 + 0.06 * eio(clamp((c - FWUMP6) / 10)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [FWUMP6], 8, 12), f)
    by = 230 * spring(c, BAG6, 7)
    room(ctx, c, bag=True, bag_y=by if c < FWUMP6 + 6 else 230 * (1 - eio(clamp((c - FWUMP6 - 6) / 10))))
    lift = spring(c, BAG6, 7)
    gran(ctx, c, 'happy', 'grin' if c < FWUMP6 else 'smile',
         dict(rsh=lerp(40, 120, lift), rel=lerp(-120, -40, lift), lsh=lerp(30, 70, lift), lel=-60, head=4 * math.sin(c * 0.4)))
    m = mom(ctx, c, 'happy' if c >= FWUMP6 else 'shock', 'grin' if c >= FWUMP6 else 'o',
            dict(rsh=120, rel=-140, lsh=20, lel=-30, torso=6 * math.sin(c * 0.8) if c >= FWUMP6 else 0))
    buried = c >= FWUMP6
    k = kid(ctx, c, 'shock', 'forced' if c < BAG6 + 12 else ('o' if not buried else 'shout' if c >= TEN6 else 'wavy'),
            dict(rsh=150 if buried else 120, rel=-20, lsh=150 if buried else 110, lel=-20))
    if not buried:
        socks_up(ctx, k, c, s=0.7)
    # socks flying out of the bag onto the kid
    if FWUMP6 - 6 <= c:
        u = clamp((c - FWUMP6 + 6) / 14)
        pile_top = lerp(GND + 30, k['head'][1] + k['R'] * 0.75, eio(u))
        sock_pile(ctx, KIDX, pile_top, 260)
        rnd = random.Random(11)
        for j in range(10):
            ph = clamp((c - FWUMP6 + 8 - j * 1.2) / 12)
            if 0 < ph < 1:
                px = lerp(BAGX, KIDX + rnd.uniform(-180, 180), ph); py = lerp(GND - 260, k['head'][1] + 40, ph) - 340 * math.sin(math.pi * ph)
                sock(ctx, px, py, 0.55, ph * 8 + j, (SOCK_K, (CYAN, RED), (PINK, WHITE), (MINT, PURPLE))[j % 4])
    ctx.restore()
    if c < BAG6:
        label2(ctx, "\"I KNEW you'd", "love them!\"", WHITE, pop(c, 2, 5), 120, col2=PURPLE, y=1420)
    elif c < FWUMP6:
        label2(ctx, "\"...so I made", "TEN MORE PAIRS!\"", WHITE, pop(c, BAG6, BAG6 + 3), 112, col2=GOLD, y=1420)
    elif c < TEN6:
        label(ctx, "*FWUMP!!*", 540, 1440, 170, ORANGE, -0.03, pop(c, FWUMP6, FWUMP6 + 3))
    else:
        label(ctx, "\"...TEN?!\"", 540, 1440, 170, RED, 0.03, pop(c, TEN6, TEN6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - Mom's turn (twist)
RIP7, LOVE7, CARD7, SAME7 = 26, 44, 60, 92


def s7(ctx, f):
    c = f - 500   # 0..114
    cam_ = (1390, 1240, 1.14 + 0.04 * c / 115)
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [RIP7, LOVE7], 5, 6), f, sy=H / 2 + 40)
    room(ctx, c)
    # kid buried in the sock pile, only the head sticking out
    k = kid(ctx, c, 'glare' if c >= LOVE7 else 'closed', 'flat', dict(rsh=20, lsh=20, head=-6 if c >= LOVE7 else 6), f_=1)
    sock_pile(ctx, KIDX, k['head'][1] + k['R'] * 0.75, 260)
    up = spring(c, LOVE7, 6)
    if c < LOVE7:
        m = mom(ctx, c, 'sparkle' if c < RIP7 else 'normal', 'grin' if c < RIP7 else 'o', dict(rsh=35, rel=-60, lsh=35, lel=-60))
        gift(ctx, m['front'][0] - 10, m['front'][1] + 10, 0.8, 0.05 * math.sin(c), 1.0 if c >= RIP7 + 4 else 0.0, col=BLUE, rib=PINK)
        if c >= RIP7:
            scraps(ctx, m['front'][0], m['front'][1] - 60, (c - RIP7) / 18, col=BLUE, seed=8)
    else:
        jit = 2.5 * math.sin(c * 1.7)
        m = mom(ctx, c, 'shock', 'forced', dict(rsh=lerp(35, 120, up) + jit, rel=-25, lsh=lerp(35, 114, up) - jit, lel=-25, head=jit))
        socks_up(ctx, m, c, SOCK_M, 0.8)
        sweat(ctx, m['head'][0] + m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, c, 0.8)
        twitch(ctx, m['head'][0] - m['R'] * 0.75, m['head'][1] - m['R'] * 0.75, c, 1.0)
    ctx.restore()
    if c < 20:
        life.react_bubble(ctx, GRAN, P(eye='happy', mouth='grin', head=4 * math.sin(c * 0.5)), c, 0, x=860, y=680, r=110, ring=PURPLE)
    if c >= CARD7:
        card(ctx, 'p2', c, CARD7, 200)
    if c < RIP7:
        label2(ctx, "\"And one for", "YOU, dear!\"", WHITE, pop(c, 2, 5), 120, col2=PURPLE, y=1420)
    elif c < LOVE7:
        label(ctx, "*RRRIP!*", 540, 1440, 170, RED, 0.03, pop(c, RIP7, RIP7 + 3))
    elif c < SAME7:
        label2(ctx, "\"I... LOVE...", "THEM!!\"", WHITE, pop(c, LOVE7, LOVE7 + 3), 130, col2=PINK, y=1420)
    else:
        label(ctx, "\"...same face.\"", 540, 1440, 140, MINT, -0.03, pop(c, SAME7, SAME7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (240, s4), (310, s5), (380, s6), (500, s7), (615, s_loop)]
CUTS = [60, 150, 240, 310, 380, 500, 615]
FG = (s1, s2, s6, s7, s_loop)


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
                              "-i", "out/grandma_socks_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
