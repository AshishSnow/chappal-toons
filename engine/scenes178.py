"""'MOM'S FIRST BATH IN 3 WEEKS' (bath_five). Original, general-audience comedy short, 24 s, HYBRID look.
NEW 3D SET: doll-house cutaway (set3d.bath_cut): aqua tiled bathroom + pink claw-foot tub | red door seen edge-on | lilac hallway
with Dad's armchair. NEW props: foam + duck, towel turban, red snack bag, fingers + cat paw under the door, YES/YES note, newspaper.
Hidden clue: Dad's shoes on the footstool sit at the right edge of the frame in the hook and shot 2.
Shape (10:00 UTC slot winners, 14 days: star tower 2494, Christmas 5 AM 1256 (10 s), snow day 1230 (9 s, parent does it too)):
kid interrupts 3x, escalating -> reveal hidden in plain sight -> the other parent does exactly the same, worse -> loop.
Hook:   cutaway medium: kid pounding on the door '"MOM!! / MOM!!"', Mom in the foam '"FIVE... / MINUTES."' + caption
Beat 1: #1 THE SNACK '"Ahhh..."' -> '"Can you / open THIS?"' -> '"Ask DAD!!"' -> '"He's BUSY!"'
Insert: macro: #2 THE DOOR GAP fingers *wiggle wiggle* -> cat paw *swipe!* -> note 'R U DONE? [] YES [] YES'
Close-up: Mom '"WHERE IS / YOUR FATHER?!"' foam jumps
Twist:  hallway: silence, slow pan right -> newspaper drops '"...I'm right / HERE."' PLOT TWIST: DAD WAS 2 FEET AWAY.
        -> '"...Oh."' -> '"EASY."' -> *NNNGGH!!*
Payoff: cutaway: '"Ahh... FINALLY."' -> silence -> *BAM! BAM! BAM!* kid on Dad's shoulders '"HONEY?! How do / you OPEN this?!"'
        -> Mom sinks *blub... blub...* -> hook loop."""
from eng3 import *
import sys, subprocess, random
import doodle
from doodle import INK, fl, ink, draw_hip
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes172 as DS
import scenes177 as OS
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring, breathe
from set3d import mix, lin

eio, shadows, vlines, fpoint, hand = DB.eio, DB.shadows, OS.vlines, OS.fpoint, OS.hand
RED, PINK, ORANGE, PURPLE, GREEN = OS.RED, OS.PINK, OS.ORANGE, OS.PURPLE, OS.GREEN
GOLD, WHITE, CYAN, LIME = OS.GOLD, OS.WHITE, OS.CYAN, OS.LIME
KIDC, DADC = DB.KIDC, DB.DADC
SOAP = dict(DB.MOM, shirt=DB.MOM['skin'], tag=None)        # Mom under the foam: only head + arms ever show
DRED = dict(DADC, skin=mix(DADC['skin'], hx('ff4a3a'), 0.5))
N = 720
GND = DB.GND
MX, MG = 862, 1436
KX = 1385
DX, DHIP = 1802, 1458

