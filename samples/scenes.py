import sys, os
from lib import *
D = json.load(open('vo/dur.json')); SC = {}
def starts(sid, gaps):
    t = 0; out = []
    for i, g in enumerate(gaps): t += g; out.append(round(t, 2)); t += D[f'{sid}_{i}']
    return out, t
def reg(sid, name, T, draw, V=None, caps=(), cap=None, ev=(), mus=None, hold=2, mg=.13): SC[sid] = dict(name=name, T=T, draw=draw, V=V, caps=caps, cap=cap or {}, ev=ev, mus=mus, hold=hold, mg=mg)
_bg = {}
def cache(k, fn):
    if k not in _bg: _bg[k] = fn()
    return _bg[k]
def nod(V, n, t): return .03 * V.env(n, t)
FL = 1330                                                                             # floor line used by most sets

# 01 ------------------------------------------------------------ PAPER CUT-OUT: who left the light on
s, e = starts('01', (.35, 1.75)); V1 = Voice('01', s); a1 = s[0] + D['01_0']; CLK, CRSH, ON = a1 + .28, a1 + 1.0, e + .25; T1 = ON + 1.7
P1 = dict(bg='#F6E7CB', ink='#2E2A3B', a='#E4572E', b='#3D4F7C', c='#2A9D8F', d='#F2B134', skin='#D9935F', hair='#2E2A3B', white='#FFF9EC', mouth='#7A2230', tongue='#F0846A', nose='#C47D4B', wall='#F3CFA0', floor='#C98A5B', sofa='#2A9D8F', wood='#A9683F')
DAD1 = dict(hw=.135, hh=.12, hn=3.2, jaw=.12, bt=.13, bb=.20, bh=.40, ll=.10, al=.26, aw=.06, lw=.06, hair='bald', stache=1, nose='big', trim='white', er=.03, egap=.055)
KID1 = dict(hw=.25, hh=.235, hn=2.1, bt=.10, bb=.14, bh=.27, ll=.13, al=.22, aw=.06, lw=.07, hair='spiky', shirt='d', er=.055, egap=.10, foot=.09)
def bg1():
    o = O(); o.f(R(-40, -40, W + 80, FL + 40), 'wall', mv=0); [o.f(R(-20 + 200 * i, -40, 90, FL + 40), '#F0C48E', mv=0, sm=1) for i in range(6)]; o.f(R(-40, FL, W + 80, 700), 'floor', mv=0); o.f(R(-40, FL - 40, W + 80, 46), 'white', mv=0)
    o.f(R(90, 520, 230, 280, 8), 'wood', mv=0); o.f(R(116, 546, 178, 228), '#BFE3E0', mv=0); o.f(E(205, 700, 60, 60), 'd', mv=0); o.f(B([(116, 774), (160, 690), (220, 730), (294, 660), (294, 774)], 5), 'c', mv=0)
    o.f(R(560, 1010, 470, 250, 60), 'sofa', mv=0); o.f(R(530, 1130, 90, 200, 36), '#23847A', mv=0); o.f(R(970, 1130, 90, 200, 36), '#23847A', mv=0); o.f(R(600, 1170, 390, 130, 26), '#34B3A4', mv=0); return st_paper(o, P1, None, 1)
def draw1(t, k):
    im = cache('01', bg1); dark = CLK <= t < ON; o = O(); sw = .10 * math.sin(t * 2.6)
    bx, by = 330 + 330 * math.sin(sw), 560; 
    if not dark: o.f(np.array([(bx - 60, by + 40), (bx + 60, by + 40), (bx + 330, FL + 60), (bx - 330, FL + 60)]), '#FBE7B0', sm=1, mv=0)
    o.l([(330, -20), (bx, by - 60)], 7, 'ink'); o.f(E(bx, by + 34, 34, 40), '#FFE98A' if not dark else '#8C86A0'); o.f(np.array([(bx - 100, by + 20), (bx - 40, by - 70), (bx + 40, by - 70), (bx + 100, by + 20)]), 'a')
    person(o, KID1, 800, 1210, 420, sit=1, turn=-.55, look=(-1, -.2) if t < CLK else (-1, .4), lid=.75 if t > ON else 1, brow=-.1, ms=0 if t < ON else -.2, L=(-.07, .16), Rr=(.05, .16)); o.f(R(690, 1090, 110, 84, 6), 'b'); o.f(R(698, 1098, 94, 68, 4), 'white')
    if t < CLK + .05:
        g = V1.env(0, t); wag = math.sin(t * 15) * .03 * (g > .1); rch = seg(t, a1, CLK); person(o, DAD1, 330, FL + 90, 830, turn=.4 * (1 - 2 * rch), look=(1 - 2 * rch, 0), lean=.05 * g - .04 * rch, sq=.02 * math.sin(t * 9) * g, brow=-.9, mo=g, ms=-.5, Rr=(lerp(.17, -.12, rch), lerp(-.10, -.16, rch) + wag), L=(-.16, .10 - .28 * rch))
    elif dark: pass
    else: o.f(E(330, FL + 70, 250, 60), '#A9683F', sm=1); person(o, DAD1, 330, FL + 120, 640, sit=1, lean=-.12, look=(1, -.3), lid=.6, brow=.6, ms=-.7, L=(-.24, .16), Rr=(.24, .16), hat=lambda o, G, hw, hh: (o.f(G(B([(-hw * 1.1, -hh * .45), (-hw * .95, -hh * 1.5), (hw * .95, -hh * 1.5), (hw * 1.1, -hh * .45)], 5, )), 'c'), o.l(G([(hw * 1.0, -hh * 1.1), (hw * 1.75, -hh * 1.3)]), 26, 'ink'))); [o.f(E(330 + 150 * math.cos(t * 4 + i * 2.1), 800 + 26 * math.sin(t * 4 + i * 2.1), 20, 20, .7), 'd') for i in range(3)]
    im = st_paper(o, P1, im, k)
    if dark:
        im = im * .10 + np.array([58, 30, 22]) * .9; q = O(); up = t < CRSH; ey = 760 if up else 1190; bl = .15 if (t * 1.3) % 1 < .08 else 1
        for x_, y_, r in ((300, ey, 27), (376, ey, 27), (752, 985, 25), (838, 985, 25)): q.f(E(x_, y_, r, r * 1.15 * bl), 'white', mv=0); q.f(E(x_ + (8 if x_ < 500 else -8), y_ + 2, 11, 12 * bl), 'ink', sm=1)
        if up: q.l([(265, ey - 48), (330, ey - 36)], 11, 'white'); q.l([(350, ey - 36), (412, ey - 48)], 11, 'white')
        g = V1.env(1, t)
        if g > .1: q.f(E(338, ey + 92, 34, 12 + 34 * g), 'white')
        im = st_paper(q, P1, im, k)
        if 0 < t - CRSH < .4: u = (t - CRSH) / .4; q = O(); a = np.linspace(0, 2 * pi, 24, endpoint=False); r = np.where(np.arange(24) % 2, 130, 250) * ease(u * 3); q.f(np.stack([330 + r * np.cos(a), 1080 + r * np.sin(a)], 1), 'd'); im = st_paper(q, P1, im, k); im = text(im, 'DHADAAM!', 330, 1080, 92, hx('E4572E'), rot=-.1, stroke=10, sc=hx('FFF9EC'))
    return im
reg('01', 'PAPER CUT-OUT', T1, draw1, V1, ['Light kisne khuli chhodi? Bijli muft hai kya?', 'Aah! Light kisne BAND ki?!'], dict(font='Baloo 2', col='FFF9EC', box='2E2A3B'), [(CLK, 'click', .8), (CRSH, 'crash', .9), (ON, 'click', .8), (ON + .5, 'sad', .35)], 'folk', 3)

# 03 ------------------------------------------------------------ FELT: too quiet
s, e = starts('03', (.4, .25, .3, .45)); V3 = Voice('03', s); STEP3 = s[3] + D['03_3'] + .1; T3 = STEP3 + 2.0
P3 = dict(bg='#EFE3D0', ink='#3D3A4B', a='#D9695F', b='#7FA68A', c='#E9B44C', skin='#B98A62', mz='#E9CFAE', kid='#D9A878', white='#FBF6EC', mouth='#6A3038', tongue='#E08A80', wall='#A9C9BE', floor='#D8B58C')
def bear(o, x, y, s, fur, shirt, look=(0, 0), lid=1., brow=0, mo=0, lean=0, arms=((-.5, .5), (.5, .5)), bow=False, sq=0):
    """egg body, big round head, small ears: no legs, sits like a toy"""
    Tm = lambda P: xf(np.asarray(P, float) * (s * (1 - sq * .5), s * (1 + sq)), x, y, lean); U = o.T; o.T = Tm
    [o.f(E(e * .30, -.02, .17, .13), fur) for e in (-1, 1)]; o.f(E(0, -.42, .44, .46, 2.2), shirt); [(o.f(E(e * .37, -1.52, .15, .15), fur), o.f(E(e * .37, -1.51, .085, .085), 'mz', sm=1)) for e in (-1, 1)]
    for e, (ax, ay) in zip((-1, 1), arms): o.f(limb((e * .33, -.68), (e * .48, -.5), (ax, -ay), .20, .19), fur)
    o.f(E(0, -1.16, .52, .44, 2.3), fur); lx, ly = look[0] * .06, look[1] * .05; o.f(E(lx * 1.4, -1.03 + ly, .25, .19), 'mz'); o.f(E(lx * 1.7, -1.12 + ly, .08, .055), 'ink', sm=1)
    for e in (-1, 1): r = .052; o.f(E(e * .22 + lx, -1.24 + ly, r, r * 1.15 * lid), 'ink', sm=1); o.f(E(e * .22 + lx - .018, -1.262 + ly, .015, .015), 'white', sm=1); o.l([(e * .22 + lx - .08, -1.36 + ly - brow * .05 * e), (e * .22 + lx + .08, -1.36 + ly + brow * .05 * e)], .035 * s, 'ink')
    if mo > .08: o.f(E(lx * 1.6, -.95 + ly, .07, .03 + .06 * mo), 'mouth', sm=1)
    else: o.l(B([(lx * 1.6 - .07, -.965 + ly), (lx * 1.6, -.94 + ly), (lx * 1.6 + .07, -.965 + ly)], 5, False), .022 * s, 'ink')
    if bow: [o.f(np.array([(.30, -1.54), (.30 + e * .19, -1.66), (.30 + e * .19, -1.44)]), 'c') for e in (-1, 1)]; o.f(E(.30, -1.54, .05, .05), 'a', sm=1)
    o.T = U
