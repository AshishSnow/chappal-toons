"""'FILMING THE SCHOOL CONCERT'. Original, general-audience comedy short, 22s (holiday-concert season).
Hook:   school-hall side view (stage with red curtains, paper snowflakes, cardboard tree, kids on risers):
        Mom in the front row, phone held high, happy-sobbing "MY BABY!!" + caption 'FILMING THE SCHOOL CONCERT:'.
Beat 1: 'SONG 1:' every kid sings, OUR kid just waves the whole time "HI MOM!!" -> Mom waves back, sobbing "SO TALENTED."
Beat 2: 'SONG 2:' his elf hat slides over his eyes, he wanders off the riser *BONK* into the cardboard tree -> *CRASH!*
        Mom (still filming) "...STILL FILMING!"
Beat 3: a tall dad stands up right in front of her -> low angle: Mom ON a chair, arms at max "I GOT IT!!"
Close-up (the one face shot): Mom wipes a tear "20 minutes of..." "...PURE GOLD."
Twist:  living room: family huddles round the phone "Let's WATCH it!" *tap* -> the phone fills the screen: it's MOM's
        face sobbing "MY BABY!!" -> PLOT TWIST: SHE FILMED HERSELF. -> kid "...where am I?" -> Dad snorts ->
        Mom twitches "...NEXT YEAR." -> hook loop."""
from eng3 import *
import doodle, sys, subprocess, random
from doodle import INK, fl, ink, draw
from scenes6 import pop, sparkle, shake_at
from scenes32 import label, rect_r, face, rays
from scenes48 import label2
from scenes58 import sweat, twitch
import scenes86 as R86
from scenes86 import xtree, star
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
TEAR = hx('5ac8ff')
MOM = dict(doodle.MOM_G, shirt=hx('ff5fa8'), pants=hx('3d5a9e'))
DAD = dict(doodle.DAD, shirt=hx('1f8bff'), pants=hx('34477e'))
KID = dict(doodle.BOY, hood=False, shades=False, shirt=hx('22b45a'), pants=hx('e8344e'))
GIRL = dict(doodle.BOY, hood=False, shades=False, hairstyle='mom', hair=hx('8a4a2a'), shirt=hx('8a3cff'), pants=hx('ff8ab8'),
            skin=hx('f6d2b0'))
KID2 = dict(doodle.BOY, hood=False, shades=False, hair=hx('e0a030'), shirt=hx('ff8a1f'), pants=hx('3d7bff'), skin=hx('e9b08c'))
TALL = dict(doodle.NEIGHBOR, shirt=hx('7a5ad8'), tie=None)
N = 660

STG = 1300                 # stage top (kids stand here)
GND = 1590                 # hall floor
SX0, SX1 = -500, 1000      # stage front edge x-range
KIDS_X = (400, 600, 800)   # girl, OUR kid, kid2
MOMX = 1110
KM, KS = 1.08, 0.66        # mom scale, stage-kid scale

CAPS = {'p1': [[("FILMING THE ", OUT), ("SCHOOL CONCERT:", PURPLE)]],
        'p2': [[("PLOT TWIST:", RED)], [("SHE FILMED ", OUT), ("HERSELF.", PURPLE)]]}
scenes13.CAPS = CAPS
card = _card13


# ------------------------------------------------------------------ props
def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill()


def snowflake(ctx, x, y, r, a=0.0, col=WHITE):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    for k in range(6):
        ctx.save(); ctx.rotate(k * math.pi / 3)
        ctx.move_to(0, 0); ctx.line_to(0, -r); ctx.move_to(0, -r * 0.55); ctx.line_to(-r * 0.25, -r * 0.78)
        ctx.move_to(0, -r * 0.55); ctx.line_to(r * 0.25, -r * 0.78)
        ctx.restore()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, INK); ctx.set_line_width(max(6, r * 0.22)); ctx.stroke_preserve()
    setc(ctx, col); ctx.set_line_width(max(3, r * 0.12)); ctx.stroke()
    ctx.restore()


