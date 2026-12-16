"""THE MODEL FILE for the INK one-shot style (approved by Ashish 16 Dec 2026). "HIS WHISPER IN THE LIBRARY" (ink_whisper).
ONE continuous take (no cuts). Small characters in a big library; the camera follows the sound.
Everything is a function of time, so whatever falls stays fallen. Screen sides never swap: door = left, librarian = right."""
import sys, subprocess, os
from ink import *
import ink
NAME = 'ink_whisper'; FPS = 24; T = 25.4; N = int(T * FPS)
WALL = 1180; GY = 1275                                     # wall/floor line, feet line
V1, V2 = (5.05, 950, 820), (15.35, 470, 700)               # sound waves: start time, x, speed
CASES = [(1330, 16.75, 50), (1560, 17.15, 46), (1790, 17.5, 42)]   # x, topple time, final angle
DX = 2130; LX = 2310

def key(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, ease((t - a) / (b - a)))
    return ks[-1][1]
def pick(t, ks):
    r = ks[0][1]
    for a, v in ks:
        if t >= a: r = v
    return r
def since(t, x, wv): return t - wv[0] - abs(x - wv[1]) / wv[2]
def gust(t, x):
    """(lean, shiver) of something at x: pushed to the right by each passing wave, then springs back"""
    o = sh = 0
    for wv, a in ((V1, 1.0), (V2, 1.25)):
        e = since(t, x, wv)
        if e > 0 and x >= wv[1] - 450:
            o += a * min(1, e / .12) * math.exp(-e * 1.5) * (math.cos(e * 5) * .7 + .3); sh += a * math.exp(-e * 1.7)
    return o, sh

# ------------------------------------------------------------ set
def tall_window(c, x, t):
    y0, w_, h_ = 330, 230, 640
    P = [(x - 30, y0 + h_ + 30), (x - 30, y0 + 70), (x + w_ * .22, y0 - 60), (x + w_ * .78, y0 - 60), (x + w_ + 30, y0 + 70), (x + w_ + 30, y0 + h_ + 30)]; shape(c, P, 'paper', 11, int(x))
    q = [(x, y0 + h_), (x, y0 + 84), (x + w_ * .28, y0 - 26), (x + w_ * .72, y0 - 26), (x + w_, y0 + 84), (x + w_, y0 + h_)]; shape(c, q, 'teal', 8, int(x) + 1)
    c.save(); path(c, q); c.clip(); flat(c, [(x, y0 + h_), (x, y0 + h_ * .8), (x + w_ * .4, y0 + h_ * .68), (x + w_, y0 + h_ * .84), (x + w_, y0 + h_)], 'paper')
    for k in range(16):
        r = random.Random(k + int(x)); c.arc(x + (r.random() * w_ + 14 * math.sin(t * 1.1 + k)) % w_, y0 - 30 + (r.random() * 680 + t * 70 * r.uniform(.6, 1.2)) % 680, r.uniform(4, 8), 0, 7); c.set_source_rgb(*C['paper']); c.fill()
    c.restore(); brush(c, (x + w_ / 2, y0 - 26), (x + w_ / 2, y0 + h_), 11, 3, 0, 'ink', .8)
    for yy in (y0 + 190, y0 + 410): brush(c, (x, yy), (x + w_, yy), 11, 4, 0, 'ink', .8)

def wall_shelf(c, x, w_, t, seed):
    """built-in shelf, books rattle when the wave passes and some drop out (they land in fallen())"""
    top = 250; box(c, x, top, w_, WALL - top, 'ink', 12, seed); r = random.Random(seed); n = 7; rh = (WALL - top) / n; _, sh = gust(t, x + w_ / 2)
    for j in range(n):
        y1 = top + (j + 1) * rh - 14; bx = x + 16
        while bx < x + w_ - 46:
            bw = r.uniform(22, 40); bh = rh * r.uniform(.56, .82); col = r.choice(('teal', 'brick', 'paper', 'orange', 'brick', 'teal', 'yellow')); q = r.random(); e1, e2 = since(t, bx, V1), since(t, bx, V2)
            if not ((q < .10 and e1 > 0) or (q < .34 and e2 > 0)):
                dy = min(1, sh) * 9 * abs(math.sin(t * 34 + bx)); a = min(1, sh) * 5 * math.sin(t * 30 + bx * 2)
                shape(c, [(bx + a, y1 - bh - dy), (bx + bw + a, y1 - bh - dy + 3), (bx + bw, y1 - dy), (bx, y1 - dy)], col, 4.5, int(bx) + j * 997)
            bx += bw + 2
        flat(c, [(x + 5, y1), (x + w_ - 5, y1), (x + w_ - 5, y1 + 11), (x + 5, y1 + 11)], 'brick')

