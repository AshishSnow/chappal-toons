"""'MOM SAID NO... SO HE ASKED DAD'. Original, general-audience comedy short, 22s (cosy December living room).
Shape (winners in the 02:00 UTC / 07:30 IST slot: lemonade stand 'Dad sent the BILL' 1111, loose tooth 1044,
Mom on the phone 1001; 'parent secretly does the same thing'): kid works a loophole 3x, escalating -> twist: the
parent uses the exact same loophole.
Hook:   wide: Mom by the fireplace, arms crossed, glaring; the kid tugging Dad's sleeve, cookie in hand; Dad on his
        phone, thumbs up. "Mom said... ask YOU!" + caption 'WHEN MOM SAYS NO:'
Beat 1: low-angle Dutch pan: #1 A COOKIE  "Cookie?" -> Mom "NO." -> *ZOOM!* -> "Mom said ask YOU." -> Dad (not looking)
        "Sure, buddy!" -> *CHOMP!* (Mom bubble glare)
Beat 2: SPLIT SCREEN: #2 STAY UP LATE  top: Mom "NO." / bottom: kid zooms in, Dad "Sure, buddy!" -> "WOOHOO!!"
Insert: macro: #3 A PUPPY?! a wiggling gift box, tag 'DAD SAID YES!' -> *POP!* puppy -> *YIP! YIP!* (Mom bubble)
Close-up (the one face shot): Mom "WHO... SAID... YES?!" (shout)
Wide:   kid + puppy point at Dad, Dad sweating "...he said YOU said!" -> Mom *STOMP!* "From now on: ASK ME."
Twist:  medium: Dad, sly: "Honey... can I get a BIG TV?" -> Mom "NO." -> Dad turns: "...buddy?" -> kid "SURE, DAD!"
        PLOT TWIST: DAD DOES IT TOO. Mom facepalm "...unbelievable." -> hook loop."""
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
import scenes13
from scenes13 import card as _card13
import life
from life import blink, spring, breathe

_F = SF._F
cam = SF.cam
eio = SF.eio

RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
TAN = hx('e0a862'); TAN_D = hx('a86a34'); CHIP = hx('6b3a1f')
KID = dict(SF.KID, shirt=hx('22b45a'))
DADC = dict(SF.DADC, shirt=hx('ffc93c'))
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'), shoes=hx('8a3cff'))
N = 660
KD, KK, KM = 1.1, 0.92, 1.06
MOMX, KIDX, DADX = 1130, 1560, 1840
TABX = 2010                 # side table with the cookie jar

