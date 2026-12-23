"""INK 3: "Pretend we're NOT home." (carol_dad). Dec 23, early evening: carolers ring the bell. Dad clicks the lamp off and makes
the family hide behind the sofa. The carolers sing anyway... their faces pop up in the window... the kid's light-up shoes blink under
the sofa (Dad drops a pillow on them)... then the carolers try the big high note and CRACK it. Dad can't take it: he jumps up and
belts "GLOOO-RIAAA!!" - the lamp comes back on, the tree star spins, an ornament falls, the cat bolts. The door bursts open:
"ENCORE!!" Mom pulls the kid down: "We're NOT home." Dad, alone with three carolers: "...fa la la?"
One take. Porch outside (x -820..-60) | front wall + door (-60..-10) | lamp (250) | sofa (520..1180) under the window (560..1140) |
tree (1500) | bookshelf (1850). Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: bubble / sfx_word / tag (ink_stayup)."""
import sys, subprocess, os
from ink3 import *
from ink_hide3 import present, frame_
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.6; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1820; X0, X1 = -820, 2100; SC = 1.25
WALL0, WALL1 = -60, -10; DOORH = -540; LAMP = 250; SOFA = (520, 1180); SOFTOP = -235; SOFBASE = -58; WIN = (560, -1150, 580, 590); TREE = 1500; SHELF = 1850
DX0, DX1, KX, MX = 300, 660, 850, 1030
CLICK, RUN0, RUN1, KNOCK, FACES, SHOES0, PILLOW, PDROP, GLO, CRACK, JUMP, LAMPON, CHEER, BANG, ENC = .3, 1.2, 2.3, 3.8, 6.2, 10.2, 11.9, 12.3, 13.0, 14.7, 16.45, 16.85, 18.6, 19.9, 20.75
BUBBLES = [('DAD', -.3, 1.9, "We're NOT home!!", 1), ('CAR', 2.0, 3.7, 'Fa la la la LA!', 0), ('KID', 6.9, 8.4, 'They SEE us!', 0), ('DAD', 8.6, 10.1, 'Nobody. MOVE.', 0),
           ('MOM', 10.55, 12.05, 'His SHOES!', 0), ('CAR', GLO, 14.55, 'Glo-o-o-o...', 0), ('CAR', CRACK, 16.2, '...ria?', 0), ('DAD', JUMP + .05, 18.4, 'GLOOO-RIAAA!!', 1),
           ('CAR', ENC, 22.0, 'ENCORE!!', 1), ('MOM', 22.2, 23.8, "We're NOT home.", 0), ('DAD', 24.0, T, '...fa la la?', 0)]
SFXW = [(.0, 1.4, 'DING-DONG!', 'door', -.1, 84), (KNOCK, KNOCK + 1.2, 'KNOCK KNOCK!', 'door', .08, 80), (CRACK + .05, CRACK + 1.0, 'SQUEAK!', 'car', -.12, 84), (BANG, BANG + 1.0, 'BANG!', 'door', .1, 104)]
TAGS = [(-.3, 2.4, 'DEC 23')]
SLOW = .5
BUBBLES2 = BUBBLES
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('-', ' ').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    if w_ == 'CAR': continue
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, a + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
LINES = [l for l in LINES if not (l[0] == 'DAD' and l[1] > JUMP and l[1] < 18.5)]   # the big note is one held vowel (handled below)
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m

# ============================================================ the carolers (new, front view only: bundled-up singers)
CAR = [dict(h=470, coat='navy', trim='yellow', hat='orange', mit='yellow', kind='bobble'), dict(h=405, coat='brick', trim='paper', hat='teal', mit='teal', kind='muffs'),
       dict(h=350, coat='teal', trim='orange', hat='brick', mit='orange', kind='pom')]
def car_mouth(i, t):
    """how open each caroler's mouth is (singing, cracking, cheering)"""
    ph = i * .37
    if t < 5.0: return .45 + .4 * abs(math.sin((t + ph) * 4.2))
    if FACES < t < GLO: return .4 + .35 * abs(math.sin((t + ph) * 3.6))
    if GLO <= t < CRACK: return .7 + .25 * seg(t, GLO, CRACK)
    if CRACK <= t < CRACK + .9: return .35 + .25 * abs(math.sin(t * 22))
    if CRACK + .9 <= t < JUMP: return .1
    if JUMP <= t < CHEER: return .05 + .5 * seg(t, 17.6, 18.1)
    if CHEER <= t < 19.4: return .9
    if ENC <= t < 22.0: return .85
    if t > 24.0: return .4 + .3 * abs(math.sin((t + ph) * 4))
    return .15
