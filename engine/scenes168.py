"""'PUTTING ON HIS WINTER HAT' (winter_hat). Original, general-audience comedy short, 24 s, HYBRID look
(sketch characters with MOM / SON on their shirts in the vibrant 3D hallway from set3d + hybrid3d),
slower pacing, original background score (music.py).
Shape (06:00 UTC slot winner, 14 days: Brussels sprouts 2709 'kid refuses X 3x -> parent's ONE sneaky
sentence flips it'; also Mom said NO / ask Dad 1336): the kid refuses his winter hat 3 times, escalating ->
Mom's ONE reverse-psychology line ("hats are for BIG KIDS") -> he jams it on -> twist: now it never comes
OFF -> loop back to the opening refusal.
Hook:   medium: kid flinging the red pom-pom hat off his head, shouting, Mom reaching -> '"NO HAT!!"'
        + caption 'PUTTING ON HIS WINTER HAT:'
Beat 1: wide: #1 PULL IT ON: Mom tugs the hat on *FLUMP!* -> '"IT'S ITCHY!!"' -> *FWIP!* it lands on MOM's head
Beat 2: low-angle Dutch: #2 THE DODGE: Mom lunges '"HOLD STILL!"' -> *BOING!* kid hops away -> hat lands on the cat *plop.*
Insert: macro: #3 THE TUG: hat stretched between Mom's + kid's hands *STREEETCH!* -> *POMF!* pom-pom pops off
Close-up: Mom, sly: '"Fine. NO hat..."' -> '"...hats are for BIG KIDS."' (kid bubble gasps)
Twist:  medium: *FWUMP!* he jams it on: '"I'M A BIG KID!!"' -> 'BEDTIME...' -> Mom '"Hat OFF, please."' -> '"NO!!"'
        PLOT TWIST: NOW IT NEVER COMES OFF. -> hook loop (the same shout)."""
from eng3 import *
import sys, subprocess
import numpy as np, cv2
from doodle import INK, fl
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes167 as DB
import scenes13
from scenes13 import card as _card13
import life, soft3d, sketch, set3d
import hybrid3d as HY
HY.SAT = 1.0
from life import blink, spring

_F = DB._F
cam = DB.cam
eio = DB.eio
hybrid = DB.hybrid
hall = DB.hall
shadows = DB.shadows
sparkle_eyes = DB.sparkle_eyes
dizzy = DB.dizzy
zoom_lines = DB.zoom_lines

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff')
HAT = hx('ff2d55'); HATB = hx('fff4e0')
KIDC = DB.KIDC
MOM = DB.MOM
N = 720
GND = DB.GND
MOMX, KIDX = 1040, 1440


