"""'HIS "WHISPER" IN THE LIBRARY' (loud_whisper). Original, general-audience comedy short, 24 s, HYBRID look.
NEW 3D SET: cosy winter public library (set3d.library + lib_desk: violet wall, bookcases whose books rattle and fall out,
snowy window + globe, teal front desk with a QUIET PLEASE sign). New character: the LIBRARIAN (tag 'SHHH').
Shape (02:00 UTC slot winners, 14 days: Batteries 2214 (10 s), ask DAD 1335, drum 1313 + Santa WATCHING 1223 'works on Dad too'):
kid fails 3x, escalating -> ONE calm bribe fixes it -> twist: the parent does the exact same thing, louder -> loop.
Hook:   medium: kid shouting '"MOM!! I'M / BEING QUIET!!"' paper storm, Mom blown sideways, librarian '*SHHHHH!!*' + caption
Beat 1: wide: #1 THE WHISPER VOICE '"Use your / WHISPER voice."' -> deep breath -> '"LIKE THIS?!?!"' glasses fly off -> '*SHHHHH!*'
Insert: macro shelf: #2 A GOOD BOOK '"IT'S ABOUT / DINOSAUR POOP!!"' -> books fall like dominos -> *THUNK!* -> cat '"...MEOW?!"'
Close-up: #3 kid '"SORRY!! I'LL / BE QUIETER!!"' (librarian bubble)
Twist:  medium: Mom '"Whisper... and / we get COCOA."' -> deep breath, everybody ducks -> tiny '"...ok."' -> '"Finally."'
        -> *RING RING!* -> DAD '"HELLO?! I / CAN'T TALK!!"' -> '"I'M IN THE / LIBRARY!!!"' PLOT TWIST: HE GOT IT FROM DAD.
        -> kid '"Shhhhh!"' -> hook loop."""
from eng3 import *
import sys, subprocess, random
import doodle
from doodle import INK, fl, ink
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes172 as DS
import scenes177 as OS
import scenes137 as PH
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
KIDC, MOM, DADC = DB.KIDC, DB.MOM, DB.DADC
LIB = dict(doodle.NMOM, hair=hx('d8552e'), shirt=hx('19b5d8'), pants=hx('2a3a6a'), glasses=hx('ffc93c'), tag='SHHH')
LIBN = {k: v for k, v in LIB.items() if k != 'glasses'}      # after the blast took her glasses
N = 720
GND = DB.GND
MX, KX, LX = 832, 1092, 1468

