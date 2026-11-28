"""'DAD vs THE PINATA'. Original, general-audience comedy short, 22s.
Hook:   birthday-party living-room medium shot (balloons, HAPPY BIRTHDAY bunting, cake table, dog in a party hat):
        blindfolded Dad mid-swing with a striped party stick, the star pinata dodging away -> "HOLD... STILL!!"
        + caption 'DAD vs THE PINATA:', the birthday kid cheering in a party hat.
Beat 1: "One swing... EASY." (facing the wrong way) -> *WHOOSH!* MISS -> *SPLAT!* he smashes the birthday cake,
        frosting on his face -> "...was that the CAKE?"
Beat 2: Dutch-tilt hit montage: HIT #1: *THWACK!* the pinata swings round and *BONK!* hits him back NOPE! /
        HIT #2: THE SUPER SWING. *THWACK!!* not a dent, the pinata smirks "...not a SCRATCH?!" NOPE! /
        HIT #3: THE SPIN MOVE. *WHOOSH WHOOSH* -> *POP!* a balloon "...a BALLOON?" NOPE!
Close-up (the one face shot): blindfolded, frosted Dad "I'm STRONGER..." "...than a PINATA!!"
Twist:  the kid: "My TURN!" -> Dad "Good LUCK, kiddo." -> *tap.* -> *crack...* -> *KA-POOF!!* candy explosion ->
        PLOT TWIST: ONE TINY TAP. candy buries Dad, dog munching -> Mom walks in with a GIANT pinata
        "Who wants the BIG one?" -> kid + dog point "DAD!!" -> Dad twitch "...here we go AGAIN." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, cam, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
from scenes112 import living, heart
import scenes13
from scenes13 import card as _card13


def eio(t):
    return 0.5 - 0.5 * math.cos(math.pi * clamp(t))


RED = hx('ff3b5c'); PINK = hx('ff5fa8'); ORANGE = hx('ff8a1f'); PURPLE = hx('8a3cff'); GREEN = hx('22b45a')
BLUE = hx('1f8bff'); YEL = hx('fff27a'); GOLD = hx('ffc93c'); WHITE = (1, 1, 1); CYAN = hx('7fe3ff'); MINT = hx('3fd6a0')
DAD = dict(doodle.DAD, shirt=hx('ff7a3d'), pants=hx('3d5a9e'), shoes=hx('ffd23f'), sleeve=0.45)
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('8a3cff'), pants=hx('3fd6a0'), shoes=hx('ff5fa8'))
MOM = dict(doodle.MOM_G, shirt=hx('3fd6a0'), pants=hx('ff5fa8'))
N = 660
FLOOR, GND = 1560, 1595
KD, KK, KM = 1.08, 0.82, 0.98
PX, PTOP, PL = 1010, 400, 850      # pinata pivot x, rope top, rope length -> rest centre y 1250
DADX = 760
KIDX = 1300
CANDY = [RED, GOLD, MINT, BLUE, PINK, PURPLE, ORANGE]
STR = [PINK, GOLD, MINT, CYAN, ORANGE, PURPLE]

CAPS = {'p1': [[("DAD vs ", OUT), ("THE PIÑATA:", PINK)]],
        'p2': [[("PLOT TWIST:", RED)], [("ONE ", OUT), ("TINY TAP.", BLUE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def pinata(ctx, x, y, r, a=0.0, mood='happy', crack=0.0, lf=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.52
        pts.append((rr * math.cos(ang), rr * math.sin(ang)))
    poly(ctx, pts); path = ctx.copy_path()
    ctx.save(); ctx.clip()
    for i in range(-8, 9):    # paper fringe stripes
        yy = i * r * 0.16
        ctx.rectangle(-r * 1.2, yy, r * 2.4, r * 0.16); setc(ctx, STR[(i + 20) % 6]); ctx.fill()
        for j in range(-12, 13):
            ctx.move_to(j * r * 0.1, yy); ctx.line_to(j * r * 0.1 + 4, yy + r * 0.09)
        setc(ctx, (1, 1, 1, 0.45)); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.append_path(path); fl(ctx, (1, 1, 1, 0), 5)
    # tassels on the tips
    for k in range(1, 5):
        tx, ty = pts[k * 2]
        for j in (-1, 0, 1):
            ctx.move_to(tx, ty); ctx.line_to(tx * 1.18 + j * 8, ty * 1.18 + 14 + 4 * math.sin(lf * 0.4 + k))
        setc(ctx, STR[k % 6]); ctx.set_line_width(5); ctx.stroke()
    # face
    ellipse(ctx, 0, r * 0.02, r * 0.42, r * 0.3); setc(ctx, (1, 1, 1, 0.85)); ctx.fill()
    for sx in (-1, 1):
        ex = sx * r * 0.17
        if mood == 'happy':
            ink(ctx, 4); ctx.new_path(); ctx.arc(ex, -r * 0.0, r * 0.07, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        elif mood == 'smug':
            ellipse(ctx, ex, -r * 0.01, r * 0.05, r * 0.065); setc(ctx, INK); ctx.fill()
            ink(ctx, 4); ctx.new_path(); ctx.move_to(ex - r * 0.08, -r * 0.06); ctx.line_to(ex + r * 0.08, -r * 0.08); ctx.stroke()
        else:   # shock
            ellipse(ctx, ex, -r * 0.01, r * 0.07, r * 0.08); fl(ctx, WHITE, 3)
            ellipse(ctx, ex, 0, r * 0.03, r * 0.035); setc(ctx, INK); ctx.fill()
        ellipse(ctx, sx * r * 0.27, r * 0.1, r * 0.06, r * 0.035); setc(ctx, hx('ff8fb0')); ctx.fill()
    ink(ctx, 4); ctx.new_path()
    if mood == 'smug':
        ctx.move_to(-r * 0.1, r * 0.12); ctx.curve_to(-r * 0.02, r * 0.16, r * 0.08, r * 0.14, r * 0.13, r * 0.06)
    elif mood == 'shock':
        ctx.arc(0, r * 0.14, r * 0.05, 0, 2 * math.pi)
    else:
        ctx.arc(0, r * 0.06, r * 0.09, 0.2, math.pi - 0.2)
    ctx.stroke()
    if crack > 0:
        ink(ctx, 5); ctx.new_path()
        for k in range(4):
            a0 = 0.6 + k * 1.5
            ctx.move_to(r * 0.2 * math.cos(a0), r * 0.2 * math.sin(a0))
            ln = r * 0.85 * crack
            ctx.line_to(r * 0.4 * math.cos(a0 + 0.2), r * 0.4 * math.sin(a0 + 0.2))
            ctx.line_to(ln * math.cos(a0 - 0.1), ln * math.sin(a0 - 0.1))
        ctx.stroke()
    ctx.restore()


def hung(ctx, th, lf, mood='happy', crack=0.0, r=105, wob=0.0):
    x = PX + PL * math.sin(th); y = PTOP + PL * math.cos(th)
    ctx.move_to(PX, PTOP - 300); ctx.line_to(PX, PTOP); ctx.line_to(x, y - r); ink(ctx, 4); ctx.stroke()
    pinata(ctx, x + wob, y, r, -th * 0.8 + 0.05 * math.sin(lf * 0.2), mood, crack, lf)
    return x, y


def candy(ctx, x, y, s, a, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    for sd in (-1, 1):
        poly(ctx, [(sd * 14, 0), (sd * 30, -11), (sd * 30, 11)]); fl(ctx, col, 2.5)
    ellipse(ctx, 0, 0, 17, 12); fl(ctx, col, 3)
    ellipse(ctx, -5, -4, 5, 3); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()


def balloon(ctx, x, y, col, r, ax, ay, lf, k=0):
    sw = 8 * math.sin(lf * 0.08 + k)
    ctx.move_to(x + sw, y + r * 1.2); ctx.curve_to(x + sw, y + r * 2, ax + 10, ay - 120, ax, ay); ink(ctx, 2.5); ctx.stroke()
    ellipse(ctx, x + sw, y, r, r * 1.2); fl(ctx, col, 5)
    poly(ctx, [(x + sw - 8, y + r * 1.25), (x + sw + 8, y + r * 1.25), (x + sw, y + r * 1.14)]); fl(ctx, col, 3)
    ellipse(ctx, x + sw - r * 0.35, y - r * 0.45, r * 0.16, r * 0.26, -0.4); setc(ctx, (1, 1, 1, 0.6)); ctx.fill()


BALLOONS = [(330, 1030, RED, 52), (420, 980, GOLD, 50), (380, 1120, BLUE, 48), (470, 1080, MINT, 46), (455, 1215, PINK, 44)]


def balloons(ctx, lf, popped=False):
    for k, (x, y, c, r) in enumerate(BALLOONS):
        if popped and k == 4:
            continue
        balloon(ctx, x, y, c, r, 360, 1440, lf, k)
    for k, (x, y, c, r) in enumerate(((1560, 980, PURPLE, 50), (1650, 1040, ORANGE, 48))):
        balloon(ctx, x, y, c, r, 1600, 1040 + 200, lf, k + 3)


def bunting_banner(ctx, lf):
    word = "HAPPY BIRTHDAY"
    x0, x1, y0 = 620, 1260, 690
    ctx.move_to(x0, y0); ctx.curve_to(x0 + 200, y0 + 70, x1 - 200, y0 + 70, x1, y0); ink(ctx, 3); ctx.stroke()
    n = len(word)
    for k, ch in enumerate(word):
        if ch == ' ':
            continue
        u = (k + 0.5) / n
        x = lerp(x0, x1, u); y = y0 + 210 * u * (1 - u)
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.06 * math.sin(lf * 0.1 + k))
        poly(ctx, [(-21, 0), (21, 0), (0, 58)]); fl(ctx, STR[k % 6], 3)
        text(ctx, ch, 0, 30, 24, WHITE, ow=0, shadow=False)
        ctx.restore()


def cake_table(ctx, lf, smashed=0.0):
    x = 440
    rect_r(ctx, x - 125, 1440, 250, 22, 8); fl(ctx, hx('c98a52'), 4)
    for lx in (x - 105, x + 85):
        rect_r(ctx, lx, 1460, 20, FLOOR + 20 - 1460, 6); fl(ctx, hx('a8683e'), 3)
    ellipse(ctx, x, 1440, 100, 12); fl(ctx, WHITE, 3)   # plate
    if smashed <= 0:
        rect_r(ctx, x - 70, 1360, 140, 80, 14); fl(ctx, hx('ff9ec7'), 4)
        rect_r(ctx, x - 46, 1300, 92, 62, 12); fl(ctx, hx('fff0f6'), 4)
        for k in range(5):
            ellipse(ctx, x - 56 + k * 28, 1366, 14, 10); setc(ctx, WHITE); ctx.fill()
        for k, cx_ in enumerate((x - 24, x, x + 24)):
            rect_r(ctx, cx_ - 5, 1262, 10, 40, 3); fl(ctx, STR[k], 2.5)
            fy = 1252 + 3 * math.sin(lf * 0.7 + k)
            ellipse(ctx, cx_, fy, 6, 11); setc(ctx, hx('ffcf3d')); ctx.fill()
    else:
        ctx.new_path(); ctx.move_to(x - 110, 1440)
        for k in range(9):
            ctx.line_to(x - 110 + k * 27.5, 1408 - 14 * ((k * 7) % 3))
        ctx.line_to(x + 110, 1440); ctx.close_path(); fl(ctx, hx('ff9ec7'), 4)
        for k in range(6):
            ellipse(ctx, x - 80 + k * 32, 1410 - 8 * (k % 2), 16, 10); setc(ctx, WHITE); ctx.fill()
        rect_r(ctx, x + 30, 1418, 10, 30, 3); fl(ctx, STR[1], 2.5)


def party_hat(ctx, x, y, R, col=PINK, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    poly(ctx, [(-R * 0.42, -R * 0.78), (R * 0.42, -R * 0.78), (0, -R * 1.65)]); fl(ctx, col, 4)
    for k in range(3):
        ellipse(ctx, -R * 0.2 + k * R * 0.2, -R * 0.98 - k * R * 0.12, R * 0.06, R * 0.06); setc(ctx, WHITE); ctx.fill()
    ellipse(ctx, 0, -R * 1.68, R * 0.12, R * 0.12); fl(ctx, GOLD, 3)
    ctx.restore()


def party_room(ctx, lf, popped=False, smashed=0.0, dog_on=True, dog_eat=False):
    living(ctx, lf)
    bunting_banner(ctx, lf)
    balloons(ctx, lf, popped)
    cake_table(ctx, lf, smashed)
    if dog_on:
        dog(ctx, 1330, GND + 20, 0.42, -1, lf, sleep=False)
        party_hat(ctx, 1330 - 0.42 * 140, GND + 20 - 0.42 * 250, 0.42 * 80 * 1.2, MINT, -0.25)


# ------------------------------------------------------------------ people
def stand(ctx, ch, x, k, p, f_=1, g=GND):
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def blindfold(ctx, d, p, f_, up=False):
    R = d['R']; hx_, hy_ = d['head']
    a = math.radians(p['rot'] + p['torso'] + p.get('head', 0)) * f_
    ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(a)
    y = -0.62 * R if up else 0.1 * R
    for j in (-1, 1):   # knot tails
        poly(ctx, [(-f_ * 0.95 * R, y), (-f_ * 1.45 * R, y + j * 0.18 * R + 0.25 * R), (-f_ * 1.35 * R, y + j * 0.05 * R + 0.38 * R)]); fl(ctx, RED, 3.5)
    rect_r(ctx, -1.06 * R, y - 0.17 * R, 2.12 * R, 0.34 * R, 0.12 * R); fl(ctx, RED, 4)
    for k in range(5):
        ellipse(ctx, -0.8 * R + k * 0.4 * R, y, 0.05 * R, 0.05 * R); setc(ctx, WHITE); ctx.fill()
    ctx.restore()


def frosting(ctx, d):
    R = d['R']; hx_, hy_ = d['head']
    for (ox, oy, r) in ((-0.5, 0.45, 0.2), (0.35, 0.55, 0.16), (0.1, -0.5, 0.18), (0.62, 0.15, 0.12), (-0.25, 0.7, 0.1)):
        ellipse(ctx, hx_ + ox * R, hy_ + oy * R, r * R, r * R * 0.8); fl(ctx, hx('ffd0e4'), 3)
        ellipse(ctx, hx_ + ox * R - r * R * 0.3, hy_ + oy * R - r * R * 0.3, r * R * 0.25, r * R * 0.18); setc(ctx, WHITE); ctx.fill()
    sparkle(ctx, hx_ + 0.1 * R, hy_ - 0.7 * R, 0.1 * R, hx('ff3b5c'))


def stick(ctx, hx_, hy_, ang, L=300):
    vx, vy = math.cos(ang), math.sin(ang)
    nx, ny = -vy * 14, vx * 14
    x0, y0 = hx_ - vx * 16, hy_ - vy * 16
    x1, y1 = hx_ + vx * L, hy_ + vy * L
    poly(ctx, [(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]); path = ctx.copy_path()
    ctx.save(); ctx.clip()
    for k in range(-2, 14):
        t0 = k * 30
        ax, ay = x0 + vx * t0, y0 + vy * t0
        poly(ctx, [(ax + nx * 1.5, ay + ny * 1.5), (ax + vx * 15 + nx * 1.5 + vx * 12, ay + vy * 15 + ny * 1.5 + vy * 12),
                   (ax + vx * 15 - nx * 1.5, ay + vy * 15 - ny * 1.5), (ax - nx * 1.5 - vx * 12, ay - ny * 1.5 - vy * 12)])
        setc(ctx, WHITE if k % 2 else RED); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.append_path(path); fl(ctx, (1, 1, 1, 0), 4)
    for j, c in enumerate((GOLD, CYAN)):   # ribbons at the tip
        ctx.move_to(x1, y1); ctx.curve_to(x1 + 30, y1 + 30 + j * 20, x1 - 10, y1 + 60, x1 + 20 * (1 - 2 * j), y1 + 90)
        setc(ctx, c); ctx.set_line_width(6); ctx.stroke()
    return x1, y1


def dadbat(ctx, x, p, f_=1, g=GND, up=False, frost=False, stick_on=True, extra=0.0):
    d = stand(ctx, DAD, x, KD, p, f_, g)
    if frost:
        frosting(ctx, d)
    blindfold(ctx, d, p, f_, up)
    tip = None
    if stick_on:
        a = math.radians(p['rot'] + p['rsh'] + p['rel'] + extra)
        vx, vy = f_ * math.sin(a), math.cos(a)
        tip = stick(ctx, d['front'][0], d['front'][1], math.atan2(vy, vx))
    d['tip'] = tip
    return d


def kid(ctx, x, lf, eye='happy', mouth='grin', f_=-1, cheer=True, p=None):
    j = 14 * math.sin(lf * 0.6) if cheer else 0
    q = p or P(eye=eye, mouth=mouth, lsh=160 + j, lel=10, rsh=150 - j, rel=-10, head=-4)
    d = stand(ctx, KID, x, KK, q, f_)
    party_hat(ctx, d['head'][0], d['head'][1], d['R'], GOLD, -0.08 * f_)
    return d


def stars(ctx, x, y, lf, n=4, r=90):
    for k in range(n):
        a = lf * 0.15 + k * 2 * math.pi / n
        sparkle(ctx, x + r * math.cos(a), y + r * 0.35 * math.sin(a), 22, YEL)


def nope(ctx, t):
    if t <= 0:
        return
    s = 1.6 - 0.6 * eout(min(1, t * 1.5))
    ctx.save(); ctx.translate(540, 1100); ctx.rotate(-0.18); ctx.scale(s, s)
    rect_r(ctx, -230, -70, 460, 140, 20); setc(ctx, (1, 1, 1, 0.92)); ctx.fill_preserve(); setc(ctx, RED); ctx.set_line_width(12); ctx.stroke()
    text(ctx, "NOPE!", 0, 40, 120, RED, ow=0)
    ctx.restore()


def swoosh(ctx, cx, cy, r, a0, a1, a=0.8):
    for k in range(3):
        ctx.new_path(); ctx.arc(cx, cy, r + k * 22, min(a0, a1), max(a0, a1))
        setc(ctx, (1, 1, 1, a * (1 - k * 0.25))); ctx.set_line_width(9 - k * 2); ctx.stroke()


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    party_room(ctx, lf)
    th = 0.17 + 0.03 * math.sin(lf * 0.25)
    hung(ctx, th, lf, 'happy')
    jig = 4 * math.sin(lf * 1.1)
    p = P(eye='shock', mouth='scream', lsh=118 + jig, lel=10, rsh=122 + jig, rel=8, torso=14, head=-6,
          lhip=-25, lkn=20, rhip=25, rkn=10)
    d = dadbat(ctx, DADX, p, 1)
    swoosh(ctx, d['front'][0], d['front'][1], 250, -1.2, 0.15)
    sweat(ctx, d['head'][0] - d['R'] * 0.9, d['head'][1] - d['R'] * 0.4, lf, 0.9)
    kid(ctx, KIDX, lf, 'happy', 'scream')
    return d


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.15 + 0.03 * eio(pop(lf, 0, 54))
    ctx.save(); cam(ctx, 960, 1250, z, 0, 3 + shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"HOLD...", "STILL!!\"", WHITE, t, 124, col2=GOLD, y=1440)
    if lf < 60:
        label(ctx, "*WHOOSH!*", 760, 700, 64, CYAN, 0.08, 1 if lf == f else pop(lf, 3, 6))


# ------------------------------------------------------------------ shot 2: wrong way -> miss -> SPLAT the cake
def s2(ctx, f):
    il = f - 60   # 0..100
    z = 1.22 + 0.08 * eio(pop(il, 50, 64))
    ctx.save(); cam(ctx, 760, 1260, z, 0, shake_at(il, [60], 10, 18), f)
    smashed = il >= 60
    party_room(ctx, il + 60, smashed=1.0 if smashed else 0.0)
    hung(ctx, 0.02 * math.sin(il * 0.1), il, 'happy' if il < 60 else 'shock')
    frost = il >= 60
    if il < 30:
        p = P(eye='smug', mouth='grin', lsh=170, lel=30, rsh=165, rel=35, torso=-4, head=-6)
        d = dadbat(ctx, 720, p, -1)
    elif il < 40:        # swing 1 (miss) through the air
        u = eio(pop(il, 30, 36))
        p = P(eye='glare', mouth='scream', lsh=lerp(170, 100, u), lel=lerp(30, 0, u), rsh=lerp(165, 100, u), rel=lerp(35, 0, u), torso=8 * u)
        d = dadbat(ctx, 720, p, -1)
        if il >= 34:
            swoosh(ctx, d['front'][0], d['front'][1], 260, math.pi + 0.4, math.pi + 1.6)
    elif il < 60:        # wind up again... CHOP down
        u = eio(pop(il, 40, 52)); v = ein(pop(il, 54, 60))
        sh = lerp(lerp(100, 175, u), 75, v)
        p = P(eye='glare', mouth='grin' if il < 54 else 'scream', lsh=sh, lel=20 * (1 - v), rsh=sh, rel=25 * (1 - v), torso=lerp(-6, 20, v))
        d = dadbat(ctx, 720, p, -1)
    else:
        sq = math.exp(-(il - 60) * 0.25)
        p = P(eye='shock', mouth='flat' if il < 74 else 'open', lsh=78, lel=0, rsh=75, rel=0, torso=18 - 10 * (1 - sq), head=4)
        d = dadbat(ctx, 720, p, -1, frost=True)
        if il < 76:   # flying frosting blobs
            ph = clamp((il - 60) / 16)
            rnd = random.Random(3)
            for k in range(10):
                ang = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(150, 360)
                ex = 440 + math.cos(ang) * sp * ph; ey = 1400 + math.sin(ang) * sp * ph + 400 * ph * ph
                ellipse(ctx, ex, ey, 16 * (1 - ph * 0.5), 12 * (1 - ph * 0.5)); fl(ctx, hx('ffd0e4') if k % 2 else WHITE, 2.5)
    kid(ctx, KIDX - 40, il + 60, 'shock' if il >= 60 else 'happy', 'open' if il >= 60 else 'grin', cheer=il < 60)
    ctx.restore()
    if il < 30:
        label2(ctx, "\"One swing...", "EASY.\"", WHITE, pop(il, 2, 6), 116, col2=MINT, y=1440)
    elif il < 46:
        label(ctx, "*WHOOSH!*", 540, 640, 130, CYAN, -0.05, pop(il, 33, 36))
        label(ctx, "MISS!", 540, 1440, 130, GOLD, 0.04, pop(il, 37, 40))
    elif il < 60:
        pass
    else:
        label(ctx, "*SPLAT!*", 540, 640, 150, PINK, 0.05, pop(il, 60, 63))
        if il >= 74:
            label2(ctx, "\"...was that", "the CAKE?\"", WHITE, pop(il, 74, 78), 112, col2=PINK, y=1440)


# ------------------------------------------------------------------ shot 3: hit montage (Dutch tilt)
TRIES = [("HIT #1:", "THE BIG ONE."), ("HIT #2:", "THE SUPER SWING."), ("HIT #3:", "THE SPIN MOVE.")]


def s3(ctx, f):
    il = f - 160   # 0..150
    i, c = min(2, il // 50), il - 50 * min(2, il // 50)
    rot = (7, -7, 7)[i]
    hits = ([20, 34], [22], [24])[i]
    ctx.save(); cam(ctx, (880, 900, 720)[i], 1270, 1.2, rot, shake_at(c, hits, 8, 16 if i != 1 else 26), f)
    party_room(ctx, il + 160, popped=(i == 2 and c >= 24), smashed=1.0)
    kid(ctx, KIDX - 30, il + 160, 'happy', 'grin')
    if i == 0:
        # wind-up -> THWACK (it flies away) -> swings back -> BONK on Dad's head
        if c < 20:
            th = 0.02 * math.sin(c * 0.2)
        elif c < 27:
            th = 0.75 * eout(pop(c, 20, 27))
        elif c < 34:
            th = lerp(0.75, -0.27, eio(pop(c, 27, 34)))
        else:
            th = -0.27 * math.cos((c - 34) * 0.25) * math.exp(-(c - 34) * 0.08)
        hung(ctx, th, c, 'shock' if 20 <= c < 34 else 'smug' if c >= 34 else 'happy')
        if c < 20:
            u = eio(pop(c, 0, 14)); v = ein(pop(c, 14, 20))
            sh = lerp(lerp(150, 200, u), 110, v)
            p = P(eye='glare', mouth='grin', lsh=sh, lel=lerp(40, 0, v), rsh=sh, rel=lerp(40, 0, v), torso=-10 * u * (1 - v) + 10 * v)
            dadbat(ctx, DADX, p, 1)
        elif c < 34:
            p = P(eye='happy', mouth='grin', lsh=110, lel=0, rsh=105, rel=0, torso=10, head=-6)
            dadbat(ctx, DADX, p, 1)
        else:
            k_ = math.exp(-(c - 34) * 0.15)
            p = P(eye='closed', mouth='wavy', rot=-14 * k_ - 6, lsh=40, lel=-20, rsh=30, rel=-20, head=-8, lhip=-20, lkn=10, rhip=20, rkn=10)
            d = dadbat(ctx, DADX - 20, p, 1)
            stars(ctx, d['head'][0], d['head'][1] - d['R'] * 1.2, c)
    elif i == 1:
        # big charge -> THWACK!! -> nothing; pinata smirks
        hung(ctx, 0.0, c, 'smug' if c >= 22 else 'happy', wob=6 * math.sin(c * 2) * (1 if 22 <= c < 30 else 0))
        if c < 18:
            jig = 5 * math.sin(c * 2.4)
            p = P(eye='glare', mouth='scream', lsh=205 + jig, lel=40, rsh=200 + jig, rel=60, torso=-14, lhip=-20, lkn=20, rhip=20, rkn=10)
            d = dadbat(ctx, DADX + jig, p, 1)
            sweat(ctx, d['head'][0] - d['R'] * 0.9, d['head'][1] - d['R'] * 0.4, c, 0.9)
        else:
            v = ein(pop(c, 18, 22))
            vib = 6 * math.sin(c * 3) * (1 if c >= 22 else 0) * math.exp(-max(0, c - 22) * 0.1)
            p = P(eye='glare' if c < 22 else 'shock', mouth='scream' if c < 30 else 'open', lsh=lerp(205, 112, v) + vib, lel=lerp(40, 0, v),
                  rsh=lerp(200, 108, v) + vib, rel=lerp(40, 0, v), torso=lerp(-14, 10, v))
            d = dadbat(ctx, DADX + vib, p, 1)
            if c >= 22:
                for k in range(6):
                    a = k * 1.05
                    ctx.move_to(PX - 120 + 60 * math.cos(a), 1250 + 60 * math.sin(a)); ctx.line_to(PX - 120 + 110 * math.cos(a), 1250 + 110 * math.sin(a))
                ink(ctx, 6); ctx.stroke()
    else:
        # spins around -> swings the wrong way -> POP a balloon
        hung(ctx, 0.02 * math.sin(c * 0.2), c, 'happy')
        if c < 22:
            f_ = 1 if (c // 3) % 2 == 0 else -1
            p = P(eye='happy', mouth='grin', lsh=150, lel=20, rsh=150, rel=20, torso=-6, lhip=-30 * f_, lkn=20, rhip=20, rkn=10)
            d = dadbat(ctx, DADX, p, f_)
            for k in range(3):
                ctx.new_path(); ctx.arc(DADX, 1300 - k * 60, 200 + k * 20, 0.2 + c * 0.6, 1.6 + c * 0.6); setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(7); ctx.stroke()
        else:
            v = ein(pop(c, 22, 24))
            p = P(eye='shock' if c >= 30 else 'glare', mouth='open' if c >= 30 else 'scream', lsh=lerp(160, 112, v), lel=0, rsh=lerp(160, 108, v), rel=0, torso=10 * v)
            d = dadbat(ctx, DADX, p, -1)
            if 24 <= c < 34:
                ph = (c - 24) / 10
                x_, y_ = BALLOONS[4][0], BALLOONS[4][1]
                for k in range(10):
                    a = k * 0.63
                    ctx.move_to(x_ + 30 * math.cos(a) * (1 + ph), y_ + 30 * math.sin(a) * (1 + ph))
                    ctx.line_to(x_ + 80 * math.cos(a) * (1 + ph), y_ + 80 * math.sin(a) * (1 + ph))
                setc(ctx, PINK); ctx.set_line_width(6); ctx.stroke()
                for k in range(5):
                    ellipse(ctx, x_ + 90 * math.cos(k * 1.3) * ph * 1.5, y_ + 90 * math.sin(k * 1.3) * ph * 1.5 + 60 * ph, 14, 8, k); fl(ctx, PINK, 2)
    ctx.restore()
    label2(ctx, TRIES[i][0], TRIES[i][1], GOLD, pop(c, 0, 4), 88, col2=WHITE, y=470)
    if i == 0:
        if 20 <= c < 34:
            label(ctx, "*THWACK!*", 540, 1440, 130, ORANGE, -0.03, pop(c, 20, 23))
        if c >= 34:
            label(ctx, "*BONK!*", 540, 1440, 140, PINK, 0.04, pop(c, 34, 37))
        nope(ctx, pop(c, 42, 48))
    if i == 1:
        if c < 18:
            label(ctx, "*HNNNNG...*", 540, 1440, 110, CYAN, -0.03, pop(c, 2, 6))
        elif c < 30:
            label(ctx, "*THWACK!!*", 540, 1440, 140, ORANGE, 0.04, pop(c, 22, 25))
        else:
            label2(ctx, "\"...not a", "SCRATCH?!\"", WHITE, pop(c, 30, 34), 108, col2=GOLD, y=1440)
        nope(ctx, pop(c, 43, 48))
    if i == 2:
        if c < 22:
            label(ctx, "*SPIN SPIN!*", 540, 1440, 120, CYAN, -0.03, pop(c, 2, 6))
        elif c < 32:
            label(ctx, "*POP!*", 540, 1440, 150, RED, 0.04, pop(c, 24, 27))
        else:
            label2(ctx, "\"...a", "BALLOON?\"", WHITE, pop(c, 32, 36), 112, col2=PINK, y=1440)
        nope(ctx, pop(c, 43, 48))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 310   # 0..70
    z = 1.0 + 0.07 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('fff0c9')), (1, hx('ffd9a0'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, shake_at(il, [36], 8, 14), f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.02, (1, 1, 1), 0.45, 16)
    rnd = random.Random(4)
    for k in range(14):
        candy(ctx, rnd.uniform(80, 1000), rnd.uniform(500, 1500) + (il * 3 + k * 40) % 200 - 100, 1.4, rnd.uniform(0, 6) + il * 0.05, CANDY[k % 7])
    Rt = 200
    p = P(eye='glare', mouth='grin' if il < 36 else 'scream')
    face(ctx, DAD, p, 540, 1000, Rt, 0.04 * math.sin(il * 0.2))
    d = {'head': (540, 1000), 'R': Rt}
    frosting(ctx, d)
    blindfold(ctx, d, P(), 1)
    sweat(ctx, 780, 900, il, 1.2)
    twitch(ctx, 300, 760, il, 1.4)
    ctx.restore()
    label(ctx, "\"I'm STRONGER...", 540, 1370, 104, WHITE, -0.03, pop(il, 3, 7))
    if il >= 36:
        label(ctx, "...than a PIÑATA!!\"", 540, 1480, 96, GOLD, 0.03, pop(il, 36, 40))


# ------------------------------------------------------------------ shot 5: one tiny tap -> candy -> the BIG one
CANDY_N = 60


def candies_fly(ctx, ph, cx, cy):
    rnd = random.Random(17)
    for k in range(CANDY_N):
        ang = rnd.uniform(-math.pi, 0.2); sp = rnd.uniform(250, 900)
        t = ph * rnd.uniform(0.8, 1.2)
        x = cx + math.cos(ang) * sp * t
        y = cy + math.sin(ang) * sp * t + 1400 * t * t
        y = min(y, GND + 60 - (k % 5) * 12)
        candy(ctx, x, y, 1.1, rnd.uniform(0, 6) + t * 8, CANDY[k % 7])
    for k in range(30):   # confetti
        x = cx + rnd.uniform(-600, 600) * ph; y = cy - 300 * ph + 900 * ph * ph + rnd.uniform(-200, 200)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 6) + ph * 10)
        ctx.rectangle(-9, -5, 18, 10); setc(ctx, STR[k % 6]); ctx.fill(); ctx.restore()


def candy_pile(ctx, h, x=DADX, w=300, seed=8):
    if h <= 0:
        return
    rnd = random.Random(seed)
    for k in range(int(70 + 90 * h)):
        u = rnd.uniform(-1, 1)
        top = GND + 50 - h * 230 * (1 - u * u)
        y = rnd.uniform(top, GND + 60)
        candy(ctx, x + u * w, y, 1.05, rnd.uniform(0, 6), CANDY[k % 7])


def s5(ctx, f):
    lf = f - 380
    if lf >= 250:
        return s1(ctx, f, f - 630)
    if lf < 80:
        zoom, cx, cy = 1.15 + 0.12 * eio(pop(lf, 40, 78)), lerp(930, 960, eio(pop(lf, 40, 78))), lerp(1250, 1300, eio(pop(lf, 40, 78)))
    elif lf < 150:
        zoom, cx, cy = 1.15, 930, 1260
    else:
        u = eio(pop(lf, 150, 170))
        zoom, cx, cy = lerp(1.15, 1.08, u), lerp(930, 1000, u), lerp(1260, 1230, u)
    ctx.save(); cam(ctx, cx, cy, zoom, 0, shake_at(lf, [80], 14, 28), f)
    boom = lf >= 80
    party_room(ctx, lf + 380, popped=True, smashed=1.0, dog_on=False)
    # pinata
    if not boom:
        crack = eio(pop(lf, 64, 78))
        wob = 5 * math.sin(lf * 2.5) * (1 if 64 <= lf < 80 else 0)
        mood = 'happy' if lf < 62 else 'shock'
        hung(ctx, 0.0, lf, mood, crack, wob=wob)
    else:
        ctx.move_to(PX, PTOP - 300); ctx.line_to(PX, PTOP + PL - 100); ink(ctx, 4); ctx.stroke()
        rect_r(ctx, PX - 22, PTOP + PL - 110, 44, 26, 6); fl(ctx, PINK, 3)
    # dog
    dog(ctx, 1330 if lf < 130 else 1200, GND + 20, 0.42, -1, lf)
    party_hat(ctx, (1330 if lf < 130 else 1200) - 0.42 * 140, GND + 20 - 0.42 * 250, 0.42 * 80 * 1.2, MINT, -0.25)
    # Dad, leaning on his stick with the blindfold pushed up
    pile = eout(pop(lf, 84, 140))
    if lf < 80:
        p = P(eye='smug', mouth='grin', lsh=30, lel=-20, rsh=40, rel=60, torso=-4, head=-6)
        d = dadbat(ctx, DADX - 40, p, 1, up=True, frost=True, extra=120)
    elif lf < 220:
        p = P(eye='shock', mouth='scream' if lf < 120 else 'open', lsh=150, lel=20, rsh=160, rel=10, head=6)
        d = dadbat(ctx, DADX - 40, p, 1, up=True, frost=True, stick_on=False)
    else:
        p = P(eye='glare', mouth='flat', lsh=20, lel=-10, rsh=20, rel=-10, head=-6)
        d = dadbat(ctx, DADX - 40, p, 1, up=True, frost=True, stick_on=False)
        twitch(ctx, d['head'][0] + 110, d['head'][1] - 110, lf, 0.8)
    if boom:
        candy_pile(ctx, pile, DADX - 40, 300)
        candy_pile(ctx, pile * 0.4, 1150, 160, seed=9)
    # kid
    if lf < 40:
        u = eio(pop(lf, 0, 30))
        x = lerp(KIDX, 1110, u); hopy = 10 * abs(math.sin(lf * 0.4)) * (1 - u)
        kid(ctx, x, lf, p=P(eye='happy', mouth='grin', lsh=20, lel=-20, rsh=-20, rel=-20, lhip=14 * math.sin(lf * 0.8), rhip=-14 * math.sin(lf * 0.8)))
    elif lf < 80:
        reach = eio(pop(lf, 54, 60))
        kid(ctx, 1110, lf, p=P(eye='happy', mouth='smile', lsh=20, lel=-20, rsh=lerp(30, 150, reach), rel=lerp(-20, 0, reach), head=-6))
    elif lf < 200:
        kid(ctx, 1110, lf, 'happy', 'scream')
    else:
        kid(ctx, 1110, lf, p=P(eye='happy', mouth='grin', lsh=20, lel=-20, rsh=95, rel=0, head=-4))
    if boom and lf < 140:
        candies_fly(ctx, clamp((lf - 80) / 40), PX, PTOP + PL)
    if 80 <= lf < 90:
        rays(ctx, PX, PTOP + PL, 60, 420 * (lf - 79) / 10, 0.3, hx('fff27a'), 0.8, 14)
    # Mom with the GIANT pinata
    if lf >= 150:
        u = eio(pop(lf, 150, 176))
        mx = lerp(1480, 1360, u)
        walk = 14 * math.sin(lf * 0.8) * (1 - pop(lf, 170, 176))
        m = stand(ctx, MOM, mx, KM, P(eye='happy', mouth='grin', lsh=170, lel=10, rsh=165, rel=10, lhip=walk, rhip=-walk), -1)
        pinata(ctx, mx, m['head'][1] - m['R'] * 1.0 - 190, 230, 0.05 * math.sin(lf * 0.2), 'smug' if lf >= 200 else 'happy', 0, lf)
    ctx.restore()
    # labels
    if lf < 30:
        label(ctx, "\"My TURN!\"", 540, 1440, 124, WHITE, -0.03, pop(lf, 2, 6))
    elif lf < 56:
        label2(ctx, "\"Good LUCK,", "kiddo.\"", WHITE, pop(lf, 30, 34), 112, col2=MINT, y=1440)
    elif lf < 66:
        label(ctx, "*tap.*", 540, 1440, 120, CYAN, 0.03, pop(lf, 58, 61))
    elif lf < 80:
        label(ctx, "*crack...*", 540, 1440, 110, GOLD, -0.03, pop(lf, 66, 69))
    elif lf < 150:
        if lf < 92: label(ctx, "*KA-POOF!!*", 540, 640, 140, PINK, -0.05, pop(lf, 80, 83))
        if lf >= 90:
            card(ctx, 'p2', lf, 90)
        if lf >= 112:
            label(ctx, "\"...ONE TAP?!\"", 540, 1440, 124, WHITE, 0.03, pop(lf, 112, 116))
    elif lf < 200:
        label2(ctx, "\"Who wants...", "the BIG one?\"", WHITE, pop(lf, 156, 160), 108, col2=PURPLE, y=1440)
    elif lf < 220:
        label(ctx, "\"DAD!!\"", 540, 1440, 150, GOLD, -0.04, pop(lf, 200, 203))
    else:
        label2(ctx, "\"...here we", "go AGAIN.\"", WHITE, pop(lf, 222, 226), 116, col2=GOLD, y=1440)


SHOTS = [(0, s1), (60, s2), (160, s3), (310, s4), (380, s5)]
CUTS = (60, 160, 210, 260, 310, 380, 630)


def render(f):
    import sketch
    sketch.BOIL[0] = f // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.5 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/dad_vs_pinata_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