def caroler(c, i, x, yf, t, s=1.0, look=(0, 0), arms='book', squish=0):
    d = CAR[i]; h = d['h'] * s; r = .2 * h; hy = yf - h + r; bob = 4 * s * math.sin(t * 3 + i); hy += bob; m = car_mouth(i, t)
    c.save()
    for e in (-1, 1): box(c, x + e * .12 * h - .05 * h, yf - .16 * h, .1 * h, .16 * h, 'navy', 5 * s); inked(c, [(x + e * .12 * h - .08 * h, yf), (x + e * .12 * h - .07 * h, yf - .07 * h), (x + e * .12 * h + .08 * h, yf - .07 * h), (x + e * .12 * h + .1 * h, yf)], 'ink', 4 * s, hard=True)
    P = [(x - .17 * h, hy + .9 * r), (x + .17 * h, hy + .9 * r), (x + .27 * h, yf - .13 * h), (x - .27 * h, yf - .13 * h)]; inked(c, P, d['coat'], 7 * s, k=.25)
    ln(c, [(x, hy + 1.2 * r), (x, yf - .15 * h)], 4 * s, 'ink', .5); [(ell(c, x + .05 * h, hy + r * (1.5 + .5 * k), 5 * s, 5 * s), fill(c, d['trim'])) for k in range(3)]
    inked(c, [(x - .19 * h, hy + .72 * r), (x + .19 * h, hy + .72 * r), (x + .2 * h, hy + 1.12 * r), (x - .2 * h, hy + 1.12 * r)], d['trim'], 6 * s, k=.4)    # scarf
    inked(c, [(x + .08 * h, hy + r), (x + .16 * h, hy + r), (x + .15 * h, hy + 2.3 * r + 6 * math.sin(t * 2 + i)), (x + .06 * h, hy + 2.2 * r)], d['trim'], 5 * s, k=.3)
    # head
    inked(c, [(x + r * math.cos(a), hy + r * 1.04 * math.sin(a)) for a in np.linspace(0, 6.28, 14)[:-1]], 'skin', 6 * s, k=.5)
    for e in (-1, 1): ell(c, x + e * .52 * r, hy + .28 * r, .18 * r, .12 * r); fill(c, 'orange', .45)
    for e in (-1, 1):
        ex = x + e * .36 * r; ey = hy - .05 * r; er = .17 * r
        if (JUMP < t < 17.5) or (CHEER < t < 19.4 and i != 1): ell(c, ex, ey, er * 1.25, er * 1.4); fill(c, 'ink'); ell(c, ex, ey, er * 1.05, er * 1.2); fill(c, (1, .985, .95)); ell(c, ex + look[0] * er * .3, ey + look[1] * er * .3, er * .5, er * .55); fill(c, 'ink')
        elif GLO < t < CRACK: c.new_path(); c.move_to(ex - er, ey); c.curve_to(ex - er * .4, ey - er * .9, ex + er * .4, ey - er * .9, ex + er, ey); stroke(c, 4 * s)
        else: ell(c, ex, ey, er * .95 + 3, er * 1.1 + 3); fill(c, 'ink'); ell(c, ex, ey, er * .95, er * 1.1); fill(c, (1, .985, .95)); ell(c, ex + look[0] * er * .35, ey + look[1] * er * .35, er * .5, er * .55); fill(c, 'ink'); ell(c, ex + look[0] * er * .35 - er * .15, ey + look[1] * er * .35 - er * .2, er * .17, er * .17); fill(c, (1, 1, 1))
        b0 = ey - er * (1.7 + .4 * (CRACK < t < JUMP + 1.2)); c.new_path(); c.move_to(ex - er, b0 + e * er * .2 * (CRACK < t < CRACK + .9)); c.line_to(ex + er, b0 - e * er * .2 * (CRACK < t < CRACK + .9)); stroke(c, 4.5 * s)
    ln(c, [(x - .05 * r, hy + .2 * r), (x + .12 * r, hy + .3 * r), (x - .02 * r, hy + .36 * r)], 3.5 * s)
    my = hy + .58 * r; mr = .22 * r; ell(c, x, my, mr * (1 - .25 * m) + 3, mr * (.25 + m) + 3); fill(c, 'ink'); ell(c, x, my, mr * (1 - .25 * m), mr * (.25 + m)); fill(c, mix('ink', 'brick', .35)); ell(c, x, my + mr * (.1 + .5 * m), mr * .5, mr * .3 * m); fill(c, 'orange')
    if squish > 0: ell(c, x, my + .1 * r, .55 * r, .3 * r); fill(c, (1, 1, 1), .35 * squish)                                   # breath fog on the glass
    # hats
    hc = d['hat']
    if d['kind'] == 'bobble': inked(c, [(x - 1.02 * r, hy - .35 * r), (x - .8 * r, hy - 1.05 * r), (x + .1 * r, hy - 1.5 * r), (x + .85 * r, hy - 1.0 * r), (x + 1.02 * r, hy - .35 * r)], hc, 6 * s, k=.4); box(c, x - 1.08 * r, hy - .52 * r, 2.16 * r, .28 * r, 'paper', 5 * s); ell(c, x + .2 * r, hy - 1.55 * r, .3 * r + 4, .3 * r + 4); fill(c, 'ink'); ell(c, x + .2 * r, hy - 1.55 * r, .3 * r, .3 * r); fill(c, 'paper')
    elif d['kind'] == 'muffs': c.new_path(); c.arc(x, hy - .1 * r, 1.08 * r, math.pi * 1.05, math.pi * 1.95); stroke(c, 10 * s); [(ell(c, x + e * r, hy, .3 * r + 4, .36 * r + 4), fill(c, 'ink'), ell(c, x + e * r, hy, .3 * r, .36 * r), fill(c, hc)) for e in (-1, 1)]; inked(c, [(x - .7 * r, hy - .7 * r), (x - .2 * r, hy - 1.1 * r), (x + .5 * r, hy - 1.0 * r), (x + .8 * r, hy - .6 * r), (x + .3 * r, hy - .8 * r)], mix('ink', 'navy', .3), 5 * s, k=.4)
    else: inked(c, [(x - 1.0 * r, hy - .3 * r), (x - .95 * r, hy - .9 * r), (x, hy - 1.25 * r), (x + .95 * r, hy - .9 * r), (x + 1.0 * r, hy - .3 * r)], hc, 6 * s, k=.45); [ln(c, [(x + k * .3 * r, hy - .4 * r), (x + k * .3 * r, hy - 1.0 * r)], 3 * s, 'ink', .4) for k in (-2, -1, 0, 1, 2)]; ell(c, x, hy - 1.3 * r, .32 * r + 4, .32 * r + 4); fill(c, 'ink'); ell(c, x, hy - 1.3 * r, .32 * r, .32 * r); fill(c, 'yellow')
    # arms: song book held at the chest, or both mittens up
    sx = .2 * h; sy = hy + 1.25 * r
    if arms == 'book':
        for e in (-1, 1): tube(c, [(x + e * sx, sy), (x + e * .2 * h, sy + .25 * h), (x + e * .07 * h, sy + .2 * h)], .09 * h, d['coat'], 5 * s, .07 * h)
        c.save(); c.translate(x, sy + .17 * h); c.rotate(.05 * math.sin(t * 2 + i)); inked(c, [(-.16 * h, -.08 * h), (0, -.05 * h), (.16 * h, -.08 * h), (.16 * h, .06 * h), (0, .08 * h), (-.16 * h, .06 * h)], 'paper', 5 * s, hard=True); ln(c, [(0, -.05 * h), (0, .08 * h)], 3 * s); [ln(c, [(e * .04 * h, -.04 * h + k * .025 * h), (e * .13 * h, -.05 * h + k * .025 * h)], 2.5 * s, 'ink', .4) for e in (-1, 1) for k in range(4)]; c.restore()
        for e in (-1, 1): ell(c, x + e * .12 * h, sy + .19 * h, .05 * h + 3, .05 * h + 3); fill(c, 'ink'); ell(c, x + e * .12 * h, sy + .19 * h, .05 * h, .05 * h); fill(c, d['mit'])
    else:
        for e in (-1, 1):
            w = math.sin(t * 9 + i + e) * .03 * h; tube(c, [(x + e * sx, sy), (x + e * .34 * h, sy - .12 * h), (x + e * .3 * h + w, sy - .38 * h)], .09 * h, d['coat'], 5 * s, .07 * h); ell(c, x + e * .3 * h + w, sy - .42 * h, .055 * h + 3, .055 * h + 3); fill(c, 'ink'); ell(c, x + e * .3 * h + w, sy - .42 * h, .055 * h, .055 * h); fill(c, d['mit'])
    c.restore(); return (x, hy)

# where the carolers are: porch -> (around the house) -> the window -> (around) -> in through the door
PORCH = [-440, -320, -200]; WINX = [705, 860, 1015]; INX = [90, 215, 335]
def car_phase(t):
    if t < 5.6: return 'porch'
    if FACES - .3 < t < 19.45: return 'window'
    if t > BANG + .05: return 'in'
    return None
def car_rise(i, t):
    """0 = hidden under the sill, 1 = face at the glass"""
    a = FACES + .22 * i; b = 19.2 + .06 * i
    return spring(t - a, .3, .45) * (1 - seg(t, b, b + .22))
def car_in_x(i, t): return glide(t, [(BANG, -300 - 110 * i), (BANG + .1, -300 - 110 * i), (BANG + .95 + .12 * i, INX[i]), (T, INX[i])])
def car_porch_x(i, t): return PORCH[i] + (glide(t, [(4.6, 0), (5.6, -420)]) if t > 4.6 else 0)
WS = .8                                                                       # the window faces are a bit further away
def car_head(i, t):
    ph = car_phase(t); d = CAR[i]
    if ph == 'porch': h = d['h']; return car_porch_x(i, t), -h + .2 * h
    if ph == 'window': h = d['h'] * WS; yf = WIN[1] + WIN[3] + h * .62 + (1 - car_rise(i, t)) * h * .9; return WINX[i], yf - h + .2 * h
    h = d['h']; return car_in_x(i, t), -h + .2 * h
def chead(t):
    x, y = car_head(1, t); return x, y
CAR_R = dict(R=62)

# ============================================================ props
def star_(c, x, y, r, a=0):
    c.save(); c.translate(x, y); c.rotate(a); star5_(c, 0, 0, r + 10, 'ink'); star5_(c, 0, 0, r, 'yellow'); c.restore()
def note(c, x, y, s=1, a=0, cl='yellow'):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    for w, q in ((1, 'ink'), (0, cl)):
        ell(c, 0, 0, 17 - 5 * w * 0 + 4 * w, 13 + 4 * w, -.4); fill(c, q); c.new_path(); c.move_to(13, -4); c.line_to(13, -66); stroke(c, 9 if w else 4, q); c.new_path(); c.move_to(13, -66); c.curve_to(30, -60, 36, -44, 30, -30); stroke(c, 9 if w else 4, q)
    c.restore()
