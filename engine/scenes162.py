"""'HAIRCUT AT HOME'. Original, general-audience comedy short, 22s (NEW set: cosy winter bathroom).
Shape (06:00 UTC slot winner, 14 days: 'He refused EVERY Brussels sprout... until Mom said they were DAD'S' 2709;
02:00: 'Mom said NO... asked DAD' 1314): kid refuses 3x, escalating -> ONE sentence from the other parent flips
him instantly -> twist: that parent is secretly in the same boat -> loop.
Hook:   medium: bathroom, the kid with a huge shaggy mop clutching his head, shouting; Mom with snipping scissors +
        comb; Dad in a red beanie sipping coffee. "NOT... MY... HAIR!!" + 'HAIRCUT AT HOME:'
Beat 1: low-angle Dutch: #1 THE CAPE "Sit... STILL." -> *wriggle wriggle* -> *ZOOM!* the cape drops empty (Dad bubble)
Beat 2: macro insert: #2 THE LOLLIPOP "A lollipop... if you SIT?" -> *SNATCH!* -> "...THANKS!" (Mom bubble)
Beat 3: wide: #3 THE TIPTOE Mom sneaks up *tiptoe...* -> *ZING!* -> *ZOOM!* -> *SNIP!*
Insert: macro: the scissors hold ONE single hair. "...ONE. HAIR." (kid bubble smug)
Close-up (the one face shot): Mom "ONE. LITTLE. TRIM!!" (shout)
Wide:   Dad: "Fine. No haircut." -> holds up a photo of teen Dad with a GIANT poof "You'll look like... ME at 14."
        -> *ZOOM!* the kid on the stool, cape on: "CUT. IT." -> *SNIP SNIP SNIP!* whirlwind -> neat *ding!*
Medium: Mom looks at the photo... at Dad's beanie -> *YANK!* -> the SAME giant poof springs out *BOING!*
        PLOT TWIST: DAD STILL HAS IT. Mom snips, Dad clutches his head "NOT... MY... HAIR!!" -> hook loop."""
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
TEAL = hx('2fbfb0'); STEEL = hx('c9d0dc'); WOOD = hx('c9874a')
KID = dict(A.KID, shirt=hx('ff8a1f'))                     # orange tee
DADC = dict(A.DADC, shirt=hx('3d7bff'))                   # blue sweater
MOM = dict(A.MOM, shirt=hx('ff5fa8'))                     # pink sweater
MOPC = hx('6b3f22')                                       # the kid's shaggy brown mop
POOFC = hx('3a2618')                                      # Dad's giant poof
N = 660
KD, KK, KM = 1.08, 0.9, 1.04
KIDX, MOMX, DADX, STOOLX = 1040, 1385, 1735, 1150

