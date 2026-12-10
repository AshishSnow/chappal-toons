"""'THE CHEEK-PINCHING AUNT'. Original, general-audience comedy short, 22s (cosy December living room, holiday party).
Shape (02:00 UTC slot winners: 'Mom said NO... asked DAD' 1209, 'Santa WATCHING... works on Dad too' 1207,
'Mom on phone... Dad's call' 1185): kid escapes 3x, escalating -> fails every time -> twist: the parent secretly
does the exact same thing (and gets caught too) -> loop.
Hook:   medium: the Aunt bending in, pinching the kid's cheek WAY out, kid's eyes squeezed, Mom laughing behind.
        "LOOK AT THOSE... CHEEKS!!" + 'THE CHEEK-PINCHING AUNT:'
Beat 1: low-angle Dutch: #1 BEHIND THE TREE  "Where's my SWEETIE?" -> *rustle rustle* -> *PINCH!* "FOUND YOU!!"
Beat 2: wide: #2 THE COAT PILE  *FWUMP!* dives in, sneakers sticking out -> coat yanked off -> BOTH cheeks
Insert: macro: #3 THE GIFT BOX  wiggling box 'DO NOT OPEN!' -> giant hand *FWIP!* lid off -> *PINCH!*
Close-up (the one face shot): kid with two red puffy cheeks "WHY... ALWAYS... ME?!" (shout)
Wide:   tiptoe to the hall closet -> *creeeak* -> DAD hiding inside with a cookie plate "SHHHH!!"
        PLOT TWIST: DAD HIDES TOO.
Medium: the Aunt leans into the closet "There's my baby BROTHER!!" -> *PINCH!* Dad's cheek -> kid "Welcome to the club."
        -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes142 as SF
from scenes142 import GND, FLOORY
import scenes146 as A
import scenes132 as S132
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SF._F
cam = SF.cam
eio = SF.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
TEAL = hx('2fbfb0'); NAIL = hx('e0123a')
KID = dict(A.KID, shirt=hx('e8364f'))                    # red holiday sweater
DADC = dict(A.DADC, shirt=hx('22b45a'))                  # green sweater
MOM = dict(A.MOM, shirt=hx('8a3cff'))                    # purple sweater
AUNT = dict(doodle.NMOM, shirt=hx('ff5fa8'), pants=hx('8a3cff'), shoes=hx('ffc93c'))   # pink sweater, red glasses
N = 660
KD, KK, KM, KA = 1.08, 0.9, 1.04, 1.06
CLX = 2560                                               # hall closet

CAPS = {'p1': [[("THE CHEEK-PINCHING", OUT)], [("AUNT:", PINK)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD HIDES ", OUT), ("TOO.", GREEN)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ the pinch
def stretch(ctx, b, side, tip, skin, amt=1.0, f_=1):
    """the cheek pulled out from the face towards tip (x, y) - a tapered skin band + blush + two fingers"""
    hx_, hy = b['head']; R = b['R']
    cx, cy = hx_ + side * R * 0.5, hy + R * 0.3
    dx, dy = tip[0] - cx, tip[1] - cy; L = math.hypot(dx, dy) + 1e-6
    Lm = min(L, R * 1.05) * amt                              # never longer than ~a head: a cheek, not a nose
    tx, ty = cx + dx / L * Lm, cy + dy / L * Lm
    dx, dy = tx - cx, ty - cy; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L
    w0, w1 = R * 0.44, R * 0.24
    ctx.new_path()
    ctx.move_to(cx + nx * w0, cy + ny * w0)
    ctx.curve_to(cx + dx * 0.5 + nx * w0 * 0.55, cy + dy * 0.5 + ny * w0 * 0.55, tx + nx * w1 * 1.6, ty + ny * w1 * 1.6, tx + dx / L * w1, ty + dy / L * w1)
    ctx.curve_to(tx - nx * w1 * 1.6, ty - ny * w1 * 1.6, cx + dx * 0.5 - nx * w0 * 0.55, cy + dy * 0.5 - ny * w0 * 0.55, cx - nx * w0, cy - ny * w0)
    ctx.close_path(); fl(ctx, skin, 5)
    ellipse(ctx, lerp(cx, tx, 0.6), lerp(cy, ty, 0.6), R * 0.26, R * 0.18); setc(ctx, (1.0, 0.42, 0.5, 0.7)); ctx.fill()
    for j in range(3):
        ctx.move_to(lerp(cx, tx, 0.45) + 12 * j - 12, lerp(cy, ty, 0.45) - R * 0.1); ctx.line_to(lerp(cx, tx, 0.45) + 12 * j - 22, lerp(cy, ty, 0.45) + R * 0.1)
    setc(ctx, (0.85, 0.2, 0.3, 0.6)); ctx.set_line_width(4); ctx.stroke()
    fingers(ctx, tx + dx / L * R * 0.05, ty + dy / L * R * 0.05, R * 0.13, AUNT['skin'], math.atan2(dy, dx))


def fingers(ctx, x, y, r, skin, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    for sy in (-1, 1):
        ellipse(ctx, r * 0.4, sy * r * 0.75, r * 1.2, r * 0.62); fl(ctx, skin, 4)
        ellipse(ctx, r * 1.25, sy * r * 0.75, r * 0.32, r * 0.36); setc(ctx, NAIL); ctx.fill()
    ctx.restore()


def pinch_fx(ctx, x, y, lf, t0, col=None):
    u = pop(lf, t0, t0 + 4)
    if u > 0 and lf < t0 + 16:
        rays(ctx, x, y, 40, 120, u, col or YEL, 0.5)


# ------------------------------------------------------------------ props
def coat_pile(ctx, x, y, lf, wig=0.0, lifted=0.0, shoes=True):
    """lumpy pile of party coats on the armchair; lifted 0..1 throws the top red coat up"""
    ctx.save(); ctx.translate(x, y)
    wg = wig * 8 * math.sin(lf * 1.7)
    if shoes:   # the kid's white sneakers sticking out
        for j, sx in enumerate((-1, 1)):
            ellipse(ctx, 170 + 30 * j, -30 + 14 * j + wg * 0.6, 34, 18, 0.5); fl(ctx, WHITE, 4)
            ellipse(ctx, 160 + 30 * j, -40 + 14 * j, 16, 16); fl(ctx, hx('3d7bff'), 3)
    for col, (ox, oy, rx, ry) in zip((hx('3d5a9e'), hx('ffc93c'), hx('2fbfb0'), hx('8a3cff')),
                                     ((-120, -60, 150, 90), (60, -70, 160, 95), (-30, -140, 140, 80), (110, -150, 110, 70))):
        ellipse(ctx, ox + wg * 0.5, oy, rx, ry, 0.1 * math.sin(ox)); fl(ctx, col, 5)
        ctx.move_to(ox - rx * 0.4, oy - ry * 0.1); ctx.curve_to(ox, oy + ry * 0.3, ox + rx * 0.3, oy - ry * 0.2, ox + rx * 0.5, oy + ry * 0.2); ink(ctx, 3); ctx.stroke()
    ctx.restore()
    if lifted < 1:
        u = lifted
        red_coat(ctx, x - 10 + 260 * u, y - 210 - 420 * math.sin(math.pi * 0.5 * u) , 0.6 * u + wig * 0.04 * math.sin(lf), 1.0)


def red_coat(ctx, x, y, a, s):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-150, -60); ctx.curve_to(-60, -100, 60, -100, 150, -60); ctx.line_to(180, 40)
    ctx.curve_to(80, 70, -80, 70, -180, 40); ctx.close_path(); fl(ctx, RED, 5)
    for j in range(3):
        ellipse(ctx, -10 + 0 * j, -50 + 30 * j, 8, 8); setc(ctx, GOLD); ctx.fill()
    ctx.move_to(0, -90); ctx.line_to(0, 60); ink(ctx, 3); ctx.stroke()
    ctx.restore()


def closet(ctx, x, lf, op=0.0, inside=None):
    """hall closet with a wreath; op 0..1 opens the door (hinged on the right); inside(ctx) draws who's in there"""
    top, bot, hw = FLOORY - 700, FLOORY + 16, 190
    ctx.save()
    rect_r(ctx, x - hw - 26, top - 26, 2 * hw + 52, bot - top + 26, 10); fl(ctx, hx('fffaf0'), 5)
    rect_r(ctx, x - hw, top, 2 * hw, bot - top, 4); fl(ctx, hx('4a3550'), 4)
    if op > 0.05:
        for j, col in enumerate((hx('3d5a9e'), GOLD, MINT, hx('ff8a1f'))):   # hanging coats
            cx = x - 130 + 85 * j
            ctx.move_to(cx, top + 70); ctx.line_to(cx, top + 100); ink(ctx, 4); ctx.stroke()
            poly(ctx, [(cx - 34, top + 100), (cx + 34, top + 100), (cx + 44, top + 330), (cx - 44, top + 330)]); fl(ctx, col, 4)
        ctx.move_to(x - hw, top + 70); ctx.line_to(x + hw, top + 70); setc(ctx, hx('a8642e')); ctx.set_line_width(10); ctx.stroke()
        if inside:
            ctx.save(); rect_r(ctx, x - hw, top, 2 * hw, bot - top + 300, 4); ctx.clip(); inside(ctx); ctx.restore()
    w = 2 * hw * math.cos(op * math.pi / 2 * 0.92)
    ext = 2 * hw * 0.5 * math.sin(op * math.pi / 2)           # door swings towards us, past the frame on the right
    ctx.new_path(); ctx.move_to(x + hw, top); ctx.line_to(x + hw - w + 0, top - 10 * op)
    ctx.line_to(x + hw - w, bot + 30 * op); ctx.line_to(x + hw, bot); ctx.close_path()
    if op > 0.5:
        ctx.new_path(); ctx.move_to(x + hw, top); ctx.line_to(x + hw + ext, top - 30 * op); ctx.line_to(x + hw + ext, bot + 50 * op); ctx.line_to(x + hw, bot); ctx.close_path()
    fl(ctx, hx('ffb347'), 5)
    if op < 0.5:   # panels, knob, little wreath
        for yy in (top + 60, top + 380):
            rect_r(ctx, x + hw - w + w * 0.15, yy, w * 0.7, 260, 8); ink(ctx, 3); ctx.stroke()
        ellipse(ctx, x + hw - w + w * 0.12, top + 380, 14, 14); fl(ctx, GOLD, 3)
        ctx.new_path(); ctx.arc(x + hw - w / 2, top + 210, 60, 0, 6.283); setc(ctx, GREEN); ctx.set_line_width(26); ctx.stroke()
        ctx.new_path(); ctx.arc(x + hw - w / 2, top + 210, 60, 0, 6.283); ink(ctx, 3); ctx.stroke()
        for j in range(6):
            ellipse(ctx, x + hw - w / 2 + 60 * math.cos(j * 1.05), top + 210 + 60 * math.sin(j * 1.05), 8, 8); setc(ctx, RED); ctx.fill()
    ctx.restore()


