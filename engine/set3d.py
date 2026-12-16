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
def box3(ctx, x, y, w, h, d, col, ribbon=None, shadow=True):
    """a gift / crate box: front face x..x+w, y..y+h, top + right faces receding by d"""
    if shadow:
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


# ------------------------------------------------------------------ front yard (Dec 2026, come_inside)
HORIZ = 1250       # where the snowy yard meets the far hills


def pine(ctx, cx, base, h, w, col=hx('1f9e5a'), snow=True):
    """chunky 3D pine: 3 shaded tiers with snow caps"""
    ctx.rectangle(cx - w * 0.08, base - h * 0.14, w * 0.16, h * 0.16)
    lin(ctx, cx - w * 0.08, 0, cx + w * 0.08, 0, [(0, hx('a8643a')), (1, hx('5a2e14'))]); ctx.fill()
    for k in range(3):
        yb = base - h * (0.1 + 0.26 * k); hw = w * (0.5 - 0.12 * k); th = h * 0.42
        soft_shadow(ctx, lambda c, s, yb=yb, hw=hw, th=th: poly(c, [(cx - hw - s, yb), (cx, yb - th - s), (cx + hw + s, yb)]), 8, 10, 0.2)
        poly(ctx, [(cx - hw, yb), (cx, yb - th), (cx + hw, yb)])
        lin(ctx, cx - hw, 0, cx + hw, 0, [(0, mix(col, (1, 1, 1), 0.2)), (0.45, col), (1, mix(col, (0, 0.1, 0.1), 0.4))]); ctx.fill()
        if snow:
            ctx.new_path(); ctx.move_to(cx - hw * 0.55, yb - th * 0.45)
            ctx.curve_to(cx - hw * 0.3, yb - th * 0.35, cx - hw * 0.15, yb - th * 0.5, cx, yb - th * 0.42)
            ctx.curve_to(cx + hw * 0.2, yb - th * 0.34, cx + hw * 0.35, yb - th * 0.48, cx + hw * 0.55, yb - th * 0.45)
            ctx.line_to(cx, yb - th); ctx.close_path()
            lin(ctx, 0, yb - th, 0, yb - th * 0.4, [(0, hx('ffffff')), (1, hx('d6ecff'))]); ctx.fill()


def snowman(ctx, lf, cx=330, base=1440, s=1.0):
    ctx.save(); ctx.translate(cx, base); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.25); sphere(ctx, 0, 30, 150, hx('b8d6ff'), 0.6); ctx.restore()
    for r, y in ((120, -100), (90, -280), (64, -420)):
        sphere(ctx, 0, y, r, hx('ffffff'))
    for y in (-300, -250, -205):
        sphere(ctx, 0, y, 9, hx('3a3a4a'))
    for dx in (-22, 22):
        sphere(ctx, dx, -432, 8, hx('2a2a3a'))
    poly(ctx, [(0, -418), (70, -406), (0, -400)]); lin(ctx, 0, 0, 70, 0, [(0, hx('ffa53d')), (1, hx('e06a10'))]); ctx.fill()
    # red scarf, tail swaying
    rrect(ctx, -70, -360, 140, 30, 14); lin(ctx, 0, -360, 0, -330, [(0, hx('ff5a7a')), (1, hx('c0103a'))]); ctx.fill()
    sw = 6 * math.sin(lf * 0.1)
    poly(ctx, [(30, -340), (64 + sw, -250), (36 + sw, -246), (12, -336)]); lin(ctx, 0, 0, 60, 0, [(0, hx('ff5a7a')), (1, hx('c0103a'))]); ctx.fill()
    # stick arms
    for e in (-1, 1):
        ctx.move_to(e * 80, -300); ctx.line_to(e * 190, -380 + 8 * math.sin(lf * 0.08 + e)); ctx.line_to(e * 215, -400)
        ctx.move_to(e * 165, -366); ctx.line_to(e * 175, -410)
        ctx.set_source_rgba(*hx('6a3a1c'), 1); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    # blue bucket hat
    poly(ctx, [(-50, -470), (50, -470), (40, -540), (-40, -540)]); lin(ctx, -50, 0, 50, 0, [(0, hx('7fb8ff')), (1, hx('1f5fc0'))]); ctx.fill()
    ctx.restore()


def picket_fence(ctx, x0=-400, x1=1440, y=1320):
    ctx.rectangle(x0, y - 120, x1 - x0, 18); lin(ctx, 0, y - 120, 0, y - 100, [(0, hx('e0a06a')), (1, hx('9a5a2e'))]); ctx.fill()
    ctx.rectangle(x0, y - 60, x1 - x0, 18); ctx.fill()
    x = x0
    while x < x1:
        poly(ctx, [(x, y), (x, y - 150), (x + 18, y - 172), (x + 36, y - 150), (x + 36, y)])
        lin(ctx, x, 0, x + 36, 0, [(0, hx('f0b47a')), (0.5, hx('d08a50')), (1, hx('8a4f28'))]); ctx.fill()
        sphere(ctx, x + 18, y - 168, 14, hx('ffffff'))   # snow cap
        x += 62
    ctx.save(); ctx.translate((x0 + x1) / 2, y + 6); ctx.scale(1, 0.05)
    ctx.arc(0, 0, (x1 - x0) / 2, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.45, 0.6, 0.85, 0.25); ctx.fill()


def mailbox(ctx, x=1240, base=1360):
    ctx.rectangle(x - 10, base - 170, 20, 170); lin(ctx, x - 10, 0, x + 10, 0, [(0, hx('a8743a')), (1, hx('6a4220'))]); ctx.fill()
    rrect(ctx, x - 60, base - 240, 120, 76, 34); lin(ctx, 0, base - 240, 0, base - 164, [(0, hx('6ab4ff')), (1, hx('1f5fc0'))]); ctx.fill()
    ctx.rectangle(x + 46, base - 260, 10, 50); ctx.set_source_rgba(*hx('ff2d55'), 1); ctx.fill()
    rrect(ctx, x - 64, base - 254, 128, 28, 14); lin(ctx, 0, base - 254, 0, base - 226, [(0, hx('ffffff')), (1, hx('d6ecff'))]); ctx.fill()