CAPS = {'p1': [[("WHEN MOM SAYS ", OUT), ("NO:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("DAD ", OUT), ("DOES IT TOO.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def cookie(ctx, x, y, r=26, bite=False):
    ctx.save()
    if bite:
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.new_sub_path(); ctx.arc_negative(x + r * 0.8, y - r * 0.6, r * 0.5, 2 * math.pi, 0)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip()
    ellipse(ctx, x, y, r, r); fl(ctx, TAN, max(2.5, r * 0.12))
    for dx, dy in ((-0.4, -0.2), (0.3, -0.35), (0.1, 0.3), (-0.3, 0.4), (0.45, 0.2)):
        ellipse(ctx, x + dx * r, y + dy * r, r * 0.13, r * 0.11); setc(ctx, CHIP); ctx.fill()
    ctx.restore()


def phone(ctx, x, y, s=1.0, a=0.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -20, -36, 40, 72, 8); fl(ctx, hx('2a2a3a'), 3)
    ctx.rectangle(-14, -28, 28, 54); setc(ctx, hx('7fe3ff') if (int(lf) // 10) % 2 else hx('9ff0ff')); ctx.fill()
    ctx.restore()


def jar(ctx, x, y, n=4):
    rect_r(ctx, x - 52, y - 120, 104, 120, 26); fl(ctx, (0.85, 0.95, 1.0), 5)
    for j in range(n):
        cookie(ctx, x - 26 + 26 * (j % 3), y - 30 - 34 * (j // 3) - 6 * (j % 2), 22)
    rect_r(ctx, x - 44, y - 140, 88, 26, 10); fl(ctx, RED, 4)
    ellipse(ctx, x, y - 146, 14, 10); fl(ctx, RED, 3)


def side_table(ctx, x=TABX, lf=0, n=4):
    rect_r(ctx, x - 110, GND - 260, 220, 26, 8); fl(ctx, hx('b5743f'), 5)
    for lx in (x - 90, x + 76):
        rect_r(ctx, lx, GND - 236, 16, 236, 6); fl(ctx, hx('9a5e30'), 4)
    jar(ctx, x, GND - 262, n)


def pup(ctx, x, y, s=1.0, lf=0, happy=True, f_=1):
    """small cream puppy sitting; (x,y) = floor point"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * f_, s)
    wag = 0.6 * math.sin(lf * 1.3)
    ctx.save(); ctx.translate(-60, -50); ctx.rotate(-0.8 + wag)
    rect_r(ctx, -10, -60, 20, 64, 10); fl(ctx, hx('f3d9a8'), 4)
    ctx.restore()
    ellipse(ctx, -10, -60, 70, 60); fl(ctx, hx('f3d9a8'), 5)              # body
    for lx in (-40, 20):
        ellipse(ctx, lx, -8, 22, 14); fl(ctx, hx('f3d9a8'), 4)
    hy = -150 + 4 * math.sin(lf * 0.5)
    for sd in (-1, 1):                                                   # floppy ears
        ctx.save(); ctx.translate(30 + sd * 52, hy - 30); ctx.rotate(sd * (0.35 + 0.1 * math.sin(lf * 0.6)))
        ellipse(ctx, 0, 30, 22, 44); fl(ctx, hx('b8763f'), 4)
        ctx.restore()
    ellipse(ctx, 30, hy, 62, 56); fl(ctx, hx('f3d9a8'), 5)
    ellipse(ctx, 10, hy - 18, 24, 18); setc(ctx, hx('e8b97a')); ctx.fill()  # patch
    for ex in (10, 52):
        ellipse(ctx, ex, hy - 6, 10, 12); setc(ctx, INK); ctx.fill()
        ellipse(ctx, ex - 3, hy - 10, 4, 4); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, 34, hy + 18, 12, 9); setc(ctx, INK); ctx.fill()
    if happy:
        ctx.new_path(); ctx.move_to(24, hy + 30); ctx.curve_to(24, hy + 64, 46, hy + 64, 46, hy + 30); ctx.close_path(); fl(ctx, PINK, 3)
    ctx.restore()


def gift_box(ctx, x, y, s, lf, wig=0.0, lid=0.0):
    """big gift box; (x,y)=bottom centre. lid in 0..1 pops off"""
    jx = wig * 10 * math.sin(lf * 1.9); ja = wig * 0.04 * math.sin(lf * 2.3)
    ctx.save(); ctx.translate(x + jx, y); ctx.rotate(ja); ctx.scale(s, s)
    rect_r(ctx, -200, -300, 400, 300, 16); fl(ctx, hx('3f8cff'), 7)
    ctx.rectangle(-26, -300, 52, 300); setc(ctx, GOLD); ctx.fill()
    for j in range(3):   # air holes
        ellipse(ctx, -140 + 120 * j + (60 if j == 2 else 0), -200, 13, 13); setc(ctx, hx('1d3f80')); ctx.fill()
    # tag
    ctx.save(); ctx.translate(120, -110); ctx.rotate(0.12)
    rect_r(ctx, -76, -36, 152, 72, 10); fl(ctx, WHITE, 4)
    text(ctx, "DAD SAID", 0, -8, 24, RED, ow=0); text(ctx, "YES!", 0, 22, 30, RED, ow=0)
    ctx.restore()
    # lid
    ctx.save(); ctx.translate(-60 * lid, -300 - 420 * lid + 300 * lid * lid); ctx.rotate(-0.9 * lid)
    rect_r(ctx, -220, -60, 440, 66, 14); fl(ctx, hx('5aa0ff'), 7)
    ctx.rectangle(-26, -60, 52, 66); setc(ctx, GOLD); ctx.fill()
    for sd in (-1, 1):
        ellipse(ctx, sd * 50, -80, 56, 30, sd * 0.4); fl(ctx, GOLD, 5)
    ellipse(ctx, 0, -72, 20, 20); fl(ctx, GOLD, 4)
    ctx.restore()
    ctx.restore()


def speed_lines(ctx, x, y, f_=1, a=1.0):
    for j in range(5):
        yy = y - 160 + 70 * j
        ctx.move_to(x - f_ * 80, yy); ctx.line_to(x - f_ * (220 + 50 * (j % 2)), yy)
    setc(ctx, (1, 1, 1, 0.85 * a)); ctx.set_line_width(9); ctx.stroke()


# ------------------------------------------------------------------ set
def room(ctx, lf, jar_n=4):
    SF.room(ctx, lf, fire=0.5)
    for j in range(13):   # paper snowflake garland
        t = j / 12
        bx = 820 + 1300 * t; by = 360 + 70 * math.sin(math.pi * t)
        ellipse(ctx, bx, by, 14, 18); fl(ctx, (RED, GOLD, GREEN, CYAN)[j % 4], 3)
    side_table(ctx, TABX, lf, jar_n)


def blurred_room(ctx, cx, cy, z, lf):
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, cx, cy, z, 0, 0, lf); room(t, lf)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()


fg_props = SF.fg_props


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def dad(ctx, lf, eye='happy', mouth='smile', p=None, x=DADX, f_=-1, ph=True, g=GND):
    """Dad glued to his phone"""
    br = breathe(lf, 1)
    q = dict(eye=blink(eye, lf, 1), mouth=mouth, torso=br['torso'], head=br['head'] + 10, lsh=14, lel=-10, rsh=40, rel=-115)
    q.update(p or {})
    d = stand(ctx, DADC, x, KD, P(**q), f_, g)
    if ph:
        phone(ctx, d['front'][0] + 6 * f_, d['front'][1] - 20, 1.0, -0.2 * f_, lf)
    return d


def kid(ctx, lf, eye='happy', mouth='grin', p=None, x=KIDX, f_=1, g=GND):
    br = breathe(lf, 3)
    q = dict(eye=blink(eye, lf, 2), mouth=mouth, torso=br['torso'], head=br['head'] - 6, lsh=14, lel=-10, rsh=14, rel=-10)
    q.update(p or {})
    return stand(ctx, KID, x, KK, P(**q), f_, g)


def mom(ctx, lf, eye='glare', mouth='flat', p=None, x=MOMX, f_=1, crossed=True):
    br = breathe(lf, 4)
    q = dict(eye=blink(eye, lf, 4), mouth=mouth, torso=br['torso'], head=br['head'] - 4, lsh=14, lel=-10, rsh=14, rel=-10)
    if crossed:
        q.update(lsh=60, lel=-110, rsh=60, rel=-110)
    q.update(p or {})
    return stand(ctx, MOM, x, KM, P(**q), f_)


def hop(lf, a=26, sp=0.5):
    return -abs(math.sin(lf * sp)) * a


# ------------------------------------------------------------------ shot 1: hook
HOOKCAM = (1490, 1320, 0.98)


def hook_scene(ctx, lf):
    room(ctx, lf, 3)
    m = mom(ctx, lf, 'glare', 'flat', p=dict(head=-6 + 5 * math.sin(lf * 0.3)))
    d = dad(ctx, lf, 'happy', 'grin', p=dict(lsh=70, lel=-30, head=8))
    # thumbs-up hand without looking
    ux, uy = d['back'] if 'back' in d else (d['front'][0] + 80, d['front'][1] - 60)
    k = kid(ctx, lf, 'happy', 'grin', x=KIDX, g=GND + hop(lf, 18, 0.45), p=dict(rsh=95, rel=10, lsh=60, lel=-100, torso=10 + 4 * math.sin(lf * 0.9)))
    cookie(ctx, k['back'][0] if 'back' in k else k['head'][0] - 60, (k['back'][1] if 'back' in k else k['head'][1] + 200) - 10, 30, True)
    twitch(ctx, m['head'][0] + m['R'] * 0.8, m['head'][1] - m['R'] * 0.9, lf, 0.9)
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = HOOKCAM[2] + 0.05 * eio(pop(lf, 0, 60))
    cam_ = (HOOKCAM[0], HOOKCAM[1], z)
    ctx.save(); cam(ctx, *cam_, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"Mom said...", "...ask YOU!\"", WHITE, t, 130, col2=GOLD, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 2: low-angle Dutch pan - #1 A COOKIE
NO2, ZOOM2, ASK2, YES2, CHOMP2 = 12, 34, 46, 66, 86


def s2(ctx, f):
    c = f - 60   # 0..109
    u = eio(clamp((c - ZOOM2) / 12))
    cam_ = (lerp(1240, 1700, u), 1300, 1.12 + 0.03 * c / 110)
    ctx.save(); cam(ctx, *cam_, -5, shake_at(c, [NO2, CHOMP2], 5, 6), f, sy=H / 2 + 60)
    room(ctx, c, 4 if c < CHOMP2 else 3)
    m = mom(ctx, c, 'glare' if c >= NO2 else 'normal', 'flat', p=dict(head=12 * math.sin(c * 0.8) if NO2 <= c < NO2 + 14 else -4))
    dad(ctx, c, 'happy', 'smile' if c < YES2 else 'grin', p=dict(lsh=70 if c >= YES2 else 14, lel=-30, head=8))
    kx = lerp(MOMX + 230, DADX - 260, u)
    if c < ZOOM2:
        k = kid(ctx, c, 'happy', 'grin', x=kx, f_=-1, p=dict(rsh=70, rel=-20, head=-10))
    elif c < ASK2:
        k = kid(ctx, c, 'shock', 'o', x=kx, f_=1, p=dict(rsh=-30, rel=-10, lsh=-30, lel=-10, torso=18))
        speed_lines(ctx, kx, GND - 200, 1, 1 - (c - ASK2 + 12) / 14)
    else:
        k = kid(ctx, c, 'happy', 'grin', x=kx, f_=1, g=GND + (hop(c, 22, 0.5) if c >= CHOMP2 else 0),
                p=dict(rsh=95 if c < CHOMP2 else 120, rel=10 if c < CHOMP2 else -60, head=-6))
        if c >= CHOMP2:
            cookie(ctx, k['front'][0] + 10, k['front'][1] - 20, 30, True)
            for j in range(4):   # crumbs
                ph = ((c - CHOMP2) * 0.06 + j / 4) % 1
                ellipse(ctx, k['head'][0] + 40 + 30 * j, k['head'][1] + 60 + 150 * ph, 6, 5); setc(ctx, TAN_D); ctx.fill()
    ctx.restore()
    if c >= CHOMP2:
        life.react_bubble(ctx, MOM, P(eye='glare', mouth='flat', head=4 * math.sin(c * 0.3)), c, CHOMP2 + 2, x=260, y=760, r=120, ring=PINK)
    label(ctx, "#1: A COOKIE", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < NO2:
        label(ctx, "\"Cookie?\"", 540, 1440, 130, GOLD, -0.03, pop(c, 2, 5))
    elif c < ZOOM2:
        label(ctx, "MOM: \"NO.\"", 540, 1440, 150, RED, 0.03, pop(c, NO2, NO2 + 3))
    elif c < ASK2:
        label(ctx, "*ZOOM!*", 540, 1440, 160, CYAN, -0.04, pop(c, ZOOM2, ZOOM2 + 3))
    elif c < YES2:
        label2(ctx, "\"Mom said", "ask YOU.\"", WHITE, pop(c, ASK2, ASK2 + 3), 110, col2=GOLD, y=1420)
    elif c < CHOMP2:
        label(ctx, "DAD: \"Sure, buddy!\"", 540, 1440, 104, MINT, 0.03, pop(c, YES2, YES2 + 3))
    else:
        label(ctx, "*CHOMP!*", 540, 1440, 170, ORANGE, -0.04, pop(c, CHOMP2, CHOMP2 + 3))
    return cam_


# ------------------------------------------------------------------ shot 3: SPLIT SCREEN - #2 STAY UP LATE
NO3, OUT3, IN3, YES3, WOO3 = 8, 22, 30, 46, 62


def s3(ctx, f):
    c = f - 170   # 0..84
    # top half: Mom
    ctx.save(); ctx.rectangle(0, 0, W, H / 2); ctx.clip()
    ctx.save(); cam(ctx, MOMX + 120, 1250, 1.25, 3, shake_at(c, [NO3], 6, 6), f, sy=H * 0.30)
    room(ctx, c)
    mom(ctx, c, 'glare' if c >= NO3 else 'normal', 'flat' if c < WOO3 else 'wavy',
        p=dict(head=12 * math.sin(c * 0.8) if NO3 <= c < NO3 + 12 else -4))
    if c < OUT3:
        kid(ctx, c, 'happy', 'grin', x=MOMX + 260, f_=-1, p=dict(rsh=70, rel=-20, head=-10))
    elif c < OUT3 + 8:
        kx = lerp(MOMX + 260, MOMX + 900, (c - OUT3) / 8)
        kid(ctx, c, 'shock', 'o', x=kx, f_=1, p=dict(torso=18, rsh=-30, lsh=-30))
        speed_lines(ctx, kx, GND - 200, 1)
    ctx.restore()
    if c >= WOO3:
        twitch(ctx, 690, 470, c, 1.2)
    ctx.restore()
    # bottom half: Dad
    ctx.save(); ctx.rectangle(0, H / 2, W, H / 2); ctx.clip()
    ctx.save(); cam(ctx, DADX - 60, 1270, 1.25, -3, shake_at(c, [WOO3], 5, 6), f, sy=H * 0.62)
    room(ctx, c)
    dad(ctx, c, 'happy', 'smile' if c < YES3 else 'grin', p=dict(lsh=70 if c >= YES3 else 14, lel=-30, head=8))
    if c >= OUT3 + 4:
        kx = lerp(DADX - 700, DADX - 280, eio(clamp((c - OUT3 - 4) / 8)))
        if c < IN3 + 4:
            kid(ctx, c, 'shock', 'o', x=kx, f_=1, p=dict(torso=18, rsh=-30, lsh=-30))
            speed_lines(ctx, kx, GND - 200, 1)
        elif c < WOO3:
            kid(ctx, c, 'happy', 'grin', x=kx, f_=1, p=dict(rsh=95, rel=10, head=-6))
        else:
            kid(ctx, c, 'happy', 'grin', x=kx, f_=1, g=GND + hop(c, 60, 0.4), p=dict(rsh=160, rel=-10, lsh=160, lel=-10))
    ctx.restore()
    ctx.restore()
    ctx.rectangle(0, H / 2 - 7, W, 14); setc(ctx, WHITE); ctx.fill()
    ctx.rectangle(0, H / 2 - 7, W, 14); ink(ctx, 4); ctx.stroke()
    label(ctx, "#2: STAY UP LATE", 540, 330, 96, WHITE, -0.03, pop(c, 0, 4))
    if c < NO3:
        label(ctx, "\"Stay up late?\"", 540, 820, 100, GOLD, 0.03, pop(c, 1, 4))
    else:
        label(ctx, "\"NO.\"", 540, 820, 150, RED, 0.03, pop(c, NO3, NO3 + 3))
    if IN3 <= c < YES3:
        label(ctx, "\"...ask YOU.\"", 540, 1440, 120, WHITE, -0.03, pop(c, IN3, IN3 + 3))
    elif YES3 <= c < WOO3:
        label(ctx, "\"Sure, buddy!\"", 540, 1440, 130, MINT, 0.03, pop(c, YES3, YES3 + 3))
    elif c >= WOO3:
        label(ctx, "\"WOOHOO!!\"", 540, 1440, 160, ORANGE, -0.04, pop(c, WOO3, WOO3 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 4: macro insert - #3 A PUPPY?!
POP4, YIP4 = 30, 40


def s4(ctx, f):
    c = f - 255   # 0..69
    blurred_room(ctx, 1500, 1350, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.0 + 0.05 * c / 70, 3, shake_at(c, [POP4], 8, 8), f)
    lid = 0 if c < POP4 else clamp((c - POP4) / 14)
    if c >= POP4:
        u = spring(c, POP4, 6)
        ctx.save(); ctx.rectangle(-200, -200, 1500, 1127 + 200); ctx.clip()
        pup(ctx, 520, lerp(1700, 1330, u), 2.2, c, True)
        ctx.restore()
    gift_box(ctx, 540, 1650, 1.75, c, 1.0 if c < POP4 else 0.0, lid)
    if c >= POP4 and c < POP4 + 8:
        rays(ctx, 540, 1100, 120, 420, 1 - (c - POP4) / 8, YEL, 0.6)
    if c >= YIP4:
        for j in range(3):
            a = -2.4 + 0.5 * j
            sparkle(ctx, 560 + 330 * math.cos(a), 760 + 260 * math.sin(a), 24 + 6 * math.sin(c * 0.5 + j), GOLD)
    ctx.restore()
    if c >= YIP4:
        life.react_bubble(ctx, MOM, P(eye='shock', mouth='o', head=3 * math.sin(c * 0.5)), c, YIP4, x=830, y=640, r=110, ring=PINK)
    label(ctx, "#3: A PUPPY?!", 540, 340, 100, WHITE, 0.03, pop(c, 0, 4))
    if c < POP4:
        label(ctx, "*wiggle wiggle*", 540, 1440, 120, CYAN, -0.03, pop(c, 3, 6))
    elif c < YIP4:
        label(ctx, "*POP!*", 540, 1440, 170, GOLD, 0.04, pop(c, POP4, POP4 + 3))
    else:
        label(ctx, "*YIP! YIP!*", 540, 1440, 150, ORANGE, -0.03, pop(c, YIP4, YIP4 + 3))
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 5: close-up Mom - WHO SAID YES?!
SHOUT5 = 12


def s5(ctx, f):
    c = f - 325   # 0..59
    blurred_room(ctx, MOMX, 1150, 1.8, c)
    ctx.save(); cam(ctx, 540, 960, 1.04 + 0.06 * c / 60, 0, shake_at(c, [SHOUT5], 8, 8), f)
    rect_r(ctx, 540 - 46, 980, 92, 140, 20); fl(ctx, MOM['skin'], 6)
    rect_r(ctx, 540 - 330, 1080, 660, 1000, 230); fl(ctx, MOM['shirt'], 7)
    R = 205
    ctx.save(); ctx.translate(540, 860); ctx.rotate(math.radians(3 * math.sin(c * 0.6) if c >= SHOUT5 else 0))
    if c < SHOUT5:
        doodle.head(ctx, R, MOM, P(eye=blink('shock', c, 4), mouth='o'), 1, 6)
    else:
        doodle.head(ctx, R, MOM, P(eye='glare', mouth='shout'), 1, 6)
    ctx.restore()
    if c >= SHOUT5:
        twitch(ctx, 540 + R * 0.75, 860 - R * 0.95, c, 1.2)
        rays(ctx, 540, 860, 260, 460, 0.5 + 0.2 * math.sin(c), RED, 0.35)
    ctx.restore()
    if c < SHOUT5:
        label(ctx, "*gasp!*", 540, 1440, 140, WHITE, -0.03, pop(c, 1, 4))
    else:
        label2(ctx, "\"WHO SAID...", "...YES?!\"", WHITE, pop(c, SHOUT5, SHOUT5 + 3), 140, col2=RED, y=1420)
    return (540, 960, 1.0)


# ------------------------------------------------------------------ shot 6: wide - everyone points at Dad
SWEAT6, STOMP6 = 26, 56


def s6(ctx, f):
    c = f - 385   # 0..89
    cam_ = (1480, 1330, 0.9 + 0.04 * eio(c / 90))
    ctx.save(); cam(ctx, *cam_, 0, shake_at(c, [STOMP6], 7, 8), f)
    room(ctx, c, 3)
    ms = spring(c, STOMP6, 6)
    m = mom(ctx, c, 'glare', 'flat' if c < STOMP6 else 'shout', x=MOMX + 60 * ms, g_=None) if False else \
        mom(ctx, c, 'glare', 'flat' if c < STOMP6 else 'shout', x=MOMX + 60 * ms,
            p=dict(rsh=14 if c < STOMP6 else 120, rel=-10 if c < STOMP6 else -20, lsh=60, lel=-110))
    k = kid(ctx, c, 'happy' if c < SWEAT6 else 'smug', 'grin' if c < SWEAT6 else 'flat', x=1450, f_=1, p=dict(rsh=90, rel=0, head=-8))
    pup(ctx, 1290, GND + 10, 0.8, c, True, 1)
    d = dad(ctx, c, 'shock' if c >= SWEAT6 else 'normal', 'wavy' if c >= SWEAT6 else 'o', ph=c < SWEAT6,
            p=dict(lsh=60 if c >= SWEAT6 else 14, lel=-60, rsh=60 if c >= SWEAT6 else 40, rel=-60 if c >= SWEAT6 else -115, head=-4))
    if c >= SWEAT6:
        sweat(ctx, d['head'][0] + d['R'] * 0.9, d['head'][1] - d['R'] * 0.5, c, 1.0)
        sweat(ctx, d['head'][0] - d['R'] * 1.0, d['head'][1] - d['R'] * 0.3, c + 9, 0.8)
    ctx.restore()
    if c < SWEAT6:
        label(ctx, "\"DAD said YES!\"", 540, 1440, 130, GOLD, -0.03, pop(c, 3, 6))
    elif c < STOMP6:
        label2(ctx, "\"...he said", "YOU said!\"", WHITE, pop(c, SWEAT6, SWEAT6 + 3), 110, col2=CYAN, y=1420)
    else:
        label2(ctx, "*STOMP!* \"From now on:", "ASK ME.\"", WHITE, pop(c, STOMP6, STOMP6 + 3), 92, col2=RED, y=1420)
    return cam_


# ------------------------------------------------------------------ shot 7: medium twist - Dad does it too
NO7, TURN7, SURE7, CARD7, FACE7 = 30, 50, 64, 70, 104


def s7(ctx, f):
    c = f - 475   # 0..139
    cam_ = (1650, 1300, 1.1 + 0.04 * eio(c / 140))
    ctx.save(); cam(ctx, *cam_, 3, shake_at(c, [NO7], 5, 6), f, sy=H / 2 + 40)
    room(ctx, c, 3)
    pup(ctx, 1560, GND + 10, 0.8, c, True, 1)
    mom(ctx, c, 'glare' if c < FACE7 else 'closed', 'flat' if c < FACE7 else 'wavy', x=MOMX + 230,
        p=dict(head=-4 + (12 * math.sin(c * 0.8) if NO7 <= c < NO7 + 12 else 0)) if c < FACE7 else
        dict(rsh=150, rel=-150, lsh=60, lel=-110, head=14), crossed=True)
    if c < TURN7:
        d = dad(ctx, c, 'smug', 'grin', x=DADX - 60, f_=-1, p=dict(lsh=14, head=-6, rsh=70, rel=-40))
    else:
        d = dad(ctx, c, 'smug', 'grin', x=DADX - 60, f_=1, p=dict(lsh=14, head=-6, rsh=70, rel=-40))
    sur = c >= SURE7
    kid(ctx, c, 'happy', 'grin', x=1960, f_=-1, g=GND + (hop(c, 20, 0.5) if sur else 0),
        p=dict(rsh=150 if sur else 14, rel=-40 if sur else -10, head=-8))
    if sur and c < SURE7 + 10:
        sparkle(ctx, 1960, 1080, 30, GOLD)
    if c >= FACE7:
        twitch(ctx, 0, 0, c, 0) if False else None
    ctx.restore()
    card(ctx, 'p2', c, CARD7, 200)
    if c < NO7:
        label2(ctx, "\"Honey... can I get", "a BIG TV?\"", WHITE, pop(c, 3, 6), 92, col2=BLUE, y=1420)
    elif c < TURN7:
        label(ctx, "MOM: \"NO.\"", 540, 1440, 150, RED, 0.03, pop(c, NO7, NO7 + 3))
    elif c < SURE7:
        label(ctx, "\"...buddy?\"", 540, 1440, 140, GOLD, -0.03, pop(c, TURN7, TURN7 + 3))
    elif c < FACE7:
        label(ctx, "\"SURE, DAD!\"", 540, 1440, 150, MINT, 0.03, pop(c, SURE7, SURE7 + 3))
    else:
        label(ctx, "\"...unbelievable.\"", 540, 1440, 120, WHITE, -0.03, pop(c, FACE7, FACE7 + 3))
    return cam_


def s_loop(ctx, f):
    return s1(ctx, f, f - 615 + 2)


SHOTS = [(0, s1), (60, s2), (170, s3), (255, s4), (325, s5), (385, s6), (475, s7), (615, s_loop)]
CUTS = [60, 170, 255, 325, 385, 475, 615]
FG = (s1, s6, s_loop)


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
                              "-i", "out/ask_dad_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
