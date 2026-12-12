"""Before/after sample of the HYBRID look on the winter-boots Short: sketch characters + 3D vibrant set.
python3 sample_hybrid.py  ->  out/hybrid_<f>.png + out/hybrid_compare.png"""
import math, numpy as np, cv2
import scenes165 as S
import hybrid3d as HY
import soft3d, life, set3d
from eng3 import W, H, P
from scenes6 import pop
from scenes32 import label
from scenes48 import label2
from scenes58 import sweat, twitch

_orig_kboot, _orig_sock = S.kboot, S.sock


def kboot3d(*a, **k):
    with HY.prop3d():
        _orig_kboot(*a, **k)


def sock3d(*a, **k):
    with HY.prop3d():
        _orig_sock(*a, **k)


S.kboot = kboot3d
S.SG.MOM['tag'] = 'MOM'
S.sock = sock3d


def shadows(ctx, xs, k=1.0):
    for x, r in xs:
        soft3d.contact_shadow(ctx, x, S.GND - 4, r * k, a=0.55)


def shot(f, cam_, set_fn, chars_fn, text_fn, fg=True):
    S._F[0] = f

    def bg(ctx):
        ctx.save(); S.cam(ctx, *cam_, 0, 0, f); set_fn(ctx); ctx.restore()

    def fgd(ctx):
        ctx.save(); S.cam(ctx, *cam_, 0, 0, f); chars_fn(ctx); ctx.restore()

    tmp = cairo_ctx_floor(cam_, f)
    s = HY.frame(bg, fgd, floor_y=None)
    if fg:
        life.fg_layer(s, S.fg_props, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=0)
    HY.char_light(s)
    import cairo
    ctx = cairo.Context(s)
    text_fn(ctx)
    return s


def cairo_ctx_floor(cam_, f):
    import cairo
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4))
    S.cam(c, *cam_, 0, 0, f)
    return c.user_to_device(0, S.FLOOR)[1]


# ---- frame 10: hook
def hook(f=10):
    lf = f

    def chars(ctx):
        shadows(ctx, [(S.KIDX - 20, 120), (S.KIDX - 420, 150)])
        S.kboot(ctx, S.KIDX + 260, S.GND - 8, 1.4, S.KK * 1.35 * 0.95, -1, zipper=True, zopen=1.0)
        k, m = S.tug_pair(ctx, lf, boots=('n', None))
        sweat(ctx, m['head'][0] - m['R'] * 1.0, m['head'][1] - m['R'] * 0.3, lf, 0.9)
        twitch(ctx, m['head'][0] + m['R'] * 0.7, m['head'][1] - m['R'] * 0.9, lf, 0.7)

    def txt(ctx):
        S.card(ctx, 'p1', f, -6)
        label2(ctx, "\"COME...", "...OFF...!!\"", (1, 1, 1), 1, 130, col2=S.RED, y=1430)
    return shot(f, S.HOOKCAM, lambda c: set3d.hall(c, lf), chars, txt)


# ---- frame 175: tug of war
def tug(f=175):
    c_ = f - 150
    strain = 0.5 + 0.5 * math.sin(c_ * 0.9)

    def chars(ctx):
        shadows(ctx, [(S.KIDX + 190, 150), (S.KIDX, 110), (S.KIDX - 600, 150)])
        d = S.dad(ctx, c_, 'glare', 'teeth', dict(torso=-16 - 6 * strain, rsh=70, rel=-10, lsh=80, lel=-10, lhip=-12, rhip=14), x=S.KIDX + 190)
        k, m = S.tug_pair(ctx, c_, 'glare', 'teeth', 'shock', 'wavy', boots=('z', 'n'), strain=strain, gap=560 + 60 * strain, hop_on=False)
        for p_ in (m, d):
            sweat(ctx, p_['head'][0] - p_['R'] * 1.0, p_['head'][1] - p_['R'] * 0.3, c_, 0.7)

    def txt(ctx):
        label(ctx, "#2: TUG OF WAR", 540, 340, 96, (1, 1, 1), -0.03, 1)
        label(ctx, "*HNNNGH!!*", 540, 1440, 150, S.RED, 0.03, 1)
    return shot(f, (950, 1260, 0.87), lambda c: set3d.hall(c, c_), chars, txt)


# ---- frame 440: the zipper payoff
def zipper(f=440):
    c_ = f - 365

    def chars(ctx):
        shadows(ctx, [(S.MOMX, 150), (S.KIDX, 110)])
        S.SG.mom_kneel(ctx, c_, 'shock', 'o', x=S.MOMX, lean=0.3, p=dict(rsh=20, rel=-30, lsh=20, lel=-30))
        k = S.kid(ctx, c_, 'smug', 'grin', boots=(None, 'n'))
        S.kboot(ctx, S.KIDX - 150, S.GND - 8, 1.4, S.KK * 1.35 * 0.95, -1, zipper=True, zopen=1.0)

    def txt(ctx):
        label2(ctx, "\"It has a", "ZIPPER, Mom.\"", (1, 1, 1), 1, 120, col2=S.GOLD, y=1430)
    return shot(f, (1000, 1300, 0.95), lambda c: set3d.hall(c, c_), chars, txt)


if __name__ == '__main__':
    rows = []
    for name, fn, f in (('hook', hook, 10), ('tug', tug, 175), ('zipper', zipper, 440)):
        s = fn(f)
        s.write_to_png(f'out/hybrid_{f:04d}.png')
        S.render1(f).write_to_png(f'out/old_{f:04d}.png')
        old = cv2.resize(cv2.imread(f'out/old_{f:04d}.png'), (540, 960))
        new = cv2.resize(cv2.imread(f'out/hybrid_{f:04d}.png'), (540, 960))
        rows.append(np.hstack([old, new]))
    cv2.imwrite('out/hybrid_compare.png', np.hstack(rows))
    print('ok')