def house_front(ctx, lf, door_open=1.0, x0=1420, glow=1.0):
    """yellow siding house front with the teal front door (opening x 1560..1860), warm hallway inside,
    snowy eave with string lights + icicles, wall lamp, doormat, shovelled path"""
    dx0, dw, top = 1560, 300, 820
    soft_shadow(ctx, lambda c, s: c.rectangle(x0 - 30 - s, 200, 60 + s, FLOOR - 200), -20, 0, 0.35)
    ctx.rectangle(x0, 200, 3000, FLOOR - 200 + 10)
    lin(ctx, x0, 0, x0 + 900, 0, [(0, hx('ffd77a')), (0.5, hx('ffcf5c')), (1, hx('f0b640'))]); ctx.fill()
    for y in range(230, FLOOR, 46):   # siding boards: highlight + shadow line
        ctx.rectangle(x0, y, 3000, 6); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
        ctx.rectangle(x0, y + 40, 3000, 5); ctx.set_source_rgba(0.6, 0.35, 0.05, 0.22); ctx.fill()
    # foundation
    ctx.rectangle(x0, FLOOR - 70, 3000, 80); lin(ctx, 0, FLOOR - 70, 0, FLOOR + 10, [(0, hx('b8a6c8')), (1, hx('7a6a8e'))]); ctx.fill()
    # eave + snow + lights
    ctx.rectangle(x0 - 60, 200, 3100, 46); lin(ctx, 0, 200, 0, 246, [(0, hx('ffffff')), (1, hx('d0c8e0'))]); ctx.fill()
    ctx.new_path(); ctx.move_to(x0 - 70, 205)
    for k in range(12):
        ctx.curve_to(x0 - 70 + k * 90 + 30, 160, x0 - 70 + k * 90 + 60, 165, x0 - 70 + (k + 1) * 90, 200)
    ctx.line_to(x0 + 1100, 215); ctx.line_to(x0 - 70, 215); ctx.close_path()
    lin(ctx, 0, 160, 0, 215, [(0, hx('ffffff')), (1, hx('d6ecff'))]); ctx.fill()
    rnd = random.Random(21)
    for k in range(14):   # icicles
        ix = x0 - 40 + k * 70 + rnd.uniform(-10, 10); ln = rnd.uniform(30, 90)
        poly(ctx, [(ix - 9, 246), (ix + 9, 246), (ix, 246 + ln)]); lin(ctx, ix - 9, 0, ix + 9, 0, [(0, hx('ffffff')), (1, hx('9fd8ff'))]); ctx.fill()
    ctx.move_to(x0 - 50, 256)
    for k in range(10):
        ctx.curve_to(x0 - 50 + k * 110 + 35, 300, x0 - 50 + k * 110 + 75, 300, x0 - 50 + (k + 1) * 110, 256)
    ctx.set_source_rgba(0.1, 0.25, 0.15, 0.8); ctx.set_line_width(3); ctx.stroke()
    cols = (hx('ff2d55'), hx('ffc93c'), hx('2fbf6f'), hx('2f8bff'), hx('ff5fa8'))
    for k in range(20):
        u = (k % 2) * 0.5 + 0.25
        bx = x0 - 50 + (k // 2) * 110 + 110 * u; by = 256 + 34 * math.sin(math.pi * u)
        on = 0.6 + 0.4 * math.sin(lf * 0.2 + k * 1.7)
        g = cairo.RadialGradient(bx, by + 10, 2, bx, by + 10, 34)
        c = cols[k % 5]; g.add_color_stop_rgba(0, *c, 0.5 * on); g.add_color_stop_rgba(1, *c, 0)
        ctx.set_source(g); ctx.arc(bx, by + 10, 34, 0, 2 * math.pi); ctx.fill()
        ctx.save(); ctx.translate(bx, by + 10); ctx.scale(0.7, 1); sphere(ctx, 0, 0, 12, mix(c, (1, 1, 1), 0.3 * on)); ctx.restore()
    # door frame + warm hallway inside
    soft_shadow(ctx, lambda c, s: rrect(c, dx0 - 34 - s / 2, top - 40 - s / 2, dw + 68 + s, FLOOR - top + 40 + s, 10), 14, 0, 0.3)
    rrect(ctx, dx0 - 34, top - 40, dw + 68, FLOOR - top + 40, 10)
    lin(ctx, 0, top, 0, FLOOR, [(0, hx('ffffff')), (1, hx('e6dcef'))]); ctx.fill()
    ctx.save(); ctx.rectangle(dx0, top, dw, FLOOR - top); ctx.clip()
    g = cairo.RadialGradient(dx0 + dw * 0.5, top + 250, 20, dx0 + dw * 0.5, top + 300, 520)
    g.add_color_stop_rgb(0, *hx('fff0c8')); g.add_color_stop_rgb(0.5, *hx('ffc08a')); g.add_color_stop_rgb(1, *hx('e88a5a'))
    ctx.set_source(g); ctx.paint()
    ctx.rectangle(dx0, top + 500, dw, FLOOR - top - 500); lin(ctx, 0, top + 500, 0, FLOOR, [(0, hx('fff1d6')), (1, hx('e8cdb8'))]); ctx.fill()
    poly(ctx, [(dx0, FLOOR - 110), (dx0 + dw, FLOOR - 110), (dx0 + dw + 120, FLOOR), (dx0 - 120, FLOOR)])
    lin(ctx, 0, FLOOR - 110, 0, FLOOR, [(0, hx('c4763e')), (1, hx('e0985a'))]); ctx.fill()
    frame_pic(ctx, dx0 + 70, top + 120, 120, 150, hx('9a5cff'), lambda c, x, y: heart(c, x, y, 0.7))
    rrect(ctx, dx0 + 150, top + 380, 200, 26, 8); lin(ctx, 0, top + 380, 0, top + 406, [(0, hx('e9a66a')), (1, hx('8a4f28'))]); ctx.fill()
    sphere(ctx, dx0 + 230, top + 460, 40, hx('ff2d55'))
    ctx.restore()
    # door leaf: closed = full teal door with wreath; open = swung inward, a narrow sliver on the left
    if door_open < 1:
        lw_ = dw * (1 - 0.85 * door_open)
        poly(ctx, [(dx0, top), (dx0 + lw_, top + 10 * door_open), (dx0 + lw_, FLOOR - 10 * door_open), (dx0, FLOOR)])
        lin(ctx, dx0, 0, dx0 + lw_, 0, [(0, hx('0b7a64')), (0.5, hx('1fb592')), (1, hx('3fd6b0'))]); ctx.fill()
        if door_open < 0.4:
            ctx.save(); ctx.translate(dx0, 0); ctx.scale(lw_ / dw, 1); ctx.translate(-dx0, 0)
            for (py, ph) in ((top + 50, 260), (top + 360, 290)):
                rrect(ctx, dx0 + 40, py, dw - 80, ph, 12)
                lin(ctx, dx0 + 40, py, dx0 + dw - 40, py + ph, [(0, (1, 1, 1, 0.3)), (0.5, (1, 1, 1, 0)), (1, (0, 0.2, 0.2, 0.3))]); ctx.fill()
            for k in range(18):
                a = k / 18 * 2 * math.pi
                sphere(ctx, dx0 + dw / 2 + 70 * math.cos(a), top + 150 + 70 * math.sin(a), 24, hx('1fa35a') if k % 3 else hx('2fcc6e'))
            for k in range(5):
                a = k / 5 * 2 * math.pi + 0.3
                sphere(ctx, dx0 + dw / 2 + 72 * math.cos(a), top + 150 + 72 * math.sin(a), 10, hx('ff2d55'))
            sphere(ctx, dx0 + dw - 40, top + 390, 18, hx('ffd23f'))
            ctx.restore()
    else:
        poly(ctx, [(dx0, top), (dx0 + 46, top + 14), (dx0 + 46, FLOOR - 14), (dx0, FLOOR)])
        lin(ctx, dx0, 0, dx0 + 46, 0, [(0, hx('0b7a64')), (1, hx('3fd6b0'))]); ctx.fill()
    # wall lamp left of the door, glowing
    lx, ly = dx0 - 90, 900
    rrect(ctx, lx - 26, ly - 50, 52, 90, 12); lin(ctx, lx - 26, 0, lx + 26, 0, [(0, hx('fff6c8')), (1, hx('ffc85a'))]); ctx.fill()
    ctx.rectangle(lx - 30, ly - 62, 60, 14); ctx.set_source_rgba(*hx('3a3a4a'), 1); ctx.fill()
    g = cairo.RadialGradient(lx, ly, 10, lx, ly, 260)
    g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.45 * glow); g.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
    ctx.set_source(g); ctx.arc(lx, ly, 260, 0, 2 * math.pi); ctx.fill()
    # doormat + warm light spilling out of the open door onto the snow
    poly(ctx, [(dx0 + 10, FLOOR + 6), (dx0 + dw - 10, FLOOR + 6), (dx0 + dw + 30, FLOOR + 46), (dx0 - 30, FLOOR + 46)])
    lin(ctx, 0, FLOOR, 0, FLOOR + 46, [(0, hx('c46a3a')), (1, hx('8a3a1c'))]); ctx.fill()
    if door_open > 0:
        g = cairo.LinearGradient(0, FLOOR, 0, FLOOR + 420)
        g.add_color_stop_rgba(0, 1, 0.82, 0.45, 0.42 * door_open); g.add_color_stop_rgba(1, 1, 0.82, 0.45, 0)
        poly(ctx, [(dx0, FLOOR + 40), (dx0 + dw, FLOOR + 40), (dx0 + dw + 260, FLOOR + 420), (dx0 - 340, FLOOR + 420)]); ctx.set_source(g); ctx.fill()


