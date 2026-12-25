"""INK 3: "So SILLY." (vr_menu). Dec 26, 10 AM: the kid plays with his new VR headset in the sunny living room. Mom, hands on hips:
"So SILLY." Kid: "Try it, Mom!" - "ONE minute." She puts it on... and DUCKS (WOOSH!) ... throws punches at nothing - "HI-YAH!!" - the kid ducks
under them... then she charges across the room. Kid: "MOM! The LAMP!" Her flying kick - BONK! - tips the floor lamp into the Christmas tree,
the tree falls - WHUMP!! - onto sleeping Dad in his armchair ("Huh?!"), a bauble lands on his head, another rolls all the way back across the
floor to Mom's foot. She pushes the headset up, proud: "I WON." The kid looks inside it, flat: "That was the MENU." Mom grabs it back:
"Press START." Dad, under the tree: "I'll stay here."
One take. Bookshelf + sunny window + orange sofa (-1450..-360) | rug, the kid + Mom | floor lamp (360) | tree (600) | Dad's armchair (1080).
Floor y = 0, wall seam y = -80. Rig + light: ink3.py. Comic words: ink_stayup.py."""
import sys, subprocess, os
from ink3 import *
from ink_stayup import bubble, sfx_word, tag
from ink_forgot import box, rect, ln, vgrad, star5_
FPS = 30; T = 25.2; SLOWF = 1.3; N = int(T * SLOWF * FPS); SEAM = -80; TOP = -1700; X0, X1 = -1500, 1600; SC = 1.25
LAMP = 360; LAMPH = 760; TREE = 600; CHAIR = 1080; WIN = (-960, -1300, 540, 620); DADY = -81
HAND, GIVE, ON, DUCK, PUNCH, RUN, KICK, TREE0, WHUMP, DADW, ROLL1, UP, WON, TAKE, MENU, GRAB, ON2, STAY = \
    1.9, 2.9, 3.6, 5.6, 7.4, 9.2, 10.9, 11.45, 12.4, 12.6, 15.0, 15.35, 15.7, 17.4, 18.1, 20.5, 20.9, 22.7
BUBBLES = [('MOM', -.3, 1.6, 'So SILLY.', 0), ('KID', HAND, HAND + 1.6, 'Try it, Mom!', 0), ('MOM', ON + .1, ON + 1.7, 'ONE minute.', 0), ('MOM', PUNCH - .1, PUNCH + 1.5, 'HI-YAH!!', 1),
           ('KID', RUN + .3, RUN + 1.9, 'MOM! The LAMP!', 1), ('DAD', DADW + .3, DADW + 1.9, 'Huh?!', 1), ('MOM', WON, WON + 1.6, 'I WON.', 0),
           ('KID', MENU, MENU + 1.9, 'That was the MENU.', 0), ('MOM', GRAB + .2, GRAB + 1.8, 'Press START.', 0), ('DAD', STAY, T + 2, "I'll stay here.", 0)]
SFXW = [(DUCK - .05, DUCK + .65, 'WOOSH!', 'duck', -.1, 84), (KICK, KICK + .6, 'BONK!', 'kick', .1, 92), (WHUMP, WHUMP + .8, 'WHUMP!!', 'whump', -.08, 108)]
TAGS = [(-.3, 2.6, 'DEC 26, 10 AM')]
SLOW = .5
SFXW = [(a, b + .5, s_, w, r, z) for a, b, s_, w, r, z in SFXW]
def _syl(s): return max(1, sum(1 for w in s.replace('.', ' ').replace('?', ' ').replace('!', ' ').replace('-', ' ').split() for _ in range(1 + (len(w) > 5))))
LINES = []
for w_, a, b, s_, sh in BUBBLES:
    k = _syl(s_); d = min(.26, (b - a - .4) / k); LINES.append((w_, max(0, a) + .08, [d] * (k - 1) + [d * 1.6], [1.15 if sh else .85] * k))
def talk(who, t):
    m = 0
    for w, t0, d, o in LINES:
        if w == who:
            q = t0
            for a, b in zip(d, o):
                if q - .03 < t < q + a + .03: m = max(m, b * math.sin(math.pi * clamp((t - q + .03) / (a + .06))) ** .7)
                q += a + .03
    return m
def arc(t, t0, t1, a, b, hgt):
    u = clamp((t - t0) / (t1 - t0)); return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - hgt * math.sin(math.pi * u), u
