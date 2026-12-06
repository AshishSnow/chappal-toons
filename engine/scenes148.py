"""'BEDTIME: ONE MORE STORY'. Original, general-audience comedy short, 22s (cosy winter kid's bedroom, night).
Shape (winner of the 10:00 UTC / 15:30 IST slot: neighbor's lights 2289, frozen turkey 1726, frozen car 1622):
the grown-up tries EVERYTHING (3 escalating fails) -> someone else does it in ONE move -> twist + loop.
Hook:   bedroom medium: the kid BOUNCING on his bed, wide awake, arms up; Mom slumped by the bed, droopy eyes, a pile
        of storybooks + an empty milk mug at her feet. "ONE MORE STORY!!" + caption 'BEDTIME AT OUR HOUSE:'
Beat 0: wide '8:00 PM' Mom closes the book *clap* "The END. Goodnight!" -> kid pops up *BOING!* "AGAIN!!"
Beat 1: low-angle Dutch montage #1 WARM MILK *gulp gulp* "...MORE!!" / #2 THE LULLABY Mom sings softly -> kid sings
        LOUDER, standing on the bed / #3 LIGHTS OFF *click* -> two huge eyes in the dark "...I'm AWAKE." (Dad bubble)
Insert: macro: the wall clock hands spin 8:00 -> 11:47 *tick tick tick*
Close-up (the one face shot): Mom "I... GIVE... UP!!" (shout)
Wide:   Dad strolls in in pyjamas with a fat grey book TAX RULES VOL. 3 "Let me try." -> opens it: "Section 4, part B,
        line 12..." -> the kid's eyes droop -> *FWUMP* asleep; Mom slides down asleep; the dog snores.
        PLOT TWIST: DAD READ THE TAX RULES. Dad, smug: "ONE page."
End:    Dad yawns... the book slips *THUD!* -> the kid's eyes snap open *ZING!* -> "AGAIN!!" -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
import numpy as np, cv2
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes134 as BR
import scenes140 as R
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = R._F
cam = R.cam
eio = R.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
GREY = hx('9aa3b5')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('7fb2ff'), pants=hx('3d7bff'), shoes=hx('ffffff'))
DAD = dict(doodle.DAD, shirt=hx('3fd6a0'), pants=hx('2f6f8a'), shoes=hx('7a4a2c'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('8a3cff'), shoes=hx('ffc93c'))
R.KID = KID; R.DAD = DAD; R.MOM = MOM
N = 660
FLOOR, GND = BR.FLOOR, BR.GND
KK, KM, KD = R.KK, R.KM, R.KD
BEDX = 430
BEDG = FLOOR - 250          # kid's feet line when standing/sitting on the mattress
CLX, CLY = 960, 760         # wall clock

CAPS = {'p1': [[("BEDTIME", OUT)], [("AT OUR HOUSE:", PURPLE)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD READ THE ", OUT), ("TAX RULES.", GOLD)]]}
scenes13.CAPS = CAPS
card = _card13

kid, mom, dad, stand, limp = R.kid, R.mom, R.dad, R.stand, R.limp


# ------------------------------------------------------------------ props
def clock(ctx, x, y, r, hh, mm, lf=0):
    ellipse(ctx, x, y, r + 14, r + 14); fl(ctx, PINK, 5)
    ellipse(ctx, x, y, r, r); fl(ctx, hx('fffaf0'), 4)
    for j in range(12):
        a = j * math.pi / 6
        ctx.move_to(x + 0.8 * r * math.sin(a), y - 0.8 * r * math.cos(a)); ctx.line_to(x + 0.9 * r * math.sin(a), y - 0.9 * r * math.cos(a))
    ink(ctx, max(3, r * 0.06)); ctx.stroke()
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    ctx.move_to(x, y); ctx.line_to(x + 0.5 * r * math.sin(ah), y - 0.5 * r * math.cos(ah)); ink(ctx, r * 0.1); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x + 0.75 * r * math.sin(am), y - 0.75 * r * math.cos(am)); setc(ctx, RED); ctx.set_line_width(r * 0.06); ctx.stroke()
    ellipse(ctx, x, y, r * 0.08, r * 0.08); setc(ctx, INK); ctx.fill()


def storybook(ctx, x, y, s=1.0, a=0.0, col=ORANGE, open_=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    if open_:
        poly(ctx, [(-90, -50), (0, -40), (0, 40), (-90, 30)]); fl(ctx, WHITE, 4)
        poly(ctx, [(90, -50), (0, -40), (0, 40), (90, 30)]); fl(ctx, WHITE, 4)
        for j in range(3):
            ctx.move_to(-75, -26 + 18 * j); ctx.line_to(-15, -20 + 18 * j)
            ctx.move_to(15, -20 + 18 * j); ctx.line_to(75, -26 + 18 * j)
        setc(ctx, (0.6, 0.6, 0.7)); ctx.set_line_width(4); ctx.stroke()
        rect_r(ctx, -96, 28, 192, 14, 5); fl(ctx, col, 3)
    else:
        rect_r(ctx, -70, -50, 140, 100, 10); fl(ctx, col, 4)
        sparkle(ctx, 0, -4, 20, YEL)
    ctx.restore()


def taxbook(ctx, x, y, s=1.0, a=0.0, open_=False):
    """fat grey book; (x,y) centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    if open_:
        poly(ctx, [(-120, -70), (0, -56), (0, 62), (-120, 50)]); fl(ctx, hx('fbfbf6'), 4)
        poly(ctx, [(120, -70), (0, -56), (0, 62), (120, 50)]); fl(ctx, hx('fbfbf6'), 4)
        for j in range(6):
            ctx.move_to(-104, -48 + 16 * j); ctx.line_to(-14, -40 + 16 * j)
            ctx.move_to(14, -40 + 16 * j); ctx.line_to(104, -48 + 16 * j)
        setc(ctx, (0.55, 0.55, 0.6)); ctx.set_line_width(3); ctx.stroke()
        rect_r(ctx, -126, 48, 252, 26, 6); fl(ctx, GREY, 4)
    else:
        rect_r(ctx, -100, -130, 200, 260, 12); fl(ctx, GREY, 5)
        rect_r(ctx, 70, -122, 22, 244, 6); setc(ctx, hx('fbfbf6')); ctx.fill()
        text(ctx, "TAX", -12, -48, 54, hx('3a3f4f'), ow=0, shadow=False)
        text(ctx, "RULES", -12, 8, 46, hx('3a3f4f'), ow=0, shadow=False)
        text(ctx, "VOL. 3", -12, 70, 30, hx('3a3f4f'), ow=0, shadow=False)
    ctx.restore()