def pillow(c, x, y, a=0):
    c.save(); c.translate(x, y); c.rotate(a); inked(c, [(-58, 0), (-64, -30), (-54, -62), (0, -58), (56, -64), (64, -30), (58, 0), (0, 4)], 'yellow', 6, k=.5); [(ell(c, u, -30, 7, 7), fill(c, 'orange')) for u in (-30, 0, 30)]; c.restore()
def ornament(c, x, y, a=0):
    ell(c, x, y, 25, 25); fill(c, 'ink'); ell(c, x, y, 20, 20); fill(c, 'orange'); ln(c, [(x - 20 * math.cos(a), y - 20 * math.sin(a)), (x + 20 * math.cos(a), y + 20 * math.sin(a))], 5, 'yellow'); ell(c, x - 7, y - 8, 6, 5); fill(c, (1, 1, 1), .6)
def sofa(c):
    """the sofa, seen from behind (it faces the window); the family hides behind it"""
    a, b = SOFA; col_ = mix('teal', 'navy', .25)
    for x in (a + 50, b - 50): box(c, x - 14, SOFBASE - 4, 28, -SOFBASE + 4, mix('orange', 'brick', .5), 5)
    inked(c, [(a + 30, SOFBASE), (b - 30, SOFBASE), (b - 20, SOFTOP + 30), (b - 60, SOFTOP), (a + 60, SOFTOP), (a + 20, SOFTOP + 30)], col_, 9, k=.3)
    for k in range(1, 3): x = lerp(a + 30, b - 30, k / 3); ln(c, [(x, SOFTOP + 20), (x, SOFBASE - 14)], 5, 'ink', .45)
    for k in range(10): ln(c, [(a + 60 + k * 60, SOFTOP + 60), (a + 80 + k * 60, SOFTOP + 100)], 3, mix(col_, 'paper', .3), .6)
    for e, x in ((-1, a), (1, b)): inked(c, [(x - 40, SOFBASE), (x + 40, SOFBASE), (x + 44, SOFTOP + 50), (x, SOFTOP + 26), (x - 44, SOFTOP + 50)], mix(col_, 'ink', .2), 8, k=.4)
    ln(c, [(a + 30, SOFBASE + 4), (b - 30, SOFBASE + 4)], 10)
def lamp_glow_on(t): return 1 - seg(t, CLICK, CLICK + .12) + seg(t, LAMPON, LAMPON + .15)

# ============================================================ the painted world (static)
def tree_body(c, x):
    for m in range(5):
        b = -50 - 175 * m; q = 330 - 58 * m; P = [(x - q, b), (x - q * .55, b - 90), (x - q * .2, b - 250), (x, b - 300), (x + q * .2, b - 250), (x + q * .55, b - 90), (x + q, b)]; inked(c, P, mix('teal', 'ink', .3 + .06 * m), 8, k=.45)
        for k in range(-4, 5): ln(c, [(x + k * q * .2, b - 10), (x + k * q * .14, b - 70)], 4, mix('teal', 'paper', .25), .5)
        c.new_path(); c.move_to(x - q * .9, b - 40); c.curve_to(x - q * .3, b + 10, x + q * .3, b - 30, x + q * .9, b - 110); stroke(c, 10); c.new_path(); c.move_to(x - q * .9, b - 40); c.curve_to(x - q * .3, b + 10, x + q * .3, b - 30, x + q * .9, b - 110); stroke(c, 5, 'paper')
    box(c, x - 60, -70, 120, 70, mix('brick', 'ink', .2), 6); ln(c, [(x - 60, -40), (x + 60, -40)], 5, 'yellow')