def lamp(c, x, t, dark):
    o, _ = gust(t, x); a = -.30 * o + .012 * math.sin(t * 1.3 + x); c.save(); c.translate(x, -200); c.rotate(a * .6); brush(c, (0, 0), (0, 560), 7, int(x), 0, 'ink', .9)
    on = t < 23.0 + (x + 200) / 5500
    if on: flat(c, [(-70, 640), (70, 640), (330, 1480), (-330, 1480)], 'yellow', .10)
    shape(c, [(-26, 556), (26, 556), (84, 640), (-84, 640)], 'orange', 9, int(x) + 5, [(10, 500), (120, 500), (120, 700), (10, 700)]); flat(c, [(-30, 644), (30, 644), (18, 668), (-18, 668)], 'yellow' if on else 'ink'); c.restore()

def door(c, t):
    o = key(t, [(13.7, 0), (14.1, 1), (15.0, 1), (15.45, .0)]); x, w_, h_ = 60, 210, 480; box(c, x - 24, WALL - h_ - 24, w_ + 48, h_ + 24, 'paper', 11, 31); box(c, x, WALL - h_, w_, h_, 'ink', 8, 32)
    if o > .02: flat(c, [(x, WALL), (x + w_, WALL), (x + w_ + 260 * o, 1640), (x + 40, 1640)], 'yellow', .35 * o); flat(c, [(x, WALL - h_), (x + w_, WALL - h_), (x + w_, WALL), (x, WALL)], 'yellow', .8 * o)
    e = x + w_ * (1 - .72 * o); sk = 46 * o; shape(c, [(x, WALL - h_), (e, WALL - h_ + sk * -.4), (e, WALL + sk * .6), (x, WALL)], 'orange', 10, 33); c.arc(e - 24 * (1 - .6 * o), WALL - h_ * .47, 9, 0, 7); c.set_source_rgb(*C['yellow']); c.fill()
    box(c, x - 10, 560, 230, 84, 'paper', 9, 34); words(c, 'QUIET', x + 105, 620, 56, 'brick')

def words(c, s, x, y, z, col): c.select_font_face('Lilita One'); c.set_font_size(z); e = c.text_extents(s); c.move_to(x - e.x_advance / 2, y); c.set_source_rgb(*C[col]); c.show_text(s)

def case_angle(t, i):
    x, t0, a = CASES[i]; u = (t - t0) / .62
    if u <= 0: return .012 * gust(t, x)[0] * 3
    if u < 1: return math.radians(a) * u ** 2.3
    e = (u - 1) * .62; return math.radians(a) * (1 - .05 * math.exp(-e * 7) * abs(math.sin(e * 16)))

def free_case(c, i, t):
    x, t0, _ = CASES[i]; w_, h_ = 124, 590; a = case_angle(t, i); px = x + w_; c.save(); c.translate(px, GY - 18); c.rotate(a); box(c, -w_, -h_, w_, h_, 'ink', 11, 60 + i); r = random.Random(i + 5)
    for j in range(5):
        y1 = -h_ + (j + 1) * h_ / 5 - 12; bx = -w_ + 12
        while bx < -38:
            bw = r.uniform(18, 30); bh = 100 * r.uniform(.6, .85); col = r.choice(('teal', 'brick', 'paper', 'orange', 'yellow')); q = r.random()
            if not (q < .6 and t > t0 + .25 + .4 * q): shape(c, [(bx, y1 - bh), (bx + bw, y1 - bh), (bx + bw, y1), (bx, y1)], col, 4.5, int(bx * 3) + j * 31 + i * 777)
            bx += bw + 2
        flat(c, [(-w_ + 5, y1), (-5, y1), (-5, y1 + 10), (-w_ + 5, y1 + 10)], 'brick')
    c.restore()

