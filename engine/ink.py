"""INK style: thick uneven black brush outline, flat fills, sharp angular faces, long shadows, paper grain, 12 fps.
One locked palette of 8 colours (2 bright accents)."""
import cairo, math, random
import numpy as np
W, H = 1080, 1920
def hx(h): return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
PAL = dict(ink='15121A', paper='F3E6CC', navy='24365A', teal='2E8A8C', brick='A63D35', skin='E8AE7E', yellow='F4C543', orange='FF5A36')
C = {k: hx(v) for k, v in PAL.items()}
BOIL = [0]
SIL = [False]        # silhouette mode (cast shadows)
SOFT = [False]       # ink_plus: one-piece bending sleeves, fists with a thumb, trailing hair
SWAY = [0.0, 0.0]    # ink_plus: how far the hair trails (in head radii)

def rnd(*k): return random.Random(hash(tuple(round(x, 2) if isinstance(x, float) else x for x in k)))
def lerp(a, b, t): return a + (b - a) * t
def clamp(t): return max(0.0, min(1.0, t))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t): t = clamp(t) - 1; return 1 + t * t * (2.7 * t + 1.7)

def path(ctx, pts):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()

def brush(ctx, p, q, w, seed=0, bow=0.0, col='ink', thin=0.4):
    """one tapered brush stroke, fat in the middle, a bit off-centre"""
    r = random.Random(seed * 131 + BOIL[0] * 17); dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
    if L < 0.5: return
    nx, ny = -dy / L, dx / L; pk = r.uniform(0.35, 0.65); n = 9; a, b = [], []
    for i in range(n + 1):
        t = i / n; u = t / pk if t < pk else (1 - t) / (1 - pk)
        hw = w * 0.5 * (thin + (1.12 - thin) * math.sin(u * math.pi / 2)) * r.uniform(0.94, 1.06); o = bow * L * 4 * t * (1 - t)
        x, y = p[0] + dx * t + nx * o, p[1] + dy * t + ny * o
        a.append((x + nx * hw, y + ny * hw)); b.append((x - nx * hw, y - ny * hw))
    path(ctx, a + b[::-1]); ctx.set_source_rgb(*C[col]); ctx.fill()
    for (x, y) in (p, q):
        ctx.arc(x, y, w * 0.5 * thin, 0, 7); ctx.fill()

def line(ctx, pts, w, seed=0, col='ink', thin=0.4):
    for i in range(len(pts) - 1): brush(ctx, pts[i], pts[i + 1], w, seed + i, 0, col, thin)

def shape(ctx, pts, col, w=10, seed=0, shade=None, jit=1.0, al=0.30):
    """flat fill + one brush stroke per edge. shade = polygon of the hard shadow plane (clipped to the shape)"""
    r = random.Random(seed * 7 + BOIL[0]); j = w * 0.10 * jit
    pts = [(x + r.uniform(-j, j), y + r.uniform(-j, j)) for x, y in pts]
    path(ctx, pts)
    ctx.set_source_rgb(*(C['ink'] if SIL[0] else C[col])); ctx.fill()
    if shade and not SIL[0]:
        ctx.save(); path(ctx, pts); ctx.clip(); path(ctx, shade); ctx.set_source_rgba(*C['ink'], al); ctx.fill(); ctx.restore()
    if w:
        for i in range(len(pts)): brush(ctx, pts[i], pts[(i + 1) % len(pts)], w, seed * 50 + i, 0.012)

def S(pts, k, kx=1): return [(x * k * kx, y * k) for x, y in pts]
def HS(pts, k, kx=1):
    """hair points: the further from the skull, the more they trail"""
    f = lambda x, y: max(0, -y - .75) ** 1.3 + .5 * max(0, abs(x) - .85) * (y > -.6)
    return [((x + SWAY[0] * f(x, y)) * k * kx, (y + SWAY[1] * f(x, y)) * k) for x, y in pts]

# ---------------------------------------------------------------- cast
SON = dict(n='SON', leg=92, tor=150, sh=70, wa=66, R=122, neck=4, shirt='teal', pants='navy', skin='skin', shoe='orange',
  face=[(-.86,-.5),(-.5,-.95),(.5,-.95),(.86,-.5),(.9,.22),(.42,.82),(.06,.98),(-.42,.82),(-.9,.22)])
MOM = dict(n='MOM', leg=215, tor=215, sh=80, wa=58, R=104, neck=40, shirt='brick', pants='navy', skin='skin', shoe='yellow',
  face=[(-.74,-.6),(-.35,-1.0),(.35,-1.0),(.74,-.6),(.76,.2),(.3,.95),(.04,1.16),(-.3,.95),(-.76,.2)])
DAD = dict(n='DAD', leg=135, tor=265, sh=158, wa=84, R=116, neck=0, shirt='orange', pants='navy', skin='skin', shoe='brick',
  face=[(-.66,-.75),(-.4,-.98),(.4,-.98),(.66,-.75),(.8,.0),(1.0,.5),(.62,.98),(-.62,.98),(-1.0,.5),(-.8,.0)])
LIB = dict(n='SHHH', leg=205, tor=225, sh=58, wa=82, R=100, neck=66, shirt='navy', pants='teal', skin='paper', shoe='brick',
  face=[(-.8,-.55),(-.4,-.95),(.4,-.95),(.8,-.55),(.62,.25),(.16,1.2),(-.16,1.2),(-.62,.25)])
GUARD = dict(n='GUARD', leg=190, tor=250, sh=132, wa=96, R=92, neck=24, shirt='navy', pants='ink', skin='skin', shoe='ink',   # airport guard: wide shoulders, small egg head, flat cap
  face=[(-.5,-.8),(.5,-.8),(.72,-.2),(.86,.45),(.5,1.05),(-.5,1.05),(-.86,.45),(-.72,-.2)])

