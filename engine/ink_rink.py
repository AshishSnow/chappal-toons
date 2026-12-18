"""INK one-shot: "I WAS A PRO" (ink_rink). ONE continuous take across an outdoor ice rink on a winter night:
cocoa hut + Mom (left) -> the kid clinging to the boards -> open ice under string lights -> snowbank, big pine tree and a snowman (right).
Carriers: Dad gliding + windmilling, Dad sliding on his back across the whole rink, the snow avalanche off the tree,
the snowman's head rolling over Dad and all the way back to Mom, the kid's first real glide. What falls stays (snow pile, trails)."""
import sys, subprocess
from ink import *
import ink
from ink_whisper import key, pick, spline, words
from ink_cocoa import put, blob
from ink_airport import lin, flipx, cat_head
NAME = 'ink_rink'; FPS = 24; T = 24.6; N = int(T * FPS)
GY = 1275; BT, BB = 1050, 1195                              # feet line / board top rail / board bottom
KS, MS, DS = .64, .66, .70
MOMX = 300; XP = 1980; TREE = 2210; TB = 1135; SNX = 2440; RB = 55   # Dad stops at XP; tree base; snowman; snowball radius
AV = 13.4                                                   # the avalanche
FRONT = GY + 80                                             # the kid's gliding lane (closer to camera)
def speak(t, mt, spans, r=7):
    for a, b in spans:
        if a < t < b and int(t * r) % 2: return 'o'
    return mt
def blink(t, ey, o=0): return 'closed' if ey == 'open' and int(t * 24 + o) % 78 < 3 else ey
def hand_w(ch, x, y, s, hands, side=False, e=1, lean=0, cr=0, step=0, stride=0):
    k = .55 if side else 1; lg = ch['leg'] * (1 - cr) - abs(math.sin(step)) * stride * .12; tor = ch['tor']; ty = -lg - tor; h = hands[0 if e < 0 else 1]
    hx = e * (ch['sh'] * k - 12) + h[0] * tor; hy = ty + 26 + h[1] * tor; px, py = hx, hy + lg; ca, sa = math.cos(lean), math.sin(lean)
    return x + s * (px * ca - py * sa), y + s * (px * sa + py * ca - lg)
def skates(c, ch, x, y, s, side=False, legs=0, step=0, stride=0):
    k = .55 if side else 1; wa = ch['wa']
    for e in (-1, 1):
        ph = step + (math.pi if e > 0 else 0); fx = e * (wa * .55 * k + legs) + stride * math.sin(ph); fy = -max(0, math.cos(ph)) * stride * .45; d = 1 if side else e
        a, b = fx - d * wa * .45, fx + d * wa * 1.0
        for q in (fx - d * wa * .15, fx + d * wa * .6): brush(c, (x + s * q, y + s * (fy - 6)), (x + s * q, y + s * (fy + 12)), 7, 963 + e)
        brush(c, (x + s * a, y + s * (fy + 14)), (x + s * b, y + s * (fy + 12)), 9, 960 + e, 0, 'ink', .7)
def mug(c, x, y, steam=True, t=0):
    shape(c, [(-16 + x, y - 22), (16 + x, y - 22), (13 + x, y + 16), (-13 + x, y + 16)], 'paper', 5, 975); flat(c, [(x - 15, y - 6), (x + 15, y - 6), (x + 14, y + 2), (x - 14, y + 2)], 'brick')
    if steam:
        for k in range(2): line(c, [(x - 6 + 10 * k + 5 * math.sin(t * 3 + k + j), y - 30 - 16 * j) for j in range(4)], 5, 976 + k, 'paper', .5)