def table(c, t):
    for x in (1045, 1215): shape(c, [(x, 1130), (x + 18, 1130), (x + 13, GY - 8), (x + 5, GY - 8)], 'ink', 6, x)
    shape(c, [(1015, 1104), (1262, 1104), (1275, 1136), (1002, 1136)], 'brick', 9, 41); box(c, 1180, 1064, 62, 18, 'teal', 5, 42); box(c, 1172, 1084, 72, 18, 'yellow', 5, 43)
    if t < 3.5: shape(c, [(1032, 1090), (1084, 1086), (1086, 1102), (1034, 1104)], 'orange', 5, 44)

def cat(c, t, x=1130, y=1104):
    o, sh = gust(t, x); up = max(key(t, [(5.2, 0), (5.35, 1), (8, 1), (9.4, 0)]), key(t, [(16.1, 0), (16.3, 1)])); br = 2.5 * math.sin(t * 2.2) * (1 - up); c.save(); c.translate(x, y); hop = -60 * max(0, math.sin(clamp((t - 5.3) / .45) * math.pi)) - 70 * max(0, math.sin(clamp((t - 16.25) / .5) * math.pi)); c.translate(0, hop); c.scale(.92, .92)
    tl = math.sin(t * 2) * 8; line(c, [(-44, -14), (-78, -20 - 40 * up + tl), (-70, -44 - 60 * up)], 17, 51, 'ink', .7)
    shape(c, [(-50, 0), (-56, -26 - br - 8 * up), (-20, -50 - br - 34 * up), (26, -42 - br - 20 * up), (48, 0)], 'orange', 6, 52); sp = [(-40, -40), (-20, -62), (-4, -52), (12, -70), (24, -50)]
    if up > .5: line(c, [(a, b - 26) for a, b in sp], 7, 55)
    c.translate(44, -26 - 34 * up); shape(c, [(-28, -10), (-26, -40), (-10, -26), (10, -26), (26, -40), (28, -10), (14, 16), (-14, 16)], 'orange', 6, 53)
    if up > .5:
        for e in (-1, 1): eye(c, 11 * e, -6, 8, 'shock', e, 3.5, (0, 0), 54 + e)
    else:
        for e in (-1, 1): brush(c, (11 * e - 7, -5), (11 * e + 7, -5), 4.5, 56 + e)
    c.restore()

def desk(c, t):
    box(c, DX, 1060, 400, GY - 1060, 'teal', 12, 45); flat(c, [(DX + 230, 1066), (DX + 394, 1066), (DX + 394, GY - 6), (DX + 270, GY - 6)], 'ink', .22); box(c, DX - 22, 1036, 444, 30, 'brick', 10, 46); box(c, DX + 92, 1106, 216, 92, 'paper', 9, 47); words(c, 'SHHH!', DX + 200, 1174, 62, 'brick')
    g = key(t, [(18.75, 0), (18.8, 1), (19.3, 0)]); shape(c, [(DX + 24, 1034), (DX + 34, 1004 - 3 * g), (DX + 62, 1004 - 3 * g), (DX + 72, 1034)], 'yellow', 7, 48)
    j = 10 * min(1, gust(t, DX)[1]) * abs(math.sin(t * 31))
    for k, col in enumerate(('orange', 'paper', 'teal')): box(c, DX + 318 + 5 * (k % 2), 1012 - 22 * k - j * k, 84, 21, col, 5, 49 + k)

