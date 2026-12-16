"""16 s INK style test (12 drawings/s): the loud whisper, told in fast cuts"""
import sys, subprocess
from ink import *
import ink
F = 12; CUTS = [0, 24, 46, 72, 102, 122, 150, 174, 196]; N = 196
def cam(c, x, y, z, rot=0, sh=0, f=0):
    r = random.Random(f * 13); c.translate(540 + r.uniform(-sh, sh), 960 + r.uniform(-sh, sh)); c.rotate(rot); c.scale(z, z); c.translate(-x, -y)
def person(c, fn, x, y): cast(c, fn, x, y, .8, .38, .42); fn(c)
def rays(c, x, y, r0, col, al, n=18, f=0):
    for k in range(n):
        a = k * 2 * math.pi / n + (f % 2) * .09; flat(c, [(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + 1900 * math.cos(a - .075), y + 1900 * math.sin(a - .075)), (x + 1900 * math.cos(a + .075), y + 1900 * math.sin(a + .075))], col, al)
def papers(c, x, y, u, n=22, sp=900, seed=1, size=1):
    for k in range(n):
        r = random.Random(seed * 100 + k); a = r.uniform(-3.3, .2); d = sp * r.uniform(.35, 1) * (1 - (1 - u) ** 2); px, py = x + d * math.cos(a), y + d * math.sin(a) + 500 * u * u; q = r.uniform(30, 52) * size; b = r.uniform(-3, 3) + u * r.uniform(-5, 5); sq = .4 + .6 * abs(math.sin(u * 8 + k))
        P = [(px + (e * q * sq) * math.cos(b) - g * q * 1.3 * math.sin(b), py + (e * q * sq) * math.sin(b) + g * q * 1.3 * math.cos(b)) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; shape(c, P, ('paper', 'paper', 'teal', 'orange', 'paper')[k % 5], 8 * size, 400 + k)
def speed(c, x, y, r0, r1, n=9, a0=0, a1=6.28):
    for k in range(n):
        a = a0 + (a1 - a0) * k / n; brush(c, (x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a)), 26, 500 + k, 0, 'yellow', .05)
