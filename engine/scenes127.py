"""'DECORATING THE TREE WITH KIDS'. Original, general-audience comedy short, 22s (tree-decorating weekend, early December).
Hook:   cosy daytime living room (tree, sofa, window with snow, rug, plant, sleeping dog): EVERY ornament is crammed on ONE
        low branch that sags to the floor (the star too), the top of the tree is bare; the kid tiptoes to hang one more,
        Mom beside him with the ornament box, twitching forced grin: "IT'S... PERFECT!!" + caption 'DECORATING THE TREE WITH KIDS:'.
Beat 1: kid hangs ornament after ornament on the same branch *plink! plink! plink!* -> branch sags *creak*.
Beat 2: Mom "Sweetie... maybe the TOP?" -> kid, arms crossed "NOPE. HERE." *plink*.
Beat 3: low angle: the kid jams the STAR on the branch tip "The STAR goes..." "...HERE!" *BOING!* the branch hits the floor;
        wide: Mom twitching "...LOVELY."
Night:  '2:00 AM:' dark, Mom in pyjamas with a flashlight re-hangs every ornament evenly *plink plink*, branch springs up
        *BOING*, star to the top *DING*. Close-up (the one face shot): flashlight-lit smug Mom "...PERFECT."
Twist:  *CLICK!* a second beam: the kid in pyjamas with HIS flashlight. "...MOM?!" "...SWEETIE?!" PLOT TWIST: HE HAD THE SAME
        PLAN. -> ornament tug-of-war "UP." "DOWN." -> 'THE NEXT MORNING:' everything back on the one branch, the kid asleep
        hugging it on guard, Mom with coffee twitching "...he's GUARDING it." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random, os
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
from scenes65 import dog
import scenes86 as R86
from scenes86 import star, FLOOR, GND
from scenes109 import presents
import scenes13
from scenes13 import card as _card13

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
PINE = hx('2fae5f'); PINE2 = hx('35b866'); PINE_D = hx('1f8a48'); BARK = hx('8a5a3a')
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('ff3b5c'), pants=hx('3d7bff'), sleeve=1.0)
KIDP = dict(KID, shirt=hx('7fb8ff'), pants=hx('7fb8ff'), shoes=hx('ffffff'))           # pyjamas
MOM = dict(doodle.MOM_G, shirt=hx('22b45a'), sleeve=1.0)
MOMP = dict(doodle.MOM_G, shirt=hx('ff9ec8'), pants=hx('ff9ec8'), shoes=hx('ffffff'), sleeve=1.0)
N = 660
KK, KM = 0.92, 1.1
TREEX = 1080
BASE = FLOOR + 10
MOMX, KIDX = 860, 1110

CAPS = {'p1': [[("DECORATING THE TREE", OUT)], [("WITH ", OUT), ("KIDS:", RED)]],
        'p2': [[("PLOT TWIST:", RED)], [("HE HAD ", OUT), ("THE SAME PLAN.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13

ORN_COL = (RED, GOLD, CYAN, PINK, PURPLE, ORANGE, BLUE, MINT)
NORN = 14


# ------------------------------------------------------------------ tree + ornaments
def tier_hw(i):
    return 260 * (1 - i * 0.19)


def tree(ctx, lf, lights=1.0, night=False):
    ctx.rectangle(TREEX - 26, BASE - 120, 52, 120); fl(ctx, BARK, 6)
    # red pot / stand
    poly(ctx, [(TREEX - 110, BASE - 70), (TREEX + 110, BASE - 70), (TREEX + 90, BASE + 30), (TREEX - 90, BASE + 30)]); fl(ctx, RED, 6)
    ctx.rectangle(TREEX - 104, BASE - 50, 208, 12); setc(ctx, GOLD); ctx.fill()
    for i in range(4):
        y0 = BASE - 100 - i * 140
        top = y0 - 250
        w = tier_hw(i)
        ctx.new_path(); ctx.move_to(TREEX - w, y0)
        for j in range(7):
            ctx.line_to(TREEX - w + 2 * w * (j + 0.5) / 7, y0 + 22)
            ctx.line_to(TREEX - w + 2 * w * (j + 1) / 7, y0)
        ctx.line_to(TREEX, top); ctx.close_path(); fl(ctx, PINE if i % 2 == 0 else PINE2, 7)
        ctx.move_to(TREEX - w * 0.45, y0 - 30); ctx.line_to(TREEX - w * 0.15, (y0 + top) / 2 + 10); setc(ctx, PINE_D); ctx.set_line_width(5); ctx.stroke()
    # little string lights (twinkle)
    if lights > 0:
        for k in range(22):
            v = (k + 0.5) / 22
            y = BASE - 140 - 520 * v
            hw = 240 * (1 - v) * 0.9
            x = TREEX + hw * math.sin(k * 1.9)
            on = (int(lf) // 6 + k) % 3 != 0
            c = (YEL, PINK, CYAN)[k % 3]
            if night and on:
                ellipse(ctx, x, y, 22, 22); setc(ctx, c + (0.35,)); ctx.fill()
            ellipse(ctx, x, y, 7, 7); setc(ctx, c if on else dark(c, 0.6)); ctx.fill()


TOPY = BASE - 100 - 3 * 140 - 250      # tree tip


def branch_pts(sag):
    r = (TREEX + 110, BASE - 200)
    tip = (TREEX + 380, BASE - 260 + sag * 230)
    c1 = (TREEX + 230, BASE - 235 - 20 * (1 - sag))
    c2 = (TREEX + 335, BASE - 245 + sag * 130)
    return r, c1, c2, tip


def bez(pts, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
    return (a * x0 + b * x1 + c * x2 + d * x3, a * y0 + b * y1 + c * y2 + d * y3)


def branch(ctx, sag):
    pts = branch_pts(sag)
    ctx.new_path(); ctx.move_to(*pts[0]); ctx.curve_to(*pts[1], *pts[2], *pts[3])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    path = ctx.copy_path()
    setc(ctx, INK); ctx.set_line_width(64); ctx.stroke()
    ctx.append_path(path); setc(ctx, PINE); ctx.set_line_width(52); ctx.stroke()
    # needle tufts
    for k in range(9):
        t = 0.08 + k * 0.11
        x, y = bez(pts, t)
        for s_ in (-1, 1):
            ctx.move_to(x, y); ctx.line_to(x + 20, y + s_ * 34)
    setc(ctx, PINE_D); ctx.set_line_width(5); ctx.stroke()


def orn(ctx, x, y, k, hang=34, sw=0.0, s=1.0):
    """ornament hanging from (x, y)"""
    c = ORN_COL[k % len(ORN_COL)]
    bx, by = x + hang * math.sin(sw), y + hang * math.cos(sw)
    ctx.move_to(x, y); ctx.line_to(bx, by); ink(ctx, 3); ctx.stroke()
    r = 30 * s
    rect_r(ctx, bx - 9 * s, by - 4 * s, 18 * s, 12 * s, 3); fl(ctx, GOLD, 3)
    ellipse(ctx, bx, by + r + 4 * s, r, r); fl(ctx, c, 4)
    if k % 3 == 1:
        ctx.move_to(bx - r * 0.9, by + r + 4 * s); ctx.line_to(bx + r * 0.9, by + r + 4 * s); setc(ctx, WHITE); ctx.set_line_width(5 * s); ctx.stroke()
    ellipse(ctx, bx - r * 0.35, by + r * 0.6 + 4 * s, r * 0.22, r * 0.16); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()


def spread_anchor(k):
    j = NORN - 1 - (k * 5) % NORN
    v = 0.06 + 0.8 * j / (NORN - 1)
    y = BASE - 170 - 520 * v
    hw = 250 * (1 - v) * 0.8
    x = TREEX + hw * math.sin(k * 2.3 + 0.7)
    return x, y


def clump_anchor(k, sag):
    pts = branch_pts(sag)
    t = 0.3 + 0.66 * ((k * 3) % 7) / 6
    x, y = bez(pts, t)
    return x + 12 * (k // 7), y + 10, 24 + 56 * (k // 7)


def ornaments(ctx, lf, u=None, n=NORN, sag=1.0, starpos=1.0, star_t=None):
    """u[k]: 0 = on the sagging branch, 1 = spread nicely over the tree. starpos 1 = branch tip, 0 = tree top"""
    u = u or [0.0] * NORN
    for k in range(int(n)):
        cx, cy, ch_ = clump_anchor(k, sag)
        sx, sy = spread_anchor(k)
        t = eio(u[k])
        x = lerp(cx, sx, t); y = lerp(cy, sy, t) - 260 * math.sin(math.pi * t)
        hang = lerp(ch_, 30, t)
        orn(ctx, x, y, k, hang, 0.08 * math.sin(lf * 0.12 + k))
    # star
    if starpos is None:
        return
    tx, ty = bez(branch_pts(sag), 1.0)
    p = eio(starpos)
    x = lerp(TREEX, tx + 30, p); y = lerp(TOPY - 10, ty + 10, p) - 300 * math.sin(math.pi * p) * (1 if star_t is None else 1)
    star(ctx, x, y, 60, 0.1 * math.sin(lf * 0.1) + 0.5 * p)


def sag_for(n, star_on):
    return clamp(0.1 + 0.055 * n + (0.25 if star_on else 0))


def box(ctx, x, y, s=1.0, a=0.0):
    """ornament box"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    rect_r(ctx, -80, -50, 160, 90, 10); fl(ctx, hx('ffd9a8'), 5)
    for j in range(3):
        ellipse(ctx, -50 + j * 50, -50, 20, 20); fl(ctx, ORN_COL[j + 2], 3)
    rect_r(ctx, -80, -30, 160, 70, 8); fl(ctx, RED, 5)
    ctx.rectangle(-80, -8, 160, 12); setc(ctx, GOLD); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ set