def bg3():
    o = O(); o.f(R(-60, -60, W + 120, FL + 60), 'wall', st=0); o.f(R(-60, FL, W + 120, 700), 'floor'); o.f(R(-60, FL - 36, W + 120, 40), 'white', st=0); o.f(E(520, FL + 230, 520, 120), 'a'); o.f(E(520, FL + 230, 430, 90), 'c')
    o.f(R(110, 380, 260, 300, 30), 'white'); o.f(R(138, 408, 204, 244, 20), '#BFDDE6'); o.f(E(240, 520, 46, 46), 'c'); [o.f(E(420 + 170 * i, 300, 42, 34), ('a', 'c', 'b', 'a')[i]) for i in range(4)]; return st_felt(o, P3, None, 1)
def scrib(o, t):
    r = np.random.default_rng(4)
    for i, c in enumerate(('#D9544A', '#3B6FB5', '#E09A25', '#5A9A5F')): a = np.linspace(0, 13 + 2 * i, 90); o.l(np.stack([760 + 60 * (i - 1.5) + (70 + 9 * a) * np.cos(a * 1.1 + i) * .8, 840 + 50 * math.sin(i * 2) + (60 + 8 * a) * np.sin(a + i)], 1), 15, c)
    o.f(E(760, 640, 60, 60), 'c'); [o.l([(760 + 80 * math.cos(a), 640 + 80 * math.sin(a)), (760 + 120 * math.cos(a), 640 + 120 * math.sin(a))], 13, 'c') for a in np.linspace(0, 6.28, 9)[:-1]]
def draw3(t, k):
    im = cache('03', bg3); o = O(); u = seg(t, STEP3, STEP3 + .5); scrib(o, t); g0, g2 = V3.env(0, t) if t < s3[1] else 0, V3.env(2, t); g1 = max(V3.env(1, t), V3.env(3, t)); shock = t > STEP3 + .45; sh = 6 * math.sin(t * 40) * (s3[1] < t < s3[1] + 1)
    o.f(R(520 - 0 * u, 560, 480, 560, 26), 'white') if t < STEP3 and False else None
    bear(o, 285, FL + 230, 440, 'skin', 'b', look=(1, -.1), lid=1.5 if shock else 1, brow=.9 if shock else -.5 * (t > s3[2]), mo=max(g0, g2, .9 * shock), arms=((-.62, .52), (.58, .62)) if not shock else ((-.62, 1.05), (.6, 1.12)), bow=True, sq=.05 * spr(t, STEP3 + .45) - .05 * shock + .01 * math.sin(t * 2.4))
    x = 795 + 70 * u; bear(o, x + sh, FL + 215, 335, 'kid', 'c', look=(-.9, .1) if t < s3[3] else (-.3 + .6 * u, .5), lid=1.25 if t < s3[2] else 1, brow=.7, mo=g1, arms=((-.68, 1.30), (.72, 1.30)) if t < STEP3 else ((-.5, .3), (.5, .3)), sq=.02 * math.sin(t * 6)); return st_felt(o, P3, im, k)
s3 = s; reg('03', 'FELT TOYS', T3, draw3, V3, ['Why is it so QUIET?', 'Nothing happened!', "I didn't ask what happened.", "Okay... don't look at the wall."], dict(font='Fredoka', col='3D3A4B', box='FBF6EC'), [(STEP3 + .1, 'whoosh', .5), (STEP3 + .5, 'boing', .6)], 'lofi', 3)

# 04 ------------------------------------------------------------ RUBBER HOSE: the piano (wordless)
P4 = dict(bg='#EADFC8', ink='#1C1A1A', a='#B23A2E', b='#6F8F86', c='#D9A441', skin='#F2E6CF', hair='#1C1A1A', white='#FBF5E6', mouth='#3A1512', tongue='#C4574B', nose='#D98C6A', blush='#E3A88C')
MAN4 = dict(hw=.125, hh=.17, hn=2.5, jaw=.18, bt=.10, bb=.15, bh=.27, ll=.29, al=.34, aw=.032, lw=.036, hand=.045, foot=.12, hair='tuft', eye='pie', er=.045, egap=.055, nose='big', stache=1, trim='c', shoe='b')
T4 = 6.6; BT = .42; SM = 3.36
def draw4(t, k):
    b = abs(math.sin(pi * t / BT)); bq = (b - .5) * .10; o = O(); sx = (t * 230) % 1300
    o.f(R(-20, -20, W + 40, 1420), '#DCD9C2', ow=0, sm=1); o.f(E(850, 380, 105, 105 * (1 + bq)), 'c'); [o.l([(850 + 130 * math.cos(a), 380 + 130 * math.sin(a)), (850 + (165 + 20 * b) * math.cos(a), 380 + (165 + 20 * b) * math.sin(a))], 10, 'c') for a in np.linspace(0, 6.28, 13)[:-1] + t * .5]
    [o.f(E(850 + e * 34, 370, 9, 20 if (t % 2) > .15 else 3), 'ink', sm=1) for e in (-1, 1)]; o.l(B([(805, 405), (850, 440), (895, 405)], 6, False), 8, 'ink')
    if t > SM + .9: sx = ((SM + .9) * 230 + (t - SM - .9) * 230) % 1300
    for i, (x0, w, h, cc) in enumerate(((0, 300, 560, 'a'), (330, 250, 700, 'b'), (620, 330, 480, 'white'), (980, 280, 640, 'c'))):
        for j in (0, 1300): x = x0 - sx + j; hh = h * (1 + bq * (1 if i % 2 else -1)); lean = 14 * math.sin(pi * t / BT + i); o.f(B([(x, 1400), (x + lean, 1400 - hh), (x + w + lean, 1400 - hh), (x + w, 1400)], 3) if 0 else np.array([(x, 1400), (x + lean, 1400 - hh), (x + w + lean, 1400 - hh), (x + w, 1400)]), cc); o.f(np.array([(x - 25 + lean, 1400 - hh), (x + w / 2 + lean, 1270 - hh), (x + w + 25 + lean, 1400 - hh)]), 'ink'); [o.f(R(x + w * .16 + lean * .6 + u * w * .4, 1400 - hh * .75, w * .26, hh * .2, 14), 'white') for u in (0, 1)]; o.f(R(x + w * .36, 1400 - hh * .3, w * .28, hh * .3), 'b' if cc != 'b' else 'a')
    o.f(R(-20, 1390, W + 40, 560), '#CBB894'); o.l([(-20, 1470), (W + 20, 1470)], 7, 'ink')
    if t < SM:
        u = seg(t, 1.5, SM); u > .01 and o.f(E(540, 1530, 60 + 230 * u, 16 + 34 * u), '#8E7C5E', ow=0, sm=1); st = 2 * pi * t / (2 * BT); hp = .03 * b; tip = bump(t, .8, .8)
        person(o, MAN4, 540, 1520, 820, step=st, hop=hp, turn=.5, look=(1, 0) if t < 2.6 else (.2, -1), lid=1 if t < 2.6 else 1.3, sq=bq, ms=.9, mo=0, lean=.05 * math.sin(st), L=(-.22 - .1 * math.sin(st), .10 - .06 * math.cos(st)), Rr=(.22 + .1 * math.sin(st) - .18 * tip, .10 - .42 * tip), hat=lambda o, G, hw, hh: (o.f(G(R(-hw * 1.25, -hh * 1.12 - tip * 70 - b * 16, hw * 2.5, hh * .16, 8)), 'ink'), o.f(G(R(-hw * .8, -hh * 1.85 - tip * 70 - b * 16, hw * 1.6, hh * .78, 14)), 'a')))
        [(o.l(B([(660 + 50 * i + 30 * ((t * 1.5 + i / 2) % 1), 760 - 160 * ((t * 1.5 + i / 2) % 1)), (672 + 50 * i, 720 - 160 * ((t * 1.5 + i / 2) % 1))], 3, False), 9, 'ink'), o.f(E(655 + 50 * i + 30 * ((t * 1.5 + i / 2) % 1), 765 - 160 * ((t * 1.5 + i / 2) % 1), 15, 11), 'ink', sm=1)) for i in range(2)]
        f = (t - (SM - .42)) / .42
        if f > 0: y = lerp(-500, 1290, f * f); piano(o, 540, y, 1.0 + .25 * f, 0)
    else:
        q = t - SM; sq = math.exp(-q * 7) * math.cos(q * 24); piano(o, 540, 1500, 1 - .4 * sq, 1 + .25 * sq, brk=True)
        up = spr(t, SM + .75, 2.2, .4)
        if up > .02:
            y = 1500 - 360 * up; hd = E(540, y, 130, 150, 2.5); wob = .06 * math.sin(t * 9); o.T = lambda P: xf(np.asarray(P), rot=wob, about=(540, 1500)); [o.f(E(540 + e * 128, y, 24, 34), 'skin') for e in (-1, 1)]; o.f(hd, 'skin'); o.f(B([(500, y - 140), (470, y - 230), (545, y - 190), (590, y - 240), (590, y - 140)], 5), 'ink')
            for e in (-1, 1): o.f(E(540 + e * 50, y - 40, 40, 48), 'white'); a = np.linspace(0, 12, 40); o.l(np.stack([540 + e * 50 + a * 2.6 * np.cos(a + t * 8 * e), y - 40 + a * 2.9 * np.sin(a + t * 8 * e)], 1), 6, 'ink')
            o.f(R(540 - 104, y + 44, 208, 62, 18), 'white'); [o.l([(540 - 104 + 30 * i, y + 46), (540 - 104 + 30 * i, y + 104)], 5, 'ink') for i in range(1, 7)]; [o.f(R(540 - 104 + 30 * i - 9, y + 44, 18, 36), 'ink', sm=1) for i in (1, 2, 4, 5, 6)]; o.T = None
    w = (1.4 * math.sin(k * 2.1), 1.4 * math.cos(k * 1.7)); im = st_hose(o, P4, None, k); im = cv2.warpAffine(im, np.float32([[1, 0, w[0]], [0, 1, w[1]]]), (W, H), borderMode=cv2.BORDER_REPLICATE); X, Y = cache('v4', lambda: np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H))); im = im * (1 - .38 * np.clip(np.hypot(X * .8, Y * .9) - .45, 0, 1))[..., None]; r = random.Random(k); g = np.roll(noise('gr4', sig=.4, seed=30), (r.randrange(900), r.randrange(900)), (0, 1)); im += f3(g) * 6
    for _ in range(2): x = r.randrange(W); im[:, x:x + 2] += 30 * (r.random() < .5)
    return im