CAPS = {'p1': [[("HIS \"WHISPER\"", PURPLE)], [("IN THE LIBRARY:", OUT)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE GOT IT", OUT)], [("FROM DAD.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props + fx
def glasses(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for e in (-1, 1):
        ellipse(ctx, e * 30, 0, 25, 23); setc(ctx, (0.8, 0.95, 1, 0.4)); ctx.fill_preserve(); setc(ctx, INK); ctx.set_line_width(12); ctx.stroke_preserve(); setc(ctx, GOLD); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(e * 54, -4); ctx.line_to(e * 74, -14); setc(ctx, GOLD); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def papers(ctx, x, y, u, n=12, spread=560, seed=3):
    """sheets + open books blown away from (x, y); u 0..1"""
    if not 0 < u < 1:
        return
    r = random.Random(seed)
    for k in range(n):
        a = r.uniform(-math.pi * 1.02, 0.06); d = spread * r.uniform(0.45, 1) * (1 - (1 - u) ** 2.2)
        px, py = x + d * math.cos(a), y + d * math.sin(a) * 0.95 + 520 * u * u
        ctx.save(); ctx.translate(px, py); ctx.rotate(r.uniform(-3, 3) + u * r.uniform(-7, 7)); q = r.uniform(20, 32); w = 0.55 + 0.45 * abs(math.sin(u * 9 + k))
        ctx.scale(w, 1)
        if k % 3:
            rect_r(ctx, -q, -q * 1.25, 2 * q, 2.5 * q, 3); fl(ctx, hx('ffffff'), 3)
            for j in range(3):
                ctx.move_to(-q * 0.6, -q * 0.6 + j * q * 0.55); ctx.line_to(q * 0.6, -q * 0.6 + j * q * 0.55)
            setc(ctx, (0.5, 0.6, 0.85, 0.8)); ctx.set_line_width(3); ctx.stroke()
        else:
            with HY.prop3d():
                rect_r(ctx, -q * 1.2, -q * 1.5, 2.4 * q, 3 * q, 5); fl(ctx, set3d.BOOKC[k % 8], 3)
                ctx.rectangle(-q * 0.7, -q, 1.4 * q, q * 0.4); setc(ctx, (1, 0.95, 0.75, 0.9)); ctx.fill()
        ctx.restore()


def sound(ctx, x, y, lf, R0=170, n=4, gap=86, a0=-0.62, a1=0.62, sides=(0, 1), al=0.9):
    """loud voice: thick rings travelling out from the head"""
    for e in sides:
        base = math.pi * e
        for k in range(n):
            u = ((lf * 0.07 + k / n) % 1); r = R0 + gap * n * u
            ctx.new_path(); ctx.arc(x, y, r, base + a0, base + a1)
            setc(ctx, (1, 0.86, 0.3, al * (1 - u))); ctx.set_line_width(15 - 8 * u); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def fallen(ctx, n, seed=2):
    r = random.Random(seed)
    for k in range(n):
        x = r.uniform(600, 1300); y = 1600 + r.uniform(0, 1) * 120
        set3d.flat_book(ctx, x, y, set3d.BOOKC[r.randrange(8)], r.uniform(80, 112), r.uniform(-0.25, 0.25))


# ------------------------------------------------------------------ people
def mom(ctx, lf, eye='smug', mouth='flat', p=None, x=MX, f_=1):
    b = DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)
    if (p or {}).get('noarms'):
        cover_ears(ctx, b, f_, MOM)
    return b


def kid(ctx, lf, eye='happy', mouth='shout', p=None, x=KX, f_=-1, red=0):
    ch = dict(KIDC, skin=mix(KIDC['skin'], hx('ff6a4a'), red)) if red else KIDC
    b = DB.person(ctx, ch, DB.KK, x, lf, 2, eye, mouth, p, f_)
    if (p or {}).get('noarms'):
        cover_ears(ctx, b, f_, ch)
    return b


def shout_pose(lf, amp=1.0):
    s = math.sin(lf * 0.9)
    return dict(lsh=132 + 8 * s * amp, lel=18, rsh=132 - 8 * s * amp, rel=18, torso=-4 + 1.5 * s, head=-5)


EARS = dict(noarms=1)          # arms drawn by cover_ears()


def cover_ears(ctx, b, f_, ch):
    """both hands pressed on the ears, elbows out"""
    R = b['R']; cx, cy = b['head']
    for e in (-1, 1):
        hx_, hy_ = fpoint(b, f_, e * 0.98, 0.14); sx, sy = cx + e * R * 0.5, cy + R * 1.2
        ctx.new_path(); ctx.move_to(sx, sy); ctx.curve_to(sx + e * R * 0.35, sy + R * 0.05, hx_ + e * f_ * 0 + (1 if hx_ > cx else -1) * R * 0.4, (sy + hy_) / 2 + R * 0.2, hx_, hy_ + R * 0.12) if (hx_ > cx) == (e > 0) else ctx.curve_to(sx + e * R * 0.35, sy + R * 0.05, 2 * cx - hx_ + e * R * 0.4, (sy + hy_) / 2 + R * 0.2, *fpoint(b, f_, -e * 0.98, 0.24))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(R * 0.34); ctx.stroke_preserve(); setc(ctx, ch['shirt']); ctx.set_line_width(R * 0.27); ctx.stroke()
    for e in (-1, 1):
        hx_, hy_ = fpoint(b, f_, e * 0.98, 0.14); ellipse(ctx, hx_, hy_, R * 0.2, R * 0.25); fl(ctx, ch['skin'], 4)


def inhale_fx(ctx, c, x=None, y=1120, n=6):
    """air rushing into the kid's mouth (drawn behind everybody)"""
    x = x or KX
    for q in range(n):
        v = (c * 0.08 + q / n) % 1; a = math.pi + 0.35 + (math.pi - 0.7) * q / (n - 1); r = 400 - 230 * v
        ctx.move_to(x + r * math.cos(a), y + r * math.sin(a)); ctx.line_to(x + (r + 60) * math.cos(a), y + (r + 60) * math.sin(a))
    setc(ctx, (1, 1, 1, 0.95)); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def librarian(ctx, lf, eye='smug', mouth='flat', p=None, duck=0.0, glass=True, jolt=0.0, shh=False):
    ch = LIB if glass else LIBN
    ctx.save(); ctx.rectangle(-2000, -2000, 8000, 2000 + set3d.FLOOR); ctx.clip()
    b = DB.person(ctx, ch, 1.02, LX, lf, 5, eye, mouth, p, -1, GND - 92 + 330 * duck)
    if (p or {}).get('noarms'):
        cover_ears(ctx, b, -1, ch)
    ctx.restore()
    if shh:        # finger on the lips
        mx, my = fpoint(b, -1, 0.14, 0.5); R = b['R']
        rect_r(ctx, mx - R * 0.075, my - R * 0.26, R * 0.15, R * 0.5, R * 0.07); fl(ctx, LIB['skin'], 4)
        ellipse(ctx, mx + R * 0.03, my + R * 0.3, R * 0.2, R * 0.17); fl(ctx, LIB['skin'], 4)
    with HY.prop3d():
        set3d.lib_desk(ctx, lf, jolt)
    return b


def desk_hands(ctx, lf, b):
    for dx in (-46, 60):
        hand(ctx, LIB, LX + dx, set3d.DESK[2] - 8, 22)


def room(lf, shake=0.0, missing=0.0, floor=0):
    def fn(c):
        set3d.library(c, lf, shake, missing)
        if floor:
            fallen(c, floor)
    return fn


def set_fg(c):     # out-of-focus potted plant bottom-left
    rect_r(c, 742, 1840, 130, 200, 26); c.set_source_rgba(1.0, 0.75, 0.2, 1); c.fill()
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
    HOOKCAM = (1110, 1120, 0.92)
SHH1 = 52


def s1(f, lf=None):
    lf = f if lf is None else lf
    yell = lf < SHH1

    def chars(ctx):
        shadows(ctx, [(MX, 140), (KX, 120)])
        if yell:
            papers(ctx, KX, 1120, 0.12 + 0.88 * ((lf + 6) % 46) / 46, 18, 620, 3 + (lf + 6) // 46)
        b = librarian(ctx, lf, 'glare', 'forced' if yell else 'open', dict(head=3 * math.sin(lf * 1.3), **(EARS if yell else dict(rsh=70, rel=100))), jolt=1.0 if yell else 0, shh=not yell)
        if yell:
            mom(ctx, lf, 'shock', 'wavy', dict(torso=-11 + 2 * math.sin(lf * 1.1), head=-9, lsh=-60, lel=-20, rsh=74, rel=50))
        else:
            mom(ctx, lf, 'shock', 'forced', dict(lsh=14, rsh=58, rel=70, head=3 * math.sin(lf * 0.9)))
        k = kid(ctx, lf, 'happy' if yell else 'normal', ('shout' if (lf // 6) % 5 != 4 else 'open') if yell else 'grin', shout_pose(lf) if yell else dict(lsh=20, rsh=20, head=3))
        if yell:
            sound(ctx, *k['head'], lf)
        else:
            vlines(ctx, b['head'][0], b['head'][1], b['R'] * 1.3, b['R'] * 1.6, -2.6, -0.5, 6, 9)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        if yell:
            label2(ctx, "\"MOM!! I'M", "BEING QUIET!!\"", WHITE, 1 if lf == f else pop(lf, 0, 5), 140, col2=GOLD, y=1412)
        else:
            label(ctx, "*SHHHHH!!*", 540, 1430, 165, CYAN, -0.03, pop(lf, SHH1, SHH1 + 5))
    return hyb(f, (HOOKCAM[0], HOOKCAM[1], HOOKCAM[2] + 0.03 * eio(lf / 90)), room(lf, 0.8 if yell else 0), chars, txt, shake=3 if yell else shake_at(lf, [SHH1], 6, 6), fg=False)


# ------------------------------------------------------------------ shot 2: wide - #1 the whisper voice
SAY2, INH2, LIKE2, SHH2 = 8, 46, 62, 102


def s2(f):
    c = f - 90   # 0..129
    blast = LIKE2 <= c < SHH2

    def chars(ctx):
        shadows(ctx, [(MX, 140), (KX, 120)])
        if blast:
            papers(ctx, KX + 60, 1120, (c - LIKE2 + 1) / 44, 24, 700, 8)
        if INH2 <= c < LIKE2:
            inhale_fx(ctx, c)
        if c < LIKE2:
            librarian(ctx, c, 'smug', 'flat' if c < INH2 else 'smile', dict(lsh=40, lel=40, rsh=40, rel=40))
            mom(ctx, c, 'happy' if c < SAY2 else 'normal', ('open' if (c // 5) % 2 else 'smile') if SAY2 <= c < SAY2 + 28 else 'smile', dict(torso=9 * spring(c, 4, 10), head=6, rsh=62, rel=80, lsh=10))
        elif blast:
            e = math.exp(-(c - LIKE2) * 0.05)
            lb = librarian(ctx, c, 'shock', 'wavy', dict(torso=-12 * e, head=-8 * e, lsh=120, lel=10, rsh=120, rel=10), glass=False, jolt=1)
            mom(ctx, c, 'closed' if c < LIKE2 + 14 else 'shock', 'forced', dict(torso=-13 * e - 3, head=-10 * e, lsh=-80, lel=-10, rsh=-60, rel=-20), x=MX - 10 * e)
        else:
            librarian(ctx, c, 'glare', 'open', dict(head=3 * math.sin(c * 1.1), rsh=70, rel=100), glass=False, shh=True)
            mom(ctx, c, 'closed', 'wavy', dict(head=8, rsh=110, rel=62))
        u = clamp((c - INH2) / 14)
        if c < INH2:
            k = kid(ctx, c, 'normal', 'smile', dict(head=8 * math.sin(c * 0.35) if c > SAY2 + 14 else 0, torso=2))
        elif c < LIKE2:
            k = kid(ctx, c, 'closed', 'flat', dict(torso=-9 * u, head=-9 * u, lsh=-30 * u, rsh=-30 * u))
        elif blast:
            k = kid(ctx, c, 'happy', 'shout', dict(shout_pose(c, 1.4), torso=8))
        else:
            k = kid(ctx, c, 'normal', 'grin', dict(head=-5))
        if blast:
            sound(ctx, *k['head'], c, 180, 5, 90)
        if c >= LIKE2:
            u = clamp((c - LIKE2) / 26)            # the glasses fly up and land on the globe
            glasses(ctx, lerp(LX - 20, 1062, u), lerp(1030, 1000, u) - 260 * math.sin(math.pi * u), 0.9, -9.4 * u)

    def txt(ctx):
        label(ctx, "#1: THE WHISPER VOICE", 540, 330, 92, WHITE, 0.02, pop(c, 0, 6))
        if SAY2 <= c < INH2:
            label2(ctx, "\"Use your", "WHISPER voice.\"", WHITE, pop(c, SAY2, SAY2 + 5), 124, col2=PINK, y=1412)
        elif blast:
            label2(ctx, "\"LIKE", "THIS?!?!\"", WHITE, pop(c, LIKE2, LIKE2 + 4), 165, col2=GOLD, y=1410)
        elif c >= SHH2:
            label(ctx, "*SHHHHH!!*", 540, 1430, 155, CYAN, -0.03, pop(c, SHH2, SHH2 + 5))
    return hyb(f, (1128, 1306, 1.07 + 0.05 * eio(c / 130)), room(c, math.exp(-(c - LIKE2) * 0.03) if blast else 0, 0.10 if c >= LIKE2 + 8 else 0, 4 if c >= LIKE2 + 24 else 0), chars, txt, shake=max(3 if blast else 0, shake_at(c, [LIKE2], 14, 16)), fg=False)


# ------------------------------------------------------------------ shot 3: macro insert - #2 a good book
SAY3, DOM3, THK3, MEW3 = 8, 40, 66, 76
SPINES = [("NAPS", 96, 560), ("SPACE", 112, 640), ("BIRDS", 88, 590), ("MOON", 118, 660), ("COWS", 100, 570), ("DINO", 120, 650), ("SOUP", 96, 600)]


def s3(f):
    c = f - 220   # 0..107
    loud = SAY3 <= c < THK3

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, False
        z = 1 + 0.04 * eio(c / 108); r = random.Random(f)
        sh = 5 if loud else shake_at(c, [THK3], 12, 18)
        ctx.save(); ctx.translate(540 + r.uniform(-1, 1) * sh, 900 + r.uniform(-1, 1) * sh); ctx.scale(z, z); ctx.translate(-540, -900)
        ctx.rectangle(-100, -100, 1280, 2120); lin(ctx, 0, 0, 0, 1920, [(0, hx('7a3e1e')), (0.6, hx('b06a34')), (1, hx('8a4a22'))]); ctx.fill()
        # row below (book tops), boards
        for k in range(11):
            set3d.book(ctx, -60 + 112 * k, 2100, 104, 440 + 60 * (k * 7 % 3), set3d.BOOKC[(k * 3 + 1) % 8])
        for y_ in (430, 1300):
            ctx.rectangle(-100, y_, 1280, 74); lin(ctx, 0, y_, 0, y_ + 74, [(0, hx('ffe0a8')), (0.25, hx('f0b060')), (1, hx('b06a2c'))]); ctx.fill()
            ctx.rectangle(-100, y_ + 74, 1280, 40); lin(ctx, 0, y_ + 74, 0, y_ + 114, [(0, (0.2, 0.05, 0.1, 0.5)), (1, (0.2, 0.05, 0.1, 0))]); ctx.fill()
        base = 1300
        # books: rattle, then domino from right to left onto the cat
        x = 330
        for i, (t, w, h) in enumerate(SPINES):
            t0 = DOM3 + (len(SPINES) - 1 - i) * 3.6
            a = -0.40 * eio(clamp((c - t0) / 7)) - (0.03 * math.sin((c - t0) * 0.9) * math.exp(-(c - t0) * 0.12) if c > t0 + 7 else 0)
            jig = 1 if SAY3 <= c < t0 else 0
            a += jig * 0.025 * math.sin(c * 1.7 + i * 2); dy = jig * 16 * abs(math.sin(c * 1.1 + i * 1.3))
            col = set3d.BOOKC[(i * 3 + 2) % 8]
            set3d.book(ctx, x + 70 * clamp(-a / 0.4) * 0.6, base - dy, w, h, col, a, True)
            ctx.save(); ctx.translate(x + 42 * clamp(-a / 0.4), base - dy); ctx.rotate(a); ctx.translate(w / 2, -h * 0.48); ctx.rotate(-math.pi / 2)
            ctx.select_font_face("Lilita One"); ctx.set_font_size(w * 0.66); e = ctx.text_extents(t); ctx.move_to(-e.x_advance / 2, w * 0.22); ctx.text_path(t)
            setc(ctx, (0.2, 0.05, 0.15, 0.6)); ctx.set_line_width(8); ctx.stroke_preserve(); setc(ctx, hx('fff6d8')); ctx.fill(); ctx.restore()
            x += w + 5
        # the library cat asleep at the end of the row
        soft3d.ON[0], sketch.ON[0] = False, True
        hit = c >= THK3; sq = math.exp(-(c - THK3) * 0.2) if hit else 0
        ctx.save(); ctx.translate(196, base - 4 - (60 * math.sin(math.pi * clamp((c - THK3) / 12)) if hit else 0)); ctx.scale(1 - 0.18 * sq, 1 + 0.22 * sq)
        DS.cat(ctx, 0, 0, 1.62, c, 1.0 if hit else 0.0, 1.0 if c >= MEW3 and c < MEW3 + 18 else (0.5 if hit else 0.0), 1); ctx.restore()
        if not hit:
            for k in range(3):
                ph = (c * 0.02 + k / 3) % 1
                ctx.select_font_face("Lilita One"); ctx.set_font_size(46 + 14 * k); ctx.move_to(250 + 50 * ph, 1060 - 150 * ph); setc(ctx, (1, 1, 1, 0.9 * (1 - ph))); ctx.show_text("z")
        elif c < THK3 + 10:
            vlines(ctx, 230, 1180, 190, 250, -2.7, -0.4, 7, 12, GOLD)
        ctx.restore()
        if loud:
            sound(ctx, 1230, 900, c, 180, 5, 210, math.pi - 0.75 - math.pi, 0.75, sides=(1,))
        soft3d.ON[0], sketch.ON[0] = old
        label(ctx, "#2: A GOOD BOOK", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if SAY3 <= c < THK3:
            label2(ctx, "\"IT'S ABOUT", "DINOSAUR POOP!!\"", WHITE, pop(c, SAY3, SAY3 + 4), 132, col2=GOLD, y=1440)
        elif THK3 <= c < MEW3:
            label(ctx, "*THUNK!*", 540, 1450, 160, RED, -0.03, pop(c, THK3, THK3 + 3))
        elif c >= MEW3:
            label(ctx, "\"...MEOW?!\"", 540, 1450, 150, ORANGE, 0.02, pop(c, MEW3, MEW3 + 5))
        if c >= 22 and c < THK3 + 4:
            life.react_bubble(ctx, LIBN, P(eye='shock', mouth='wavy', head=0), c, 22, 250, 630, 118, CYAN)
    return hyb(f, (1150, 1150, 1.8), room(c), lambda ctx: None, txt, fg=False, blur_bg=14)


# ------------------------------------------------------------------ shot 4: close-up - sorry!!
YELL4 = 14


def s4(f):
    c = f - 328   # 0..67

    def chars(ctx):
        pass

    def txt(ctx):
        old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
        y_ = c >= YELL4; e = math.exp(-(c - YELL4) * 0.06) if y_ else 0
        cx, cy, Rt = 540 + (6 * math.sin(c * 2.6) * (0.35 + e) if y_ else 0), 985 - (26 * spring(c, YELL4, 9) if y_ else -14 * clamp(c / 12)), 205
        if y_:
            sound(ctx, cx, cy, c, 240, 4, 120)
            papers(ctx, 540, 1000, 0.1 + 0.9 * (c - YELL4) / 60, 22, 900, 21)
        face(ctx, KIDC, P(eye=('closed' if c > 5 else 'normal') if not y_ else 'happy', mouth='flat' if not y_ else ('shout' if (c // 6) % 5 else 'open'), head=0), cx, cy, Rt, (0.04 if y_ else 0.02) * math.sin(c * 0.6), -1)
        if c >= YELL4 + 14:
            life.react_bubble(ctx, MOM, P(eye='shock' if c % 30 < 20 else 'closed', mouth='forced', head=0), c, YELL4 + 14, 235, 560, 128, PINK)
        soft3d.ON[0], sketch.ON[0] = old
        label(ctx, "#3: THE APOLOGY", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if y_:
            label2(ctx, "\"SORRY!! I'LL", "BE QUIETER!!\"", WHITE, pop(c, YELL4, YELL4 + 4), 138, col2=GOLD, y=1410)
    return hyb(f, (1000, 1100, 1.7), room(c, 1 if c >= YELL4 else 0, 0.3), chars, txt, fg=False, blur_bg=14, shake=shake_at(c, [YELL4], 14, 14))


# ------------------------------------------------------------------ shot 5: the cocoa deal
SAY5, INH5, OK5, FIN5 = 10, 56, 84, 116


def s5(f):
    c = f - 396   # 0..157

    def chars(ctx):
        shadows(ctx, [(MX, 140), (KX, 120)])
        brace = spring(c, INH5 + 4, 9) * (1 - spring(c, OK5 + 16, 12)) if c >= INH5 + 4 else 0
        j = 2 * math.sin(c * 1.9) * brace
        if INH5 <= c < OK5:
            inhale_fx(ctx, c)
        # librarian ducks behind the desk, then rises with a happy tear
        calm = c >= FIN5
        librarian(ctx, c, 'glare' if c < INH5 else ('shock' if not calm else 'happy'), 'flat' if not calm else ('open' if (c // 6) % 2 and c < FIN5 + 20 else 'smile'),
                  dict(EARS, head=j) if brace > 0.3 else (dict(lsh=70, lel=95, rsh=70, rel=95) if calm else dict(lsh=30, lel=40, rsh=30, rel=40)), duck=0.42 * brace, glass=False)
        if brace > 0.3:
            mom(ctx, c, 'closed', 'forced', dict(EARS, torso=-8, head=j))
        elif c < INH5:
            mom(ctx, c, 'smug', ('open' if (c // 5) % 2 else 'smile') if SAY5 <= c < SAY5 + 34 else 'smile', dict(torso=8 * spring(c, 2, 12), head=6, rsh=74, rel=76, lsh=10))
        else:
            mom(ctx, c, 'shock' if c < FIN5 - 4 else 'happy', 'open' if c < FIN5 - 4 else 'smile', dict(lsh=20, rsh=20, head=3))
        u = clamp((c - INH5) / 22)
        if c < INH5:
            k = kid(ctx, c, 'normal' if c < 24 else 'shock', 'flat' if c < 24 else 'grin', dict(head=-4, lsh=20, rsh=20))
            if c >= 26:
                DB.sparkle_eyes(ctx, k, c)
        elif c < OK5:
            s = 1.5 * math.sin(c * 2.2) * u
            k = kid(ctx, c, 'closed', 'flat', dict(torso=-13 * u + s, head=-10 * u, lsh=-44 * u, rsh=-44 * u, lel=-20, rel=-20), red=0.35 * u)
        else:
            k = kid(ctx, c, 'smug' if c < FIN5 else 'happy', 'open' if c < OK5 + 10 else 'smile', dict(lsh=16, rsh=62, rel=86, torso=3, head=4))
        if calm:
            for q in range(3):
                sparkle(ctx, LX - 130 + 120 * q, 900 + 24 * math.sin(c * 0.2 + q), 17 + 5 * math.sin(c * 0.3 + q), GOLD)

    def txt(ctx):
        if SAY5 <= c < INH5:
            label2(ctx, "\"WHISPER... and", "we get COCOA.\"", WHITE, pop(c, SAY5, SAY5 + 5), 126, col2=PINK, y=1412)
        elif OK5 <= c < FIN5:
            label(ctx, "\"...ok.\"", 540, 1425, 84, LIME, 0, pop(c, OK5, OK5 + 6))
        elif c >= FIN5:
            label(ctx, "\"FINALLY.\"", 540, 1430, 145, CYAN, -0.02, pop(c, FIN5, FIN5 + 5))
    return hyb(f, (1126, 1304, 1.10 + 0.05 * eio(c / 130)), room(c, 0, 0.22, 7), chars, txt, fg=False)


# ------------------------------------------------------------------ shot 6: RING RING
RNG6, HEL6, LIB6, SHH6 = 4, 26, 64, 108
DXX = 1248


def s6(f):
    c = f - 554   # 0..137
    loud = HEL6 <= c < SHH6

    def chars(ctx):
        j = math.sin(c * 1.5)
        dx = lerp(1250, DXX, 1)
        shadows(ctx, [(770, 140), (998, 120), (dx, 150)])
        if loud:
            papers(ctx, dx - 60, 1080, ((c - HEL6) % 38 + 1) / 42, 28, 760, 30 + (c - HEL6) // 38)
        e = math.exp(-((c - HEL6) % 38) * 0.05) if loud else 0
        if c < HEL6:
            librarian(ctx, c, 'shock', 'flat', dict(lsh=30, lel=40, rsh=30, rel=40, head=-3), glass=False)
        elif loud:
            librarian(ctx, c, 'shock', 'shout', dict(EARS, head=3 * j), duck=0.10, glass=False, jolt=1)
        else:
            librarian(ctx, c, 'closed', 'wavy', dict(head=-16, torso=-12, lsh=30, lel=60, rsh=30, rel=60), duck=0.22, glass=False)
        if c < HEL6:
            mom(ctx, c, 'shock', 'flat', dict(head=4), x=770)
            kid(ctx, c, 'shock', 'open', dict(head=-3), x=998, f_=1)
        elif loud:
            mom(ctx, c, 'closed', 'forced', dict(torso=-10 * e - 4, head=-10 * e, lsh=-70, lel=-10, rsh=-50, rel=-20), x=770 - 8 * e)
            kid(ctx, c, 'shock', 'wavy' if c < LIB6 + 16 else 'flat', dict(EARS, torso=-10 * e, head=-6 * e) if c < LIB6 + 16 else dict(head=2), x=998, f_=1)
        else:
            mom(ctx, c, 'smug', 'flat', dict(head=4, lsh=60, lel=100, rsh=60, rel=100), x=770)
            b = kid(ctx, c, 'glare', 'open', dict(rsh=66, rel=96, torso=5, head=3 * math.sin(c * 0.7)), x=998, f_=1)
            mx, my = fpoint(b, 1, 0.14, 0.5); R = b['R']
            rect_r(ctx, mx - R * 0.075, my - R * 0.26, R * 0.15, R * 0.5, R * 0.07); fl(ctx, KIDC['skin'], 4); ellipse(ctx, mx, my + R * 0.3, R * 0.2, R * 0.17); fl(ctx, KIDC['skin'], 4)
        # ---- Dad
        if c < HEL6:
            up = spring(c, HEL6 - 8, 8)
            d = DB.dad(ctx, c, 'normal' if c < 14 else 'happy', 'smile', dict(rsh=lerp(60, 96, up), rel=lerp(60, 100, up), lsh=14), x=dx, f_=-1)
            PH.phone(ctx, d['front'][0], d['front'][1] - 30, 1.15, 0.1, ring=1.0 if c >= RNG6 else 0, col=RED); hand(ctx, DADC, *d['front'], 22)
        else:
            d = DB.dad(ctx, c, ('happy' if c < LIB6 else 'closed') if loud else 'shock', ('shout' if (c // 6) % 5 else 'open') if loud else 'flat', dict(lsh=120 + 8 * j if loud else 14, lel=20, rsh=96, rel=100, torso=7 if loud else -2, head=2 * j if loud else 0), x=dx, f_=-1)
            PH._F[0] = c
            d['skin'] = DADC['skin']; PH.phone_at_ear(ctx, d, -1, RED)
        if loud:
            sound(ctx, *d['head'], c, 190, 6, 100)

    def txt(ctx):
        if RNG6 <= c < HEL6:
            label(ctx, "*RING RING!!*", 540, 1430, 150, RED, 0.03, pop(c, RNG6, RNG6 + 4))
        elif HEL6 <= c < LIB6:
            label2(ctx, "\"HELLO?! I", "CAN'T TALK!!\"", WHITE, pop(c, HEL6, HEL6 + 4), 146, col2=ORANGE, y=1410)
        elif LIB6 <= c < SHH6:
            label2(ctx, "\"I'M IN THE", "LIBRARY!!!\"", WHITE, pop(c, LIB6, LIB6 + 4), 160, col2=GOLD, y=1410)
        elif c >= SHH6:
            label(ctx, "\"Shhhhh!\"", 540, 1430, 130, CYAN, -0.02, pop(c, SHH6, SHH6 + 5))
        if c >= LIB6 + 8:
            card(ctx, 'p2', f, 554 + LIB6 + 8, 690)
    return hyb(f, (1112, 1300, 1.06 + 0.03 * eio(c / 130)), room(c, (0.7 + 0.5 * (c >= LIB6)) if loud else 0, 0.22 if c < HEL6 + 8 else (0.45 if c < LIB6 + 6 else 0.75), 7 if c < HEL6 + 18 else (11 if c < LIB6 + 14 else 16)), chars, txt, shake=max(3.5 if loud else 0, shake_at(c, [HEL6, LIB6], 14, 18)), fg=False)


def s_loop(f):
    return s1(f, f - 692 + 2)


SHOTS = [(0, s1), (90, s2), (220, s3), (328, s4), (396, s5), (554, s6), (692, s_loop)]
CUTS = [90, 220, 328, 396, 554, 692]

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
                        "-i", "out/loud_whisper_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
