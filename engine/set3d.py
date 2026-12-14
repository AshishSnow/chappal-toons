"""3D-look sets for the HYBRID style (sketch characters in front of a vibrant, volumetric room).
Real perspective (vanishing point), boxes with top/front faces, recessed window, cast shadows, floor sheen.
Drawn with plain cairo gradients (no pencil line) so it reads as a rendered 3D set; world coords match the
2D hallway (FLOOR 1560) so existing character blocking still works."""
import cairo, math, random
from eng3 import hx

FLOOR = 1560
VP = (1000, 1050)          # vanishing point (eye level)
BACK = (120, 1880)         # back wall x-range
TOP = 260                  # back wall top (ceiling line)


def rgb(c, a=1.0):
    return (c[0], c[1], c[2], a)


def mix(c, d, t):
    return tuple(c[i] + (d[i] - c[i]) * t for i in range(3))


def lin(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for t, c in stops:
        g.add_color_stop_rgba(t, *rgb(c) if len(c) == 3 else c)
    ctx.set_source(g)


def poly(ctx, pts):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def soft_shadow(ctx, path_fn, dx=14, dy=18, a=0.22, n=6, spread=10):
    """fake blurred cast shadow: the shape drawn n times, growing and fading"""
    for i in range(n):
        k = i / max(1, n - 1)
        ctx.save(); ctx.translate(dx, dy)
        path_fn(ctx, spread * k)
        ctx.set_source_rgba(0.25, 0.08, 0.2, a / n * (1.6 - k)); ctx.fill()
        ctx.restore()


def toward_vp(p, t):
    """point p moved a fraction t toward the camera (away from the vanishing point)"""
    return (p[0] + (p[0] - VP[0]) * t, p[1] + (p[1] - VP[1]) * t)


def outline(ctx, w=3.0, col=(0.32, 0.16, 0.2, 0.55)):
    ctx.set_source_rgba(*col); ctx.set_line_width(w); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


# ------------------------------------------------------------------ room shell
WALL = hx('ffb38a'); WALL_HI = hx('ffd9a8'); WAIN = hx('fff1d6'); FLOORC = hx('d98a4e'); SIDE = hx('ff8f7a')


def shell(ctx, lf, wall=None, wall_hi=None, side=None):
    WALL_, WALL_HI_, SIDE_ = wall or WALL, wall_hi or WALL_HI, side or SIDE
    L, R = BACK
    far = 6000
    # side walls + ceiling + floor as perspective trapezoids
    lin(ctx, -far, 0, L, 0, [(0, mix(SIDE_, (0.3, 0.1, 0.2), 0.35)), (1, SIDE_)])
    poly(ctx, [(L, TOP), (L, FLOOR), toward_vp((L, FLOOR), 3), toward_vp((L, TOP), 3)]); ctx.fill()
    lin(ctx, R, 0, R + far, 0, [(0, SIDE_), (1, mix(SIDE_, (0.3, 0.1, 0.2), 0.35))])
    poly(ctx, [(R, TOP), (R, FLOOR), toward_vp((R, FLOOR), 3), toward_vp((R, TOP), 3)]); ctx.fill()
    lin(ctx, 0, TOP, 0, TOP - 600, [(0, hx('fff3e0')), (1, hx('ffd2b0'))])
    poly(ctx, [(L, TOP), (R, TOP), toward_vp((R, TOP), 3), toward_vp((L, TOP), 3)]); ctx.fill()
    # back wall: warm gradient lit from the window (left)
    g = cairo.RadialGradient(420, 700, 50, 700, 900, 1500)
    g.add_color_stop_rgba(0, *WALL_HI_, 1); g.add_color_stop_rgba(0.55, *WALL_, 1); g.add_color_stop_rgba(1, *mix(WALL_, (0.55, 0.2, 0.3), 0.3), 1)
    ctx.set_source(g); ctx.rectangle(L, TOP, R - L, FLOOR - TOP); ctx.fill()
    # wallpaper: soft vertical stripes (paper texture is added in the grade)
    x = L
    while x < R:
        ctx.rectangle(x, TOP, 34, 1120 - TOP); ctx.set_source_rgba(1, 1, 1, 0.10); ctx.fill()
        ctx.rectangle(x + 34, TOP, 3, 1120 - TOP); ctx.set_source_rgba(0.6, 0.25, 0.2, 0.06); ctx.fill()
        x += 74
    # wainscot with raised 3D panels
    wy = 1120
    lin(ctx, 0, wy, 0, FLOOR, [(0, WAIN), (1, mix(WAIN, (0.85, 0.6, 0.55), 0.35))])
    ctx.rectangle(L, wy, R - L, FLOOR - wy); ctx.fill()
    lin(ctx, 0, wy - 16, 0, wy + 14, [(0, hx('ffffff')), (1, mix(WAIN, (0.7, 0.45, 0.4), 0.4))])     # chair rail
    ctx.rectangle(L, wy - 16, R - L, 30); ctx.fill()
    x = L + 40
    while x < R - 160:
        w_ = 190
        rrect(ctx, x, wy + 50, w_, FLOOR - wy - 140, 10)
        lin(ctx, x, wy + 50, x + w_, FLOOR - 90, [(0, (1, 1, 1, 0.55)), (0.5, (1, 1, 1, 0.0)), (1, (0.55, 0.3, 0.3, 0.28))])
        ctx.fill_preserve(); outline(ctx, 2.0, (0.55, 0.32, 0.3, 0.35))
        x += w_ + 40
    # baseboard (box: top face + front)
    lin(ctx, 0, FLOOR - 60, 0, FLOOR, [(0, hx('ffffff')), (1, hx('e9cdb8'))])
    ctx.rectangle(L, FLOOR - 60, R - L, 60); ctx.fill()
    # floor: planks converging to the vanishing point + sheen
    fl_pts = [(L, FLOOR), (R, FLOOR), toward_vp((R, FLOOR), 3), toward_vp((L, FLOOR), 3)]
    lin(ctx, 0, FLOOR, 0, FLOOR + 900, [(0, mix(FLOORC, (0.45, 0.18, 0.1), 0.35)), (0.35, FLOORC), (1, mix(FLOORC, (1, 0.8, 0.55), 0.15))])
    poly(ctx, fl_pts); ctx.fill()
    ctx.save(); poly(ctx, fl_pts); ctx.clip()
    rndp = random.Random(5)
    for i in range(-14, 15):   # per-plank tone + grain streaks
        p0, p1 = (VP[0] + i * 120, FLOOR), (VP[0] + (i + 1) * 120, FLOOR)
        q0, q1 = toward_vp(p0, 3), toward_vp(p1, 3)
        poly(ctx, [p0, p1, q1, q0])
        tone = rndp.uniform(-0.09, 0.09)
        ctx.set_source_rgba(0.45 + tone, 0.2 + tone * 0.6, 0.05, 0.16 + abs(tone)); ctx.fill()
        for g_ in range(7):
            t0 = rndp.uniform(0.05, 0.95)
            a0 = (p0[0] + (p1[0] - p0[0]) * t0, FLOOR)
            a1 = toward_vp(a0, 3)
            ctx.move_to(*a0)
            w_ = rndp.uniform(-6, 6)
            ctx.curve_to(a0[0] + (a1[0] - a0[0]) * 0.3 + w_, a0[1] + (a1[1] - a0[1]) * 0.3, a0[0] + (a1[0] - a0[0]) * 0.6 - w_, a0[1] + (a1[1] - a0[1]) * 0.6, *a1)
            ctx.set_source_rgba(0.35, 0.12, 0.03, rndp.uniform(0.05, 0.13)); ctx.set_line_width(rndp.uniform(1.0, 3.0)); ctx.stroke()
    for i in range(-14, 15):
        xb = VP[0] + i * 120
        p0 = (xb, FLOOR)
        p1 = toward_vp(p0, 3)
        ctx.move_to(*p0); ctx.line_to(*p1)
        ctx.set_source_rgba(0.45, 0.17, 0.08, 0.35); ctx.set_line_width(3); ctx.stroke()
    for j, d in enumerate((40, 110, 210, 350, 540, 800)):   # plank end joints (staggered)
        y = FLOOR + d
        for i in range(-14, 15):
            if (i + j) % 3:
                continue
            t = (y - FLOOR) / (FLOOR - VP[1])
            xa = VP[0] + i * 120 * (1 + t); xb = VP[0] + (i + 1) * 120 * (1 + t)
            ctx.move_to(xa, y); ctx.line_to(xb, y)
        ctx.set_source_rgba(0.45, 0.17, 0.08, 0.25); ctx.set_line_width(2.5); ctx.stroke()
    # glossy sheen streak under the window
    g = cairo.RadialGradient(420, FLOOR + 260, 20, 420, FLOOR + 260, 520)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0)
    ctx.set_source(g); ctx.paint()
    ctx.restore()
    # room-corner ambient occlusion
    for x0 in (L, R):
        g = cairo.LinearGradient(x0 - 60, 0, x0 + 60, 0)
        g.add_color_stop_rgba(0, 0.3, 0.08, 0.15, 0); g.add_color_stop_rgba(0.5, 0.3, 0.08, 0.15, 0.22); g.add_color_stop_rgba(1, 0.3, 0.08, 0.15, 0)
        ctx.set_source(g); ctx.rectangle(x0 - 60, TOP, 120, FLOOR - TOP); ctx.fill()
    g = cairo.LinearGradient(0, FLOOR - 50, 0, FLOOR + 40)
    g.add_color_stop_rgba(0, 0.3, 0.08, 0.15, 0); g.add_color_stop_rgba(0.6, 0.3, 0.08, 0.15, 0.28); g.add_color_stop_rgba(1, 0.3, 0.08, 0.15, 0)
    ctx.set_source(g); ctx.rectangle(L, FLOOR - 50, R - L, 90); ctx.fill()