def piano(o, x, y, sx, sy, brk=False):
    sy = sy or 1; q = lambda P: (np.asarray(P, float) * (sx, sy)) + (x, y); o.f(q(R(-250, -400, 500, 400, 20)), 'a'); o.f(q(R(-280, -430, 560, 46, 14)), 'ink'); o.f(q(R(-275, -200, 550, 40)), 'c'); o.f(q(R(-262, -168, 524, 62)), 'white'); [o.l(q([(-262 + 52 * i, -168), (-262 + 52 * i, -106)]), 5, 'ink') for i in range(1, 10)]; [o.f(q(R(-262 + 52 * i - 13, -168, 26, 36)), 'ink', sm=1) for i in (1, 2, 4, 5, 6, 8, 9)]
    if brk: [o.f(q(xf(R(-30, -14, 90, 26, 4), 180 * e, -30 - 20 * i, .5 * e + i)), 'a') for i, e in enumerate((-1.5, 1.4, -1.2, 1.7))]
reg('04', 'RUBBER HOSE 1930s', T4, draw4, ev=[(SM, 'crash', 1.0), (SM + .8, 'boing', .7), (SM + 1.4, 'ding', .5), (SM + 1.7, 'ding', .35)] + [(BT * i, 'step', .25) for i in range(8)], mus='swing', mg=.24)

# 05 ------------------------------------------------------------ GEOMETRIC FLAT: Dad the plumber
s, e = starts('05', (.3, 1.75, .4)); V5 = Voice('05', s); a5 = s[0] + D['05_0']; BR = a5 + .3; T5 = e + 1.1
P5 = dict(bg='#FFF3E0', ink='#1F2A44', a='#FF6B4A', b='#1F2A44', c='#2EC4B6', d='#FFC93C', skin='#F2B48A', hair='#1F2A44', white='#FFFFFF', mouth='#7A1F2B', tongue='#FF8E7A', nose='#E89A6C', wall='#FFDFA8', floor='#F7B267')
DAD5 = dict(hw=.13, hh=.13, hn=6, jaw=.0, bt=.17, bb=.17, bh=.40, ll=.20, al=.28, aw=.055, lw=.07, hair='flat', stache=1, nose='tri', er=.028, egap=.052, trim='d')
MOM5 = dict(hw=.11, hh=.13, hn=2.0, bt=.05, bb=.17, bh=.40, ll=.26, al=.25, aw=.035, lw=.035, hair='bun', shirt='c', nose='tri', er=.026, egap=.045)
def draw5(t, k):
    o = O(); br = t - BR; lvl = 1700 - 760 * seg(t, BR + .1, BR + 1.5); fl = br > .9
    o.f(R(-10, -10, W + 20, FL + 10), 'wall', shd=0); o.f(R(-10, FL, W + 20, 700), 'floor', shd=0); [o.f(R(60 + 160 * i, 760 + 160 * j, 150, 150, 10), '#FFE9C4', shd=0) for i in range(6) for j in range(3)]; o.f(R(620, 300, 330, 330, 165), 'c'); o.f(R(650, 330, 270, 270, 135), '#D7F5F0'); o.f(R(560, 1010, 480, 330, 12), 'a'); o.f(R(530, 970, 540, 60, 12), 'white'); o.f(R(640, 940, 260, 40, 14), '#CFE8E5'); o.l([(770, 940), (770, 830), (840, 830), (840, 870)], 26, 'ink'); pipe = [(770, 1030), (770, 1230), (620, 1230), (620, 1340)]; o.f(R(660, 1060, 230, 280), '#C24A30', shd=0); o.l(pipe, 40, 'd')
    if br > 0: r = np.random.default_rng(k); [o.l([(770, 1140), (770 + 420 * math.cos(a) * min(1, br * 4), 1140 + 420 * math.sin(a) * min(1, br * 4))], 24, '#59C9E8') for a in (-2.8, -2.35, -1.9, -1.3, -.7) + r.normal(0, .06, 5)]
    bob = 16 * math.sin(t * 3)
    if not fl:
        g = V5.env(0, t); hit = bump(t, a5 + .02, .3); j = spr(t, BR, 3, .3); person(o, DAD5, 330, FL + 110, 860, turn=.4, look=(1, .2), brow=-.2 + .9 * (br > 0), bh=.6 * (br > 0), lid=1.35 if br > 0 else 1, mo=max(g, .8 * (br > .05)), ms=.8 if br < 0 else -.5, lean=.04 + .16 * hit - .12 * j * (br > 0), Rr=(.27, .02 - .22 * (1 - hit) * (t > s5[0] + .8)), L=(-.17, .12)); h = np.array([330 + 150 + 232, FL - 230]) if 0 else None
        if br < 0: o.l([(560, 880 + 180 * hit), (690, 800 + 260 * hit)], 34, '#8A93A8'); o.f(E(706, 790 + 262 * hit, 46, 46), '#8A93A8'); o.f(E(720, 780 + 262 * hit, 22, 22), 'wall', shd=0)
    else:
        g = V5.env(2, t); tilt = .07 * math.sin(t * 2.3); o.T = lambda P: xf(np.asarray(P), y=bob, rot=tilt, about=(360, lvl)); person(o, DAD5, 350, lvl + 260, 700, look=(.8, -.3), turn=.25, lid=.7, mo=g, ms=-.3, brow=.4, L=(-.22, .12), Rr=(.22, .12)); o.f(E(350, lvl + 6, 230, 66), 'white'); o.f(E(350, lvl - 14, 130, 30), '#C9D6E2', shd=0); [o.f(xf(R(-24, -66, 48, 132, 10), 350 + 205 * math.cos(a), lvl + 6 + 55 * math.sin(a), a), 'd', shd=0) for a in (.5, 2.64, 3.7, 5.7)]; o.T = None
    if br > .5: g = V5.env(1, t); person(o, MOM5, 880, 960 + 6 * math.sin(t * 2), 640, turn=-.45, look=(-1, .5), lid=.55, brow=-.5, mo=g, ms=-.3, L=(-.10, .17), Rr=(.10, .02)); o.f(R(935, 640, 44, 84, 10), 'ink'); o.f(R(690, 948, 380, 46, 10), 'white') 
    if br > 0:
        x = np.linspace(-20, W + 20, 40); o.f(np.concatenate([np.stack([x, lvl + 18 * np.sin(x / 90 + t * 4)], 1), [(W + 20, 2000), (-20, 2000)]]), '#59C9E8', shd=0); o.f(np.concatenate([np.stack([x, lvl + 70 + 16 * np.sin(x / 80 - t * 3.4)], 1), [(W + 20, 2000), (-20, 2000)]]), '#34B1D6', shd=0)
        if fl: dx = 640 + 20 * math.sin(t); o.f(E(dx, lvl + 14 + bob * .6, 60, 38), 'd'); o.f(E(dx + 40, lvl - 26 + bob * .6, 32, 30), 'd'); o.f(E(dx + 52, lvl - 30 + bob * .6, 6, 7), 'ink', sm=1); o.f(np.array([(dx + 66, lvl - 28 + bob * .6), (dx + 96, lvl - 18 + bob * .6), (dx + 66, lvl - 10 + bob * .6)]), 'a')
    return st_geo(o, P5, None, k)
s5 = s; reg('05', 'GEOMETRIC FLAT', T5, draw5, V5, ['Plumber kyun? Main hoon na!', 'Ab bulaoon?', 'Haan... poochh lena, tairna aata hai?'], dict(font='Poppins', col='FFFFFF', box='1F2A44'), [(a5 + .12, 'thud', .8), (BR, 'pop', .8), (BR + .02, 'splash', .8), (BR + .7, 'splash', .35)], 'folk', 1, .11)

# 06 ------------------------------------------------------------ POP COMIC: the thief
s, e = starts('06', (.3, .25, .3, .45)); V6 = Voice('06', s); T6 = e + 1.3; s6 = s
P6 = dict(bg='#FFF4D6', ink='#15131A', a='#F0353B', b='#1E9BD7', c='#FFD60A', d='#1E9BD7', skin='#F6B98C', hair='#15131A', white='#FFFFFF', mouth='#7A1020', tongue='#F0686B', nose='#E79A6A', blush='#F28A7A')
MOM6 = dict(hw=.115, hh=.135, hn=2.0, bt=.09, bb=.10, bh=.33, ll=.27, al=.27, aw=.042, lw=.05, hair='long', shirt='a', pants='ink', er=.032, egap=.052, trim='white')
KID6 = dict(hw=.23, hh=.215, hn=2.6, bt=.11, bb=.12, bh=.29, ll=.17, al=.24, aw=.065, lw=.075, hair='tuft', shirt='b', pants='c', er=.052, egap=.09, foot=.10)
def rays(o, x, y, t, a, b, n=16):
    for i in range(n): u = 2 * pi * i / n + t * .15; o.f(np.array([(x, y), (x + 2000 * math.cos(u), y + 2000 * math.sin(u)), (x + 2000 * math.cos(u + pi / n), y + 2000 * math.sin(u + pi / n))]), a, sm=1, ow=0)
