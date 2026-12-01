"""SAMPLE (9 s): the 'alive' toolkit (life.py) applied to shots from scenes132 ('When your kid wraps your gift').
A: hook + warm window light shaft + blurred foreground plant/lamp (parallax) + blinks/breathing + spring pose snap
B: car-keys attempt, Mom's arm SNAPS up with overshoot, kid reaction bubble wincing
C: prop INSERT macro: the key bending against the tape *boing*
D: close-up with the 'shout' mouth (teeth + tongue) over the out-of-focus set
Blur-whips between every shot instead of hard cuts."""
import os, sys, subprocess, math
import cairo, numpy as np, cv2
import scenes132 as S
from scenes132 import *
import life
from life import blink, spring, breathe

N = 270
_room0 = S.room


def room_lit(ctx, lf):
    _room0(ctx, lf)
    life.light_shaft(ctx, [(470, 720), (770, 720), (1180, 1690), (760, 1690)], 0.3)


S.room = room_lit


def fg_props(c):
    # out-of-focus foreground: big leafy plant bottom-left + lamp edge right
    for k in range(6):
        a = -1.9 + k * 0.32
        c.save(); c.translate(560, 2050); c.rotate(a + 1.57)
        ellipse(c, 0, -260, 70, 260); c.set_source_rgba(0.13, 0.55, 0.3, 1); c.fill(); c.restore()
    c.rectangle(470, 1960, 180, 200); c.set_source_rgba(0.85, 0.4, 0.25, 1); c.fill()
    c.rectangle(1590, 300, 40, 1700); c.set_source_rgba(0.35, 0.22, 0.15, 1); c.fill()
    ellipse(c, 1610, 300, 170, 120); c.set_source_rgba(1, 0.85, 0.5, 1); c.fill()


def shot_a(ctx, f, cam_):
    lf = f
    br = breathe(lf, 1)
    kid_snap = spring(lf, 40, 7)
    ctx.save(); cam(ctx, *cam_, 0, 0, f)
    S.room(ctx, lf)
    m = S.mom_pull(ctx, lf)
    k = stand(ctx, KID, KIDX, KK, P(eye=blink('normal', lf, 2) if lf < 40 else 'happy', mouth='smile' if lf < 40 else 'grin',
                                    torso=br['torso'], head=4 + br['head'],
                                    lsh=lerp(20, 160, kid_snap), lel=-20, rsh=lerp(25, 165, kid_snap), rel=-20), -1,
              lift=24 * max(0, kid_snap - 0.6))
    ctx.restore()


def s_a(ctx, f):
    cam_ = (1060 + 30 * f / 75, 1270, 1.1 + 0.05 * f / 75)
    shot_a(ctx, f, cam_)
    card(ctx, 'p1', f, -6)
    label2(ctx, "\"IT'S... ALL...", "TAPE!!\"", WHITE, 1, 128, col2=GOLD, y=1480)
    return cam_


def s_b(ctx, f):
    c = f - 75
    up = spring(c, 10, 7)                                    # arm snaps up with overshoot
    stab = abs(math.sin(c * 0.9)) if 18 < c < 75 else 0
    cam_ = (1000 + 40 * c / 75, 1200, 1.3 + 0.08 * c / 75)
    ctx.save(); cam(ctx, *cam_, 6, 0, f)
    S.room(ctx, c)
    m = stand(ctx, MOM_R, MOMX, KM, P(eye=blink('glare', c, 3), mouth='grin', lsh=50, lel=-50,
                                      rsh=lerp(20, 95, up) + 15 * stab, rel=lerp(-10, -30, up) + 10 * stab, head=-4 + 3 * up, torso=-3 * up))
    tapeball(ctx, m['back'][0] + 160, m['back'][1] + 20, 140, c, 5)
    hd = m['front']
    key(ctx, hd[0] + 10, hd[1], 0.2, 0, 1.2)
    ellipse(ctx, hd[0], hd[1], 24, 22); fl(ctx, MOM_R['skin'], 4)
    ctx.restore()
    label(ctx, "#2: CAR KEYS", 540, 560, 110, WHITE, 0.03, pop(c, 0, 4))
    if c >= 18:
        label(ctx, "*scritch scritch*", 540, 1470, 104, CYAN, -0.03, pop(c, 18, 22))
    life.react_bubble(ctx, KID, P(eye='shock' if c < 50 else 'closed', mouth='scream' if c < 50 else 'frown', head=0), c, 30, x=800, y=740, r=125)
    return cam_