CAPS = {'p1': [[("MOM'S FIRST BATH", OUT)], [("IN 3 WEEKS:", PURPLE)]],
        'p2': [[("PLOT TWIST: DAD WAS", RED)], [("2 FEET AWAY.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def turban(ctx, b, f_, loose=0.0):
    """purple towel turban with MOM on the band"""
    R = b['R']; cx, cy = b['head']; top = fpoint(b, f_, 0, -1.0)
    a = math.atan2(top[0] - cx, cy - top[1])
    ctx.save(); ctx.translate(cx, cy - loose); ctx.rotate(a); towel(ctx, R); ctx.restore()


def towel(ctx, R):
    col = hx('9a5cff')
    ctx.new_path(); ctx.move_to(-R * 0.5, -R * 0.9); ctx.curve_to(-R * 0.6, -R * 1.62, R * 0.65, -R * 1.7, R * 0.5, -R * 0.9); ctx.close_path(); fl(ctx, hx('b98aff'), 5)
    for k in (-0.2, 0.15):
        ctx.move_to(R * (k - 0.1), -R * 0.95); ctx.curve_to(R * (k - 0.15), -R * 1.3, R * k, -R * 1.45, R * (k + 0.2), -R * 1.55)
    ink(ctx, 3.5); ctx.stroke()
    ctx.new_path(); ctx.move_to(-R * 1.14, R * 0.1); ctx.curve_to(-R * 1.36, -R * 0.95, -R * 0.65, -R * 1.22, 0, -R * 1.2)
    ctx.curve_to(R * 0.65, -R * 1.22, R * 1.22, -R * 0.75, R * 1.14, R * 0.1); ctx.curve_to(R * 0.95, -R * 0.3, R * 0.6, -R * 0.5, 0, -R * 0.52)
    ctx.curve_to(-R * 0.6, -R * 0.5, -R * 0.95, -R * 0.3, -R * 1.14, R * 0.1); ctx.close_path(); fl(ctx, col, 5)
    ctx.select_font_face("Lilita One"); ctx.set_font_size(R * 0.42); e = ctx.text_extents("MOM")
    ctx.new_path(); ctx.move_to(-e.x_advance / 2, -R * 0.68); ctx.text_path("MOM"); setc(ctx, INK); ctx.set_line_width(R * 0.07); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); setc(ctx, WHITE); ctx.fill()


def bag(ctx, x, y, s=1.0, a=0.0, squash=0.0):
    """shiny red snack bag, centre at (x, y)"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s * (1 + squash), s * (1 - 0.5 * squash))
        ctx.new_path(); ctx.move_to(-46, -64); ctx.line_to(46, -64); ctx.curve_to(60, -30, 60, 30, 46, 64); ctx.line_to(-46, 64); ctx.curve_to(-60, 30, -60, -30, -46, -64); ctx.close_path(); fl(ctx, hx('ff3b4e'), 4)
        for yy in (-64, 54):
            rect_r(ctx, -50, yy - 5, 100, 18, 4); fl(ctx, GOLD, 3)
        ellipse(ctx, 0, 8, 36, 26, -0.1); fl(ctx, hx('fff4d0'), 3)
        ctx.select_font_face("Lilita One"); ctx.set_font_size(22); e = ctx.text_extents("CHIPS"); ctx.move_to(-e.x_advance / 2, 16); setc(ctx, hx('c01030')); ctx.show_text("CHIPS")
        ctx.restore()


def newspaper(ctx, x, y, a=0.0, s=1.0):
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
        poly(ctx, [(-140, -150), (0, -136), (140, -150), (140, 130), (0, 146), (-140, 130)]); fl(ctx, hx('fbf7ea'), 4)
        ctx.move_to(0, -136); ctx.line_to(0, 146); setc(ctx, (0.4, 0.35, 0.4, 0.5)); ctx.set_line_width(4); ctx.stroke()
        ctx.select_font_face("Lilita One"); ctx.set_font_size(46); setc(ctx, hx('2a1a3a')); ctx.move_to(-122, -92); ctx.show_text("NEWS")
        ctx.rectangle(20, -120, 104, 78); setc(ctx, hx('8fd0ff')); ctx.fill(); ellipse(ctx, 72, -82, 24, 24); setc(ctx, GOLD); ctx.fill()
        for k in range(6):
            ctx.move_to(-122, -66 + 30 * k); ctx.line_to(-20, -60 + 30 * k)
            if k > 0:
                ctx.move_to(22, -52 + 28 * k); ctx.line_to(122, -58 + 28 * k)
        setc(ctx, (0.45, 0.42, 0.5, 0.8)); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()


def bubbles(ctx, lf, n=9, x0=660, x1=1090, y=1230, h=420, seed=4):
    r = random.Random(seed)
    for k in range(n):
        u = (lf * r.uniform(0.006, 0.012) + r.random()) % 1; x = lerp(x0, x1, r.random()) + 16 * math.sin(lf * 0.06 + k); q = r.uniform(9, 22)
        ellipse(ctx, x, y - h * u, q, q); setc(ctx, (0.85, 0.97, 1, 0.35)); ctx.fill_preserve(); setc(ctx, (1, 1, 1, 0.95 * (1 - u ** 4))); ctx.set_line_width(3.5); ctx.stroke()
        ellipse(ctx, x - q * 0.3, y - h * u - q * 0.3, q * 0.22, q * 0.18); setc(ctx, (1, 1, 1, 0.9)); ctx.fill()


# ------------------------------------------------------------------ people
def mom_bath(ctx, lf, eye='closed', mouth='smile', p=None, f_=1, sink=0.0, jump=0.0, foam_up=0.0, dy=0.0):
    """Mom in the tub, only her head (and sometimes an arm) above the foam"""
    bubbles(ctx, lf)
    ctx.save(); ctx.rectangle(-2000, -2000, 6000, 2000 + set3d.TUB[2] + 30); ctx.clip()
    b = DB.person(ctx, SOAP, DB.KM, MX, lf, 4, eye, mouth, dict(dict(lsh=4, lel=0, rsh=4, rel=0), **(p or {})), f_, MG + 300 * sink - dy)
    turban(ctx, b, f_); ctx.restore()
    with HY.prop3d():
        set3d.tub_front(ctx, lf, foam_up=foam_up, jump=jump)
    return b


def kid(ctx, lf, eye='happy', mouth='shout', p=None, x=KX, f_=-1, g=GND):
    return DB.person(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, p, f_, g)


def knock_pose(lf, on=True):
    s = math.sin(lf * 0.9) if on else 0
    return dict(lsh=118 + 16 * s, lel=8, rsh=118 - 16 * s, rel=8, torso=7 + 2 * s)


def knock_fx(ctx, lf, y=1180):
    if (lf // 3) % 2 == 0:
        vlines(ctx, 1208, y, 48, 84, -2.5, -0.64, 4, 8)


def dad_feet(ctx, lf):
    """the hidden clue: Dad behind his newspaper, feet up (mostly out of frame)"""
    DS.sit(ctx, DADC, DB.KD, DX, lf, 7, 'smug', 'flat', dict(LEGS, lsh=60, lel=30, rsh=60, rel=30), -1, DHIP)
    with HY.prop3d():
        set3d.armchair_arm(ctx)
    newspaper(ctx, DX - 72, 1232, 0.03 * math.sin(lf * 0.08), 0.92)


LEGS = dict(lhip=88, rhip=84, lkn=0, rkn=4)


def room(lf, bang=0.0):
    return lambda c: set3d.bath_cut(c, lf, bang)


def set_fg(c):     # out-of-focus plant bottom-left
    rect_r(c, 742, 1840, 130, 200, 26); c.set_source_rgba(1.0, 0.45, 0.6, 1); c.fill()
    for a in (-0.8, -0.3, 0.2, 0.7):
        c.save(); c.translate(806 + 90 * math.sin(a), 1800 - 56 * math.cos(a)); c.rotate(a); c.scale(1, 2.5); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.15, 0.7, 0.35, 1); c.fill()


def hyb(f, cam_, set_fn, chars, txt, **kw):
    old = DB.set_fg; DB.set_fg = set_fg
    try:
        return DB.hybrid(f, cam_, set_fn, chars, txt, **kw)
    finally:
        DB.set_fg = old


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1125, 1302, 1.11)
if 'thumb.py' in sys.argv[0]:
    HOOKCAM = (1120, 1090, 0.88)
FIVE1 = 46


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        five = lf >= FIVE1
        dad_feet(ctx, lf)
        shadows(ctx, [(KX, 120)])
        k = kid(ctx, lf, 'shock' if not five else 'happy', 'shout' if not five and (lf // 6) % 4 != 3 else ('open' if not five else 'grin'), dict(knock_pose(lf, not five or lf % 20 < 8)))
        if not five:
            knock_fx(ctx, lf)
        j = spring(lf, FIVE1, 10)
        b = mom_bath(ctx, lf, 'shock' if not five else 'glare', 'open' if not five else 'forced', dict(head=4 * math.sin(lf * 0.8) if not five else 3 * math.sin(lf * 1.7)), jump=0.5 * math.exp(-lf * 0.12) if lf < 40 else 0)
        if five:
            twitch(ctx, b['head'][0] + b['R'] * 1.15, b['head'][1] - b['R'] * 0.9, lf, 0.9)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        if lf < FIVE1:
            label2(ctx, "\"MOM!!", "MOOOM!!\"", WHITE, 1 if lf == f else pop(lf, 0, 5), 140, col2=GOLD, y=1412)
        else:
            label2(ctx, "\"FIVE...", "MINUTES.\"", WHITE, pop(lf, FIVE1, FIVE1 + 5), 136, col2=PINK, y=1412)
    return hyb(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf, 1.0 if lf < FIVE1 else 0), chars, txt, shake=shake_at(lf, [0, 12, 24], 5, 6), fg=False)


# ------------------------------------------------------------------ shot 2: wide - #1 the snack
AHH2, OPEN2, ASK2, BUSY2 = 8, 38, 74, 100


def s2(f):
    c = f - 90   # 0..129

    def chars(ctx):
        dad_feet(ctx, c)
        kx = lerp(1470, KX, eio(clamp((c - 18) / 14)))
        shadows(ctx, [(kx, 120)])
        if c < OPEN2 - 6:
            k = kid(ctx, c, 'normal', 'smile', dict(DB.run_pose(c, 0.6, 4), lsh=60, lel=30, rsh=20, rel=-10) if 18 < c < 32 else dict(lsh=60, lel=30), x=kx)
            bx, by, ba = k['back'][0] - 10, k['back'][1] - 40, 0.05
        elif c < ASK2:
            s = math.sin(c * 0.5)
            k = kid(ctx, c, 'happy', 'open' if (c // 5) % 2 else 'grin', dict(lsh=150 + 8 * s, lel=10, rsh=100, rel=12 if (c // 4) % 2 else -14, torso=3), x=kx)
            bx, by, ba = k['back'][0], k['back'][1] - 56, 0.12 * s
            knock_fx(ctx, c, 1240)
        elif c < BUSY2:
            k = kid(ctx, c, 'shock', 'flat', dict(lsh=70, lel=30, rsh=14, head=-5), x=kx)
            bx, by, ba = k['back'][0] - 8, k['back'][1] - 40, 0
        else:
            j = spring(c, BUSY2, 10)      # thumb over the shoulder, toward the edge of the frame
            k = kid(ctx, c, 'smug', 'grin' if (c // 5) % 2 and c < BUSY2 + 20 else 'smile', dict(lsh=60, lel=30, rsh=lerp(14, -96, j), rel=-14, head=-4), x=kx)
            bx, by, ba = k['back'][0] - 8, k['back'][1] - 40, 0.03 * math.sin(c * 0.3)
        bag(ctx, bx, by, 0.95, ba); hand(ctx, KIDC, k['back'][0], k['back'][1], 21)
        if c < OPEN2:
            b = mom_bath(ctx, c, 'closed', 'smile', dict(head=-5 + 3 * math.sin(c * 0.1)))
        elif c < ASK2:
            b = mom_bath(ctx, c, 'shock' if c < OPEN2 + 12 else 'smug', 'flat', dict(head=2), jump=0.25 * math.exp(-(c - OPEN2) * 0.15))
        elif c < BUSY2:
            j = spring(c, ASK2, 9)
            b = mom_bath(ctx, c, 'glare', 'shout' if (c // 6) % 4 else 'open', dict(rsh=lerp(20, 112, j), rel=6, head=4 * math.sin(c * 0.7)))
        else:
            b = mom_bath(ctx, c, 'smug' if c < BUSY2 + 14 else 'shock', 'flat' if c < BUSY2 + 14 else 'wavy', dict(head=5))

    def txt(ctx):
        label(ctx, "#1: THE SNACK", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if AHH2 <= c < OPEN2 - 5:
            label(ctx, "\"Ahhh...\"", 540, 1430, 140, CYAN, -0.02, pop(c, AHH2, AHH2 + 5))
        elif OPEN2 <= c < ASK2:
            label2(ctx, "\"Can you", "open THIS?\"", WHITE, pop(c, OPEN2, OPEN2 + 5), 130, col2=GOLD, y=1412)
        elif ASK2 <= c < BUSY2:
            label(ctx, "\"Ask DAD!!\"", 540, 1430, 155, PINK, -0.03, pop(c, ASK2, ASK2 + 5))
        elif c >= BUSY2:
            label(ctx, "\"He's BUSY!\"", 540, 1430, 145, WHITE, 0.02, pop(c, BUSY2, BUSY2 + 5))
    return hyb(f, (1128, 1306, 1.07 + 0.05 * eio(c / 130)), room(c, 0.5 if OPEN2 <= c < OPEN2 + 10 else 0), chars, txt, shake=shake_at(c, [OPEN2, ASK2], 5, 5))


# ------------------------------------------------------------------ shot 3: macro insert - #2 the door gap
WIG3, PAW3, NOTE3, CHECK3 = 8, 42, 62, 78
GAPY = 800


def s3(f):
    c = f - 220   # 0..111

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, False
        z = 1 + 0.04 * eio(c / 112)
        ctx.save(); ctx.translate(540, 900); ctx.scale(z, z); ctx.translate(-540, -900)
        # glossy checker floor
        vp = (540, 300); ys = [GAPY - 10, 862, 940, 1040, 1170, 1340, 1560, 1850, 2100]
        for j in range(len(ys) - 1):
            for i in range(-9, 9):
                q = [(vp[0] + (k_ * 150) * (yy - vp[1]) / 500, yy) for k_, yy in ((i, ys[j]), (i + 1, ys[j]), (i + 1, ys[j + 1]), (i, ys[j + 1]))]
                set3d.poly(ctx, q); lin(ctx, 0, 800, 0, 1920, [(0, hx('ffffff') if (i + j) % 2 else hx('62d3d8')), (1, hx('dff8fa') if (i + j) % 2 else hx('2fb2bf'))]); ctx.fill()
        # bright hallway light through the gap + the kid's shadow
        g = cairo.LinearGradient(0, GAPY, 0, GAPY + 330); g.add_color_stop_rgba(0, 1, 0.93, 0.6, 0.85); g.add_color_stop_rgba(1, 1, 0.93, 0.6, 0); ctx.set_source(g); ctx.rectangle(-100, GAPY - 10, 1280, 340); ctx.fill()
        ctx.rectangle(-100, GAPY - 76, 1280, 80); lin(ctx, 0, GAPY - 76, 0, GAPY + 4, [(0, hx('c98a3a')), (1, hx('fff0b0'))]); ctx.fill()
        for sx_ in (330, 560):
            ellipse(ctx, sx_ + 6 * math.sin(c * 0.2), GAPY - 16, 92, 34); setc(ctx, (0.35, 0.15, 0.3, 0.55)); ctx.fill()
        # red door with raised panels + towel hook
        ctx.rectangle(-100, -100, 1280, GAPY - 76 + 100); lin(ctx, 0, 0, 1080, 0, [(0, hx('ff7a72')), (0.45, hx('ff4355')), (1, hx('c81e44'))]); ctx.fill()
        for px in (70, 570):
            set3d.rrect(ctx, px, -60, 440, 660, 24); lin(ctx, px, 0, px + 440, 600, [(0, (1, 1, 1, 0.30)), (0.5, (1, 1, 1, 0.02)), (1, (0.35, 0, 0.1, 0.35))]); ctx.fill_preserve(); set3d.outline(ctx, 5, (0.5, 0.02, 0.15, 0.45))
        ctx.rectangle(-100, GAPY - 92, 1280, 20); lin(ctx, 0, GAPY - 92, 0, GAPY - 72, [(0, hx('a80f34')), (1, hx('6a0820'))]); ctx.fill()
        sketch.ON[0] = True
        # wiggling fingers (both hands)
        ins = spring(c, WIG3, 9) * (1 - 0.75 * spring(c, NOTE3 - 2, 8))
        for h_, x0 in ((0, 200), (1, 486)):
            for k in range(4):
                w = math.sin(c * 0.65 + k * 1.2 + h_ * 2); x = x0 + 54 * k; L_ = (150 + 16 * (k in (1, 2)) + 22 * w) * ins
                if L_ < 12:
                    continue
                ctx.save(); ctx.translate(x, GAPY - 60); ctx.rotate(0.10 * w - 0.06 * (k - 1.5))
                rect_r(ctx, -25, -20, 50, L_ + 20, 25); fl(ctx, KIDC['skin'], 5)
                if L_ > 60:
                    rect_r(ctx, -14, L_ - 34, 28, 26, 11); setc(ctx, hx('ffe3d0')); ctx.fill()
                ctx.restore()
        # the cat's paw joins in
        if PAW3 <= c < NOTE3 + 46:
            j = spring(c, PAW3, 8) * (1 - spring(c, NOTE3 + 36, 8)); sw = math.sin((c - PAW3) * 0.5)
            ctx.save(); ctx.translate(880, GAPY - 66); ctx.rotate(0.42 * sw)
            rect_r(ctx, -36, -30, 72, 170 * j + 30, 34); fl(ctx, hx('ffa53d'), 5)
            if j > 0.4:
                for yy in (30, 66):
                    ctx.move_to(-34, yy * j); ctx.curve_to(-10, yy * j + 12, 10, yy * j + 12, 34, yy * j)
                setc(ctx, hx('e07a14')); ctx.set_line_width(9); ctx.stroke()
                ellipse(ctx, 0, 150 * j, 50, 40); fl(ctx, hx('fff2dc'), 5)
                for q in (-18, 0, 18):
                    ctx.move_to(q, 160 * j); ctx.line_to(q, 186 * j)
                ink(ctx, 4); ctx.stroke()
            ctx.restore()
        # door edge covers the roots of the fingers
        sketch.ON[0] = False
        ctx.rectangle(-100, GAPY - 130, 1280, 56); lin(ctx, 0, GAPY - 130, 0, GAPY - 74, [(0, hx('e83a50')), (0.7, hx('c01c40')), (1, hx('6a0820'))]); ctx.fill()
        # the note slides out
        if c >= NOTE3:
            j = eio(clamp((c - NOTE3) / 14)); ny = lerp(GAPY - 180, 1105, j); s = lerp(0.62, 1.0, j)
            ctx.save(); ctx.rectangle(-200, GAPY - 74, 1500, 1600); ctx.clip()
            ctx.translate(500, ny); ctx.rotate(-0.05 + 0.02 * math.sin(c * 0.15)); ctx.scale(s, s)
            set3d.soft_shadow(ctx, lambda c_, q: c_.rectangle(-320 - q / 2, -165 - q / 2, 640 + q, 330 + q), 12, 18, 0.5)
            sketch.ON[0] = True
            poly(ctx, [(-320, -165), (310, -172), (322, 160), (-314, 168)]); fl(ctx, hx('fffdf0'), 5)
            for k in range(4):
                ctx.move_to(-300, -70 + 66 * k); ctx.line_to(304, -74 + 66 * k)
            setc(ctx, (0.45, 0.7, 1, 0.5)); ctx.set_line_width(4); ctx.stroke()
            ctx.select_font_face("Lilita One")
            for s_, x, y, sz, col in (("MOM, R U DONE?", -282, -72, 74, hx('2f6bff')), ("YES", -170, 88, 100, hx('22b45a')), ("YES", 130, 88, 100, hx('ff3b7a'))):
                ctx.set_font_size(sz); ctx.move_to(x, y); setc(ctx, col); ctx.show_text(s_)
            for x in (-280, 22):
                poly(ctx, [(x, 14), (x + 82, 10), (x + 84, 92), (x + 2, 94)]); ink(ctx, 9); ctx.stroke()
            ctx.restore()
        ctx.restore()
        soft3d.ON[0], sketch.ON[0] = old
        label(ctx, "#2: THE DOOR GAP", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if WIG3 <= c < PAW3:
            label2(ctx, "*wiggle", "wiggle*", WHITE, pop(c, WIG3, WIG3 + 4), 130, col2=GOLD, y=1390)
        elif PAW3 <= c < NOTE3:
            label(ctx, "*MEOW.*", 540, 1430, 150, ORANGE, -0.03, pop(c, PAW3, PAW3 + 4))
        elif c >= CHECK3:
            label(ctx, "\"Check ONE.\"", 540, 1425, 140, GOLD, 0.02, pop(c, CHECK3, CHECK3 + 5))
        if c >= CHECK3 + 4:
            bx, by, r = 262, 570, 130; t = pop(c, CHECK3 + 4, CHECK3 + 9); s = 0.6 + 0.4 * eout(t)
            ctx.save(); ctx.translate(bx, by); ctx.scale(s, s)
            ellipse(ctx, 0, 0, r + 14, r + 14); fl(ctx, PINK, 6); ctx.save(); ellipse(ctx, 0, 0, r, r); ctx.clip(); ctx.set_source_rgb(*hx('b8f5f0')); ctx.paint()
            face(ctx, SOAP, P(eye='smug' if c % 40 > 4 else 'closed', mouth='wavy', head=0), 0, 44, 88, 0.03 * math.sin(c * 0.4), 1)
            ctx.save(); ctx.translate(0, 44); towel(ctx, 88); ctx.restore(); ctx.restore(); ctx.restore()
    return hyb(f, (1150, 1150, 1.8), room(c), lambda ctx: None, txt, fg=False, blur_bg=14)


# ------------------------------------------------------------------ shot 4: close-up - where is your father?!
YELL4 = 12


def s4(f):
    c = f - 332   # 0..65

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        y_ = c >= YELL4; e = math.exp(-(c - YELL4) * 0.08) if y_ else 0
        cx, cy, Rt = 540 + (7 * math.sin(c * 2.6) * (0.35 + e) if y_ else 2 * math.sin(c * 1.6)), 960 - (30 * spring(c, YELL4, 8) if y_ else 0), 200
        ctx.save(); ctx.rectangle(0, 0, W, cy + Rt * 0.9); ctx.clip()
        face(ctx, SOAP, P(eye='closed' if c < 5 else 'glare', mouth='flat' if c < 7 else ('forced' if not y_ else ('shout' if (c // 6) % 5 else 'open')), head=0), cx, cy, Rt, 0.03 * math.sin(c * 0.5), 1)
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.03 * math.sin(c * 0.5)); towel(ctx, Rt); ctx.restore()
        ctx.restore()
        if y_:
            vlines(ctx, cx, cy, Rt * 1.42, Rt * 1.75, -0.5, 0.35, 4, 12); vlines(ctx, cx, cy, Rt * 1.42, Rt * 1.75, math.pi - 0.35, math.pi + 0.5, 4, 12)
        with HY.prop3d():       # sea of foam
            for row in range(6):
                set3d.foam(ctx, c + 9 * row, -40, 1120, 1250 + 125 * row - 50 * e, 1.0, 3 + row, 80, 130)
            ctx.rectangle(0, 1300, W, 620); lin(ctx, 0, 1300, 0, 1800, [(0, (0.93, 0.97, 1, 0)), (1, (0.93, 0.97, 1, 0.8))]); ctx.fill()
            set3d.duck(ctx, 860, 1190 - 190 * e * abs(math.sin((c - YELL4) * 0.16)) + 6 * math.sin(c * 0.1), 1.7, 0.5 * e)
            if y_ and c < YELL4 + 26:
                r = random.Random(5); u = (c - YELL4) / 26
                for k in range(16):
                    a = r.uniform(-2.8, -0.3); d = 620 * u * r.uniform(0.5, 1)
                    set3d.sphere(ctx, cx + d * math.cos(a), 1200 + d * math.sin(a) + 500 * u * u, 30 * r.uniform(0.5, 1), hx('f6fdff'))
        bubbles(ctx, c, 8, 100, 980, 1150, 650, 6)
        soft3d.ON[0], sketch.ON[0] = old
        if y_:
            label2(ctx, "\"WHERE IS", "YOUR FATHER?!\"", WHITE, pop(c, YELL4, YELL4 + 5), 122, col2=GOLD, y=1405)
    return hyb(f, (900, 1120, 1.8), room(c), lambda ctx: None, txt, rot=0, fg=False, blur_bg=14, shake=shake_at(c, [YELL4], 12, 12))


# ------------------------------------------------------------------ shot 5: hallway - the pan
PAN5, LOW5, HERE5, OH5, EASY5, NNN5 = 14, 46, 50, 92, 112, 130


def s5(f):
    c = f - 398   # 0..161

    def chars(ctx):
        turn = c >= LOW5 + 4
        kx = lerp(KX, 1495, eio(clamp((c - OH5) / 12))) - 75 * eio(clamp((c - EASY5) / 10))
        shadows(ctx, [(kx, 120)])
        # ---- Dad in his chair
        low = spring(c, LOW5, 10)
        if c < NNN5:
            e_ = 'smug' if c < HERE5 + 6 else 'normal'; m_ = 'open' if HERE5 <= c < HERE5 + 22 and (c // 5) % 2 else 'flat'
            ps = dict(LEGS, lsh=60, lel=30, rsh=60, rel=30, head=0)
            if c >= EASY5 - 6:
                e_, m_ = 'smug', 'grin'; ps.update(lsh=84, lel=6, rsh=52, rel=0, head=-4)
            d = DS.sit(ctx, DADC, DB.KD, DX, c, 7, e_, m_, ps, -1, DHIP)
        else:
            j = 3 * math.sin(c * 2.4)
            d = DS.sit(ctx, DRED, DB.KD, DX + j, c, 7, 'glare' if (c // 10) % 3 else 'closed', 'forced', dict(LEGS, lsh=84 + 2 * j, lel=6, rsh=50 - 2 * j, rel=0, torso=-8, head=j, lhip=96 + 2 * j, rhip=92 - 2 * j), -1, DHIP)
            sweat(ctx, d['head'][0] + d['R'] * 1.05, d['head'][1] - 60, c, 0.6)
            vlines(ctx, d['head'][0], d['head'][1], d['R'] * 1.25, d['R'] * 1.5, -2.2, -0.9, 4, 9)
        with HY.prop3d():
            set3d.armchair_arm(ctx)
        if c < EASY5 + 4:
            u = spring(c, EASY5 - 8, 8)
            newspaper(ctx, DX - 72 - 10 * low, 1232 + 208 * low + 160 * u, 0.03 * math.sin(c * 0.08) - 0.10 * low, 0.92 - 0.1 * low - 0.3 * u)
            if c < EASY5 - 8:
                for k_ in ('front', 'back'):
                    hand(ctx, DADC, DX - 80 + (112 if k_ == 'front' else -106), 1250 + 150 * low, 24)
        # ---- kid
        if not turn:
            k = kid(ctx, c, 'shock', 'flat' if c < 8 else 'open', dict(lsh=70, lel=30, rsh=14, torso=-6, head=-4), x=kx)
            bag(ctx, k['back'][0] - 8, k['back'][1] - 40, 0.95); hand(ctx, KIDC, k['back'][0], k['back'][1], 21)
        else:
            give = spring(c, OH5 + 8, 9); got = c >= EASY5
            k = kid(ctx, c, 'shock' if c < OH5 else ('normal' if c < NNN5 else 'smug'), 'flat' if not OH5 <= c < OH5 + 10 else 'open', dict(rsh=lerp(50, 96, give) if not got else 14, rel=20 - 16 * give if not got else -15, lsh=14, head=-3 if c < OH5 else 3), x=kx, f_=1)
            if not got:
                bag(ctx, k['front'][0] + 10, k['front'][1] - 44, 0.95, 0.05 * math.sin(c * 0.2)); hand(ctx, KIDC, k['front'][0], k['front'][1], 21)
        if c >= EASY5:
            hh = (d['front'], d['back']); bx, by = (hh[0][0] + hh[1][0]) / 2 - 12, (hh[0][1] + hh[1][1]) / 2 - 10
            q = 0 if c < NNN5 else 0.25 + 0.1 * math.sin(c * 2.2)
            bag(ctx, bx, by - 4, 1.05, 0.1 * math.sin(c * 1.9) if q else 0, q)
            dc = DRED if c >= NNN5 else DADC
            hand(ctx, dc, *hh[0], 24); hand(ctx, dc, *hh[1], 24)

    def txt(ctx):
        if c < PAN5 + 20:
            label(ctx, "\"...\"", 540, 1430, 150, WHITE, 0, pop(c, 2, 6))
        elif HERE5 <= c < OH5:
            label2(ctx, "\"...I'm right", "HERE.\"", WHITE, pop(c, HERE5, HERE5 + 5), 136, col2=ORANGE, y=1412)
        elif OH5 <= c < EASY5 - 2:
            label(ctx, "\"...Oh.\"", 540, 1430, 140, LIME, 0.02, pop(c, OH5, OH5 + 5))
        elif EASY5 <= c < NNN5:
            label(ctx, "\"EASY.\"", 540, 1430, 150, ORANGE, -0.02, pop(c, EASY5, EASY5 + 5))
        elif c >= NNN5:
            label(ctx, "*NNNGGGH!!*", 540, 1430, 160, GOLD, 0.03, pop(c, NNN5, NNN5 + 4))
        if HERE5 + 12 <= c:
            card(ctx, 'p2', f, 398 + HERE5 + 12, 398 + NNN5)
    p = eio(clamp((c - PAN5) / 30))
    return hyb(f, (lerp(1330, 1650, p), 1306, 1.12 + 0.04 * eio(c / 160)), room(c), chars, txt, shake=3.5 if c >= NNN5 else 0, fg=False)


# ------------------------------------------------------------------ shot 6: cutaway - both of them
FIN6, BAM6, HON6, BLUB6 = 6, 46, 62, 100


def s6(f):
    c = f - 560   # 0..127

    def chars(ctx):
        bam = c >= BAM6; s = math.sin(c * 0.95)
        if c >= BAM6 - 9:
            up = spring(c, BAM6 - 9, 8); dx = lerp(1840, 1395, up)
            shadows(ctx, [(dx, 150)])
            k = draw_hip(ctx, dx + 34, 1128 + 5 * abs(s), DB.KK, -1, KIDC, P(**dict(eye='happy', mouth='shout' if (c // 6) % 3 else 'grin', torso=8 + 3 * s, head=3 * s, lsh=112 - 22 * s, lel=8, rsh=112 + 22 * s, rel=8, lhip=30, rhip=20, lkn=-20, rkn=-20)))
            for e in (-1, 1):                       # thighs go round Dad's head
                ctx.new_path(); ctx.move_to(dx + 34 + e * 30, 1118); ctx.curve_to(dx + e * 110, 1110, dx - 20 + e * 160, 1160, dx - 20 + e * 168, 1250)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(56); ctx.stroke_preserve(); setc(ctx, KIDC['pants']); ctx.set_line_width(48); ctx.stroke()
            d = DB.dad(ctx, c, 'shock' if c < BLUB6 or (c // 12) % 2 else 'normal', 'shout' if (c // 6) % 4 else 'open', dict(lsh=74 + 20 * s, lel=20, rsh=76 - 20 * s, rel=20, torso=6, head=2 * s), x=dx, f_=-1)
            for e in (-1, 1):                       # the kid's legs hang over Dad's shoulders
                x_, y_ = dx - 20 + e * 160, 1290
                ctx.new_path(); ctx.move_to(dx - 20 + e * 168, 1236); ctx.line_to(x_, y_ + 60); ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(56); ctx.stroke_preserve(); setc(ctx, KIDC['pants']); ctx.set_line_width(48); ctx.stroke()
                ellipse(ctx, x_ - 10, y_ + 88, 36, 20); fl(ctx, KIDC['shoes'], 4)
            bag(ctx, d['back'][0] + 6, d['back'][1] + 10, 0.85, 0.2 * s, 0.1); hand(ctx, DADC, d['back'][0], d['back'][1], 24)
            
            if bam:
                knock_fx(ctx, c, 1000); knock_fx(ctx, c + 3, 1260)
        sk = clamp((c - BLUB6) / 22); sk = sk * sk
        if not bam:
            mom_bath(ctx, c, 'closed', 'smile' if c > 30 or (c // 5) % 2 else 'open', dict(head=-5 + 3 * math.sin(c * 0.1)))
        elif c < BLUB6:
            b = mom_bath(ctx, c, 'shock' if c < HON6 + 10 else 'smug', 'open' if c < HON6 else 'flat', dict(head=2 * math.sin(c * 1.5) if c < HON6 else 0), jump=0.6 * math.exp(-(c - BAM6) * 0.1))
            if c > HON6 + 10:
                twitch(ctx, b['head'][0] - b['R'] * 1.15, b['head'][1] - b['R'] * 1.1, c, 0.9)
        else:
            mom_bath(ctx, c, 'smug' if c < BLUB6 + 8 else 'closed', 'flat', sink=sk)
            for k_ in range(5):                     # blub
                u = (c * 0.05 + k_ / 5) % 1; q = 12 + 12 * (k_ % 3)
                if c > BLUB6 + 12:
                    ellipse(ctx, MX - 60 + 30 * k_, 1225 - 110 * u, q, q); setc(ctx, (0.8, 0.96, 1, 0.5)); ctx.fill_preserve(); setc(ctx, WHITE); ctx.set_line_width(5); ctx.stroke()

    def txt(ctx):
        if FIN6 <= c < BAM6 - 10:
            label2(ctx, "\"Ahhh...", "FINALLY.\"", WHITE, pop(c, FIN6, FIN6 + 5), 130, col2=CYAN, y=1412)
        elif BAM6 <= c < HON6:
            label(ctx, "*BAM! BAM! BAM!*", 540, 1430, 150, RED, -0.03, pop(c, BAM6, BAM6 + 4))
        elif HON6 <= c < BLUB6:
            label2(ctx, "\"HONEY?! How do", "you OPEN this?!\"", WHITE, pop(c, HON6, HON6 + 5), 124, col2=GOLD, y=1412)
        elif c >= BLUB6:
            label(ctx, "*blub... blub...*", 540, 1430, 130, CYAN, 0.02, pop(c, BLUB6, BLUB6 + 5))
    return hyb(f, (1110, 1300, 1.06 + 0.03 * eio(c / 128)), room(c, 1.0 if c >= BAM6 else 0), chars, txt, shake=shake_at(c, [BAM6, BAM6 + 6, BAM6 + 12, HON6], 6, 8), fg=False)


def s_loop(f):
    return s1(f, f - 688 + 2)


SHOTS = [(0, s1), (90, s2), (220, s3), (332, s4), (398, s5), (560, s6), (688, s_loop)]
CUTS = [90, 220, 332, 398, 560, 688]

def render1(f):
    scenes13.CAPS = CAPS
    sketch.BOIL[0] = int(f) // 5
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    s = fn(f)
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


def chunk(path, f0, f1):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-g", "30", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(bytes(render1(f).get_data()))
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    elif sys.argv[1] == 'chunk':
        chunk(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'render':
        import os
        out = sys.argv[2]; nj = max(1, min(8, os.cpu_count() or 2)); step = (N + nj - 1) // nj
        procs, parts = [], []
        for i in range(nj):
            a, b = i * step, min(N, (i + 1) * step)
            if a >= b:
                break
            pth = f'out/_part{i}.mp4'; parts.append(pth)
            procs.append(subprocess.Popen([sys.executable, __file__, 'chunk', pth, str(a), str(b)]))
        for p in procs:
            p.wait()
        with open('out/_parts.txt', 'w') as fh:
            fh.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "out/_parts.txt",
                        "-i", "out/bath_five_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