CAPS = {'p1': [[("HAIRCUT", OUT)], [("AT ", OUT), ("HOME:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD STILL ", OUT), ("HAS IT.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def scissors(ctx, x, y, a=0.0, s=1.0, op=0.3):
    """pivot at (x, y), blades along angle a, open by op radians"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.save(); ctx.rotate(sd * op / 2)
        poly(ctx, [(0, -9), (170, -2 * sd - 2), (170, 2), (0, 9)]); fl(ctx, STEEL, 4)
        ctx.new_path(); ctx.move_to(10, -3); ctx.line_to(150, -1); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()
        ctx.save(); ctx.rotate(-sd * op / 2)
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(-50, sd * 22); setc(ctx, INK); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(-50, sd * 22); setc(ctx, RED if sd > 0 else PINK); ctx.set_line_width(10); ctx.stroke()
        ctx.new_path(); ctx.arc(-74, sd * 34, 27, 0, 7); setc(ctx, INK); ctx.set_line_width(18); ctx.stroke()
        ctx.new_path(); ctx.arc(-74, sd * 34, 27, 0, 7); setc(ctx, RED if sd > 0 else PINK); ctx.set_line_width(11); ctx.stroke()
        ctx.restore()
    ellipse(ctx, 0, 0, 9, 9); fl(ctx, GOLD, 3)
    ctx.restore()


def comb(ctx, x, y, a=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -70, -16, 140, 22, 8); fl(ctx, TEAL, 4)
    for j in range(14):
        ctx.rectangle(-64 + j * 9.6, 4, 5, 22)
    setc(ctx, INK); ctx.fill()
    ctx.restore()


def lollipop(ctx, x, y, s=1.0, a=0.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -8, 0, 16, 220, 8); fl(ctx, WHITE, 4)
    ellipse(ctx, 0, -90, 100, 100); fl(ctx, hx('ffd0e6'), 6)
    ctx.new_path()
    for j in range(240):
        t = j / 240 * 6 * math.pi
        r = 92 * j / 240
        ctx.line_to(r * math.cos(t + lf * 0.08), -90 + r * math.sin(t + lf * 0.08))
    setc(ctx, RED); ctx.set_line_width(14); ctx.stroke()
    ellipse(ctx, -40, -130, 26, 14, -0.5); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()
    sparkle(ctx, x + 90 * s, y - 190 * s, 20 + 6 * math.sin(lf * 0.6), WHITE)


def stool(ctx, x, g=GND, top=None):
    """little red bathroom step-stool, (x, g) = floor centre"""
    ty = g - 170 if top is None else top
    for sx in (-1, 1):
        poly(ctx, [(x + sx * 70, ty + 10), (x + sx * 95, g), (x + sx * 75, g), (x + sx * 52, ty + 10)]); fl(ctx, hx('e8364f'), 4)
    rect_r(ctx, x - 110, ty - 10, 220, 34, 14); fl(ctx, RED, 5)
    ellipse(ctx, x - 40, ty, 40, 6); setc(ctx, (1, 1, 1, 0.5)); ctx.fill()


def tuft(ctx, x, y, s=1.0, a=0.0, col=MOPC):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-22, 6); ctx.curve_to(-14, -16, 8, -18, 24, -4); ctx.curve_to(8, -6, -6, 0, -22, 6)
    ctx.close_path(); fl(ctx, col, 3)
    ctx.restore()


def floor_tufts(ctx, n, x=STOOLX):
    rnd = random.Random(62)
    for j in range(n):
        tuft(ctx, x + rnd.uniform(-200, 200), GND + rnd.uniform(-10, 50), rnd.uniform(0.9, 1.4), rnd.uniform(-1, 1))


def mop(ctx, d, lf, amt=1.0):
    """big shaggy brown mop over the kid's head (amt 0 = neat)"""
    if amt <= 0:
        return
    hx_, hy = d['head']; R = d['R'] * (0.8 + 0.2 * amt)
    sw = 0.08 * R * math.sin(lf * 0.35)
    for j in range(9):
        a = math.pi * (1.05 + 0.9 * j / 8)
        ellipse(ctx, hx_ + math.cos(a) * R * 1.0 + sw, hy - R * 0.2 + math.sin(a) * R * 1.0, R * 0.48, R * 0.44); fl(ctx, MOPC, 5)
    ellipse(ctx, hx_ + sw, hy - R * 0.85, R * 1.05, R * 0.55); fl(ctx, MOPC, 5)
    # fringe strands over the forehead
    for j in range(7):
        fx = hx_ - R * 0.85 + j * R * 0.28 + sw * 1.4
        poly(ctx, [(fx - R * 0.18, hy - R * 0.62), (fx + R * 0.18, hy - R * 0.62), (fx + 0.06 * R * math.sin(lf * 0.4 + j), hy - R * 0.22)])
        fl(ctx, MOPC, 4)
    # side shags
    for sx in (-1, 1):
        poly(ctx, [(hx_ + sx * R * 0.9, hy - R * 0.6), (hx_ + sx * R * 1.32, hy - R * 0.4), (hx_ + sx * R * 1.12, hy + R * 0.25)])
        fl(ctx, MOPC, 4)
    ctx.new_path(); ctx.move_to(hx_ - R * 0.6, hy - R * 1.1); ctx.curve_to(hx_ - R * 0.2, hy - R * 1.3, hx_ + R * 0.3, hy - R * 1.3, hx_ + R * 0.6, hy - R * 1.05)
    setc(ctx, light(MOPC, 0.35)); ctx.set_line_width(R * 0.08); ctx.stroke()


def poof(ctx, x, y, R, lf, u=1.0):
    """GIANT retro poof hairdo centred above a head of radius R at (x, y); u = spring scale"""
    if u <= 0:
        return
    s = R * u
    blobs = [(-1.0, -0.55, 0.62), (1.0, -0.55, 0.62), (-0.7, -1.25, 0.72), (0.7, -1.25, 0.72), (0, -1.6, 0.8),
             (-1.25, -0.05, 0.45), (1.25, -0.05, 0.45), (0, -1.0, 0.9)]
    for bx, by, br in blobs:
        ellipse(ctx, x + bx * s * 1.05 + 0.04 * s * math.sin(lf * 0.5 + bx), y + by * s, br * s, br * s); fl(ctx, POOFC, 5)
    for bx, by in ((-0.6, -1.5), (0.3, -1.85), (0.8, -1.1)):
        ctx.new_path(); ctx.arc(x + bx * s, y + by * s, s * 0.22, math.pi * 1.05, math.pi * 1.7)
        setc(ctx, light(POOFC, 0.4)); ctx.set_line_width(s * 0.07); ctx.stroke()


def beanie(ctx, x, y, R, a=0.0):
    """red knit beanie on a head at (x, y), radius R"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.new_path(); ctx.move_to(-R * 1.08, -R * 0.3); ctx.curve_to(-R * 1.1, -R * 1.45, R * 1.1, -R * 1.45, R * 1.08, -R * 0.3)
    ctx.close_path(); fl(ctx, RED, 5)
    for j in range(5):
        xx = -R * 0.6 + j * R * 0.3
        ctx.move_to(xx, -R * 0.45); ctx.line_to(xx * 0.9, -R * 1.05)
    setc(ctx, hx('c41f3d')); ctx.set_line_width(R * 0.05); ctx.stroke()
    rect_r(ctx, -R * 1.14, -R * 0.52, R * 2.28, R * 0.34, R * 0.14); fl(ctx, WHITE, 5)
    ellipse(ctx, 0, -R * 1.42, R * 0.26, R * 0.26); fl(ctx, WHITE, 4)
    ctx.restore()


def cape(ctx, d, lf, g=GND, jig=0.0):
    hx_, hy = d['head']; R = d['R']
    ny = hy + R * 0.9
    j = jig * 14 * math.sin(lf * 2.1)
    ctx.new_path(); ctx.move_to(hx_ - R * 0.55, ny); ctx.line_to(hx_ + R * 0.55, ny)
    ctx.curve_to(hx_ + R * 1.2 + j, ny + 80, hx_ + R * 1.7 + j, g - 160, hx_ + R * 1.7 - j, g - 70)
    for k in range(6):
        xx = hx_ + R * 1.7 - k * R * 3.4 / 6
        ctx.line_to(xx - R * 0.28, g - 50 + (k % 2) * 16 + j * 0.3)
    ctx.line_to(hx_ - R * 1.7 + j, g - 70)
    ctx.curve_to(hx_ - R * 1.7 - j, g - 160, hx_ - R * 1.2 - j, ny + 80, hx_ - R * 0.55, ny); ctx.close_path()
    fl(ctx, CYAN, 6)
    for k in range(-2, 3):
        ctx.move_to(hx_ + k * R * 0.35, ny + 30); ctx.line_to(hx_ + k * R * 0.75 + j * 0.5, g - 70)
    setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(10); ctx.stroke()
    rect_r(ctx, hx_ - R * 0.6, ny - 12, R * 1.2, 26, 10); fl(ctx, WHITE, 4)


def limp_cape(ctx, x, g, u=1.0):
    """empty cape crumpled on the floor"""
    hh = lerp(260, 40, u)
    ctx.new_path(); ctx.move_to(x - 150, g); ctx.curve_to(x - 140, g - hh, x + 140, g - hh, x + 150, g); ctx.close_path(); fl(ctx, CYAN, 6)
    for k in (-1, 0, 1):
        ctx.move_to(x + 60 * k, g - hh * 0.6); ctx.line_to(x + 90 * k, g - 6)
    setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(8); ctx.stroke()


def mug(ctx, x, y, s=1.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(34, 0, 22, -1.4, 1.4); setc(ctx, INK); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.arc(34, 0, 22, -1.4, 1.4); setc(ctx, GOLD); ctx.set_line_width(8); ctx.stroke()
    rect_r(ctx, -30, -40, 64, 80, 12); fl(ctx, GOLD, 4)
    ellipse(ctx, 2, -40, 32, 8); fl(ctx, hx('6b3a1f'), 3)
    for j in range(2):
        ph = (lf * 0.04 + j * 0.5) % 1
        ctx.new_path(); ctx.move_to(-6 + 18 * j, -54 - 60 * ph); ctx.curve_to(-18 + 18 * j, -70 - 60 * ph, 6 + 18 * j, -86 - 60 * ph, -6 + 18 * j, -100 - 60 * ph)
        setc(ctx, (1, 1, 1, 0.6 * (1 - ph))); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def photo(ctx, x, y, s=1.0, lf=0, a=0.0):
    """framed photo of teen Dad with a GIANT poof, (x, y) = centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -170, -210, 340, 420, 16); fl(ctx, WOOD, 7)
    ctx.save(); rect_r(ctx, -136, -176, 272, 300, 8); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, -176, 0, 124, [(0, hx('8fd0ff')), (1, hx('ffd9f0'))])); ctx.paint()
    for j in range(5):   # retro laser backdrop
        ctx.move_to(-136 + 70 * j, 124); ctx.line_to(-60 + 40 * j, -176)
    setc(ctx, (1, 1, 1, 0.5)); ctx.set_line_width(6); ctx.stroke()
    face(ctx, DADC, P(eye='happy', mouth='grin'), 0, 40, 62, 0, 1)
    poof(ctx, 0, 40 - 30, 62, lf, 1.0)
    ctx.restore()
    rect_r(ctx, -136, -176, 272, 300, 8); ink(ctx, 5); ctx.stroke()
    text(ctx, "ME, AGE 14", 0, 172, 40, GOLD, ow=7)
    ctx.restore()
    sparkle(ctx, x + 150 * s, y - 200 * s, 18 + 5 * math.sin(lf * 0.7), WHITE)


def whirl(ctx, x, y, lf, a=1.0):
    """haircut whirlwind: spinning arcs + flying tufts"""
    for j in range(4):
        r = 120 + 60 * j
        st = lf * 0.5 + j * 1.3
        ctx.new_path(); ctx.arc(x, y, r, st, st + 2.2); setc(ctx, (1, 1, 1, 0.8 * a)); ctx.set_line_width(12 - 2 * j); ctx.stroke()
    rnd = random.Random(int(lf))
    for k in range(10):
        ang = rnd.uniform(0, 7); rr = rnd.uniform(80, 320)
        tuft(ctx, x + rr * math.cos(ang), y + rr * math.sin(ang), 1.3, ang)


# ------------------------------------------------------------------ set: cosy winter bathroom
def tub(ctx, lf):
    # shower curtain rod + bunched curtain (sways = background life)
    rect_r(ctx, 60, 470, 900, 18, 8); fl(ctx, STEEL, 4)
    sw = 14 * math.sin(lf * 0.06)
    ctx.new_path(); ctx.move_to(90, 486); ctx.line_to(330, 486)
    ctx.curve_to(300 + sw, 800, 360 + sw, 1050, 330 + sw * 1.4, 1290); ctx.line_to(100 + sw * 1.4, 1290)
    ctx.curve_to(80 + sw, 1000, 110, 760, 90, 486); ctx.close_path(); fl(ctx, hx('ffd0e6'), 6)
    for j in range(4):
        ctx.move_to(130 + 55 * j, 500); ctx.curve_to(120 + 55 * j + sw, 800, 140 + 55 * j + sw, 1050, 130 + 55 * j + sw * 1.3, 1280)
    setc(ctx, hx('ff9ec8')); ctx.set_line_width(4); ctx.stroke()
    rnd = random.Random(3)
    for k in range(22):
        yy = rnd.uniform(520, 1260); xx = rnd.uniform(110, 320) + sw * (yy - 486) / 800
        ellipse(ctx, xx, yy, 10, 10); setc(ctx, hx('ff5fa8')); ctx.fill()
    for j in range(5):
        ctx.new_path(); ctx.arc(110 + 50 * j, 478, 14, 0, 7); ink(ctx, 4); ctx.stroke()
    # tub
    for sx in (240, 820):
        ellipse(ctx, sx, GND - 20, 34, 22); fl(ctx, GOLD, 4)
    rect_r(ctx, 120, 1250, 820, 320, 90); fl(ctx, WHITE, 7)
    rect_r(ctx, 100, 1230, 860, 50, 25); fl(ctx, WHITE, 6)
    ctx.new_path(); ctx.move_to(170, 1330); ctx.curve_to(400, 1360, 700, 1360, 890, 1330); setc(ctx, hx('d7f3ff')); ctx.set_line_width(10); ctx.stroke()
    # bubbles above the rim
    for j, (bx, br) in enumerate(((220, 52), (300, 70), (400, 58), (500, 76), (610, 60), (720, 70), (820, 50))):
        by = 1218 - 0.4 * br + 6 * math.sin(lf * 0.08 + j)
        ellipse(ctx, bx, by, br, br * 0.8); fl(ctx, hx('f4fbff'), 4)
        ellipse(ctx, bx - br * 0.3, by - br * 0.3, br * 0.2, br * 0.14); setc(ctx, (0.6, 0.85, 1, 0.8)); ctx.fill()
    for k in range(4):   # rising soap bubbles
        ph = (lf * 0.012 + k * 0.25) % 1
        bx = 330 + 160 * k + 20 * math.sin(lf * 0.1 + k); by = 1150 - 520 * ph
        ellipse(ctx, bx, by, 16, 16); setc(ctx, (1, 1, 1, 0.75 * (1 - ph))); ctx.set_line_width(4); ctx.stroke()
    # rubber duck on the rim
    dx, dy = 760, 1196 + 4 * math.sin(lf * 0.1)
    ellipse(ctx, dx, dy, 52, 36); fl(ctx, hx('ffd23f'), 5)
    ellipse(ctx, dx + 30, dy - 44, 30, 28); fl(ctx, hx('ffd23f'), 5)
    poly(ctx, [(dx + 56, dy - 46), (dx + 82, dy - 38), (dx + 56, dy - 32)]); fl(ctx, ORANGE, 3)
    ellipse(ctx, dx + 38, dy - 52, 5, 6); setc(ctx, INK); ctx.fill()


def sink(ctx, x, lf):
    # mirror
    ellipse(ctx, x, 840, 210, 260); fl(ctx, GOLD, 8)
    ctx.save(); ellipse(ctx, x, 840, 182, 232); ctx.clip()
    ctx.set_source(vgrad(ctx, 0, 600, 0, 1080, [(0, hx('e8fbff')), (1, hx('b9e4f5'))])); ctx.paint()
    for j in range(2):
        ctx.move_to(x - 120 + 80 * j, 700); ctx.line_to(x - 40 + 80 * j, 620)
    setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    ellipse(ctx, x, 840, 182, 232); ink(ctx, 5); ctx.stroke()
    # pedestal + basin
    poly(ctx, [(x - 60, 1220), (x + 60, 1220), (x + 80, GND - 10), (x - 80, GND - 10)]); fl(ctx, WHITE, 6)
    ctx.new_path(); ctx.move_to(x - 200, 1130); ctx.line_to(x + 200, 1130); ctx.curve_to(x + 190, 1250, x - 190, 1250, x - 200, 1130)
    ctx.close_path(); fl(ctx, WHITE, 6)
    rect_r(ctx, x - 210, 1110, 420, 34, 16); fl(ctx, WHITE, 5)
    rect_r(ctx, x - 14, 1070, 28, 50, 8); fl(ctx, STEEL, 4)
    rect_r(ctx, x - 14, 1070, 70, 20, 8); fl(ctx, STEEL, 4)
    # drip (life)
    ph = (lf % 40) / 40
    ellipse(ctx, x + 50, 1096 + 40 * ph, 5, 7); setc(ctx, (0.5, 0.8, 1, 1 - ph)); ctx.fill()
    # cup with toothbrushes + soap
    rect_r(ctx, x - 170, 1030, 60, 84, 12); fl(ctx, MINT, 4)
    for j, col in enumerate((RED, BLUE, GOLD)):
        ctx.move_to(x - 160 + 18 * j, 1030); ctx.line_to(x - 172 + 22 * j, 960)
        setc(ctx, INK); ctx.set_line_width(12); ctx.stroke()
        ctx.move_to(x - 160 + 18 * j, 1030); ctx.line_to(x - 172 + 22 * j, 960); setc(ctx, col); ctx.set_line_width(7); ctx.stroke()
    ellipse(ctx, x + 140, 1100, 44, 22); fl(ctx, hx('c7a2ff'), 4)


def bathroom(ctx, lf, tufts=0, stool_on=True):
    # tiled wall
    ctx.set_source(vgrad(ctx, 0, 0, 0, FLOORY, [(0, hx('c9f1e8')), (1, hx('a9e6da'))]))
    ctx.rectangle(-2000, -2000, 6000, FLOORY + 2000); ctx.fill()
    for j in range(-20, 50):
        ctx.move_to(j * 120, -2000); ctx.line_to(j * 120, FLOORY)
    for j in range(-20, 14):
        ctx.move_to(-2000, j * 120); ctx.line_to(4000, j * 120)
    setc(ctx, hx('b7e3d9')); ctx.set_line_width(4); ctx.stroke()
    # white wainscot tiles + pink trim
    ctx.rectangle(-2000, FLOORY - 420, 6000, 420); setc(ctx, hx('fbfdff')); ctx.fill()
    for j in range(-30, 70):
        ctx.move_to(j * 70, FLOORY - 420); ctx.line_to(j * 70, FLOORY)
    for j in range(6):
        ctx.move_to(-2000, FLOORY - 420 + 70 * j); ctx.line_to(4000, FLOORY - 420 + 70 * j)
    setc(ctx, hx('dbe8f0')); ctx.set_line_width(3); ctx.stroke()
    rect_r(ctx, -2000, FLOORY - 440, 6000, 30, 6); fl(ctx, PINK, 5)
    # checker floor
    ctx.rectangle(-2000, FLOORY, 6000, 2000); setc(ctx, hx('fff6e6')); ctx.fill()
    for r_ in range(10):
        for c_ in range(-12, 34):
            if (r_ + c_) % 2 == 0:
                y0 = FLOORY + r_ * 70; y1 = y0 + 70
                x0 = c_ * 110 + (c_ * 110 - 1150) * r_ * 0.08; x1 = (c_ + 1) * 110 + ((c_ + 1) * 110 - 1150) * r_ * 0.08
                x2 = (c_ + 1) * 110 + ((c_ + 1) * 110 - 1150) * (r_ + 1) * 0.08; x3 = c_ * 110 + (c_ * 110 - 1150) * (r_ + 1) * 0.08
                poly(ctx, [(x0, y0), (x1, y0), (x2, y1), (x3, y1)])
    setc(ctx, hx('9fd8f2')); ctx.fill()
    ctx.rectangle(-2000, FLOORY - 22, 6000, 26); fl(ctx, hx('fffaf0'), 4)
    # snowy window + warm light patch on the floor
    S132.window(ctx, 1150, 760, lf)
    life.light_shaft(ctx, [(990, FLOORY + 10), (1310, FLOORY + 10), (1520, FLOORY + 330), (1080, FLOORY + 330)], 0.2)
    # little framed duck picture + string lights
    rect_r(ctx, 640, 620, 150, 180, 10); fl(ctx, WOOD, 5)
    rect_r(ctx, 660, 640, 110, 140, 6); setc(ctx, hx('fff1dc')); ctx.fill()
    ellipse(ctx, 712, 740, 34, 22); fl(ctx, hx('ffd23f'), 3); ellipse(ctx, 732, 712, 18, 16); fl(ctx, hx('ffd23f'), 3)
    for j in range(16):
        t = j / 15
        bx = 560 + 1300 * t; by = 330 + 60 * math.sin(math.pi * t)
        on = 0.55 + 0.45 * math.sin(lf * 0.2 + j * 1.7)
        ellipse(ctx, bx, by, 12, 16); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)
        ellipse(ctx, bx, by, 26, 26); setc(ctx, (1, 1, 0.7, 0.18 * on)); ctx.fill()
    ctx.new_path()
    for j in range(60):
        t = j / 59; ctx.line_to(560 + 1300 * t, 318 + 60 * math.sin(math.pi * t))
    ink(ctx, 3); ctx.stroke()
    tub(ctx, lf)
    sink(ctx, 1700, lf)
    # towel rail + striped towel, shelf with a plant + bottles
    rect_r(ctx, 1990, 960, 300, 16, 8); fl(ctx, STEEL, 4)
    rect_r(ctx, 2030, 966, 220, 330, 16); fl(ctx, hx('ffe08a'), 6)
    for j in range(4):
        ctx.rectangle(2030, 1010 + 70 * j, 220, 24)
    setc(ctx, ORANGE); ctx.fill()
    rect_r(ctx, 1990, 700, 320, 24, 8); fl(ctx, WOOD, 5)
    rect_r(ctx, 2010, 630, 54, 70, 12); fl(ctx, PINK, 4); rect_r(ctx, 2076, 600, 44, 100, 10); fl(ctx, CYAN, 4)
    rect_r(ctx, 2190, 640, 80, 60, 10); fl(ctx, hx('ff9e6b'), 4)
    for j in range(5):
        a = -math.pi / 2 + (j - 2) * 0.45 + 0.05 * math.sin(lf * 0.07 + j)
        ellipse(ctx, 2230 + 50 * math.cos(a), 630 + 50 * math.sin(a), 18, 34, a + math.pi / 2); fl(ctx, GREEN, 3)
    # laundry hamper
    rect_r(ctx, 2280, GND - 260, 200, 260, 26); fl(ctx, hx('e0c08a'), 6)
    for j in range(5):
        ctx.move_to(2290, GND - 230 + 45 * j); ctx.line_to(2470, GND - 230 + 45 * j)
    setc(ctx, hx('c49a5a')); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, 2340, GND - 262, 60, 24); fl(ctx, hx('ff5fa8'), 4)
    # bath mat
    ellipse(ctx, STOOLX, GND + 40, 360, 64); fl(ctx, hx('b8a2ff'), 6)
    ellipse(ctx, STOOLX, GND + 40, 280, 44); setc(ctx, hx('d6c8ff')); ctx.fill()
    if stool_on:
        stool(ctx, STOOLX + 230, GND + 10)
    floor_tufts(ctx, tufts)