# ------------------------------------------------------------------ props
def window(ctx, lf, x=190, y=520, w=380, h=520):
    d = 34   # recess depth
    soft_shadow(ctx, lambda c, s: rrect(c, x - 26 - s / 2, y - 26 - s / 2, w + 52 + s, h + 52 + s, 16), 10, 14, 0.3)
    rrect(ctx, x - 26, y - 26, w + 52, h + 52, 16)
    lin(ctx, x, y - 26, x, y + h + 26, [(0, hx('ffffff')), (1, hx('f0dccb'))]); ctx.fill()
    # sky + snowy hill inside
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    lin(ctx, 0, y, 0, y + h, [(0, hx('5ec8ff')), (0.7, hx('bfeaff')), (1, hx('ffffff'))]); ctx.paint()
    ctx.arc(x + w * 0.75, y + 110, 60, 0, 2 * math.pi)
    g = cairo.RadialGradient(x + w * 0.75, y + 110, 0, x + w * 0.75, y + 110, 120)
    g.add_color_stop_rgba(0, 1, 0.98, 0.85, 1); g.add_color_stop_rgba(1, 1, 0.98, 0.85, 0)
    ctx.set_source(g); ctx.paint()
    for (px, ph, c) in ((x + 90, 230, hx('1f9e5a')), (x + 230, 300, hx('17874c'))):
        poly(ctx, [(px - 70, y + h - 60), (px, y + h - 60 - ph), (px + 70, y + h - 60)])
        lin(ctx, px - 70, 0, px + 70, 0, [(0, mix(c, (1, 1, 1), 0.25)), (1, mix(c, (0, 0.1, 0.1), 0.3))]); ctx.fill()
    ctx.arc(x + w / 2, y + h + 140, w * 0.85, 0, 2 * math.pi)
    lin(ctx, 0, y + h - 120, 0, y + h, [(0, hx('ffffff')), (1, hx('d7ecff'))]); ctx.fill()
    rnd = random.Random(3)
    for k in range(26):
        sx = x + (rnd.uniform(0, w) + 12 * math.sin(lf * 0.05 + k)) % w
        sy = y + (rnd.uniform(0, h) + lf * 3.2 * rnd.uniform(0.6, 1.2)) % h
        ctx.arc(sx, sy, rnd.uniform(3, 6), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.restore()
    # recess inner faces (depth)
    poly(ctx, [(x, y), (x + w, y), (x + w - d, y + d), (x + d, y + d)]); ctx.set_source_rgba(0.55, 0.35, 0.35, 0.35); ctx.fill()
    poly(ctx, [(x, y), (x + d, y + d), (x + d, y + h), (x, y + h)]); ctx.set_source_rgba(0.55, 0.35, 0.35, 0.22); ctx.fill()
    # mullions
    for (a0, a1) in (((x + w / 2, y), (x + w / 2, y + h)), ((x, y + h * 0.45), (x + w, y + h * 0.45))):
        ctx.move_to(*a0); ctx.line_to(*a1); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_width(16); ctx.stroke()
    # sill: a box (top face + front face)
    poly(ctx, [(x - 46, y + h + 20), (x + w + 46, y + h + 20), (x + w + 66, y + h + 46), (x - 66, y + h + 46)])
    lin(ctx, 0, y + h + 20, 0, y + h + 46, [(0, hx('ffffff')), (1, hx('f3e4d6'))]); ctx.fill()
    ctx.rectangle(x - 66, y + h + 46, w + 132, 26)
    lin(ctx, 0, y + h + 46, 0, y + h + 72, [(0, hx('e8cdb8')), (1, hx('c99f8c'))]); ctx.fill()
    # little potted plant on the sill
    pot(ctx, x + w - 40, y + h + 22, 0.75, lf)


def pot(ctx, x, y, s, lf):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, a in enumerate((-0.7, -0.25, 0.2, 0.65)):
        ctx.save(); ctx.translate(0, -70); ctx.rotate(a + 0.04 * math.sin(lf * 0.1 + k))
        ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-40, -60, -20, -130, 0, -150); ctx.curve_to(20, -130, 40, -60, 0, 0)
        lin(ctx, -40, 0, 40, 0, [(0, hx('5fe08a')), (1, hx('15884a'))]); ctx.fill()
        ctx.restore()
    ctx.new_path(); ctx.move_to(-48, -80); ctx.line_to(48, -80); ctx.line_to(36, 0); ctx.line_to(-36, 0); ctx.close_path()
    lin(ctx, -48, 0, 48, 0, [(0, hx('ff9a6a')), (0.45, hx('ff6a3d')), (1, hx('b83a2a'))]); ctx.fill()
    ctx.save(); ctx.translate(0, -80); ctx.scale(1, 0.22); ctx.arc(0, 0, 48, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*hx('6a3020'), 1); ctx.fill()
    ctx.restore()