ORN = [(TREE + u, y, k) for k, (u, y) in enumerate(((-200, -120), (150, -170), (-90, -330), (110, -400), (-150, -520), (40, -560), (-60, -720), (90, -760), (-20, -900), (210, -260), (-240, -300)))]
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60)); r = random.Random(11)
    sky0, sky1 = mix(mix('teal', 'paper', .35), 'yellow', .12), mix(mix('teal', 'paper', .62), 'yellow', .22)
    # ---- outside: early-evening sky, moon, far hills, pines, snowy yard, porch
    vgrad(c, X0, TOP - 60, WALL0 - X0 + 10, -TOP + 120, sky0, sky1)
    ell(c, -600, -1450, 70, 70); fill(c, mix('paper', 'yellow', .3)); ell(c, -580, -1460, 60, 60); fill(c, sky0, .0)
    for k, (hx_, hy_) in enumerate(((-820, -260), (-560, -330), (-300, -240))): smooth(c, [(hx_ - 300, 0), (hx_ - 120, hy_), (hx_ + 160, hy_ + 30), (hx_ + 320, 0)], k=.6); fill(c, mix(sky1, 'paper', .45))
    for px, q in ((-760, 260), (-640, 190)): [(poly(c, [(px - q * (.42 - .1 * m), -40 - q * .55 * m), (px, -40 - q * (.55 * m + .85)), (px + q * (.42 - .1 * m), -40 - q * .55 * m)]), fill(c, mix('teal', 'ink', .32)), ln(c, [(px - q * (.42 - .1 * m), -40 - q * .55 * m), (px + q * (.42 - .1 * m), -40 - q * .55 * m)], 9, (.97, .98, 1))) for m in range(3)]
    smooth(c, [(X0 - 20, 700), (X0 - 20, -30), (-500, -50), (-200, -30), (WALL0, -20), (WALL0, 700)], k=.2); fill(c, (.97, .98, 1)); ln(c, [(X0, -30), (-500, -48), (-200, -30), (WALL0, -20)], 6, 'ink', .35); [ln(c, [(-760 + 130 * k, 120 + 90 * (k % 3)), (-700 + 130 * k, 110 + 90 * (k % 3))], 4, mix('teal', 'paper', .6), .6) for k in range(6)]
    box(c, -520, -24, 460, 24, mix('orange', 'paper', .35), 6)                                          # porch boards
    for k in range(5): ln(c, [(-520 + 92 * k, -24), (-520 + 92 * k, 0)], 3, 'ink', .4)
    inked(c, [(-560, -1180), (WALL0 + 20, -1180), (WALL0 + 20, -1130), (-600, -1100)], mix('brick', 'ink', .15), 8, hard=True)   # porch roof
    smooth(c, [(-610, -1100), (-560, -1200), (-300, -1215), (WALL0 + 30, -1200), (WALL0 + 30, -1170), (-560, -1170)], k=.4); fill(c, (.97, .98, 1))
    for x_ in (-540,): box(c, x_ - 16, -1130, 32, 1110, mix('paper', 'orange', .2), 6)
    for k in range(9): ln(c, [(-600 + 70 * k, -1100), (-600 + 70 * k + 4, -1060 - 30 * (k % 3))], 8, (.97, .98, 1))   # icicles
    # ---- inside wall: pale sage with cream snowflake dots, brick-pink wainscot, crown moulding
    vgrad(c, WALL1, TOP - 60, X1 - WALL1, SEAM - TOP + 60, mix(mix('teal', 'paper', .72), (1, 1, 1), .25), mix(mix('teal', 'paper', .78), 'yellow', .08))
    for j, y in enumerate(range(TOP, -470, 110)):
        for x in range(WALL1 + 40 + (j % 2) * 55, X1, 110): star5_(c, x, y, 9, mix('paper', (1, 1, 1), .5), .7)
    box(c, WALL1, -1520, X1 - WALL1, 34, 'paper', 6)
    rect(c, WALL1, -470, X1 - WALL1, 390, mix('brick', 'paper', .62)); [box(c, x, -430, 200, 300, mix('brick', 'paper', .68), 4) for x in range(WALL1 + 30, X1, 240)]
    ln(c, [(WALL1, -470), (X1, -470)], 12); ln(c, [(WALL1, -474), (X1, -474)], 6, 'paper')
    # ---- the front wall (cutaway) with the doorway; house roof edge
    box(c, WALL0, TOP - 60, WALL1 - WALL0, DOORH - TOP + 60, mix('brick', 'paper', .35), 8); ln(c, [(WALL0 - 6, DOORH), (WALL1 + 6, DOORH)], 10)
    box(c, WALL0 - 30, -1240, WALL1 - WALL0 + 60, 40, mix('ink', 'navy', .3), 5)
    ell(c, WALL0 - 26, -720, 22, 30); fill(c, 'ink'); ell(c, WALL0 - 26, -720, 16, 24); fill(c, 'yellow')                    # porch light
    rect(c, WALL1, DOORH, 160, -DOORH, mix('teal', 'paper', .58), .5)                                                       # hall nook shadow
    # coat hooks + mat inside the door
    ln(c, [(70, -840), (210, -840)], 10, mix('orange', 'brick', .4)); inked(c, [(90, -830), (130, -830), (150, -560), (80, -560)], 'teal', 6, k=.3); inked(c, [(170, -830), (196, -830), (206, -640), (160, -640)], 'yellow', 5, k=.3)
    box(c, 30, -12, 200, 14, 'brick', 5)
    # ---- pictures, a garland over the window, the window (snowy yard + neighbour's house)
    frame_(c, 380, -1100, 150, 190, 1); frame_(c, 1330, -1180, 120, 120, 2)
    x, y, ww, wh = WIN; box(c, x - 34, y - 34, ww + 68, wh + 68, 'paper', 8)
    vgrad(c, x, y, ww, wh, sky0, sky1); c.save(); c.rectangle(x, y, ww, wh); c.clip()
    hx_ = x + 330; box(c, hx_, y + wh - 300, 260, 320, mix('brick', 'paper', .35), 6); poly(c, [(hx_ - 30, y + wh - 300), (hx_ + 130, y + wh - 420), (hx_ + 290, y + wh - 300)]); fill(c, (.97, .98, 1))
    for u in (40, 160): box(c, hx_ + u, y + wh - 230, 60, 70, 'yellow', 5)
    c.new_path(); c.move_to(hx_ - 30, y + wh - 300); c.curve_to(hx_ + 60, y + wh - 270, hx_ + 200, y + wh - 270, hx_ + 290, y + wh - 300); stroke(c, 3)
    for k in range(8): ell(c, hx_ - 20 + 40 * k, y + wh - 290 + 12 * math.sin(k), 6, 6); fill(c, ('orange', 'yellow', 'paper')[k % 3])
    px = x + 120; q = 200; [(poly(c, [(px - q * (.42 - .1 * m), y + wh - 40 - q * .55 * m), (px, y + wh - 40 - q * (.55 * m + .85)), (px + q * (.42 - .1 * m), y + wh - 40 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    smooth(c, [(x - 20, y + wh + 10), (x - 20, y + wh - 90), (x + ww * .5, y + wh - 70), (x + ww + 20, y + wh - 100), (x + ww + 20, y + wh + 10)], k=.5); fill(c, (.97, .98, 1))
    c.restore()
    for e, x_ in ((-1, x - 40), (1, x + ww + 40)): inked(c, [(x_ - 50 * (e < 0) - 10, y - 60), (x_ + 50 * (e > 0) + 10, y - 60), (x_ + e * 20 + 30 * (e > 0), y + wh + 40), (x_ - 70 * (e < 0) + e * 10, y + wh + 50)], 'orange', 6, k=.25)
    box(c, x - 60, y - 70, ww + 120, 26, mix('orange', 'brick', .4), 6)
    c.new_path(); c.move_to(x - 40, y - 40); c.curve_to(x + ww * .3, y + 50, x + ww * .7, y + 50, x + ww + 40, y - 40); stroke(c, 16); c.new_path(); c.move_to(x - 40, y - 40); c.curve_to(x + ww * .3, y + 50, x + ww * .7, y + 50, x + ww + 40, y - 40); stroke(c, 9, mix('teal', 'ink', .2))
    box(c, x - 50, y + wh + 20, ww + 100, 30, 'paper', 7)
    # ---- the floor lamp (bulb glow is live)
    ln(c, [(LAMP, -20), (LAMP, -880)], 16); ln(c, [(LAMP, -20), (LAMP, -880)], 7, mix('orange', 'brick', .5)); inked(c, [(LAMP - 70, -10), (LAMP + 70, -10), (LAMP + 50, -36), (LAMP - 50, -36)], mix('orange', 'brick', .5), 6, hard=True)
    inked(c, [(LAMP - 110, -860), (LAMP + 110, -860), (LAMP + 70, -1010), (LAMP - 70, -1010)], mix('yellow', 'paper', .45), 7, hard=True); ln(c, [(LAMP + 40, -860), (LAMP + 40, -760)], 3); ell(c, LAMP + 40, -754, 7, 7); fill(c, 'orange')
    # ---- the tree (ornaments + star are live), presents; bookshelf with toys
    tree_body(c, TREE)
    for k, (u, s_) in enumerate(((-230, .6), (-110, .75), (190, .65), (300, .5))): present(c, TREE + u, -60 + 52 * s_ - 6, 0, s_)
    a = SHELF; box(c, a - 150, -900, 300, 900, mix('orange', 'brick', .45), 8)
    for k in range(4): box(c, a - 130, -880 + 220 * k, 260, 190, mix('orange', 'ink', .55), 4); [box(c, a - 120 + 34 * j, -880 + 220 * k + 190 - (110 + 40 * ((j * 7 + k) % 3)), 28, 110 + 40 * ((j * 7 + k) % 3), ('teal', 'brick', 'yellow', 'navy', 'paper')[(j + k) % 5], 3) for j in range(4 + k % 2)]
    # ---- floor: warm planks + a striped oval rug
    vgrad(c, WALL1, SEAM, X1 - WALL1, 700, mix('orange', 'paper', .5), mix('orange', 'paper', .38)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(WALL1, ys[j]), (X1, ys[j])], 3, 'ink', .3)
        for i in range(-1, 14): x_ = WALL1 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .25)
    ln(c, [(WALL1, SEAM), (X1, SEAM)], 8)
    ell(c, 980, 40, 640, 76); fill(c, 'ink'); ell(c, 980, 40, 630, 68); fill(c, mix('brick', 'paper', .35)); ell(c, 980, 40, 570, 56); stroke(c, 10, 'yellow'); ell(c, 980, 40, 500, 46); stroke(c, 6, 'paper', .7)
    ell(c, TREE, 4, 330, 18); fill(c, 'ink', .14)
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: high soft base, cool sky outside, warm lamp + tree pools
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.0, .98, .96)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(WIN[0] + WIN[2] / 2, -700, 520, 650, .16, (.8, .95, 1)); pool(TREE, -500, 380, 520, .18, (1, .85, .5)); pool(WALL0 - 30, -700, 260, 300, .2, (1, .9, .6)); pool(-300, -100, 500, 200, .08, (.85, .95, 1))
    L *= (1 - .1 * np.clip((-1300 - gy) / 500, 0, 1))[..., None]; L *= (1 - .16 * np.exp(-((gy - SEAM) / 30) ** 2) * (gx > WALL1))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_carol.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
dad_x = lambda t: glide(t, [(0, DX0), (RUN0, DX0), (RUN1, DX1), (T, DX1)])
kid_x = lambda t: KX
mom_x = lambda t: MX
def dad_y(t): return -60 * math.sin(math.pi * seg(t, JUMP, JUMP + .3)) if JUMP < t < JUMP + .3 else 0
def kid_y(t): return 0
def mom_y(t): return 0
WD, WM, WK = Walker(dad_x, T, DAD['cyc'] * .8), Walker(mom_x, T, MOM['cyc']), Walker(kid_x, T, 118)
HIDE_D = dict(crouch=.78, lean=.45, fw=40)
DK = Track({**BASE, 'yaw': -.6, 'px': -1, 'py': -.3, 'open': 1.2, 'brow': -.6, 'bh': .5, 'ms': -.3, 'mw': .34, 'lx': -70, 'ly': -230, 'lg': .95, 'rx': 70, 'ry': 40, 'rg': .5}, [
    (CLICK, dict(ly=-190), .1), (.55, dict(lx=-50, ly=60, lg=.5), .3), (.75, dict(yaw=.3, px=1, py=0), .3), (RUN0 - .15, dict(crouch=.32, lean=.42, yaw=.9, lx=-60, ly=90, rx=40, ry=90), .25),
    (RUN1 - .15, dict(**HIDE_D, yaw=-.5, px=-1, py=-.2, lx=-40, ly=110, rx=60, ry=100, open=1.1, brow=-.3, ms=-.1), .3),
    (FACES + .5, dict(py=-1, px=.2, yaw=.15, open=1.35, brow=.4, bh=.8, ms=-.4, mo=.2), .25), (7.2, dict(mo=0), .3),
    (8.5, dict(yaw=.7, px=1, py=.3, open=1.0, brow=-.7, bh=.1, ms=-.2, rx=120, ry=20, rg=.2), .3), (10.2, dict(rx=60, ry=100, rg=.5), .3),
    (11.0, dict(yaw=.8, px=1, py=1, open=1.3, brow=.3, bh=.7, ms=-.5), .25), (PILLOW - .15, dict(crouch=.55, lean=.25, yaw=-.5, px=-1, rx=-120, ry=-60, rg=.2), .2),
    (PILLOW + .05, dict(rg=.95), .1), (PDROP - .1, dict(crouch=.78, lean=.5, yaw=.8, px=1, rx=200, ry=140, rg=.3), .15), (12.9, dict(rx=60, ry=100, ms=.3, brow=0, bh=.3, open=1, py=.3, yaw=.5), .3),
    (GLO + .3, dict(yaw=-.2, px=0, py=-1, open=1.1, brow=-.2, ms=-.1), .3), (13.9, dict(crouch=.55, lean=.3, open=.9, brow=-.4, ms=-.3), .35),
    (CRACK, dict(open=.25, brow=-.95, bh=0, ms=-.8, mw=.4, sq=.04), .12), (15.6, dict(open=.6, sq=0, ms=-.6), .3),
    (JUMP - .1, dict(crouch=.88, lean=.2, open=.2, lx=-30, ly=120, rx=30, ry=120), .12),
    (JUMP, dict(crouch=0, lean=-.06, fw=30, yaw=.05, px=0, py=-.5, open=.08, brow=.7, bh=.9, ms=.4, mw=.42, lx=-190, ly=-170, rx=190, ry=-170, lg=.1, rg=.1), .18, .45),
    (18.5, dict(lx=-110, ly=60, rx=110, ry=60, open=1.05, ms=.9, brow=.4, bh=.4, yaw=.3, px=.5, py=0), .4), (BANG + .05, dict(yaw=-.8, px=-1, py=0, open=1.4, brow=.5, bh=1, ms=-.1, mo=.25, lean=.08), .2),
    (21.0, dict(mo=0, ms=.25, open=1.0, brow=.3, bh=.4, blush=.6), .3), (22.4, dict(yaw=.5, px=1, py=.6, ms=-.2, brow=.4), .3), (23.9, dict(yaw=-.6, px=-1, py=0, ms=.3, lx=-120, ly=30, rx=90, ry=60, lg=.2), .3)])
MK = Track({**BASE, 'crouch': .74, 'lean': .38, 'fw': 30, 'yaw': -.75, 'px': -1, 'py': .2, 'open': 1.15, 'ms': -.2, 'brow': -.3, 'lx': -60, 'ly': 60, 'rx': 60, 'ry': 80}, [
    (2.6, dict(py=-.4, open=1.0, brow=-.5, ms=-.3), .3), (FACES + .4, dict(py=-1, px=-.3, open=1.3, brow=.3, bh=.6), .3), (8.6, dict(px=-1, py=.2, open=1.05), .3),
    (10.4, dict(px=-1, py=1, open=1.35, brow=.4, bh=.8, ms=-.5, lx=-140, ly=130, lg=.2), .25), (12.5, dict(lx=-60, ly=60, lg=.55, open=1.0, ms=-.1, brow=-.2, bh=.2, py=.3), .3),
    (CRACK + .1, dict(open=.7, brow=-.6, ms=-.5, py=-.6, px=-.4), .2), (JUMP + .1, dict(crouch=.62, lean=.2, py=-1, px=-.8, open=1.45, brow=.6, bh=1, mo=.3, ms=-.2), .2),
    (18.2, dict(mo=0, open=1.1, ms=-.3, brow=-.4, bh=.3), .3), (BANG + .1, dict(px=-1, py=0, open=1.4, mo=.2, brow=.4, bh=.7), .2), (21.0, dict(mo=0, crouch=.72, lean=.38, open=1.0, ms=-.2), .3),
    (22.1, dict(yaw=-.85, px=-1, py=.8, open=.85, brow=-.3, bh=0, ms=.1, lx=-150, ly=40, lg=.7), .3), (23.7, dict(crouch=.86, lean=.62, lx=-170, ly=150, open=.7, ms=.35), .35)])
KK = Track({**BASE, 'crouch': .5, 'lean': .15, 'fw': 22, 'yaw': -.7, 'px': -1, 'py': 0, 'open': 1.25, 'ms': .4, 'mw': .34, 'brow': .2, 'bh': .4, 'lx': -40, 'ly': 70, 'rx': 50, 'ry': 70}, [
    (2.5, dict(px=-1, py=-.3, ms=.6), .3), (FACES + .3, dict(crouch=0, lean=-.05, yaw=-.1, px=-.3, py=-1, open=1.4, brow=.5, bh=.9, ms=.1, mo=.25, lx=-60, ly=-10, rx=60, ry=-10), .25),
    (6.9, dict(mo=0), .2), (8.7, dict(crouch=.5, lean=.15, yaw=-.7, px=-1, py=.2, open=1.1, ms=-.1, brow=-.2, lx=-40, ly=70, rx=50, ry=70), .25),
    (SHOES0, dict(ms=.7, mw=.38, open=.9, py=1, px=.3, yaw=.2), .3), (PDROP + .05, dict(open=1.4, brow=.5, bh=.8, ms=-.3, py=1), .15), (13.0, dict(ms=.2, open=1.1, py=.3, px=-.5, yaw=-.5), .3),
    (CRACK + .1, dict(open=.4, ms=-.6, brow=-.7), .15), (JUMP + .15, dict(crouch=.2, py=-1, px=-.9, yaw=-.8, open=1.5, brow=.7, bh=1, mo=.35, ms=.2), .2),
    (18.2, dict(mo=0, ms=.5, open=1.2), .3), (BANG + .1, dict(crouch=.4, open=1.45, mo=.2, px=-1, py=0), .2), (21.0, dict(mo=0, ms=.3, open=1.1), .3),
    (22.3, dict(yaw=.8, px=1, py=-.3, open=1.2), .3), (23.6, dict(crouch=.8, lean=.35, yaw=-.4, px=-1, py=0, open=.9, ms=.6, lx=-30, ly=40, rx=30, ry=40, lg=.9, rg=.9), .35)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, WD)
    if JUMP + .1 < t < 18.3: p['mo'] = .95 + .05 * math.sin(t * 30); p['sq'] += .02 * math.sin(t * 40) * seg(t, JUMP + .2, JUMP + .5)        # the held note, vibrato
    if CRACK < t < JUMP - .15: p['open'] = max(.05, p['open'] + .35 * math.sin(t * 31) * (math.sin(t * 7) > .3))                         # eye twitch
    return p, ft
def mom_p(t): return fin(MK(t), 'MOM', t, WM)
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, .7)
    if SHOES0 < t < PDROP: k = math.sin((t - SHOES0) * 9); p['fly'] -= 14 * max(0, k); p['fry'] -= 14 * max(0, -k); p['dy'] -= 3 * abs(k)
    return p, ft
def lag(ch, pf, xf, yf, t):
    a = geom(ch, pf(t)[0], xf(t), yf(t))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(t - .07))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
def head_of(ch, pf, xf, yf, t): return geom(ch, pf(t)[0], xf(t), yf(t))['head']
def dhead(t): return head_of(DAD, dad_p, dad_x, dad_y, t)
def mhead(t): return head_of(MOM, mom_p, mom_x, mom_y, t)
def khead(t): return head_of(KID, kid_p, kid_x, kid_y, t)
def dhands(t): return hands_world(DAD, dad_p(t)[0], dad_x(t), dad_y(t))
def shoes_on(t):
    """the light-up shoes blink with every wiggle (and still glow a little under the pillow)"""
    if SHOES0 < t < PDROP + .05: return .5 + .5 * math.sin((t - SHOES0) * 9 * 2)
    if t > PDROP + .05: return .12 + .08 * math.sin(t * 6)
    return 0
def pillow_state(t):
    if t < PILLOW: return 548, SOFTOP + 4, -.15, 'front'
    h = dhands(t)[1]
    if t < PDROP: return h[0] + 10, h[1] + 30, -.2, 'front'
    x, y, u = arc(t, PDROP, PDROP + .3, (h[0] + 10, h[1] + 30), (KX + 10, 0), 60); return x, y, -.2 + 3.3 * u, ('front' if y < SOFTOP + 20 else 'back')
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def orn_pos(t):
    """the ornament the high note shakes loose: falls, bounces, rolls left, stays"""
    x0, y0 = TREE + 210, -260
    if t < 17.25: return x0 + 6 * math.sin(t * 2), y0 + 30, 0
    if t < 17.6: u = seg(t, 17.25, 17.6) ** 1.6; return x0 + 20 * u, lerp(y0 + 30, -25, u), 0
    u = 1 - (1 - clamp((t - 17.6) / 1.0)) ** 2; x = lerp(x0 + 20, 1290, u); return x, -25 - 40 * abs(math.sin(math.pi * clamp((t - 17.6) / .35))) * (t < 17.95), (x0 - x) / 25
def star_rot(t):
    if t < 17.0: return 0
    return 9 * (1 - math.exp(-(t - 17.0) * 1.6)) + .45 * (1 - math.exp(-(t - 17.0) * 3))
def cat_pos(t):
    """sleeps on the right sofa arm; the high note launches it; it runs off to the right"""
    x0, y0 = SOFA[1] - 10, SOFTOP + 26
    if t < 16.95: return x0, y0, 'sleep'
    if t < 17.45: x, y, u = arc(t, 16.95, 17.45, (x0, y0), (x0 + 330, 0), 330); return x, y, 'fly'
    return x0 + 330 + (t - 17.45) * 900, 0, 'run'

# ============================================================ camera
CAMX = [(0, 100), (1.2, 120), (2.3, 150), (3.7, 150), (4.9, 150), (6.3, 850), (9.9, 860), (10.4, 840), (13.0, 840), (15.6, 780), (16.5, 760), (17.5, 1130), (18.4, 1000), (19.4, 780), (20.0, 470), (21.4, 490), (22.4, 600), (T, 610)]
CAMZ = [(0, 1.0), (2.3, 1.0), (4.9, 1.02), (6.3, 1.12), (9.9, 1.14), (10.4, 1.18), (13.0, 1.16), (15.6, 1.24), (16.5, 1.08), (17.5, 1.04), (18.4, 1.06), (19.4, 1.04), (20.0, 1.0), (22.4, 1.0), (T, 1.02)]
HITS = ((PDROP + .3, .12), (JUMP + .1, .35), (BANG, .4), (17.6, .1))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -560 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))
FLAKES = [(random.Random(k).uniform(0, 1), random.Random(k + 99).uniform(0, 1), random.Random(k + 7).uniform(.5, 1.2)) for k in range(70)]
def snow_out(c, t):
    c.save(); c.rectangle(X0, TOP, WALL0 - X0, -TOP); c.clip()
    for u, v, z in FLAKES: yy = TOP + ((v * 1900 + t * 70 * z) % 1900); xx = X0 + u * (WALL0 - X0) + 20 * math.sin(t * .8 + v * 20); ell(c, xx, yy, 5 * z, 5 * z); fill(c, (1, 1, 1), .85)
    c.restore()