def note(ctx, x, y, s=1.0, col=PURPLE, a=0.0):
    """a little music note doodle"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 16, 12, -0.4); fl(ctx, col, 3)
    rect_r(ctx, 10, -54, 7, 56, 3); fl(ctx, col, 3)
    ctx.new_path(); ctx.move_to(14, -54); ctx.curve_to(30, -46, 34, -34, 28, -22); ink(ctx, 5); ctx.stroke()
    ctx.restore()


def elf_hat(ctx, hd, R, f_=1, slide=0.0, col=RED):
    """pointy hat with a pompom; slide 0..1 pulls it down over the eyes"""
    x, y = hd[0], hd[1] - R * (0.62 - 0.75 * slide)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.25 * f_ * (1 - slide) + 0.08 * f_ * slide)
    ctx.new_path(); ctx.move_to(-R * 0.98, 0); ctx.curve_to(-R * 0.5, -R * 0.8, R * 0.1, -R * 1.3, R * 0.55 * f_, -R * 1.25)
    ctx.curve_to(R * 0.4, -R * 0.7, R * 0.8, -R * 0.4, R * 0.98, 0); ctx.close_path(); fl(ctx, col, max(3, R * 0.05))
    rect_r(ctx, -R * 1.04, -R * 0.12, R * 2.08, R * 0.3, R * 0.14); fl(ctx, WHITE, max(3, R * 0.05))
    ellipse(ctx, R * 0.55 * f_, -R * 1.25, R * 0.2, R * 0.2); fl(ctx, WHITE, max(3, R * 0.05))
    ctx.restore()


def phone(ctx, x, y, s=1.0, a=0.0, front=False, screen=None, rec=True, lf=0):
    """back view (pink case + lens) or front view with a screen callback(ctx, w, h)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    w, h = 120, 210
    rect_r(ctx, -w / 2, -h / 2, w, h, 20); fl(ctx, hx('ff8ab8') if not front else hx('2a2540'), 5)
    if not front:
        rect_r(ctx, -w / 2 + 12, -h / 2 + 12, 44, 44, 10); fl(ctx, hx('3a3550'), 3)
        ellipse(ctx, -w / 2 + 34, -h / 2 + 34, 12, 12); setc(ctx, hx('6b8cff')); ctx.fill()
        heart(ctx, 0, 30, 18, WHITE)
        if rec and (lf // 8) % 2 == 0:
            ellipse(ctx, w / 2 - 22, -h / 2 + 22, 9, 9); setc(ctx, RED); ctx.fill()
    else:
        ctx.save(); rect_r(ctx, -w / 2 + 8, -h / 2 + 14, w - 16, h - 28, 12); ctx.clip()
        ctx.translate(-w / 2 + 8, -h / 2 + 14)
        if screen:
            screen(ctx, w - 16, h - 28)
        ctx.restore()
    ctx.restore()


def heart(ctx, x, y, r, col=PINK):
    ctx.new_path(); ctx.move_to(x, y + r * 0.7); ctx.curve_to(x - r * 1.4, y - r * 0.3, x - r * 0.5, y - r * 1.3, x, y - r * 0.4)
    ctx.curve_to(x + r * 0.5, y - r * 1.3, x + r * 1.4, y - r * 0.3, x, y + r * 0.7); fl(ctx, col, 3)


def tears(ctx, hd, R, lf, f_=1, s=1.0):
    """happy-cry: two little streams of drops arcing off both eyes"""
    for sx in (-1, 1):
        for k in range(3):
            t = ((lf * 0.06 + k / 3.0) % 1.0)
            x = hd[0] + (sx * 0.32 + 0.1 * f_) * R + sx * 150 * s * t
            y = hd[1] + 0.12 * R - 60 * s * t + 260 * s * t * t
            r = 14 * s * (1 - 0.4 * t)
            ctx.new_path(); ctx.move_to(x, y - r * 1.5); ctx.curve_to(x + r, y, x + r * 0.8, y + r, x, y + r)
            ctx.curve_to(x - r * 0.8, y + r, x - r, y, x, y - r * 1.5); fl(ctx, TEAR, max(2.5, 3 * s))
    for sx in (-1, 1):                        # wet streaks under the eyes
        ex = hd[0] + (sx * 0.32 + 0.1 * f_) * R
        ctx.move_to(ex, hd[1] + 0.22 * R); ctx.line_to(ex + sx * 0.04 * R, hd[1] + 0.5 * R)
        setc(ctx, TEAR + (0.8,)); ctx.set_line_width(max(4, R * 0.07)); ctx.stroke()


def chair(ctx, x, y=GND, s=1.0, col=hx('8ad0ff')):
    """folding chair seen from the side (seat at y-120s)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for a, b in (((-50, 0), (40, -120)), ((50, 0), (-40, -120))):
        ctx.move_to(*a); ctx.line_to(*b)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, INK); ctx.set_line_width(16); ctx.stroke_preserve()
    setc(ctx, hx('b0b8c8')); ctx.set_line_width(9); ctx.stroke()
    rect_r(ctx, -62, -134, 124, 26, 10); fl(ctx, col, 4)
    rect_r(ctx, 40, -300, 26, 180, 10); fl(ctx, col, 4)
    ctx.restore()


def cardboard_tree(ctx, x, base, h, ang=0.0, lf=0):
    ctx.save(); ctx.translate(x, base); ctx.rotate(ang)
    # wooden easel leg
    ctx.move_to(0, -h * 0.4); ctx.line_to(h * 0.22, 0); ink(ctx, 10); ctx.stroke()
    pts = [(0, -h), (-h * 0.22, -h * 0.62), (-h * 0.12, -h * 0.62), (-h * 0.32, -h * 0.26), (-h * 0.16, -h * 0.26),
           (-h * 0.4, 0), (h * 0.4, 0), (h * 0.16, -h * 0.26), (h * 0.32, -h * 0.26), (h * 0.12, -h * 0.62), (h * 0.22, -h * 0.62)]
    poly(ctx, pts); fl(ctx, GREEN, 6)
    for k, (dx, dy, c) in enumerate(((-0.12, -0.5, RED), (0.1, -0.4, GOLD), (-0.2, -0.15, BLUE), (0.18, -0.1, PINK), (0.0, -0.75, GOLD))):
        ellipse(ctx, dx * h, dy * h, h * 0.035, h * 0.035); fl(ctx, c, 3)
    star(ctx, 0, -h, h * 0.07, 0.1 * math.sin(lf * 0.1), glow=True)
    ctx.restore()


# ------------------------------------------------------------------ set: school hall, side view
def hall(ctx, lf, tree_ang=0.0, tree_on=True):
    wall = hx('cfe6ff')
    ctx.rectangle(-3000, -3000, 9000, 9000); setc(ctx, wall); ctx.fill()
    for k in range(-12, 30):                                  # big soft wall stripes
        ctx.rectangle(k * 160, -3000, 80, 9000); setc(ctx, hx('c2ddfb')); ctx.fill()
    # hall windows on the right (behind the audience)
    for wx in (1250, 1600):
        rect_r(ctx, wx, 620, 240, 360, 14); fl(ctx, hx('243a78'), 7)
        ctx.save(); rect_r(ctx, wx, 620, 240, 360, 14); ctx.clip()
        rnd = random.Random(wx)
        for k in range(14):
            ellipse(ctx, wx + rnd.uniform(0, 240), 620 + (rnd.uniform(0, 360) + lf * rnd.uniform(1.4, 2.6)) % 360, 6, 6)
            setc(ctx, WHITE); ctx.fill()
        ctx.restore()
        ctx.move_to(wx + 120, 620); ctx.line_to(wx + 120, 980); ctx.move_to(wx, 800); ctx.line_to(wx + 240, 800); ink(ctx, 6); ctx.stroke()
    # stage: proscenium + red curtains
    rect_r(ctx, SX0, 420, SX1 - SX0 + 40, 80, 10); fl(ctx, hx('a0603a'), 6)
    ctx.rectangle(SX0, 500, SX1 - SX0, STG - 500); setc(ctx, hx('3a2a5a')); ctx.fill()
    # back-of-stage starry backdrop
    rnd = random.Random(9)
    for k in range(26):
        sparkle(ctx, rnd.uniform(SX0 + 40, SX1 - 120), rnd.uniform(560, STG - 260), 10 + 4 * math.sin(lf * 0.12 + k), (GOLD, WHITE)[k % 2])
    ctx.move_to(SX0, STG); ctx.line_to(SX1, STG); ink(ctx, 5); ctx.stroke()
    # right curtain (gathered)
    cx = SX1 - 30
    ctx.new_path(); ctx.move_to(cx - 160, 490); ctx.curve_to(cx - 60, 800, cx - 200, 1000, cx - 40, STG + 10)
    ctx.line_to(cx + 70, STG + 10); ctx.line_to(cx + 70, 490); ctx.close_path(); fl(ctx, hx('e0263a'), 6)
    for k in range(3):
        ctx.move_to(cx - 110 + k * 50, 500); ctx.curve_to(cx - 40 + k * 40, 800, cx - 120 + k * 50, 1000, cx - 10 + k * 25, STG)
        setc(ctx, hx('b81c30')); ctx.set_line_width(5); ctx.stroke()
    rect_r(ctx, cx - 120, 960, 120, 34, 14); fl(ctx, GOLD, 4)
    # valance with scallops
    ctx.new_path(); ctx.move_to(SX0, 490)
    for k in range(20):
        x0 = SX0 + k * 80
        ctx.curve_to(x0 + 10, 560, x0 + 70, 560, x0 + 80, 490)
    ctx.line_to(SX1 + 40, 490); ctx.line_to(SX1 + 40, 470); ctx.line_to(SX0, 470); ctx.close_path(); fl(ctx, hx('e0263a'), 5)
    # stage front + steps
    ctx.rectangle(SX0, STG, SX1 - SX0 + 40, GND - STG); setc(ctx, hx('a8683e')); ctx.fill()
    for k in range(4):
        ctx.move_to(SX0, STG + 30 + k * 70); ctx.line_to(SX1 + 40, STG + 30 + k * 70)
    setc(ctx, hx('8f5530')); ctx.set_line_width(4); ctx.stroke()
    rect_r(ctx, SX0, STG - 6, SX1 - SX0 + 40, 30, 8); fl(ctx, hx('d99a62'), 5)
    # risers on stage
    for k, (x0, x1) in enumerate(((180, 470), (440, 680), (650, 930))):
        rect_r(ctx, x0, STG - 40, x1 - x0, 46, 6); fl(ctx, hx('6b8cff'), 4)
    # hall floor (shiny gym floor)
    ctx.rectangle(SX1 + 40, GND - 40, 6000, 3000); setc(ctx, hx('e8b36a')); ctx.fill()
    ctx.rectangle(-3000, GND, 9000, 3000); setc(ctx, hx('e8b36a')); ctx.fill()
    for k in range(-4, 30):
        ctx.move_to(k * 120, GND); ctx.line_to(k * 120 - 100, GND + 600)
    setc(ctx, hx('d49c55')); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-3000, GND); ctx.line_to(6000, GND); ink(ctx, 6); ctx.stroke()
    # banner
    ctx.save(); ctx.translate(640, 640); ctx.rotate(-0.015)
    ctx.move_to(-330, -10); ctx.curve_to(-120, 40, 120, 40, 330, -10); ink(ctx, 4); ctx.stroke()
    rect_r(ctx, -300, -2, 600, 92, 10); fl(ctx, WHITE, 5)
    text(ctx, "WINTER CONCERT", 0, 64, 58, PURPLE, ow=6, shadow=False)
    ctx.restore()
    # paper snowflakes hanging on strings
    for k, (x, y) in enumerate(((60, 760), (980, 700), (1180, 560), (1500, 520), (1860, 600), (240, 880))):
        sw = 0.15 * math.sin(lf * 0.06 + k)
        ctx.move_to(x, 420 if x < SX1 else 300); ctx.line_to(x, y - 30); setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(3); ctx.stroke()
        snowflake(ctx, x, y, 34 + 6 * (k % 2), sw)
    if tree_on:
        cardboard_tree(ctx, 960, STG + 4, 330, tree_ang, lf)


def audience(ctx, lf, n=1):
    """folding chairs + a couple of seated parents behind Mom (heads only peek over the chair backs)"""
    for k, (x, ch, c) in enumerate(((1560, doodle.NMOM, hx('ffd23f')), (1830, doodle.UNCLE, hx('7fe3ff')))):
        face(ctx, ch, P(eye='happy', mouth='smile', head=2 * math.sin(lf * 0.1 + k)), x, GND - 330, 58, 0, -1)
        chair(ctx, x + 10, GND, 1.0, c)
    chair(ctx, MOMX + 40, GND, 1.0, hx('ff8ab8'))


def stand(ctx, ch, x, k, p, f_=1, g=GND):
    p = dict(p); p['head'] = p.get('head', 0) + 1.5 * math.sin(_F[0] * 0.11 + x * 0.013)
    return draw(ctx, x, g - 186 * k, k, f_, ch, p)


def stage_kids(ctx, lf, mode='sing', hat=0.0, our_x=None, our_p=None):
    """mode 'sing': the two others sing, ours waves; our_p overrides our kid's pose"""
    out = {}
    for i, (x, ch) in enumerate(zip(KIDS_X, (GIRL, KID, KID2))):
        if i == 1:
            continue
        sing = (lf // 7 + i) % 2
        k = stand(ctx, ch, x, KS, P(eye='closed' if sing else 'happy', mouth='open' if sing else 'grin',
                                    lsh=30, lel=-110, rsh=30, rel=-110, head=4 * math.sin(lf * 0.2 + i)), 1, STG - 34)
        elf_hat(ctx, k['head'], k['R'], 1, 0, (GREEN, RED)[i // 2])
        out[i] = k
        if mode == 'sing':
            t = ((lf * 0.03 + i * 0.4) % 1.0)
            note(ctx, x + 40 + 60 * t, k['head'][1] - k['R'] * 1.6 - 120 * t, 0.9, (PURPLE, PINK, BLUE)[i], 0.2 * math.sin(lf * 0.2))
    x = KIDS_X[1] if our_x is None else our_x
    wave = math.sin(lf * 0.55)
    p = our_p or P(eye='happy', mouth='grin', rsh=150 + 20 * wave, rel=20 * wave, lsh=150 - 20 * wave, lel=-20 * wave, head=-6 + 4 * wave)
    k = stand(ctx, KID, x, KS, p, 1, STG - 34)
    elf_hat(ctx, k['head'], k['R'], 1, hat, RED)
    out[1] = k
    return out


def mom_film(ctx, lf, x=MOMX, k=KM, eye='happy', mouth='open', cry=True, wave=0.0, g=GND, extra=0.0):
    """Mom facing the stage (left), phone held high in both hands, happy-sobbing"""
    bob = 3 * math.sin(lf * 0.5)
    w = math.sin(lf * 0.6) * wave
    m = stand(ctx, MOM, x, k, P(eye=eye, mouth=mouth, lsh=150 + 15 * extra, lel=-30 + 20 * extra, rsh=160 + 30 * w + 10 * extra, rel=-25 - 30 * w,
                                torso=-4, head=-6 + bob), -1, g)
    hd, R = m['head'], m['R']
    if cry:
        tears(ctx, hd, R, lf, -1, k * 0.9)
    fx, fy = m['back']
    phone(ctx, fx - 14, fy - 64, 0.62 * k, -0.08, lf=lf)
    return m


# ------------------------------------------------------------------ shot 1: hook
def hook_scene(ctx, lf):
    hall(ctx, lf)
    stage_kids(ctx, lf)
    audience(ctx, lf)
    m = mom_film(ctx, lf)
    return m


def s1(ctx, f, lf=None):
    lf = f if lf is None else lf
    z = 1.02 + 0.05 * eio(pop(lf, 0, 54))
    import os
    ty = 300 if os.environ.get('THUMB') else 0     # thumbnail render: push the action lower under the title
    ctx.save(); cam(ctx, 800, 1200 - ty, z, 0, shake_at(lf, [0], 6, 8), f)
    hook_scene(ctx, lf)
    ctx.restore()
    card(ctx, 'p1', f, -6 if lf == f else f - lf - 6)
    t = 1 if lf == f else pop(lf, 0, 3)
    label(ctx, "\"MY BABY!!\"", 540, 1450, 140, PINK, -0.03, t)


# ------------------------------------------------------------------ shot 2: song 1 - he just waves
def s2(ctx, f):
    il = f - 60   # 0..110
    if il < 62:   # push-in on the stage: everybody sings, ours waves
        z = 1.55 + 0.1 * eio(il / 62)
        ctx.save(); cam(ctx, 600, 1080, z, -2, 0, f)
        hall(ctx, il + 60)
        stage_kids(ctx, il)
        ctx.restore()
        label(ctx, "SONG 1:", 540, 560, 96, GOLD, -0.03, pop(il, 0, 4))
        if il < 30:
            label(ctx, "♪ Jingle... ♪", 540, 1450, 104, WHITE, -0.03, pop(il, 2, 6))
        else:
            label(ctx, "\"HI MOM!! HI!!\"", 540, 1450, 124, GREEN, 0.03, pop(il, 30, 34))
        return
    c = il - 62   # 0..48 : Mom waves back, sobbing
    z = 1.3
    ctx.save(); cam(ctx, 900, 1200, z, 2, 0, f)
    hall(ctx, il + 60)
    stage_kids(ctx, il)
    audience(ctx, il)
    mom_film(ctx, il, wave=1.0)
    ctx.restore()
    label(ctx, "SONG 1:", 540, 560, 96, GOLD, -0.03, 1)
    label2(ctx, "\"SO...", "TALENTED.\"", PINK, pop(c, 2, 6), 120, col2=WHITE, y=1450)


# ------------------------------------------------------------------ shot 3: song 2 chaos + the tall dad
def s3(ctx, f):
    il = f - 170   # 0..130
    if il < 66:
        c = il
        hit = 40
        z = 1.42
        ctx.save(); cam(ctx, 720, 1100, z, 5, shake_at(c, [hit], 10, 18), f)
        ang = -1.35 * eio(pop(c, hit, hit + 10))
        hall(ctx, c + 170, tree_ang=ang)
        walk = eio(pop(c, 8, hit))
        hat = eio(pop(c, 2, 10))
        ox = lerp(KIDS_X[1], 880, walk)
        step = math.sin(c * 0.6) * (1 if c < hit else 0)
        p = P(eye='closed', mouth='open' if c < hit else 'wavy', lsh=60 + 30 * step, lel=-40, rsh=-60 - 30 * step, rel=-40,
              lhip=20 * step, rhip=-20 * step, head=-4, rot=-8 * pop(c, hit, hit + 6))
        ks = stage_kids(ctx, c + 170, 'sing', hat, ox, p)
        if c >= hit:
            k = ks[1]
            for j in range(3):
                sparkle(ctx, k['head'][0] + 60 * math.cos(c * 0.3 + j * 2.1), k['head'][1] - k['R'] * 1.1 + 18 * math.sin(c * 0.3 + j * 2.1),
                        14, YEL)
        ctx.restore()
        label(ctx, "SONG 2:", 540, 560, 96, GOLD, -0.03, pop(c, 0, 4))
        if c < hit:
            label(ctx, "\"WHO turned off the LIGHTS?\"", 540, 1450, 92, WHITE, -0.03, pop(c, 10, 14))
        elif c < hit + 8:
            label(ctx, "*BONK!*", 540, 1450, 150, ORANGE, 0.04, pop(c, hit, hit + 3))
        else:
            label(ctx, "*CRASH!!*", 540, 1450, 150, RED, -0.04, pop(c, hit + 8, hit + 11))
        return
    c = il - 66   # 0..64: tall dad stands up in front -> Mom on the chair (low angle)
    up = eio(pop(c, 2, 14))
    climb = eio(pop(c, 26, 36))
    z = 1.06
    ctx.save(); cam(ctx, 1060, 1240 - 60 * climb, z, -4 * climb, shake_at(c, [26], 6, 10), f)
    hall(ctx, c + 236, tree_ang=-1.35)
    stage_kids(ctx, c, 'sing', 1.0, 880, P(eye='closed', mouth='wavy', lsh=60, lel=-40, rsh=-60, rel=-40, rot=-8))
    audience(ctx, c)
    if climb > 0:
        chair(ctx, MOMX + 40, GND, 1.0, hx('ff8ab8'))
    m = mom_film(ctx, c, MOMX + 40 * climb, KM, 'glare' if c < 26 else 'happy', 'frown' if c < 26 else 'grin', c >= 26,
                 0, GND - 150 * climb, extra=climb)
    # tall dad in front (closer to camera, a bit bigger) rising up
    stand(ctx, TALL, 960, 1.28, P(eye='normal', mouth='smile', lsh=10, lel=-80, rsh=10, rel=-80, head=-3), -1, GND + 40 + 160 * (1 - up))
    ctx.restore()
    label(ctx, "SONG 2:", 540, 560, 96, GOLD, -0.03, 1)
    if c < 26:
        label(ctx, "\"...EXCUSE me?!\"", 540, 1450, 120, WHITE, -0.03, pop(c, 6, 10))
    else:
        label(ctx, "\"I GOT IT!!\"", 540, 1450, 140, PINK, 0.03, pop(c, 28, 32))


# ------------------------------------------------------------------ shot 4: the one close-up
def s4(ctx, f):
    il = f - 300   # 0..70
    z = 1.0 + 0.06 * eio(il / 70)
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffb3d6')), (1, hx('a98bff'))])); ctx.paint()
    ctx.save(); cam(ctx, 540, 960, z, 0, 0, f)
    rays(ctx, 540, 1000, 200, 1100, il * 0.015, (1, 0.97, 0.8), 0.35, 16)
    rnd = random.Random(4)
    for k in range(16):
        x, y = rnd.uniform(60, 1020), rnd.uniform(520, 1550)
        if k % 3:
            sparkle(ctx, x, y, 10 + 5 * math.sin(il * 0.2 + k), (GOLD, WHITE)[k % 2])
        else:
            heart(ctx, x, y - (il * 2 % 60), 16, WHITE)
    Rt = 200
    sob = 4 * math.sin(il * 0.8)
    p = P(eye='happy', mouth='wavy' if il < 40 else 'grin', head=0)
    face(ctx, MOM, p, 540, 1000 + sob, Rt, math.radians(sob * 0.5), -1)
    tears(ctx, (540, 1000 + sob), Rt, il, -1, 1.8)
    # phone pressed to her heart
    phone(ctx, 690, 1300, 1.3, 0.25, lf=il)
    ctx.restore()
    if il < 36:
        label(ctx, "\"20 minutes of...\"", 540, 1450, 112, WHITE, -0.03, pop(il, 3, 7))
    else:
        label(ctx, "\"...PURE GOLD.\"", 540, 1450, 140, GOLD, 0.03, pop(il, 36, 40))


# ------------------------------------------------------------------ shot 5: watching it at home
def screen_self(lf, sob=True):
    def scr(ctx, w, h):
        ctx.set_source(vgrad(ctx, 0, 0, 0, h, [(0, hx('cfe6ff')), (1, hx('a9c8f0'))])); ctx.paint()
        b = 3 * math.sin(lf * 0.8)
        face(ctx, MOM, P(eye='happy', mouth='open', head=0), w / 2, h * 0.6 + b, w * 0.42, 0, 1)
        tears(ctx, (w / 2, h * 0.6 + b), w * 0.42, lf, 1, w / 260)
        if (lf // 10) % 2 == 0:
            ellipse(ctx, 16, 16, 6, 6); setc(ctx, RED); ctx.fill()
        # playback bar
        ctx.rectangle(w * 0.08, h - 22, w * 0.84, 6); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
        ctx.rectangle(w * 0.08, h - 22, w * 0.84 * (0.1 + 0.002 * lf), 6); setc(ctx, RED); ctx.fill()
    return scr


def family(ctx, lf, eyes=('happy', 'happy', 'happy'), mouths=('grin', 'grin', 'grin'), tw=False, phone_front=False):
    R86.room(ctx, lf)
    d = stand(ctx, DAD, 1240, 1.05, P(eye=eyes[2], mouth=mouths[2], torso=-8, head=-10, lsh=20, lel=-30, rsh=30, rel=-40), -1)
    m = stand(ctx, MOM, 980, KM, P(eye=eyes[0], mouth=mouths[0], lsh=70, lel=-70, rsh=60, rel=-80, head=6), 1)
    k = stand(ctx, KID, 760, 0.82, P(eye=eyes[1], mouth=mouths[1], lsh=10, lel=-20, rsh=20, rel=-30, torso=6, head=8), 1)
    fx, fy = m['front']
    phone(ctx, fx + 10, fy - 30, 0.9, 1.45, front=phone_front, screen=screen_self(lf) if phone_front else None, rec=False, lf=lf)
    return m, k, d


def s5(ctx, f):
    lf = f - 370
    if lf >= 260:
        return s1(ctx, f, f - 630)
    if lf < 60:   # living room: "Let's WATCH it!" *tap*
        z = 1.25
        ctx.save(); cam(ctx, 1000, 1250, z, 0, 0, f)
        family(ctx, lf)
        ctx.restore()
        if lf < 34:
            label(ctx, "\"Let's WATCH it!\"", 540, 1450, 124, WHITE, -0.03, pop(lf, 2, 6))
        else:
            label(ctx, "*tap*", 540, 1450, 130, CYAN, 0.03, pop(lf, 34, 37))
        return
    if lf < 150:  # the phone fills the screen: it's HER face
        il = lf - 60
        z = 1.0 + 0.04 * eio(il / 90)
        ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffe0d0')), (1, hx('ffc9b0'))])); ctx.paint()
        ctx.save(); cam(ctx, 540, 1000, z, -2, shake_at(il, [14], 8, 12), f)
        phone(ctx, 540, 1000, 4.6, 0, True, screen_self(il), lf=il)
        ctx.restore()
        if il >= 14:
            card(ctx, 'p2', il, 14)
        label(ctx, "\"MY BABY!!\"", 540, 1450, 140, PINK, -0.03, pop(il, 2, 5))
        return
    if lf < 210:  # family deadpan: kid "...where am I?"; Dad snorts
        il = lf - 150
        z = 1.35
        ctx.save(); cam(ctx, 980, 1240, z, 0, 0, f)
        family(ctx, il, ('shock', 'flat', 'closed' if il >= 32 else 'normal'), ('flat', 'flat', 'grin' if il >= 32 else 'flat'), False, True)
        ctx.restore()
        card(ctx, 'p2', il + 40, 0)
        if il < 32:
            label(ctx, "\"...where am I?\"", 540, 1450, 120, WHITE, -0.03, pop(il, 2, 6))
        else:
            label(ctx, "*snort*", 540, 1450, 130, CYAN, 0.03, pop(il, 32, 35))
        return
    il = lf - 210   # 0..50: Mom twitch, determined "...NEXT YEAR."
    z = 1.7
    ctx.save(); cam(ctx, 960, 1130, z, 3, shake_at(il, [24], 5, 8), f)
    m, k, d = family(ctx, il + 60, ('glare', 'flat', 'normal'), ('frown', 'flat', 'flat'), False, True)
    twitch(ctx, m['head'][0] + m['R'] * 0.8, m['head'][1] - m['R'] * 0.9, il, 1.0)
    ctx.restore()
    card(ctx, 'p2', il + 100, 0)
    label(ctx, "\"...NEXT YEAR.\"", 540, 1450, 140, PURPLE, -0.03, pop(il, 24, 28))


SHOTS = [(0, s1), (60, s2), (170, s3), (300, s4), (370, s5)]
CUTS = (60, 122, 170, 236, 300, 370, 430, 520, 580, 630)


def render1(f):
    import sketch
    _F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    fn(ctx, f)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.14)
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
                              "-i", "out/school_concert_audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
                              "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