def yard(ctx, lf, door_open=1.0, glow=1.0):
    """snowy front yard on a bright winter afternoon: sky, far hills + pines, neighbor's house, picket fence,
    snowman, mailbox, the house front with an opening door on the right, falling snow"""
    # sky
    lin(ctx, 0, -900, 0, HORIZ, [(0, hx('1f7fff')), (0.55, hx('5cb8ff')), (1, hx('c8ecff'))])
    ctx.rectangle(-1500, -900, 5200, HORIZ + 900 + 10); ctx.fill()
    g = cairo.RadialGradient(260, 360, 20, 260, 360, 700)
    g.add_color_stop_rgba(0, 1, 0.98, 0.85, 0.9); g.add_color_stop_rgba(0.15, 1, 0.97, 0.8, 0.5); g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0)
    ctx.set_source(g); ctx.rectangle(-1500, -900, 5200, HORIZ + 900); ctx.fill()
    for (cx, cy, s) in ((600, 420, 1.0), (1150, 260, 0.8), (-150, 230, 0.9)):   # soft clouds drifting
        cx += (lf * 0.4) % 200
        for dx, dy, r in ((-90, 10, 70), (0, -20, 95), (95, 5, 75), (40, 30, 70), (-40, 30, 65)):
            ctx.arc(cx + dx * s, cy + dy * s, r * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    # far hills
    for (hx_, hy_, rx, col) in ((-200, HORIZ + 40, 900, hx('dcefff')), (900, HORIZ + 60, 1000, hx('cfe8ff')), (2000, HORIZ + 40, 900, hx('dcefff'))):
        ctx.save(); ctx.translate(hx_, hy_); ctx.scale(1, 0.22); ctx.arc(0, 0, rx, 0, 2 * math.pi); ctx.restore()
        lin(ctx, 0, HORIZ - 200, 0, HORIZ + 40, [(0, hx('ffffff')), (1, col)]); ctx.fill()
    for k, px in enumerate(range(-500, 1500, 130)):   # distant pine row
        pine(ctx, px + 40 * math.sin(k * 1.7), HORIZ + 10, 170 + 40 * ((k * 7) % 3), 110, mix(hx('1f9e5a'), hx('9fd0e8'), 0.45), True)
    # neighbor's house far left
    hxx, hb = -120, HORIZ + 20
    ctx.rectangle(hxx, hb - 230, 360, 230); lin(ctx, hxx, 0, hxx + 360, 0, [(0, hx('c9a6ff')), (1, hx('9a72e0'))]); ctx.fill()
    poly(ctx, [(hxx - 30, hb - 225), (hxx + 180, hb - 360), (hxx + 390, hb - 225)]); lin(ctx, 0, hb - 360, 0, hb - 225, [(0, hx('ffffff')), (1, hx('d6ecff'))]); ctx.fill()
    for wx in (hxx + 50, hxx + 230):
        rrect(ctx, wx, hb - 170, 80, 80, 6); lin(ctx, 0, hb - 170, 0, hb - 90, [(0, hx('fff3b0')), (1, hx('ffc85a'))]); ctx.fill()
    # snowy ground plane
    lin(ctx, 0, HORIZ, 0, HORIZ + 1300, [(0, hx('a9d2ff')), (0.3, hx('d9ecff')), (1, hx('f6fbff'))])
    ctx.rectangle(-1500, HORIZ, 5200, 2000); ctx.fill()
    rnd = random.Random(31)
    for k in range(16):    # soft drifts / bumps with blue shadow side
        x = rnd.uniform(-600, 2600); y = rnd.uniform(HORIZ + 60, FLOOR + 500); r = rnd.uniform(90, 260) * (0.5 + (y - HORIZ) / 700)
        ctx.save(); ctx.translate(x + r * 0.15, y + r * 0.06); ctx.scale(1, 0.18); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.55, 0.72, 0.95, 0.22); ctx.fill()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.16); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    for k in range(9):     # sparkles on the snow
        x = rnd.uniform(-200, 2200); y = rnd.uniform(HORIZ + 80, FLOOR + 400)
        a = 0.5 + 0.5 * math.sin(lf * 0.3 + k * 2.1)
        ctx.arc(x, y, 4 + 3 * a, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9 * a); ctx.fill()
    picket_fence(ctx)
    pine(ctx, -120, FLOOR + 40, 820, 520)
    pine(ctx, 560, 1470, 640, 400, hx('1a9a58'))
    snowman(ctx, lf, 1265, 1420, 0.6)
    mailbox(ctx, 790, 1380)
    house_front(ctx, lf, door_open, glow=glow)
    # shovelled path from the door: pale stones
    for k in range(6):
        u = k / 5
        px = 1710 - 520 * u; py = FLOOR + 90 + 220 * u
        ctx.save(); ctx.translate(px, py); ctx.scale(1, 0.32); sphere(ctx, 0, 0, 70 + 40 * u, hx('c8c0d8'), 0.9); ctx.restore()
    # falling snow (far layer)
    for k in range(70):
        r = rnd.uniform(3, 7)
        sx = (rnd.uniform(-600, 2600) + 30 * math.sin(lf * 0.05 + k)) % 3200 - 600
        sy = (rnd.uniform(-600, 2200) + lf * 2.6 * rnd.uniform(0.6, 1.2)) % 2800 - 600
        ctx.arc(sx, sy, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()


# ------------------------------------------------------------------ kitchen (Dec 2026, gift_secret)
FRIDGE = (1430, 300, 1050)     # x, width, top of the fridge (things can be hidden up there)


def fridge(ctx, lf):
    x, w, top = FRIDGE
    bot = FLOOR + 14; d = 46; col = hx('ff4a5e')
    soft_shadow(ctx, lambda c, s: rrect(c, x - s, top - s, w + 2 * s, bot - top + s, 30), -18, 12, 0.35, spread=16)
    poly(ctx, [(x + 14, top), (x + w - 14, top), (x + w - 34, top - d), (x + 34, top - d)])      # top face
    lin(ctx, 0, top - d, 0, top, [(0, mix(col, (0.2, 0, 0.2), 0.15)), (1, mix(col, (1, 1, 1), 0.35))]); ctx.fill()
    rrect(ctx, x, top - 4, w, bot - top, 34)
    lin(ctx, x, 0, x + w, 0, [(0, mix(col, (1, 1, 1), 0.35)), (0.25, mix(col, (1, 1, 1), 0.12)), (0.7, col), (1, mix(col, (0.2, 0, 0.2), 0.35))]); ctx.fill()
    for yy in (top + 150,):                # freezer split
        ctx.rectangle(x + 6, yy, w - 12, 8); ctx.set_source_rgba(0.3, 0, 0.1, 0.45); ctx.fill()
        ctx.rectangle(x + 6, yy + 8, w - 12, 4); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    for yy, h in ((top + 50, 70), (top + 190, 130)):     # chrome handles
        soft_shadow(ctx, lambda c, s: rrect(c, x + 22 - s / 2, yy, 20 + s, h, 10), 6, 6, 0.3)
        rrect(ctx, x + 22, yy, 18, h, 9); lin(ctx, x + 22, 0, x + 40, 0, [(0, hx('ffffff')), (0.5, hx('d8dcea')), (1, hx('8a8fa8'))]); ctx.fill()
    rrect(ctx, x + 60, top + 14, w - 90, 12, 6); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    # a kid's drawing (sun + hill) and magnets
    ctx.save(); ctx.translate(x + 185, top + 280); ctx.rotate(0.05)
    soft_shadow(ctx, lambda c, s: c.rectangle(-74 - s / 2, -62 - s / 2, 148 + s, 124 + s), 6, 8, 0.3)
    ctx.rectangle(-74, -62, 148, 124); ctx.set_source_rgba(*hx('fffdf2'), 1); ctx.fill()
    sphere(ctx, 34, -22, 20, hx('ffc93c'))
    ctx.new_path(); ctx.move_to(-66, 54); ctx.curve_to(-30, -6, 10, 14, 66, 54); ctx.close_path(); ctx.set_source_rgba(*hx('2fbf6f'), 1); ctx.fill()
    ctx.restore()
    for mx, my, c in ((x + 185, top + 216, hx('2f8bff')), (x + 110, top + 80, hx('ffc93c')), (x + 235, top + 96, hx('22b45a')), (x + 170, top + 70, hx('ffffff'))):
        sphere(ctx, mx, my, 13, c)


def counter(ctx, lf, x0=120, x1=1390, top=1270):
    """white cabinets with sunny doors, thick wooden worktop, kettle, cookie jar, fruit bowl"""
    bot = FLOOR - 4; d = 60
    ctx.rectangle(x0, top + 30, x1 - x0, bot - top - 30)
    lin(ctx, 0, top, 0, bot, [(0, hx('fff6e6')), (1, hx('e6cfc4'))]); ctx.fill()
    ctx.rectangle(x0, bot - 34, x1 - x0, 34); ctx.set_source_rgba(*hx('6a4a5a'), 1); ctx.fill()
    n = 6; wd = (x1 - x0) / n
    for k in range(n):
        xx = x0 + k * wd + 10
        rrect(ctx, xx, top + 46, wd - 20, bot - top - 96, 12)
        lin(ctx, xx, top, xx + wd, bot, [(0, hx('ffe38a')), (0.5, hx('ffc93c')), (1, hx('e89a20'))]); ctx.fill_preserve(); outline(ctx, 2.5)
        rrect(ctx, xx + 22, top + 68, wd - 64, bot - top - 140, 8)
        lin(ctx, xx, top, xx + wd, bot, [(0, (1, 1, 1, 0.45)), (0.6, (1, 1, 1, 0)), (1, (0.5, 0.2, 0, 0.3))]); ctx.fill()
        sphere(ctx, xx + (wd - 44 if k % 2 == 0 else 22), top + 130, 10, hx('ffffff'))
    poly(ctx, [(x0, top + 4), (x1 + 14, top + 4), (x1 - 12, top - d), (x0, top - d)])
    lin(ctx, 0, top - d, 0, top, [(0, hx('c98a52')), (1, hx('e8b27a'))]); ctx.fill()
    ctx.rectangle(x0, top, x1 + 14 - x0, 34); lin(ctx, 0, top, 0, top + 34, [(0, hx('d89a5a')), (1, hx('9a5f30'))]); ctx.fill()
    # kettle with steam
    kx, ky = 1275, top - 26
    ctx.save(); ctx.translate(kx, ky); ctx.scale(1, 0.25); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.3, 0.1, 0.1, 0.35); ctx.fill()
    ctx.new_path(); ctx.arc(kx, ky - 74, 46, math.pi, 2 * math.pi); ctx.set_source_rgba(*hx('3a3a4a'), 1); ctx.set_line_width(11); ctx.stroke()
    poly(ctx, [(kx - 40, ky - 40), (kx - 92, ky - 84), (kx - 78, ky - 92), (kx - 30, ky - 64)]); ctx.set_source_rgba(*hx('1f8fb0'), 1); ctx.fill()
    ctx.save(); ctx.translate(kx, ky - 44); ctx.scale(1, 0.85); sphere(ctx, 0, 0, 56, hx('2fb5d8')); ctx.restore()
    sphere(ctx, kx, ky - 96, 10, hx('ffc93c'))
    for k in range(5):
        u = ((lf * 0.012 + k / 5) % 1)
        ctx.arc(kx - 92 + 14 * math.sin(lf * 0.06 + k * 2), ky - 100 - 170 * u, 10 + 20 * u, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - u)); ctx.fill()
    # fruit bowl
    bx, by = 760, top - 28
    for dx, dy, c in ((-34, -44, hx('ff8a1f')), (32, -46, hx('ff3b5c')), (0, -62, hx('7fd13b'))):
        sphere(ctx, bx + dx, by + dy, 30, c)
    ctx.new_path(); ctx.arc(bx, by - 40, 74, 0, math.pi); ctx.close_path()
    lin(ctx, bx - 74, 0, bx + 74, 0, [(0, hx('ffffff')), (1, hx('b8c0e0'))]); ctx.fill()