def window_live(c, t):
    """inside the window: falling snow, the carolers' faces, then the mullions + glass shine on top"""
    x, y, ww, wh = WIN; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for u, v, z in FLAKES[:40]: yy = y + ((v * wh + t * 60 * z) % wh); xx = x + u * ww + 16 * math.sin(t * .8 + v * 20); ell(c, xx, yy, 4 * z, 4 * z); fill(c, (1, 1, 1), .85)
    if car_phase(t) == 'window':
        d = dhead(t)
        for i in (0, 2, 1):
            hx_, hy_ = car_head(i, t)
            if car_rise(i, t) < .02: continue
            yf = hy_ + CAR[i]['h'] * WS * .8; lk = (clamp((d[0] - hx_) / 200, -1, 1), 1) if t < 18.4 else (0, 0)
            sq = seg(t, 7.4, 7.9) * (1 - seg(t, CRACK - .5, CRACK)) if i != 1 else seg(t, 7.0, 7.5) * (1 - seg(t, GLO, GLO + .3))
            caroler(c, i, hx_ + 10 * math.sin(t * 1.3 + i) * (t < CHEER), yf, t, WS, lk, 'up' if CHEER < t < 19.3 else ('book' if t > 10.6 and i == 1 and False else 'book'), sq)
            if i == 1 and 10.6 < t < 12.3:                                         # the middle one points down at the shoes
                q = seg(t, 10.6, 10.9) * (1 - seg(t, 12.0, 12.3)); hx2, hy2 = hx_ + 70, hy_ + 120; tube(c, [(hx_ + 50, hy_ + 90), (lerp(hx_ + 80, hx_ + 120, q), hy_ + 130), (hx2 + 60 * q, hy2 + 80 * q)], 26, CAR[1]['coat'], 5, 20); ell(c, hx2 + 60 * q, hy2 + 80 * q, 17, 17); fill(c, 'ink'); ell(c, hx2 + 60 * q, hy2 + 80 * q, 13, 13); fill(c, CAR[1]['mit'])
    c.restore()
    ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 14); ln(c, [(x + ww / 2, y), (x + ww / 2, y + wh)], 8, 'paper'); ln(c, [(x, y + wh * .42), (x + ww, y + wh * .42)], 14); ln(c, [(x, y + wh * .42), (x + ww, y + wh * .42)], 8, 'paper')
    for k in range(2): ln(c, [(x + 40 + 300 * k, y + 60), (x + 110 + 300 * k, y + 10)], 6, (1, 1, 1), .35)