def blurred_set(ctx, cx, cy, z, lf, tufts=0):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); bathroom(t, lf, tufts)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def fg_props(c):
    # out-of-focus foreground: towel stack + plant left, wicker basket right
    rect_r(c, 60, 1560, 300, 700, 40); c.set_source_rgba(1.0, 0.62, 0.42, 1); c.fill()
    for j in range(6):
        a = -math.pi / 2 + (j - 2.5) * 0.4
        c.save(); c.translate(210 + 160 * math.cos(a), 1560 + 160 * math.sin(a)); c.rotate(a + math.pi / 2)
        c.scale(1, 2.4); c.arc(0, 0, 40, 0, 7); c.restore()
        c.set_source_rgba(0.2, 0.66, 0.4, 1); c.fill()
    rect_r(c, 1640, 2000, 420, 260, 50); c.set_source_rgba(0.88, 0.75, 0.54, 1); c.fill()


# ------------------------------------------------------------------ people
def person(ctx, ch, k, x, lf, seed, eye, mouth, p=None, f_=1, g=GND):
    br = breathe(lf, seed)
    q = dict(eye=blink(eye, lf, seed), mouth=mouth, torso=br['torso'], head=br['head'], lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return A.stand(ctx, ch, x, k, P(**q), f_, g)


CLUTCH = dict(rsh=150, rel=-150, lsh=150, lel=-150)


def kid(ctx, lf, eye='normal', mouth='flat', p=None, x=KIDX, f_=1, g=GND, hair=1.0):
    d = person(ctx, KID, KK, x, lf, 2, eye, mouth, p, f_, g)
    mop(ctx, d, lf, hair)
    return d


def mom(ctx, lf, eye='smug', mouth='grin', p=None, x=MOMX, f_=-1, g=GND, snip=True):
    d = person(ctx, MOM, KM, x, lf, 4, eye, mouth, p, f_, g)
    if snip:
        op = 0.15 + 0.35 * abs(math.sin(lf * 0.5))
        scissors(ctx, d['front'][0], d['front'][1], -math.pi / 2 + 0.4 * f_, 0.55, op)
    return d


def dad(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=-1, g=GND, hat=True, poof_u=0.0):
    d = person(ctx, DADC, KD, x, lf, 1, eye, mouth, p, f_, g)
    hx_, hy = d['head']; R = d['R']
    if poof_u > 0:
        poof(ctx, hx_, hy - R * 0.1, R, lf, poof_u)
    if hat:
        beanie(ctx, hx_, hy, R, 0.03 * math.sin(lf * 0.2))
    return d


def sip_dad(ctx, lf, x=DADX, eye='happy', mouth='smile'):
    u = 0.5 + 0.5 * math.sin(lf * 0.12)
    d = dad(ctx, lf, eye, mouth, dict(rsh=lerp(40, 85, u), rel=lerp(-100, -125, u), head=-3), x=x)
    mug(ctx, d['front'][0] - 18, d['front'][1] - 14, 0.75, lf)
    return d


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1420, 1310, 0.98)