def mug(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(30, -30, 16, -math.pi / 2, math.pi / 2); setc(ctx, BLUE); ctx.set_line_width(8); ctx.stroke()
    rect_r(ctx, -30, -60, 60, 60, 10); fl(ctx, BLUE, 4)
    ellipse(ctx, 0, -60, 28, 7); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


def note(ctx, x, y, s=1.0, col=PURPLE):
    ellipse(ctx, x, y, 22 * s, 16 * s, -0.4); fl(ctx, col, 3)
    rect_r(ctx, x + 14 * s, y - 80 * s, 8 * s, 80 * s, 3); setc(ctx, INK); ctx.fill()
    poly(ctx, [(x + 18 * s, y - 80 * s), (x + 48 * s, y - 60 * s), (x + 44 * s, y - 48 * s), (x + 18 * s, y - 64 * s)]); setc(ctx, INK); ctx.fill()


def zzz(ctx, x, y, lf, col=BLUE, s=1.0):
    for j in range(3):
        ph = (lf * 0.04 + j / 3) % 1
        text(ctx, "z", x + 70 * ph * s + 20 * j, y - 180 * ph * s, (34 + 16 * j) * s, col, ow=6, shadow=False)


def blanket(ctx):
    rect_r(ctx, 300, FLOOR - 290, 400, 200, 30); fl(ctx, hx('8a7cff'), 5)
    for j in range(4):
        sparkle(ctx, 360 + j * 90, FLOOR - 200 + 20 * (j % 2), 14, YEL)


def book_pile(ctx, x, n=5):
    cols = (ORANGE, GREEN, BLUE, PINK, GOLD, MINT)
    for j in range(n):
        storybook(ctx, x + 10 * math.sin(j * 2.1), FLOOR + 90 - 44 * j, 0.8, 0.06 * math.sin(j * 1.7), cols[j % 6])


def room(ctx, lf, door=0.85, hh=11, mm=47):
    R.room(ctx, lf, False, bed_mess=False, door_ang=door)
    clock(ctx, CLX, CLY, 70, hh, mm)


def blurred(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


def kid_up(ctx, lf, eye='sparkle', mouth='grin', p=None, jump=0.0, x=BEDX):
    """kid standing on the mattress (legs behind the blanket when jump == 0)"""
    q = dict(rsh=160, rel=-10, lsh=160, lel=-10)
    q.update(p or {})
    return kid(ctx, lf, eye, mouth, p=q, x=x, f_=1, g=BEDG - jump)


def kid_down(ctx, lf, eye='closed', mouth='smile', u=1.0):
    """kid lying with his head on the pillow, blanket up to the chin"""
    face(ctx, KID, P(eye=eye, mouth=mouth), 300, FLOOR - 330, 62, -0.25, 1)
    blanket(ctx)


def slumped_mom(ctx, lf, x=880, eye='smug', mouth='wavy', flop=0.35):
    """Mom sagging against the wall/bed, exhausted"""
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=8 + br['torso'], head=14 + br['head'], rot=-18 * flop,
             lsh=10, lel=-6, rsh=40, rel=-60, lkn=-10, rkn=-10)
    return stand(ctx, MOM, x, KM, P(**q), -1, GND + 30 * flop)


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (700, 1230, 1.0)


def hook_scene(ctx, lf):
    room(ctx, lf)
    book_pile(ctx, 1010, 5)
    mug(ctx, 1110, FLOOR + 120, 1.0, 1.2)
    m = slumped_mom(ctx, lf)
    storybook(ctx, m['front'][0] - 20, m['front'][1] + 10, 0.8, 0.4, PURPLE)
    sweat(ctx, m['head'][0] + m['R'] * 1.05, m['head'][1] - m['R'] * 0.5, lf, 0.6)
    jump = abs(math.sin(lf * 0.32)) * 95
    k = kid_up(ctx, lf, 'sparkle', 'shout', jump=jump)
    blanket(ctx)
    if jump < 30:
        for sd in (-1, 1):
            ctx.move_to(BEDX + sd * 120, FLOOR - 300); ctx.line_to(BEDX + sd * 170, FLOOR - 340)
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(8); ctx.stroke()
    return k, m


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.04 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 5, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"ONE MORE", "STORY!!\"", WHITE, t, 130, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: wide - 8:00 PM, the end... AGAIN!!
CLAP2, UP2 = 22, 52


def s2(ctx, f):
    c = f - 60   # 0..89
    cam_ = (760, 1300, 0.86 + 0.03 * c / 90)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [UP2], 6, 8), f)
    R.room(ctx, c, False, bed_mess=False, door_ang=0.85)
    clock(ctx, CLX, CLY, 70, 8, 0)
    m = mom(ctx, c, 'happy', 'smile' if c < CLAP2 else 'grin', x=860, f_=-1,
            p=dict(rsh=90, rel=-40, lsh=90, lel=-40) if c < CLAP2 else dict(rsh=lerp(90, 20, spring(c, CLAP2, 6)), rel=-20, lsh=150, lel=-20))
    mx, my = m['front']
    if c < CLAP2:
        storybook(ctx, mx - 30, my - 30, 0.9, 0, ORANGE, open_=True)
    else:
        storybook(ctx, mx - 10, my - 10, 0.8, 0.2, ORANGE)
    if c < UP2:
        kid_down(ctx, c, 'closed' if c < UP2 - 8 else 'normal', 'smile')
    else:
        u = spring(c, UP2, 6)
        kid_up(ctx, c, 'sparkle', 'shout', jump=60 * (1 - u) + 40 * u, p=dict(rsh=lerp(14, 165, u), lsh=lerp(14, 165, u)))
        blanket(ctx)
    ctx.restore()
    label(ctx, "8:00 PM", 540, 330, 96, WHITE, 0.02, pop(c, 0, 4))
    if c < CLAP2:
        label(ctx, "\"...and they lived happily...\"", 540, 1440, 76, WHITE, -0.02, pop(c, 2, 5))
    elif c < UP2:
        label2(ctx, "\"The END.", "Goodnight!\"", WHITE, pop(c, CLAP2, CLAP2 + 3), 120, col2=GOLD, y=1420)
    else:
        label(ctx, "\"AGAIN!!\"", 540, 1440, 180, GOLD, -0.04, pop(c, UP2, UP2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: low-angle Dutch montage
HIT = 22


def s3(ctx, f):
    c = f - 150   # 0..134
    sub = 0 if c < 45 else (1 if c < 90 else 2)
    lc = c - (0, 45, 90)[sub]
    rot = (5, -6, 5)[sub]
    cams = ((640, 1330, 1.14), (620, 1300, 1.1), (600, 1330, 1.14))
    cx, cy, z = cams[sub]
    cam_ = (cx, cy, z + 0.05 * lc / 45)
    ctx.save(); cam(ctx, *cam_, rot, shake_at(lc, [HIT], 6, 8), f, sy=H / 2 + 80)
    room(ctx, c, hh=9 + sub, mm=15 * sub)
    if sub == 0:
        # WARM MILK: gulp gulp -> MORE!!
        m = mom(ctx, lc, 'happy', 'smile', x=880, f_=-1, p=dict(rsh=lerp(110, 30, spring(lc, 8, 5)), rel=-30))
        if lc < HIT:
            k = kid_up(ctx, lc, 'closed', 'o', p=dict(rsh=120, rel=-120, lsh=14, lel=-10, head=-10))
            blanket(ctx)
            mug(ctx, k['front'][0] + 20, k['front'][1] - 10, 1.0, -0.9)
        else:
            jump = abs(math.sin((lc - HIT) * 0.4)) * 160
            k = kid_up(ctx, lc, 'sparkle', 'shout', jump=jump, p=dict(rsh=165, rel=-10, lsh=150, lel=-10))
            blanket(ctx)
            mug(ctx, k['front'][0] + 10, k['front'][1] - 40, 1.0, 0.2)
    elif sub == 1:
        # LULLABY: Mom sings softly -> kid sings LOUDER
        m = mom(ctx, lc, 'closed', 'o', x=880, f_=-1, p=dict(rsh=60, rel=-90, lsh=60, lel=-90, head=4 * math.sin(lc * 0.2)))
        for j in range(2):
            ph = (lc * 0.03 + j / 2) % 1
            note(ctx, m['head'][0] - 120 - 60 * ph, m['head'][1] - 60 - 140 * ph, 0.8, PINK)
        if lc < HIT:
            kid_down(ctx, lc, 'smug', 'flat')
        else:
            jump = abs(math.sin((lc - HIT) * 0.45)) * 120
            k = kid_up(ctx, lc, 'closed', 'shout', jump=jump, p=dict(rsh=170, rel=-10, lsh=170, lel=-10, head=-10))
            blanket(ctx)
            for j in range(4):
                ph = (lc * 0.06 + j / 4) % 1
                note(ctx, k['head'][0] + 80 + 120 * ph + 40 * j, k['head'][1] - 120 - 200 * ph, 1.4, (GOLD, RED, BLUE, GREEN)[j])
    else:
        # LIGHTS OFF: click -> two huge eyes in the dark
        m = mom(ctx, lc, 'happy', 'smile', x=880, f_=-1, p=dict(rsh=150, rel=-30))
        kid_down(ctx, lc, 'closed', 'smile')
        if lc >= 10:
            dk = clamp((lc - 10) / 2)
            ctx.rectangle(-1000, -1000, 4000, 4000); setc(ctx, (0.04, 0.03, 0.12, 0.82 * dk)); ctx.fill()
            if lc >= HIT:
                u = max(0.05, spring(lc, HIT, 5))
                for sd in (-1, 1):
                    ex, ey = 300 + sd * 30, FLOOR - 345
                    ellipse(ctx, ex, ey, 30 * u, 36 * u); setc(ctx, WHITE); ctx.fill()
                    ellipse(ctx, ex + 4, ey + 4, 13 * u, 15 * u); setc(ctx, INK); ctx.fill()
                    ellipse(ctx, ex - 2, ey - 6, 5 * u, 5 * u); setc(ctx, WHITE); ctx.fill()
    ctx.restore()
    if sub == 2 and lc >= 26:
        life.react_bubble(ctx, DAD, P(eye='closed', mouth='o', head=6), lc, 26, x=830, y=720, r=105, ring=GOLD)
    titles = ("#1: WARM MILK", "#2: THE LULLABY", "#3: LIGHTS OFF")
    label(ctx, titles[sub], 540, 380, (86, 80, 86)[sub], WHITE, (0.03, -0.03, 0.03)[sub], pop(lc, 0, 4))
    if sub == 0:
        if lc < HIT:
            label(ctx, "*gulp gulp gulp*", 540, 1440, 120, CYAN, 0.03, pop(lc, 6, 9))
        else:
            label(ctx, "\"...MORE!!\"", 540, 1440, 170, GOLD, -0.03, pop(lc, HIT, HIT + 3))
    elif sub == 1:
        if lc < HIT:
            label(ctx, "\"Hush, little one...\"", 540, 1440, 100, PINK, 0.02, pop(lc, 3, 6))
        else:
            label(ctx, "\"LA LA LAAAA!!\"", 540, 1440, 150, GOLD, -0.03, pop(lc, HIT, HIT + 3))
    else:
        if lc < HIT:
            label(ctx, "*click.*", 540, 1440, 140, WHITE, 0.03, pop(lc, 10, 13))
        else:
            label(ctx, "\"...I'm AWAKE.\"", 540, 1440, 130, WHITE, -0.03, pop(lc, HIT, HIT + 3))
    return cam_


# ------------------------------------------------------------------ shot 4: macro insert - the clock spins
def s4(ctx, f):
    c = f - 285   # 0..59
    blurred(ctx, CLX, CLY + 150, 1.9, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 60, -3, shake_at(c, [44], 5, 6), f)
    u = eio(clamp(c / 42))
    tm = lerp(8 * 60, 11 * 60 + 47, u)
    clock(ctx, 540, 940, 330, int(tm // 60), tm % 60)
    if c < 44:
        for j in range(3):   # spin lines
            a0 = c * 0.5 + j * 2.1
            ctx.new_path(); ctx.arc(540, 940, 400, a0, a0 + 0.8)
            setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    if c < 44:
        label(ctx, "*tick tick tick tick*", 540, 1440, 104, WHITE, 0.03, pop(c, 2, 5))
    else:
        label(ctx, "11:47 PM.", 540, 1440, 160, RED, -0.03, pop(c, 44, 47))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up Mom
SHOUT5 = 14


def s5(ctx, f):
    c = f - 345   # 0..54
    blurred(ctx, 880, 1150, 1.7, c)
    sh = spring(c, SHOUT5, 6)
    ctx.save(); cam(ctx, 540, 900, 1.04 + 0.06 * c / 55, 0, shake_at(c, [SHOUT5], 8, 8), f)
    rect_r(ctx, 540 - 46, 1060, 92, 140, 20); fl(ctx, MOM['skin'], 6)
    rect_r(ctx, 540 - 330, 1160, 660, 1000, 230); fl(ctx, MOM['shirt'], 7)
    R_ = 200
    ctx.save(); ctx.translate(540, 900 - 20 * sh); ctx.rotate(math.radians(3 * math.sin(c * 0.6) if c >= SHOUT5 else 6))
    if c < SHOUT5:
        doodle.head(ctx, R_, MOM, P(eye=blink('smug', c, 4), mouth='wavy'), 1, 6)
    else:
        doodle.head(ctx, R_, MOM, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    if c < SHOUT5:
        sweat(ctx, 540 + R_ * 0.95, 900 - R_ * 0.6, c, 1.0)
    else:
        twitch(ctx, 540 + R_ * 0.75, 880 - R_ * 0.95, c, 1.2)
        rays(ctx, 540, 880, 260, 460, 0.5 + 0.2 * math.sin(c), RED, 0.35)
    ctx.restore()
    if c < SHOUT5:
        label(ctx, "*twitch*", 540, 1440, 130, WHITE, -0.03, pop(c, 2, 5))
    else:
        label2(ctx, "\"I... GIVE...", "UP!!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 140, col2=RED, y=1420)
    return (540, 900, 1.0)


# ------------------------------------------------------------------ shot 6: wide - Dad's ONE page
DADIN6, OPEN6, READ6, DROOP6, OUT6, MOMZ6, CARD6, ONE6 = 0, 22, 30, 46, 62, 72, 80, 108


def s6(ctx, f):
    c = f - 400   # 0..139
    cam_ = (760, 1270, 0.88 + 0.04 * eio(c / 140))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [OUT6], 5, 6), f)
    room(ctx, c)
    # Mom: exhausted -> slides down asleep
    if c < MOMZ6:
        m = slumped_mom(ctx, c, x=760, eye='shock' if c >= OPEN6 else 'smug', mouth='o' if c >= OPEN6 else 'wavy')
    else:
        u = spring(c, MOMZ6, 6)
        m = slumped_mom(ctx, c, x=760, eye='closed', mouth='smile', flop=lerp(0.35, 1.2, u))
        zzz(ctx, m['head'][0] + 40, m['head'][1] - 60, c, PINK)
    # kid on the bed: wide awake -> droop -> FWUMP asleep
    if c < DROOP6:
        jump = abs(math.sin(c * 0.32)) * 120 if c < READ6 else 0
        kid_up(ctx, c, 'sparkle' if c < READ6 else 'normal', 'grin' if c < READ6 else 'flat', jump=jump,
               p=dict(rsh=150, rel=-10, lsh=150, lel=-10) if c < READ6 else dict(rsh=20, rel=-10, lsh=20, lel=-10))
        blanket(ctx)
    elif c < OUT6:
        kid_up(ctx, c, 'smug', 'wavy', p=dict(rsh=10, rel=-6, lsh=10, lel=-6, head=10 + 6 * math.sin(c * 0.5), torso=6))
        blanket(ctx)
    else:
        kid_down(ctx, c, 'closed', 'smile')
        zzz(ctx, 360, FLOOR - 420, c, BLUE)
    # Dad strolls in from the door and reads
    u = eio(clamp((c - DADIN6) / 18))
    dx = lerp(1500, 1130, u)
    walk = math.sin(c * 0.6) * 20 * (1 - clamp((c - 18) / 4))
    smug = c >= ONE6
    d = dad(ctx, c, 'smug' if smug else ('happy' if c < READ6 else 'normal'), 'grin' if smug else ('smile' if c < READ6 else 'o' if (c // 4) % 2 else 'flat'),
            x=dx, f_=-1, p=dict(lhip=walk, rhip=-walk, rsh=70, rel=-90, lsh=70, lel=-90))
    bx, by = d['front']
    taxbook(ctx, bx - 30, by - 60, 0.7 if c < OPEN6 else 0.75, 0, open_=c >= OPEN6)
    if smug:
        sparkle(ctx, d['head'][0] - d['R'] * 1.3, d['head'][1] - d['R'] * 0.9, 26, GOLD)
    ctx.restore()
    if c >= CARD6:
        card(ctx, 'p2', c, CARD6, 200)
    if c < OPEN6:
        label(ctx, "\"Let me try.\"", 540, 1440, 140, WHITE, 0.03, pop(c, 4, 7))
    elif c < DROOP6:
        label2(ctx, "\"Section 4, part B,", "line 12...\"", WHITE, pop(c, READ6 - 6, READ6 - 3), 96, col2=GREY, y=1420)
    elif c < OUT6:
        label(ctx, "*droop...*", 540, 1440, 140, CYAN, -0.03, pop(c, DROOP6, DROOP6 + 3))
    elif c < MOMZ6:
        label(ctx, "*FWUMP.*", 540, 1440, 160, PURPLE, 0.03, pop(c, OUT6, OUT6 + 3))
    elif c < ONE6:
        label(ctx, "*zzzzz...*", 540, 1440, 140, BLUE, -0.02, pop(c, MOMZ6, MOMZ6 + 3))
    else:
        label(ctx, "\"ONE page.\"", 540, 1440, 160, GOLD, -0.03, pop(c, ONE6, ONE6 + 3))
    return cam_


# ------------------------------------------------------------------ shot 7: medium - THUD -> AGAIN!!
YAWN7, THUD7, ZING7, AGAIN7 = 4, 26, 34, 44


def s7(ctx, f):
    c = f - 540   # 0..74
    cam_ = (760, 1300, 1.08 + 0.03 * eio(c / 75))
    ctx.save(); cam(ctx, *cam_, -3, shake_at(c, [THUD7, AGAIN7], 7, 8), f)
    room(ctx, c)
    m = slumped_mom(ctx, c, x=760, eye='closed', mouth='smile', flop=1.2)
    zzz(ctx, m['head'][0] + 40, m['head'][1] - 60, c, PINK)
    # Dad yawning, book slips
    yawn = YAWN7 <= c < THUD7
    d = dad(ctx, c, 'closed' if yawn else ('shock' if c >= ZING7 else 'smug'), 'shout' if yawn else ('o' if c >= ZING7 else 'smile'),
            x=1040, f_=-1, p=dict(rsh=160 if yawn else 30, rel=-20, lsh=160 if yawn else 30, lel=-20, head=-10 if yawn else 0))
    if c < YAWN7 + 6:
        bx, by = d['front']
        taxbook(ctx, bx - 30, by - 60, 0.75, 0, open_=True)
    else:
        fall = clamp((c - YAWN7 - 6) / (THUD7 - YAWN7 - 6))
        taxbook(ctx, 960 - 40 * fall, lerp(1300, FLOOR + 60, fall * fall), 0.75, 1.4 * fall, open_=False)
    if c < ZING7:
        kid_down(ctx, c, 'closed', 'smile')
        zzz(ctx, 360, FLOOR - 420, c, BLUE)
    elif c < AGAIN7:
        kid_down(ctx, c, 'shock', 'o')
    else:
        u = spring(c, AGAIN7, 5)
        kid_up(ctx, c, 'sparkle', 'shout', jump=80 * u, p=dict(rsh=lerp(14, 165, u), lsh=lerp(14, 165, u)))
        blanket(ctx)
    ctx.restore()
    if c < THUD7:
        label(ctx, "*YAAAWN...*", 540, 1440, 140, WHITE, 0.03, pop(c, YAWN7, YAWN7 + 3))
    elif c < ZING7:
        label(ctx, "*THUD!*", 540, 1440, 180, ORANGE, -0.04, pop(c, THUD7, THUD7 + 3))
    elif c < AGAIN7:
        label(ctx, "*ZING!*", 540, 1440, 160, CYAN, 0.03, pop(c, ZING7, ZING7 + 3))
    else:
        label(ctx, "\"AGAIN!!\"", 540, 1440, 190, GOLD, -0.04, pop(c, AGAIN7, AGAIN7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (150, s3), (285, s4), (345, s5), (400, s6), (540, s7), (615, s_loop)]
CUTS = [60, 150, 195, 240, 285, 345, 400, 540, 615]
FG = (s1, s2, s6, s_loop)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    cam_ = fn(ctx, f)
    if fn in FG:
        life.fg_layer(s, BR.fg_props, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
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
                              "-i", "out/bedtime_story_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