def door(c, t):
    if t < BANG: box(c, WALL0 + 4, DOORH + 6, WALL1 - WALL0 - 8, -DOORH - 6, 'brick', 6); ell(c, WALL0 - 30, -360, 46, 46); stroke(c, 22, 'ink'); ell(c, WALL0 - 30, -360, 46, 46); stroke(c, 14, mix('teal', 'ink', .2)); ell(c, WALL0 - 30, -318, 9, 9); fill(c, 'brick'); return
    a = spring(t - BANG, .18, .35); w = 190 * a; P = [(WALL1, DOORH + 6), (WALL1 + w, DOORH - 20 * a + 6), (WALL1 + w, 14 * a), (WALL1, 0)]; inked(c, P, 'brick', 6, hard=True)
    if a > .3: c.save(); poly(c, P); c.clip(); [box(c, WALL1 + w * .15, DOORH + 60 + 260 * k, w * .7, 200, mix('brick', 'ink', .15), 4) for k in range(2)]; c.restore(); ell(c, WALL1 + w * .82, -260, 9, 9); fill(c, 'yellow')
    ell(c, WALL1 + w * .5, DOORH + 120, 40 * a, 40); stroke(c, 18, 'ink'); ell(c, WALL1 + w * .5, DOORH + 120, 40 * a, 40); stroke(c, 11, mix('teal', 'ink', .2))