CAPS = {'p1': [[("PUTTING ON", OUT)], [("HIS WINTER HAT:", GOLD)]],
        'p2': [[("PLOT TWIST:", RED)], [("NOW IT NEVER", OUT)], [("COMES OFF.", ORANGE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ people + the hat
def mom(ctx, lf, eye='normal', mouth='flat', p=None, x=MOMX, f_=1):
    return DB.person(ctx, MOM, DB.KM, x, lf, 4, eye, mouth, p, f_)


def kid(ctx, lf, eye='normal', mouth='smile', p=None, x=KIDX, f_=1):
    return DB.person(ctx, KIDC, DB.KK, x, lf, 2, eye, mouth, p, f_)


def beanie(ctx, x, y, R, a=0.0, sx=1.0, pom=True, col=HAT):
    """red knitted beanie, (x, y) = middle of the cuff, R = head radius"""
    with HY.prop3d():
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(sx, 1)
        ctx.new_path(); ctx.move_to(-R * 1.02, 0)
        ctx.curve_to(-R * 1.05, -R * 0.9, -R * 0.55, -R * 1.22, 0, -R * 1.22)
        ctx.curve_to(R * 0.55, -R * 1.22, R * 1.05, -R * 0.9, R * 1.02, 0); ctx.close_path()
        fl(ctx, col, 4)
        for j in (-2, -1, 0, 1, 2):   # knit ribs
            ctx.move_to(j * R * 0.36, -R * 0.05); ctx.curve_to(j * R * 0.38, -R * 0.5, j * R * 0.3, -R * 0.9, j * R * 0.2, -R * 1.1)
        ctx.set_source_rgba(0.55, 0.02, 0.15, 0.45); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.move_to(-R * 0.9, -R * 0.62); ctx.curve_to(-R * 0.3, -R * 0.74, R * 0.3, -R * 0.74, R * 0.9, -R * 0.62)
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(R * 0.12); ctx.stroke()   # white stripe
        rect_r(ctx, -R * 1.12, -R * 0.1, R * 2.24, R * 0.36, R * 0.14); fl(ctx, HATB, 4)  # cuff
        if pom:
            ellipse(ctx, 0, -R * 1.32, R * 0.32, R * 0.3); fl(ctx, HATB, 4)
        ctx.restore()


def hat_on(ctx, b, a=0.0, pom=True):
    hx_, hy = b['head']; R = b['R']
    beanie(ctx, hx_ + 2, hy - R * 0.42, R, a, 1.0, pom)


def flying_hat(ctx, x, y, R, lf, spin=0.35):
    beanie(ctx, x, y, R, lf * spin)
    for j in range(3):   # motion ticks
        ctx.move_to(x - R * 1.4 - 30 * j, y + 40 * (j - 1)); ctx.line_to(x - R * 2.2 - 30 * j, y + 40 * (j - 1))
    setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(7); ctx.stroke()


def bez(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
            (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])


CAT_HEAD = (1790, set3d.FLOOR + 28)

FLING = dict(lsh=-150, lel=-20, rsh=160, rel=20, torso=-6, head=-8)
REFUSE = dict(lsh=40, lel=-120, rsh=40, rel=-120, head=12, torso=4)   # arms tucked, chin down
HOLDHAT = dict(lsh=-170, lel=-70, rsh=170, rel=70, head=6)          # both hands clamped on the hat


# ------------------------------------------------------------------ shot 1: hook (also the loop)
HOOKCAM = (1250, 1330, 1.16)


def s1(f, lf=None):
    lf = f if lf is None else lf

    def chars(ctx):
        shadows(ctx, [(KIDX, 95), (MOMX, 140)])
        m = mom(ctx, lf, 'shock' if lf % 80 < 76 else 'closed', 'open', dict(rsh=lerp(40, 80, spring(lf, 0, 10)), rel=-10, torso=8))
        k = kid(ctx, lf, 'glare', 'shout', dict(FLING, head=-8 + 4 * math.sin(lf * 0.5)), x=KIDX + 3 * math.sin(lf * 1.7))
        u = clamp(lf / 70)
        hx_, hy = k['head']; R = k['R']
        px, py = bez((hx_ + 10, hy - R * 1.7), (hx_ + 180, hy - R * 4.0), (hx_ + 280, hy - R * 1.4), u)
        flying_hat(ctx, px, py, R * 0.9, lf, 0.22)
        twitch(ctx, hx_ - R * 1.1, hy - R * 1.2, lf, 1.0)

    def txt(ctx):
        card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
        t = 1 if lf == f else pop(lf, 0, 5)
        label(ctx, "\"NO HAT!!\"", 540, 1430, 150, GOLD, -0.03, t)
    z = HOOKCAM[2] + 0.03 * eio(lf / 90)
    return hybrid(f, (HOOKCAM[0], HOOKCAM[1], z), hall(lf, 0.0), chars, txt, shake=shake_at(lf, [0], 6, 6))


# ------------------------------------------------------------------ shot 2: wide - #1 pull it on
PULL2, ITCH2, FWIP2, LAND2 = 14, 40, 84, 102


def s2(f):
    c = f - 90   # 0..149

    def chars(ctx):
        shadows(ctx, [(MOMX, 140), (KIDX - 20, 95)])
        reach = spring(c, PULL2 - 8, 10) * (1 - spring(c, PULL2 + 14, 10))
        on_mom = c >= LAND2
        m = mom(ctx, c, 'glare' if on_mom else ('smug' if c < ITCH2 else 'normal'), 'flat' if on_mom else ('smile' if c < ITCH2 else 'frown'),
                dict(rsh=lerp(20, 95, reach), rel=lerp(-20, -5, reach), torso=6 * reach), x=MOMX)
        itchy = ITCH2 <= c < FWIP2
        if c < FWIP2:
            k = kid(ctx, c, 'closed' if itchy and c % 20 < 10 else ('glare' if itchy else 'smug'), 'wavy' if itchy else 'frown',
                    dict(REFUSE, lsh=-150 if itchy else 40, lel=-60 if itchy else -120, head=6 * math.sin(c * 0.9) if itchy else 12), x=KIDX - 20)
        else:
            k = kid(ctx, c, 'glare', 'shout', dict(FLING), x=KIDX - 20)
        R = k['R']
        if c < PULL2:   # hat in Mom's hand
            beanie(ctx, m['front'][0], m['front'][1] - R * 0.4, R, -0.2)
        elif c < FWIP2:
            u = spring(c, PULL2, 10)
            hx_, hy = k['head']
            sq = 1 + 0.08 * math.sin(c * 1.3) if itchy else 1
            beanie(ctx, lerp(m['front'][0], hx_ + 2, u), lerp(m['front'][1] - R * 0.4, hy - R * 0.42, u), R, 0.12 * math.sin(c * 0.9) if itchy else 0, sq)
            if itchy:
                for j in range(4):   # itch scribbles
                    a = c * 0.6 + j * 1.6
                    ctx.move_to(hx_ + R * 1.3 * math.cos(a), hy - R * 0.9 + R * 0.6 * math.sin(a)); ctx.rel_line_to(18, -10); ctx.rel_line_to(-6, 16); ctx.rel_line_to(18, -10)
                setc(ctx, INK); ctx.set_line_width(4); ctx.stroke()
        elif c < LAND2:
            u = clamp((c - FWIP2) / (LAND2 - FWIP2))
            hx_, hy = k['head']; mh = m['head']
            px, py = bez((hx_, hy - R * 1.5), ((hx_ + mh[0]) / 2, hy - R * 4.5), (mh[0] + 2, mh[1] - m['R'] * 0.42), u)
            flying_hat(ctx, px, py, R * lerp(1, m['R'] / R, u), c, -0.4 * (1 - u))
        else:
            hat_on(ctx, m, 0.12)

    def txt(ctx):
        label(ctx, "#1: PULL IT ON", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
        if PULL2 <= c < ITCH2:
            label(ctx, "*FLUMP!*", 540, 1430, 140, CYAN, -0.03, pop(c, PULL2, PULL2 + 5))
        elif ITCH2 <= c < FWIP2:
            label2(ctx, "\"IT'S", "ITCHY!!\"", WHITE, pop(c, ITCH2, ITCH2 + 5), 120, col2=GOLD, y=1420)
        elif FWIP2 <= c < LAND2 + 6:
            label(ctx, "*FWIP!*", 540, 1430, 150, ORANGE, 0.03, pop(c, FWIP2, FWIP2 + 4))
        elif c >= LAND2 + 6:
            label(ctx, "*plop.*", 540, 1430, 130, PINK, -0.02, pop(c, LAND2 + 6, LAND2 + 11))
    return hybrid(f, (1330, 1340, 1.1 + 0.04 * eio(c / 150)), hall(c, 0.0), chars, txt,
                  shake=shake_at(c, [FWIP2], 5, 6))


# ------------------------------------------------------------------ shot 3: low-angle Dutch - #2 the dodge
LUNGE3, HOP3, MISS3, PLOP3, LAUGH3 = 6, 34, 46, 64, 92


def s3(f):
    c = f - 240   # 0..134

    def chars(ctx):
        hop = spring(c, HOP3, 9) if c >= HOP3 else 0
        kx = lerp(1430, 1630, hop)
        ky = -170 * math.sin(math.pi * clamp((c - HOP3) / 14)) if HOP3 <= c < HOP3 + 14 else 0
        lunge = spring(c, LUNGE3 + 18, 9) if c >= LUNGE3 + 18 else 0
        mx = lerp(1100, 1210, lunge)
        shadows(ctx, [(mx, 140), (kx, 95 - 0.2 * abs(ky))])
        m = mom(ctx, c, 'glare' if c < MISS3 else ('shock' if c < PLOP3 + 10 else 'closed'), 'shout' if c < MISS3 else ('open' if c < PLOP3 + 10 else 'flat'),
                dict(rsh=lerp(30, 95, spring(c, LUNGE3, 9)), rel=-8, lsh=lerp(14, 80, lunge), lel=-10, torso=22 * lunge, head=-6), x=mx)
        laugh = c >= LAUGH3
        if c < HOP3:
            k = kid(ctx, c, 'shock' if c >= LUNGE3 + 6 else 'smug', 'open' if c >= LUNGE3 + 6 else 'frown', REFUSE, x=kx)
        else:
            k = kid(ctx, c, 'closed' if laugh else 'happy', 'grin',
                    dict(lsh=-140, rsh=150, lel=-20, rel=20, lhip=30 if ky else 0, rhip=-30 if ky else 0, head=-8,
                         torso=6 * math.sin(c * 0.9) if laugh else -4), x=kx)
        R = k['R']
        hp0 = (m['front'][0] + 20, m['front'][1] - R * 0.5)
        if c < MISS3:
            beanie(ctx, *hp0, R, -0.3)
        elif c < PLOP3:
            u = clamp((c - MISS3) / (PLOP3 - MISS3))
            px, py = bez(hp0, (1700, hp0[1] - 150), (CAT_HEAD[0] + 4, CAT_HEAD[1] - 20), u)
            flying_hat(ctx, px, py, lerp(R, 52, u), c, 0.3 * (1 - u))
        else:
            beanie(ctx, CAT_HEAD[0] + 4, CAT_HEAD[1] - 20, 52, -0.15)
            ctx.save(); ctx.translate(CAT_HEAD[0] + 4, CAT_HEAD[1] - 92); s_ = spring(c, PLOP3, 8)
            for j in range(3):
                a = -1.2 + j * 1.2
                ctx.move_to(70 * math.cos(a) * s_, -20 + 40 * math.sin(a) * s_); ctx.rel_line_to(24 * math.cos(a), 24 * math.sin(a))
            setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(6); ctx.stroke(); ctx.restore()

    def txt(ctx):
        label(ctx, "#2: THE DODGE", 540, 330, 96, WHITE, -0.02, pop(c, 0, 6))
        if LUNGE3 <= c < HOP3:
            label2(ctx, "\"HOLD", "STILL!\"", WHITE, pop(c, LUNGE3, LUNGE3 + 5), 120, col2=PINK, y=1420)
        elif HOP3 <= c < PLOP3:
            label(ctx, "*BOING!*", 540, 1430, 150, CYAN, 0.03, pop(c, HOP3, HOP3 + 4))
        elif PLOP3 <= c < LAUGH3:
            label(ctx, "*plop.*", 540, 1430, 140, ORANGE, -0.03, pop(c, PLOP3, PLOP3 + 4))
        elif c >= LAUGH3:
            label2(ctx, "\"MISSED", "ME!\"", WHITE, pop(c, LAUGH3, LAUGH3 + 5), 120, col2=GOLD, y=1420)
    return hybrid(f, (1450, 1320, 1.1 + 0.04 * c / 135), hall(c, 0.0), chars, txt,
                  rot=-4, sy=H / 2 + 60, shake=shake_at(c, [PLOP3], 6, 8))


# ------------------------------------------------------------------ shot 4: macro insert - the tug
TUG4, POMF4, LINE4 = 6, 50, 58


def s4(f):
    c = f - 375   # 0..89
    s = hybrid(f, (1250, 1180, 2.2), hall(c, 0.0), lambda ctx: None, lambda ctx: None, fg=False, blur_bg=13)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    st = clamp((c - TUG4) / (POMF4 - TUG4)) ** 1.4 if c < POMF4 else 1 - 0.5 * spring(c, POMF4, 7)
    wob = 10 * math.sin(c * 1.1) * (1 if c < POMF4 else 0.3)
    cx, cy, R = 540, 1060, 230
    sx = 1 + 0.9 * st
    beanie(ctx, cx, cy + wob * 0.4, R, 0.04 * math.sin(c * 0.7), sx, pom=c < POMF4)
    # hands gripping the cuff: Mom's left (purple sleeve), kid's right (green sleeve)
    for e, col in ((-1, MOM['shirt']), (1, KIDC['shirt'])):
        hxp = cx + e * (R * 1.12 * sx - 10) + e * (30 * spring(c, POMF4, 7) if c >= POMF4 else 0)
        hyp = cy + 20 + e * wob
        ctx.new_path(); rect_r(ctx, hxp + (60 if e > 0 else -420), hyp - 75, 360, 150, 60); fl(ctx, col, 6)
        ellipse(ctx, hxp, hyp, 100, 88); fl(ctx, hx('f2b88c'), 6)
    if c >= POMF4:   # pom-pom flies at the camera
        u = clamp((c - POMF4) / 22)
        r = lerp(70, 210, u)
        ellipse(ctx, cx + 60 * u, lerp(cy - R * 1.32, 560, u), r, r * 0.95); fl(ctx, HATB, 6)
        for j in range(6):
            a = j * 1.05
            ctx.move_to(cx + 260 * math.cos(a) * (0.6 + u), cy - R * 1.3 + 200 * math.sin(a) * (0.6 + u)); ctx.rel_line_to(30 * math.cos(a), 30 * math.sin(a))
        setc(ctx, (1, 1, 1, 0.9 * (1 - u))); ctx.set_line_width(8); ctx.stroke()
    soft3d.ON[0], sketch.ON[0] = old
    if c >= TUG4 + 10:
        life.react_bubble(ctx, KIDC, P(eye='glare', mouth='shout' if c < POMF4 else 'open', head=4 * math.sin(c * 0.8)), c, TUG4 + 10, x=860, y=600, r=100, ring=GREEN)
    label(ctx, "#3: THE TUG", 540, 330, 96, WHITE, 0.02, pop(c, 0, 6))
    if TUG4 <= c < POMF4:
        label(ctx, "*STREEETCH!*", 540, 1430, 140, CYAN, 0.02, pop(c, TUG4, TUG4 + 5))
    elif c >= POMF4:
        label(ctx, "*POMF!*", 540, 1430, 150, ORANGE, -0.02, pop(c, POMF4, POMF4 + 4))
    return s


# ------------------------------------------------------------------ shot 5: close-up - Mom's ONE sentence
LINE5A, LINE5B, GASP5 = 4, 36, 48


def s5(f):
    c = f - 465   # 0..74
    s = hybrid(f, (MOMX, 1180, 1.9), hall(c, 0.0), lambda ctx: None, lambda ctx: None, fg=False, blur_bg=14)
    ctx = cairo.Context(s)
    old = (soft3d.ON[0], sketch.ON[0]); soft3d.ON[0], sketch.ON[0] = False, True
    look = c >= LINE5B
    face(ctx, MOM, P(eye=blink('smug' if not look else 'normal', c, 4), mouth='smile' if look else 'flat',
                     head=(-6 if look else 4) + 2 * math.sin(c * 0.3)), 540, 1060, 200)
    if look:
        sparkle(ctx, 540 + 230, 1060 - 180, 22 + 4 * math.sin(c * 0.5), GOLD)
    soft3d.ON[0], sketch.ON[0] = old
    if c >= GASP5:
        life.react_bubble(ctx, KIDC, P(eye='shock', mouth='open', head=-6), c, GASP5, x=860, y=600, r=100, ring=GREEN)
    if c < LINE5B:
        label2(ctx, "\"Fine.", "NO hat...\"", WHITE, pop(c, LINE5A, LINE5A + 5), 120, col2=PINK, y=1440)
    else:
        label2(ctx, "\"...hats are", "for BIG KIDS.\"", WHITE, pop(c, LINE5B, LINE5B + 5), 120, col2=GOLD, y=1440)
    return s


# ------------------------------------------------------------------ shot 6: medium - twist
GRAB6, BIG6, LATER6, OFF6, NO6, TW6 = 8, 20, 52, 74, 96, 100


def s6(f):
    c = f - 540   # 0..134
    night = c >= LATER6

    def chars(ctx):
        shadows(ctx, [(KIDX, 95), (MOMX, 140)])
        reach = spring(c, OFF6, 10) if c >= OFF6 else 0
        m = mom(ctx, c, 'smug' if c < LATER6 else ('normal' if c < NO6 + 4 else 'shock'), 'smile' if c < LATER6 else ('flat' if c < NO6 + 4 else 'open'),
                dict(rsh=lerp(14, 85, reach), rel=-10, head=4 if c < LATER6 else 0))
        if c < GRAB6:
            k = kid(ctx, c, 'shock', 'open', dict(torso=-6, head=-10), x=KIDX)
        elif c < NO6:
            proud = c >= BIG6
            k = kid(ctx, c, 'happy' if proud else 'shock', 'grin', dict(lsh=-150, lel=-20, rsh=160, rel=20, torso=-8, head=-10 + 3 * math.sin(c * 0.4)) if proud else HOLDHAT, x=KIDX)
            if proud and c < LATER6:
                sparkle_eyes(ctx, k, c, 3)
        else:
            k = kid(ctx, c, 'glare', 'shout', dict(HOLDHAT, head=-6 + 3 * math.sin(c * 0.8)), x=KIDX + 3 * math.sin(c * 1.7))
        R = k['R']
        if c < GRAB6:   # hat in Mom's hand, kid's eyes lock on
            beanie(ctx, m['front'][0], m['front'][1] - R * 0.45, R, -0.2)
        else:
            u = spring(c, GRAB6, 9)
            hx_, hy = k['head']
            beanie(ctx, lerp(m['front'][0], hx_ + 2, u), lerp(m['front'][1] - R * 0.45, hy - R * 0.42, u), R, 0.0, 1.0 + 0.1 * (1 - u))
        if c >= NO6:
            twitch(ctx, k['head'][0] - R * 1.2, k['head'][1] - R * 1.1, c, 1.0)

    def txt(ctx):
        if GRAB6 <= c < BIG6:
            label(ctx, "*FWUMP!*", 540, 1430, 150, CYAN, -0.03, pop(c, GRAB6, GRAB6 + 4))
        elif BIG6 <= c < LATER6:
            label2(ctx, "\"I'M A", "BIG KID!!\"", WHITE, pop(c, BIG6, BIG6 + 5), 120, col2=GOLD, y=1420)
        elif LATER6 <= c < OFF6:
            label(ctx, "BEDTIME...", 540, 1430, 120, CYAN, 0.02, pop(c, LATER6, LATER6 + 5))
        elif OFF6 <= c < NO6:
            label2(ctx, "\"Hat OFF,", "please.\"", WHITE, pop(c, OFF6, OFF6 + 5), 120, col2=PINK, y=1420)
        elif c >= NO6:
            label(ctx, "\"NO!!\"", 540, 1440, 160, GOLD, -0.03, pop(c, NO6, NO6 + 4))
        if c >= TW6:
            card(ctx, 'p2', f, 540 + TW6)
    z = 1.14 + 0.04 * eio(c / 135)
    s = hybrid(f, (1250, 1330, z), hall(c, 0.0), chars, lambda ctx: None, shake=shake_at(c, [GRAB6, NO6], 6, 8))
    if night:   # evening: cool dim grade + lamp glow, then the text on top
        a = 0.32 * clamp((c - LATER6) / 8)
        ctx = cairo.Context(s); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.08, 0.1, 0.35, a); ctx.fill()
    txt(cairo.Context(s))
    return s


def s_loop(f):
    return s1(f, f - 675 + 2)


SHOTS = [(0, s1), (90, s2), (240, s3), (375, s4), (465, s5), (540, s6), (675, s_loop)]
CUTS = [90, 240, 375, 465, 540, 675]


def render1(f):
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
                        "-i", "out/winter_hat_audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", out], check=True)