def frame_pic(ctx, x, y, w, h, col, inner):
    soft_shadow(ctx, lambda c, s: rrect(c, x - s / 2, y - s / 2, w + s, h + s, 8), 12, 16, 0.35)
    rrect(ctx, x, y, w, h, 8)
    lin(ctx, x, y, x + w, y + h, [(0, mix(col, (1, 1, 1), 0.45)), (0.5, col), (1, mix(col, (0.2, 0, 0.2), 0.35))]); ctx.fill()
    rrect(ctx, x + 18, y + 18, w - 36, h - 36, 4)
    lin(ctx, x, y, x, y + h, [(0, hx('fffaf0')), (1, hx('ffe9d2'))]); ctx.fill()
    inner(ctx, x + w / 2, y + h / 2)
    # glass glint
    poly(ctx, [(x + 24, y + 24), (x + w * 0.45, y + 24), (x + 24, y + h * 0.5)]); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()


def heart(ctx, cx, cy, s=1.0, col=hx('ff3b7a')):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, 22); ctx.curve_to(-50, -10, -26, -46, 0, -20); ctx.curve_to(26, -46, 50, -10, 0, 22)
    g = cairo.RadialGradient(-12, -14, 2, 0, 0, 44); g.add_color_stop_rgba(0, *mix(col, (1, 1, 1), 0.5), 1); g.add_color_stop_rgba(1, *col, 1)
    ctx.set_source(g); ctx.fill(); ctx.restore()


def sphere(ctx, cx, cy, r, col, a=1.0):
    g = cairo.RadialGradient(cx - r * 0.35, cy - r * 0.4, r * 0.08, cx, cy, r * 1.05)
    g.add_color_stop_rgba(0, *mix(col, (1, 1, 1), 0.6), a); g.add_color_stop_rgba(0.5, *col, a); g.add_color_stop_rgba(1, *mix(col, (0.2, 0, 0.25), 0.4), a)
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()


def hooks(ctx, lf, x=1090, y=980, w=380):
    soft_shadow(ctx, lambda c, s: rrect(c, x - s / 2, y - s / 2, w + s, 40 + s, 10), 10, 16, 0.35)
    rrect(ctx, x, y, w, 40, 10)
    lin(ctx, 0, y, 0, y + 40, [(0, hx('e9a66a')), (0.4, hx('c47a42')), (1, hx('8a4f28'))]); ctx.fill()
    sw = 5 * math.sin(lf * 0.08)
    # red puffy coat (shaded, quilted)
    ctx.save(); ctx.translate(x + 70, y + 40); ctx.rotate(math.radians(sw * 0.4))
    soft_shadow(ctx, lambda c, s: poly(c, [(-10, 0), (-90 - s, 260 + s), (90 + s, 260 + s), (10, 0)]), 16, 10, 0.3)
    ctx.new_path(); ctx.move_to(-14, 0); ctx.curve_to(-60, 40, -100, 160, -92, 262); ctx.line_to(92, 262); ctx.curve_to(100, 160, 60, 40, 14, 0); ctx.close_path()
    lin(ctx, -100, 0, 100, 0, [(0, hx('ff7a8a')), (0.4, hx('ff2d55')), (1, hx('a8103a'))]); ctx.fill()
    for k in range(4):
        ctx.move_to(-80 + 4 * k, 70 + 50 * k); ctx.curve_to(-30, 80 + 50 * k, 30, 80 + 50 * k, 80 - 4 * k, 70 + 50 * k)
        ctx.set_source_rgba(0.55, 0.02, 0.15, 0.45); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    # green scarf
    ctx.save(); ctx.translate(x + 300, y + 40); ctx.rotate(math.radians(-sw * 0.5))
    ctx.new_path(); ctx.move_to(-30, 0); ctx.line_to(30, 0); ctx.line_to(40, 210); ctx.line_to(-20, 210); ctx.close_path()
    lin(ctx, -30, 0, 40, 0, [(0, hx('5fe08a')), (1, hx('118a48'))]); ctx.fill()
    for k in range(5):
        ctx.move_to(-20 + 4 * k, 230); ctx.line_to(-20 + 4 * k + 6, 200); ctx.set_source_rgba(*hx('118a48'), 1); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    # blue beanie with pompom
    sphere(ctx, x + 190, y + 90, 46, hx('2f8bff'))
    sphere(ctx, x + 190, y + 38, 20, hx('ffffff'))
    for k in range(4):
        sphere(ctx, x + 30 + k * 105, y + 20, 11, hx('ffd23f'))