def tree_live(c, t):
    for x, y, k in ORN:
        sw = .0 if t < 16.9 else .35 * math.exp(-(t - 16.9) * 1.2) * math.sin((t - 16.9) * 9 + k)
        ln(c, [(x, y - 30), (x + 30 * sw, y)], 3); ornament(c, x + 30 * sw, y + 4, sw) if k != 9 else None
    star_(c, TREE, -1000, 56, star_rot(t))
def cat(c, t):
    x, y, mode = cat_pos(t); b = .5 + .5 * math.sin(t * 2.1); bc = mix('orange', 'brick', .2)
    if mode == 'sleep':
        inked(c, [(x - 70, y + 4), (x - 66, y - 34 - 3 * b), (x - 20, y - 50 - 3 * b), (x + 40, y - 44 - 2 * b), (x + 66, y - 20), (x + 66, y + 4)], bc, 6, k=.5)
        ell(c, x - 50, y - 36, 32, 27); fill(c, 'ink'); ell(c, x - 50, y - 36, 27, 22); fill(c, bc); [inked(c, [(x - 50 + e * 24, y - 50), (x - 50 + e * 20, y - 76), (x - 50 + e * 5, y - 58)], bc, 4, hard=True) for e in (-1, 1)]
        [ln(c, [(x - 50 + e - 7, y - 38), (x - 50 + e + 7, y - 36)], 3) for e in (-11, 11)]
        sw = .3 * math.sin(t * 1.3); ln(c, [(x + 60, y - 4), (x + 96, y + 10), (x + 106 + 20 * sw, y + 50)], 12); ln(c, [(x + 60, y - 4), (x + 96, y + 10), (x + 106 + 20 * sw, y + 50)], 6, bc); return
    c.save(); c.translate(x, y); s_ = 1 + .25 * (mode == 'fly')
    inked(c, [(-70 * s_, -40), (-40, -90), (40, -88), (80 * s_, -50), (60, -30), (-60, -26)], bc, 6, k=.5)                      # stretched-out body
    for e in (-1, 1): ln(c, [(e * 50, -40), (e * 70, 0 if mode == 'run' else -10)], 12); ln(c, [(e * 50, -40), (e * 70, 0 if mode == 'run' else -10)], 6, bc)
    ell(c, 86, -86, 32, 27); fill(c, 'ink'); ell(c, 86, -86, 27, 22); fill(c, bc); [inked(c, [(86 + e * 24, -100), (86 + e * 22, -128), (86 + e * 5, -108)], bc, 4, hard=True) for e in (-1, 1)]
    for e in (-10, 12): ell(c, 86 + e, -88, 8, 9); fill(c, (1, 1, .9)); ell(c, 86 + e, -88, 4, 6); fill(c, 'ink')
    ln(c, [(-70, -50), (-110, -110), (-100, -150)], 12); ln(c, [(-70, -50), (-110, -110), (-100, -150)], 6, bc); c.restore()
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, 'paper', .9)
    d = dhead(t); k = khead(t); m = mhead(t)
    rays(FACES + .5, k[0], k[1] - 20, 90, 150, 7); rays(PDROP + .1, k[0], k[1] - 20, 90, 150, 7, 'paper'); rays(BANG + .05, d[0], d[1] - 30, 110, 180, 9)
    dust(BANG, WALL1 + 60, -20, 6, .5); dust(17.6, TREE + 230, -10, 4, .35)
    # music notes: around the singing carolers, then one big note that floats from the door to the window (the camera rides it)
    if t < 5.2:
        for j in range(5):
            u = ((t * .55 + j * .2) % 1); x0 = PORCH[j % 3] + 30; note(c, x0 + 120 * u + 30 * math.sin(u * 6 + j), -560 - 520 * u, .9 + .3 * u, .2 * math.sin(t * 3 + j), ('yellow', 'paper', 'orange')[j % 3])
    if 4.8 < t < 6.6: u = seg(t, 4.8, 6.6); note(c, lerp(WALL0 - 20, 900, u), lerp(-420, -980, u) - 90 * math.sin(math.pi * u), 1.6, .25 * math.sin(t * 4), 'yellow')
    if FACES + .4 < t < GLO + 1.4 or (t > 24.0):
        for j in range(4):
            u = ((t * .5 + j * .25) % 1); x0 = WINX[j % 3] if t < 20 else INX[j % 3]; y0 = WIN[1] + 120 if t < 20 else -560; note(c, x0 + 60 * math.sin(u * 5 + j), y0 - 300 * u, .7 + .3 * u, .2 * math.sin(t * 3 + j), ('yellow', 'paper', 'orange')[j % 3])
    if CRACK < t < CRACK + .9:                                                 # the cracked note: a bent, droopy note
        h = chead(t); u = seg(t, CRACK, CRACK + .9); note(c, h[0] + 120 + 40 * u, h[1] - 130 + 60 * u, 1.3, .6 + .8 * u, 'paper')
    # the high note: sound rings roll out of Dad, then big gold notes
    if JUMP + .1 < t < 18.6:
        for j in range(4):
            u = ((t - JUMP - .1) / .9 + j * .25)
            if u > 1.6 or u < 0: continue
            r = 120 + 900 * (u % 1.0) if u < 1 else 120 + 900 * (u - 1); a_ = 1 - (u % 1)
            c.new_path(); c.arc(d[0], d[1], r, -1.1, 1.1); stroke(c, 16 * a_ + 2, 'ink', .7 * a_); c.new_path(); c.arc(d[0], d[1], r, -1.1, 1.1); stroke(c, 9 * a_ + 1, 'yellow', .9 * a_)
            c.new_path(); c.arc(d[0], d[1], r, math.pi - 1.1, math.pi + 1.1); stroke(c, 16 * a_ + 2, 'ink', .7 * a_); c.new_path(); c.arc(d[0], d[1], r, math.pi - 1.1, math.pi + 1.1); stroke(c, 9 * a_ + 1, 'yellow', .9 * a_)
        for j in range(3): u = ((t - JUMP) * .7 + j * .33) % 1; note(c, d[0] - 140 + 140 * j + 30 * math.sin(u * 6), d[1] - 160 - 360 * u, 1.2 + .4 * u, .2 * math.sin(t * 3 + j), 'yellow')
    if 18.6 < t < 19.4:                                                        # the carolers' applause sparkles
        for i in range(3): hx_, hy_ = car_head(i, t); [star5_(c, hx_ + 110 * math.cos(t * 5 + j * 2.1 + i), hy_ - 110 + 30 * math.sin(t * 5 + j * 2.1), 12, 'yellow') for j in range(2)]