def blend(a, b, w): return (lerp(a[0], b[0], w), lerp(a[1], b[1], w))
def win(t, a, b, d=.22): return seg(t, a - d, a) * (1 - seg(t, b, b + d))
def kf(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t < b: return lerp(u, v, ease((t - a) / (b - a)))
    return ks[-1][1]
WHITE = mix('paper', (1, 1, 1), .55); VRD = mix('ink', 'navy', .45); VRF = mix('navy', 'paper', .12); GLASS = mix('teal', 'paper', .35)

# ============================================================ props
def visor(c, x, y, R, yw=0., a=0., up=False):
    """the VR headset, centred (x, y) on the eyes of a head of radius R (or loose in the world)"""
    c.save(); c.translate(x, y); c.rotate(a); s = 1 - .22 * abs(yw); fx = yw * .4 * R
    if up: c.translate(0, -.78 * R); c.rotate(-.08)
    ln(c, [(-1.0 * R, -.05 * R), (-.4 * R, -.12 * R), (.4 * R, -.12 * R), (1.0 * R, -.05 * R)], R * .2); ln(c, [(-1.0 * R, -.05 * R), (-.4 * R, -.12 * R), (.4 * R, -.12 * R), (1.0 * R, -.05 * R)], R * .1, 'teal')
    w, h = .78 * R * s, .3 * R
    inked(c, [(fx - w, -h), (fx + w, -h), (fx + w * 1.06, h * .6), (fx + w * .3, h), (fx + .1 * R * s, h * .7), (fx - .1 * R * s, h * .7), (fx - w * .3, h), (fx - w * 1.06, h * .6)], VRD, max(5, R * .075), k=.3)
    inked(c, [(fx - w * .84, -h * .7), (fx + w * .84, -h * .7), (fx + w * .86, h * .35), (fx - w * .86, h * .35)], VRF, max(4, R * .05), k=.3)
    ln(c, [(fx - w * .6, -h * .45), (fx + w * .1, -h * .45)], R * .07, GLASS, .9); ell(c, fx + w * .62, -h * .3, R * .055, R * .055); fill(c, 'yellow')
    c.restore()
def bauble(c, x, y, r, cl, a=0.):
    c.save(); c.translate(x, y); c.rotate(a); ell(c, 0, 0, r + 5, r + 5); fill(c, 'ink'); ell(c, 0, 0, r, r); fill(c, cl); ell(c, -r * .35, -r * .35, r * .28, r * .22); fill(c, (1, 1, 1), .75)
    box(c, -r * .35, -r - 12, r * .7, 13, 'yellow', 4); c.restore()

# ============================================================ the painted world (static)
def bookshelf(c):
    x0, x1, y0 = -1450, -1090, -1180
    box(c, x0, y0, x1 - x0, -80 - y0, mix('brick', 'paper', .42), 8)
    for j in range(4):
        sy = y0 + 40 + 265 * j; box(c, x0 + 24, sy, x1 - x0 - 48, 225, mix('brick', 'ink', .28), 4); x = x0 + 34; r = random.Random(j)
        while x < x1 - 70:
            bw = r.choice((26, 32, 40)); bh = r.choice((150, 170, 190)); cl = mix(r.choice(('teal', 'orange', 'yellow', 'navy', 'paper', 'brick')), 'paper', .15)
            if r.random() < .12: box(c, x, sy + 225 - 70, 70, 70, mix('teal', 'paper', .3), 4); x += 80; continue
            box(c, x, sy + 225 - bh, bw, bh, cl, 4); ln(c, [(x + 5, sy + 225 - bh + 22), (x + bw - 5, sy + 225 - bh + 22)], 3, 'ink', .5); x += bw + 4
    box(c, x0 + 120, y0 - 110, 110, 110, 'brick', 6)                                                       # plant on top
    for k in range(7): a = -2.6 + .4 * k; smooth(c, [(x0 + 175, y0 - 100), (x0 + 175 + 90 * math.cos(a) - 14, y0 - 110 + 110 * math.sin(a)), (x0 + 175 + 150 * math.cos(a), y0 - 100 + 160 * math.sin(a)), (x0 + 175 + 90 * math.cos(a) + 14, y0 - 90 + 110 * math.sin(a))], k=.5); fill(c, mix('teal', 'ink', .15 + .05 * (k % 2)), keep=True); stroke(c, 5)
def window(c):
    x, y, ww, wh = WIN; box(c, x - 30, y - 30, ww + 60, wh + 60, 'paper', 8)
    vgrad(c, x, y, ww, wh, mix(mix('teal', 'paper', .45), (1, 1, 1), .25), mix(mix('yellow', 'paper', .5), (1, 1, 1), .3))
    c.save(); c.rectangle(x, y, ww, wh); c.clip()
    ell(c, x + 400, y + 150, 66, 66); fill(c, mix('yellow', (1, 1, 1), .4)); ell(c, x + 400, y + 150, 100, 100); fill(c, 'yellow', .18)
    smooth(c, [(x - 60, y + wh + 30), (x + 100, y + wh - 190), (x + 330, y + wh - 120), (x + ww + 80, y + wh - 230), (x + ww + 80, y + wh + 30)], k=.6); fill(c, mix('teal', 'paper', .7))
    for px_, q in ((x + 90, 140), (x + 200, 100), (x + 440, 120)): [(poly(c, [(px_ - q * (.42 - .1 * m), y + wh - 120 - q * .55 * m), (px_, y + wh - 120 - q * (.55 * m + .85)), (px_ + q * (.42 - .1 * m), y + wh - 120 - q * .55 * m)]), fill(c, mix('teal', 'ink', .3))) for m in range(3)]
    smooth(c, [(x - 60, y + wh + 30), (x + 160, y + wh - 90), (x + 420, y + wh - 60), (x + ww + 80, y + wh - 110), (x + ww + 80, y + wh + 30)], k=.6); fill(c, (.97, .98, 1))
    c.restore()
    for xx in (x + ww / 3, x + 2 * ww / 3): ln(c, [(xx, y), (xx, y + wh)], 12); ln(c, [(xx, y), (xx, y + wh)], 6, 'paper')
    ln(c, [(x, y + wh * .42), (x + ww, y + wh * .42)], 12); ln(c, [(x, y + wh * .42), (x + ww, y + wh * .42)], 6, 'paper'); box(c, x - 50, y + wh + 16, ww + 100, 28, 'paper', 7)
    for e in (-1, 1): cx_ = x + ww / 2 + e * (ww / 2 + 70); inked(c, [(cx_ - 60, y - 70), (cx_ + 60, y - 70), (cx_ + 46 + 22 * e, y + wh + 90), (cx_ - 46 + 22 * e, y + wh + 90)], mix('teal', 'paper', .25), 6, k=.3)
    ln(c, [(x - 160, y - 70), (x + ww + 160, y - 70)], 12)
def sofa(c):
    x0, x1 = -900, -380; cl = mix('orange', 'paper', .12)
    inked(c, [(x0 + 30, -150), (x0 + 20, -470), (x0 + 70, -510), (x1 - 70, -510), (x1 - 20, -470), (x1 - 30, -150)], mix(cl, 'brick', .15), 8, k=.3)
    for k, cc in enumerate(('yellow', 'teal')): inked(c, [(x0 + 90 + 230 * k, -440), (x0 + 250 + 230 * k, -450), (x0 + 240 + 230 * k, -300), (x0 + 100 + 230 * k, -290)], mix(cc, 'paper', .15), 6, k=.4)
    box(c, x0 + 40, -300, x1 - x0 - 80, 150, cl, 8); ln(c, [((x0 + x1) / 2, -296), ((x0 + x1) / 2, -154)], 5)
    for xx in (x0, x1 - 90): inked(c, [(xx, -380), (xx + 90, -380), (xx + 92, -120), (xx - 2, -120)], mix(cl, 'brick', .1), 8, k=.25)
    for xx in (x0 + 30, x1 - 50): ln(c, [(xx, -120), (xx, -70)], 16)
    inked(c, [(x0 + 330, -310), (x0 + 470, -300), (x1 - 60, -180), (x0 + 360, -160)], mix('brick', 'paper', .3), 5, k=.4)       # a blanket
    for k in range(4): ln(c, [(x0 + 350 + 30 * k, -300 + 30 * k), (x0 + 400 + 30 * k, -170)], 4, 'paper', .7)
def armchair_back(c):
    x = CHAIR; cl = mix('brick', 'paper', .22)
    inked(c, [(x - 180, -150), (x - 190, -560), (x - 150, -600), (x + 150, -600), (x + 190, -560), (x + 180, -150)], cl, 8, k=.3)
    for k in range(3): ln(c, [(x - 110 + 110 * k, -560), (x - 110 + 110 * k, -260)], 4, 'ink', .35)
def armchair_front(c):
    x = CHAIR; cl = mix('brick', 'paper', .22)
    inked(c, [(x - 170, -230), (x + 170, -230), (x + 170, -50), (x - 170, -50)], mix(cl, 'paper', .08), 8, hard=True)
    for e in (-1, 1): inked(c, [(x + e * 190 - 46, -330), (x + e * 190 + 46, -330), (x + e * 190 + 48, -50), (x + e * 190 - 48, -50)], mix(cl, 'ink', .1), 8, k=.25); ell(c, x + e * 190, -330, 48, 20); fill(c, mix(cl, 'paper', .12)); stroke(c, 6)
    for e in (-1, 1): ln(c, [(x + e * 180, -50), (x + e * 180, -14)], 14)
def paint_world():
    w, h = int((X1 - X0) * SC), int((620 - TOP + 60) * SC); s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.scale(SC, SC); c.translate(-X0, -(TOP - 60))
    # ---- wall: butter yellow with soft teal stripes, teal wainscot, paper bunting
    vgrad(c, X0, TOP - 60, X1 - X0, SEAM - TOP + 60, mix(mix('yellow', 'paper', .72), (1, 1, 1), .3), mix(mix('yellow', 'paper', .62), 'orange', .05))
    for i in range(int((X1 - X0) / 120) + 1): rect(c, X0 + 120 * i, TOP - 60, 26, -400 - TOP + 60, mix('teal', 'paper', .62), .45)
    rect(c, X0, -400, X1 - X0, 320, mix('teal', 'paper', .62)); ln(c, [(X0, -400), (X1, -400)], 12); ln(c, [(X0, -404), (X1, -404)], 6, 'orange')
    for x in range(X0 + 30, X1 - 60, 170): box(c, x, -370, 140, 250, mix('teal', 'paper', .7), 4)
    c.new_path(); [c.line_to(X0 + 20 * i, -1500 + 46 * math.sin(i * math.pi / 10) ** 2) for i in range(int((X1 - X0) / 20) + 1)]; stroke(c, 7)
    for i in range(0, int((X1 - X0) / 20), 5):
        x_ = X0 + 20 * i + 10; yy = -1500 + 46 * math.sin((i + .5) * math.pi / 10) ** 2; inked(c, [(x_ - 38, yy), (x_ + 38, yy), (x_, yy + 70)], mix(('yellow', 'orange', 'teal', 'brick')[i // 5 % 4], 'paper', .1), 5, hard=True)
    bookshelf(c); window(c); sofa(c)
    # family pictures + clock over the middle, a clock and a shelf over Dad's chair
    for k, (px, py, pw, ph, cl) in enumerate(((-160, -1060, 150, 120, 'orange'), (40, -1100, 120, 170, 'teal'), (230, -1030, 140, 110, 'brick'))):
        box(c, px - pw / 2 - 14, py - ph / 2 - 14, pw + 28, ph + 28, 'paper', 6); rect(c, px - pw / 2, py - ph / 2, pw, ph, mix(cl, 'paper', .3))
        smooth(c, [(px - pw * .35, py + ph / 2), (px - pw * .1, py - ph * .1), (px + pw * .15, py + ph * .15), (px + pw * .4, py + ph / 2)], k=.5); fill(c, mix(cl, 'ink', .2), .6)
        ell(c, px - pw * .12, py - ph * .1, 13, 13); fill(c, 'skin'); ell(c, px + pw * .15, py - ph * .02, 11, 11); fill(c, 'skin')
    ell(c, 1240, -1180, 66, 66); fill(c, 'ink'); ell(c, 1240, -1180, 56, 56); fill(c, WHITE); ln(c, [(1240, -1180), (1240, -1226)], 6); ln(c, [(1240, -1180), (1210, -1180)], 6)
    for k in range(12): a = k * math.pi / 6; ell(c, 1240 + 46 * math.cos(a), -1180 + 46 * math.sin(a), 3.5, 3.5); fill(c, 'ink')
    box(c, 1330, -900, 230, 22, mix('brick', 'paper', .3), 6)
    for k, cl in enumerate(('yellow', 'teal', 'orange')): box(c, 1350 + 70 * k, -900 - 60 - 20 * k, 50, 60 + 20 * k, mix(cl, 'paper', .2), 4)
    smooth(c, [(1420, -1360), (1470, -1420), (1520, -1360), (1470, -1300)], k=.8); stroke(c, 18, mix('teal', 'ink', .2)); [ell(c, 1470 + 46 * math.cos(a), -1360 + 52 * math.sin(a), 9, 9) or fill(c, 'brick') for a in (0.3, 1.6, 2.9, 4.4)]   # wreath
    # radiator + side table with a mug next to Dad's chair
    for k in range(7): box(c, 1300 + 34 * k, -380, 28, 250, WHITE, 4)
    box(c, 1310, -420, 200, 22, mix('brick', 'orange', .3), 6); box(c, 1330, -398, 18, 380, mix('brick', 'ink', .2), 4); box(c, 1472, -398, 18, 380, mix('brick', 'ink', .2), 4)
    box(c, 1370, -490, 56, 70, 'teal', 5); c.new_path(); c.arc(1430, -455, 18, -1.6, 1.6); stroke(c, 7)
    armchair_back(c)
    # ---- floor: warm light wood, big striped rug, Dec 26 mess (open VR box, paper balls, ribbons)
    vgrad(c, X0, SEAM, X1 - X0, 700, mix('orange', 'paper', .6), mix('orange', 'paper', .47)); ys = [SEAM + 700 * (k / 10) ** 1.5 for k in range(11)]
    for j in range(10):
        ln(c, [(X0, ys[j]), (X1, ys[j])], 3, 'ink', .26)
        for i in range(-1, 15): x_ = X0 + 240 * i + (j % 3) * 80 - 25 * j; ln(c, [(x_, ys[j]), (x_ - 8, ys[j + 1])], 3, 'ink', .2)
    ln(c, [(X0, SEAM), (X1, SEAM)], 8)
    ell(c, -60, 40, 640, 56); fill(c, 'ink'); ell(c, -60, 40, 626, 48); fill(c, mix('teal', 'paper', .55))
    for r_, cl in ((520, 'yellow'), (400, 'paper'), (260, 'orange')): ell(c, -60, 40, r_, r_ * .08); stroke(c, 8, cl, .6)
    ell(c, TREE, 4, 290, 16); fill(c, 'ink', .14); ell(c, CHAIR, -36, 230, 14); fill(c, 'ink', .14); ell(c, -640, -40, 300, 12); fill(c, 'ink', .14)
    box(c, -840, -150, 190, 130, 'teal', 7); star5_(c, -745, -85, 30, 'yellow'); inked(c, [(-860, -150), (-640, -150), (-610, -230), (-830, -230)], mix('teal', 'paper', .2), 6, hard=True)    # the open VR box
    for k, (bx, by, r_, cl) in enumerate(((-620, -20, 34, 'orange'), (-250, 10, 30, 'yellow'), (130, 30, 34, 'brick'), (-1000, -10, 32, 'teal'), (780, 10, 30, 'orange'))):
        inked(c, [(bx + r_ * math.cos(a) * (1 + .15 * math.sin(3 * a + k)), by - r_ + r_ * .85 * math.sin(a)) for a in np.linspace(0, 6.1, 9)], mix(cl, 'paper', .2), 5, k=.4)
        ln(c, [(bx - r_ * .5, by - r_), (bx, by - r_ * .6), (bx + r_ * .3, by - r_ * 1.3)], 3, 'ink', .6)
    for k, (rx_, cl) in enumerate(((-420, 'brick'), (40, 'yellow'), (900, 'teal'))):
        c.new_path(); [c.line_to(rx_ + 14 * i, 20 + 10 * math.sin(i * 1.3)) for i in range(9)]; stroke(c, 8, 'ink'); c.new_path(); [c.line_to(rx_ + 14 * i, 20 + 10 * math.sin(i * 1.3)) for i in range(9)]; stroke(c, 4, cl)
    for k, (u, cl) in enumerate(((-170, 'teal'), (150, 'orange'), (-30, 'yellow'))):                                  # presents left under the tree
        box(c, TREE + u - 66, -100 + 20 * (k == 2), 132, 100 - 20 * (k == 2), cl, 6); ln(c, [(TREE + u, -100 + 20 * (k == 2)), (TREE + u, 0)], 10, 'paper')
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(np.float32)
    # ---- light: bright morning, sun through the window, the lamp, the tree
    k = 8; gx, gy = np.meshgrid(np.arange(0, w, k) / SC + X0, np.arange(0, h, k) / SC + TOP - 60); L = np.zeros(gx.shape + (3,), np.float32); L[:] = (1.02, 1.01, 1.0)
    def pool(x, y, rx, ry, a, cl): d = np.hypot((gx - x) / rx, (gy - y) / ry); L[:] = L + (np.exp(-d * d * 1.6) * a)[..., None] * np.array(cl[::-1], np.float32)
    pool(-690, -900, 520, 600, .12, (1, .97, .85)); pool(-500, -200, 700, 300, .07, (1, .95, .8)); pool(LAMP, -760, 380, 520, .07, (1, .88, .6)); pool(TREE, -420, 330, 480, .06, (1, .85, .5)); pool(1100, -700, 600, 600, .04, (1, .95, .85))
    L *= (1 - .07 * np.clip((-1250 - gy) / 450, 0, 1))[..., None]; L *= (1 - .13 * np.exp(-((gy - SEAM) / 30) ** 2))[..., None]
    n = np.random.default_rng(3).normal(0, 1, (h // 3 + 2, w // 3 + 2)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)) * 6
    A = A * cv2.resize(cv2.GaussianBlur(L, (0, 0), 3), (w, h), interpolation=cv2.INTER_CUBIC) + n[..., None]
    return np.clip(A, 0, 255).astype(np.uint8)
def world():
    f = 'out/world_vr.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < os.path.getmtime(__file__) and not os.environ.get('CHUNK'): np.save(f, paint_world())
    return np.load(f, mmap_mode='r')

# ============================================================ where everybody is
def kid_x(t): return glide(t, [(0, -480), (HAND + .1, -480), (GIVE - .1, -350), (RUN + .2, -350), (RUN + 2.2, -40), (WON + .9, -40), (TAKE - .3, 80), (T, 80)])
def mom_x(t): return glide(t, [(0, -200), (RUN, -200), (RUN + 1.35, 220), (T, 220)])
def dad_x(t): return CHAIR
WK, WM = Walker(kid_x, T, 118), Walker(mom_x, T, MOM['cyc'])
L_, R_, F_ = dict(yaw=-.75, px=-1), dict(yaw=.75, px=1), dict(yaw=0, px=0)
HIPS = dict(lx=-95, ly=50, rx=95, ry=50, lg=1, rg=1)
MK = Track({**BASE, **L_, **HIPS, 'py': .2, 'open': .55, 'ms': .55, 'mw': .34, 'brow': -.4, 'bh': 0, 'lean': .04}, [
    (HAND, dict(open=.9, brow=.3, bh=.4, ms=.3, py=.3), .3), (GIVE - .25, dict(lx=-150, ly=10, lg=.5), .3),
    (ON - .1, dict(**F_, lx=-75, ly=-125, rx=75, ry=-125, lg=.8, rg=.8, open=1.0, ms=.2), .3), (ON + .5, dict(**HIPS, ms=.6, mw=.4, brow=.1), .35),
    (DUCK - .6, dict(lx=-60, ly=-10, rx=70, ry=-20, lg=.5, rg=.5, ms=.2), .4),
    (DUCK, dict(crouch=.42, lean=.12, mo=.35, ms=-.3, lx=-50, ly=-90, rx=50, ry=-100, lg=1, rg=1), .12), (DUCK + .9, dict(crouch=.1, lean=.03, mo=0, ms=.5), .4),
    (PUNCH - .4, dict(**L_, lean=-.05, lx=-30, ly=-60, rx=30, ry=-60), .25),
    (PUNCH, dict(lean=.1, lx=-230, ly=-50, mo=.3, ms=-.2), .1), (PUNCH + .3, dict(lean=0, lx=-30, ly=-60), .12), (PUNCH + .55, dict(lean=.12, rx=-170, ry=-70), .1),
    (PUNCH + .85, dict(lean=0, rx=30, ry=-60), .12), (PUNCH + 1.1, dict(lean=.1, lx=-230, ly=-40), .1), (PUNCH + 1.4, dict(lean=0, lx=-30, ly=-60, mo=0, ms=.6), .15),
    (RUN - .2, dict(**R_, crouch=.05, lean=.14, lx=130, ly=-20, rx=170, ry=-30, lg=.3, rg=.3, ms=.8, mw=.42), .3),
    (KICK - .15, dict(crouch=0, lean=-.22, frx=165, fry=-175, lx=-140, ly=-80, rx=40, ry=-150, mo=.3, ms=-.1), .12), (KICK + .45, dict(lean=.02, frx=0, fry=0, lx=-30, ly=-60, rx=30, ry=-60, mo=0, ms=.6), .25),
    (12.0, dict(lean=.1, rx=160, ry=-60), .1), (12.3, dict(lean=0, rx=30, ry=-60), .12), (12.9, dict(lean=.1, lx=150, ly=-50), .1), (13.2, dict(lean=0, lx=-30, ly=-60), .12),
    (13.8, dict(lean=.12, rx=170, ry=-70), .1), (14.1, dict(lean=0, rx=30, ry=-60), .12), (14.6, dict(lean=.1, lx=150, ly=-40), .1), (14.9, dict(lean=0, lx=-30, ly=-60), .12),
    (ROLL1, dict(py=.8, open=1.2), .15), (UP - .05, dict(**L_, lx=-70, ly=-140, rx=70, ry=-140, lg=.8, rg=.8, open=1.0, ms=.5, brow=.2, bh=.3), .2),
    (WON - .1, dict(lx=-120, ly=-190, rx=120, ry=-200, lg=1, rg=1, ms=1, mw=.45, open=.15, brow=.5, bh=.6, lean=-.06, py=0), .25),
    (TAKE, dict(**HIPS, open=.9, ms=.7, lean=0), .35), (MENU + .3, dict(open=1.35, ms=-.2, mw=.3, brow=.8, bh=1, py=.2), .2), (MENU + 1.2, dict(open=.6, ms=-.4, brow=-.7, bh=0), .4),
    (GRAB - .1, dict(lx=-150, ly=0, lg=.5, lean=.08, open=1.0, brow=-.9, ms=.1), .15), (ON2 - .1, dict(lx=-75, ly=-125, rx=75, ry=-125, lg=.8, rg=.8, lean=0), .25),
    (ON2 + .5, dict(**HIPS, ms=.7, mw=.42, brow=.2), .3), (STAY - .3, dict(**R_, lx=-30, ly=-60, rx=30, ry=-60, lg=1, rg=1), .3),
    (STAY + .2, dict(crouch=.3, lean=.1, lx=-50, ly=-90, rx=50, ry=-100), .15), (STAY + 1.1, dict(crouch=.05, lean=0), .4), (T - 1.0, dict(lean=.1, rx=170, ry=-60), .1)])
KK = Track({**BASE, **R_, 'py': .1, 'open': 1, 'ms': .8, 'mw': .4, 'brow': .3, 'bh': .4, 'lx': -90, 'ly': -40, 'rx': 110, 'ry': -60, 'lg': 1, 'rg': 1}, [
    (HAND - .3, dict(lx=-50, ly=-115, rx=55, ry=-115, lg=.8, rg=.8), .25), (HAND + .25, dict(lx=-60, ly=70, lg=.55, rx=95, ry=-10, open=1.1, ms=.9, mw=.45, brow=.5, bh=.6), .3),
    (GIVE + .2, dict(rx=60, ry=70, rg=.55, ms=.75), .3), (ON + .5, dict(open=.9, ms=.6, mw=.36, brow=.2, bh=.3), .3),
    (DUCK, dict(open=1.4, ms=-.3, brow=.8, bh=1, py=-.2, lean=-.08), .15), (DUCK + .5, dict(open=.15, ms=1, mw=.45, mo=.35, lean=.06, lx=-40, ly=20, rx=40, ry=20), .25),
    (PUNCH + .1, dict(crouch=.38, lean=.15, open=1.4, mo=.3, ms=-.3, brow=.9, bh=1, lx=-40, ly=-90, rx=40, ry=-100, py=-.6), .12), (PUNCH + 1.6, dict(crouch=0, lean=0, open=1.1, mo=0, ms=.3, py=.1, lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55), .35),
    (RUN + .25, dict(open=1.35, ms=-.4, mo=.3, brow=.9, bh=1, lx=-60, ly=-120, rx=90, ry=-130, lg=.2, rg=.2), .2),
    (KICK + .05, dict(**R_, open=1.45, mo=.35, ms=-.5, lx=-40, ly=-110, rx=40, ry=-110, lg=.9, rg=.9, py=-.5), .15),
    (DADW, dict(py=-.3, open=1.3), .3), (ROLL1 - 1.5, dict(**L_, py=.8, open=1.1, mo=0, ms=-.1), .3), (ROLL1, dict(**R_, py=.6), .3),
    (WON + .2, dict(open=.55, ms=-.1, mw=.3, brow=-.5, bh=0, py=.1, lx=-60, ly=70, rx=60, ry=70, lg=.55, rg=.55), .4),
    (TAKE - .1, dict(rx=90, ry=-150, rg=.6), .25), (TAKE + .35, dict(rx=40, ry=-95, rg=.9, lx=-30, ly=-90, lg=.9, py=-.2, open=.8), .3),
    (MENU - .05, dict(rx=110, ry=-60, lx=-60, ly=70, lg=.55, open=.5, brow=-.6, ms=-.1, mw=.3, py=.1), .3),
    (GRAB + .1, dict(rx=60, ry=70, rg=.55, open=1.2, brow=.6, bh=.8), .2), (STAY - .3, dict(**F_, open=.45, brow=-.6, bh=0, ms=-.15, py=.1, lx=-40, ly=20, rx=40, ry=20), .4)])
DK = Track({**BASE, 'crouch': .2, 'lean': -.1, 'tilt': .28, 'yaw': -.2, 'open': .08, 'ms': .5, 'mw': .3, 'brow': .1, 'lx': -80, 'ly': 120, 'rx': 80, 'ry': 120, 'lg': .55, 'rg': .55}, [
    (WHUMP + .05, dict(open=1.45, brow=.95, bh=1, ms=-.5, mo=.3, py=-.4, tilt=0, lean=-.04, lx=-90, ly=-40, rx=100, ry=-50, lg=.1, rg=.1), .12),
    (DADW + .8, dict(yaw=-.7, px=-1, py=.3, mo=0, open=1.2, ms=-.3), .3), (WON + .2, dict(open=.6, brow=-.8, bh=0, ms=-.3, lx=-80, ly=60, rx=80, ry=60, lg=.55, rg=.55), .4),
    (STAY - .2, dict(open=.4, brow=-.6, ms=.1, mw=.25, lean=-.14, yaw=-.15, px=0, py=.2, lx=30, ly=30, rx=-30, ry=30), .45)])
def fin(P, who, t, W_, sw=1.0):
    ft, w, bob, sg, v = W_(t) if W_ else ([(0, 0), (0, 0)], 0, 0, 0, 0); p = dict(P); p['mo'] = max(p['mo'], talk(who, t) * .62); p['dy'] += (6 * bob - 3 * w) * (1 if who != 'KID' else .8); p['lean'] += .00012 * v * (1 - .3 * w); p['sq'] += .007 * math.sin(t * 2.3 + ord(who[0])) * (1 - w)
    if sw and p['ly'] > 45: p['lx'] += 46 * sg * sw; p['ly'] -= 10 * abs(sg) * sw
    if sw and p['ry'] > 45: p['rx'] -= 46 * sg * sw; p['ry'] -= 10 * abs(sg) * sw
    o = {'MOM': 0, 'KID': 1.3, 'DAD': 2.2}[who]; b = (t + o) % 2.9
    if b < .13 and .5 < p['open'] < 1.3: p['open'] *= abs(b / .065 - 1)
    return p, ft
def kid_p(t):
    p, ft = fin(KK(t), 'KID', t, WK, 1.0)
    if t < HAND - .3:                                                         # playing: waving at things only he can see
        u = t * 3.4; p['rx'] += 40 * math.sin(u); p['ry'] -= 30 * abs(math.sin(u)); p['lx'] -= 30 * math.sin(u * .8 + 1); p['lean'] += .04 * math.sin(u * .5)
    if DUCK + .3 < t < PUNCH - .1: p['dy'] -= 6 * abs(math.sin((t - DUCK) * 9)); p['lean'] += .03 * math.sin((t - DUCK) * 9)     # giggling
    return p, ft
def mom_p(t):
    p, ft = fin(MK(t), 'MOM', t, WM, 0)
    if ON + 1.6 < t < DUCK - .2 or ON2 + .6 < t < STAY - .3: u = t * 2.6; p['lean'] += .03 * math.sin(u); p['rx'] += 20 * math.sin(u); p['lx'] += 20 * math.sin(u + 1)   # looking around in there
    return p, ft
def dad_p(t):
    p, ft = fin(DK(t), 'DAD', t, None, 0)
    if t < WHUMP: p['dy'] += 4 * math.sin(t * 1.9); p['sq'] += .012 * math.sin(t * 1.9)                     # deep sleeping breaths
    return p, ft
def lag(ch, pf, xf, t, yf=lambda x: 0):
    a = geom(ch, pf(t)[0], xf(t), yf(xf(t)))['head']; b = geom(ch, pf(t - .07)[0], xf(t - .07), yf(xf(t - .07)))['head']; return (b[0] - a[0]) / 110, (b[1] - a[1]) / 110
DY = lambda x: DADY
def dhead(t): return geom(DAD, dad_p(t)[0], CHAIR, DADY)['head']
def mhead(t): return geom(MOM, mom_p(t)[0], mom_x(t), 0)['head']
def khead(t): return geom(KID, kid_p(t)[0], kid_x(t), 0)['head']
def mom_foot(t): return mom_x(t) + 40

# ============================================================ the headset
def headset(t):
    """('kid' | 'mom' | 'momup' | 'world', x, y, R, a)"""
    def mh(): return hands_world(MOM, mom_p(t)[0], mom_x(t), 0)
    def kh(): return hands_world(KID, kid_p(t)[0], kid_x(t), 0)
    if t < HAND + .1: return ('kid',)
    if t < GIVE: h = kh()[1]; w = seg(t, HAND + .1, HAND + .4); hd = khead(t); return ('world', *blend(hd, (h[0] + 8, h[1] - 26), w), KID['R'], .15 * w)
    if t < ON: h = mh()[0]; return ('world', h[0] - 6, h[1] - 28, KID['R'], -.1)
    if t < ON + .35: h = mh()[0]; hd = mhead(t); return ('world', *blend((h[0], h[1] - 28), hd, seg(t, ON, ON + .35)), lerp(KID['R'], MOM['R'], seg(t, ON, ON + .35)), 0)
    if t < UP: return ('mom',)
    if t < TAKE: return ('momup',)
    if t < GRAB:
        hd = mhead(TAKE); hd = (hd[0], hd[1] - .78 * MOM['R']); h = kh()[1]; w = seg(t, TAKE, TAKE + .35); return ('world', *blend(hd, (h[0] + 6, h[1] - 28), w), MOM['R'], .1 * w)
    if t < ON2: h = mh()[0]; hk = kh()[1]; w = seg(t, GRAB, GRAB + .2); return ('world', *blend((hk[0] + 6, hk[1] - 28), (h[0] - 6, h[1] - 28), w), MOM['R'], -.1)
    if t < ON2 + .35: h = mh()[0]; hd = mhead(t); return ('world', *blend((h[0], h[1] - 28), hd, seg(t, ON2, ON2 + .35)), MOM['R'], 0)
    return ('mom',)

# ============================================================ the lamp, the tree, the baubles
def lamp_rot(t): return kf(t, [(0, 0), (KICK, 0), (KICK + .22, .14), (KICK + .4, .08), (TREE0 - .05, .25), (TREE0 + .3, .42), (WHUMP + .1, 1.0), (WHUMP + .35, 1.5), (WHUMP + .5, 1.44), (WHUMP + .62, 1.5)])
def lamp_pt(d, t): a = lamp_rot(t); return LAMP + d * math.sin(a), -d * math.cos(a)
def draw_lamp(c, t):
    a = lamp_rot(t); c.save(); c.translate(LAMP, 0); c.rotate(a)
    box(c, -55, -26, 110, 26, 'ink', 4); ln(c, [(0, -20), (0, -LAMPH + 120)], 10); ln(c, [(-30, -LAMPH + 140), (0, -LAMPH + 120), (30, -LAMPH + 140)], 6)
    inked(c, [(-85, -LAMPH + 120), (85, -LAMPH + 120), (55, -LAMPH), (-55, -LAMPH)], 'yellow', 7, hard=True); ln(c, [(-70, -LAMPH + 95), (70, -LAMPH + 95)], 4, 'orange', .7)
    c.restore()
TREEA = 1.09
def tree_rot(t): return kf(t, [(0, 0), (KICK + .35, 0), (TREE0, .05), (TREE0 + .35, .22), (WHUMP, TREEA), (WHUMP + .15, TREEA - .07), (WHUMP + .35, TREEA), (WHUMP + .5, TREEA - .02), (WHUMP + .65, TREEA)])
def tree_pt(x, y, t): a = tree_rot(t); dx, dy = x - TREE, y; return TREE + dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
BAUB = [(-150, -150, 'orange'), (130, -190, 'yellow'), (-60, -350, 'brick'), (110, -420, 'paper'), (-100, -560, 'orange'), (50, -610, 'yellow'), (-20, -760, 'brick'), (80, -310, 'teal'), (-160, -290, 'yellow'), (30, -470, 'orange')]
HEADB, ROLLB = 5, 1                                                         # this one lands on Dad's head, this one rolls to Mom
def draw_tree(c, t):
    c.save(); c.translate(TREE, 0); c.rotate(tree_rot(t)); c.translate(-TREE, 0)
    for m in range(4):
        b = -60 - 175 * m; q = 230 - 48 * m; P = [(TREE - q, b), (TREE - q * .6, b - 85), (TREE - q * .22, b - 250), (TREE, b - 300), (TREE + q * .22, b - 250), (TREE + q * .6, b - 85), (TREE + q, b)]; inked(c, P, mix('teal', 'ink', .22 + .07 * m), 8, k=.5)
    for m in range(4): c.new_path(); [c.line_to(TREE - 200 + 48 * m + 380 * u - 90 * m * u, -120 - 175 * m - 70 * u) for u in np.linspace(0, 1, 6)]; stroke(c, 6, 'yellow', .8)   # tinsel
    for k, (u, y, cl) in enumerate(BAUB):
        if (k == HEADB and t > WHUMP) or (k == ROLLB and t > WHUMP - .05): continue
        ell(c, TREE + u, y, 20, 20); fill(c, 'ink'); ell(c, TREE + u, y, 15, 15); fill(c, cl)
    star5_(c, TREE, -925, 54, 'ink'); star5_(c, TREE, -925, 42, 'yellow'); box(c, TREE - 42, -60, 84, 60, 'brick', 6); c.restore()
def rolling(t):
    """the bauble that rolls back to Mom: (x, y, spin) or None"""
    if t < WHUMP - .05: return None
    s0 = tree_pt(TREE + BAUB[ROLLB][0], BAUB[ROLLB][1], WHUMP - .05)
    if t < WHUMP + .35: x, y, u = arc(t, WHUMP - .05, WHUMP + .35, s0, (s0[0] + 40, -20), 60); return x, y, u * 3
    if t < ROLL1:
        u = (t - WHUMP - .35) / (ROLL1 - WHUMP - .35); k = 1 - (1 - u) ** 1.6; x = lerp(s0[0] + 40, mom_foot(ROLL1) + 22, k); return x, -20 - 18 * abs(math.sin(u * 7)) * (1 - u) ** 2, -(s0[0] + 40 - x) / 20
    x = mom_foot(ROLL1) + 22 + 12 * math.sin(clamp((t - ROLL1) / .3) * math.pi); return x, -20, -(s0[0] + 40 - mom_foot(ROLL1) - 22) / 20
def head_bauble(t):
    """the bauble that flies to Dad's head: world point, or 'hat'"""
    if t < WHUMP: return None
    s0 = tree_pt(TREE + BAUB[HEADB][0], BAUB[HEADB][1], WHUMP); d = dhead(WHUMP + .45)
    if t < WHUMP + .45: x, y, u = arc(t, WHUMP, WHUMP + .45, s0, (d[0] + 12, d[1] - DAD['R'] * 1.2), 120); return (x, y)
    return 'hat'
def bauble_hat(c, R):
    c.save(); c.translate(.15 * R, -1.22 * R); c.rotate(.2 + .06 * math.sin(STARW[0])); bauble(c, 0, 0, 24, 'yellow'); c.restore()
STARW = [0.]
def tree_over(c, t):
    """after the fall: a few tree fronds over Dad's lap and the arm of the chair"""
    for k, (u, v) in enumerate(((-120, 40), (40, 70), (170, 20))):
        d = dhead(t); x, y = d[0] + u, d[1] + 230 + v; inked(c, [(x - 110, y + 30), (x - 50, y - 30), (x, y - 60), (x + 50, y - 30), (x + 110, y + 30), (x, y + 10)], mix('teal', 'ink', .25), 7, k=.4)
    c.new_path(); [c.line_to(d[0] - 220 + 440 * u_, d[1] + 260 - 50 * math.sin(u_ * 3)) for u_ in np.linspace(0, 1, 8)]; stroke(c, 6, 'yellow', .85)

# ============================================================ camera
CAMX = [(0, -340), (HAND, -340), (GIVE + .4, -290), (DUCK, -270), (PUNCH, -270), (RUN, -170), (KICK, 210), (WHUMP, 640), (DADW + 1.0, 760), (ROLL1, 340), (WON, 250), (MENU, 200),
        (GRAB, 210), (STAY - .3, 540), (T, 560)]
CAMZ = [(0, 1.12), (HAND, 1.12), (GIVE + .4, 1.14), (DUCK, 1.12), (PUNCH, 1.1), (RUN, 1.08), (KICK, 1.0), (WHUMP, .96), (DADW + 1.0, 1.04), (ROLL1, 1.06), (WON, 1.12), (MENU, 1.14),
        (GRAB, 1.12), (STAY - .3, .95), (T, .96)]
HITS = ((KICK, .15), (WHUMP, .4), (ROLL1, .06))
ZOOM = .84
def camera(t):
    z = spline(t, CAMZ) * ZOOM; q = sum(a * math.exp(-(t - t0) * 7) for t0, a in HITS if t >= t0); z *= 1 + .014 * q; y = -540 / z
    cx = clamp(spline(t, CAMX) + 5 * math.sin(t * .7), X0 + 545 / z, X1 - 545 / z)
    return Cam(cx, y, z, 3 * q * math.sin(t * 53), 3 * q * math.sin(t * 44 + 1))

# ============================================================ live parts of the set
def window_snow(c, t):
    x, y, ww, wh = WIN; c.save(); c.rectangle(x, y, ww, wh); c.clip()
    for k in range(16): r = random.Random(k + 7); px = x + (r.uniform(0, ww) + 25 * math.sin(t * .8 + k)) % ww; py = y + (r.uniform(0, wh) + t * (30 + 25 * r.random())) % wh; ell(c, px, py, 5, 5); fill(c, (1, 1, 1), .95)
    bx = x + (120 + t * 26) % (ww + 200) - 100; by = y + 200 + 20 * math.sin(t * 2)                        # a little bird crossing the sky
    for e in (-1, 1): c.new_path(); c.move_to(bx, by); c.line_to(bx + e * 22, by - 12 * math.sin(t * 9) - 4); stroke(c, 5)
    c.restore()
def fx(c, t):
    def rays(t0, x, y, r0, r1, n=9, cl='yellow', d=.32, a0=-2.9, a1=-.24):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): a = lerp(a0, a1, k / (n - 1)); p0 = lerp(r0, r1, ease(u)); p1 = lerp(r0, r1, ease(min(1, u * 1.7))) + 10; [ln(c, [(x + p0 * math.cos(a), y + p0 * math.sin(a)), (x + p1 * math.cos(a), y + p1 * math.sin(a))], w * (1 - u * .6), q) for w, q in ((15, 'ink'), (8, cl))]
    def dust(t0, x, y, n=8, s=1, d=.55, cl='paper'):
        u = (t - t0) / d
        if 0 < u < 1:
            for k in range(n): r = random.Random(k + int(t0 * 10)); a = -math.pi * r.random(); q = 110 * s * (1 - (1 - u) ** 2) * r.uniform(.5, 1.2); R = 26 * s * r.uniform(.5, 1) * (1 - u); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R + 3, R + 3); fill(c, 'ink', .6 * (1 - u)); ell(c, x + q * 1.6 * math.cos(a), y + q * .5 * math.sin(a), R, R); fill(c, cl, .9)
    d = dhead(t); m = mhead(t); k = khead(t)
    if t < WHUMP:                                                          # Dad's zzz
        for j in range(3):
            u = ((t * .45) + j / 3) % 1; c.save(); c.translate(d[0] + 70 + 60 * u, d[1] - 90 - 150 * u); c.select_font_face('Anton'); c.set_font_size(34 + 26 * u); c.move_to(0, 0); c.text_path('z')
            c.set_source_rgba(*C['ink'], .8 * math.sin(math.pi * u)); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgba(*C['paper'], math.sin(math.pi * u)); c.fill(); c.restore()
    rays(DUCK, m[0], m[1] - 40, 90, 160, 9, 'paper'); rays(KICK, LAMP + 30, -330, 60, 130, 9); rays(WHUMP, CHAIR - 80, -420, 100, 190, 11, 'paper', .4); rays(DADW, d[0], d[1] - 40, 90, 150, 9, 'yellow', .35)
    rays(ROLL1, mom_foot(ROLL1) + 22, -30, 40, 90, 7, 'paper', .3); rays(WON, m[0], m[1] - 60, 110, 180, 11, 'yellow', .5, -3.1, 0); rays(MENU, k[0], k[1] - 40, 90, 140, 7, 'paper', .35)
    if PUNCH - .1 < t < PUNCH + 1.5:                                       # swish lines behind the punches
        for j, t0 in enumerate((PUNCH, PUNCH + .55, PUNCH + 1.1)):
            u = (t - t0) / .3
            if 0 < u < 1:
                h = hands_world(MOM, mom_p(t)[0], mom_x(t), 0)[0 if j != 1 else 1]
                for i in range(3): ln(c, [(h[0] + 60 + 40 * i, h[1] - 30 + 30 * i), (h[0] + 150 + 40 * i, h[1] - 30 + 30 * i)], 6, 'ink', .6 * (1 - u))
    if RUN < t < RUN + 1.35:                                               # speed lines behind running Mom
        for j in range(3): ln(c, [(mom_x(t) - 110 - 40 * j, -380 + 70 * j), (mom_x(t) - 230 - 40 * j, -380 + 70 * j)], 6, 'ink', .45)
    if WHUMP < t < WHUMP + 1.2:                                            # needles + tinsel bits floating down
        u = (t - WHUMP) / 1.2
        for j in range(9): r = random.Random(j); x = CHAIR - 260 + r.uniform(0, 520) + 30 * math.sin(t * 4 + j); y = -620 + 520 * u * r.uniform(.6, 1.1); ln(c, [(x, y), (x + 14, y + 8)], 5, ('teal', 'yellow')[j % 2], 1 - u)
    if WON < t < WON + 1.4: [star5_(c, m[0] + e * 150, m[1] - 120 - 20 * math.sin(t * 5 + e), 18, 'yellow', 1 - (t - WON) / 1.4) for e in (-1, 1)]
    dust(WHUMP, CHAIR - 60, -60, 10, .9); dust(WHUMP + .35, LAMP + 400, -10, 7, .6); dust(KICK + .1, LAMP, -10, 5, .4)

# ============================================================ frame
BG = None
def render_t(t):
    global BG
    if BG is None: BG = world()
    cam = camera(t); z = cam.z; x0, y0 = cam.cx - (W / 2 + cam.sx) / z, cam.cy - (H / 2 + cam.sy) / z; k = SC / z; M_ = np.float32([[k, 0, (x0 - X0) * SC], [0, k, (y0 - TOP + 60) * SC]]); out = cv2.warpAffine(BG, M_, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); vis = lambda a, b: b > cam.cx - 620 / z and a < cam.cx + 620 / z
    def lay(fn, a, b, c_, d, **kw):
        if vis(a, c_): L = Layer(cam, a, b, c_, d); fn(L.c); L.paint(out, **kw)
    prop = dict(rim=.24, shade=.2, lit=1.0)
    lay(lambda c: window_snow(c, t), WIN[0], WIN[1], WIN[0] + WIN[2], WIN[1] + WIN[3], rim=0, shade=0, lit=1)
    glow(out, cam, WIN[0] + 400, WIN[1] + 150, 170, 'yellow', .18)
    front = t >= TREE0
    def tree_layer(): lay(lambda c: draw_tree(c, t), TREE - 300, -1100, TREE + 1100, 20, **prop)
    if not front: tree_layer()
    for j in range(10):
        if t > WHUMP + .3: break
        on = .5 + .5 * math.sin(t * 2.4 + j * 2.1); x_, y_ = tree_pt(TREE + (j % 5 - 2) * 80 * (1 - j / 14), -160 - 72 * j, t); glow(out, cam, x_, y_, 34, ('yellow', 'orange', 'paper')[j % 3], .1 + .22 * on)
    # ---- Dad asleep in his armchair
    dp_, _ = dad_p(t); hb = head_bauble(t); STARW[0] = t * 5
    lay(lambda c: draw_char(c, DAD, dp_, CHAIR, DADY, None, lag(DAD, dad_p, dad_x, t, DY), hat=bauble_hat if hb == 'hat' else None), CHAIR - 460, -1000, CHAIR + 460, 140, **prop)
    lay(armchair_front, CHAIR - 260, -380, CHAIR + 260, 0, **prop)
    if front: tree_layer()
    if t > WHUMP: lay(lambda c: tree_over(c, t), CHAIR - 400, -500, CHAIR + 400, -60, **prop)
    if isinstance(hb, tuple): lay(lambda c: bauble(c, hb[0], hb[1], 24, 'yellow', t * 9), hb[0] - 60, hb[1] - 60, hb[0] + 60, hb[1] + 60, **prop)
    # ---- the lamp (+ its light while it stands)
    if lamp_rot(t) < .5: glow(out, cam, *lamp_pt(LAMPH - 60, t), 220, 'yellow', .2 * (1 - lamp_rot(t) / .5))
    lay(lambda c: draw_lamp(c, t), LAMP - 200, -LAMPH - 40, LAMP + LAMPH + 100, 30, **prop)
    rb = rolling(t)
    if rb: soft_shadow(out, cam, rb[0], 2, 28, 7, .3); lay(lambda c: bauble(c, rb[0], rb[1], 20, BAUB[ROLLB][2], rb[2]), rb[0] - 60, rb[1] - 60, rb[0] + 60, rb[1] + 40, **prop)
    # ---- Mom (+ the headset)
    mp, mf = mom_p(t); mx = mom_x(t); hs = headset(t)
    hat_m = (lambda c, R: visor(c, 0, -.06 * R, R, clamp(mp['yaw'], -1, 1))) if hs[0] == 'mom' else (lambda c, R: visor(c, 0, -.06 * R, R, clamp(mp['yaw'], -1, 1), up=True)) if hs[0] == 'momup' else None
    soft_shadow(out, cam, mx, 6, 100, 20, .3); lay(lambda c: draw_char(c, MOM, mp, mx, 0, mf, lag(MOM, mom_p, mom_x, t), hat=hat_m, back=WON - .2 < t < TAKE - .1), mx - 460, -950, mx + 460, 140, **prop)
    # ---- the kid
    kp, kf_ = kid_p(t); kx = kid_x(t); hat_k = (lambda c, R: visor(c, 0, .02 * R, R, clamp(kp['yaw'], -1, 1))) if hs[0] == 'kid' else None
    soft_shadow(out, cam, kx + 10, 6, 80, 18, .35); lay(lambda c: draw_char(c, KID, kp, kx, 0, kf_, lag(KID, kid_p, kid_x, t), hat=hat_k, back=HAND - .3 < t < HAND + .2 or TAKE + .2 < t < MENU - .1), kx - 400, -800, kx + 420, 140, **prop)
    if hs[0] == 'world': lay(lambda c: visor(c, hs[1], hs[2], hs[3], 0, hs[4]), hs[1] - 130, hs[2] - 90, hs[1] + 130, hs[2] + 90, **prop)
    L = Layer(cam, cam.cx - 700, cam.cy - 1100, cam.cx + 700, cam.cy + 1100); fx(L.c, t); L.paint(out, rim=0, shade=0)
    return np.clip(out, 0, 255)

# ============================================================ comic words
def screen(c, x, y, e, life):
    """what's inside the headset: the start menu"""
    k = spring(e, .22, .5) * (1 - seg(e, life - .12, life))
    if k < .02: return
    c.save(); c.translate(clamp(x, 260, W - 280), clamp(y, 330, 1380)); c.scale(k, k); c.rotate(.04); w, h = 380, 210
    c.new_path(); c.move_to(-w / 2 + 30, h / 2 - 6); c.line_to(-w / 2 - 40, h / 2 + 90); c.line_to(-w / 2 + 100, h / 2 - 6); c.close_path(); c.set_source_rgb(*C['ink']); c.fill()
    c.new_path(); c.rectangle(-w / 2 + 8, -h / 2 + 12, w, h); c.set_source_rgba(*C['ink'], .35); c.fill()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*C['ink']); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(*mix('navy', 'teal', .35)); c.fill()
    c.select_font_face('Anton'); c.set_font_size(34); s = 'MAIN MENU'; ex = c.text_extents(s); c.move_to(-ex.width / 2 - ex.x_bearing, -h / 2 + 50); c.set_source_rgb(*mix('teal', 'paper', .6)); c.show_text(s)
    c.new_path(); c.rectangle(-140, -12, 280, 84); c.set_source_rgb(*C['yellow']); c.fill_preserve(); c.set_source_rgb(*C['ink']); c.set_line_width(6); c.stroke()
    c.set_font_size(52); s = 'START'; ex = c.text_extents(s); c.move_to(-ex.width / 2 - ex.x_bearing + 16, 30 + ex.height / 2); c.set_source_rgb(*C['ink']); c.show_text(s)
    c.new_path(); c.move_to(-112, 12); c.line_to(-112, 48); c.line_to(-82, 30); c.close_path(); c.fill(); c.restore()
def comic_words(c, t):
    cam = camera(t); hf = dict(KID=(khead, KID), MOM=(mhead, MOM), DAD=(dhead, DAD))
    for a, b, s in TAGS:
        if a <= t < b: tag(c, s, (t - a) * SLOW, (b - a) * SLOW)
    for a, b, s, who, rot, size in SFXW:
        if a <= t < b:
            if who == 'duck': m = mhead(t); x, y = cam.px(m[0] + 230, m[1] - 120)
            elif who == 'kick': x, y = cam.px(LAMP + 120, -600)
            else: x, y = cam.px(CHAIR - 120, -820)
            sfx_word(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, rot, size)
    if MENU - .2 <= t < GRAB:
        hs = headset(t)
        if hs[0] == 'world': x, y = cam.px(hs[1], hs[2]); screen(c, x + 220, y - 660, (t - MENU + .2) * SLOW, (GRAB - MENU + .2) * SLOW)
    for who, a, b, s, shout in BUBBLES:
        if a <= t < b:
            f, ch = hf[who]; h = f(t); up = ch['R'] * (1.25 if who != 'DAD' or t < WHUMP else 1.7); x, y = cam.px(h[0], h[1] - up)
            if who == 'KID' and s.startswith('That'): x -= 60
            bubble(c, x, y, s, (t - a) * SLOW, (b - a) * SLOW, shout)
VIG = None; GR = None
def blur_amt(t): return 5 if (DUCK - .05 < t < DUCK + .25 or PUNCH - .05 < t < PUNCH + 1.3 or RUN < t < RUN + 1.3 or KICK - .1 < t < WHUMP + .5) else 1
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
    if m == 'test': [cv2.imwrite(f'out/f{float(f):05.2f}.png', render(int(round(float(f) * FPS * SLOWF)))[..., :3]) for f in sys.argv[2:]]
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        world(); n = 8; st = -(-N // n); jobs = [(i, i * st, min(N, (i + 1) * st)) for i in range(n)]; run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i, a, b in jobs:
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a), str(b)], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n)); subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/_c.txt -c copy out/_silent_vr.mp4'.split(), check=True)