def kitchen(ctx, lf, cat=True):
    """bright winter kitchen: sky-blue walls, snowy window over a sunny counter, jar shelf, pendant lamps,
    cherry-red fridge on the right (hiding place on top), checked rug"""
    shell(ctx, lf, wall=hx('7cc8ff'), wall_hi=hx('d4f0ff'), side=hx('4aa4e8'))
    window(ctx, lf, x=200, y=640, w=400, h=440)
    # jar shelf
    sx, sy, sw = 800, 1000, 560
    soft_shadow(ctx, lambda c, s: rrect(c, sx - s / 2, sy, sw + s, 24 + s, 8), 8, 18, 0.35)
    for k, c in enumerate((hx('ff5fa8'), hx('ffc93c'), hx('2fbf6f'), hx('8a3cff'), hx('ff8a1f'))):
        jx = sx + 30 + k * 104; jh = 92 + 22 * (k % 2)
        rrect(ctx, jx, sy - jh, 76, jh, 14); lin(ctx, jx, 0, jx + 76, 0, [(0, hx('ffffff')), (1, hx('c8dcf0'))]); ctx.fill()
        rrect(ctx, jx + 6, sy - jh * 0.66, 64, jh * 0.6, 10); lin(ctx, jx, 0, jx + 76, 0, [(0, mix(c, (1, 1, 1), 0.35)), (1, mix(c, (0.2, 0, 0.2), 0.2))]); ctx.fill()
        rrect(ctx, jx + 4, sy - jh - 16, 68, 20, 6); lin(ctx, jx, 0, jx + 76, 0, [(0, hx('e8b27a')), (1, hx('9a5f30'))]); ctx.fill()
    ctx.rectangle(sx, sy, sw, 24); lin(ctx, 0, sy, 0, sy + 24, [(0, hx('f0c48a')), (1, hx('a8683a'))]); ctx.fill()
    # fairy lights across the wall
    ctx.move_to(120, 470); ctx.curve_to(600, 620, 1300, 620, 1880, 470); ctx.set_source_rgba(0.1, 0.35, 0.2, 0.8); ctx.set_line_width(5); ctx.stroke()
    cols = (hx('ff2d55'), hx('ffc93c'), hx('2fbf6f'), hx('ff5fa8'))
    for k in range(15):
        u = (k + 0.5) / 15
        bx = 120 * (1 - u) ** 3 + 1800 * u * (1 - u) ** 2 + 3900 * u * u * (1 - u) + 1880 * u ** 3
        by = 470 + 450 * u * (1 - u)
        on = 0.6 + 0.4 * math.sin(lf * 0.15 + k * 1.9); c = cols[k % 4]
        g = cairo.RadialGradient(bx, by + 14, 2, bx, by + 14, 46); g.add_color_stop_rgba(0, *c, 0.55 * on); g.add_color_stop_rgba(1, *c, 0)
        ctx.set_source(g); ctx.arc(bx, by + 14, 46, 0, 2 * math.pi); ctx.fill()
        sphere(ctx, bx, by + 14, 13, mix(c, (1, 1, 1), 0.3 * on))
    counter(ctx, lf)
    fridge(ctx, lf)
    light_patch(ctx, lf)
    god_rays(ctx, lf)
    rug(ctx, cx=1080, cy=FLOOR + 150, rx=600, ry=120, col=hx('ff9ac0'))
    cat_bed(ctx, lf, cx=420, cy=FLOOR + 90, cat=cat)


# ------------------------------------------------------------------ kid's bedroom (Dec 2026, one_spoon)
BED = (870, 1600, 1400)        # foot x, headboard x, mattress top y


def star(ctx, x, y, r, col, a=1.0):
    poly(ctx, [(x + r * (1 if i % 2 == 0 else 0.45) * math.cos(math.radians(-90 + 36 * i)), y + r * (1 if i % 2 == 0 else 0.45) * math.sin(math.radians(-90 + 36 * i))) for i in range(10)])
    lin(ctx, x - r, y - r, x + r, y + r, [(0, mix(col, (1, 1, 1), 0.5) + (a,)), (1, col + (a,))]); ctx.fill()


def bed_back(ctx, lf):
    """side-on wooden kid's bed: headboard (right), low footboard (left), mattress + big pillow"""
    x0, x1, top = BED
    soft_shadow(ctx, lambda c, s: poly(c, [(x0 - 20 - s, FLOOR + 24), (x1 + 40 + s, FLOOR + 24), (x1 + 70 + s, FLOOR + 62 + s), (x0 - 50 - s, FLOOR + 62 + s)]), 0, 0, 0.5)
    wood = [(0, hx('ffd08a')), (0.5, hx('e8a055')), (1, hx('a8642e'))]
    rrect(ctx, x1 - 14, top - 330, 60, FLOOR - top + 370, 26); lin(ctx, x1 - 14, 0, x1 + 46, 0, wood); ctx.fill()
    sphere(ctx, x1 + 16, top - 340, 34, hx('ff5f8f'))
    rrect(ctx, x0 - 36, top - 70, 50, FLOOR - top + 110, 22); lin(ctx, x0 - 36, 0, x0 + 14, 0, wood); ctx.fill()
    sphere(ctx, x0 - 11, top - 78, 28, hx('ff5f8f'))
    rrect(ctx, x0, top - 14, x1 - x0, 92, 24); lin(ctx, 0, top - 14, 0, top + 78, [(0, hx('ffffff')), (1, hx('cfdcf4'))]); ctx.fill()
    for k, c in enumerate((hx('fff3c0'), hx('ffffff'))):                 # two stacked pillows leaning on the headboard
        ctx.save(); ctx.translate(x1 - 70 - 26 * k, top - 130 + 50 * k); ctx.rotate(-0.2 + 0.08 * k)
        rrect(ctx, -56, -100, 112, 200, 46); lin(ctx, -56, -90, 60, 100, [(0, c), (1, mix(c, (0.5, 0.55, 0.9), 0.35))]); ctx.fill_preserve(); outline(ctx, 2.0, (0.4, 0.4, 0.7, 0.3))
        ctx.restore()