def draw6(t, k):
    o = O(); ph = 3 if t >= s6[3] - .12 else 2 if t >= s6[2] - .12 else 1 if t >= s6[1] - .12 else 0; q = t - (s6[ph] - .12 if ph else 0); pop = 1 + .10 * math.exp(-q * 9) * math.cos(q * 26) if ph else 1
    bgc = ('c', 'b', 'c', 'a')[ph]; o.f(R(-20, -20, W + 40, 2000), bgc, shd=0, ow=0); rays(o, 540, 900, t, {'c': '#FFE85C', 'b': '#4DB4E6', 'a': '#FF5A5F'}[bgc], 0); o.T = lambda P: xf(np.asarray(P), s=pop, about=(540, 1000))
    crumbs = lambda x, y: [o.f(E(x + dx, y + dy, 9, 8), '#B5702E', sm=1) for dx, dy in ((-70, 0), (-40, 26), (52, 8), (76, -16), (10, 34))]
    if ph in (0, 2): g = V6.env(ph, t); person(o, MOM6, 540, 1650, 1330, look=(0, .7), turn=-.15, brow=-.9, mo=g, ms=-.5, lid=.8, lean=.03 * math.sin(t * 5) * (g > .1), L=(-.17, .13), Rr=(.17, .13) if ph else (.20, -.10 + .02 * math.sin(t * 18)))
    if ph == 0: o.f(R(80, 1290, 250, 330, 50), '#CFEAF7'); o.f(R(100, 1250, 210, 60, 18), 'a'); crumbs(205, 1560)
    if ph in (1, 3):
        g = V6.env(ph, t); sw = ph == 3; r = seg(t, s6[3] + 1.05, s6[3] + 1.35) if sw else 0
        res = person(o, KID6, 540, 1650, 1080, look=(.2, -.5) if not sw else (.6 * math.sin(t * 2), -.3), brow=.7 if not sw else -.5, lid=1.3 if not sw else .6, mo=g, ms=.9, bh=.5, tilt=.12 * sw, blush=1, L=(-.23, -.08 + .03 * math.sin(t * 16)) if not sw else (-.17, .12), Rr=(.25, -.16) if not sw else (.20, -.12 - .12 * r)); hc = res['head']; crumbs(hc[0], hc[1] + 175)
        if sw: [o.f(E(hc[0] + 330 * math.cos(a), hc[1] - 80 + 250 * math.sin(a), 34 * (1 + .4 * math.sin(t * 9 + a)), 34 * (1 + .4 * math.sin(t * 9 + a)), .55), 'c') for a in (-2.7, -.5, .3)]; r > .05 and (o.l([(850, hc[1] - 230), (850, 1640)], 12, 'white'), o.f(np.array([(850, hc[1] - 260), (826, hc[1] - 210), (874, hc[1] - 210)]), 'white'), o.f(np.array([(850, 1660), (826, 1612), (874, 1612)]), 'white'))
        else: o.f(B([(700, 520), (760, 470), (960, 470), (1010, 540), (1000, 690), (930, 740), (760, 730), (690, 650)], 5), 'white'); o.f(E(855, 625, 62, 72), 'skin'); o.f(R(790, 592, 130, 44, 20), 'ink', sm=1); [o.f(E(855 + e * 27, 614, 13, 10), 'white', sm=1, ow=0) for e in (-1, 1)]; o.f(B([(790, 592), (800, 535), (855, 512), (910, 535), (920, 592)], 5), 'ink', sm=1); o.l(B([(832, 664), (855, 654), (878, 664)], 5, False), 6, 'ink'); [o.f(E(690 - 34 * i, 760 + 40 * i, 22 - 6 * i, 18 - 5 * i), 'white') for i in range(2)]
    o.T = None; im = st_pop(o, P6, None, k)
    return im
reg('06', 'POP COMIC', T6, draw6, V6, ['WHO ate the last cookie?!', 'A THIEF!', 'What did he look like?', 'Very handsome. About MY height.'], dict(font='Anton', col='15131A', box='FFFFFF'), [(s[1] - .1, 'pop', .6), (s[2] - .1, 'pop', .6), (s[3] - .1, 'pop', .6), (s[3] + 1.15, 'ding', .6)], 'swing', 2, .10)

# 07 ------------------------------------------------------------ SHADOW PUPPETS: the brave king
s, e = starts('07', (.4, .35, .45, .75)); V7 = Voice('07', s); T7 = e + 1.2; s7 = s
P7 = dict(bg='#FFD27A', ink='#140F1C', cut='#FFD27A')
def bg7(sc):
    top, bot = ((hx('F08A3C'), hx('FFE09A')), (hx('5B3A6E'), hx('F2A25C')), (hx('B8405E'), hx('FFC98A')))[sc]; y = np.linspace(0, 1, H)[:, None, None]; im = np.ones((H, W, 3), np.float32) * ((1 - y) * bgr(top) + y * bgr(bot)); X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); im += np.exp(-((X * 1.4) ** 2 + ((Y - .05) * 2) ** 2))[..., None] * np.array([70, 110, 120]); o = Ctx(); far = mix(top, hx('140F1C'), .25); mid = mix(top, hx('140F1C'), .5)
    o.fill(B([(-20, 1330), (160, 1120), (330, 1240), (560, 1060), (760, 1230), (930, 1110), (1100, 1290), (1100, 1950), (-20, 1950)], 8), far, .55)
    for x, w, h in ((90, 80, 420), (190, 130, 300), (900, 90, 460), (800, 120, 320)): o.fill(R(x, 1400 - h, w, h), mid, .6); o.fill(B([(x - 8, 1400 - h), (x + w * .1, 1340 - h), (x + w / 2, 1270 - h), (x + w * .9, 1340 - h), (x + w + 8, 1400 - h)], 6), mid, .6)
    A = cv2.GaussianBlur(o.arr().astype(np.float32), (0, 0), 3); im = im * (1 - A[..., 3:] / 255) + A[..., :3]; X2 = np.hypot(X * .9, Y); im *= (1 - .42 * np.clip(X2 - .5, 0, 1))[..., None]; return im * (1 + .03 * f3(noise('fib', sig=1.6)))
def king(o, x, y, s, arm=0., shake=0., legs=0., face=1, crouch=0.):
    U = o.T; o.T = lambda P: np.asarray(P, float) * (s * face, s) + (x + shake, y); hy = -.40 + .14 * crouch
    for e in (-1, 1): a = .28 * math.sin(legs + (0 if e < 0 else pi)); o.f(xf(R(-.04, 0, .08, .24 - .07 * crouch, .03), e * .05, hy, a + e * .25 * crouch), 'ink'); fx, fy = e * .05 + math.sin(-a - e * .25 * crouch) * .22, hy + .22 * math.cos(a) + .0; o.f(xf(R(-.04, .0, .08, .19, .03), fx, fy, -a * .5), 'ink'); o.f(B([(fx - .05, fy + .18), (fx + .1, fy + .14), (fx + .17, fy + .06), (fx + .14, fy + .2), (fx - .05, fy + .2)], 4), 'ink')
    o.f(B([(-.17, hy + .05), (-.13, hy - .24), (-.09, hy - .36), (.10, hy - .36), (.15, hy - .2), (.17, hy + .05)], 6), 'ink'); [o.f(E(.02, hy - .28 + .075 * i, .013, .013), 'cut') for i in range(4)]; o.l([(-.14, hy - .02), (.15, hy - .02)], .02 * s, 'cut')
    h = np.array([.03, hy - .50]); o.f(E(h[0], h[1], .115, .125), 'ink'); o.f(np.array([(h[0] + .08, h[1] - .05), (h[0] + .19, h[1] + .03), (h[0] + .08, h[1] + .05)]), 'ink'); o.f(E(h[0] + .055, h[1] - .02, .020, .026), 'cut'); mu = .03 * math.sin(arm * 6); o.f(B([(h[0] + .03, h[1] + .05), (h[0] + .15, h[1] + .06), (h[0] + .25, h[1] - .05 + mu), (h[0] + .20, h[1] + .09), (h[0] + .05, h[1] + .10)], 5), 'ink')
    o.f(np.array([(h[0] - .13, h[1] - .08), (h[0] - .16, h[1] - .27), (h[0] - .07, h[1] - .17), (h[0], h[1] - .30), (h[0] + .07, h[1] - .17), (h[0] + .15, h[1] - .27), (h[0] + .11, h[1] - .08)]), 'ink'); [o.f(E(h[0] + d, h[1] - .125, .013, .013), 'cut') for d in (-.07, 0, .07)]
    sh = np.array([.05, hy - .30]); d = np.array([math.cos(arm), -math.sin(arm)]); el = sh + d * .15; o.f(limb(sh, (sh + el) / 2, el, .07, .06), 'ink'); hd = el + d * .13; o.f(limb(el, (el + hd) / 2, hd, .06, .05), 'ink'); o.f(E(*hd, .035, .035), 'ink')
    if not crouch: n = np.array([d[1], -d[0]]); o.f(np.array([hd + n * .015, hd + d * .40 + n * .012, hd + d * .46, hd + d * .40 - n * .012, hd - n * .015]), 'ink'); o.l([hd + n * .06, hd - n * .06], .022 * s, 'ink')
    o.T = U
def draw7(t, k):
    sc = 2 if t >= s7[2] - .15 else 1 if t >= s7[1] - .1 else 0; im = cache('07%d' % sc, lambda: bg7(sc)); o = O(); o.f(R(-20, 1400, W + 40, 600), 'ink')
    [o.f(B([(x, 1405), (x + 8, 1360 - (i % 3) * 12), (x + 20, 1405)], 3), 'ink') for i, x in enumerate(range(0, W, 46))]
    if sc == 0:
        king(o, 330, 1405, 760, arm=.35 + .25 * math.sin(t * 5), legs=0); x = 790 + 40 * seg(t, 1.6, 2.4); y = 1405; r = 1 + .02 * math.sin(t * 9)
        o.f(B([(x + 240, y - 90), (x + 200, y - 210), (x + 60, y - 230), (x - 40, y - 200), (x - 30, y - 80), (x + 60, y - 60), (x + 200, y - 60)], 6), 'ink'); [o.f(R(x + d, y - 100, 34, 100, 8), 'ink') for d in (-20, 30, 160, 205)]; o.l(B([(x + 230, y - 180), (x + 300, y - 240), (x + 270, y - 320)], 6, False), 14, 'ink'); o.f(E(x + 268, y - 330, 24, 30), 'ink')
        a = np.linspace(0, 2 * pi, 33)[:-1]; rr = np.where(np.arange(32) % 2, 135, 170) * r; o.f(np.stack([x - 90 + rr * np.cos(a), y - 270 + rr * np.sin(a)], 1), 'ink'); o.f(E(x - 140, y - 300, 16, 12), 'cut'); o.f(np.array([(x - 190, y - 240), (x - 120, y - 225 + 50 * bump(t, .9, 1.2)), (x - 120, y - 250)]), 'cut')
    elif sc == 1:
        king(o, 330, 1405, 760, arm=.5 + .3 * math.sin(t * 7)); fl = 26 * math.sin(t * 3); gx, gy = 770, 900 + fl; b = [(gx - 130 + 65 * i, gy + 330 + (30 if i % 2 else 0) + 14 * math.sin(t * 6 + i)) for i in range(5)]; o.f(B([(gx - 140, gy + 60), (gx - 100, gy - 110), (gx, gy - 160), (gx + 100, gy - 110), (gx + 140, gy + 60)] + b[::-1], 5), 'ink'); [o.f(E(gx - 45 + e * 45 + 20, gy - 30, 22, 32), 'cut') for e in (-1, 1)]; o.f(E(gx - 25, gy + 50, 24, 34), 'cut'); [o.f(limb((gx + e * 110, gy + 40), (gx + e * 190, gy + 0), (gx + e * 210, gy - 60 + 20 * math.sin(t * 5 + e)), 44, 30), 'ink') for e in (-1, 1)]
    else:
        q = t - s7[2]; run = seg(t, s7[2] + .35, s7[2] + .95); fr = q < .35
        o.f(R(90, 860, 90, 545), 'ink'); o.f(R(66, 830, 138, 44, 8), 'ink'); o.f(R(66, 1372, 138, 34, 6), 'ink')
        if run < 1: king(o, lerp(430, 150, run), 1405, 760, arm=.2, legs=t * 26 if not fr else 0, face=-1 if run > 0 else 1, shake=5 * math.sin(t * 60) * fr)
        else: king(o, 190, 1405, 700, arm=-1.0, crouch=1, shake=6 * math.sin(t * 55))
        if fr or run < 1 or True: u = seg(t, s7[2] + .3, s7[2] + .5); yy = lerp(760, 1398, u * u); xx = lerp(560, 430, 0) + 90; o.l([(xx, yy) if u < 1 else (xx - 160, 1396), (xx + 300, yy - 60) if u < 1 else (xx + 160, 1396)], 16, 'ink')
        qx = lerp(1250, 860, seg(t, s7[2] - .15, s7[2] + .3)); S = 830; o.T = lambda P: np.asarray(P, float) * (-S, S) + (qx, 1405); o.f(B([(-.24, 0), (-.13, -.36), (-.08, -.62), (.08, -.62), (.13, -.36), (.24, 0)], 6), 'ink'); [o.l([(-.2 + .02 * i, -.08 - .07 * i), (.2 - .02 * i, -.08 - .07 * i)], 6, 'cut') for i in range(3)]; o.f(E(.0, -.74, .10, .115), 'ink'); o.f(np.array([(.08, -.77), (.165, -.71), (.08, -.68)]), 'ink'); o.f(E(-.12, -.80, .085, .09), 'ink'); o.f(E(.045, -.765, .02, .012), 'cut'); o.f(np.array([(-.08, -.84), (-.05, -.95), (0, -.88), (.05, -.95), (.08, -.84)]), 'ink'); o.f(limb((.05, -.56), (.24, -.50), (.10, -.38), .06, .05), 'ink'); o.f(limb((-.05, -.56), (-.26, -.48), (-.10, -.36), .06, .05), 'ink'); o.f(E(.02, -.625, .02, .02), 'cut'); tap = .05 * abs(math.sin(t * 9)); o.f(B([(.12, 0), (.16, -.05 - tap), (.27, -.03 - tap), (.27, 0)], 4), 'ink'); o.T = None
    return st_shadow(o, P7, im, k)