def flying(t, x0, y0, e, sd, heavy):
    """where a blown-off sheet / book is e seconds after launch; ends at rest on the floor"""
    r = random.Random(sd); D = r.uniform(.55, .85) + (WALL - y0) / 1500 if heavy else r.uniform(2.0, 3.6); dx = r.uniform(30, 150) if heavy else r.uniform(120, 520); fl = GY + r.uniform(-60, 150); up = r.uniform(10, 60) if heavy else r.uniform(220, 520); u = clamp(e / D)
    x = x0 + dx * (1 - (1 - u) ** 2) + (0 if heavy else 46 * math.sin(e * 4 + sd) * (1 - u)); y = lerp(y0, fl, u ** (2 if heavy else 1.5)) - up * 4 * u * (1 - u) * (1 if not heavy else .5)
    return x, y, u, r.uniform(-.5, .5) + (1 - u) * r.uniform(-7, 7)
def sheet(c, x, y, a, u, sd, t, q=21):
    f = lerp(.35 + .65 * abs(math.cos(t * 5 + sd)), .34, u ** 4); c.save(); c.translate(x, y); c.scale(1, 1 if u < .98 else 1); c.rotate(a * (1 - u ** 5) + (.15 * (sd % 5 - 2)) * u ** 5); shape(c, [(-q, -q * 1.25 * f), (q, -q * 1.2 * f), (q * 1.1, q * 1.25 * f), (-q * .95, q * 1.2 * f)], 'paper', 5, sd); c.restore()
def floor_stuff(c, t, air):
    """air=False: things already lying on the floor (behind the cast); air=True: things still flying"""
    for k in range(26):
        r = random.Random(900 + k); wv = V1 if k < 15 else V2; x0 = r.uniform(1020, 1250) if k < 9 else r.uniform(1250, 2450); y0 = 1090 if k < 9 else r.uniform(500, 1050); e = since(t, x0, wv)
        if e <= 0:
            if k < 9 and not air: sheet(c, x0, 1094 - 3 * (k % 3), 0, 1, k, 0, 20)
            continue
        x, y, u, a = flying(t, x0, y0, e, 900 + k, False)
        if (u < 1) == air: sheet(c, x, y, a, u, k, t)
    for k in range(48):
        r = random.Random(300 + k); wv = V1 if k < 9 else V2; x0 = r.uniform(960, 2450) if k < 9 else (r.uniform(1080, 2450) if k < 30 else r.uniform(1480, 2060)); y0 = r.uniform(330, 980); e = since(t, x0, wv) - (.5 if k >= 30 else r.uniform(0, .3))
        if e <= 0: continue
        x, y, u, a = flying(t, x0, y0, e, 300 + k, True)
        if (u < 1) != air: continue
        c.save(); c.translate(x, y); c.rotate(a if u < 1 else .12 * (k % 5 - 2)); h = 13 if u >= 1 else 22; shape(c, [(-30, -h), (30, -h), (32, h), (-28, h)], ('teal', 'brick', 'orange', 'yellow', 'navy')[k % 5], 5, 700 + k); brush(c, (-24, h - 6), (28, h - 6), 5, 5, 0, 'paper', .9); c.restore()
def hero_sheet(c, t):
    """the paper that leads the eye (and the camera) back to the boy"""
    if not 8.9 < t: return
    u = clamp((t - 8.9) / 2.2); x = lerp(2240, 1000, ease(u) * .5 + u * .5); y = lerp(980, GY + 22, u ** 2.2) - 170 * math.sin(u * math.pi) + 40 * math.sin(u * 13) * (1 - u); sheet(c, x, y, .5 * math.sin(t * 4.5), u, 7, t, 27)

def rings(c, t):
    for wv, y, rng, col in ((V1, 1010, 1700, 'yellow'), (V2, 990, 2000, 'orange')):
        for k in range(5):
            r = (t - wv[0] - k * .13) * wv[2]
            if not 150 < r < rng: continue
            al = (1 - r / rng) ** .6 * (1 - .15 * k); p = [(wv[1] + r * math.cos(a), y + r * .62 * math.sin(a)) for a in [(-.62 + 1.24 * i / 14) for i in range(15)]]
            o, q = [], []                                       # one clean crescent (fat middle, pointed ends)
            for i, (px, py) in enumerate(p):
                a = -.62 + 1.24 * i / 14; h = 11 * math.sin(i / 14 * math.pi) * al; o.append((px + h * math.cos(a), py + h * math.sin(a))); q.append((px - h * math.cos(a), py - h * math.sin(a)))
            flat(c, o + q[::-1], col, .9 * al)