def s_c(ctx, f):
    c = f - 150   # prop insert: macro on the key vs the tape
    ctx.set_source(vgrad(ctx, 0, 0, 0, H, [(0, hx('ffd2b0')), (1, hx('c98450'))])); ctx.paint()
    cam_ = (540, 1000, 1.0 + 0.1 * c / 50)
    ctx.save(); cam(ctx, *cam_, -4, shake_at(c, [22], 8, 12), f)
    tapeball(ctx, 820, 1050, 520, c, 5)
    bend = spring(c, 22, 6)
    push = 30 * math.sin(c * 0.8) if c < 22 else 0
    key(ctx, 300 + push, 1000, 0.1, bend * 1.0, 3.2)
    ellipse(ctx, 270 + push, 1000, 80, 72); fl(ctx, MOM_R['skin'], 6)
    ctx.restore()
    if c < 22:
        label(ctx, "*scritch... scritch...*", 540, 1470, 96, CYAN, 0.03, pop(c, 2, 6))
    else:
        label(ctx, "*BOING*", 540, 1470, 150, GOLD, -0.04, pop(c, 22, 25))
        nope(ctx, pop(c, 34, 38), 600)
    return cam_


def s_d(ctx, f):
    c = f - 200   # close-up over the blurred set, shout mouth
    tmp = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    t = cairo.Context(tmp); cam(t, 980, 1100, 1.6, 0, 0, f); S.room(t, c)
    tmp.flush()
    a = np.ndarray((H, tmp.get_stride() // 4, 4), np.uint8, tmp.get_data())
    a[...] = cv2.GaussianBlur(a, (0, 0), 14); tmp.mark_dirty()
    ctx.set_source_surface(tmp, 0, 0); ctx.paint()
    sh = spring(c, 22, 6)
    ctx.save(); cam(ctx, 540, 900, 1.0 + 0.06 * c / 70, 0, 3 + shake_at(c, [22], 8, 12), f)
    mouth = 'grin' if c < 22 else 'shout'
    face(ctx, MOM_R, P(eye=blink('glare', c, 5), mouth=mouth, head=-6 * sh), 540, 860 - 30 * sh, 200 + 14 * sh, 0, 1)
    tapeball(ctx, 540, 1330, 230, c, 3, 0.04 * math.sin(c * 0.9))
    for j in range(2):
        ellipse(ctx, 330 + j * 420, 1250, 50, 46); fl(ctx, MOM_R['skin'], 5)
    ctx.restore()
    if c < 22:
        label(ctx, "\"I... WILL...", 540, 560, 120, WHITE, -0.03, pop(c, 2, 6))
    else:
        label(ctx, "\"...OPEN... IT!!\"", 540, 560, 120, GOLD, 0.03, pop(c, 22, 25))
    return (540, 900, 1.0)


SHOTS = [(0, s_a), (75, s_b), (150, s_c), (200, s_d)]
CUTS = [75, 150, 200]


def render1(f):
    import sketch
    S._F[0] = f
    sketch.BOIL[0] = int(f) // 4
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(s)
    fn = [fn for st, fn in SHOTS if st <= f][-1]
    cam_ = fn(ctx, f)
    if fn in (s_a, s_b):
        life.fg_layer(s, fg_props, cam_[0], cam_[1], cam_[2], par=1.25, blur=26, oy=260)
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.05, 0.15, 0.12)
    ctx.set_source(g); ctx.paint()
    sketch.paper(s)
    k, d = life.whip_k(int(f), CUTS)
    life.whip(s, k, d)
    return s


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]):
            render1(f).write_to_png(f'out/a{f:04d}.png')
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-i", "out/alive_sample_audio.wav", "-map", "0:v", "-map", "1:a",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                              "-shortest", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
        for f in range(N):
            p.stdin.write(bytes(render1(f).get_data()))
        p.stdin.close(); p.wait()