def bench(ctx, x=230, w=420, top=FLOOR - 190, lf=0):
    soft_shadow(ctx, lambda c, s: poly(c, [(x - s, FLOOR - 4), (x + w + s, FLOOR - 4), (x + w + 30 + s, FLOOR + 30 + s), (x - 30 - s, FLOOR + 30 + s)]), 0, 0, 0.5)
    for lx in (x + 30, x + w - 60):   # legs (boxes)
        ctx.rectangle(lx, top + 40, 30, FLOOR - top - 40)
        lin(ctx, lx, 0, lx + 30, 0, [(0, hx('d48a50')), (1, hx('7a4320'))]); ctx.fill()
    d = 46
    poly(ctx, [(x, top), (x + w, top), (x + w + 24, top + d * 0.5), (x - 24, top + d * 0.5)])   # top face
    lin(ctx, 0, top, 0, top + d * 0.5, [(0, hx('f7c08a')), (1, hx('e09a5c'))]); ctx.fill()
    ctx.rectangle(x - 24, top + d * 0.5, w + 48, 30)                                            # front face
    lin(ctx, 0, top + d * 0.5, 0, top + d * 0.5 + 30, [(0, hx('c47a42')), (1, hx('8a4f28'))]); ctx.fill()
    # cushions + a pile of hats
    for cx, cy, col in ((x + 110, top - 20, hx('ffb02e')), (x + 260, top - 18, hx('9a5cff'))):
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.55)
        sphere(ctx, 0, 0, 80, col); ctx.restore()
    sphere(ctx, x + 360, top - 36, 30, hx('ff3b7a'))


def door(ctx, lf, x=1560, w=300, top=820, open_=0.0):
    soft_shadow(ctx, lambda c, s: rrect(c, x - 30 - s / 2, top - 30 - s / 2, w + 60 + s, FLOOR - top + 30 + s, 10), 12, 0, 0.3)
    rrect(ctx, x - 30, top - 30, w + 60, FLOOR - top + 30, 10)
    lin(ctx, 0, top, 0, FLOOR, [(0, hx('ffffff')), (1, hx('ead4c2'))]); ctx.fill()
    if open_ > 0:   # snowy morning outside the open doorway
        ctx.save(); ctx.rectangle(x, top, w, FLOOR - top); ctx.clip()
        lin(ctx, 0, top, 0, FLOOR, [(0, hx('7fd0ff')), (0.65, hx('d6f1ff')), (1, hx('ffffff'))]); ctx.paint()
        for (px, ph, c) in ((x + 60, 300, hx('1f9e5a')), (x + 210, 380, hx('17874c'))):
            poly(ctx, [(px - 80, FLOOR - 150), (px, FLOOR - 150 - ph), (px + 80, FLOOR - 150)])
            lin(ctx, px - 80, 0, px + 80, 0, [(0, mix(c, (1, 1, 1), 0.25)), (1, mix(c, (0, 0.1, 0.1), 0.3))]); ctx.fill()
            sphere(ctx, px, FLOOR - 150 - ph * 0.55, 26, hx('ffffff'), 0.9)
        ctx.save(); ctx.translate(x + w / 2, FLOOR + 40); ctx.scale(1, 0.35)
        ctx.arc(0, 0, w * 1.1, 0, 2 * math.pi); ctx.restore()
        lin(ctx, 0, FLOOR - 200, 0, FLOOR, [(0, hx('ffffff')), (1, hx('cfe6ff'))]); ctx.fill()
        rnd = random.Random(9)
        for k in range(22):
            sx = x + (rnd.uniform(0, w) + 10 * math.sin(lf * 0.05 + k)) % w
            sy = top + (rnd.uniform(0, FLOOR - top) + lf * 3.0 * rnd.uniform(0.6, 1.2)) % (FLOOR - top)
            ctx.arc(sx, sy, rnd.uniform(3, 6), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
        ctx.restore()
        # cold light spilling onto the floor
        g = cairo.LinearGradient(0, FLOOR, 0, FLOOR + 300)
        g.add_color_stop_rgba(0, 0.8, 0.92, 1, 0.35 * open_); g.add_color_stop_rgba(1, 0.8, 0.92, 1, 0)
        poly(ctx, [(x, FLOOR), (x + w, FLOOR), (x + w + 160, FLOOR + 300), (x - 120, FLOOR + 300)]); ctx.set_source(g); ctx.fill()
    # door leaf, hinged on the right: swings toward the camera and narrows as it opens
    lw_ = w * (1 - 0.84 * open_)
    x0 = x + w - lw_
    ctx.save()
    poly(ctx, [(x0, top - 14 * open_), (x + w, top), (x + w, FLOOR), (x0, FLOOR + 14 * open_)])
    ctx.clip_preserve()
    lin(ctx, x0, 0, x + w, 0, [(0, hx('3fd6b0')), (0.5, hx('1fb592')), (1, hx('0b7a64'))]); ctx.fill()
    ctx.translate(x0, 0); ctx.scale(lw_ / w, 1); ctx.translate(-x, 0)
    for (py, ph) in ((top + 50, 260), (top + 360, 290)):
        rrect(ctx, x + 40, py, w - 80, ph, 12)
        lin(ctx, x + 40, py, x + w - 40, py + ph, [(0, (1, 1, 1, 0.3)), (0.5, (1, 1, 1, 0)), (1, (0, 0.2, 0.2, 0.3))]); ctx.fill()
    ctx.restore()
    if open_ < 0.5:
        ctx.save(); ctx.translate(x0, 0); ctx.scale(lw_ / w, 1); ctx.translate(-x, 0)
        sphere(ctx, x + 40, top + 390, 18, hx('ffd23f'))
        for k in range(18):
            a = k / 18 * 2 * math.pi
            sphere(ctx, x + w / 2 + 70 * math.cos(a), top + 150 + 70 * math.sin(a), 24, hx('1fa35a') if k % 3 else hx('2fcc6e'))
        for k in range(5):
            a = k / 5 * 2 * math.pi + 0.3
            sphere(ctx, x + w / 2 + 72 * math.cos(a), top + 150 + 72 * math.sin(a), 10, hx('ff2d55'))
        ctx.restore()


def rug(ctx, cx=760, cy=FLOOR + 140, rx=560, ry=120, col=hx('b07cff')):
    ctx.save(); ctx.translate(cx, cy + 10); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*mix(col, (0.25, 0.05, 0.3), 0.5), 1); ctx.fill()                     # thickness
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, ry / rx)
    g = cairo.RadialGradient(-rx * 0.3, -rx * 0.3, 10, 0, 0, rx)
    g.add_color_stop_rgba(0, *mix(col, (1, 1, 1), 0.4), 1); g.add_color_stop_rgba(1, *col, 1)
    ctx.arc(0, 0, rx, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    ctx.arc(0, 0, rx * 0.72, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def cat_bed(ctx, lf, cx=1720, cy=FLOOR + 80, cat=True):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.32)
    sphere(ctx, 0, 0, 150, hx('5ac8ff')); sphere(ctx, 0, -20, 110, hx('b8ecff'))
    ctx.restore()
    if not cat:
        return
    # sleeping orange cat: body + head spheres, breathing
    br = 1 + 0.03 * math.sin(lf * 0.15)
    ctx.save(); ctx.translate(cx, cy - 34); ctx.scale(br, 0.62 * br); sphere(ctx, 0, 0, 90, hx('ffa53d')); ctx.restore()
    sphere(ctx, cx + 70, cy - 52, 46, hx('ffb355'))
    for ex in (-1, 1):
        poly(ctx, [(cx + 70 + ex * 18 - 14, cy - 82), (cx + 70 + ex * 30, cy - 112), (cx + 70 + ex * 38, cy - 76)])
        ctx.set_source_rgba(*hx('f08a20'), 1); ctx.fill()
        ctx.move_to(cx + 70 + ex * 16 - 8, cy - 54); ctx.curve_to(cx + 70 + ex * 16 - 4, cy - 48, cx + 70 + ex * 16 + 4, cy - 48, cx + 70 + ex * 16 + 8, cy - 54)
        ctx.set_source_rgba(0.3, 0.12, 0.05, 0.9); ctx.set_line_width(3.5); ctx.stroke()
    t = math.sin(lf * 0.12)
    ctx.move_to(cx - 80, cy - 20); ctx.curve_to(cx - 140, cy - 30 + 25 * t, cx - 150, cy - 80 - 25 * t, cx - 110 + 20 * t, cy - 110)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*hx('f08a20'), 1); ctx.set_line_width(22); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    # zzz
    for k in range(3):
        ph = (lf * 0.02 + k / 3) % 1
        ctx.save(); ctx.translate(cx + 120 + 30 * ph, cy - 140 - 90 * ph); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph))
        ctx.select_font_face("Lilita One"); ctx.set_font_size(30 + 10 * k); ctx.show_text("z"); ctx.restore()