def bed_front(ctx, lf, lump=0.0, pulled=0.0, lumpx=1250):
    """star blanket (covers the legs of whoever sits in the bed) + wooden side rail.
    lump 0..1 = somebody curled up underneath; pulled 0..1 = blanket yanked toward the foot end"""
    x0, x1, top = BED
    for lx in (x0 - 30, x1 - 6):                                           # front legs
        rrect(ctx, lx, top + 60, 46, FLOOR + 56 - top - 60, 14); lin(ctx, lx, 0, lx + 46, 0, [(0, hx('ffc47a')), (1, hx('a8642e'))]); ctx.fill()
    ctx.rectangle(x0, top + 120, x1 - x0, 74); lin(ctx, 0, top + 120, 0, top + 194, [(0, hx('f4b46a')), (0.2, hx('e8a055')), (1, hx('a8642e'))]); ctx.fill()
    xr = (x1 - 130) * (1 - pulled) + (x0 + 210) * pulled                   # right edge of the blanket
    if pulled > 0.3:
        rrect(ctx, x0, top - 14, x1 - x0, 140, 24); lin(ctx, 0, top - 14, 0, top + 126, [(0, hx('ffffff')), (1, hx('cfdcf4'))]); ctx.fill()
    col = hx('2f7bff')
    w = 3 * math.sin(lf * 0.09)

    def path(c):
        c.new_path(); c.move_to(x0 + 4, top + 6)
        if lump > 0 and pulled < 0.3:
            h = 215 * lump
            c.curve_to(x0 + 60, top - 50, lumpx - 260, top - 40, lumpx - 190, top - 60)
            c.curve_to(lumpx - 150, top - h * 0.9, lumpx - 90, top - h - 10 + w, lumpx, top - h + w)
            c.curve_to(lumpx + 110, top - h + w, lumpx + 150, top - h * 0.5, xr, top - 8)
        else:
            m = (x0 + xr) / 2
            c.curve_to(x0 + 50, top - 60 - 60 * pulled, m - 90, top - 78 - 90 * pulled + w, m, top - 62 - 70 * pulled + w)
            c.curve_to(m + 90, top - 50, xr - 70, top - 34, xr, top - 26)
        c.line_to(xr + 12, top + 130)
        n = 7
        for k in range(n):
            a = xr + 12 + (x0 - 14 - xr - 12) * k / n; b = xr + 12 + (x0 - 14 - xr - 12) * (k + 1) / n
            c.curve_to(a + (b - a) * 0.3, top + 168, a + (b - a) * 0.7, top + 168, b, top + 138)
        c.close_path()
    soft_shadow(ctx, lambda c, s: path(c), 0, 16, 0.3)
    path(ctx); lin(ctx, 0, top - 180, 0, top + 160, [(0, mix(col, (1, 1, 1), 0.45)), (0.45, col), (1, mix(col, (0.1, 0, 0.35), 0.4))]); ctx.fill()
    ctx.save(); path(ctx); ctx.clip()
    rnd = random.Random(4)
    for j in range(4):
        for k in range(9):
            star(ctx, x0 + 30 + k * 84 + 42 * (j % 2), top - 120 + j * 76, 17, hx('ffd84a') if (j + k) % 3 else hx('ffffff'))
    for k in range(5):                                                     # soft folds
        xx = x0 + 60 + k * 130
        ctx.move_to(xx, top + 30); ctx.curve_to(xx - 14, top + 70, xx + 10, top + 110, xx - 6, top + 160)
        ctx.set_source_rgba(0.05, 0.05, 0.4, 0.22); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    if pulled < 0.3:                                                       # folded white cuff at the edge
        ctx.move_to(xr - 4, top - 24 if not lump else top - 6); ctx.curve_to(xr + 12, top + 30, xr + 2, top + 90, xr + 10, top + 134)
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def syrup_bottle(ctx, x, yb, s=1.0, a=0.0, level=0.75):
    """green cough-syrup bottle, bottom-centre at (x, yb)"""
    ctx.save(); ctx.translate(x, yb); ctx.rotate(a); ctx.scale(s, s)
    rrect(ctx, -18, -176, 36, 44, 8); lin(ctx, -18, 0, 18, 0, [(0, hx('ffffff')), (1, hx('b8c0e0'))]); ctx.fill()
    ctx.new_path(); ctx.move_to(-16, -136); ctx.line_to(16, -136); ctx.curve_to(18, -116, 46, -116, 46, -92); ctx.line_to(46, -10)
    ctx.curve_to(46, 0, 40, 0, 34, 0); ctx.line_to(-34, 0); ctx.curve_to(-40, 0, -46, 0, -46, -10); ctx.line_to(-46, -92); ctx.curve_to(-46, -116, -18, -116, -16, -136); ctx.close_path()
    lin(ctx, -46, 0, 46, 0, [(0, hx('d8ff7a')), (0.3, hx('8fe022')), (1, hx('3f8a10'))]); ctx.fill()
    rrect(ctx, -46, -84, 92, 54, 4); lin(ctx, -46, 0, 46, 0, [(0, hx('ffffff')), (1, hx('dfe6ee'))]); ctx.fill()
    ctx.select_font_face("Lilita One"); ctx.set_font_size(26); e = ctx.text_extents("COUGH"); ctx.move_to(-e.x_advance / 2, -48); ctx.set_source_rgba(*hx('e0264a'), 1); ctx.show_text("COUGH")
    ctx.rectangle(-32, -110, 8, 100); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.restore()


def tissue(ctx, x, y, r):
    for dx, dy, q in ((-0.4, 0.1, 0.6), (0.4, 0.05, 0.6), (0, -0.3, 0.7), (0.05, 0.2, 0.6)):
        sphere(ctx, x + dx * r, y + dy * r, r * q, hx('f6f8ff'))