# ============================================================ frame
BG = None
BULBS = [(random.Random(k).uniform(-1, 1), k) for k in range(18)]
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    # room light: lamp clicked off = a softer, cooler room (still light); back on with Dad's note
    lo = lamp_glow_on(t); dim = .86 + .14 * lo; ix = int(clamp(cam.px(WALL1, 0)[0], 0, W)); out[:, ix:] *= np.array([dim * 1.02, dim, dim * .97], np.float32)
    for u, k_ in BULBS:
        v = (k_ * .618) % 1; m = int(v * 4.99); y = -60 - 175 * m - 60 - 80 * ((k_ * .37) % 1); X = TREE + u * (300 - 58 * m) * .7; on = .5 + .5 * math.sin(t * 2.6 + k_ * 2.1); glow(out, cam, X, y, 40, ('yellow', 'orange', 'paper')[k_ % 3], .12 + .3 * on)
    glow(out, cam, LAMP, -900, 330, (1, .85, .5), .32 * lo); glow(out, cam, WALL0 - 26, -720, 160, (1, .9, .55), .3); glow(out, cam, TREE, -1000, 170, 'yellow', .25 + .05 * math.sin(t * 4))
    lay(lambda c: snow_out(c, t), X0, TOP, WALL0, 60, rim=0, shade=0, lit=1)
    lay(lambda c: window_live(c, t), WIN[0] - 20, WIN[1] - 20, WIN[0] + WIN[2] + 20, WIN[1] + WIN[3] + 20, rim=0, shade=0, lit=1)
    lay(lambda c: tree_live(c, t), TREE - 300, -1100, TREE + 300, 0, **prop)
    lay(lambda c: door(c, t), WALL0 - 90, DOORH - 40, WALL1 + 220, 30, **prop)
    # porch carolers (outside, before they leave)
    if car_phase(t) == 'porch':
        d = dhead(t)
        def porch(c):
            for i in range(3): caroler(c, i, car_porch_x(i, t), -20, t, 1.0, (.8 if t < 4.5 else -.8, 0), 'book')
        soft_shadow(out, cam, -320, -14, 260, 22, .3); lay(porch, -820, -700, WALL0, 30, **prop)
    # ---- the family, behind the sofa
    mp, mf = mom_p(t); dp_, df = dad_p(t); kp, kf = kid_p(t); mx, kx, dx = mom_x(t), kid_x(t), dad_x(t)
    hdd = {}
    if t < .6: hdd['l'] = (LAMP + 40, -760 + 30 * seg(t, CLICK - .1, CLICK) - 30 * seg(t, CLICK, CLICK + .15))
    ps = pillow_state(t)
    if PILLOW <= t < PDROP: hdd['r'] = (ps[0] - 10, ps[1] - 30)
    soft_shadow(out, cam, mx + 14, 6, 110, 22, .35); lay(lambda c: draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, mom_y, t)), mx - 360, -820, mx + 360, 140)
    def d_kid(c):
        draw_char(c, KID, kp, kx, 0, kf, lag(KID, kid_p, kid_x, kid_y, t))
    soft_shadow(out, cam, kx + 10, 6, 70, 18, .4); lay(d_kid, kx - 320, -640, kx + 320, 140)
    so = shoes_on(t)
    if so > 0:
        g = geom(KID, kp, kx, 0)
        for e in (-1, 1): glow(out, cam, kx + e * (KID['hip'] * .55 + kp['fw']) + 10 * e, -14, 110, ('orange', 'yellow')[e > 0], 1.3 * so)
    soft_shadow(out, cam, dx + 14, 6, 140, 24, .4); lay(lambda c: draw_char(c, DAD, dp_, dx, dad_y(t), df, lag(DAD, dad_p, dad_x, dad_y, t), hold=hdd, back=JUMP < t < 18.4), dx - 420, -980, dx + 420, 140)
    if ps[3] == 'back': lay(lambda c: pillow(c, ps[0], ps[1], ps[2]), ps[0] - 90, ps[1] - 100, ps[0] + 90, ps[1] + 20, **prop)
    # ---- the sofa in front of them, pillow + sleeping cat on top
    def front(c):
        sofa(c)
        if ps[3] == 'front' and t < PILLOW: pillow(c, ps[0], ps[1], ps[2])
        if cat_pos(t)[2] == 'sleep': cat(c, t)
    lay(front, SOFA[0] - 80, SOFTOP - 120, SOFA[1] + 120, 30, rim=.2, shade=.15, lit=1.0)
    if ps[3] == 'front' and t >= PILLOW: lay(lambda c: pillow(c, ps[0], ps[1], ps[2]), ps[0] - 90, ps[1] - 100, ps[0] + 90, ps[1] + 20, **prop)
    if cat_pos(t)[2] != 'sleep': cx_, cy_, _ = cat_pos(t); lay(lambda c: cat(c, t), cx_ - 160, cy_ - 200, cx_ + 160, cy_ + 30, **prop)
    ox, oy, oa = orn_pos(t)
    if t > 17.0: lay(lambda c: ornament(c, ox, oy, oa), ox - 40, oy - 40, ox + 40, oy + 40, **prop)
    # ---- carolers come in through the door
    if car_phase(t) == 'in':
        def inside(c):
            d = dhead(t)
            for i in (2, 1, 0): x = car_in_x(i, t); caroler(c, i, x, -6 * abs(math.sin(t * 7 + i)) * (t < BANG + 1.6), t, 1.0, (1, -.2), 'up' if ENC < t < 22.0 else 'book')
        soft_shadow(out, cam, 160, 4, 240, 20, .3); lay(inside, -760, -620, 460, 30, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD), CAR=(chead, CAR_R))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'door': x, y = cam.px(WALL0 - 10, -760)
            else: h = chead(t); x, y = cam.px(h[0] + 230, h[1] - 120)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    for who, a, b, s, shout in BUBBLES2:
        if a <= t < b: f, ch = hf[who]; h = f(t); x, y = cam.px(h[0], h[1] - ch['R'] * 1.25); bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if RUN0 + .1 < t < RUN1 - .1 or PDROP < t < PDROP + .3 or JUMP < t < JUMP + .3 or 16.95 < t < 17.9 or BANG < t < BANG + .3 else 1
def render(f, subs=True):
    global VIG, GR
    t = f / FPS / SLOWF; n = blur_amt(t); A = render_t(t) if n == 1 else sum(render_t(max(0, t + (i / (n - 1) - .5) * .5 / FPS / SLOWF)) for i in range(n)) / n
    if VIG is None: X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); VIG = (1 - .15 * np.clip(np.hypot(X * .85, Y * .95) - .5, 0, 1) ** 1.3)[..., None].astype(np.float32); GR = np.random.default_rng(5).normal(0, 2.4, (H + 60, W + 60, 1)).astype(np.float32)
    b = cv2.resize(A, (W // 4, H // 4), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(np.clip(b - 170, 0, 85).astype(np.float32), (0, 0), 9); A = A + cv2.resize(b, (W, H)) * .35
    x = A / 255; x = np.clip(x, 0, 1) ** .8; x = x * .9 + .08; mu_ = x.mean(2, keepdims=True); x = mu_ + (x - mu_) * 1.18; x = x * (1 + .06 * (x - .4))
    x[..., 0] *= .98; x[..., 2] = x[..., 2] * 1.02 + .004; r = random.Random(f // 2); q, p = r.randrange(60), r.randrange(60); A = np.clip(x * 255 * VIG + GR[q:q + H, p:p + W], 0, 255).astype(np.uint8)
    out = np.dstack([A, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if subs: comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'test': [cv2.imwrite(f'out/c{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_carol.mp4'.split(), check=True)