reg('07', 'SHADOW PUPPETS', T7, draw7, V7, ['Ek raja tha. Sher se nahin darta tha...', 'Bhoot se bhi nahin darta tha...', 'SUNIYE!', '...bas, Rani se.'], dict(font='Baloo 2', col='FFE7B0', box=None, stroke='140F1C'), [(s[2] - .1, 'whoosh', .5), (s[2] + .5, 'crash', .5), (s[3] + D['07_3'] + .1, 'sad', .3)], 'folk', 2)

# 08 ------------------------------------------------------------ NOTEBOOK DOODLE: two minutes
s, e = starts('08', (.35, .6, .75)); V8 = Voice('08', s); T8 = e + 1.4; s8 = s
P8 = dict(bg='#FBFAF3', ink='#26324A', a='#E5484D', b='#3F7FDB', c='#F6C945', d='#7DBF73', skin='#FFE3C4', hair='#6B4A3A', white='#FFFFFF', mouth='#8A2C3A', tongue='#E5787D', nose='#F0B890', blush='#F7B0A4')
KID8 = dict(hw=.27, hh=.25, hn=2.0, bt=.05, bb=.08, bh=.27, ll=.17, al=.24, aw=.03, lw=.035, hand=.03, eye='dot', er=.05, egap=.10, hair='tuft', shirt='a', foot=.07)
DAD8 = dict(hw=.15, hh=.17, hn=2.4, bt=.08, bb=.13, bh=.36, ll=.15, al=.28, aw=.035, lw=.04, eye='dot', er=.034, egap=.06, hair='curl', stache=0, shirt='b', nose='big')
MOM8 = dict(hw=.13, hh=.14, hn=2.0, bt=.06, bb=.13, bh=.34, ll=.24, al=.26, aw=.03, lw=.03, eye='dot', er=.03, egap=.05, hair='bob', shirt='c')
def bg8():
    c = Ctx(bg=hx(P8['bg']), fmt=cairo.FORMAT_RGB24); [c.line([(0, y), (W, y)], 2.5, hx('A9C6E8'), .8) for y in range(230, H, 74)]; c.line([(130, 0), (130, H)], 3.5, hx('E89A9A')); [c.fill(E(56, y, 26, 26), hx('D9D6CC')) for y in (300, 960, 1620)]; im = c.arr()[..., :3].astype(np.float32); return im + f3(noise('gr8', sig=.8, seed=31)) * 2.5
def clock(o, x, y, r, h): o.f(E(x, y, r, r), 'white'); o.l([(x, y), (x + r * .72 * math.sin(h * 2 * pi), y - r * .72 * math.cos(h * 2 * pi))], 8, 'ink'); o.l([(x, y), (x + r * .45 * math.sin(h * 2 * pi / 12), y - r * .45 * math.cos(h * 2 * pi / 12))], 10, 'a')
def draw8(t, k):
    im = cache('08', bg8); o = O(); A, Bt = s8[1] - .25, s8[2] - .25
    if t < A:
        o.f(R(560, 640, 400, 760, 8), 'd'); o.f(R(596, 680, 328, 720, 6), 'white'); person(o, MOM8, 690, 1400, 660, turn=.3, look=(1, 0), mo=.4 + .4 * math.sin(t * 13), ms=.9, Rr=(.2, -.06 + .03 * math.sin(t * 9)), L=(-.12, .15)); person(o, dict(MOM8, hair='gran', shirt='a', hairc='#B9B6C4'), 880, 1400, 560, turn=-.3, look=(-1, 0), mo=.4 + .4 * math.sin(t * 13 + 3), ms=.9, L=(-.18, .0), Rr=(.1, .15)); person(o, KID8, 330, 1400, 520, turn=.2, look=(1, -.2), mo=V8.env(0, t), ms=.5, Rr=(.2, .02), L=(-.1, .14))
        p = spr(t, s8[0] + .85, 3, .4); p > .02 and (o.f(xf(E(0, 0, 170, 90), 790, 520, s=p), 'white'), o.f(xf(np.array([(-30, 80), (0, 150), (40, 80)]), 790, 520, s=p), 'white'))
        im = st_note(o, P8, im, k); return text(im, 'BYE!', 790, 528, 78 * p, hx('E5484D'), 'Comic Relief', bold=True) if p > .05 else im
    if t < Bt: q = (t - A) / (Bt - A); x = lerp(120, 960, q); y = 760 - 330 * math.sin(pi * q); o.f(E(x, y, 90, 90), 'c'); [o.l([(x + 115 * math.cos(a), y + 115 * math.sin(a)), (x + 155 * math.cos(a), y + 155 * math.sin(a))], 9, 'c') for a in np.linspace(0, 6.28, 9)[:-1] + t]; clock(o, 760, 1180, 130, q * 9); person(o, KID8, 380, 1400, 560, look=(.9, -.6), lid=.5, mo=V8.env(1, t), ms=-.4, brow=.4, L=(-.12, .15), Rr=(.05, -.02), tilt=.12); return st_note(o, P8, im, k)
    q = t - Bt; o.f(E(860, 440, 70, 70), '#F6E9A8'); o.f(E(892, 420, 62, 62), 'bg', ow=0, sm=1); [(o.l([(x_ - 12, y_), (x_ + 12, y_)], 5, 'ink'), o.l([(x_, y_ - 12), (x_, y_ + 12)], 5, 'ink')) for x_, y_ in ((250, 420), (470, 330), (650, 500))]
    o.f(B([(150, 1330), (160, 1060), (330, 1020), (430, 830), (840, 830), (930, 1030), (1010, 1070), (1010, 1330)], 5), 'a'); o.f(B([(460, 1010), (490, 880), (800, 880), (850, 1010)], 4), 'white'); o.T = None
    person(o, dict(DAD8, shirt='d'), 640, 1190, 560, look=(.0, .3), lid=.25 if math.sin(t * 2) > -.6 else 1, sit=1, ms=-.3, beard=.35, tilt=-.14, L=(-.1, .2), Rr=(.1, .2)) if False else None
    hy = 905 + 6 * math.sin(t * 2.2); o.f(E(700, hy, 66, 72), 'skin'); o.f(B([(640, hy - 20), (640, hy - 80), (700, hy - 100), (764, hy - 80), (762, hy - 20), (730, hy - 52), (672, hy - 50)], 5), 'hair'); [o.l([(700 + e * 26 - 12, hy - 4), (700 + e * 26 + 12, hy - 4)], 6, 'ink') for e in (-1, 1)]; o.f(B([(642, hy + 14), (655, hy + 86), (700, hy + 120), (745, hy + 86), (758, hy + 14), (725, hy + 32), (675, hy + 32)], 5), '#C9C4BC'); o.f(B([(560, 1010), (590, 960), (690, 985), (800, 960), (846, 1010)], 5), 'b')
    [(o.f(E(x_, 1340, 86, 86), 'ink'), o.f(E(x_, 1340, 40, 40), 'white')) for x_ in (330, 850)]; o.l(B([(930, 1045), (1000, 960), (1012, 1070)], 5, False), 5, 'ink'); [o.l([(948 + 14 * i, 1030 - 16 * i), (1006, 1000 + 18 * i)], 3, 'ink') for i in range(3)]; o.f(R(470, 800, 230, 22, 8), 'd'); o.l([(520, 800), (520, 700)], 7, 'ink'); o.f(np.array([(470, 705), (570, 705), (548, 640), (492, 640)]), 'c')
    person(o, KID8, 250, 1430, 470, turn=.1, look=(.4, 0), lid=.6, mo=V8.env(2, t), ms=-.2, brow=.2, L=(-.12, .15), Rr=(.24, -.08)); im = st_note(o, P8, im, k); z = (t * .6) % 1; im = text(im, 'z', 820 + 40 * z, 800 - 120 * z, 50 + 40 * z, hx('26324A'), 'Comic Relief', a=1 - z, bold=True)
    if q > 2: im = text(im, 'send blankets', 600, 1560, 66, hx('E5484D'), 'Comic Relief', rot=-.05, bold=True)
    return im