def god_rays(ctx, lf):
    """soft beams of light from the window down to the floor"""
    for k, (x0, x1) in enumerate(((210, 330), (360, 470), (480, 560))):
        a = 0.10 + 0.02 * math.sin(lf * 0.04 + k)
        g = cairo.LinearGradient(0, 560, 0, FLOOR + 380)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, a); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0)
        poly(ctx, [(x0, 560), (x1, 560), (x1 + 520, FLOOR + 380), (x0 + 300, FLOOR + 380)]); ctx.set_source(g); ctx.fill()


def light_patch(ctx, lf):
    """warm window light on the floor (perspective) + dust motes"""
    pts = [(260, FLOOR + 10), (600, FLOOR + 10), (980, FLOOR + 380), (380, FLOOR + 380)]
    g = cairo.LinearGradient(0, FLOOR, 0, FLOOR + 380)
    g.add_color_stop_rgba(0, 1, 0.93, 0.62, 0.38); g.add_color_stop_rgba(1, 1, 0.93, 0.62, 0.12)
    poly(ctx, pts); ctx.set_source(g); ctx.fill()
    rnd = random.Random(11)
    for k in range(14):
        x = rnd.uniform(240, 900) + 20 * math.sin(lf * 0.03 + k); y = rnd.uniform(1050, FLOOR + 300) - (lf * 0.6) % 200
        ctx.arc(x, y, rnd.uniform(2, 4), 0, 2 * math.pi); ctx.set_source_rgba(1, 0.97, 0.8, 0.55); ctx.fill()


def boot_tray(ctx, x=1300):
    poly(ctx, [(x, FLOOR - 6), (x + 230, FLOOR - 6), (x + 250, FLOOR + 20), (x - 20, FLOOR + 20)])
    lin(ctx, 0, FLOOR - 6, 0, FLOOR + 20, [(0, hx('8fb6ff')), (1, hx('4a72c0'))]); ctx.fill()
    for bx in (x + 40, x + 140):   # two brown grown-up boots
        rrect(ctx, bx, FLOOR - 120, 46, 110, 12)
        lin(ctx, bx, 0, bx + 46, 0, [(0, hx('c47a42')), (1, hx('6a3a1c'))]); ctx.fill()
        rrect(ctx, bx, FLOOR - 40, 90, 34, 14)
        lin(ctx, 0, FLOOR - 40, 0, FLOOR - 6, [(0, hx('b06a36')), (1, hx('5a2e14'))]); ctx.fill()


def hall(ctx, lf, door_open=0.0):
    shell(ctx, lf)
    window(ctx, lf)
    frame_pic(ctx, 680, 520, 170, 210, hx('9a5cff'), lambda c, x, y: heart(c, x, y, 1.0))
    frame_pic(ctx, 900, 470, 190, 250, hx('2f8bff'), lambda c, x, y: sphere(c, x, y, 40, hx('ffc93c')))
    frame_pic(ctx, 1150, 560, 150, 180, hx('ff4fa0'), lambda c, x, y: [sphere(c, x + dx, y, 16, hx('ff8a3d')) for dx in (-34, 0, 34)])
    hooks(ctx, lf)
    door(ctx, lf, open_=door_open)
    light_patch(ctx, lf)
    god_rays(ctx, lf)
    rug(ctx)
    bench(ctx, lf=lf)
    boot_tray(ctx)
    cat_bed(ctx, lf)