def bedroom(ctx, lf, cat=True, bottle=True):
    """kid's sick-day bedroom: raspberry-pink wall with stars, snowy window, toy shelf, rocket picture, moon lamp,
    wooden bed with a star blanket (draw bed_front() over the characters in bed), nightstand + cough syrup, tissues"""
    shell(ctx, lf, wall=hx('ff9dbb'), wall_hi=hx('ffdbe4'), side=hx('ee7a9e'))
    rnd = random.Random(12)
    for k in range(17):
        star(ctx, 620 + (k % 6) * 215 + 60 * ((k // 6) % 2) + rnd.uniform(-20, 20), 340 + (k // 6) * 250 + rnd.uniform(-30, 30), 20 + 6 * (k % 3), hx('ffe27a') if k % 2 else hx('ffffff'), 0.75)
    window(ctx, lf, x=170, y=560, w=360, h=470)
    # toy shelf
    sx, sy, sw = 690, 960, 440
    soft_shadow(ctx, lambda c, s: rrect(c, sx - s / 2, sy, sw + s, 26 + s, 8), 8, 18, 0.35)
    for k, c in enumerate((hx('2f8bff'), hx('ffc93c'), hx('2fbf6f'))):     # books
        ctx.rectangle(sx + 24 + 36 * k, sy - 112 + 12 * (k % 2), 32, 112 - 12 * (k % 2)); lin(ctx, sx + 24 + 36 * k, 0, sx + 56 + 36 * k, 0, [(0, mix(c, (1, 1, 1), 0.35)), (1, mix(c, (0.2, 0, 0.2), 0.25))]); ctx.fill()
    bx = sx + 220                                                          # teddy bear
    for dx, dy, r in ((-28, -116, 15), (28, -116, 15), (0, -34, 42), (0, -86, 36), (-38, -44, 15), (38, -44, 15), (-22, -8, 16), (22, -8, 16)):
        sphere(ctx, bx + dx, sy + dy, r, hx('c98a4a'))
    sphere(ctx, bx, sy - 78, 13, hx('ffe2b8'))
    for dx in (-12, 12):
        ctx.arc(bx + dx, sy - 94, 4.5, 0, 2 * math.pi); ctx.set_source_rgba(0.15, 0.08, 0.1, 1); ctx.fill()
    ctx.arc(bx, sy - 82, 5, 0, 2 * math.pi); ctx.fill()
    sphere(ctx, sx + 340, sy - 46, 46, hx('ff8a1f'))                       # striped ball
    ctx.save(); ctx.arc(sx + 340, sy - 46, 46, 0, 2 * math.pi); ctx.clip(); ctx.rectangle(sx + 280, sy - 58, 120, 24); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill(); ctx.restore()
    rrect(ctx, sx, sy, sw, 26, 8); lin(ctx, 0, sy, 0, sy + 26, [(0, hx('ffd69a')), (1, hx('b8743a'))]); ctx.fill()

    def rocket(c, x, y):
        c.new_path(); c.move_to(x, y - 74); c.curve_to(x + 44, y - 30, x + 34, y + 20, x + 26, y + 40); c.line_to(x - 26, y + 40); c.curve_to(x - 34, y + 20, x - 44, y - 30, x, y - 74)
        lin(c, x - 40, 0, x + 40, 0, [(0, hx('ffffff')), (1, hx('c4d0ee'))]); c.fill()
        sphere(c, x, y - 16, 14, hx('2f8bff'))
        for e in (-1, 1):
            poly(c, [(x + e * 26, y + 10), (x + e * 54, y + 50), (x + e * 24, y + 40)]); c.set_source_rgba(*hx('ff3b5c'), 1); c.fill()
        poly(c, [(x - 16, y + 42), (x, y + 78 + 6 * math.sin(lf * 0.4)), (x + 16, y + 42)]); c.set_source_rgba(*hx('ffb02e'), 1); c.fill()
    frame_pic(ctx, 1240, 720, 200, 250, hx('2f8bff'), rocket)
    # moon lamp glowing on the wall above the bed
    mx, my = 1640, 820
    g = cairo.RadialGradient(mx, my, 20, mx, my, 300); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.6); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
    ctx.set_source(g); ctx.arc(mx, my, 300, 0, 2 * math.pi); ctx.fill()
    ctx.new_path(); ctx.arc(mx, my, 70, 0.6, 2 * math.pi - 0.9); ctx.arc_negative(mx + 34, my - 8, 52, 2 * math.pi - 1.25, 0.95); ctx.close_path()
    lin(ctx, mx - 70, my - 70, mx + 40, my + 70, [(0, hx('fffbe0')), (1, hx('ffd04a'))]); ctx.fill()
    light_patch(ctx, lf); god_rays(ctx, lf)
    rug(ctx, cx=960, cy=FLOOR + 170, rx=600, ry=115, col=hx('5fd0e8'))
    # nightstand at the foot end: cough syrup + tissue box
    box3(ctx, 600, 1330, 190, 230, 50, hx('38c6b0'))
    for yy in (1356, 1456):
        rrect(ctx, 616, yy, 158, 82, 10); ctx.set_source_rgba(1, 1, 1, 0.28); ctx.fill(); sphere(ctx, 695, yy + 41, 10, hx('ffd23f'))
    rrect(ctx, 625, 1262, 82, 60, 8); lin(ctx, 625, 0, 707, 0, [(0, hx('ffb0dc')), (1, hx('d84a9a'))]); ctx.fill()
    tissue(ctx, 666, 1250, 22)
    if bottle:
        syrup_bottle(ctx, 755, 1322, 0.85)
    bed_back(ctx, lf)
    for k, (x, y) in enumerate(((820, 1650), (1160, 1690), (1270, 1668), (560, 1640), (1420, 1700))):
        tissue(ctx, x, y, 24 + 4 * (k % 2))
    cat_bed(ctx, lf, cx=330, cy=FLOOR + 90, cat=cat)


# ------------------------------------------------------------------ doll-house cutaway: bathroom | wall + door | hallway (Dec 2026, bath_five)
CUTX = 1150                   # back-wall x of the dividing wall; its front edge is the strip DOORX0..DOORX1
DOORX0, DOORX1, DOORB = 1187, 1229, 1687
TUB = (640, 1110, 1290)       # left, right, rim y


def bath_tiles(ctx, x0, x1, y0, y1, q=74):
    lin(ctx, 0, y0, 0, y1, [(0, hx('62c6cc')), (1, hx('3aa6b2'))]); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.fill()
    j = 0; y = y0
    while y < y1:
        x = x0 - (q / 2 if j % 2 else 0)
        while x < x1:
            rrect(ctx, x + 3, y + 3, q * 1.0 - 6, q * 0.62 - 6, 6)
            lin(ctx, x, y, x + q, y + q * 0.6, [(0, hx('d9fbf8')), (0.5, hx('a9ebea')), (1, hx('7ad6d9'))]); ctx.fill()
            x += q
        y += q * 0.62; j += 1


def tub_back(ctx):
    x0, x1, y = TUB; cx = (x0 + x1) / 2
    soft_shadow(ctx, lambda c, s: poly(c, [(x0 + 20 - s, FLOOR + 40), (x1 - 20 + s, FLOOR + 40), (x1 + 20 + s, FLOOR + 76 + s), (x0 - 20 - s, FLOOR + 76 + s)]), 0, 0, 0.5)
    ctx.save(); ctx.translate(cx, y); ctx.scale(1, 0.19); ctx.arc(0, 0, (x1 - x0) / 2 + 14, 0, 2 * math.pi); ctx.restore()
    lin(ctx, 0, y - 50, 0, y + 50, [(0, hx('ffffff')), (1, hx('e6b8d4'))]); ctx.fill()


def foam(ctx, lf, x0, x1, y, amp=1.0, seed=2, r0=34, r1=62):
    rnd = random.Random(seed); n = int((x1 - x0) / 34)
    for row in range(2):
        for k in range(n + 1):
            r = rnd.uniform(r0, r1) * amp; x = x0 + (x1 - x0) * k / n
            sphere(ctx, x, y + 26 * row + rnd.uniform(-14, 10) + 4 * math.sin(lf * 0.1 + k * 1.3 + row), r, hx('f2fbff') if (k + row) % 4 else hx('ffe3f4'))


def duck(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.72); sphere(ctx, 0, -30, 46, hx('ffd21f')); ctx.restore()
    poly(ctx, [(-40, -34), (-66, -60), (-30, -50)]); ctx.set_source_rgba(*hx('f5b800'), 1); ctx.fill()
    sphere(ctx, 24, -62, 30, hx('ffdc3a'))
    poly(ctx, [(48, -66), (76, -58), (48, -50)]); ctx.set_source_rgba(*hx('ff7a1f'), 1); ctx.fill()
    ctx.arc(34, -70, 5, 0, 2 * math.pi); ctx.set_source_rgba(0.12, 0.08, 0.1, 1); ctx.fill()
    ctx.restore()


def tub_front(ctx, lf, foam_up=0.0, duck_=True, jump=0.0):
    """foam + pink claw-foot tub front: draw OVER whoever sits in the bath"""
    x0, x1, y = TUB
    foam(ctx, lf, x0 + 34, x1 - 34, y - 14 - 16 * foam_up - 26 * jump)
    if duck_:
        duck(ctx, x1 - 92, y - 70 + 5 * math.sin(lf * 0.11) - 90 * jump, 0.95, 0.06 * math.sin(lf * 0.09) + 0.5 * jump)
    for fx, e in ((x0 + 90, -1), (x1 - 90, 1)):       # golden claw feet
        ctx.save(); ctx.translate(fx, FLOOR + 14); ctx.scale(1, 1.25); sphere(ctx, 0, 0, 34, hx('ffc93c')); ctx.restore(); sphere(ctx, fx + e * 14, FLOOR + 46, 22, hx('ffb31f'))
    col = hx('ff7fb8')
    ctx.new_path(); ctx.move_to(x0 - 6, y + 6); ctx.curve_to(x0 + 2, y + 160, x0 + 50, FLOOR + 22, x0 + 150, FLOOR + 24); ctx.line_to(x1 - 150, FLOOR + 24); ctx.curve_to(x1 - 50, FLOOR + 22, x1 - 2, y + 160, x1 + 6, y + 6); ctx.close_path()
    lin(ctx, x0, 0, x1, 0, [(0, mix(col, (1, 1, 1), 0.35)), (0.3, mix(col, (1, 1, 1), 0.2)), (0.65, col), (1, mix(col, (0.3, 0, 0.3), 0.35))]); ctx.fill()
    ctx.save(); ctx.translate(x0 + 100, y + 120); ctx.rotate(0.15); ctx.scale(0.32, 1); ctx.arc(0, 0, 76, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    for k in range(5):                                  # little white hearts on the tub
        heart(ctx, x0 + 100 + 70 * k, y + 150 + 24 * (k % 2), 0.5, hx('ffffff'))
    rrect(ctx, x0 - 26, y - 10, x1 - x0 + 52, 36, 18); lin(ctx, 0, y - 10, 0, y + 26, [(0, hx('ffffff')), (1, hx('e3bcd6'))]); ctx.fill()
    rnd = random.Random(8)
    for k in range(6):                                  # foam slopping over the rim
        fx = x0 + 60 + 76 * k
        for j in range(3):
            sphere(ctx, fx + rnd.uniform(-16, 16), y + 2 + 20 * j, 24 - 5 * j, hx('f6fdff'))


def cut_door(ctx, lf, bang=0.0):
    """the dividing wall seen edge-on: white wall end + a red door slab in profile (gold knobs both sides, light gap below)"""
    dx = bang * 7 * math.sin(lf * 2.7)
    poly(ctx, [(CUTX, TOP), (CUTX, FLOOR), (DOORX0, DOORB), (DOORX0, 110)])                  # bathroom-side face
    lin(ctx, CUTX, 0, DOORX0, 0, [(0, hx('a9dfe2')), (1, hx('d9f6f6'))]); ctx.fill()
    ctx.rectangle(DOORX0, -600, DOORX1 - DOORX0, 600 + 900); lin(ctx, DOORX0, 0, DOORX1, 0, [(0, hx('ffffff')), (1, hx('d9c8ea'))]); ctx.fill()
    rrect(ctx, DOORX0 - 16, 872, DOORX1 - DOORX0 + 32, 34, 8); lin(ctx, 0, 872, 0, 906, [(0, hx('ffffff')), (1, hx('cdb8dc'))]); ctx.fill()
    g = cairo.RadialGradient(1208, DOORB - 10, 5, 1208, DOORB - 10, 120); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.9); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0); ctx.set_source(g); ctx.arc(1208, DOORB - 10, 120, 0, 2 * math.pi); ctx.fill()
    rrect(ctx, DOORX0 + 3 + dx, 906, DOORX1 - DOORX0 - 6, DOORB - 906 - 26, 6)
    lin(ctx, DOORX0, 0, DOORX1, 0, [(0, hx('ff8a7a')), (0.4, hx('ff3b4e')), (1, hx('b3123c'))]); ctx.fill()
    for e, kx in ((-1, DOORX0 - 12), (1, DOORX1 + 12)):
        ctx.rectangle(min(kx, kx - e * 16) + dx, 1322, 18, 12); ctx.set_source_rgba(*hx('d99a1f'), 1); ctx.fill(); sphere(ctx, kx + dx, 1328, 17, hx('ffd23f'))
    for yy in (1000, 1560):
        rrect(ctx, DOORX0 - 2 + dx, yy, DOORX1 - DOORX0 + 4, 40, 5); ctx.set_source_rgba(*hx('ffd98a'), 1); ctx.fill()


def armchair_side(ctx, lf):
    """plush teal armchair facing LEFT + round footstool + floor lamp (Dad's reading corner, right outside the bathroom)"""
    ctx.save(); ctx.translate(60, 0)
    col = hx('19b5a5'); lt, dk = mix(col, (1, 1, 1), 0.4), mix(col, (0, 0.05, 0.25), 0.35)
    soft_shadow(ctx, lambda c, s: rrect(c, 1535 - s, FLOOR + 14, 360 + 2 * s, 40 + s, 20), 0, 0, 0.5)
    lx = 1930                                           # lamp
    ctx.rectangle(lx - 6, 960, 12, FLOOR - 930); lin(ctx, lx - 6, 0, lx + 6, 0, [(0, hx('ffe08a')), (1, hx('b87a1f'))]); ctx.fill()
    g = cairo.RadialGradient(lx, 930, 20, lx, 930, 340); g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.6); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0); ctx.set_source(g); ctx.arc(lx, 930, 340, 0, 2 * math.pi); ctx.fill()
    poly(ctx, [(lx - 50, 850), (lx + 50, 850), (lx + 92, 980), (lx - 92, 980)]); lin(ctx, 0, 850, 0, 980, [(0, hx('ffd35a')), (1, hx('ff9a3d'))]); ctx.fill()
    rrect(ctx, 1770, 1150, 110, FLOOR - 1120, 46); lin(ctx, 1770, 0, 1880, 0, [(0, lt), (1, dk)]); ctx.fill()
    rrect(ctx, 1640, 1456, 220, 120, 30); lin(ctx, 0, 1456, 0, 1576, [(0, lt), (1, dk)]); ctx.fill()
    ctx.save(); ctx.translate(1600, 1506); ctx.scale(1, 0.75); sphere(ctx, 0, 24, 66, hx('ff8ac4')); ctx.restore()     # footstool
    for fx in (1560, 1630, 1665, 1845):
        ctx.rectangle(fx, FLOOR + 4, 16, 30); ctx.set_source_rgba(*hx('8a5228'), 1); ctx.fill()
    ctx.restore()