CLERK = dict(n='CLERK', leg=225, tor=205, sh=60, wa=46, R=90, neck=58, shirt='yellow', pants='ink', skin='skin', shoe='teal',   # sleepy cashier: bean pole, very long face, curly mop under a visor
  face=[(-.52,-.8),(.52,-.8),(.62,-.1),(.56,.8),(.26,1.34),(-.26,1.34),(-.56,.8),(-.62,-.1)])

GRAN = dict(n='GRAN', leg=118, tor=192, sh=94, wa=100, R=98, neck=10, shirt='yellow', pants='brick', skin='skin', shoe='navy',   # grandma: short and round, white cloud of hair with a tall bun
  face=[(-.8,-.5),(-.42,-.9),(.42,-.9),(.8,-.5),(.86,.25),(.46,.8),(0,.94),(-.46,.8),(-.86,.25)])

TWIN = dict(n='TWIN', leg=64, tor=118, sh=58, wa=62, R=104, neck=2, shirt='orange', pants='teal', skin='skin', shoe='yellow',   # little cousin twins (always two of them): tiny body, wide bean head, one palm-tree ponytail straight up, gap-tooth grin
  face=[(-.7,-.6),(-.35,-.88),(.35,-.88),(.7,-.6),(1.02,.2),(.86,.66),(.4,.88),(-.4,.88),(-.86,.66),(-1.02,.2)])