reg('08', 'NOTEBOOK DOODLE', T8, draw8, V8, ['My mom said "bye, TWO minutes."', 'That was this MORNING.', 'Dad lives here now.'], dict(font='Comic Relief', col='26324A', box='F6C945', y=1690), [(s[0] + .9, 'pop', .5), (s[1] - .25, 'whoosh', .4), (s[2] - .25, 'whoosh', .4), (e + .3, 'sad', .3)], 'lofi', 4)

# 09 ------------------------------------------------------------ CHALKBOARD: homework
s, e = starts('09', (.3, .2, .3, .5)); V9 = Voice('09', s); T9 = e + 1.1; s9 = s
P9 = dict(bg='#24352F', ink='#F4F1E6', a='#F49AA8', b='#8CCBE6', c='#F7DC7A', d='#A9DDA6', skin='#F4F1E6', hair='#F7DC7A', white='#F4F1E6', mouth='#F49AA8', tongue='#F49AA8', nose='#F49AA8', blush='#F49AA8')
MOM9 = dict(hw=.12, hh=.12, hn=2.6, bt=.07, bb=.19, bh=.38, ll=.20, al=.27, aw=.03, lw=.03, hair='bun', hairc='a', shirt='b', er=.03, egap=.052, glasses=1)
KID9 = dict(hw=.24, hh=.20, hn=4.5, bt=.11, bb=.11, bh=.28, ll=.18, al=.25, aw=.05, lw=.05, hair='spiky', hairc='c', shirt='d', er=.045, egap=.085)
def bg9():
    im = blank(P9); im *= 1 + .10 * f3(noise('sm9', sig=60, seed=12)) + .05 * f3(noise('s9b', sig=9, seed=13)); o = O(); o.l([(60, 1405), (1020, 1405)], 7, 'white'); im = st_chalk(o, P9, im, 0); r = random.Random(2)
    for x, y, q in ((150, 420, '2+2=5'), (800, 360, 'A B C'), (820, 520, '7x8=??')): im = text(im, q, x + 70, y, 62, hx('6E8379'), 'Comic Relief', bold=True)
    fr = bgr(hx('B57A45')); im[:44] = fr; im[-60:] = fr; im[:, :34] = fr; im[:, -34:] = fr; return im
def draw9(t, k):
    im = cache('09', bg9); o = O(); g0 = max(V9.env(0, t), V9.env(2, t)); g1 = max(V9.env(1, t), V9.env(3, t)); sweat = t > s9[2]; tw = t > s9[3] + 1.55
    person(o, MOM9, 270, 1400, 800, turn=.4, look=(1, .3), brow=-.8, mo=g0, ms=-.4, lid=.8 if not tw else .5, Rr=(.17, .10) if t < s9[2] - .1 else (.26, .0 + .015 * math.sin(t * 12)), L=(-.17, .13), lean=.03 * g0)
    person(o, KID9, 700, 1400, 560, turn=-.25 if not tw else .1, look=(-1, -.3) if not tw else (.6, -.5), brow=.7, bh=.4, lid=1.25 if sweat and not tw else 1, mo=g1, ms=.9 if not sweat or tw else -.2, L=(-.20, -.05 - .1 * bump(t, s9[1], .8)) if not sweat else (-.14, .13 + .01 * math.sin(t * 30)), Rr=(.10, .16) if not tw else (.24, -.08), blush=tw)
    if t > s9[1] - .1: p = spr(t, s9[1] - .1, 3, .4); q = xf(R(-90, -115, 180, 230, 8), 948, 900, .08 + .02 * math.sin(t * 5), max(.01, p)); o.f(q, 'white', h=0)
    if sweat and not tw: [o.f(B([(560 + 270 * i, 800 + 150 * ((t * 1.4 + i / 2) % 1)), (546 + 270 * i, 836 + 150 * ((t * 1.4 + i / 2) % 1)), (574 + 270 * i, 836 + 150 * ((t * 1.4 + i / 2) % 1))], 4), 'b') for i in range(2)]
    im = st_chalk(o, P9, im, k)
    if t > s9[1]: im = text(im, 'HOMEWORK', 956, 830, 27, hx('F4F1E6'), 'Comic Relief', bold=True, rot=.08); im = text(im, '0%', 945, 925, 84, hx('F49AA8'), 'Comic Relief', bold=True, rot=.08) if t > s9[3] else im
    return im
reg('09', 'CHALKBOARD', T9, draw9, V9, ['Homework ho gaya?', 'Ho gaya!', 'Dikhao.', 'Matlab... TEACHER ka dena ho gaya. MERA karna baaki hai.'], dict(font='Comic Relief', col='F7DC7A', box=None, stroke='24352F', y=1590), [(s[1] - .1, 'pop', .6), (s[3] + 1.55, 'ding', .45)], 'sneak', 4)

# 10 ------------------------------------------------------------ PIXEL ART: the toy brick (wordless)
P10 = dict(bg='#2B2E5E', ink='#1A1433', a='#E4433F', b='#4A55A8', c='#F9B52C', d='#3E8E7E', skin='#F2B27A', hair='#5A3324', white='#F4E4C1', mouth='#7A1F2B', tongue='#E4433F', nose='#D98F5A')
DAD10 = dict(hw=.17, hh=.15, hn=5, bt=.12, bb=.14, bh=.32, ll=.20, al=.24, aw=.06, lw=.07, hair='flat', stache=1, shirt='b', pants='b', shoe='skin', er=.036, egap=.07, foot=.08, nose='big')
T10 = 6.4; HIT = 3.0
def draw10(t, k):
    t = round(t * 12) / 12; o = O(); cam = 0; o.f(R(0, 0, W, 1410), '#3A3F7A', ow=0, sm=1); [o.f(R(x, 0, 60, 1410), '#434989', ow=0, sm=1) for x in range(30, W, 180)]; o.f(R(0, 1410, W, 600), '#7A4A3A', ow=0, sm=1); [o.f(R(0, 1410 + 90 * i, W, 12), '#5E3630', ow=0, sm=1) for i in range(6)]; o.f(R(0, 1386, W, 30), 'white', ow=0, sm=1)
    o.f(R(700, 610, 270, 330), 'white'); o.f(R(730, 640, 210, 270), '#141A44', ow=0, sm=1); o.f(E(870, 720, 40, 40), '#F4E4C1', ow=0, sm=1); [o.f(R(x, y, 12, 12), 'white', ow=0, sm=1) for x, y in ((760, 690), (800, 830), (900, 850))]
    x = lerp(150, 560, cl(t / HIT)); fz = HIT <= t < HIT + .5; j = t - HIT - .5; up = t > HIT + .5 and j < 1.5
    bx, by = 640, 1470; gl = (int(t * 6) % 2) and t < HIT; o.f(R(bx, by - 54, 120, 54), 'a'); [o.f(R(bx + 12 + 60 * i, by - 78, 36, 24), 'a') for i in (0, 1)]; gl and [o.f(R(bx + dx, by + dy, 12, 36), 'c', ow=0, sm=1) for dx, dy in ((-40, -110), (54, -150), (150, -110))]
    if t < HIT: person(o, DAD10, x, 1480, 720, step=t * 7, turn=.4, look=(1, -.1), lid=.4, ms=.1, L=(-.12, .15), Rr=(.2, .0))
    elif fz: person(o, DAD10, 640, 1410, 720, turn=.3, look=(0, 0), lid=1.4, brow=1, bh=1, mo=0, ms=-.8, L=(-.2, .04), Rr=(.2, .04))
    elif up: h = abs(math.sin(j * 7)) * .30; person(o, DAD10, 640 + 60 * math.sin(j * 9), 1480, 720, hop=h, lid=.1, brow=1, bh=1, mo=1, ms=-1, L=(-.24, -.18), Rr=(.24, -.18), lean=.15 * math.sin(j * 14))
    else: o.T = lambda P: xf(np.asarray(P), rot=-1.45, about=(800, 1470)); person(o, DAD10, 800, 1470, 720, lid=.1, ms=-.8, mo=.0, L=(-.2, .1), Rr=(.2, .1)); o.T = None; y = 1200 - 260 * cl((j - 1.6) / 1.6); o.f(E(330, y, 60, 70), 'white'); o.f(R(276, y + 10, 108, 80), 'white', ow=0, sm=1); o.f(R(306, y - 16, 14, 24), 'ink', ow=0, sm=1); o.f(R(342, y - 16, 14, 24), 'ink', ow=0, sm=1)
    hp = 1 if t < HIT else .02; o.f(R(90, 270, 560, 60), 'ink'); o.f(R(102, 282, 536 * hp, 36), 'd' if hp > .5 else 'a', ow=0, sm=1); im = st_pix(o, P10, None, k); c = Ctx(180, 320, aa=False); q = c.c; q.select_font_face('Press Start 2P'); q.set_font_size(8)
    def tx(s_, x_, y_, col, ce=False): e = q.text_extents(s_); q.move_to(x_ - (e.width / 2 if ce else 0), y_); q.set_source_rgb(*hx(col)); q.show_text(s_)
    tx('DAD', 16, 42, 'F4E4C1'); tx('LV 41', 74, 42, 'F9B52C')
    if t < 1.1: tx('2:00 AM', 90, 80, 'F4E4C1', 1)
    if fz: tx('CRITICAL', 90, 76, 'F9B52C', 1); tx('HIT!', 90, 90, 'E4433F', 1)
    if j > 1.5: tx('DAD FAINTED', 90, 76, 'F4E4C1', 1); (int(t * 4) % 2) and tx('CONTINUE?', 90, 92, 'F9B52C', 1)
    A = cv2.resize(c.arr().copy(), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float32); im = im * (1 - A[..., 3:] / 255) + A[..., :3]; dx = (12 if int(t * 12) % 2 else -12) if fz else 0; return np.roll(im, dx, 1) if dx else im
reg('10', 'PIXEL GAME', T10, draw10, ev=[(i * .45, 'step', .4) for i in range(1, 7)] + [(HIT, 'hit8', .9), (HIT + .5, 'boing', .5), (HIT + .95, 'boing', .5), (HIT + 1.4, 'boing', .5), (HIT + 2.0, 'thud', .8), (HIT + 2.2, 'sad', .4)], mus='chip', mg=.16)

# 11 ------------------------------------------------------------ NEON: the mosquito (wordless)
P11 = dict(bg='#0E0B1F', ink='#FFF6F0', a='#FF3D81', b='#21E6F0', c='#FFC53D', white='#FFF6F0', skin='#FFC53D')
T11 = 6.6; SLP = 3.6
def mpos(t):
    if t < SLP - .25: return 640 + 260 * math.sin(t * 2.1) * (1 - .5 * seg(t, 2, 3.2)), lerp(560, 1000, seg(t, .5, SLP - .3)) + 90 * math.sin(t * 5.3)
    if t < SLP: return 520, 1085
    u = seg(t, SLP + .02, SLP + .6); 
    if t < 5.1: return lerp(520, 800, u) + 40 * math.sin(t * 9) * u, lerp(1085, 700, u) + 30 * math.sin(t * 7)
    v = seg(t, 5.1, 5.6); return lerp(800, 520, v), lerp(700, 1068, v)