def hook_scene(ctx, lf):
    bathroom(ctx, lf)
    sip_dad(ctx, lf, x=DADX)
    m = mom(ctx, lf, 'smug', 'grin', dict(rsh=120, rel=-60, lsh=60, lel=-40, head=4 * math.sin(lf * 0.4)), x=MOMX)
    comb(ctx, m['back'][0], m['back'][1], 0.5, 0.7)
    sparkle(ctx, m['head'][0] + m['R'] * 1.2, m['head'][1] - m['R'] * 1.0, 18 + 5 * math.sin(lf * 0.6), GOLD)
    hop_ = -abs(math.sin(lf * 0.45)) * 18
    k = kid(ctx, lf, 'closed' if (lf // 9) % 2 else 'shock', 'shout', dict(CLUTCH, head=6 * math.sin(lf * 0.9)), x=KIDX, f_=1, g=GND + hop_)
    sweat(ctx, k['head'][0] - k['R'] * 1.3, k['head'][1] - k['R'] * 0.3, lf, 0.9)
    # tear drops flying
    for sd in (-1, 1):
        ph = (lf * 0.08 + (sd > 0) * 0.5) % 1
        ellipse(ctx, k['head'][0] + sd * (k['R'] * 1.1 + 70 * ph), k['head'][1] + k['R'] * 0.1 - 40 * math.sin(math.pi * ph), 10, 14)
        setc(ctx, (0.55, 0.85, 1, 1 - ph)); ctx.fill()


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"NOT... MY...", "HAIR!!\"", WHITE, t, 120, col2=RED, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch - #1 THE CAPE
WRIG2, ZOOM2 = 34, 62


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (1330, 1400, 1.14 + 0.04 * c / 90)
    ctx.save(); cam(ctx, *cam_, -6, shake_at(c, [ZOOM2], 6, 7), f, sy=H / 2 + 80)
    bathroom(ctx, c)
    gone = c >= ZOOM2
    m = mom(ctx, c, 'shock' if gone else ('glare' if c >= WRIG2 else 'smug'), 'o' if gone else ('flat' if c >= WRIG2 else 'grin'),
            dict(rsh=lerp(80, 130, spring(c, 2, 7)), rel=-70, lsh=40, lel=-30), x=1480, snip=True)
    comb(ctx, m['back'][0], m['back'][1], 0.5, 0.7)
    if not gone:
        jx = 12 * math.sin(c * 2.3) if c >= WRIG2 else 0
        k = kid(ctx, c, 'glare' if c < WRIG2 else 'closed', 'flat' if c < WRIG2 else 'wavy',
                dict(head=8 * math.sin(c * 1.9) if c >= WRIG2 else -4), x=1150 + jx, f_=1)
        cape(ctx, k, c, jig=1.0 if c >= WRIG2 else 0.0)
    else:
        limp_cape(ctx, 1150, GND + 10, spring(c, ZOOM2, 6))
        A.speed_lines(ctx, 900, GND - 200, -1, 1 - clamp((c - ZOOM2) / 16))
        for j in range(5):
            tuft(ctx, 1150 - 40 * j - 30 * (c - ZOOM2), GND - 300 + 30 * j, 1.2, j)
    ctx.restore()
    if gone and c >= ZOOM2 + 6:
        life.react_bubble(ctx, DADC, P(eye='happy', mouth='grin'), c, ZOOM2 + 8, x=230, y=650, r=105, ring=BLUE)
    label(ctx, "#1: THE CAPE", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < WRIG2:
        label2(ctx, "\"Sit...", "STILL.\"", WHITE, pop(c, 3, 6), 130, col2=CYAN, y=1430)
    elif c < ZOOM2:
        label(ctx, "*wriggle wriggle*", 540, 1440, 110, PINK, -0.03, pop(c, WRIG2, WRIG2 + 3))
    elif c < ZOOM2 + 12:
        label(ctx, "*ZOOM!*", 540, 1440, 160, ORANGE, 0.03, pop(c, ZOOM2, ZOOM2 + 3))
    else:
        label(ctx, "\"...GONE.\"", 540, 1440, 140, WHITE, -0.03, pop(c, ZOOM2 + 12, ZOOM2 + 15))
    return cam_


# ------------------------------------------------------------------ shot 3: macro insert - #2 THE LOLLIPOP
SNATCH3, THX3 = 30, 44


def s3(ctx, f):
    c = f - 150   # 0..64
    blurred_set(ctx, 1300, 1150, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 65, 2, shake_at(c, [SNATCH3], 9, 8), f)
    # Mom's pink sleeve from the right
    held = c < SNATCH3
    hx_, hy = 600, 1040
    rect_r(ctx, hx_ + 60, hy - 60, 700, 150, 70); fl(ctx, MOM['shirt'], 7)
    ellipse(ctx, hx_ + 40, hy + 10, 80, 70); fl(ctx, MOM['skin'], 6)
    if held:
        lollipop(ctx, hx_ - 10, hy - 30 + 6 * math.sin(c * 0.4), 2.0, -0.15, c)
        for j in range(3):
            ellipse(ctx, hx_ - 20, hy - 40 + j * 34, 30, 18); fl(ctx, MOM['skin'], 4)
    else:
        u = clamp((c - SNATCH3) / 5)
        # orange sleeve zips off to the left with the lollipop
        sx = lerp(hx_ - 120, -500, u)
        rect_r(ctx, sx - 800, hy - 70, 800, 140, 70); fl(ctx, KID['shirt'], 7)
        lollipop(ctx, sx - 20, hy - 30, 2.0, -0.4, c)
        A.speed_lines(ctx, 760, hy - 20, -1, 1 - clamp((c - SNATCH3) / 12))
        for j in range(3):
            ellipse(ctx, hx_ - 30, hy - 30 + j * 30, 28, 16, 0.4); fl(ctx, MOM['skin'], 4)
    ctx.restore()
    if c >= SNATCH3 + 4:
        life.react_bubble(ctx, MOM, P(eye='shock', mouth='o'), c, SNATCH3 + 6, x=800, y=660, r=105, ring=PINK)
    label(ctx, "#2: THE LOLLIPOP", 540, 340, 92, WHITE, -0.03, pop(c, 0, 4))
    if held:
        label2(ctx, "\"A LOLLIPOP...", "...if you SIT?\"", WHITE, pop(c, 2, 5), 110, col2=PINK, y=1430)
    elif c < THX3:
        label(ctx, "*SNATCH!*", 540, 1440, 170, ORANGE, 0.03, pop(c, SNATCH3, SNATCH3 + 3))
    else:
        label(ctx, "\"...THANKS!\"", 540, 1440, 140, WHITE, -0.03, pop(c, THX3, THX3 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 4: wide - #3 THE TIPTOE
ZING4, ZOOM4, SNIP4 = 44, 52, 58


def s4(ctx, f):
    c = f - 215   # 0..84
    cam_ = (1250, 1300, 0.88 + 0.03 * c / 85)
    ctx.save(); cam(ctx, *cam_, 2, shake_at(c, [SNIP4], 6, 7), f)
    bathroom(ctx, c, stool_on=True)
    sip_dad(ctx, c, x=1980, eye='happy', mouth='grin')
    # Mom tiptoes in from the right, scissors high
    w = eio(clamp(c / 40))
    mx = lerp(1700, 1240, w)
    tip = 10 * math.sin(c * 0.5) * (1 - w)
    m = mom(ctx, c, 'smug' if c < ZOOM4 else ('shock' if c < SNIP4 else 'glare'), 'flat' if c < SNIP4 else 'wavy',
            dict(rsh=150 if c < SNIP4 else 120, rel=-40, lsh=70, lel=-90, lhip=tip, rhip=-tip, torso=10), x=mx, g=GND - 6)
    if c < ZOOM4:   # the kid with his back turned, playing with a toy boat... then ZING
        zing = c >= ZING4
        k = kid(ctx, c, 'shock' if zing else 'happy', 'o' if zing else 'smile',
                dict(lsh=60, lel=-70, rsh=60, rel=-70, head=-6), x=900, f_=1 if zing else -1)
        if not zing:
            ellipse(ctx, k['front'][0] - 10, k['front'][1] - 6, 48, 30); fl(ctx, hx('ffd23f'), 4)
        else:
            rays(ctx, k['head'][0], k['head'][1], k['R'] * 1.4, k['R'] * 2.2, c * 0.1, YEL, 0.6)
    else:
        A.speed_lines(ctx, 760, GND - 220, -1, 1 - clamp((c - ZOOM4) / 14))
    ctx.restore()
    label(ctx, "#3: THE TIPTOE", 540, 340, 92, WHITE, 0.03, pop(c, 0, 4))
    if c < ZING4:
        label(ctx, "*tiptoe... tiptoe...*", 540, 1440, 100, CYAN, -0.03, pop(c, 4, 7))
    elif c < ZOOM4:
        label(ctx, "*ZING!*", 540, 1440, 160, YEL, 0.03, pop(c, ZING4, ZING4 + 3))
    elif c < SNIP4:
        label(ctx, "*ZOOM!*", 540, 1440, 160, ORANGE, -0.03, pop(c, ZOOM4, ZOOM4 + 3))
    else:
        label(ctx, "*SNIP!*", 540, 1440, 170, RED, 0.03, pop(c, SNIP4, SNIP4 + 3))
    return cam_


# ------------------------------------------------------------------ shot 5: macro insert - ONE hair
ONE5 = 10


def s5(ctx, f):
    c = f - 300   # 0..54
    blurred_set(ctx, 1200, 1250, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.06 * c / 55, -3, shake_at(c, [0], 6, 6), f)
    scissors(ctx, 230, 1080, -0.4, 3.4, 0.05)
    # one single hair pinched at the blade tips, swaying
    tx, ty = 230 + 3.4 * 165 * math.cos(-0.4), 1080 + 3.4 * 165 * math.sin(-0.4)
    sw = 40 * math.sin(c * 0.25)
    for col, lw in ((INK, 18), (MOPC, 11)):
        ctx.new_path(); ctx.move_to(tx - 6, ty); ctx.curve_to(tx + 60 + sw, ty + 110, tx - 60 + sw, ty + 220, tx + 30 + sw * 1.5, ty + 330)
        setc(ctx, col); ctx.set_line_width(lw); ctx.stroke()
    sparkle(ctx, tx + 60, ty - 40, 26 + 6 * math.sin(c * 0.6), YEL)
    ctx.restore()
    if c >= ONE5 + 6:
        life.react_bubble(ctx, KID, P(eye='smug', mouth='grin'), c, ONE5 + 8, x=780, y=660, r=105, ring=ORANGE)
    if c < ONE5:
        label(ctx, "*snip.*", 540, 1440, 140, WHITE, 0.03, pop(c, 0, 3))
    else:
        label2(ctx, "\"...ONE.", "HAIR.\"", WHITE, pop(c, ONE5, ONE5 + 3), 140, col2=GOLD, y=1430)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: close-up - Mom loses it
SHOUT6 = 6


def s6(ctx, f):
    c = f - 355   # 0..54
    blurred_set(ctx, 1450, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.02 + 0.06 * c / 55, 0, shake_at(c, [SHOUT6], 8, 10), f)
    sh = c >= SHOUT6
    rect_r(ctx, 540 - 50, 1080, 100, 140, 20); fl(ctx, MOM['skin'], 6)
    rect_r(ctx, 540 - 320, 1180, 640, 1000, 220); fl(ctx, MOM['shirt'], 7)
    hd = 5 * math.sin(c * 1.4) if sh else 0
    face(ctx, MOM, P(eye='glare' if sh else 'closed', mouth='shout' if sh else 'wavy', head=hd), 540, 960, 205, 0, -1)
    op = 0.1 + 0.5 * abs(math.sin(c * 0.7)) if sh else 0.2
    scissors(ctx, 860, 1250, -1.9, 1.3, op)
    ctx.restore()
    if sh:
        twitch(ctx, 330, 720, c, 1.3)
        sweat(ctx, 780, 760, c, 1.3)
        label2(ctx, "\"ONE. LITTLE.", "TRIM!!\"", WHITE, pop(c, SHOUT6, SHOUT6 + 3), 124, col2=RED, y=1440)
    else:
        label(ctx, "*sigh...*", 540, 1460, 120, WHITE, 0.03, pop(c, 0, 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 7: wide - Dad's photo -> CUT IT -> whirlwind
PHOTO7, ZING7, SIT7, WHIRL7, DONE7 = 22, 54, 62, 80, 104


def s7(ctx, f):
    c = f - 410   # 0..119
    cam_ = (1360, 1310, 0.9 + 0.03 * c / 120)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [SIT7, DONE7], 5, 6), f)
    done = c >= DONE7
    bathroom(ctx, c, stool_on=False, tufts=14 if done else (int(14 * clamp((c - WHIRL7) / 24)) if c >= WHIRL7 else 0))
    # Dad strolls in with the photo held up high
    w = eio(clamp(c / 18))
    d = dad(ctx, c, 'smug', 'grin', dict(rsh=lerp(30, 160, spring(c, PHOTO7, 7)) if c >= PHOTO7 else 30, rel=-20 if c >= PHOTO7 else -60,
                                          lsh=20, lel=-20, lhip=12 * math.sin(c * 0.6) * (1 - w), rhip=-12 * math.sin(c * 0.6) * (1 - w), head=-4),
            x=lerp(2050, 1740, w))
    # Mom on the left of the stool
    whirling = WHIRL7 <= c < DONE7
    m = mom(ctx, c, 'happy' if c >= SIT7 else 'glare', 'grin' if c >= SIT7 else 'flat',
            dict(rsh=130, rel=-60, lsh=60, lel=-40), x=965, f_=1, snip=not whirling)
    if c < SIT7:   # the kid, arms crossed, refusing... then he sees the photo
        stool(ctx, 1180, GND + 10)
        zing = c >= ZING7
        k = kid(ctx, c, 'shock' if zing else 'glare', 'o' if zing else 'flat',
                dict(lsh=60, lel=-110, rsh=60, rel=-110, head=-4) if not zing else dict(CLUTCH), x=1430, f_=1 if zing else -1)
        if zing:
            rays(ctx, k['head'][0], k['head'][1], k['R'] * 1.4, k['R'] * 2.3, c * 0.1, YEL, 0.6)
    else:   # on the stool, cape on
        g = GND - 150
        stool(ctx, 1180, GND + 10)
        if whirling:
            k = kid(ctx, c, 'closed', 'flat', dict(head=6 * math.sin(c * 1.3)), x=1180, f_=1, g=g,
                    hair=1.0 - clamp((c - WHIRL7) / 22))
            cape(ctx, k, c, g=g + 60)
            whirl(ctx, 1180, g - 330, c * 2.0)
            scissors(ctx, 1180 + 260 * math.cos(c * 0.9), g - 330 + 200 * math.sin(c * 0.9), c * 0.9, 0.7, abs(math.sin(c * 1.2)) * 0.5)
        else:
            k = kid(ctx, c, 'glare' if not done else 'happy', 'flat' if not done else 'grin',
                    dict(lsh=60, lel=-110, rsh=60, rel=-110, head=-4) if not done else dict(rsh=150, rel=-40, head=-4),
                    x=1180, f_=1, g=g, hair=0.0 if done else 1.0)
            cape(ctx, k, c, g=g + 60)
            if done:
                sparkle(ctx, k['head'][0] - k['R'] * 1.3, k['head'][1] - k['R'] * 1.0, 30 + 6 * math.sin(c * 0.6), YEL)
                sparkle(ctx, k['head'][0] + k['R'] * 1.4, k['head'][1] - k['R'] * 0.5, 22, WHITE)
        if c < SIT7 + 6:
            A.speed_lines(ctx, 1180 + 150, GND - 330, -1, 1 - clamp((c - SIT7) / 6))
    if c >= PHOTO7:   # drawn last so it reads over everyone
        photo(ctx, d['head'][0] - 270, d['head'][1] - 230 + 60 * (1 - spring(c, PHOTO7, 7)), 0.98, c, -0.08)
    ctx.restore()
    if c < PHOTO7:
        label2(ctx, "DAD: \"Fine.", "No haircut.\"", WHITE, pop(c, 2, 5), 110, col2=BLUE, y=1430)
    elif c < ZING7:
        label2(ctx, "\"You'll look like...", "...ME at 14.\"", WHITE, pop(c, PHOTO7, PHOTO7 + 3), 104, col2=GOLD, y=1430)
    elif c < SIT7:
        label(ctx, "*ZING!*", 540, 1440, 160, YEL, 0.03, pop(c, ZING7, ZING7 + 3))
    elif c < WHIRL7:
        label(ctx, "\"CUT. IT.\"", 540, 1440, 160, WHITE, -0.03, pop(c, SIT7, SIT7 + 3))
    elif c < DONE7:
        label(ctx, "*SNIP SNIP SNIP!*", 540, 1440, 120, RED, 0.03, pop(c, WHIRL7, WHIRL7 + 3))
    else:
        label(ctx, "*ding!*", 540, 1440, 160, YEL, -0.03, pop(c, DONE7, DONE7 + 3))
    return cam_


# ------------------------------------------------------------------ shot 8: medium - the beanie (twist) -> loop
LOOK8, YANK8, CARD8, NOT8 = 0, 18, 22, 46


def s8(ctx, f):
    c = f - 530   # 0..84
    cam_ = (1590, 1300, 1.08 + 0.05 * eio(clamp(c / 70)))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [YANK8], 7, 7), f, sy=H / 2 + 40)
    bathroom(ctx, c, tufts=14)
    yanked = c >= YANK8
    pu = spring(c, YANK8, 7) if yanked else 0.0
    shout = c >= NOT8
    d = dad(ctx, c, 'shock' if yanked else 'smug', ('shout' if shout else 'o') if yanked else 'smile',
            dict(CLUTCH, head=5 * math.sin(c * 0.9)) if shout else dict(rsh=20, rel=-20, lsh=20, lel=-20, head=-3),
            x=1760, f_=-1, hat=not yanked, poof_u=pu)
    if shout:
        sweat(ctx, d['head'][0] + d['R'] * 1.5, d['head'][1] - d['R'] * 0.2, c, 1.0)
    m = mom(ctx, c, 'smug', 'grin' if yanked else 'flat',
            dict(rsh=lerp(60, 160, spring(c, YANK8, 6)) if yanked else 60, rel=-40, lsh=60, lel=-60), x=1490, f_=1, snip=shout)
    if not yanked:
        photo(ctx, m['back'][0] + 10, m['back'][1] - 120, 0.5, c, 0.1)
    else:
        if not shout:
            beanie(ctx, m['front'][0] + 20, m['front'][1] - 40, d['R'] * 0.9, -0.6)
        if c < YANK8 + 10:
            rays(ctx, d['head'][0], d['head'][1] - d['R'], d['R'] * 1.6, d['R'] * 3.0, c * 0.1, YEL, 0.5 * (1 - (c - YANK8) / 10))
    # the neat kid in the corner, giggling
    kid(ctx, c, 'happy', 'grin', dict(lsh=150, lel=-150, rsh=20, rel=-20, head=4 * math.sin(c * 1.2)), x=1230, f_=1, hair=0.0)
    ctx.restore()
    if c >= CARD8:
        card(ctx, 'p2', c, CARD8)
    if c < YANK8:
        label(ctx, "\"...wait.\"", 540, 1440, 140, WHITE, -0.03, pop(c, 2, 5))
    elif c < NOT8:
        label(ctx, "*YANK!* *BOING!*", 540, 1440, 120, GOLD, 0.03, pop(c, YANK8, YANK8 + 3))
    else:
        label2(ctx, "\"NOT... MY...", "HAIR!!\"", WHITE, pop(c, NOT8, NOT8 + 3), 120, col2=RED, y=1420)
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (215, s4), (300, s5), (355, s6), (410, s7), (530, s8), (615, s_loop)]
CUTS = [60, 150, 215, 300, 355, 410, 530, 615]
FG = (s1, s4, s7, s_loop)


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
                              "-i", "out/haircut_at_home_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