def eye(ctx, x, y, r, kind, sd, w, look=(0, 0), seed=1):
    if kind in ('closed', 'happy'):
        d = .35 if kind == 'closed' else -.55
        line(ctx, [(x - r, y), (x, y + d * r), (x + r, y)], w * 1.25, seed); return
    if kind == 'angry': P = [(-1.1 * sd * -1 * -1, 0)]
    if kind == 'angry': P = [(sd * 1.1, -.75), (-sd * .95, .12), (-sd * .8, .6), (sd * .75, .68)]
    elif kind == 'shock': P = [(1.2 * math.cos(a), 1.35 * math.sin(a)) for a in [k * math.pi / 4 + .39 for k in range(8)]]
    elif kind == 'squint': P = [(-1.1, -.15), (1.1, -.3), (1.0, .3), (-1.0, .32)]
    else: P = [(-1.05, .1), (-.5, -.8), (.55, -.85), (1.05, -.1), (.6, .68), (-.6, .7)]
    q = [(x + a * r, y + b * r) for a, b in P]; shape(ctx, q, 'paper' if kind else 'ink', w * .8, seed)
    pr = r * {'shock': .2, 'squint': .28, 'angry': .3}.get(kind, .42); ctx.save(); path(ctx, q); ctx.clip()
    oy = .18 if kind == 'angry' else 0
    mx, my_ = {'shock': (.62, .8), 'squint': (.6, .06)}.get(kind, (.5, .22)); look = (max(-mx, min(mx, look[0])), max(-my_, min(my_, look[1])))   # keep the pupil off the outline (it used to vanish at look > .7)
    path(ctx, [(x + look[0] * r + pr * math.cos(a), y + (look[1] + oy) * r + pr * 1.15 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]); ctx.set_source_rgb(*C['ink']); ctx.fill(); ctx.restore()

def mouth(ctx, x, y, R, kind, w, seed=40):
    r = R
    if kind == 'flat': brush(ctx, (x - .2 * r, y), (x + .22 * r, y - .02 * r), w, seed)
    elif kind == 'frown': line(ctx, [(x - .24 * r, y + .1 * r), (x, y - .04 * r), (x + .24 * r, y + .1 * r)], w, seed)
    elif kind == 'smirk': line(ctx, [(x - .22 * r, y + .02 * r), (x + .12 * r, y + .06 * r), (x + .32 * r, y - .12 * r)], w, seed)
    elif kind == 'o': shape(ctx, [(x + .12 * r * math.cos(a), y + .16 * r * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]], 'ink', w * .6, seed)
    elif kind == 'teeth':
        q = [(x - .36 * r, y - .1 * r), (x + .38 * r, y - .16 * r), (x + .32 * r, y + .14 * r), (x - .3 * r, y + .16 * r)]; shape(ctx, q, 'paper', w * .8, seed)
        for k in range(1, 6): brush(ctx, (x + (-.36 + .74 * k / 6) * r, y - .12 * r), (x + (-.31 + .63 * k / 6) * r, y + .14 * r), w * .4, seed + k)
        brush(ctx, (x - .33 * r, y + .02 * r), (x + .35 * r, y), w * .4, seed + 9)
    elif kind == 'shout':
        q = [(x - .46 * r, y - .24 * r), (x + .5 * r, y - .3 * r), (x + .4 * r, y + .34 * r), (x + .04 * r, y + .44 * r), (x - .36 * r, y + .34 * r)]; shape(ctx, q, 'ink', w * .8, seed)
        ctx.save(); path(ctx, q); ctx.clip()
        path(ctx, [(x - .5 * r, y - .34 * r), (x + .55 * r, y - .38 * r)] + [(x + (.5 - .125 * k) * r, y + (-.1 if k % 2 else -.17) * r) for k in range(9)]); ctx.set_source_rgb(*C['paper']); ctx.fill()
        path(ctx, [(x - .25 * r, y + .5 * r), (x - .1 * r, y + .18 * r), (x + .2 * r, y + .16 * r), (x + .34 * r, y + .5 * r)]); ctx.set_source_rgb(*C['orange']); ctx.fill(); ctx.restore()

def sprout(ctx, R, w):
    """TWIN's palm-tree ponytail with a yellow band"""
    shape(ctx, HS([(-.12,-1.0),(-.3,-1.5),(-.86,-1.62),(-.5,-1.86),(-.62,-2.3),(-.14,-2.02),(.1,-2.5),(.26,-2.0),(.72,-2.2),(.52,-1.8),(.92,-1.52),(.32,-1.48),(.14,-1.0)], R), 'brick', w, 181)
    shape(ctx, HS([(-.24,-1.26),(.24,-1.26),(.2,-1.04),(-.2,-1.04)], R), 'yellow', w * .8, 182)

def hair_back(ctx, c, R, w):
    if c['n'] == 'TWIN': sprout(ctx, R, w)
    if c['n'] == 'MOM':
        shape(ctx, HS([(-.2,-1.0),(-.62,-1.2),(-.5,-1.72),(.02,-1.9),(.42,-1.5),(.3,-1.05)], R), 'ink', w, 71)
        shape(ctx, HS([(-.8,-.7),(0,-1.2),(.8,-.7),(.98,.5),(.6,.75),(-.6,.75),(-.98,.5)], R), 'ink', w, 72)
    if c['n'] == 'CLERK': shape(ctx, HS([(-.7,.2),(-1.0,-.1),(-.86,-.45),(-1.12,-.8),(-.8,-1.1),(-.84,-1.5),(-.4,-1.5),(-.1,-1.85),(.25,-1.5),(.7,-1.62),(.76,-1.2),(1.12,-.95),(.86,-.5),(1.02,-.1),(.7,.2)], R), 'brick', w, 171)
    if c['n'] == 'GRAN':
        shape(ctx, HS([(-.3,-1.0),(-.42,-1.5),(-.2,-1.86),(.2,-1.86),(.42,-1.5),(.3,-1.0)], R), 'paper', w, 175)
        shape(ctx, HS([(-.92,.3),(-1.18,-.1),(-1.1,-.6),(-.8,-1.05),(-.3,-1.24),(.3,-1.24),(.8,-1.05),(1.1,-.6),(1.18,-.1),(.92,.3)], R), 'paper', w, 176)
    if c['n'] == 'SHHH':
        shape(ctx, HS([(-.95,.1),(-1.1,-.5),(-.85,-.85),(-.98,-1.3),(-.6,-1.45),(-.55,-1.95),(-.1,-1.85),(.2,-2.25),(.42,-1.8),(.75,-1.65),(.7,-1.25),(1.02,-1.0),(.88,-.6),(1.12,-.3),(.9,.15)], R), 'brick', w, 73, HS([(.1,-2.4),(1.4,-2.4),(1.4,.4),(.3,.4)], R))

def hair_front(ctx, c, R, w):
    n = c['n']
    if n == 'SON':
        shape(ctx, HS([(-.98,.05),(-1.12,-.55),(-.98,-.72),(-1.05,-1.12),(-.62,-1.08),(-.42,-1.5),(-.08,-1.18),(.3,-1.55),(.45,-1.12),(.95,-1.2),(.92,-.78),(1.14,-.5),(.98,.05),(.78,-.42),(.5,-.2),(.3,-.55),(0,-.16),(-.22,-.55),(-.5,-.2),(-.74,-.45)], R), 'ink', w, 74)
        line(ctx, HS([(-.6,-.86),(-.25,-1.05),(-.05,-.95)], R), w * .8, 75, 'teal')
    elif n == 'MOM':
        shape(ctx, HS([(-.86,.2),(-.95,-.55),(-.4,-1.14),(.4,-1.14),(.95,-.55),(.86,.2),(.66,-.4),(.1,-.82),(-.5,-.5)], R), 'ink', w, 76)
        line(ctx, HS([(.3,-.98),(.68,-.66)], R), w * .7, 77, 'brick')
    elif n == 'DAD':
        shape(ctx, HS([(-.86,-.02),(-.84,-.82),(-.6,-1.28),(.2,-1.2),(.95,-1.42),(.86,-.82),(.86,-.02),(.68,-.5),(.4,-.66),(-.45,-.6),(-.68,-.4)], R), 'ink', w, 78)
        line(ctx, HS([(-.4,-1.02),(.1,-.98),(.6,-1.12)], R), w * .7, 79, 'navy')
    elif n == 'SHHH':
        shape(ctx, HS([(-.86,-.1),(-.9,-.7),(-.3,-1.1),(.4,-1.1),(.92,-.7),(.86,-.1),(.6,-.55),(.2,-.45),(-.1,-.7),(-.5,-.45)], R), 'brick', w, 80)
    elif n == 'GRAN':
        shape(ctx, HS([(-.86,.05),(-.98,-.55),(-.5,-1.02),(.5,-1.02),(.98,-.55),(.86,.05),(.72,-.38),(.36,-.56),(0,-.46),(-.36,-.58),(-.72,-.38)], R), 'paper', w, 177)
    elif n == 'TWIN':
        shape(ctx, HS([(-.96,.0),(-.86,-.7),(-.4,-1.12),(.4,-1.12),(.86,-.7),(.96,.0),(.74,-.36),(.5,-.5),(.24,-.3),(0,-.52),(-.26,-.3),(-.5,-.5),(-.74,-.36)], R), 'brick', w, 183)
    elif n == 'CLERK':
        shape(ctx, HS([(-.66,-.72),(.66,-.72),(.7,-1.04),(-.7,-1.04)], R), 'teal', w, 172); shape(ctx, HS([(-.7,-.74),(.7,-.74),(.95,-.5),(-.95,-.5)], R), 'teal', w, 173)
    elif n == 'GUARD':
        shape(ctx, HS([(-.74,-.3),(-.78,-.8),(.78,-.8),(.74,-.3),(.6,-.62),(-.6,-.62)], R), 'ink', w, 161)
        shape(ctx, HS([(-.82,-.72),(-1.12,-1.3),(-.5,-1.62),(.5,-1.62),(1.12,-1.3),(.82,-.72)], R), 'teal', w, 162, HS([(.2,-1.8),(1.3,-1.8),(1.3,-.6),(.2,-.6)], R))
        shape(ctx, HS([(-.86,-.8),(.86,-.8),(1.08,-.52),(-1.08,-.52)], R), 'ink', w, 163); shape(ctx, HS([(0,-1.42),(.2,-1.24),(0,-.98),(-.2,-1.24)], R), 'yellow', w * .6, 164)

def head(ctx, c, R, eyes='open', mth='flat', brow=0.0, look=(0, 0), glasses=True, w=None, crack=False):
    """front (slightly 3/4) head, centre at 0,0"""
    w = w or max(5, R * .085); hair_back(ctx, c, R, w)
    for e in (-1, 1): shape(ctx, S([(.78,-.15),(1.14,-.25),(1.06,.22),(.8,.3)], R, e), c['skin'], w * .8, 81 + e)
    shape(ctx, S(c['face'], R), c['skin'], w, 83, S([(.2,-1.2),(1.5,-1.2),(1.5,1.4),(-.05,1.4),(.36,.66),(.2,.42),(.5,.1)], R))
    if c['n'] == 'DAD' and not SIL[0]:
        ctx.save(); path(ctx, S(c['face'], R)); ctx.clip(); path(ctx, S([(-1.1,.42),(-.5,.5),(.5,.5),(1.1,.42),(1,1.2),(-1,1.2)], R)); ctx.set_source_rgba(*C['ink'], .2); ctx.fill(); ctx.restore()
    if SIL[0]: hair_front(ctx, c, R, w); return
    er = .2 * R; ey = -.02 * R
    for e in (-1, 1): eye(ctx, (.36 * e + .04) * R, ey, er, eyes, e, w * .8, look, 85 + e)
    if not (c['n'] == 'SHHH' and glasses):
        for e in (-1, 1): brush(ctx, ((.36 * e + .04 + .27 * e) * R, (-.36 - .13 * brow) * R), ((.36 * e + .04 - .22 * e) * R, (-.36 + .13 * brow) * R), w * 1.9, 88 + e, 0, 'ink', .5)
    if c['n'] == 'SHHH' and glasses:
        for e in (-1, 1):
            q = S([(-.3,-.14),(.36,-.36),(.28,.2),(-.2,.26)], R); q = [(a * e + (.38 * e + .03) * R, b - .0 * R) for a, b in q]
            path(ctx, q); ctx.set_source_rgb(*C['ink']); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.set_line_width(w * 2.2); ctx.stroke_preserve(); ctx.set_source_rgb(*C['yellow']); ctx.set_line_width(w * 1.1); ctx.stroke()
            if crack: line(ctx, [((.2 * e + .12) * R, -.2 * R), ((.36 * e + .06) * R, -.02 * R), ((.3 * e) * R, .06 * R), ((.46 * e + .05) * R, .2 * R)], w * .55, 93 + e)
        brush(ctx, (-.1 * R, -.04 * R), (.14 * R, -.04 * R), w, 91, 0, 'yellow')
    line(ctx, S([(.06,.08),(.2,.36),(.0,.42)], R), w * .8, 94)
    my = {'SON': .6, 'MOM': .66, 'DAD': .74, 'SHHH': .7, 'GUARD': .62, 'CLERK': .86, 'GRAN': .6, 'TWIN': .5}[c['n']] * R
    if mth == 'shout': my += .05 * R if c['n'] == 'DAD' else -.04 * R
    mouth(ctx, .03 * R, my, R * (.82 if c['n'] == 'SHHH' else .64 if c['n'] == 'MOM' and mth == 'shout' else 1), mth, w)
    ctx.save(); ctx.translate(0, -.12 * R if mth == 'shout' and c['n'] == 'DAD' else 0)
    if c['n'] == 'DAD': shape(ctx, S([(.04,.42),(.3,.36),(.72,.62),(.36,.6),(.04,.56),(-.28,.62),(-.64,.66),(-.22,.38)], R), 'ink', w * .7, 96)
    ctx.restore()
    if c['n'] == 'MOM':
        for e in (-1, 1): shape(ctx, S([(.92,.26),(1.02,.46),(.92,.62),(.82,.46)], R, e), 'yellow', w * .6, 97 + e)
    hair_front(ctx, c, R, w)

def head_side(ctx, c, R, w=None, eyes='open', mth='flat'):
    """profile, facing right"""
    w = w or R * .085; n = c['n']; jaw = {'DAD': .2, 'SHHH': -.08}.get(n, 0); ch = {'MOM': .12, 'SHHH': .2}.get(n, 0)
    if n == 'MOM': shape(ctx, S([(-.7,-.7),(-1.25,-1.1),(-1.4,-.6),(-1.2,-.15),(-.8,-.2)], R), 'ink', w, 101)
    if n == 'GRAN': shape(ctx, S([(-.7,-.9),(-.9,-1.4),(-.55,-1.7),(-.2,-1.45),(-.3,-1.0)], R), 'paper', w, 178)
    if n == 'TWIN': sprout(ctx, R, w)
    if n == 'SHHH': shape(ctx, S([(-1.0,.2),(-1.2,-.4),(-.95,-.9),(-.95,-1.5),(-.45,-1.6),(-.2,-2.2),(.15,-1.75),(.5,-1.5),(.4,-1.0),(.7,-.7)], R), 'brick', w, 102)
    shape(ctx, S([(-.75,-.6),(-.2,-.98),(.45,-.9),(.64,-.3),(1.12,.16),(.72,.28),(.8,.5),(.66 + jaw,.95 + ch),(.1,.98),(-.5,.6),(-.8,.1)], R), c['skin'], w, 103, S([(-1,-1),(.0,-1),(.1,.4),(.5,.8),(.4,1.3),(-1,1.2)], R))
    eye(ctx, .42 * R, -.04 * R, .17 * R, eyes, 1, w * .8, (.35, 0), 104); brush(ctx, (.2 * R, -.36 * R), (.62 * R, -.3 * R), w * 1.8, 105, 0, 'ink', .5)
    if mth == 'shout':
        q = S([(.2,.6),(.95,.42),(1.0,1.02),(.5,1.1)], R); shape(ctx, q, 'ink', w * .8, 106); flat(ctx, S([(.3,.6),(.93,.46),(.9,.6),(.78,.56),(.66,.68),(.55,.6),(.42,.72)], R), 'paper'); flat(ctx, S([(.48,1.02),(.62,.84),(.92,.84),(.94,.98)], R), 'orange')
    elif mth == 'o': shape(ctx, S([(.58,.56),(.82,.52),(.84,.74),(.62,.76)], R), 'ink', w * .6, 106)
    elif mth == 'smirk': line(ctx, S([(.3,.5),(.45,.68),(.78,.62)], R), w, 106)
    else: brush(ctx, (.42 * R, .66 * R), (.76 * R, .6 * R), w, 106)
    shape(ctx, S([(-.3,-.15),(-.02,-.22),(-.04,.2),(-.24,.26)], R), c['skin'], w * .7, 107)
    h = {'SON': [(-.35,.1),(-.6,.5),(-.95,.2),(-1.2,-.1),(-1.0,-.45),(-1.25,-.85),(-.75,-.98),(-.6,-1.45),(-.15,-1.15),(.25,-1.5),(.4,-1.1),(.85,-1.1),(.72,-.4),(.45,-.6),(.2,-.3),(-.05,-.4)],
         'MOM': [(-.35,.1),(-.5,.6),(-.95,.3),(-1.0,-.5),(-.4,-1.15),(.4,-1.12),(.72,-.62),(.2,-.6),(-.1,-.3)],
         'DAD': [(-.35,.2),(-.6,.35),(-.95,-.1),(-.95,-.8),(-.5,-1.2),(.3,-1.2),(.95,-1.45),(.7,-.7),(.1,-.65),(-.15,-.3)],
         'SHHH': [(-.35,.1),(-.5,.5),(-1.0,.3),(-1.0,-.6),(-.4,-1.1),(.45,-1.1),(.72,-.65),(.2,-.6),(-.1,-.3)],
         'GRAN': [(-.35,.1),(-.62,.5),(-1.12,.3),(-1.16,-.5),(-.6,-1.2),(.4,-1.18),(.84,-.62),(.3,-.62),(-.1,-.35)],
         'TWIN': [(-.35,.1),(-.6,.4),(-1.0,.1),(-.98,-.6),(-.4,-1.12),(.4,-1.1),(.78,-.6),(.4,-.5),(.15,-.35),(-.1,-.45)]}[n]
    shape(ctx, HS(h, R), {'SHHH': 'brick', 'GRAN': 'paper', 'TWIN': 'brick'}.get(n, 'ink'), w, 108)
    if n == 'DAD': shape(ctx, S([(.62,.34),(.92,.4),(.98,.6),(.5,.62),(.3,.68),(.45,.42)], R), 'ink', w * .7, 109)
    if n == 'MOM': shape(ctx, S([(-.14,.3),(-.04,.48),(-.14,.64),(-.24,.48)], R), 'yellow', w * .6, 110)
    if n == 'SHHH':
        path(ctx, S([(.2,-.2),(.72,-.34),(.66,.14),(.28,.18)], R)); ctx.set_source_rgb(*C['ink']); ctx.set_line_width(w * 2.1); ctx.stroke_preserve(); ctx.set_source_rgb(*C['yellow']); ctx.set_line_width(w); ctx.stroke(); brush(ctx, (.2 * R, -.1 * R), (-.15 * R, -.06 * R), w, 111, 0, 'yellow')

def limb(ctx, a, b, c, w0, w1, col, w, seed):
    """two-piece angular sleeve"""
    if SOFT[0]:                                                       # one bending sleeve: ink silhouette with uneven weight, colour on top, shade on the underside
        n = 12; r = random.Random(seed * 11 + BOIL[0]); P = []; cx, cy = 1.35 * b[0] - .175 * (a[0] + c[0]), 1.35 * b[1] - .175 * (a[1] + c[1])
        for i in range(n + 1): t = i / n; P.append(((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * cx + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * cy + t * t * c[1]))
        def side(e, g, sh=0):
            o = []
            for i in range(n + 1):
                p, q = P[max(0, i - 1)], P[min(n, i + 1)]; dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1; h = (w0 + (w1 - w0) * i / n) / 2 * (1 - sh) + g * (.8 + .35 * math.sin(i * .55 + seed + (e > 0)))
                o.append((P[i][0] - dy / L * h * e, P[i][1] + dx / L * h * e))
            return o
        ctx.arc(a[0], a[1], w0 / 2 + w * .5, 0, 7); ctx.set_source_rgb(*C['ink']); ctx.fill(); path(ctx, side(1, w * .62) + side(-1, w * .62)[::-1]); ctx.fill()
        if SIL[0]: return
        ctx.arc(a[0], a[1], w0 / 2 - w * .3, 0, 7); ctx.set_source_rgb(*C[col]); ctx.fill(); path(ctx, side(1, -w * .3) + side(-1, -w * .3)[::-1]); ctx.fill()
        e = 1 if side(1, 0)[n // 2][1] > side(-1, 0)[n // 2][1] else -1; path(ctx, side(e, -w * .3) + side(e, -w * .3, .72)[::-1]); ctx.set_source_rgba(*C['ink'], .26); ctx.fill()
        p, q = side(1, 0)[-2], side(-1, 0)[-2]; brush(ctx, p, q, w * .6, seed + 5, .12); return
    for p, q, wa, wb, sd in ((a, b, w0, (w0 + w1) / 2, seed), (b, c, (w0 + w1) / 2, w1, seed + 1)):
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        shape(ctx, [(p[0] + nx * wa / 2, p[1] + ny * wa / 2), (q[0] + nx * wb / 2, q[1] + ny * wb / 2), (q[0] - nx * wb / 2, q[1] - ny * wb / 2), (p[0] - nx * wa / 2, p[1] - ny * wa / 2)], col, w, sd)

def body(ctx, c, x, y, s=1.0, hands=None, lean=0.0, side=False, hd=None, tilt=0.0, w=9, legs=0.0, step=0.0, stride=0.0, cr=0.0, sq=0.0, prop=None):
    """feet at (x, y). hands = ((dx, dy), (dx, dy)) relative to the shoulders (left, right), in units of torso height"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 + sq), s * (1 - sq))
    lg, t, sh, wa, R = c['leg'], c['tor'], c['sh'], c['wa'], c['R']; k = .55 if side else 1; lg = lg * (1 - cr) - abs(math.sin(step)) * stride * .12
    for e in (-1, 1):
        ph = step + (math.pi if e > 0 else 0); fx = e * (wa * .55 * k + legs) + stride * math.sin(ph); fy = -max(0, math.cos(ph)) * stride * .45
        shape(ctx, [(e * wa * .5 * k - wa * .36, -lg - 8), (e * wa * .5 * k + wa * .36, -lg - 8), (fx + wa * .2, fy - 14), (fx - wa * .2, fy - 14)], c['pants'], w, 120 + e)
        d = 1 if side else e; shape(ctx, [(fx - d * wa * .3, fy), (fx - d * wa * .26, fy - 30), (fx + d * wa * .2, fy - 32), (fx + d * wa * .85, fy - 6), (fx + d * wa * .85, fy + 2)], c['shoe'], w, 123 + e)
    ctx.translate(0, -lg); ctx.rotate(lean); ctx.translate(0, lg)
    ty = -lg - t
    hands = hands or ((-.12, .85), (.12, .85))
    if side and stride > 12 and hands[0][1] > .5 and hands[1][1] > .5:          # arms swing against the legs while walking
        sw = .16 * math.sin(step) * min(1, stride / 24); hands = ((hands[0][0] - sw, hands[0][1] - abs(sw) * .3), (hands[1][0] + sw, hands[1][1] - abs(sw) * .3))
    def arm(e):
        a = (e * (sh * k - 12), ty + 26); h = hands[0 if e < 0 else 1]; q = (a[0] + h[0] * t, a[1] + h[1] * t); L = t * .92; dx, dy = q[0] - a[0], q[1] - a[1]; D = math.hypot(dx, dy) or 1
        b = math.sqrt(max(0, (L / 2) ** 2 - (D / 2) ** 2)) * .9; m = ((a[0] + q[0]) / 2 + e * abs(dy) / D * b, (a[1] + q[1]) / 2 + abs(dx) / D * b)
        limb(ctx, a, m, q, 46 if SOFT[0] else 44, 34 if SOFT[0] else 32, c['shirt'], w, 130 + 3 * e); r = 25
        if SOFT[0]:                                                   # fist with a thumb, turned with the forearm
            ang = math.atan2(q[1] - m[1], q[0] - m[0]); ca, sa = math.cos(ang), math.sin(ang); f = lambda P: [(q[0] + r * (u * ca - v * e * sa), q[1] + r * (u * sa + v * e * ca)) for u, v in P]
            shape(ctx, f([(.1, -.6), (.5, -1.25), (.95, -1.2), (1.0, -.7), (.7, -.3)]), c['skin'], w * .75, 145 + e)
            shape(ctx, f([(-.35, -.72), (.5, -.95), (1.15, -.72), (1.38, -.1), (1.28, .55), (.8, .95), (-.1, .9), (-.4, .6)]), c['skin'], w * .85, 140 + e); return
        shape(ctx, [(q[0] + r * a_ * e, q[1] + r * b_) for a_, b_ in ((-.8,-.5),(.1,-1.0),(.9,-.5),(.95,.4),(.2,1.0),(-.7,.7))], c['skin'], w * .9, 140 + e)
    if side: arm_after = (1,)
    if not side: arm(-1)
    if c['neck']: shape(ctx, [(-19, ty + 14), (-15, ty - c['neck']), (17, ty - c['neck']), (21, ty + 14)], c['skin'], w * .8, 150)
    tp = [(-sh * k, ty + 12), (-sh * .4 * k, ty - 6), (sh * .4 * k, ty - 6), (sh * k, ty + 12), (wa * 1.1 * k, -lg + 6), (-wa * 1.1 * k, -lg + 6)]
    shape(ctx, tp, c['shirt'], w, 151, [(sh * .25 * k, ty - 20), (sh * 2, ty - 20), (sh * 2, 0), (wa * .5 * k, 0)])
    if not SIL[0] and not side:
        fs = min(58, 118 / len(c['n']) * .62 * ({'DAD': 1.5, 'GUARD': 2.2, 'GRAN': 1.3}.get(c['n'], 1))); ctx.select_font_face('Lilita One'); ctx.set_font_size(fs); e_ = ctx.text_extents(c['n'])
        ctx.move_to(-e_.x_advance / 2, ty + t * .62); ctx.text_path(c['n']); ctx.set_source_rgb(*C['ink']); ctx.set_line_width(9); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.set_source_rgb(*C['paper']); ctx.fill()
    hp = (0, ty - c['neck'] - R * .78)
    ctx.save(); ctx.translate(*hp); ctx.rotate(tilt)
    if side: head_side(ctx, c, R, w, (hd or {}).get('eyes', 'open'), (hd or {}).get('mth', 'flat'))
    else: head(ctx, c, R, w=w, **(hd or {}))
    ctx.restore()
    if prop: ctx.save(); ctx.translate(0, ty); prop(ctx, t); ctx.restore()
    arm(1); ctx.restore()

def cast(ctx, fn, x, y, skew=.9, ky=.42, al=.42):
    """long hard shadow: the same figure flattened on the floor towards the camera"""
    SIL[0] = True; ctx.push_group(); ctx.save(); ctx.translate(x, y); ctx.transform(cairo.Matrix(1, 0, -skew, -ky, 0, 0)); ctx.translate(-x, -y); fn(ctx); ctx.restore(); ctx.pop_group_to_source(); ctx.paint_with_alpha(al); SIL[0] = False

# ---------------------------------------------------------------- backgrounds (floor line at y = FL)
FL = 1330
def flat(ctx, pts, col, al=1): path(ctx, pts); ctx.set_source_rgba(*C[col], al); ctx.fill()
def box(ctx, x, y, w_, h_, col, w=9, seed=0): shape(ctx, [(x, y), (x + w_, y), (x + w_, y + h_), (x, y + h_)], col, w, seed)
def light(ctx, xs=(240, 560), y=FL, al=.9):
    """long window light thrown over the floor"""
    for x in xs: flat(ctx, [(x, y + 30), (x + 210, y + 30), (x - 160, y + 600), (x - 520, y + 600)], 'yellow', al * .45)

def window(ctx, x, y, w_, h_, lf=0, sky='teal'):
    box(ctx, x - 22, y - 22, w_ + 44, h_ + 44, 'paper', 11, 201); box(ctx, x, y, w_, h_, sky, 8, 202)
    ctx.save(); ctx.rectangle(x, y, w_, h_); ctx.clip()
    flat(ctx, [(x, y + h_), (x + w_ * .2, y + h_ * .62), (x + w_ * .55, y + h_ * .8), (x + w_, y + h_ * .55), (x + w_, y + h_)], 'paper')
    for k in range(14):
        r = random.Random(k); ctx.arc(x + (r.random() * w_ + 9 * math.sin(lf * .3 + k)) % w_, y + (r.random() * h_ + lf * 9 * r.uniform(.7, 1.2)) % h_, r.uniform(5, 9), 0, 7); ctx.set_source_rgb(*C['paper']); ctx.fill()
    ctx.restore(); brush(ctx, (x + w_ / 2, y), (x + w_ / 2, y + h_), 13, 203, 0, 'ink', .8); brush(ctx, (x, y + h_ * .45), (x + w_, y + h_ * .45), 13, 204, 0, 'ink', .8)

def bookcase(ctx, x, w_, top, lf=0, shake=0, seed=1, gone=0):
    box(ctx, x, top, w_, FL - top, 'ink', 12, 210 + seed); r = random.Random(seed); n = 5; rh = (FL - top) / n
    for j in range(n):
        y1 = top + (j + 1) * rh - 18; bx = x + 20
        while bx < x + w_ - 52:
            bw = r.uniform(26, 50); bh = rh * r.uniform(.55, .82); col = r.choice(('teal', 'brick', 'paper', 'orange', 'brick', 'teal', 'yellow')); q = r.random(); ln = r.choice((0, 0, 0, 0, 9))
            if q >= gone:
                dy = shake * 14 * abs(math.sin(lf * 2.1 + bx)); shape(ctx, [(bx + ln, y1 - bh - dy), (bx + bw + ln, y1 - bh - dy + 4), (bx + bw, y1 - dy), (bx, y1 - dy)], col, 5, int(bx) + j * 1000)
                brush(ctx, (bx + ln + 4, y1 - bh * .76 - dy), (bx + bw + ln - 4, y1 - bh * .76 - dy), 5, int(bx))
            bx += bw + 3
        flat(ctx, [(x + 6, y1), (x + w_ - 6, y1), (x + w_ - 6, y1 + 14), (x + 6, y1 + 14)], 'brick')

def floor(ctx, col='brick', n=7):
    flat(ctx, [(-500, FL), (1600, FL), (1600, 2500), (-500, 2500)], col)
    for k in range(-n, n + 1): brush(ctx, (540 + k * 120, FL), (540 + k * 420, 2100), 6, 230 + k, 0, 'ink', .3)
    brush(ctx, (-500, FL), (1600, FL), 14, 229, 0, 'ink', .8)

def library(ctx, lf=0, shake=0, gone=0):
    flat(ctx, [(-500, -500), (1600, -500), (1600, FL), (-500, FL)], 'navy')
    flat(ctx, [(330, 280), (760, 280), (1180, FL), (600, FL)], 'teal', .35); floor(ctx); light(ctx, (330, 560))
    window(ctx, 400, 420, 270, 440, lf); bookcase(ctx, -190, 510, 250, lf, shake, 3, gone); bookcase(ctx, 750, 560, 180, lf, shake, 8, gone)

def living(ctx, lf=0):
    flat(ctx, [(-500, -500), (1600, -500), (1600, FL), (-500, FL)], 'teal'); flat(ctx, [(60, 280), (520, 280), (1000, FL), (300, FL)], 'yellow', .22); floor(ctx, 'skin'); light(ctx, (150, 420))
    window(ctx, 240, 430, 300, 430, lf, 'navy'); box(ctx, 690, 420, 240, 300, 'orange', 12, 240); box(ctx, 728, 458, 164, 224, 'paper', 6, 241); flat(ctx, [(740, 670), (800, 540), (840, 610), (866, 575), (884, 670)], 'navy')
    shape(ctx, [(500, 1010), (1010, 1000), (1040, 1330), (470, 1330)], 'brick', 13, 242, [(780, 980), (1100, 980), (1100, 1340), (760, 1340)])
    shape(ctx, [(440, 1120), (540, 1100), (560, 1380), (440, 1390)], 'brick', 12, 243); shape(ctx, [(960, 1100), (1070, 1120), (1070, 1390), (950, 1380)], 'brick', 12, 244, [(900, 1000), (1200, 1000), (1200, 1500), (900, 1500)])
    shape(ctx, [(600, 1060), (720, 1020), (760, 1140), (640, 1180)], 'yellow', 10, 245)
    brush(ctx, (95, 1400), (95, 960), 16, 246, 0, 'ink', .9); shape(ctx, [(45, 820), (145, 820), (200, 980), (-10, 980)], 'orange', 11, 247)

def street(ctx, lf=0):
    flat(ctx, [(-500, -500), (1600, -500), (1600, FL), (-500, FL)], 'navy'); ctx.arc(800, 430, 105, 0, 7); ctx.set_source_rgb(*C['yellow']); ctx.fill()
    for x, w_, t, col, sd in ((-80, 360, 640, 'teal', 1), (310, 330, 780, 'brick', 2), (680, 460, 600, 'ink', 3)):
        shape(ctx, [(x, FL), (x, t + 170), (x + w_ / 2, t), (x + w_, t + 170), (x + w_, FL)], col, 12, 250 + sd, [(x + w_ * .55, t - 50), (x + w_ + 60, t - 50), (x + w_ + 60, FL), (x + w_ * .6, FL)])
        line(ctx, [(x - 24, t + 190), (x + w_ / 2, t + 4), (x + w_ + 24, t + 190)], 46, 256 + sd, 'paper', .5)
        for k in range(2): box(ctx, x + w_ * (.18 + .4 * k), t + 260, w_ * .22, 120, 'yellow', 8, 260 + sd * 4 + k)
        box(ctx, x + w_ * .38, FL - 210, w_ * .26, 210, 'orange', 9, 280 + sd)
    flat(ctx, [(-500, FL), (1600, FL - 14), (1600, 2500), (-500, 2500)], 'paper'); brush(ctx, (-500, FL), (1600, FL - 14), 14, 290, 0, 'ink', .7)
    for x in (110, 420, 840): flat(ctx, [(x, FL + 4), (x + 170, FL + 4), (x - 170, 1960), (x - 480, 1960)], 'navy', .4)
    for k in range(30):
        r = random.Random(k); ctx.arc((r.random() * 1080 + 20 * math.sin(lf * .2 + k)) % 1080, (r.random() * 1920 + lf * 22 * r.uniform(.6, 1.2)) % 1920, r.uniform(5, 12), 0, 7); ctx.set_source_rgb(*C['paper']); ctx.fill()

_G = {}
def grain(s, f=0):
    """paper grain (fractal noise) over the whole frame"""
    import cv2
    h, w_ = s.get_height(), s.get_width(); key = (h, w_)
    if key not in _G:
        r = np.random.default_rng(3); n = r.normal(0, 1, (h + 64, w_ + 64)).astype(np.float32)
        _G[key] = .5 * cv2.GaussianBlur(n, (0, 0), .8) * 1.6 + .5 * cv2.GaussianBlur(n, (0, 0), 2.6) * 6 + .35 * cv2.resize(cv2.GaussianBlur(r.normal(0, 1, (h // 16 + 4, w_ // 16 + 4)).astype(np.float32), (0, 0), 1.2), (w_ + 64, h + 64)) * 3
    r = random.Random(f // 2); a, b = r.randrange(64), r.randrange(64); g = _G[key][a:a + h, b:b + w_]
    s.flush(); A = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w_]
    img = A[..., :3].astype(np.float32); img = img * (1 + .022 * g[..., None]) + 2.2 * g[..., None]; img = img * np.array([.965, .99, 1.0], np.float32) + 4
    A[..., :3] = np.clip(img, 0, 255).astype(np.uint8); s.mark_dirty()

def sub(ctx, s, y=1385, size=104, t=1.0, col='yellow'):
    ctx.save(); ctx.select_font_face('Lilita One'); ctx.set_font_size(size); e = ctx.text_extents(s); k = min(1, 830 / e.x_advance) * (.82 + .18 * back(t)); ctx.translate(520, y); ctx.scale(k, k); ctx.move_to(-e.x_advance / 2, 0)
    ctx.text_path(s); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(26); ctx.stroke_preserve(); ctx.set_source_rgb(*C[col]); ctx.fill(); ctx.restore()