# ------------------------------------------------------------ cast
def put(c, ch, x, y, s, **kw):
    f = lambda q: body(q, ch, x, y, s, w=9.5, **kw); cast(c, f, x, y, .8, .3, .38); f(c)

def mom(c, t):
    x = key(t, [(-1, 300), (2.9, 735)]); mv = 1 if t < 2.75 else 0; g, sh = gust(t, x); br = .012 * math.sin(t * 2.1)
    fing = key(t, [(0, 1), (2.6, 1), (3.1, 0), (10.6, 0), (11, .8), (12.5, .8), (13, 0)]); d = key(t, [(10.5, 0), (11.0, 1), (12.6, 1), (13.2, 0)])
    ey = pick(t, [(0, 'open'), (4.3, 'shock'), (8.2, 'squint'), (10.7, 'open'), (13.0, 'happy'), (13.8, 'open'), (15.4, 'shock')]); mt = pick(t, [(0, 'smirk'), (4.4, 'teeth'), (8.2, 'flat'), (10.8, 'o'), (12.6, 'smirk'), (15.4, 'teeth')])
    if 10.8 < t < 12.5: mt = 'o' if int(t * 7) % 2 else 'flat'
    if int(t * 24 + 40) % 74 < 3 and ey == 'open': ey = 'closed'
    put(c, MOM, x, GY, .66, lean=.13 * d - .16 * g * (1 if t < 12 else -1) + br, tilt=.07 * d - .1 * g * (1 if t < 12 else -1) + br, step=t * 6.5, stride=34 * mv * clamp((2.85 - t) * 4), cr=.1 * d,
        hands=((-.12, .84), (lerp(.12, -.2, fing), lerp(.84, -.36, fing))) if sh < .25 or t < 4 else ((-.3, .4), (-.06, -.2)), hd=dict(eyes=ey, mth=mt, look=(key(t, [(0, .35), (10.4, .35), (10.8, .4), (13.5, .4), (14.2, -.45), (15.4, -.45)]), key(t, [(0, .2), (9, 0), (10.8, .45), (13.4, .1)])), brow=key(t, [(0, 0), (4.2, 0), (4.5, -.8), (8.1, -.5), (8.4, .6), (10.6, -.2)])))

def book_prop(c, h):
    c.translate(6, h * .36); shape(c, [(-62, -44), (0, -34), (0, 46), (-62, 36)], 'orange', 7, 801); shape(c, [(0, -34), (62, -44), (62, 36), (0, 46)], 'orange', 7, 802); flat(c, [(-40, 16), (-36, -12), (-16, -18), (-12, 2), (-24, 18)], 'teal'); words(c, 'DINO', 32, 12, 24, 'paper')