def armchair_arm(ctx):
    col = hx('19b5a5'); ctx.save(); ctx.translate(60, 0)
    rrect(ctx, 1690, 1408, 180, 62, 30); lin(ctx, 0, 1408, 0, 1470, [(0, mix(col, (1, 1, 1), 0.5)), (1, mix(col, (0, 0.05, 0.25), 0.2))]); ctx.fill()
    rrect(ctx, 1712, 1450, 148, 120, 16); lin(ctx, 0, 1450, 0, 1570, [(0, mix(col, (1, 1, 1), 0.1)), (1, mix(col, (0, 0.05, 0.25), 0.35))]); ctx.fill(); ctx.restore()


def bath_cut(ctx, lf, bang=0.0):
    """cutaway: aqua tiled bathroom (left) | red door in profile | lilac hallway with Dad's armchair (right)"""
    global BACK
    old = BACK; BACK = (120, 2500)
    try:
        shell(ctx, lf, wall=hx('c79bff'), wall_hi=hx('ecd6ff'), side=hx('a878e6'))           # hallway
        for x, y, w, h, c, fn in ((1330, 560, 170, 200, hx('ff8a1f'), lambda c, x, y: heart(c, x, y, 1.0)),
                                  (1560, 500, 190, 240, hx('22b45a'), lambda c, x, y: sphere(c, x, y, 42, hx('ffc93c'))),
                                  (2030, 600, 160, 190, hx('ff4fa0'), lambda c, x, y: [sphere(c, x + d, y, 15, hx('2f8bff')) for d in (-32, 0, 32)])):
            frame_pic(ctx, x, y, w, h, c, fn)
        rug(ctx, cx=1640, cy=FLOOR + 120, rx=420, ry=80, col=hx('ffb02e'))
        pot(ctx, 2080, FLOOR + 40, 1.5, lf)
        armchair_side(ctx, lf)
        ctx.save()                                                                             # bathroom
        poly(ctx, [(-5000, -3000), (DOORX0, -3000), (DOORX0, 110), (CUTX, TOP), (CUTX, FLOOR), toward_vp((CUTX, FLOOR), 3), (-5000, 4000)]); ctx.clip()
        shell(ctx, lf, wall=hx('4fd0d6'), wall_hi=hx('b8f5f0'), side=hx('35b4c0'))
        bath_tiles(ctx, 120, CUTX, 1000, FLOOR)
        ctx.rectangle(120, 984, CUTX - 120, 22); lin(ctx, 0, 984, 0, 1006, [(0, hx('ff9ccb')), (1, hx('e0569a'))]); ctx.fill()
        ds = (0, 42, 96, 166, 258, 380, 540, 760, 1100)
        for j in range(len(ds) - 1):                                                          # checker floor
            for i in range(-14, 4):
                t0, t1 = ds[j] / (FLOOR - VP[1]), ds[j + 1] / (FLOOR - VP[1])
                a, b = (VP[0] + i * 110, FLOOR), (VP[0] + (i + 1) * 110, FLOOR)
                poly(ctx, [toward_vp(a, t0), toward_vp(b, t0), toward_vp(b, t1), toward_vp(a, t1)])
                ctx.set_source_rgba(*(hx('ffffff') if (i + j) % 2 else hx('7fdfe0')), 1); ctx.fill()
        g = cairo.LinearGradient(0, FLOOR, 0, FLOOR + 80); g.add_color_stop_rgba(0, 0, 0.25, 0.35, 0.35); g.add_color_stop_rgba(1, 0, 0.25, 0.35, 0); ctx.set_source(g); ctx.rectangle(-2000, FLOOR, 4000, 80); ctx.fill()
        window(ctx, lf, x=640, y=560, w=230, h=300)
        sx, sy, sw = 935, 880, 190                                                            # shelf: candles + rolled towels
        soft_shadow(ctx, lambda c, s: rrect(c, sx - s / 2, sy, sw + s, 20 + s, 6), 6, 16, 0.35)
        for k, (cx, h) in enumerate(((965, 70), (1000, 46))):
            rrect(ctx, cx - 14, sy - h, 28, h, 6); lin(ctx, cx - 14, 0, cx + 14, 0, [(0, hx('fffaf0')), (1, hx('ffd9b0'))]); ctx.fill()
            fy = sy - h - 18; q = 1 + 0.15 * math.sin(lf * 0.5 + k * 2)
            g = cairo.RadialGradient(cx, fy, 2, cx, fy, 80); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.7); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0); ctx.set_source(g); ctx.arc(cx, fy, 80, 0, 2 * math.pi); ctx.fill()
            ctx.save(); ctx.translate(cx, fy); ctx.scale(0.5, q); sphere(ctx, 0, 0, 17, hx('ffb02e')); ctx.restore()
        for k, (dx, dy, c) in enumerate(((1048, -22, hx('ff8ac4')), (1094, -22, hx('ffd23f')), (1071, -60, hx('9a5cff')))):
            sphere(ctx, dx, sy + dy, 23, c); ctx.arc(dx, sy + dy, 11, 0, 5); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.stroke()
        rrect(ctx, sx, sy, sw, 20, 6); lin(ctx, 0, sy, 0, sy + 20, [(0, hx('ffffff')), (1, hx('d8b8d0'))]); ctx.fill()
        rug(ctx, cx=880, cy=FLOOR + 190, rx=330, ry=58, col=hx('ff9ccb'))
        tub_back(ctx)
        for k in range(4):                                                                    # steam
            u = (lf * 0.008 + k / 4) % 1; x = 690 + 110 * k
            g = cairo.RadialGradient(x, 1180 - 420 * u, 4, x, 1180 - 420 * u, 90 + 60 * u); g.add_color_stop_rgba(0, 1, 1, 1, 0.35 * (1 - u)); g.add_color_stop_rgba(1, 1, 1, 1, 0); ctx.set_source(g); ctx.arc(x, 1180 - 420 * u, 160, 0, 2 * math.pi); ctx.fill()
        ctx.restore()
        cut_door(ctx, lf, bang)
    finally:
        BACK = old


# ------------------------------------------------------------------ public library (Dec 2026, loud_whisper)
BOOKC = [hx(c) for c in ('ff3b5c', '2f8bff', 'ffc93c', '22b45a', '8a3cff', 'ff8a1f', 'ff5fa8', '1fc0c8')]
DESK = (1330, 330, 1352)      # library front desk: x, width, y of the top edge