def party_banner(ctx, lf):
    """bunting across the back wall"""
    for j in range(11):
        t = j / 10
        bx = 820 + 1300 * t; by = 520 + 60 * math.sin(math.pi * t) + 3 * math.sin(lf * 0.2 + j)
        poly(ctx, [(bx - 34, by), (bx + 34, by), (bx, by + 70)]); fl(ctx, (PINK, GOLD, MINT, PURPLE, CYAN)[j % 5], 3)
    ctx.move_to(820, 520); ctx.curve_to(1250, 600, 1700, 600, 2120, 520); ink(ctx, 3); ctx.stroke()


def gift_box(ctx, x, y, w, h, lf, wig=0.0, lid=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(wig * 0.04 * math.sin(lf * 1.9))
    rect_r(ctx, -w / 2, -h / 2, w, h, 16); fl(ctx, hx('2fbfb0'), 7)
    for j in range(6):   # polka dots
        ellipse(ctx, -w * 0.35 + (j % 3) * w * 0.35, -h * 0.25 + (j // 3) * h * 0.5, 26, 26); setc(ctx, (1, 1, 1, 0.55)); ctx.fill()
    rect_r(ctx, -40, -h / 2, 80, h, 6); fl(ctx, RED, 5)
    ctx.restore()


def box_lid(ctx, x, y, w, lf, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    rect_r(ctx, -w / 2 - 30, -70, w + 60, 110, 16); fl(ctx, hx('27a898'), 7)
    rect_r(ctx, -40, -70, 80, 110, 6); fl(ctx, RED, 5)
    for sx in (-1, 1):   # bow
        ctx.save(); ctx.translate(sx * 80, -110); ctx.rotate(sx * 0.3)
        ellipse(ctx, 0, 0, 90, 50); fl(ctx, RED, 6); ctx.restore()
    ellipse(ctx, 0, -100, 34, 30); fl(ctx, hx('d0263a'), 5)
    ctx.restore()


def tag(ctx, x, y, lf, a=0.15):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a + 0.05 * math.sin(lf * 0.4))
    poly(ctx, [(-150, -50), (130, -50), (170, 0), (130, 50), (-150, 50)]); fl(ctx, hx('fffaf0'), 5)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(40)
    t = "DO NOT OPEN!"; e = ctx.text_extents(t)
    ctx.move_to(-10 - e.x_advance / 2, 14); ctx.text_path(t); setc(ctx, RED); ctx.fill()
    ctx.restore()


def big_hand(ctx, x, y, s, a, pinch=0.0):
    """giant Aunt hand coming in from the top-right (pink sleeve, red nails)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, 60, -90, 900, 180, 60); fl(ctx, PINK, 7)
    for j in range(4):
        ctx.move_to(120 + 60 * j, -80); ctx.line_to(120 + 60 * j, 80); setc(ctx, hx('e04a90')); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 0, 0, 120, 100); fl(ctx, AUNT['skin'], 7)
    for sy in (-1, 1):   # thumb + finger
        g = (1 - pinch) * 0.5
        ctx.save(); ctx.rotate(sy * g)
        ellipse(ctx, -130, sy * 46, 90, 36); fl(ctx, AUNT['skin'], 6)
        ellipse(ctx, -205, sy * 46, 22, 24); setc(ctx, NAIL); ctx.fill()
        ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ people
def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return A.stand(ctx, ch, x, k, P(**q), f_, g)


def kid(ctx, lf, eye='normal', mouth='flat', p=None, x=1080, f_=1, g=GND):
    return person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)


def mom(ctx, lf, eye='happy', mouth='grin', p=None, x=1800, f_=-1, g=GND):
    return person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)


def dad(ctx, lf, eye='glare', mouth='o', p=None, x=1900, f_=-1, g=GND, k=KD):
    return person(ctx, DADC, k, x, lf, 1, eye, mouth, p, f_, g)


def aunt(ctx, lf, eye='happy', mouth='grin', p=None, x=1400, f_=-1, g=GND):
    return person(ctx, AUNT, KA, x, lf, 6, eye, mouth, p, f_, g)


REACH = dict(rsh=95, rel=0, lsh=60, lel=-40, torso=-16, head=-10)


def kid_pinched(ctx, lf, x, ax, amt=1.0, both=False, eye='closed', g=GND):
    """kid + Aunt (to his right) pinching his cheek(s)"""
    k = kid(ctx, lf, eye, 'o', dict(lsh=40 + 20 * math.sin(lf * 0.9), lel=-60, rsh=40, rel=-60, head=6 * math.sin(lf * 0.8)), x=x, g=g)
    a = aunt(ctx, lf, 'happy', 'grin', dict(REACH, rsh=95 + 8 * math.sin(lf * 0.7)), x=ax)
    shake = 8 * math.sin(lf * 1.6) * amt
    stretch(ctx, k, 1, (a['front'][0] - 10 + shake, a['front'][1] - 30), KID['skin'], amt)
    if both:
        stretch(ctx, k, -1, (k['head'][0] - k['R'] * 1.5 - shake, k['head'][1] + k['R'] * 0.5), KID['skin'], amt)
    return k, a


# ------------------------------------------------------------------ set
def room(ctx, lf, door=0.0, inside=None):
    A.room(ctx, lf)
    party_banner(ctx, lf)
    closet(ctx, CLX, lf, door, inside)


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1330, 1330, 0.98)


def hook_scene(ctx, lf):
    room(ctx, lf)
    mom(ctx, lf, 'happy', 'grin', dict(lsh=150, lel=-40 + 10 * math.sin(lf * 0.5), rsh=60, rel=-90, head=4 * math.sin(lf * 0.6)), x=1790)
    k, a = kid_pinched(ctx, lf, 1130, 1390, 1.0)
    pinch_fx(ctx, k['head'][0] + k['R'] * 1.1, k['head'][1] + k['R'] * 0.2, lf, 0)
    sweat(ctx, k['head'][0] - k['R'] * 0.9, k['head'][1] - k['R'] * 0.4, lf, 0.8)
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
    label2(ctx, "\"LOOK AT THOSE...", "CHEEKS!!\"", WHITE, t, 140, col2=PINK, y=1440)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 BEHIND THE TREE
RUST2, PINCH2, FOUND2 = 30, 52, 70


def s2(ctx, f):
    c = f - 60   # 0..99
    cam_ = (420, 1330, 1.12 + 0.04 * c / 100)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [PINCH2], 6, 6), f, sy=H / 2 + 80)
    room(ctx, c)
    kx = 250
    if c < PINCH2:
        ax = lerp(900, 520, eio(clamp(c / 26)))
        kid(ctx, c, 'shock' if c >= RUST2 else 'normal', 'flat', dict(lsh=150, lel=-150, rsh=150, rel=-150, head=-6), x=kx, f_=-1)
        S132.little_tree(ctx, 160, c)
        sh = 10 * math.sin(c * 1.8) if c >= RUST2 else 0
        if sh:   # rustling branches
            for j in range(5):
                sparkle(ctx, 160 + 120 * math.sin(c * 0.7 + j), GND - 300 - 60 * j, 10, GREEN)
        aunt(ctx, c, 'smug' if c >= RUST2 else 'happy', 'smile', dict(lsh=14, lel=-10, rsh=95, rel=0, torso=-8 if c >= RUST2 else 0), x=ax + sh)
    else:
        S132.little_tree(ctx, 160 - 20, c)
        k, a = kid_pinched(ctx, c, 400, 660, spring(c, PINCH2, 8))
        pinch_fx(ctx, k['head'][0] + k['R'] * 1.1, k['head'][1] + k['R'] * 0.2, c, PINCH2)
    ctx.restore()
    if c >= FOUND2:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', lsh=150, lel=-60, head=4 * math.sin(c * 0.8)), c, FOUND2 + 2, x=820, y=600, r=100, ring=PURPLE)
    label(ctx, "#1: BEHIND THE TREE", 540, 340, 88, WHITE, 0.03, pop(c, 0, 4))
    if c < RUST2:
        label2(ctx, "\"Where's my...", "SWEETIE?\"", WHITE, pop(c, 3, 6), 112, col2=PINK, y=1430)
    elif c < PINCH2:
        label(ctx, "*rustle... rustle...*", 540, 1440, 112, GREEN, -0.03, pop(c, RUST2, RUST2 + 3))
    elif c < FOUND2:
        label(ctx, "*PINCH!*", 540, 1440, 180, RED, 0.03, pop(c, PINCH2, PINCH2 + 3))
    else:
        label(ctx, "\"FOUND YOU!!\"", 540, 1440, 150, PINK, -0.03, pop(c, FOUND2, FOUND2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: wide - #2 THE COAT PILE
DIVE3, SNIFF3, YANK3, PINCH3 = 4, 22, 44, 50


def s3(ctx, f):
    c = f - 160   # 0..89
    cam_ = (1900, 1250, 0.84 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [DIVE3 + 10, PINCH3], 6, 7), f)
    room(ctx, c)
    px, py = 2150, 1440
    if c < DIVE3 + 10:   # the kid's dive
        u = clamp((c - DIVE3) / 10)
        kid(ctx, c, 'closed', 'o', dict(lsh=170, lel=0, rsh=170, rel=0, torso=-40 * u), x=lerp(1700, px, u), g=GND - 260 * math.sin(math.pi * u))
        coat_pile(ctx, px, py, c, 0.0, 0.0, shoes=False)
    elif c < YANK3:
        coat_pile(ctx, px, py, c, 1.0, 0.0, shoes=True)
    else:
        u = spring(c, YANK3, 7)
        if c < PINCH3:
            kid(ctx, c, 'shock', 'o', dict(lsh=170, lel=-30, rsh=170, rel=-30), x=px - 40, g=GND - 160)
        else:
            k, a = kid_pinched(ctx, c, px - 40, px + 220, spring(c, PINCH3, 8), g=GND - 160)
            pinch_fx(ctx, k['head'][0], k['head'][1] - k['R'] * 0.8, c, PINCH3, PINK)
        coat_pile(ctx, px, py + 40, c, 0.0, min(1.0, u), shoes=False)
    if c < PINCH3:
        ax = lerp(1350, px + 220, eio(clamp((c - 8) / 30)))
        aunt(ctx, c, 'smug', 'smile', dict(lsh=14, lel=-10, rsh=100 if c >= SNIFF3 else 14, rel=0, head=-8 + (6 * math.sin(c * 0.9) if SNIFF3 <= c < YANK3 else 0)), x=ax)
    ctx.restore()
    label(ctx, "#2: THE COAT PILE", 540, 340, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < SNIFF3:
        label(ctx, "*FWUMP!*", 540, 1440, 170, GOLD, 0.03, pop(c, DIVE3 + 8, DIVE3 + 11))
    elif c < YANK3:
        label(ctx, "*sniff... sniff...*", 540, 1440, 120, WHITE, -0.02, pop(c, SNIFF3, SNIFF3 + 3))
    elif c < PINCH3 + 10:
        label(ctx, "*YANK!*", 540, 1440, 170, RED, 0.03, pop(c, YANK3, YANK3 + 3))
    else:
        label(ctx, "\"SO SQUISHY!!\"", 540, 1440, 140, PINK, -0.03, pop(c, PINCH3 + 10, PINCH3 + 13))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - #3 THE GIFT BOX
HAND4, LID4, PINCH4, ME4 = 22, 36, 50, 64


def s4(ctx, f):
    c = f - 250   # 0..89
    blurred_room(ctx, 300, 1400, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.04 * c / 90, 3, shake_at(c, [LID4, PINCH4], 6, 6), f)
    bx, by, bw, bh = 520, 1160, 820, 640
    if c >= LID4:   # kid pops up out of the box
        u = spring(c, LID4, 7)
        ky = lerp(1100, 760, u)
        kp = P(eye='shock' if c < PINCH4 else 'closed', mouth='o', head=4 * math.sin(c * 0.8), lsh=150, lel=-60, rsh=150, rel=-60)
        face(ctx, KID, kp, bx - 40, ky, 170, 0, 1)
    gift_box(ctx, bx, by, bw, bh, c, wig=1.0 if c < LID4 else 0.0)
    tag(ctx, bx - 120, by + 120, c)
    if c < LID4:
        box_lid(ctx, bx, by - bh / 2, bw, c, 0.04 * math.sin(c * 1.9))
    else:
        u = clamp((c - LID4) / 12)
        box_lid(ctx, lerp(bx, 1400, u), lerp(by - bh / 2, 260, u) + 400 * u * u, bw, c, 1.4 * u)
    if HAND4 <= c < LID4:   # giant hand grabs the bow
        u = spring(c, HAND4, 7)
        big_hand(ctx, lerp(1300, 620, u), lerp(260, 560, u), 1.0, -0.6, 0.0)
    if c >= PINCH4:   # hand pinches the cheek out to the right
        u = spring(c, PINCH4, 8)
        hx_, hy = bx - 40 + 170 * 0.55, lerp(1100, 760, spring(c, LID4, 7)) + 170 * 0.3
        tx = hx_ + 260 * u; ty = hy - 30 * u
        ctx.new_path(); ctx.move_to(hx_, hy - 60); ctx.curve_to(hx_ + 120, hy - 50, tx - 20, ty - 30, tx, ty)
        ctx.curve_to(tx - 20, ty + 30, hx_ + 120, hy + 50, hx_, hy + 60); ctx.close_path(); fl(ctx, KID['skin'], 6)
        ellipse(ctx, lerp(hx_, tx, 0.7), lerp(hy, ty, 0.7), 34, 24); setc(ctx, (1.0, 0.45, 0.5, 0.75)); ctx.fill()
        big_hand(ctx, tx + 200, ty - 20, 0.75, -0.15, 1.0)
        pinch_fx(ctx, tx, ty - 120, c, PINCH4)
    ctx.restore()
    if c >= ME4:
        life.react_bubble(ctx, MOM, P(eye='happy', mouth='grin', lsh=150, lel=-60, head=4 * math.sin(c * 0.8)), c, ME4 + 2, x=200, y=620, r=100, ring=PURPLE)
    label(ctx, "#3: THE GIFT BOX", 540, 340, 96, WHITE, 0.03, pop(c, 0, 4))
    if c < LID4:
        label(ctx, "*wiggle... wiggle...*", 540, 1520, 108, WHITE, -0.03, pop(c, 4, 7))
    elif c < PINCH4:
        label(ctx, "*FWIP!*", 540, 1520, 170, GOLD, 0.03, pop(c, LID4, LID4 + 3))
    elif c < ME4:
        label(ctx, "*PINCH!*", 540, 1520, 170, RED, -0.03, pop(c, PINCH4, PINCH4 + 3))
    else:
        label(ctx, "\"A PRESENT for ME?!\"", 540, 1520, 112, PINK, 0.03, pop(c, ME4, ME4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up - kid loses it
SHOUT5 = 8


def s5(ctx, f):
    c = f - 340   # 0..69
    blurred_room(ctx, 1300, 1300, 1.7, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 70, 0, shake_at(c, [SHOUT5], 8, 10), f)
    sh = c >= SHOUT5
    hd = (5 * math.sin(c * 1.4) if sh else 0)
    face(ctx, KID, P(eye='glare' if sh else 'normal', mouth='shout' if sh else 'flat', head=hd, lsh=20, lel=-20, rsh=20, rel=-20), 540, 960, 200, 0, 1)
    for sx in (-1, 1):   # two red, puffy, pinched cheeks
        pul = 1 + 0.06 * math.sin(c * 0.9 + sx)
        ellipse(ctx, 540 + sx * 128, 960 + 70, 62 * pul, 46 * pul); setc(ctx, (1.0, 0.35, 0.42, 0.65)); ctx.fill()
        for j in range(3):
            ctx.move_to(540 + sx * 128 - 30 + 20 * j, 960 + 50); ctx.line_to(540 + sx * 128 - 42 + 20 * j, 960 + 92)
        setc(ctx, (0.85, 0.15, 0.25, 0.7)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
    if c < SHOUT5:
        label(ctx, "*throb... throb...*", 540, 1460, 110, WHITE, 0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"WHY... ALWAYS...", "ME?!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 132, col2=RED, y=1440)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - the closet (twist)
TIP6, OPEN6, SHH6, CARD6 = 2, 34, 46, 62


def dad_inside(c, x0=CLX, fin=0.0):
    def draw_(ctx):
        d = dad(ctx, c, 'shock' if c < SHH6 else 'glare', 'o' if c < SHH6 else 'flat',
                dict(rsh=150 if c >= SHH6 else 60, rel=-150 if c >= SHH6 else -80, lsh=60, lel=-100, head=-4 + 2 * math.sin(c * 0.7)),
                x=x0 + 40, f_=-1, g=FLOORY + 10, k=1.0)
        if c >= SHH6:   # finger on lips
            hx_, hy = d['head']; R = d['R']
            rect_r(ctx, hx_ - R * 0.05, hy + R * 0.15, R * 0.16, R * 0.5, R * 0.08); fl(ctx, DADC['skin'], 4)
        # plate of cookies
        ellipse(ctx, d['back'][0], d['back'][1] - 10, 70, 18); fl(ctx, WHITE, 4)
        for j in range(3):
            ellipse(ctx, d['back'][0] - 34 + 34 * j, d['back'][1] - 26, 22, 14); fl(ctx, A.TAN, 3)
    return draw_


def s6(ctx, f):
    c = f - 410   # 0..109
    cam_ = (2300, 1260, 0.9 + 0.1 * eio(clamp((c - OPEN6) / 20)))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [OPEN6], 4, 5), f)
    op = spring(c, OPEN6, 6) if c >= OPEN6 else 0.0
    room(ctx, c, op, dad_inside(c) if c >= OPEN6 else None)
    kx = lerp(1850, CLX - 330, eio(clamp((c - TIP6) / 30)))
    tip = 14 * abs(math.sin(c * 0.5)) if c < 32 else 0
    kid(ctx, c, 'shock' if c >= OPEN6 + 2 else 'smug', 'o' if c >= OPEN6 + 2 else 'flat',
        dict(rsh=150, rel=-40, lsh=150, lel=-150, head=-6) if c < OPEN6 else dict(lsh=30, lel=-60, rsh=30, rel=-60),
        x=kx, g=GND - tip)
    ctx.restore()
    if c >= CARD6:
        card(ctx, 'p2', c, CARD6)
    if c < OPEN6:
        label(ctx, "*tiptoe... tiptoe...*", 540, 1440, 112, WHITE, -0.03, pop(c, TIP6, TIP6 + 3))
    elif c < SHH6:
        label(ctx, "*creeeak...*", 540, 1440, 140, GOLD, 0.03, pop(c, OPEN6, OPEN6 + 3))
    else:
        label(ctx, "DAD: \"SHHHH!!\"", 540, 1440, 140, GREEN, -0.03, pop(c, SHH6, SHH6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - the Aunt finds Dad
LEAN7, PINCH7, CLUB7 = 4, 34, 60


def s7(ctx, f):
    c = f - 520   # 0..94
    cam_ = (2560, 1260, 1.08 + 0.03 * c / 95)
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [PINCH7], 7, 7), f, sy=H / 2 + 40)
    pin = c >= PINCH7

    def inside(ctx):
        d = dad(ctx, c, 'closed' if pin else 'shock', 'shout' if pin else 'o',
                dict(lsh=150, lel=-60, rsh=60, rel=-80, head=6 * math.sin(c * 1.2) if pin else 0), x=CLX + 40, f_=1, g=FLOORY + 10, k=1.0)
        kid(ctx, c, 'smug' if c >= CLUB7 else 'shock', 'smile' if c >= CLUB7 else 'o', dict(lsh=60, lel=-120, rsh=60, rel=-120), x=CLX - 110, f_=1, g=FLOORY + 10)
        inside.d = d
    room(ctx, c, 1.0, inside)
    d = inside.d
    ax = lerp(3300, CLX + 300, eio(clamp((c - LEAN7) / 12)))
    a = aunt(ctx, c, 'happy', 'grin', dict(REACH, torso=-22), x=ax, g=GND + 20)
    if pin:
        stretch(ctx, d, 1, (a['front'][0] - 10 + 8 * math.sin(c * 1.6), a['front'][1] - 30), DADC['skin'], spring(c, PINCH7, 8))
        pinch_fx(ctx, d['head'][0] + d['R'] * 1.3, d['head'][1], c, PINCH7)
    ctx.restore()
    card(ctx, 'p2', 100, 0)
    if c < PINCH7:
        label2(ctx, "\"There's my baby", "BROTHER!!\"", WHITE, pop(c, LEAN7 + 4, LEAN7 + 7), 120, col2=PINK, y=1430)
    elif c < CLUB7:
        label(ctx, "*PINCH!*", 540, 1440, 180, RED, 0.03, pop(c, PINCH7, PINCH7 + 3))
    else:
        label(ctx, "\"Welcome to the CLUB.\"", 540, 1440, 112, ORANGE, -0.03, pop(c, CLUB7, CLUB7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (160, s3), (250, s4), (340, s5), (410, s6), (520, s7), (615, s_loop)]
CUTS = [60, 160, 250, 340, 410, 520, 615]
FG = (s1, s3, s6, s_loop)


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
    elif sys.argv[1] == 'chunk':   # chunk <out.mp4> <f0> <f1>  (video only, for parallel rendering)
        f0, f1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                              "-pix_fmt", "yuv420p", "-g", "30", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/cheek_pinch_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