def room(ctx, lf, night=False):
    R86.room(ctx, lf)
    presents(ctx, TREEX - 40)
    # dog asleep in its bed by the window
    x = 470
    ellipse(ctx, x, GND + 60, 140, 36); fl(ctx, hx('8ad0ff'), 5)
    ellipse(ctx, x, GND + 48, 104, 20); setc(ctx, hx('c6ecff')); ctx.fill()
    dog(ctx, x, GND + 56, 0.46, 1, lf, sleep=True)


def dark_room(ctx, a=0.55):
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, (0.04, 0.05, 0.2, a)); ctx.fill()


def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill()


def flashlight(ctx, x, y, ang, beam=1.0, length=900, spread=0.2, col=hx('3a5ad8')):
    if beam > 0:
        ctx.new_path(); ctx.move_to(x, y)
        ctx.line_to(x + math.cos(ang - spread) * length, y + math.sin(ang - spread) * length)
        ctx.line_to(x + math.cos(ang + spread) * length, y + math.sin(ang + spread) * length); ctx.close_path()
        g = cairo.LinearGradient(x, y, x + math.cos(ang) * length, y + math.sin(ang) * length)
        g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.5 * beam); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0.1 * beam)
        ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    rect_r(ctx, -70, -13, 66, 26, 8); fl(ctx, col, 4)
    rect_r(ctx, -10, -20, 20, 40, 6); fl(ctx, YEL if beam > 0 else hx('8a8a96'), 4)
    ctx.restore()


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def mom_box(ctx, x, lf, eye='happy', mouth='grin', ch=MOM, p=None, f_=1):
    q = dict(eye=eye, mouth=mouth, lsh=30, lel=-70, rsh=20, rel=-30, head=-3)
    q.update(p or {})
    m = stand(ctx, ch, x, KM, P(**q), f_)
    box(ctx, m['back'][0] + 10, m['back'][1] - 6, 0.85)
    return m