# ------------------------------------------------------------ set
def sky(c, t, cx):
    c.save(); c.translate((cx - 1100) * .45, 0)                         # far layer slides slower
    flat(c, [(-1400, -900), (3400, -900), (3400, BB), (-1400, BB)], 'navy')
    c.arc(560, 260, 66, 0, 7); c.set_source_rgb(*C['paper']); c.fill(); c.arc(586, 244, 58, 0, 7); c.set_source_rgb(*C['navy']); c.fill()
    for k in range(46):
        r = random.Random(k + 7); x, y = r.uniform(-1300, 3300), r.uniform(-500, 640); s = r.uniform(3, 7) * (1 + .4 * math.sin(t * 4 + k)); c.arc(x, y, s, 0, 7); c.set_source_rgba(*C['yellow'], .7); c.fill()
    for k in range(22):
        r = random.Random(k * 5 + 2); x = -1300 + k * 220 + r.uniform(-30, 30); w_ = r.uniform(150, 220); h = r.uniform(180, 360); top = BT - 40 - h
        flat(c, [(x, BT), (x, top), (x + w_, top), (x + w_, BT)], 'teal', .3)
        for j in range(int(h // 70)):
            for q in range(int(w_ // 60)):
                if r.random() < .45: wx = x + 18 + q * 60; wy = top + 30 + j * 70; flat(c, [(wx, wy), (wx + 26, wy), (wx + 26, wy + 32), (wx, wy + 32)], 'yellow', .45)
    c.restore()
    for k in range(26):                                                 # near pines
        r = random.Random(k * 11 + 3); x = -700 + k * 150 + r.uniform(-40, 40); h = r.uniform(230, 380)
        flat(c, [(x - 70, BT + 10), (x - 30, BT - h * .55), (x - 48, BT - h * .55), (x, BT - h), (x + 48, BT - h * .55), (x + 30, BT - h * .55), (x + 70, BT + 10)], 'ink', .6)
POLES = (-380, 440, 1180, 1900)
def bulbs(c, t):
    for p in POLES: brush(c, (p, BT + 6), (p, 520), 15, 980 + p, 0, 'ink', .9); box(c, p - 16, 500, 32, 26, 'ink', 6, 981 + p)
    for a, b in zip(POLES, POLES[1:]):
        P = [(lerp(a, b, u / 20), 525 + 170 * 4 * (u / 20) * (1 - u / 20)) for u in range(21)]; line(c, P, 5, 984, 'ink', .8)
        for j in range(1, 20):
            x, y = P[j]; on = (j + int(t * 3)) % 3 != 0; col = ('yellow', 'orange', 'paper')[j % 3]
            if on: c.arc(x, y + 16, 22, 0, 7); c.set_source_rgba(*C[col], .22); c.fill()
            c.arc(x, y + 14, 10, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, y + 14, 7, 0, 7); c.set_source_rgb(*C[col if on else 'navy']); c.fill()
def hut(c, t):
    box(c, -320, 660, 560, BB - 660, 'brick', 12, 990)
    shape(c, [(-370, 670), (-250, 560), (170, 560), (290, 670)], 'teal', 11, 991); flat(c, [(-340, 650), (-240, 568), (160, 568), (262, 650), (180, 640), (60, 655), (-60, 636), (-200, 652)], 'paper')
    box(c, -230, 590, 380, 76, 'yellow', 9, 992); words(c, 'COCOA', -40, 648, 54, 'brick')
    box(c, -250, 790, 420, 210, 'ink', 9, 993); flat(c, [(-240, 800), (160, 800), (160, 990), (-240, 990)], 'yellow', .55)
    shape(c, [(-160, 930), (-60, 930), (-70, 990), (-150, 990)], 'navy', 6, 994)
    for k in range(3): line(c, [(-110 + 18 * k + 8 * math.sin(t * 2 + k + j), 920 - 26 * j) for j in range(5)], 7, 995 + k, 'paper', .5)
    box(c, -270, 990, 460, 26, 'yellow', 8, 998)
def boards(c, x0, x1):
    flat(c, [(x0, BT), (x1, BT), (x1, BB), (x0, BB)], 'paper'); flat(c, [(x0, BT), (x1, BT), (x1, BT + 26), (x0, BT + 26)], 'teal')
    flat(c, [(x0, BB - 34), (x1, BB - 34), (x1, BB), (x0, BB)], 'brick', .8)
    brush(c, (x0, BT), (x1, BT), 11, 1000, 0, 'ink', .9); brush(c, (x0, BB), (x1, BB), 11, 1001, 0, 'ink', .9)
    for x in range(-640, 2100, 260):
        if x0 < x < x1: brush(c, (x, BT + 26), (x, BB - 34), 6, 1002 + x, 0, 'ink', .6)
    for x, s in ((690, 'SKATE'), (1470, 'SKATE')): words(c, s, x, BB - 58, 44, 'teal')
def snowbank(c):
    shape(c, [(2030, 2900), (2030, GY + 30), (2055, BB + 10), (2130, BB - 50), (2400, BB - 84), (2700, BB - 66), (3000, BB - 60), (3000, 2900)], 'paper', 11, 1010, [(2300, BB - 40), (3000, BB - 40), (3000, 2900), (2120, 2900)], .12)
TIERS = [(470 + 112 * i, 240, 82 + 52 * i) for i in range(5)]        # apex y, height, half width (top tier first)
def sway(t):
    a = .03 * math.sin(t * 26) * math.exp(-(t - 11.55) * 3) * (t > 11.55)
    a += .05 * math.sin(t * 20) * math.exp(-(t - AV) * 2.2) * (t > AV)
    return a
def star_a(t): return .5 * math.sin(t * 14) * clamp((t - 12.85) / .5) * (t < AV + .5) + (1.25 if t > AV + .5 else ease((t - AV) / .5) * 1.25) * (t > AV)
def tree(c, t):
    c.save(); c.translate(TREE, TB); c.rotate(sway(t)); c.translate(-TREE, -TB)
    box(c, TREE - 26, TB - 80, 52, 90, 'brick', 8, 1020)
    for i in range(4, -1, -1):
        ay, h, hw = TIERS[i]; P = [(TREE, ay), (TREE + hw, ay + h), (TREE + hw * .4, ay + h - 18), (TREE, ay + h + 6), (TREE - hw * .4, ay + h - 18), (TREE - hw, ay + h)]
        shape(c, P, 'teal', 10, 1021 + i, [(TREE + 10, ay), (TREE + hw + 40, ay), (TREE + hw + 40, ay + h + 20), (TREE + 10, ay + h + 20)], .25)
        if t < AV + .07 * i:
            flat(c, [(TREE, ay - 6), (TREE + hw * .62, ay + h * .6), (TREE + hw * .4, ay + h * .5), (TREE + hw * .2, ay + h * .58), (TREE, ay + h * .44), (TREE - hw * .25, ay + h * .56), (TREE - hw * .45, ay + h * .48), (TREE - hw * .62, ay + h * .6)], 'paper')
        for j in range(5):
            u = (j + .5) / 5; x = TREE + lerp(-hw * .8, hw * .8, u); y = ay + h * .72 + 14 * math.sin(u * 3.1); on = (j + i + int(t * 2.5)) % 2
            c.arc(x, y, 9, 0, 7); c.set_source_rgb(*C['ink']); c.fill(); c.arc(x, y, 6, 0, 7); c.set_source_rgb(*C[('yellow', 'orange')[(i + j) % 2] if on else 'navy']); c.fill()
    a = star_a(t); x, y = TREE + 10 * math.sin(a), TIERS[0][0] - 20; R = 44
    shape(c, [(x + (R if k % 2 == 0 else R * .45) * math.sin(a + k * math.pi / 5), y - (R if k % 2 == 0 else R * .45) * math.cos(a + k * math.pi / 5)) for k in range(10)], 'yellow', 7, 1030)
    c.restore()
def snow_head(c, x, y, a, dent=0):
    c.save(); c.translate(x, y); c.rotate(a); shape(c, blob(0, 0, RB, 31, 10, 1, .96), 'paper', 7, 1040)
    for e in (-1, 1): c.arc(e * 17, -10, 6, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    shape(c, [(2, 2), (40, 10), (2, 14)], 'orange', 4, 1041)
    for k in range(4): c.arc(-18 + 12 * k, 26 - 5 * math.sin(k / 3 * math.pi), 3.5, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    c.restore()
def snowman(c, t):
    x = SNX; shape(c, blob(x, TB - 120, 96, 2, 11, 1, .9), 'paper', 9, 1045); shape(c, blob(x, TB - 262, 70, 3, 10, 1, .92), 'paper', 8, 1046)
    for k in range(3): c.arc(x, TB - 300 + 34 * k, 7, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
    for e in (-1, 1): line(c, [(x + e * 62, TB - 270), (x + e * 130, TB - 330), (x + e * 150, TB - 360)], 8, 1047 + e)
    shape(c, [(x - 60, TB - 336), (x + 60, TB - 336), (x + 56, TB - 312), (x - 56, TB - 312)], 'brick', 7, 1049); shape(c, [(x + 20, TB - 320), (x + 48, TB - 320), (x + 58, TB - 250), (x + 30, TB - 252)], 'brick', 6, 1050)
def ice(c, cx, hw):
    flat(c, [(-900, BB), (3000, BB), (3000, 2900), (-900, 2900)], 'paper'); flat(c, [(-900, BB), (3000, BB), (3000, 2900), (-900, 2900)], 'teal', .2)
    for p in POLES: flat(c, [(p - 30, BB + 20), (p + 30, BB + 20), (p + 70, 1900), (p - 70, 1900)], 'yellow', .16)
    for k in range(60):
        r = random.Random(k * 3 + 5); x = r.uniform(-700, 2700); y = r.uniform(BB + 30, 1850)
        if abs(x - cx) > hw + 300: continue
        L = r.uniform(60, 220); brush(c, (x, y), (x + L, y + r.uniform(-14, 14)), r.uniform(3, 6), 1060 + k, .05, 'paper', .3)
    brush(c, (-900, BB + 4), (3000, BB + 4), 6, 1059, 0, 'navy', .5)
def trail(c, pts, w=5, al=.55):
    if len(pts) < 2: return
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(*C['navy'], al); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ------------------------------------------------------------ Dad
SLIDE0, SLIDE1 = 10.15, 11.55
def dad_state(t):
    d = dict(x=720, dy=0, side=False, flip=False, lean=0, cr=0, tilt=0, step=0, st=0, legs=0, hands=((-.15, .72), (.15, .72)), ey='open', mt='flat', lk=(-.7, 0), br=0, rot=0, px=0, py=GY)
    if t < 1.5: d.update(hands=((.1, .7), (-.1, .7)), ey='squint', mt='smirk', lk=(-.8, .1), br=-.3)
    elif t < 2.85: d.update(hands=((.1, .7), (-.5, .28)), ey='happy', mt=speak(t, 'smirk', [(1.55, 2.75)]), lk=(-.8, 0), tilt=-.05)
    elif t < 3.8:
        d.update(x=key(t, [(2.85, 720), (3.8, 1000)]), side=True, lean=.2, st=26, step=(t - 2.85) * 5, hands=((.25, .5), (-.3, .5)), ey='happy', mt='smirk')
    elif t < 4.7:
        w = t * 15; d.update(x=lin(t, [(3.8, 1000), (4.7, 1210)]), side=True, lean=-.15 + .2 * math.sin(t * 11), tilt=.15 * math.sin(t * 13), st=38, step=t * 26,
                            hands=((.6 * math.cos(w), .6 * math.sin(w) - .2), (.6 * math.cos(w + 2.5), .6 * math.sin(w + 2.5) - .2)), ey='shock', mt='shout', br=-.8)
    elif t < 6.25: d.update(x=1210, cr=.62, legs=55, dy=-3 * math.exp(-(t - 4.7) * 9) * math.sin((t - 4.7) * 40), hands=((.25, .55), (-.25, .55)),
                            ey='shock' if t < 5.15 else 'squint', mt=speak(t, 'o' if t < 5.15 else 'smirk', [(5.3, 6.05)]), lk=(-.3, -.3), br=-.6 if t < 5.15 else .5)
    elif t < 7.0: u = ease((t - 6.25) / .75); d.update(x=1210, cr=lerp(.62, .03, u), legs=lerp(55, 18, u), hands=((-.6, .05), (.6, .05)), ey='squint', mt='teeth', lk=(.3, .3))
    elif t < 8.4:
        u = ease((t - 7.0) / 1.4) ** 1.3; d.update(x=1210, legs=lerp(18, 128, u), cr=lerp(.03, .6, u), hands=((-.7, -.05 - .1 * math.sin(t * 9)), (.7, -.05 + .1 * math.sin(t * 9))), tilt=.05 * math.sin(t * 7),
                                                  ey='open', mt=speak(t, 'flat', [(7.05, 7.9)], 5), lk=(0, .6), br=.7)
    elif t < 9.0: d.update(x=1210, legs=128, cr=.6, hands=((-.45, -.55), (.45, -.55)), ey='shock', mt='o', lk=(0, .5), br=-.8)
    elif t < 9.3: u = ease((t - 9.0) / .3); d.update(x=1210, legs=lerp(128, 10, u), cr=lerp(.6, .1, u), dy=-30 * math.sin(math.pi * u), hands=((-.45, -.4), (.45, -.4)), ey='angry', mt='teeth', br=-1)
    elif t < 10.0: d.update(x=1210, side=True, cr=.14, lean=.32, hands=((.55, .25), (-.35, .4)), ey='angry', mt=speak(t, 'shout', [(9.35, 9.95)], 9), br=-1)
    elif t < SLIDE0:
        u = ease((t - 10.0) / .15); d.update(x=1210, side=True, rot=-math.pi / 2 * u, px=lerp(1210, 1250, u), py=lerp(GY, GY - 36, u), hands=((.5, -.5), (.6, -.6)), ey='shock', mt='shout')
    elif t < SLIDE1 + 1.9:
        d.update(x=1210, side=True, rot=-math.pi / 2, px=lin(t, [(SLIDE0, 1250), (SLIDE1, XP)]), py=GY - 36, hands=((.6, -.2), (.55, -.45)) if t < SLIDE1 else ((.35, .5), (.3, .55)),
                 ey='shock' if t < SLIDE1 else 'closed' if t < 12.1 else 'squint' if t < 12.95 else 'open', mt=speak(t, 'shout', [(10.2, 11.3)], 9) if t < SLIDE1 else speak(t, 'flat', [(12.15, 12.85)]) if t < 12.95 else 'o')
        if SLIDE1 < t < SLIDE1 + .3: d['dy'] = 0
    elif t < 21.4:
        ey = 'shock' if t < 13.9 else 'closed' if t < 14.35 else 'open' if t < 15.15 else 'closed' if t < 15.85 else 'squint'
        d.update(x=1210, side=True, rot=-math.pi / 2, px=XP, py=GY - 36, hands=((.35, .5), (.3, .55)), ey=ey, mt='o' if t < 15.15 else 'frown' if t < 15.85 else 'flat')
    elif t < 22.0:
        u = back((t - 21.4) / .6) if t < 21.9 else 1; d.update(x=XP, side=True, rot=-math.pi / 2 * (1 - u), px=XP, py=lerp(GY - 36, GY, u), hands=((.1, .62), (.05, .65)), ey='happy', mt=speak(t, 'smirk', [(21.45, 22.0)]))
    else:
        u = ease((t - 22.0) / .5); w = 1 if t > 22.9 else 0
        d.update(x=XP, dy=-16 * u, hands=((lerp(-.15, -.66, u), lerp(.72, .3, u)), (lerp(.15, .66, u), lerp(.72, .3, u))), legs=8 + 14 * math.sin(t * 19) * u, cr=.08 * u,
                 tilt=.06 * math.sin(t * 9) * u, ey='happy' if t < 22.3 else 'shock', mt=speak(t, 'smirk', [(22.0, 22.4)]) if t < 22.5 else speak(t, 'shout', [(22.95, 24.2)], 9) if w else 'o', lk=(-.3, .2), br=-.8 * u)
    return d
def dad(c, t):
    d = dad_state(t); c.save()
    if d['rot']: c.translate(d['px'], d['py']); c.rotate(d['rot']); c.translate(-d['x'], -GY)
    flipx(c, d['x'], d['flip'])
    kw = dict(side=d['side'], lean=d['lean'], cr=d['cr'], tilt=d['tilt'] + .015 * math.sin(t * 2), step=d['step'], stride=d['st'], hands=d['hands'], legs=d['legs'])
    y = GY + d['dy']; put(c, DAD, d['x'], y - 9, DS, shadow=not d['rot'], hd=dict(eyes=blink(t, d['ey']), mth=d['mt'], look=d['lk'], brow=d['br']), **kw)
    skates(c, DAD, d['x'], y, DS, d['side'], d['legs'], d['step'], d['st'])
    if t > 21.4:                                                        # snow left on his head
        hy = y - 9 - DS * (DAD['leg'] * (1 - d['cr']) + DAD['tor'] + DAD['R'] * 1.7); shape(c, blob(d['x'] + 6, hy, 46, 8, 9, 1.3, .55), 'paper', 6, 1070)
    c.restore()

# ------------------------------------------------------------ snow: mound over Dad, avalanche, snowball
def mound_h(x, t):
    g = ease((t - AV - .25) / .45) * (1 - .35 * ease((t - 21.5) / .5)); u = (x - (XP - 85)) / 175
    return 0 if abs(u) >= 1 or g <= 0 else g * 140 * math.cos(u * math.pi / 2) ** .7
def head_h(x):
    u = (x - (XP - 343)) / 84; return 0 if abs(u) >= 1 else 118 * math.sqrt(1 - u * u)
def mound(c, t):
    if t < AV + .25: return
    P = [(x, GY + 24 - mound_h(x, t)) for x in range(XP - 262, XP + 92, 12)]; shape(c, P + [(XP + 90, GY + 26), (XP - 260, GY + 26)], 'paper', 8, 1080, [(XP - 40, GY - 200), (XP + 120, GY - 200), (XP + 120, GY + 40), (XP - 20, GY + 40)], .12)
    if t > AV + .6: shape(c, blob(XP + 140, GY - 10, 70, 4, 9, 1.5, .5), 'paper', 7, 1081)
AVL = []
_r = random.Random(8)
for i, (ay, h, hw) in enumerate(TIERS):
    for k in range(9): AVL.append((AV + .07 * i + _r.uniform(0, .12), TREE + _r.uniform(-hw * .7, hw * .7), ay + h * .45, _r.uniform(XP - 250, XP + 80), _r.uniform(GY - 120, GY - 30), _r.uniform(18, 34), k))
def avalanche(c, t):
    for t0, x0, y0, x1, y1, r, k in AVL:
        u = (t - t0) / .5
        if 0 < u < 1: shape(c, blob(lerp(x0, x1, u), lerp(y0, y1, u * u) - 90 * math.sin(math.pi * u) * (x0 - x1) / 400, r, k, 8), 'paper', 5, 1085 + k)
BALL = [(15.2, XP - 40), (16.05, XP - 520), (17.8, MOMX + 40)]
def ball_pos(t):
    if t < 14.7: return SNX + 3 * math.sin(t * 30) * (t > 14.35), TB - 380, 0
    if t < 15.2:
        u = (t - 14.7) / .5; x = lerp(SNX, XP - 40, u); y1 = GY - RB - mound_h(XP - 40, 15.2) * .95 + 10; return x, lerp(TB - 380, y1, u) - 160 * math.sin(math.pi * u), (x - SNX) / RB
    if t < 17.8:
        x = lin(t, BALL); s = max(mound_h(x, t) - 10, head_h(x), 0); return x, GY - RB - s * .95 + 6, (x - SNX) / RB
    return None
def snowball(c, t):
    b = ball_pos(t)
    if b: snow_head(c, *b)
POOF = 17.8
def poof(c, t):
    if t < POOF: return
    u = (t - POOF) / .8
    if u < 1:
        for k in range(14):
            r = random.Random(k + 90); a = r.uniform(-3.1, 0); d = 60 + 220 * ease(u) * r.uniform(.6, 1.2)
            c.arc(MOMX + 40 + d * math.cos(a), GY - 130 + d * math.sin(a) + 60 * u * u, r.uniform(28, 56) * (1 - .5 * u), 0, 7); c.set_source_rgba(*C['paper'], .9 * (1 - u)); c.fill()
    shape(c, blob(MOMX + 70, GY - 6, 64, 12, 9, 1.6, .5), 'paper', 7, 1090)                     # what's left of the snowball

# ------------------------------------------------------------ Mom + cat
def mom(c, t):
    hands = ((-.15, .72), (.32, .1)); ey, mt, lk, br = 'open', 'flat', (.85, 0), 0
    if 2.9 < t < 3.7: ey, mt, br = 'squint', speak(t, 'flat', [(2.95, 3.6)]), .6
    elif 3.7 < t < 17.4: ey, br = 'squint', .4; hands = ((-.15, .72), (.22, -.2)) if 6.4 < t < 7.4 else hands
    elif 17.4 < t < POOF: ey, mt, br = 'shock', 'o', -.6
    elif POOF < t < 18.6: ey = 'closed'
    elif t >= 18.6: ey, br = 'squint', .7; hands = ((-.15, .72), (.22, -.2)) if t < 19.6 else hands
    put(c, MOM, MOMX, GY - 9, MS, hands=hands, tilt=.02 * math.sin(t * 2), hd=dict(eyes=blink(t, ey, 7), mth=mt, look=lk, brow=br))
    skates(c, MOM, MOMX, GY, MS)
    hx, hy = hand_w(MOM, MOMX, GY - 9, MS, hands, False, 1); mug(c, hx, hy - 16, True, t)
    if t > POOF:                                                        # snowed on
        top = GY - 9 - MS * (MOM['leg'] + MOM['tor'] + MOM['neck'] + MOM['R'] * 2.6)
        shape(c, blob(MOMX - 2, top + 10, 62, 21, 9, 1.2, .62), 'paper', 7, 1095)
        for e, k in ((-1, 0), (1, 1)): shape(c, blob(MOMX + e * 58, GY - 9 - MS * (MOM['leg'] + MOM['tor']) + 6, 30, 22 + k, 8, 1.3, .6), 'paper', 5, 1096 + k)
        shape(c, blob(hx + 2, hy - 44, 16, 24, 7), 'paper', 4, 1098)
def cat(c, t):
    x, y = 40, 990; c.save(); c.translate(x, y); shape(c, blob(0, -24, 44, 5, 9, 1.15, .55), 'orange', 7, 1100); brush(c, (42, -8), (66, 20), 9, 1101, .2, 'orange')
    ey = 'shock' if POOF < t < 19.2 else 'open' if t > 19.2 else 'closed'
    c.translate(-42, -32 - (12 if ey == 'shock' else 0)); cat_head(c, t, .85, ey, (.8, .1))
    if t > POOF: shape(c, blob(0, -30, 24, 26, 7, 1.3, .6), 'paper', 4, 1102)
    c.restore()

# ------------------------------------------------------------ the kid
KXK = [(0, 520), (17.0, 520), (17.45, 640), (18.3, 820), (19.3, 1320), (20.3, 1800), (22.0, 1800)]
def kid_x(t):
    if t < 22.0: return spline(t, KXK)
    return 1620 + 180 * math.cos((t - 22.0) * 1.5)
def kid_y(t): return key(t, [(17.0, GY), (17.45, FRONT)])
def kid_state(t):
    x = kid_x(t); y = kid_y(t); d = dict(x=x, y=y, side=False, flip=False, st=0, step=0, lean=0, legs=0, tilt=0, hands=((-.62, -.32), (.62, -.32)), ey='open', mt='frown', lk=(.8, 0), br=0)
    wob = 9 + 9 * math.sin(t * 17)
    if t < 1.45: d.update(legs=wob, tilt=.05 * math.sin(t * 15), ey='shock', mt=speak(t, 'shout', [(.05, 1.35)], 9), lk=(.6, 0), br=-.7)
    elif t < 2.9: d.update(legs=wob * .6, ey='squint', mt='frown', lk=(.8, 0), br=.5)
    elif t < 3.7: d.update(legs=wob * .5, ey='open', mt='smirk', lk=(-.85, 0))
    elif t < 4.7: d.update(legs=wob * .5, ey='shock', mt='o', lk=(.9, 0), br=-.5)
    elif t < 6.3: d.update(legs=wob * .5, ey='closed' if t < 5.0 else 'squint', mt='flat', lk=(.9, .1))
    elif t < 16.2: d.update(legs=wob * .5, ey='shock' if 8.4 < t < 9.0 else 'open', mt='o' if 8.4 < t < 9.0 else 'flat', lk=(.9, 0))
    elif t < 17.0: d.update(legs=wob, hands=((-.5, -.62), (.5, -.62)), ey='shock', mt=speak(t, 'shout', [(16.6, 17.0)], 9), lk=(.9, 0), br=-.8)
    elif t < 18.3: d.update(side=True, lean=.06, hands=((.55, -.1), (.5, -.15)), ey='shock' if t < 17.85 else 'open', mt='o', st=12, step=(t - 17) * 2)
    elif t < 20.3: d.update(side=True, lean=.15, hands=((.6, -.3), (-.4, .0)), ey='happy', mt=speak(t, 'shout', [(18.35, 19.3)], 9) if t < 19.3 else 'smirk', st=20, step=(t - 17) * 3)
    elif t < 22.0:
        u = ease((t - 21.4) / .5); d.update(hands=((-.15, .72), (.55, -.1)), ey='happy' if t < 20.4 else 'open', mt=speak(t, 'smirk', [(20.45, 21.25)]), lk=(lerp(-.7, .6, u), lerp(.1, -.7, u)))
    else:
        v = -math.sin((t - 22.0) * 1.5); d.update(side=True, flip=v < 0, lean=.12, hands=((.6, -.3), (-.4, .0)), ey='happy', mt='smirk', st=18, step=t * 3)
    return d
def son(c, t):
    d = kid_state(t); c.save(); flipx(c, d['x'], d['flip'])
    kw = dict(side=d['side'], lean=d['lean'], tilt=d['tilt'] + .02 * math.sin(t * 2.6), step=d['step'], stride=d['st'], hands=d['hands'], legs=d['legs'])
    put(c, SON, d['x'], d['y'] - 8, KS, hd=dict(eyes=blink(t, d['ey'], 44), mth=d['mt'], look=d['lk'], brow=d['br']), **kw)
    skates(c, SON, d['x'], d['y'], KS, d['side'], d['legs'], d['step'], d['st']); c.restore()
def spray(c, t):
    if t < 20.0: return
    for k in range(16):
        r = random.Random(k + 200); u = clamp((t - 20.0 - .015 * k) / .45)
        if u <= 0: continue
        x = 1830 + 220 * u * r.uniform(.4, 1.2); y = FRONT - 30 - 120 * math.sin(math.pi * min(u, 1) * .9) * r.uniform(.5, 1.2) + 30 * u
        c.arc(x, min(y, FRONT + 10), r.uniform(5, 11), 0, 7); c.set_source_rgba(*C['paper'], 1); c.fill()
def trails(c, t):
    if t > SLIDE0: trail(c, [(lerp(1250, XP, q / 30), GY - 4 + 2 * math.sin(q)) for q in range(int(30 * clamp((t - SLIDE0) / (SLIDE1 - SLIDE0))) + 1)], 9, .35)
    if t > 17.0: trail(c, [(kid_x(q), kid_y(q) + 6) for q in np.arange(17.0, min(t, 22.0), .05)], 5, .45)

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 560), (1.5, 590), (2.9, 640), (4.0, 900), (4.8, 1110), (6.2, 1180), (8.6, 1200), (9.8, 1230), (11.6, 1790), (12.9, 1860), (13.5, 1960), (14.6, 1970), (15.3, 1830),
        (16.1, 1400), (17.0, 760), (17.9, 560), (18.6, 760), (19.4, 1280), (20.3, 1790), (21.5, 1860), (22.5, 1880), (24.6, 1880)]
CAMZ = [(0, 1.12), (1.5, 1.14), (2.9, 1.1), (4.8, 1.12), (6.2, 1.2), (8.6, 1.22), (9.8, 1.12), (11.6, 1.04), (12.9, 1.08), (13.5, .96), (14.6, .96), (15.3, 1.0), (16.1, 1.04),
        (17.0, 1.06), (17.9, 1.1), (18.6, 1.12), (19.4, 1.08), (20.3, 1.14), (21.5, 1.16), (22.5, 1.16), (24.6, 1.12)]
SUBS = [(0, 1.4, '"I CAN\'T!!"', 140), (1.5, 2.8, '"Watch me. I was a PRO."', 96), (2.9, 3.65, '"...in 1998."', 74), (3.8, 4.65, 'WHOA WHOA WHOA!', 120), (4.7, 5.2, 'BONK.', 108),
        (5.3, 6.1, '"...I meant that."', 86), (7.0, 8.3, '"...easy... easy..."', 76), (8.4, 9.0, 'RRRIP!', 136), (9.3, 10.0, '"ONE BIG PUSH!"', 132), (10.15, 11.45, '"NOT LIKE THIS!!"', 124),
        (11.55, 12.1, 'THUD.', 108), (12.15, 12.9, '"...I\'m okay."', 66), (12.95, 13.4, 'tink.', 64), (13.45, 14.3, 'WHUMP!!', 156), (15.2, 16.0, 'BUMP BUMP BUMP!', 112),
        (16.5, 17.3, '"AAAH!!"', 140), (17.8, 18.3, 'POOF!', 130), (18.35, 19.35, '"I\'M SKATING!!"', 128), (20.45, 21.3, '"Like this, Dad?"', 92), (21.45, 22.35, '"...I taught you that."', 84),
        (22.95, 24.6, '"I CAN\'T!!"', 150)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60; vis = lambda a, b: b > cx - hw and a < cx + hw
    q = .9 * math.exp(-max(0, t - AV) * 3) * (t > AV) + .5 * math.exp(-max(0, t - SLIDE1) * 8) * (t > SLIDE1) + .4 * math.exp(-max(0, t - 4.7) * 9) * (t > 4.7) + .5 * math.exp(-max(0, t - POOF) * 8) * (t > POOF)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1)
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    sky(c, t, cx); bulbs(c, t)
    if vis(-380, 300): hut(c, t); cat(c, t)
    boards(c, -900, 2060)
    if vis(1980, 3000): snowbank(c); snowman(c, t)
    if vis(1900, 2500): tree(c, t)
    ice(c, cx, hw); trails(c, t)
    if vis(100, 500): mom(c, t)
    dad(c, t); mound(c, t); avalanche(c, t); snowball(c, t); poof(c, t)
    son(c, t); spray(c, t)
    c.restore()
    for x, k in ((-300, 0), (700, 1), (1500, 0), (2300, 1), (3000, 0)):    # foreground silhouettes slide faster than the rink
        px = 540 + (x - cx * 1.45) * z + 300
        if -300 < px < 1400:
            if k == 0: brush(c, (px, 1930), (px, 1640), 30, 1110 + x, 0, 'ink', .9); c.arc(px, 1630, 40, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
            else:
                for j, (dx, r) in enumerate(((-120, 110), (40, 140), (170, 100))): c.arc(px + dx, 1860 - r * .4, r, 0, 7); c.set_source_rgb(*C['ink']); c.fill()
                for j, (dx, r) in enumerate(((-120, 110), (40, 140), (170, 100))): flat(c, [(px + dx - r * .8, 1860 - r * 1.1), (px + dx, 1860 - r * 1.42), (px + dx + r * .8, 1860 - r * 1.1), (px + dx + r * .4, 1860 - r * 1.2), (px + dx - r * .4, 1860 - r * 1.2)], 'paper', .8)
    for k in range(60):                                                 # falling snow over everything
        r = random.Random(k + 300); x = (r.uniform(0, 1300) - cx * .35 * z * r.uniform(.6, 1.2) + 15 * math.sin(t + k)) % 1300 - 110; y = (r.uniform(0, 2000) + t * 70 * r.uniform(.6, 1.3)) % 2000 - 40
        c.arc(x, y, r.uniform(3, 8), 0, 7); c.set_source_rgba(*C['paper'], .8); c.fill()
    for a, b, st, sz in SUBS:
        if a <= t < b: sub(c, st, 1450, sz, clamp((t - a) / .16) * .6 + .4)
    grain(s, 0); return s
if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in sys.argv[2:]: render(int(float(f) * FPS)).write_to_png(f'out/f{float(f):05.2f}.png')
    elif sys.argv[1] == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE)
        for f in range(int(sys.argv[3]), int(sys.argv[4])): p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
    else:
        n = 4; st = -(-N // n); ps = [subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_i{i}.mp4', str(i * st), str(min(N, (i + 1) * st))]) for i in range(n)]
        [p.wait() for p in ps]; open('out/_i.txt', 'w').writelines(f"file '_i{i}.mp4'\n" for i in range(n))
        subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_i.txt -c copy out/_silent.mp4'.split(), check=True)
        subprocess.run(f'ffmpeg -v error -y -i out/_silent.mp4 -i out/{NAME}_audio.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {sys.argv[2]}'.split(), check=True)