def bg11():
    o = O(); y = np.linspace(0, 1, H)[:, None, None]; im = blank(P11) * (1 + .9 * y); [o.l([(0, 200 + 150 * j), (W, 200 + 150 * j)], 3, '#1B1636') for j in range(12)]; c = Ctx(fmt=cairo.FORMAT_RGB24); c.arr()[..., :3] = np.clip(im, 0, 255); c.s.mark_dirty(); [c.line(P, 3, hx('241D45')) for _, P, _, _ in o]; [c.line([(90 + 180 * i + 90 * (j % 2), 200 + 150 * j), (90 + 180 * i + 90 * (j % 2), 350 + 150 * j)], 3, hx('241D45')) for i in range(6) for j in range(11)]; return c.arr()[..., :3].astype(np.float32).copy()
def draw11(t, k):
    im = cache('11', bg11); o = O(); awake = 1.6 < t < SLP + .05; br = 14 * math.sin(t * 2.2); hy = 1080
    o.f(R(120, 940, 60, 620, 20), 'b'); o.f(R(200, 1130, 330, 190, 60), 'b'); hx0, hy0 = 520, hy; rd = t > SLP; o.f(E(hx0, hy0, 150, 135, 2.6), 'c'); o.f(B([(400, 1000), (420, 930), (540, 915), (640, 950), (655, 1010), (560, 975), (470, 985)], 5), 'c')
    mx, my = mpos(t); d = np.array([mx - hx0, my - hy0]); d = d / (np.linalg.norm(d) + 1)
    for e in (-1, 1):
        ex = hx0 + e * 58 + 14
        if awake: o.l(E(ex, hy0 - 24, 32, 36 if t > 2.2 else 18)[list(range(44)) + [0]], 7, 'white'); o.f(E(ex + 14 * d[0], hy0 - 24 + 14 * d[1], 10, 11), 'white', sm=1)
        elif t >= SLP and t < SLP + 1.2: o.l([(ex - 24, hy0 - 44), (ex + 24, hy0 - 4)], 8, 'white'); o.l([(ex + 24, hy0 - 44), (ex - 24, hy0 - 4)], 8, 'white')
        else: o.l(B([(ex - 28, hy0 - 24), (ex, hy0 - 10), (ex + 28, hy0 - 24)], 6, False), 8, 'white')
    o.l(B([(hx0 - 46, hy0 + 44), (hx0 - 10, hy0 + 32), (hx0 + 20, hy0 + 44), (hx0 + 50, hy0 + 32), (hx0 + 88, hy0 + 46)], 6, False), 14, 'c'); o.f(E(hx0 + 22, hy0 + 78, 26, 8 + 14 * abs(math.sin(t * 2.2)) * (not awake)), 'a')
    if rd: P = [E(hx0 + 90, hy0 + 20, 34, 38)] + [limb((hx0 + 66 + 17 * i, hy0 - 6), (hx0 + 62 + 19 * i, hy0 - 40), (hx0 + 56 + 24 * i, hy0 - 70 - 8 * (i in (1, 2))), 16, 14) for i in range(4)]; [o.f(q, 'a') for q in P]
    o.f(B([(420, 1250), (620, 1190 + br), (860, 1200 + br), (1000, 1290), (1010, 1520), (160, 1520), (200, 1320)], 6), 'a'); [o.l(B([(300 + 170 * i, 1500), (320 + 170 * i, 1380), (360 + 170 * i, 1270 + br * .5)], 5, False), 5, 'a') for i in range(4)]; o.f(E(960, 1200, 60, 40), 'c')
    up = seg(t, 2.7, 3.3) * (1 - seg(t, SLP, SLP + .8)); 
    if up > .02:
        hit = t >= SLP - .08; hp = (620, 1090) if hit else (860, lerp(1300, 780, up)); o.f(limb((880, 1290), (980, 1080), hp, 70, 56), 'a'); o.f(E(hp[0], hp[1], 58, 62), 'c')
    if SLP <= t < SLP + .35: q = (t - SLP) / .35; [o.l([(560 + (170 + 120 * q) * math.cos(a), 1040 + (170 + 120 * q) * math.sin(a)), (560 + (230 + 170 * q) * math.cos(a), 1040 + (230 + 170 * q) * math.sin(a))], 12, 'c') for a in np.linspace(0, 6.28, 13)[:-1]]
    tr = [mpos(t - .035 * i) for i in range(1, 16)]; t < 5.6 and [o.l([tr[i], tr[i + 1]], 5, 'b') for i in range(0, 14, 2)]; w = 34 * abs(math.sin(k * 2.4)) if t < 5.6 else 26; o.l([(mx - 22, my), (mx + 20, my)], 12, 'b'); o.f(E(mx - 30, my - 5, 14, 13), 'b'); o.l([(mx - 42, my), (mx - 66, my + 18)], 6, 'b'); [o.l(B([(mx, my - 5), (mx + e * 22 + 8, my - 26 - w), (mx + e * 10 + 14, my - 5)], 5, False), 6, 'b') for e in (-1, 1)]; [o.l([(mx + 8 * i, my + 5), (mx + 8 * i + 6 * i, my + 30)], 5, 'b') for i in (-1, 0, 1)]
    if t > 5.7: o.f(xf(B([(0, 18), (-24, -6), (-14, -24), (0, -12), (14, -24), (24, -6)], 5), mx + 10, my - 90 - 12 * math.sin(t * 6), s=1.5 * spr(t, 5.7, 3, .4)), 'a')
    return st_neon(o, P11, im, k)
def zz(T):
    t = np.arange(int(T * SR)) / SR; p = np.array([mpos(x) for x in np.arange(0, T, .02)]); v = np.interp(t, np.arange(0, T, .02), 520 + (1100 - p[:, 1]) * .16); g = np.interp(t, [0, .3, 3.3, SLP - .1, SLP, SLP + .25, SLP + .5, 5.5, 5.65, T], [0, .16, .3, .0, 0, 0, .22, .25, 0, 0]); ph = np.cumsum(v) / SR; return lp(np.sin(2 * pi * ph) + .5 * np.sin(4 * pi * ph) + .3 * np.sin(6 * pi * ph), 2200) * g * .35
reg('11', 'NEON NIGHT', T11, draw11, ev=[(SLP, 'slap', 1.0), (SLP, 'thud', .7), (5.75, 'pop', .6), (5.85, 'ding', .4)], mus='lofi', mg=.10); SC['11']['raw'] = zz

# 12 ------------------------------------------------------------ RISO PRINT: Dad is "watching"
s, e = starts('12', (.35, .2, .3, .75)); V12 = Voice('12', s); T12 = e + 1.1; s12 = s
P12 = dict(bg='#F7F1E3', i1='#2B3A8C', i2='#FF5C8A', i3='#FFC629', mix=dict(ink=(1, 0, 0), white=(0, 0, 0), skin=(0, .28, .55), hair=(1, .3, 0), a=(0, 1, .35), b=(.55, 0, 0), c=(0, 0, 1), d=(.35, 0, .9), wall=(0, .22, .1), floor=(.18, 0, .6), sofa=(.75, .55, 0), mouth=(1, .8, 0), tongue=(0, .9, .2), nose=(0, .5, .6), blush=(0, .6, .2)))
DAD12 = dict(hw=.15, hh=.15, hn=2.6, jaw=.25, bt=.13, bb=.21, bh=.38, ll=.18, al=.3, aw=.06, lw=.06, hair='curl', stache=1, shirt='a', pants='b', nose='big', er=.034, egap=.06)
KID12 = dict(hw=.20, hh=.21, hn=2.0, bt=.08, bb=.17, bh=.32, ll=.16, al=.24, aw=.05, lw=.05, hair='bob', shirt='c', pants='b', er=.045, egap=.08)
def bg12():
    o = O(); o.f(R(0, 0, W, FL), 'wall'); o.f(R(0, FL, W, 700), 'floor'); o.f(E(560, FL + 230, 520, 110), (.0, .7, .2)); o.f(R(80, 420, 200, 270), 'ink'); o.f(R(100, 440, 160, 230), 'white'); o.f(E(180, 560, 60, 80), 'a'); o.f(B([(90, 1330), (110, 960), (180, 880), (560, 880), (640, 960), (660, 1330)], 5), 'sofa'); o.f(R(60, 1080, 110, 300, 50), 'ink'); o.f(R(590, 1080, 110, 300, 50), 'ink'); o.f(R(150, 1170, 460, 190, 30), (.6, .4, 0)); return st_riso(o, P12, None, 0)
def draw12(t, k):
    o = O(); off = t < 99; sn = math.sin(t * 2.4); g = max(V12.env(1, t), V12.env(3, t)); op = 1 if s12[1] - .05 < t < s12[1] + 1.4 else .55 if t > s12[2] + 1.0 else 0; lk = s12[2] + .9 < t; tilt = -.18 if op == 0 else 0
    person(o, DAD12, 385, 1360, 830, sit=1, tilt=tilt, turn=.35, look=(1, .1), lid=op, mo=max(g, (.25 + .2 * sn) * (op == 0)), ms=-.1 if not lk else .4, brow=-.6 if op == 1 else .3 * lk, sq=.02 * sn * (op == 0), L=(-.12, .22), Rr=(.18, .16)); o.f(xf(R(-22, -60, 44, 120, 10), 385 + 235, 1080, .5), 'ink')
    o.f(R(790, 1180, 260, 170, 10), (.4, .0, .9)); o.f(R(770, 900, 300, 270, 16), 'ink'); o.f(R(796, 926, 248, 218, 8), (.72, 0, 0)); o.f(np.array([(830, 926), (900, 926), (840, 1144), (796, 1144), (796, 1040)]), (.5, 0, 0)); o.l([(890, 900), (840, 810)], 9, 'ink'); o.l([(950, 900), (1010, 800)], 9, 'ink')
    gk = max(V12.env(0, t), V12.env(2, t)); pt = t > s12[2] - .1; person(o, KID12, 720, FL + 200, 520, turn=-.3 if not (s12[2] + .5 < t < s12[3]) else .3, look=(-1, -.6), lid=1 if not pt else .6, mo=gk, ms=-.1, brow=.1 - .4 * pt, Rr=(.12, .15) if not pt else (.24, -.12), L=(-.12, .15)); im = riso_print(st_riso(o, P12, cache('12', bg12), k), P12, k)
    if op == 0 and t < s12[1]: z = (t * .8) % 1; im = text(im, 'Z', 560 + 60 * z, 700 - 130 * z, 70 + 50 * z, hx('2B3A8C'), 'Anton', a=1 - z * .8)
    return im