def son(c, t):
    if t < 18.9: x = key(t, [(-1, 470), (2.9, 925)]); mv = clamp((2.85 - t) * 4); v = 'side' if t < 2.9 else 'front'
    else: x = key(t, [(18.9, 1560), (20.45, 2035)]); mv = clamp((20.4 - t) * 4); v = 'side'
    inh = key(t, [(3.95, 0), (4.95, 1), (5.08, 0)]); sht = 5.05 <= t < 7.6; g, sh = gust(t, x) if t > 15 else (0, 0); d = key(t, [(10.5, 0), (10.9, 1), (14, 1), (14.3, 0)]); grab = key(t, [(3.0, 0), (3.5, 1), (15.4, 1), (15.6, 0)])
    nod = .09 * math.sin((t - 12.1) * 13) if 12.1 < t < 12.75 else 0
    ey = pick(t, [(0, 'open'), (3.0, 'shock'), (4.0, 'closed'), (5.05, 'happy'), (7.6, 'open'), (12.5, 'happy'), (13.8, 'open'), (15.4, 'shock'), (18.9, 'open')]); mt = pick(t, [(0, 'flat'), (3.0, 'o'), (4.95, 'shout'), (7.6, 'smirk'), (8.4, 'flat'), (11.6, 'smirk'), (12.85, 'o'), (13.3, 'smirk'), (14.2, 'flat'), (15.4, 'o'), (19, 'flat'), (20.7, 'o'), (21.5, 'smirk')])
    if sht and int(t * 8) % 4 == 3: mt = 'o'
    if 3.2 < t < 3.9 and int(t * 8) % 2: mt = 'flat'
    if ey == 'open' and int(t * 24 + 30) % 80 < 3: ey = 'closed'
    sz = .64; b = 1.2 * math.sin(t * 22) if sht else 0
    h = ((lerp(-.1, .10, grab), lerp(.84, .42, grab)), (lerp(.1, -.10, grab), lerp(.84, .42, grab)))
    if 13.9 < t < 15.6 or t > 15.6: h = h if t < 15.5 else ((-.1, .8), (.1, .8))
    if t > 20.5: h = ((.1, .6), (.12, .6))
    put(c, SON, x, GY + 12, sz, side=v == 'side', lean=-.12 * inh + .10 * (1 if sht else 0) * math.exp(-(t - 5.05)) + .14 * g, tilt=-.14 * inh - .10 * d + nod + .01 * math.sin(t * 2.4) + b * .01, step=t * (8 if t < 5 else 13), stride=30 * mv, sq=-.05 * inh + (.10 * math.exp(-(t - 5.05) * 5) * math.cos((t - 5.05) * 20) if t > 5.05 else 0),
        hands=h, prop=book_prop if 3.5 <= t < 15.5 else None, hd=dict(eyes=ey, mth=mt, look=(key(t, [(3, .5), (7.8, .4), (10.4, .4), (10.8, -.45), (13.7, -.45), (14.1, -.5)]), key(t, [(3, .2), (10.4, .1), (10.9, -.35), (13.9, 0)])), brow=key(t, [(3, -.5), (8.2, -.4), (8.5, -.6), (12, -.2)])))

def librarian(c, t):
    g, sh = gust(t, LX); duck = key(t, [(17.85, 0), (18.1, 1), (19.9, 1), (20.6, 0)]); fing = key(t, [(7.9, 0), (8.25, 1), (9.5, 1), (10, 0)]); soft = t > 20
    ey = pick(t, [(0, 'squint'), (6.7, 'shock'), (7.8, 'angry'), (17.3, 'shock'), (20, 'shock'), (21.2, 'happy'), (22.75, 'shock')]); mt = pick(t, [(0, 'flat'), (6.7, 'teeth'), (7.8, 'frown'), (8.1, 'o'), (9.4, 'frown'), (17.3, 'o'), (20, 'flat'), (21.1, 'smirk'), (22.75, 'teeth')])
    if 21.75 < t < 22.4: mt = 'o' if int(t * 8) % 2 else 'smirk'
    c.save(); c.rectangle(0, -500, 4000, 1600); c.clip()
    body(c, LIB, LX, GY - 26 + 300 * duck, .64, w=9.5, lean=.22 * g + .008 * math.sin(t * 2), tilt=.2 * g + (.10 * clamp((t - 6.8) * 4)) * (1 if not soft else .6) - .10 * key(t, [(20.7, 0), (21.1, 1)]), hands=((.16, .62), (lerp(-.12, -.2, fing), lerp(.62, -.42, fing))), hd=dict(eyes=ey, mth=mt, look=(-.45, .1 if t < 20 else .35), brow=0, crack=t > 17.4)); c.restore()