def book(ctx, x, yb, w, h, col, a=0.0, band=True):
    """one upright book, bottom-left corner at (x, yb), rotated by a around that corner"""
    ctx.save(); ctx.translate(x, yb); ctx.rotate(a)
    rrect(ctx, 0, -h, w, h, min(6, w * 0.18))
    lin(ctx, 0, 0, w, 0, [(0, mix(col, (1, 1, 1), 0.4)), (0.45, col), (1, mix(col, (0.2, 0, 0.25), 0.38))]); ctx.fill()
    if band:
        for yy in (0.14, 0.8):
            ctx.rectangle(0, -h * (1 - yy), w, h * 0.05); ctx.set_source_rgba(1, 0.95, 0.75, 0.8); ctx.fill()
    ctx.restore()


def bookcase(ctx, lf, x, w, top=560, rows=4, shake=0.0, missing=0.0, seed=1):
    """tall honey-wood bookcase packed with colourful books; shake rattles them, missing = share of books already fallen"""
    h = FLOOR - top
    soft_shadow(ctx, lambda c, s: c.rectangle(x - s / 2, top - s / 2, w + s, h + s / 2), 16, 14, 0.35)
    rrect(ctx, x - 16, top - 26, w + 32, 34, 10); lin(ctx, 0, top - 26, 0, top + 8, [(0, hx('ffd69a')), (1, hx('c07a3a'))]); ctx.fill()
    ctx.rectangle(x, top, w, h); lin(ctx, x, 0, x + w, 0, [(0, hx('e9a45c')), (0.5, hx('d08a44')), (1, hx('a8622c'))]); ctx.fill()
    rh = (h - 60) / rows
    r = random.Random(seed)
    for j in range(rows):
        y0 = top + 18 + j * rh; y1 = y0 + rh - 22
        ctx.rectangle(x + 18, y0, w - 36, rh - 22); lin(ctx, 0, y0, 0, y1, [(0, hx('6a3418')), (1, hx('a0602e'))]); ctx.fill()
        bx = x + 24
        while bx < x + w - 56:
            bw = r.uniform(24, 42); bh = (rh - 34) * r.uniform(0.66, 0.96); col = BOOKC[r.randrange(8)]; q = r.random(); u = r.random()
            lean = 0.16 if u > 0.93 else 0
            if q >= missing:
                a = lean + shake * 0.10 * math.sin(lf * 1.7 + bx); dy = shake * 7 * abs(math.sin(lf * 1.3 + bx * 2))
                book(ctx, bx, y1 - dy, bw, bh, col, a)
            bx += bw + (9 if lean else 2)
        ctx.rectangle(x + 8, y1, w - 16, 20); lin(ctx, 0, y1, 0, y1 + 20, [(0, hx('ffd69a')), (1, hx('b8743a'))]); ctx.fill()


def flat_book(ctx, x, y, col, w=96, a=0.0):
    """closed book lying on the floor"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.save(); ctx.translate(4, 14); ctx.scale(1, 0.25); ctx.arc(0, 0, w * 0.6, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.3, 0.08, 0.15, 0.3); ctx.fill()
    rrect(ctx, -w / 2, -16, w, 28, 7); lin(ctx, 0, -16, 0, 12, [(0, mix(col, (1, 1, 1), 0.3)), (1, mix(col, (0.2, 0, 0.2), 0.3))]); ctx.fill()
    ctx.rectangle(-w / 2 + 8, -8, w - 6, 12); ctx.set_source_rgba(1, 0.97, 0.88, 1); ctx.fill()
    ctx.restore()


def globe(ctx, x, yb, s, lf, spin=0.04):
    ctx.save(); ctx.translate(x, yb); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.3); sphere(ctx, 0, -14, 40, hx('c07a3a')); ctx.restore()
    ctx.rectangle(-5, -34, 10, 30); ctx.set_source_rgba(*hx('a8622c'), 1); ctx.fill()
    sphere(ctx, 0, -84, 52, hx('2f9bff'))
    ctx.save(); ctx.arc(0, -84, 52, 0, 2 * math.pi); ctx.clip()
    for k in range(4):
        px = ((k * 62 + lf * 60 * spin) % 220) - 110
        ctx.save(); ctx.translate(px, -96 + 26 * (k % 2)); ctx.scale(1, 0.75); ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(*hx('4fd06a'), 0.95); ctx.fill()
    ctx.restore()
    ctx.arc(-18, -104, 12, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    ctx.arc(0, -84, 60, -1.9, 1.6); ctx.set_source_rgba(*hx('ffc93c'), 1); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def lib_desk(ctx, lf, jolt=0.0):
    """front desk (drawn OVER the librarian): QUIET PLEASE sign, green lamp, book stack, bell"""
    x, w, top = DESK
    soft_shadow(ctx, lambda c, s: rrect(c, x - 10 - s, FLOOR + 40 - s / 2, w + 420 + 2 * s, 46 + s, 20), 0, 10, 0.4)
    ctx.rectangle(x, top + 20, w + 400, FLOOR + 60 - top); lin(ctx, x, 0, x + w, 0, [(0, hx('3fd0c0')), (0.5, hx('1fb0a6')), (1, hx('0f8088'))]); ctx.fill()
    ctx.rectangle(x, FLOOR + 50, w + 400, 30); ctx.set_source_rgba(*hx('0b5a66'), 1); ctx.fill()
    poly(ctx, [(x + 10, top - 22), (x + w + 400, top - 22), (x + w + 400, top + 8), (x - 22, top + 8)]); lin(ctx, 0, top - 22, 0, top + 8, [(0, hx('ffe6b8')), (1, hx('f0b870'))]); ctx.fill()
    rrect(ctx, x - 22, top + 6, w + 440, 26, 8); lin(ctx, 0, top + 6, 0, top + 32, [(0, hx('d8924a')), (1, hx('9a5a2a'))]); ctx.fill()
    # sign
    sx, sy = x + 30, top + 62
    ctx.save(); ctx.translate(sx + 120, sy + 62); ctx.rotate(0.03 * jolt * math.sin(lf * 1.9))
    soft_shadow(ctx, lambda c, s: rrect(c, -120 - s / 2, -62 - s / 2, 240 + s, 124 + s, 16), 6, 8, 0.35)
    rrect(ctx, -120, -62, 240, 124, 16); lin(ctx, 0, -62, 0, 62, [(0, hx('ffffff')), (1, hx('fff0c8'))]); ctx.fill_preserve(); outline(ctx, 7, (*hx('ff3b5c'), 1))
    ctx.select_font_face("Lilita One")
    for t, yy, sz, col in (("QUIET", -2, 62, hx('ff2d55')), ("PLEASE", 44, 42, hx('2a1a5a'))):
        ctx.set_font_size(sz); e = ctx.text_extents(t); ctx.move_to(-e.x_advance / 2, yy); ctx.set_source_rgba(*col, 1); ctx.show_text(t)
    ctx.restore()


def desk_top(ctx, lf, jolt=0.0):
    """things standing on the desk (right part, near the frame edge)"""
    x, w, top = DESK
    j = 8 * jolt * abs(math.sin(lf * 1.4))
    for k, c in enumerate((hx('ff5fa8'), hx('2f8bff'), hx('ffc93c'))):
        rrect(ctx, x + 2 + 6 * (k % 2), top - 30 - 22 * k - j * (k + 1) * 0.6, 92, 21, 5); lin(ctx, 0, top - 30 - 22 * k, 0, top - 9 - 22 * k, [(0, mix(c, (1, 1, 1), 0.35)), (1, mix(c, (0.2, 0, 0.2), 0.25))]); ctx.fill()


def library(ctx, lf, shake=0.0, missing=0.0):
    """cosy public library in winter: violet wall, two tall bookcases, snowy window with a globe, floor books; the desk is
    drawn separately (lib_desk) so the librarian can stand behind it"""
    shell(ctx, lf, wall=hx('b49bff'), wall_hi=hx('e6dcff'), side=hx('8f74e8'))
    for k in range(13):      # paper-star garland
        u = k / 12; sphere(ctx, 160 + 1700 * u, 400 + 60 * math.sin(u * 3 * math.pi) ** 2, 11, BOOKC[k % 8])
    window(ctx, lf, x=1010, y=640, w=230, h=400)
    bookcase(ctx, lf, 150, 330, shake=shake, missing=missing, seed=8)
    bookcase(ctx, lf, 560, 390, shake=shake, missing=missing, seed=3)
    bookcase(ctx, lf, 1300, 480, shake=shake, missing=missing, seed=5)
    globe(ctx, 1060, 1078, 0.9, lf, 0.04 + 0.5 * shake)
    light_patch(ctx, lf); god_rays(ctx, lf)
    rug(ctx, cx=1000, cy=FLOOR + 150, rx=560, ry=115, col=hx('ff7ab0'))
