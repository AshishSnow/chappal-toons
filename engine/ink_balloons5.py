"""INK 5 final render for ink_balloons ("Pfft. EASY.", DAD SAID EASY #2): HDRI late-afternoon sky in the big window, procedural plaster /
plank noise, normal-mapped shader with SSS on skin, dust in the window light, volumetric light from the afternoon window, real motion blur on
fast moves, filmic colour grade. Every frame still goes through V.render_t, so the story is unchanged.
python3 ink_balloons5.py compare <seconds...>   -> out/ink5_compare.jpg (top: INK 4, bottom: INK 5)
python3 ink_balloons5.py big <s>                -> out/ink5_big.jpg
python3 ink_balloons5.py render out.mp4         -> the whole Short in INK 5"""
import sys, os, math, subprocess, numpy as np, cv2, cairo
import ink_balloons as V, ink4 as K, ink5 as X
from ink3 import W, H, C, clamp, mix
SKY = X.Sky(sun_az=-.35, sun_el=.22, turbid=.45, cloud=.6, seed=77, snowy=False)            # a NEW sky: clear-ish late afternoon, puffy clouds
def window_sky(c, x, y, w, h):
    k = 2; img = SKY.view(int(w * k), int(h * k), yaw=.5, pitch=.2, fov=.9).astype(np.float32)
    u = np.linspace(0, 1, img.shape[0])[:, None, None] ** 1.4; img = np.clip(img * ((1 - u) * np.array([1.0, .96, .92]) + u * np.array([.85, .95, 1.06])) + u * np.array([0, 6, 16]), 0, 255).astype(np.uint8)   # a little warm toward the horizon
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, img.shape[1], img.shape[0]); buf = np.ndarray((img.shape[0], s.get_stride() // 4, 4), np.uint8, s.get_data()); buf[:, :img.shape[1], :3] = img; s.mark_dirty()
    c.save(); c.translate(x, y); c.scale(1 / k, 1 / k); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
V.window_sky = window_sky
def world():
    f = 'out/world_balloons5.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < max(os.path.getmtime(__file__), os.path.getmtime(V.__file__)) and not os.environ.get('CHUNK'):
        A = V.paint_world().astype(np.float32); h, w = A.shape[:2]; yy = np.arange(h) / V.SC + V.TOP - 60
        n = X.fbm(w, h, 90, 5, 3) - .5; fine = X.fbm(w, h, 7, 2, 8) - .5; wall = (yy < V.SEAM)[:, None]
        A *= (1 + (.045 * n + .03 * fine) * wall + (.05 * n) * (~wall))[..., None]; np.save(f, np.clip(A, 0, 255).astype(np.uint8))
    return np.load(f, mmap_mode='r')
_world4 = V.world; V.world = world
X.install(SKY, amount=.55)
DUST = X.Particles(140, (V.X0, -1500, V.X1, 0), 5, 'dust')
def render5(f, subs=True, mb=True):
    t = f / V.FPS / V.SLOWF; fast = any(a <= t < b for a, b in V.FASTS); st = 1 if fast else 2; q = (f // st) * st / V.FPS / V.SLOWF; tc = K.warp(q, V.STOPS); fz = K.frozen(t, V.STOPS)
    dt = 1 / V.FPS / V.SLOWF
    A = X.motion_blur(lambda u: V.render_t(t + (u - tc), u), tc, dt, 3 if (fast and mb and not fz) else 1, .5)
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    A = A.astype(np.float32); cam = V.camera(t)
    sx, sy = cam.px(V.WIN[0] + V.WIN[2] / 2, V.WIN[1] + V.WIN[3] * .55)
    beam = X.god_rays(A, (sx, sy), tint=(1.0, .94, .8), strength=.4, thr=215)
    DUST.draw(A, cam, t, beam=np.clip(beam * 3 + .04, 0, 1)); DUST.draw(A, cam, t, beam=np.clip(beam * 3 + .02, 0, 1), near=True)
    build = clamp((t - V.BIG0) / 1.5) * (t < V.BANG + .3); dead = clamp((t - V.BANG - .5) / .8) * (t < V.MB0)
    G = X.grade5(A, f, warm=build - .5 * dead, sat=1.1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(V.BANG * V.FPS * V.SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit: V.impact(c, t)
    if subs: V.comic_words(c, t)
    s.flush(); return out
if __name__ == '__main__':
    m = sys.argv[1]; FR = lambda x: int(round(float(x) * V.FPS * V.SLOWF))
    if m == 'compare':
        ts = sys.argv[2:]; X.ACTIVE[0] = False; V.world = _world4; a = [cv2.resize(V.render(FR(x))[..., :3], (432, 768), interpolation=cv2.INTER_AREA) for x in ts]; V.BG = None; X.ACTIVE[0] = True; V.world = world
        b = [cv2.resize(render5(FR(x))[..., :3], (432, 768), interpolation=cv2.INTER_AREA) for x in ts]
        cv2.imwrite('out/ink5_compare.jpg', np.vstack([np.hstack(a), np.hstack(b)]), [cv2.IMWRITE_JPEG_QUALITY, 90])
    elif m == 'sheet':
        L = [cv2.resize(render5(FR(x))[..., :3], (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n = 6; L += [L[0] * 0] * (-len(L) % n)
        cv2.imwrite('out/bl5_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'big':
        cv2.imwrite('out/ink5_big.jpg', render5(FR(sys.argv[2]))[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {V.FPS} -i - -c:v libx264 -preset veryfast -crf 17 -tune animation -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render5(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        a, b, dst = (0, V.N, sys.argv[2]); world(); n = 8; st = -(-(b - a) // n); run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i in range(n):
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_c{i}.mp4', str(a + i * st), str(min(b, a + (i + 1) * st))], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_c.txt', 'w').writelines(f"file '_c{i}.mp4'\n" for i in range(n))
        subprocess.run(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_c.txt -i out/BALLOONS_audio.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {dst}'.split(), check=True); print('done')