# ------------------------------------------------------------------ living room (Dec 2026, tangled_lights)
def box3(ctx, x, y, w, h, d, col, ribbon=None):
    """a gift / crate box: front face x..x+w, y..y+h, top + right faces receding by d"""
    soft_shadow(ctx, lambda c, s: poly(c, [(x - s, y + h), (x + w + d * 0.6 + s, y + h - d * 0.4), (x + w + d + s, y + h + 14 + s), (x - 10 - s, y + h + 18 + s)]), 0, 0, 0.4)
    poly(ctx, [(x, y), (x + w, y), (x + w + d * 0.6, y - d * 0.45), (x + d * 0.6, y - d * 0.45)])
    lin(ctx, 0, y - d * 0.45, 0, y, [(0, mix(col, (1, 1, 1), 0.45)), (1, mix(col, (1, 1, 1), 0.2))]); ctx.fill()
    poly(ctx, [(x + w, y), (x + w + d * 0.6, y - d * 0.45), (x + w + d * 0.6, y + h - d * 0.45), (x + w, y + h)])
    ctx.set_source_rgba(*mix(col, (0.2, 0, 0.2), 0.4), 1); ctx.fill()
    ctx.rectangle(x, y, w, h)
    lin(ctx, x, 0, x + w, 0, [(0, mix(col, (1, 1, 1), 0.15)), (1, mix(col, (0.2, 0, 0.2), 0.15))]); ctx.fill()
    if ribbon:
        ctx.rectangle(x + w * 0.42, y, w * 0.16, h); ctx.set_source_rgba(*ribbon, 1); ctx.fill()
        poly(ctx, [(x + w * 0.42 + d * 0.3, y - d * 0.22 - 3), (x + w * 0.58 + d * 0.3, y - d * 0.22 - 3), (x + w * 0.58, y), (x + w * 0.42, y)])
        ctx.set_source_rgba(*mix(ribbon, (1, 1, 1), 0.3), 1); ctx.fill()
        for e in (-1, 1):
            ctx.save(); ctx.translate(x + w * 0.5 + d * 0.3 + e * 18, y - d * 0.25 - 10); ctx.scale(1, 0.6)
            sphere(ctx, 0, 0, 20, ribbon); ctx.restore()


def flames(ctx, cx, yb, w, lf):
    rnd = random.Random(2)
    for k in range(7):
        u = (k / 6) * 2 - 1
        h = (150 - 60 * abs(u)) * (0.85 + 0.25 * math.sin(lf * 0.45 + k * 1.7))
        x = cx + u * w * 0.36 + 6 * math.sin(lf * 0.3 + k)
        ww = w * 0.16 * (1 - 0.3 * abs(u))
        for layer, (c0, c1, sc) in enumerate(((hx('ff4a1f'), hx('ff9a1f'), 1.0), (hx('ffb02e'), hx('fff27a'), 0.6))):
            hh = h * sc; ww2 = ww * sc
            ctx.new_path(); ctx.move_to(x - ww2, yb)
            ctx.curve_to(x - ww2 * 1.2, yb - hh * 0.5, x - ww2 * 0.2 + 8 * math.sin(lf * 0.6 + k), yb - hh * 0.8, x + 6 * math.sin(lf * 0.5 + k), yb - hh)
            ctx.curve_to(x + ww2 * 0.3, yb - hh * 0.7, x + ww2 * 1.2, yb - hh * 0.5, x + ww2, yb)
            ctx.close_path()
            lin(ctx, 0, yb - hh, 0, yb, [(0, c1), (1, c0)]); ctx.fill()
    for k in range(3):   # logs
        rrect(ctx, cx - w * 0.36 + k * w * 0.2, yb - 18 + 6 * (k % 2), w * 0.34, 34, 16)
        lin(ctx, 0, yb - 18, 0, yb + 16, [(0, hx('a8643a')), (1, hx('4a2410'))]); ctx.fill()