def dad(c, t):
    if not 13.85 < t < 19: return
    x = key(t, [(13.85, 130), (15.1, 440)]); mv = clamp((15.05 - t) * 4); up = key(t, [(14.5, 0), (15.1, 1)]); sh = 15.3 <= t; mt = 'flat' if not sh else ('shout' if int(t * 7) % 4 else 'o')
    def ph(q, h): q.translate(lerp(88, 128, up), lerp(h * .55, -92, up)); q.rotate(.2 + (.12 * math.sin(t * 60) if t < 15 else 0)); box(q, -24, -44, 48, 88, 'ink', 7, 811); box(q, -16, -35, 32, 62, 'yellow', 4, 812)
    put(c, DAD, x, GY + 6, .68, side=t < 15.0, lean=.04 + (.03 * math.sin(t * 16) if sh else 0), tilt=-.05 * up + (.03 * math.sin(t * 16) if sh else 0), step=t * 8.5, stride=40 * mv, hands=((-.05, .8), (lerp(.28, -.06, up), lerp(.5, -.36, up))), prop=ph, hd=dict(eyes='open' if not sh else 'happy', mth=mt, brow=-.5, look=(.4, 0)))

def eyes_in_dark(c, t):
    for (x, y, R_, off) in ((2078, 1052, 62, 0), (LX - 4, 862, 50, 9)):
        if int(t * 24 + off) % 30 < 3: continue
        for e in (-1, 1): eye(c, x + e * R_ * .38, y, R_ * .24, 'shock' if t < 24.1 else 'open', e, 4, (key(t, [(23.9, 0), (24.2, -.5)]), 0), 820)

# ------------------------------------------------------------ camera + frame
CAMX = [(0, 640), (3.0, 900), (5.1, 985), (6.9, 2120), (8.9, 2170), (11.0, 900), (13.2, 860), (14.3, 560), (15.4, 600), (18.0, 2080), (25.4, 2140)]
CAMZ = [(0, 1.10), (3.0, 1.12), (5.0, 1.24), (6.9, 1.10), (8.8, 1.22), (10.3, 1.08), (12.6, 1.26), (14.2, 1.06), (15.3, 1.12), (17, .98), (18.3, 1.04), (21.5, 1.22), (25.4, 1.26)]
def spline(t, ks):
    """smooth (C1, monotone) camera path: never stops dead, never jumps"""
    xs = [k[0] for k in ks]; ys = [k[1] for k in ks]; d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(len(xs) - 1)]
    m = [0] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, len(d))] + [0]; i = max(0, min(len(d) - 1, sum(x <= t for x in xs) - 1)); h = xs[i + 1] - xs[i]; u = clamp((t - xs[i]) / h)
    return (2 * u ** 3 - 3 * u * u + 1) * ys[i] + (u ** 3 - 2 * u * u + u) * h * m[i] + (-2 * u ** 3 + 3 * u * u) * ys[i + 1] + (u ** 3 - u * u) * h * m[i + 1]
SUBS = [(0, 1.3, 'REMEMBER...', 92), (1.35, 2.9, 'JUST WHISPER.', 104), (3.1, 4.0, '"MOM..."', 84), (5.08, 6.05, '"THIS DINO HAS', 124), (6.1, 7.5, 'TINY ARMS!!"', 140), (8.15, 9.5, '"Shhhhh."', 88), (10.85, 11.7, '"Whisper..."', 92), (11.75, 12.7, '"...get cocoa."', 96), (12.85, 13.6, '"ok."', 60), (13.75, 14.9, 'RING RING!', 104),
        (15.35, 16.3, '"HELLO?!"', 150), (16.35, 17.1, '"I\'M IN THE', 130), (17.15, 18.5, 'LIBRARY!!"', 160), (20.65, 21.6, '"...sorry."', 70), (21.7, 22.5, '"Thank you."', 80), (22.65, 23.6, '"HE SAID SORRY!!"', 120), (24.2, 25.4, '"...Dad."', 76)]