def kid_hang(ctx, x, lf, eye='happy', mouth='grin', ch=KID, reach=1.0, hold=True, tip=0.0, f_=1, p=None):
    """kid facing right toward the branch, front arm up with an ornament"""
    q = dict(eye=eye, mouth=mouth, rsh=lerp(30, 150, reach), rel=-20, lsh=20, lel=-30, head=-4)
    q.update(p or {})
    k = stand(ctx, ch, x, KK, P(**q), f_, GND - 14 * tip)
    if hold:
        orn(ctx, k['front'][0] - 4, k['front'][1] - 6, 3, 20, 0.0)
    return k


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    room(ctx, lf)
    tree(ctx, lf)
    sag = 1.0
    branch(ctx, sag)
    ornaments(ctx, lf, None, NORN, sag, 1.0)
    m = mom_box(ctx, MOMX, lf, 'happy', 'grin', p=dict(lsh=30 + 3 * math.sin(lf * 0.9)))
    twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.9, lf, 0.9)
    sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.5, lf, 0.8)
    kid_hang(ctx, KIDX, lf, 'happy', 'grin', reach=0.55 + 0.1 * math.sin(lf * 0.3), tip=1.0)


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.04 + 0.05 * eio(pop(lf, 0, 54))
    ty = 120 if os.environ.get('THUMB') else 0
    ctx.save(); cam(ctx, 1125, 1245 - ty, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label2(ctx, "\"IT'S...", "PERFECT!!\"", WHITE, t, 128, col2=GOLD, y=1480)


# ------------------------------------------------------------------ shot 2: one more... -> maybe the TOP? -> NOPE.
def s2(ctx, f):
    il = f - 60   # 0..140
    if il < 72:
        c = il
        n = 6 + int(min(6, max(0, (c - 6) // 9)))
        sag = sag_for(n, False) + 0.03 * math.sin(c * 0.6) * (1 if (c - 6) % 9 < 4 else 0)
        z = 1.5 + 0.05 * eio(c / 72)
        ctx.save(); cam(ctx, 1260, 1330, z, -1.5, 0, f)
        room(ctx, f)
        tree(ctx, f)
        branch(ctx, sag)
        ornaments(ctx, f, None, n, sag, None)
        reach = 0.6 + 0.4 * abs(math.sin(c * math.pi / 9))
        kid_hang(ctx, KIDX + 70, c, 'happy', 'grin', reach=reach, tip=1.0)
        ctx.restore()
        label(ctx, "\"ONE more!\"", 540, 560, 110, WHITE, -0.03, pop(c, 2, 6))
        if c >= 14:
            label(ctx, "*plink!*" if c < 30 else "*plink! plink!*" if c < 48 else "*plink! plink! plink!*", 540, 1460, 100, PINK, 0.03,
                  pop(c, 14, 17))
        return
    c = il - 72   # 0..68
    n = 13
    sag = sag_for(n, False)
    z = 1.06
    ctx.save(); cam(ctx, 1110, 1290, z, 1.0, 0, f)
    room(ctx, f)
    tree(ctx, f)
    branch(ctx, sag)
    ornaments(ctx, f, None, n if c < 46 else n + 1, sag, None)
    if c < 34:   # Mom points up at the bare top
        mom_box(ctx, MOMX, c, 'happy', 'smile', p=dict(rsh=168, rel=-10))
        kid_hang(ctx, KIDX, c, 'normal', 'flat', reach=0.3, hold=False)
    else:        # arms crossed NOPE.
        mom_box(ctx, MOMX, c, 'shock', 'flat')
        kid_hang(ctx, KIDX, c, 'smug', 'grin' if c < 44 else 'smile', reach=0.0, hold=False,
                 p=dict(rsh=-60, rel=-120, lsh=60, lel=110) if c < 44 else dict(rsh=150, rel=-20))
    ctx.restore()
    if c < 34:
        label2(ctx, "\"Sweetie... maybe", "the TOP?\"", WHITE, pop(c, 3, 7), 100, col2=CYAN, y=1440)
    else:
        label2(ctx, "\"NOPE.", "HERE.\"", WHITE, pop(c, 34, 38), 130, col2=RED, y=1440)
        if c >= 46:
            label(ctx, "*plink!*", 540, 560, 100, PINK, 0.03, pop(c, 46, 49))


# ------------------------------------------------------------------ shot 3: the star -> BOING -> LOVELY.
def s3(ctx, f):
    il = f - 200   # 0..100
    if il < 52:   # low angle at the branch
        c = il
        on = c >= 24
        sag = sag_for(14, on) if on else sag_for(14, False)
        if on:
            sag = sag + 0.12 * math.sin((c - 24) * 0.7) * math.exp(-(c - 24) * 0.12)
        z = 1.5
        ctx.save(); cam(ctx, 1340, 1320, z, 4.0, shake_at(c, [24], 8, 14), f)
        room(ctx, f)
        tree(ctx, f)
        branch(ctx, sag)
        ornaments(ctx, f, None, NORN, sag, 1.0 if on else None)
        if not on:
            # star in the kid's hands, raised
            k = kid_hang(ctx, 1210, c, 'smug', 'grin', reach=1.0, hold=False, tip=1.0)
            star(ctx, k['front'][0] - 10, k['front'][1] - 50, 60, 0.2 * math.sin(c * 0.3))
        else:
            kid_hang(ctx, 1210, c, 'happy', 'grin', reach=0.0, hold=False, p=dict(rsh=150, rel=-20, lsh=-150, lel=20))
        ctx.restore()
        if not on:
            label2(ctx, "\"The STAR", "goes...\"", WHITE, pop(c, 3, 7), 116, col2=GOLD, y=500)
        else:
            label(ctx, "\"...HERE!\"", 540, 560, 130, GOLD, -0.03, pop(c, 24, 27))
            label(ctx, "*BOING!*", 540, 1460, 140, ORANGE, 0.04, pop(c, 25, 28))
        return
    c = il - 52   # 0..48 wide: Mom twitch
    sag = sag_for(14, True)
    z = 1.0
    ctx.save(); cam(ctx, 1100, 1200, z, 0, 0, f)
    room(ctx, f)
    tree(ctx, f)
    branch(ctx, sag)
    ornaments(ctx, f, None, NORN, sag, 1.0)
    m = mom_box(ctx, MOMX - 20, c, 'happy', 'grin')
    twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.9, c, 1.0)
    kid_hang(ctx, 1000, c, 'happy', 'grin', reach=0.0, hold=False, p=dict(rsh=150, rel=-20, lsh=-150, lel=20))
    ctx.restore()
    label(ctx, "\"...LOVELY.\"", 540, 1460, 124, WHITE, -0.03, pop(c, 6, 10))


# ------------------------------------------------------------------ shot 4: 2:00 AM fix + the one close-up
def fix_state(c):
    """per-ornament progress for the night fix, c 0..80"""
    return [clamp((c - 8 - k * 3.2) / 10) for k in range(NORN)]


def night_scene(ctx, f, lf, u, starpos, sag, mom=None, kid=None, beams=()):
    room(ctx, lf)
    tree(ctx, lf, night=True)
    branch(ctx, sag)
    ornaments(ctx, lf, u, NORN, sag, starpos)
    dark_room(ctx, 0.55)
    glow(ctx, TREEX, BASE - 400, 520, (1, 0.85, 0.5), 0.16)
    tree_lights_only(ctx, lf)
    out = {}
    if mom:
        out['m'] = mom(ctx)
    if kid:
        out['k'] = kid(ctx)
    for b in beams:
        flashlight(ctx, *b)
    return out


def tree_lights_only(ctx, lf):
    for k in range(22):
        v = (k + 0.5) / 22
        y = BASE - 140 - 520 * v
        hw = 240 * (1 - v) * 0.9
        x = TREEX + hw * math.sin(k * 1.9)
        on = (int(lf) // 6 + k) % 3 != 0
        c = (YEL, PINK, CYAN)[k % 3]
        if on:
            ellipse(ctx, x, y, 20, 20); setc(ctx, c + (0.4,)); ctx.fill()
            ellipse(ctx, x, y, 7, 7); setc(ctx, c); ctx.fill()


def mom_night(x, lf, eye='glare', mouth='smile', aim=-0.6, p=None):
    def fn(ctx):
        q = dict(eye=eye, mouth=mouth, rsh=110, rel=-40, lsh=20, lel=-40, head=-2)
        q.update(p or {})
        m = stand(ctx, MOMP, x, KM, P(**q), 1)
        glow(ctx, m['head'][0], m['head'][1], 260, (1, 0.95, 0.7), 0.3)
        fn.hand = m['front']; fn.aim = aim
        return m
    return fn


def s4(ctx, f):
    il = f - 300   # 0..130
    if il < 82:
        c = il
        u = fix_state(c)
        starpos = 1 - eio(pop(c, 60, 72))
        done = sum(1 for v in u if v >= 1)
        sag = clamp(sag_for(NORN - done, starpos > 0.5) * (1 - 0.0))
        sag = lerp(sag_for(14, True), 0.0, eio(pop(c, 50, 62))) + 0.1 * math.sin(max(0, c - 62) * 0.8) * math.exp(-max(0, c - 62) * 0.15) * (c > 62)
        z = 1.1
        ctx.save(); cam(ctx, 1100, 1220, z, -3.0, 0, f)
        tip = (int(c) // 5) % 2
        o = night_scene(ctx, f, f, u, starpos, sag,
                        mom=mom_night(MOMX + 40, c, 'glare', 'smile', p=dict(rsh=120 + 25 * math.sin(c * 0.6), lhip=4 * tip, rhip=-4 * tip)))
        m = o['m']
        flashlight(ctx, m['front'][0] + 20, m['front'][1] - 10, -0.45 + 0.25 * math.sin(c * 0.12), 1.0, 700, 0.22)
        ctx.restore()
        label(ctx, "2:00 AM:", 540, 330 + 0 * c, 104, CYAN, -0.03, pop(c, 0, 4))
        if 10 <= c < 50:
            label(ctx, "*plink! plink! plink!*", 540, 1460, 96, PINK, 0.03, pop(c, 10, 13))
        elif 50 <= c < 66:
            label(ctx, "*BOING!*", 540, 1460, 130, ORANGE, 0.03, pop(c, 52, 55))
        elif c >= 66:
            label(ctx, "*DING!*", 540, 1460, 130, GOLD, -0.03, pop(c, 70, 73))
        return
    c = il - 82   # 0..48 close-up
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('1a1f4a')), (1, hx('3a2a5a'))])); ctx.paint()
    z = 1.0 + 0.06 * eio(c / 48)
    ctx.save(); cam(ctx, 540, 960, z, 0, 0, f)
    # bokeh tree lights behind
    rnd = random.Random(7)
    for k in range(16):
        x = rnd.uniform(60, 1020); y = rnd.uniform(500, 1500)
        glow(ctx, x, y, rnd.uniform(40, 90), (YEL, PINK, CYAN)[k % 3], 0.35 + 0.15 * math.sin(c * 0.2 + k))
    Rt = 200
    glow(ctx, 540, 1080, 520, (1, 0.95, 0.7), 0.5)
    face(ctx, MOMP, P(eye='smug', mouth='grin', head=0), 540, 1000, Rt, 0, 1)
    sparkle(ctx, 540 + Rt * 1.15, 1000 - Rt * 0.9, 36 + 6 * math.sin(c * 0.5), GOLD)
    sparkle(ctx, 540 - Rt * 1.2, 1000 - Rt * 0.6, 24 + 6 * math.sin(c * 0.6 + 1), GOLD)
    ctx.restore()
    label(ctx, "\"...PERFECT.\"", 540, 1460, 136, GOLD, -0.03, pop(c, 6, 10))


# ------------------------------------------------------------------ shot 5: the second flashlight -> twist -> morning
def s5(ctx, f):
    lf = f - 430
    if lf >= 200:
        return s1(ctx, f, f - 630)
    if lf < 66:   # *CLICK!* second beam: face-off
        c = lf
        z = 1.12
        ctx.save(); cam(ctx, 1110, 1220, z, 0, shake_at(c, [8], 6, 10), f)
        on = c >= 8
        o = night_scene(ctx, f, f, [1.0] * NORN, 0.0, 0.0,
                        mom=mom_night(MOMX, c, 'shock' if on else 'smug', 'scream' if 8 <= c < 40 else 'flat' if on else 'grin',
                                      p=dict(rsh=95, rel=-10)),
                        kid=lambda ctx: stand(ctx, KIDP, 1400, KK, P(eye='shock' if on else 'normal', mouth='open' if on else 'flat',
                                                                     rsh=95, rel=-10, lsh=40, lel=-110, head=-3), -1))
        m, k = o['m'], o['k']
        flashlight(ctx, m['front'][0] + 18, m['front'][1] - 6, -0.02, 1.0, 560, 0.16)
        if on:
            flashlight(ctx, k['front'][0] - 18, k['front'][1] - 6, math.pi + 0.05, 1.0, 560, 0.16, hx('ff5fa8'))
            glow(ctx, m['head'][0], m['head'][1], 220, (1, 0.97, 0.7), 0.35)
            glow(ctx, k['head'][0], k['head'][1], 200, (1, 0.97, 0.7), 0.35)
        # kid's own little ornament box
        box(ctx, k['back'][0] - 14, k['back'][1] - 10, 0.7)
        ctx.restore()
        if c < 30:
            label(ctx, "*CLICK!*", 540, 560, 120, WHITE, -0.04, pop(c, 8, 11))
        if c >= 22:
            label2(ctx, "\"...MOM?!\"", "\"...SWEETIE?!\"", CYAN, pop(c, 22, 26), 110, col2=PINK, y=1440)
        return
    if lf < 136:  # twist: tug of war UP / DOWN
        c = lf - 66   # 0..70
        z = 1.15
        ctx.save(); cam(ctx, 1110, 1250, z, -2.0, 0, f)
        ph = int(c // 14)          # even = kid pulls everything DOWN, odd = Mom puts it all back UP
        tt = c - ph * 14
        up_now = ph % 2 == 1
        prev = 0.0 if up_now else 1.0
        if ph == 0:
            prev = 1.0
        tgt = 1.0 if up_now else 0.0
        u = [lerp(prev, tgt, clamp((tt - kk * 0.35) / 5)) for kk in range(NORN)]
        mu = sum(u) / NORN
        flur = 1 - mu
        sag = lerp(sag_for(NORN, True), 0.0, mu)
        speed = 1 if tt < 9 else 0
        o = night_scene(ctx, f, f, u, 1 - mu, sag,
                        mom=mom_night(MOMX, c, 'glare', 'scream' if up_now else 'flat', p=dict(rsh=160 if up_now else 60, rel=-20, lsh=150 if up_now else 20)),
                        kid=lambda ctx: stand(ctx, KIDP, 1400, KK, P(eye='glare', mouth='flat' if up_now else 'scream', rsh=60 if up_now else 160, rel=-20,
                                                                          lsh=40 if up_now else 150, lel=-20, head=-3), -1))
        if speed:
            speed_lines(ctx, TREEX + 60, BASE - 400, ph + 3, 0.2, 30, 420, (1, 1, 1))
        ctx.restore()
        card(ctx, 'p2', c, 0)
        word = ("\"DOWN.\"", "\"UP.\"", "\"DOWN!\"", "\"UP!!\"", "\"DOWN!!\"")[min(ph, 4)]
        col = PINK if ph % 2 == 0 else CYAN
        label(ctx, word, 540, 1460, 130, col, (-0.04, 0.04)[ph % 2], pop(c, ph * 14 + 1, ph * 14 + 4))
        return
    c = lf - 136   # 0..64 next morning: kid asleep hugging the branch, Mom with coffee
    z = 1.05
    ctx.save(); cam(ctx, 1110, 1290, z, 1.0, 0, f)
    room(ctx, f)
    tree(ctx, f)
    sag = 1.0
    branch(ctx, sag)
    ornaments(ctx, f, None, NORN, sag, 1.0)
    # kid asleep on his feet, hugging the branch tip, flashlight dangling
    k = stand(ctx, KIDP, 1340, KK, P(eye='closed', mouth='open', torso=-12, head=-14, rsh=120, rel=-30, lsh=110, lel=-40), -1)
    flashlight(ctx, k['back'][0] - 10, k['back'][1] + 30, 1.4, 0.0)
    R32 = __import__('scenes32')
    R32.zzz(ctx, k['head'][0] - 60, k['head'][1] - 170, c, 0.8)
    m = stand(ctx, MOMP, MOMX, KM, P(eye='happy', mouth='grin', rsh=100, rel=-110, lsh=20, lel=-30, head=-3), 1)
    mug(ctx, m['front'][0] + 6, m['front'][1] - 16, 0.85, c)
    twitch(ctx, m['head'][0] + m['R'] * 0.9, m['head'][1] - m['R'] * 0.9, c, 1.0)
    ctx.restore()
    label(ctx, "THE NEXT MORNING:", 540, 560, 96, GOLD, -0.03, pop(c, 0, 4))
    if c >= 14:
        label2(ctx, "\"...he's", "GUARDING it.\"", WHITE, pop(c, 14, 18), 118, col2=GOLD, y=1440)


def mug(ctx, x, y, s, lf):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(38, 0, 20, -1.5, 1.5); ink(ctx, 18); ctx.stroke()
    ctx.new_path(); ctx.arc(38, 0, 20, -1.5, 1.5); setc(ctx, CYAN); ctx.set_line_width(9); ctx.stroke()
    rect_r(ctx, -36, -42, 72, 84, 14); fl(ctx, CYAN, 4)
    ellipse(ctx, 0, -38, 30, 8); fl(ctx, hx('7a4a2c'), 3)
    ctx.restore()
    for k in range(2):
        ox = x - 12 * s + 24 * k * s
        ctx.new_path(); ctx.move_to(ox, y - 56 * s)
        ctx.curve_to(ox - 14 * s, y - 80 * s - 5 * math.sin(lf * 0.2 + k), ox + 14 * s, y - 94 * s, ox, y - 120 * s)
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


SHOTS = [(0, s1), (60, s2), (200, s3), (300, s4), (430, s5)]
CUTS = (60, 132, 200, 252, 300, 382, 430, 496, 566, 630)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    for c in CUTS:
        if c <= f < c + 3:
            ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, 0.22 * (1 - (f - c) / 3))); ctx.fill()
    sketch.paper(s)
    return s


CUTSET = set(CUTS) | {s_ for s_, _ in SHOTS}


def render(f):
    a = render1(f)
    if (f + 1) in CUTSET or f == N - 1:
        return a
    b = render1(f + 0.5)
    import numpy as np
    A = np.ndarray((H, a.get_stride() // 4, 4), np.uint8, a.get_data())
    B = np.ndarray((H, b.get_stride() // 4, 4), np.uint8, b.get_data())
    A[...] = ((A.astype(np.uint16) * 3 + B.astype(np.uint16)) // 4).astype(np.uint8)
    a.mark_dirty()
    return a


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/v{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/tree_decorating_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