def phone(c, x, y, a=0, s=1):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); box(c, -34, -66, 68, 132, 'ink', 8, 600); box(c, -24, -52, 48, 92, 'yellow', 5, 601); c.restore()
def s1(c, l, f):
    c.save(); cam(c, 540, 900, 1 + .05 * l / 24); flat(c, [(-200, -200), (1300, -200), (1300, 2200), (-200, 2200)], 'navy'); flat(c, [(200, -200), (640, -200), (1200, 2200), (500, 2200)], 'teal', .5)
    lk = [(.45, 0), (.45, 0), (-.45, 0), (0, -.1)][min(3, l // 7)]
    c.translate(540, 800); head(c, SON, 440, 'closed' if l in (13,) else 'open', 'flat' if l < 15 else 'smirk', .5 if l < 14 else -.4, lk); c.restore()
    if l < 12: sub(c, 'MOM SAID', 1400, t=(l + 1) / 2)
    else: sub(c, '"WHISPER."', 1400, 120, (l - 11) / 2)
def s2(c, l, f):
    c.save(); cam(c, 540, 900, 1 + .04 * l / 22, -.03); flat(c, [(-200, -200), (1300, -200), (1300, 2200), (-200, 2200)], 'brick'); flat(c, [(-200, 200), (1300, -200), (1300, 500), (-200, 1000)], 'orange', .4)
    c.translate(525, 850); head(c, LIB, 400, 'squint' if l < 10 else 'angry', 'flat' if l < 10 else 'frown', 1, (0 if l < 6 else .3, 0)); c.restore(); sub(c, 'TOTAL SILENCE.', 1420, t=(l + 1) / 2)
def s3(c, l, f):
    u = ease(l / 20); c.save(); cam(c, 540, 1030, 1.15 + .22 * u); library(c, f); person(c, lambda q: body(q, MOM, 250, 1500, 1.12, ((-.1, .85), (.52, .18)), hd=dict(eyes='open' if l < 14 else 'shock', mth='smirk' if l < 14 else 'teeth', look=(.4, .3), brow=-.3)), 250, 1500)
    ty = -.22 * u; person(c, lambda q: body(q, SON, 610, 1530, 1.35 * (1 + .04 * u), ((-.45 * u - .12, .8 - .2 * u), (.45 * u + .12, .8 - .2 * u)), lean=-.1 * u, hd=dict(eyes='closed', mth='o', brow=-.6), tilt=ty), 610, 1530)
    for k in range(6):
        v = (l * .17 + k / 6) % 1; a = -.9 + .36 * k; r = 480 - 250 * v; brush(c, (640 + r * math.cos(a), 1090 + r * math.sin(a)), (640 + (r + 110) * math.cos(a), 1090 + (r + 110) * math.sin(a)), 18, k, 0, 'paper', .05)
    c.restore(); sub(c, 'ONE DEEP', 1395, t=(l + 1) / 2) if l < 12 else sub(c, 'BREATH...', 1395, 116, (l - 11) / 2)
def s4(c, l, f):
    e = math.exp(-l * .08); c.save(); cam(c, 560, 1030, 1.0 + .05 * (1 - e), .03 * e, 24 * e + 5, f); library(c, f, 1.2 * e + .4, .06 + .012 * l); rays(c, 560, 1010, 200, 'yellow', .30, f=l)
    papers(c, 560, 950, .06 + .94 * l / 32, 34)
    person(c, lambda q: body(q, MOM, 210 - 30 * back(l / 5), 1500, 1.1, ((-.7, -.15), (-.3, .6)), lean=-.22 * back(l / 5), hd=dict(eyes='shock', mth='teeth', brow=-.8), tilt=-.15), 200, 1500)
    person(c, lambda q: body(q, LIB, 900 + 20 * back(l / 5), 1470, 1.02, ((.2, -.3), (.75, -.4)), lean=.2 * back(l / 5), hd=dict(eyes='shock', mth='o', brow=-.8, glasses=False), tilt=.16), 900, 1470)
    person(c, lambda q: body(q, SON, 560, 1540, 1.3 * (1 + .12 * math.exp(-l * .5)), ((-.75, -.62 + .06 * (l % 2)), (.75, -.62 - .06 * (l % 2))), hd=dict(eyes='happy', mth='shout', brow=-.6), tilt=.04 * (-1) ** (l // 2)), 560, 1540)
    speed(c, 560, 1030, 300, 470 + 40 * (l % 2), 11, 3.3, 6.2); c.restore()
    sub(c, '"LIKE', 1400, 150, (l + 1) / 2) if l < 8 else sub(c, '"LIKE THIS?!"', 1400, 150, (l - 7) / 2)
def s5(c, l, f):
    c.save(); cam(c, 540, 900, 1.0 + .03 * l / 20, .03, 3 if l > 8 else 0, f); flat(c, [(-200, -200), (1300, -200), (1300, 2200), (-200, 2200)], 'navy'); flat(c, [(-200, 400), (1300, 0), (1300, 600), (-200, 1300)], 'teal', .45)
    c.save(); c.translate(530, 890); head(c, LIB, 430, 'shock' if l < 8 else 'angry', 'teeth' if l < 8 else 'o', -.6 if l < 8 else 1, crack=True); c.restore()
    if l >= 8: shape(c, [(490, 1060), (560, 1055), (585, 1330), (480, 1335)], 'paper', 26, 610); shape(c, [(420, 1320), (700, 1290), (740, 1560), (400, 1580)], 'paper', 26, 611)
    papers(c, 540, 700, .3 + .6 * l / 20, 7, 900, 5, 1.8); c.restore()
    if l >= 8: sub(c, '"SHHHHH."', 1430, 130, (l - 7) / 2)
def s6(c, l, f):
    c.save(); cam(c, 560, 1010, 1.05 + .06 * l / 28, 0, 14 * math.exp(-(l - 10) * .3) if l >= 10 else 0, f); library(c, f, .5 if l >= 10 else 0, .42); loud = l >= 10
    if loud: papers(c, 740, 850, (l - 9) / 22, 24, 900, 9)
    person(c, lambda q: body(q, MOM, 150, 1480, .95, hd=dict(eyes='shock', mth='flat', look=(.5, 0), brow=-.4)), 150, 1480)
    person(c, lambda q: body(q, SON, 350, 1530, 1.15, hd=dict(eyes='shock', mth='o' if loud else 'flat', brow=-.5)), 350, 1530)
    x = lerp(1250, 740, back(l / 6)); h = (.28, .25) if not loud else (.42, -.28)
    person(c, lambda q: body(q, DAD, x, 1540, 1.2, ((-.2, .8), h), hd=dict(eyes='open' if not loud else 'happy', mth='smirk' if not loud else 'shout', look=(.3, .5), brow=-.3)), x, 1540)
    phone(c, x + (245 if loud else 260) , 1040 if loud else 1250, .15 + (.2 * (-1) ** l if not loud else 0), 1.15)
    c.restore(); sub(c, 'RING RING!', 1400, 120, (l + 1) / 2, 'orange') if not loud else sub(c, '"HELLO?!"', 1400, 160, (l - 9) / 2)
def s7(c, l, f):
    e = math.exp(-l * .1); c.save(); cam(c, 540, 900, 1 + .12 * ease(l / 24), 0, 20 * e + 6, f); flat(c, [(-300, -300), (1400, -300), (1400, 2300), (-300, 2300)], 'brick'); rays(c, 540, 1000, 100, 'yellow', .55, 16, l); papers(c, 540, 800, .1 + .85 * l / 24, 20, 1300, 12, 1.6)
    c.save(); c.translate(530, 840); c.rotate(.03 * (-1) ** (l // 2)); head(c, DAD, 400, 'closed', 'shout', -.4); c.restore(); phone(c, 960, 920, .2, 3.1); c.restore()
    sub(c, "\"I'M IN THE", 1470, 130, (l + 1) / 2) if l < 10 else sub(c, 'LIBRARY!!"', 1470, 165, (l - 9) / 2)
def s8(c, l, f):
    c.save(); cam(c, 560, 1010, 1.22); library(c, f, 0, .8); lk = (.5, 0) if l < 9 else (0, 0)
    person(c, lambda q: body(q, MOM, 380, 1500, 1.08, ((.15, .45), (-.15, .5)), hd=dict(eyes='squint', mth='flat', look=lk, brow=.5)), 380, 1500)
    person(c, lambda q: body(q, SON, 690, 1530, 1.25, hd=dict(eyes='closed' if l == 9 else 'open', mth='flat' if l < 10 else 'smirk', look=lk, brow=0)), 690, 1530)
    if l < 16: papers(c, 560, 500, .5 + .03 * l, 5, 600, 15)
    c.restore(); sub(c, 'HE GOT IT', 1400, 112, (l + 1) / 2) if l < 9 else sub(c, 'FROM DAD.', 1400, 125, (l - 8) / 2)
SH = [s1, s2, s3, s4, s5, s6, s7, s8]
def render(f):
    i = max(k for k in range(8) if CUTS[k] <= f); ink.BOIL[0] = f // 2
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); SH[i](c, f - CUTS[i], f); grain(s, f); return s
if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for f in map(int, sys.argv[2:]): render(f).write_to_png(f'out/k{f:03d}.png')
    else:
        p = subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 12 -i - -i out/ink_audio.wav -r 24 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/ink_style_test.mp4'.split(), stdin=subprocess.PIPE)
        for f in range(N): p.stdin.write(bytes(render(f).get_data()))
        p.stdin.close(); p.wait()