def fireplace(ctx, lf, x=700, w=420, top=1100):
    d = 44
    soft_shadow(ctx, lambda c, s: rrect(c, x - 30 - s / 2, top - 40 - s / 2, w + 60 + s, FLOOR - top + 40 + s, 6), 14, 6, 0.35)
    # brick body
    ctx.rectangle(x, top, w, FLOOR - top)
    lin(ctx, x, 0, x + w, 0, [(0, hx('e8603f')), (0.5, hx('d4492e')), (1, hx('a8341f'))]); ctx.fill()
    ctx.save(); ctx.rectangle(x, top, w, FLOOR - top); ctx.clip()
    for j, y in enumerate(range(top, FLOOR, 38)):
        ctx.move_to(x, y); ctx.line_to(x + w, y)
        for xx in range(x + (0 if j % 2 else 40), x + w, 80):
            ctx.move_to(xx, y); ctx.line_to(xx, y + 38)
    ctx.set_source_rgba(1, 0.85, 0.7, 0.55); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # firebox (arch) with fire + glow
    fx0, fx1, fy0 = x + 80, x + w - 80, top + 150
    ctx.new_path(); ctx.move_to(fx0, FLOOR - 30); ctx.line_to(fx0, fy0 + 60); ctx.curve_to(fx0, fy0 - 10, fx1, fy0 - 10, fx1, fy0 + 60); ctx.line_to(fx1, FLOOR - 30); ctx.close_path()
    lin(ctx, 0, fy0, 0, FLOOR, [(0, hx('2a0e10')), (1, hx('5a2010'))]); ctx.fill()
    flames(ctx, (fx0 + fx1) / 2, FLOOR - 40, fx1 - fx0, lf)
    g = cairo.RadialGradient((fx0 + fx1) / 2, FLOOR - 80, 10, (fx0 + fx1) / 2, FLOOR - 80, 520)
    fl_ = 0.32 + 0.06 * math.sin(lf * 0.5)
    g.add_color_stop_rgba(0, 1, 0.7, 0.3, fl_); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.set_source(g); ctx.rectangle(x - 400, top - 300, w + 800, FLOOR - top + 700); ctx.fill()
    # hearth slab on the floor (top face + front face)
    poly(ctx, [(x - 30, FLOOR), (x + w + 30, FLOOR), (x + w + 60, FLOOR + 40), (x - 60, FLOOR + 40)])
    lin(ctx, 0, FLOOR, 0, FLOOR + 40, [(0, hx('d8c8c0')), (1, hx('b8a49a'))]); ctx.fill()
    ctx.rectangle(x - 60, FLOOR + 40, w + 120, 18); ctx.set_source_rgba(*hx('8a766c'), 1); ctx.fill()
    # mantel shelf (box)
    poly(ctx, [(x - 50, top - 30), (x + w + 50, top - 30), (x + w + 70, top - 30 + d * 0.5), (x - 70, top - 30 + d * 0.5)])
    lin(ctx, 0, top - 30, 0, top - 8, [(0, hx('fff4e6')), (1, hx('e9d2bd'))]); ctx.fill()
    ctx.rectangle(x - 70, top - 8, w + 140, 34)
    lin(ctx, 0, top - 8, 0, top + 26, [(0, hx('e3c4a8')), (1, hx('a8826a'))]); ctx.fill()
    # stockings
    for k, (sx, col) in enumerate(((x + 40, hx('ff2d55')), (x + 170, hx('22b45a')), (x + 300, hx('2f8bff')))):
        sw_ = 3 * math.sin(lf * 0.05 + k)
        ctx.save(); ctx.translate(sx + 30, top + 24); ctx.rotate(math.radians(sw_))
        ctx.new_path(); ctx.move_to(-26, 0); ctx.line_to(26, 0); ctx.line_to(26, 120); ctx.curve_to(26, 160, 70, 150, 78, 172)
        ctx.curve_to(80, 200, 10, 206, -14, 186); ctx.curve_to(-30, 172, -26, 150, -26, 120); ctx.close_path()
        lin(ctx, -26, 0, 80, 0, [(0, mix(col, (1, 1, 1), 0.3)), (1, mix(col, (0.2, 0, 0.2), 0.3))]); ctx.fill()
        rrect(ctx, -32, -6, 64, 34, 12); lin(ctx, 0, -6, 0, 28, [(0, hx('ffffff')), (1, hx('dfe6ee'))]); ctx.fill()
        ctx.restore()
    # candles + a little clock on the mantel
    for cx_, hh in ((x + 20, 70), (x + 60, 50)):
        rrect(ctx, cx_ - 12, top - 30 - hh, 24, hh, 6); lin(ctx, cx_ - 12, 0, cx_ + 12, 0, [(0, hx('fffaf0')), (1, hx('e8d8c8'))]); ctx.fill()
        fy = top - 30 - hh - 16 + 2 * math.sin(lf * 0.7 + cx_)
        ctx.save(); ctx.translate(cx_, fy); ctx.scale(0.55, 1); sphere(ctx, 0, 0, 14, hx('ffc93c')); ctx.restore()
        g = cairo.RadialGradient(cx_, fy, 2, cx_, fy, 60); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.45); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); ctx.arc(cx_, fy, 60, 0, 2 * math.pi); ctx.fill()
    sphere(ctx, x + w - 50, top - 72, 40, hx('3fd6b0'))
    ctx.arc(x + w - 50, top - 72, 28, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.move_to(x + w - 50, top - 72); ctx.line_to(x + w - 50, top - 92); ctx.move_to(x + w - 50, top - 72); ctx.line_to(x + w - 36, top - 72)
    ctx.set_source_rgba(0.2, 0.1, 0.2, 1); ctx.set_line_width(4); ctx.stroke()


def xmas_tree(ctx, lf, cx=1620, base=FLOOR - 10, star=False):
    # skirt + trunk
    ctx.save(); ctx.translate(cx, base + 30); ctx.scale(1, 0.26)
    sphere(ctx, 0, 0, 230, hx('ff3b5c')); ctx.restore()
    ctx.rectangle(cx - 26, base - 110, 52, 120); lin(ctx, cx - 26, 0, cx + 26, 0, [(0, hx('a8643a')), (1, hx('5a2e14'))]); ctx.fill()
    tiers = ((base - 90, 250, 230), (base - 260, 205, 220), (base - 420, 160, 200), (base - 560, 110, 180))
    rnd = random.Random(8)
    for k, (yb, hw, h) in enumerate(tiers):
        soft_shadow(ctx, lambda c, s, yb=yb, hw=hw, h=h: poly(c, [(cx - hw - s, yb), (cx, yb - h - s), (cx + hw + s, yb)]), 10, 14, 0.25)
        ctx.new_path(); ctx.move_to(cx - hw, yb)
        n_ = 6
        for j in range(n_):      # scalloped lower edge
            x0 = cx - hw + 2 * hw * j / n_; x1 = cx - hw + 2 * hw * (j + 1) / n_
            ctx.curve_to(x0 + (x1 - x0) * 0.2, yb + 26, x1 - (x1 - x0) * 0.2, yb + 26, x1, yb)
        ctx.line_to(cx, yb - h); ctx.close_path()
        lin(ctx, cx - hw, 0, cx + hw, 0, [(0, hx('3ad07a')), (0.45, hx('19a356')), (1, hx('0b6a3a'))]); ctx.fill()
        for j in range(5):   # needle texture strokes
            yy = yb - h * (0.2 + 0.16 * j); ww = hw * (0.2 + 0.16 * j)
            ctx.move_to(cx - ww * 0.9, yy + 12); ctx.curve_to(cx - ww * 0.3, yy + 22, cx + ww * 0.3, yy + 22, cx + ww * 0.9, yy + 12)
            ctx.set_source_rgba(0.02, 0.3, 0.12, 0.35); ctx.set_line_width(4); ctx.stroke()
    cols = (hx('ff2d55'), hx('ffc93c'), hx('2f8bff'), hx('ff5fa8'), hx('ffffff'))
    for k, (yb, hw, h) in enumerate(tiers):
        for j in range(3):
            u = (j - 1) * 0.55 + rnd.uniform(-0.1, 0.1)
            sphere(ctx, cx + u * hw * 0.75, yb - 14 + rnd.uniform(-20, 4), 17 + 3 * (k < 2), cols[(k * 3 + j) % len(cols)])
    if star:
        ctx.save(); ctx.translate(cx, base - 750); poly(ctx, [(46 * math.cos(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else 0.45),
                                                               46 * math.sin(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else 0.45)) for i in range(10)])
        lin(ctx, -40, -40, 40, 40, [(0, hx('fff27a')), (1, hx('ffb02e'))]); ctx.fill(); ctx.restore()
    # gifts under the tree
    box3(ctx, cx - 250, base - 70, 120, 90, 50, hx('8a3cff'), hx('ffc93c'))
    box3(ctx, cx + 120, base - 100, 110, 120, 50, hx('2fbf8f'), hx('ff3b5c'))


def outlet(ctx, x=1250, y=1440):
    soft_shadow(ctx, lambda c, s: rrect(c, x - 30 - s / 2, y - 46 - s / 2, 60 + s, 92 + s, 10), 5, 7, 0.35)
    rrect(ctx, x - 30, y - 46, 60, 92, 10); lin(ctx, x - 30, y - 46, x + 30, y + 46, [(0, hx('ffffff')), (1, hx('e2dcd6'))]); ctx.fill()
    for yy in (y - 20, y + 20):
        for dx in (-9, 9):
            rrect(ctx, x + dx - 3, yy - 9, 6, 16, 2); ctx.set_source_rgba(0.25, 0.15, 0.15, 1); ctx.fill()


def bookshelf_lamp(ctx, lf, x=1290):
    """tall floor lamp with a glowing shade, between the fireplace and the tree"""
    ctx.rectangle(x - 6, 900, 12, FLOOR - 900); lin(ctx, x - 6, 0, x + 6, 0, [(0, hx('ffd88a')), (1, hx('9a6a2a'))]); ctx.fill()
    ctx.save(); ctx.translate(x, FLOOR - 6); ctx.scale(1, 0.3); sphere(ctx, 0, 0, 60, hx('c8962e')); ctx.restore()
    poly(ctx, [(x - 70, 900), (x + 70, 900), (x + 100, 1010), (x - 100, 1010)])
    lin(ctx, x - 100, 0, x + 100, 0, [(0, hx('fff6d8')), (0.5, hx('ffe3a0')), (1, hx('e8b860'))]); ctx.fill()
    g = cairo.RadialGradient(x, 1000, 10, x, 1060, 380)
    g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.4); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.rectangle(x - 420, 700, 840, 800); ctx.fill()