def render(f):
    t = f / FPS; ink.BOIL[0] = f // 12; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    cx, z = spline(t, CAMX), spline(t, CAMZ); cy = 1010 - 40 * (z - 1.1); hw = 540 / z + 60
    q = .9 * math.exp(-max(0, t - 5.05) * 2.2) * (t >= 5.05) + 1.3 * math.exp(-max(0, t - 15.35) * 1.4) * (t >= 15.35) + sum(1.3 * math.exp(-(t - a - .6) * 5) * (t > a + .6) for _, a, _ in CASES)
    sx, sy = 9 * q * math.sin(t * 47), 8 * q * math.sin(t * 39 + 1); vis = lambda a, b: b > cx - hw and a < cx + hw
    c.save(); c.translate(540 + sx, 960 + sy); c.scale(z, z); c.translate(-cx, -cy)
    flat(c, [(-900, -900), (3600, -900), (3600, WALL), (-900, WALL)], 'navy'); flat(c, [(-900, 190), (3600, 190), (3600, 214), (-900, 214)], 'ink'); flat(c, [(-900, WALL), (3600, WALL), (3600, 2700), (-900, 2700)], 'brick')
    for k in range(-8, 36):
        x = -300 + 110 * k; b = cx + (x - cx) * 2.4
        if vis(min(x, b), max(x, b)): brush(c, (x, WALL), (b, 1180 + 1000), 5, 20 + k, 0, 'ink', .4)
    brush(c, (cx - hw, WALL), (cx + hw, WALL), 13, 21, 0, 'ink', .9)
    for x in (470, 1010, 1490, 1950, 2630):
        if vis(x - 560, x + 260): flat(c, [(x, WALL + 12), (x + 220, WALL + 12), (x - 60, 1700), (x - 420, 1700)], 'yellow', .30)
        if vis(x - 40, x + 270): tall_window(c, x, t)
    for x, w_ in ((-420, 400), (740, 230), (1270, 190), (1750, 170), (2210, 390), (2900, 400)):
        if vis(x, x + w_): wall_shelf(c, x, w_, t, int(x) % 97 + 7)
    if vis(0, 600): door(c, t)
    for x in (330, 900, 1430, 1900, 2460):
        if vis(x - 400, x + 400): lamp(c, x, t, 0)
    librarian(c, t) if vis(LX - 300, LX + 300) else None
    if vis(DX - 30, DX + 440): desk(c, t)
    floor_stuff(c, t, False)
    for i in (2, 1, 0):
        if vis(CASES[i][0] - 60, CASES[i][0] + 760): free_case(c, i, t)
    if vis(980, 1290): table(c, t); cat(c, t)
    rings(c, t)                                             # behind the cast: never over a face
    if t < 18.9 and vis(200, 1100): mom(c, t)
    if t < 18.9 and vis(300, 1200) or t >= 18.9: son(c, t)
    dad(c, t)
    floor_stuff(c, t, True); hero_sheet(c, t)
    c.restore()
    # foreground silhouettes: slide faster than the room (depth)
    for x, k in ((260, 0), (1500, 2), (2500, 0), (3500, 2)):
        px = 540 + (x - cx * 1.45) * z * 1.0 + 300
        if -420 < px < 1500:
            if k == 0: [flat(c, [(px - 170 + 10 * j, 1920 - 62 * j), (px + 170 - 14 * j, 1920 - 62 * j), (px + 166 - 14 * j, 1862 - 62 * j), (px - 166 + 10 * j, 1862 - 62 * j)], 'ink') for j in range(4)]
            if k == 1: flat(c, [(px - 120, 1920), (px - 96, 1560), (px + 96, 1560), (px + 120, 1920), (px + 92, 1920), (px + 74, 1740), (px - 74, 1740), (px - 92, 1920)], 'ink')
            if k == 2: [flat(c, [(px, 1920), (px + 120 * math.sin(a) - 30, 1800 - 40 * math.cos(a)), (px + 230 * math.sin(a) + 10 * math.sin(t * 1.4), 1740 - 110 * math.cos(a)), (px + 120 * math.sin(a) + 30, 1810 - 30 * math.cos(a))], 'ink') for a in (-1.1, -.55, 0, .55, 1.1)]
    dk = key(t, [(23.0, 0), (23.62, .93)])
    if dk > 0:
        c.set_source_rgba(*C['ink'], dk); c.paint()
        if t > 23.6: c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy); eyes_in_dark(c, t); c.restore()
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