reg('12', 'RISO PRINT', T12, draw12, V12, ['Dad, can I change the channel?', "NO! I'm watching that.", 'Dad. The TV is OFF.', '...Great movie. Very quiet.'], dict(font='Fredoka', col='F7F1E3', box='2B3A8C'), [(s[1] - .05, 'thud', .4), (s[3] - .35, 'ding', .3)], 'lofi', 3)

# 13 ------------------------------------------------------------ WATERCOLOUR: the tea dip
s, e = starts('13', (.3, .2, .75, .75)); V13 = Voice('13', s); T13 = e + 1.4; s13 = s; DIP = s13[2] - .42; BRK = s13[2] + D['13_2'] + .1
P13 = dict(bg='#FBF6EA', ink='#33415C', a='#E07A5F', b='#81B29A', c='#F2CC8F', bis='#E3AC62', white='#FFFFFF', tea='#B5713C', mouth='#7A2F33', blush='#E99A83')
def bg13(): o = O(); o.f(R(-20, -20, W + 40, 1240), '#D8E8E2', hl=0); o.f(R(-20, 1210, W + 40, 760), '#EBC9A0', hl=0); [o.f(E(200 + 230 * i, 320 + 60 * (i % 2), 90, 60), '#F3DDBF', hl=0) for i in range(4)]; o.f(E(520, 1520, 440, 80), '#CFA57C', hl=0); return st_water(o, P13, None, 0)
def bis(o, x, y, s, rot, g, look, lid=1., brow=0., half=False, arms=0., ms=.5):
    U = o.T; o.T = lambda P: xf(np.asarray(P, float) * s, x, y, rot); w, h = 1.0, 1.35; n = 9; top = [(-w / 2 + w * i / n, -h - (.045 if i % 2 else 0)) for i in range(n + 1)]; bot = [(w / 2 - w * i / n, .0 + (.045 if i % 2 else 0)) for i in range(n + 1)] if not half else [(w / 2 - w * i / n, -.50 + (.09 if i % 2 else -.05)) for i in range(n + 1)]; [o.f(limb((e * .46, -.62), (e * .68, -.55 - .2 * arms), (e * (.66 + .1 * arms), -.38 - .75 * arms), .085, .075), 'bis') for e in (-1, 1)]
    if not half: [o.f(limb((e * .2, .0), (e * .2, .1), (e * .22, .2), .09, .09), 'bis') for e in (-1, 1)]
    o.f(np.array(top + bot), 'bis', hl=0); [o.f(E(-.36 + .18 * i, y_, .022, .022), '#A8743A', sm=1) for i in range(5) for y_ in ((-1.24, -.12) if not half else (-1.24,))]
    for e in (-1, 1): ex = e * .19; (o.f(E(ex, -.92, .115, .14 * lid), 'white', sm=1), o.f(E(ex + look[0] * .04, -.92 + look[1] * .05, .05, .06 * min(1, lid)), 'ink', sm=1)) if lid > .2 else o.l(B([(ex - .1, -.92), (ex, -.88), (ex + .1, -.92)], 5, False), .035 * s, 'ink'); o.l([(ex - .1, -1.12 - brow * .05 * e), (ex + .1, -1.12 + brow * .05 * e)], .04 * s, 'ink'); o.f(E(e * .33, -.74, .07, .045), 'blush', sm=1)
    o.f(E(0, -.66, .10, .03 + .09 * g), 'mouth', sm=1) if g > .08 else o.l(B([(-.1, -.67 - .03 * ms), (0, -.67 + .03 * ms), (.1, -.67 - .03 * ms)], 5, False), .035 * s, 'ink'); o.T = U
def draw13(t, k):
    im = cache('13', bg13); o = O(); cx, rim = 400, 1130; inn = DIP + .3 <= t; g1 = V13.env(0, t); lean = .08 * math.sin(t * 3)
    [o.l(B([(330 + 90 * i, 1010 - 30 * j + 0) for j in ()] or [(320 + 80 * i + 22 * math.sin(t * 2 + i), 1000), (310 + 80 * i - 22 * math.sin(t * 2 + i), 920), (325 + 80 * i + 26 * math.sin(t * 2 + i + 1), 840)], 6, False), 16, '#E3DCCB') for i in range(3)] if not inn or t > BRK + .3 else None
    o.f(E(cx, rim, 300, 62), '#7F9F98'); o.f(E(cx, rim + 10, 268, 46), 'tea')
    if t < DIP + .3: q = (t - DIP) / .3; y = 1090 if q < 0 else 1090 - 150 * math.sin(pi * min(1, q * .8)) + 260 * q * q; bis(o, cx, y, 330, lean if q < 0 else .1 * q, g1, (1, 0) if t < s13[1] else (0, -1), arms=(.2 + .3 * g1) if q < 0 else 1, brow=-.2, ms=.8)
    else:
        bob = 8 * math.sin(t * 3); sink = 330 + 55 * seg(t, s13[2] + .4, BRK) ; blis = t < BRK; g = V13.env(2, t); fall = t - BRK
        if blis: bis(o, cx + 6 * math.sin(t * 2), 1060 + sink * .62 + bob, 330, .05 * math.sin(t * 2), g, (0, 0), lid=.1, ms=1, arms=.55, brow=.4)
        elif fall < .5: bis(o, cx + 30 * fall, 1265 + 700 * fall * fall, 330, .8 * fall, 0, (0, 1), lid=1.4, brow=1, arms=1, ms=-1)
    P = [(cx - 300, rim), (cx - 285, 1300), (cx - 220, 1440), (cx - 100, 1490), (cx + 100, 1490), (cx + 220, 1440), (cx + 285, 1300), (cx + 300, rim)]; fr = np.concatenate([np.array(B(P, 6, False)), E(cx, rim, 300, 62, N=44)[1:22]]); o.f(B([(cx + 280, 1190), (cx + 400, 1180), (cx + 410, 1330), (cx + 240, 1370), (cx + 250, 1320), (cx + 350, 1300), (cx + 345, 1230), (cx + 280, 1240)], 5), 'b'); o.f(fr, 'b'); [o.f(E(cx - 170 + 115 * i, 1350, 30, 30, .7), 'c', sm=1) for i in range(4)]
    if DIP + .28 < t < DIP + .8 or BRK + .25 < t < BRK + .7: q = (t - DIP - .28) if t < BRK else t - BRK - .25; [o.f(E(cx + 260 * math.cos(a) * q * 1.7, rim - 420 * q * math.sin(a) * 1.8 + 900 * q * q, 15, 19), 'tea') for a in np.linspace(.4, 2.7, 9)]
    late = t > BRK + .3; ln = .1 * seg(t, BRK, BRK + .5); bis(o, 850, 1500, 300, -.03 - ln, max(V13.env(1, t), V13.env(3, t)), (-1, -.2) if not late else (-1, -.1), lid=1 if not late else 1.35, brow=.2 + .8 * late, arms=.35 * (s13[1] < t < DIP + .5) + .7 * late, ms=.3 - .9 * late)
    if late: q = spr(t, BRK + .5, 2, .45); o.f(E(cx - 40, rim + 14 - 26 * q, 46, 20 * q), 'bis', hl=0)
    return st_water(o, P13, im, k)
reg('13', 'WATERCOLOUR', T13, draw13, V13, ['Main andar ja raha hoon!', 'Paanch second, bas!', 'Aaha! Maza aa gaya!', 'Bhai? ...AADHE bhai?'], dict(font='Baloo 2', col='33415C', box='FBF6EA', y=1680), [(DIP, 'whoosh', .5), (DIP + .3, 'splash', .5), (BRK, 'crumble', .5), (BRK + .28, 'splash', .4), (e + .2, 'sad', .35)], 'waltz', 3)
def caption(im, sid, t):
    S = SC[sid]
    if not S['V']: return im
    for i, c in enumerate(S['caps']):
        if S['V'].on(i, t) and not (i + 1 < len(S['caps']) and S['V'].on(i + 1, t)):
            k = S['cap']; q = min(1, .7 + spr(t, S['V'].L[i][1] - .06, 4, .5) * .3); w = c.split(' '); L = [c]
            if len(c) > 25: m = min(range(1, len(w)), key=lambda j: abs(len(' '.join(w[:j])) - len(c) / 2)); L = [' '.join(w[:m]), ' '.join(w[m:])]
            for j, l in enumerate(L): im = text(im, l, 520, k.get('y', 1580) + 104 * j, 72 * q, hx(k['col']), k['font'], box=hx(k['box']) if k.get('box') else None, stroke=16 if k.get('stroke') else 0, sc=hx(k.get('stroke') or '000000'), bold=k['font'] not in ('Anton',))
    return im
def tagit(im, sid, name): return text(im, f'{int(sid)}  {name}', 540, 104, 46, (1, 1, 1), 'Anton', box=(.08, .07, .1))
if __name__ == '__main__':
    m, sid = sys.argv[1], sys.argv[2]; S = SC[sid]; h = S['hold']; os.makedirs('out', exist_ok=True)
    if m == 'test':
        L = []
        for u in np.linspace(.02, .97, 6): f = int(u * S['T'] * FPS) // h * h; t = f / FPS; L.append(cv2.resize(tagit(caption(S['draw'](t, f // h), sid, t), sid, S['name']), (324, 576), interpolation=cv2.INTER_AREA))
        cv2.imwrite(f'out/t{sid}.jpg', np.hstack(L))
    else:
        mixdown(f'out/{sid}.wav', S['T'], S['V'], S['ev'], S['mus'], S['mg'])
        if 'raw' in S: a, _ = sf.read(f'out/{sid}.wav'); r = S['raw'](S['T'])[:len(a)]; a[:len(r)] += r; sf.write(f'out/{sid}.wav', np.tanh(a), SR)
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {FPS} -i - -i out/{sid}.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/s{sid}.mp4'.split(), stdin=subprocess.PIPE); last = None
        for f in range(int(S['T'] * FPS)):
            if f % h == 0 or last is None: last = S['draw'](f / FPS, f // h)
            p.stdin.write(np.clip(tagit(caption(last, sid, f / FPS), sid, S['name']), 0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait(); print(sid, S['name'], round(S['T'], 1))