def living(ctx, lf, cat=True, star=False):
    """cosy December living room: mint striped walls, snowy window, brick fireplace + stockings, floor lamp,
    bare Christmas tree with gifts, wall outlet, rug, cat bed"""
    shell(ctx, lf, wall=hx('8fe0c8'), wall_hi=hx('d8fff0'), side=hx('5cc4a8'))
    window(ctx, lf, x=170, y=560, w=360, h=470)
    frame_pic(ctx, 790, 640, 240, 300, hx('ff8a1f'), lambda c, x, y: [sphere(c, x + dx, y + 10, 34, col) for dx, col in ((-46, hx('2f8bff')), (46, hx('ff5fa8')))])
    for k in range(9):     # paper snowflake garland across the wall
        u = k / 8
        xx = 600 + 1180 * u; yy = 420 + 60 * math.sin(u * math.pi)
        sphere(ctx, xx, yy, 13, hx('ffffff'))
    ctx.move_to(600, 420)
    ctx.curve_to(1000, 520, 1380, 520, 1780, 420); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(3); ctx.stroke()
    fireplace(ctx, lf)
    bookshelf_lamp(ctx, lf)
    outlet(ctx)
    light_patch(ctx, lf)
    god_rays(ctx, lf)
    rug(ctx, cx=980, cy=FLOOR + 150, rx=600, ry=125, col=hx('ff8fb8'))
    xmas_tree(ctx, lf, star=star)
    cat_bed(ctx, lf, cx=440, cy=FLOOR + 90, cat=cat)


# ------------------------------------------------------------------ couch (Dec 2026, fake_sleep)
def couch(ctx, lf, x=640, w=720, seat=1445, col=None, pillow=True):
    """big plush 3D sofa facing the camera: back cushions, two armrests, seat front, wooden feet, throw pillow.
    seat = y of the seat top; front face drops to FLOOR + 10"""
    col = col or hx('3a7bd5')
    bot = FLOOR + 22
    soft_shadow(ctx, lambda c, s: rrect(c, x - 20 - s, bot - 30 - s, w + 40 + 2 * s, 60 + 2 * s, 30), 0, 0, 0.35, spread=16)
    for fx in (x + 40, x + w - 60):        # wooden feet
        ctx.rectangle(fx, bot - 20, 20, 26); lin(ctx, fx, 0, fx + 20, 0, [(0, hx('a8743a')), (1, hx('6a4220'))]); ctx.fill()
    # back
    rrect(ctx, x + 20, seat - 200, w - 40, 230, 46)
    lin(ctx, 0, seat - 200, 0, seat + 30, [(0, mix(col, (1, 1, 1), 0.35)), (1, mix(col, (0.1, 0, 0.2), 0.25))]); ctx.fill()
    for k in range(2):                     # two back cushions with soft seams
        cx0 = x + 110 + k * (w - 220) / 2
        rrect(ctx, cx0, seat - 180, (w - 220) / 2 - 10, 190, 40)
        lin(ctx, 0, seat - 180, 0, seat + 10, [(0, mix(col, (1, 1, 1), 0.45)), (1, mix(col, (0.1, 0, 0.2), 0.1))]); ctx.fill()
        outline(ctx, 2.5)
    # seat
    rrect(ctx, x + 60, seat - 30, w - 120, 70, 26)
    lin(ctx, 0, seat - 30, 0, seat + 40, [(0, mix(col, (1, 1, 1), 0.4)), (1, mix(col, (1, 1, 1), 0.1))]); ctx.fill()
    ctx.rectangle(x + 40, seat + 30, w - 80, bot - seat - 40)
    lin(ctx, 0, seat + 30, 0, bot, [(0, mix(col, (0.1, 0, 0.2), 0.05)), (1, mix(col, (0.1, 0, 0.2), 0.35))]); ctx.fill()
    ctx.move_to(x + w / 2, seat + 34); ctx.line_to(x + w / 2, bot - 16); ctx.set_source_rgba(0, 0, 0.1, 0.18); ctx.set_line_width(3); ctx.stroke()
    # armrests (rounded tops, front faces)
    for ax in (x, x + w - 110):
        rrect(ctx, ax, seat - 110, 110, bot - seat + 100, 48)
        lin(ctx, ax, 0, ax + 110, 0, [(0, mix(col, (1, 1, 1), 0.3)), (0.5, mix(col, (1, 1, 1), 0.12)), (1, mix(col, (0.1, 0, 0.2), 0.25))]); ctx.fill()
        ctx.save(); ctx.translate(ax + 55, seat - 92); ctx.scale(1, 0.32); sphere(ctx, 0, 0, 50, mix(col, (1, 1, 1), 0.45), 0.9); ctx.restore()
        outline(ctx, 2.5)
    if pillow:                             # pink throw pillow on the right
        px, py = x + w - 200, seat - 60
        ctx.save(); ctx.translate(px, py); ctx.rotate(0.18)
        rrect(ctx, -62, -62, 124, 124, 34)
        lin(ctx, -62, -62, 62, 62, [(0, hx('ffb3d1')), (1, hx('ff5fa8'))]); ctx.fill()
        for dx in (-30, 0, 30):
            sphere(ctx, dx, 0, 9, hx('ffffff'), 0.8)
        ctx.restore()
    # knitted blanket draped over the left arm
    poly(ctx, [(x - 6, seat - 96), (x + 120, seat - 104), (x + 140, seat + 120), (x + 110, seat + 170), (x - 10, seat + 150)])
    lin(ctx, x, 0, x + 140, 0, [(0, hx('ffd35a')), (1, hx('f0a020'))]); ctx.fill()
    for k in range(5):
        yy = seat - 70 + 46 * k
        ctx.move_to(x, yy); ctx.line_to(x + 128, yy - 6); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5); ctx.stroke()
