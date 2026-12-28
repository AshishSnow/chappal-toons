"""INK 5 final render for ink_midnight ("Resting my EYES.", HOLIDAY CHAOS #2): HDRI night sky in the big window, procedural plaster /
plank noise, normal-mapped shader with SSS on skin, dust in the lamp light, volumetric light from the floor lamp, real motion blur on
fast moves, filmic colour grade. Every frame still goes through V.render_t, so the story is unchanged.
python3 ink_midnight5.py compare <seconds...>   -> out/ink5_compare.jpg (top: INK 4, bottom: INK 5)
python3 ink_midnight5.py big <s>                -> out/ink5_big.jpg
python3 ink_midnight5.py render out.mp4         -> the whole Short in INK 5"""
import sys, os, math, subprocess, numpy as np, cv2, cairo
import ink_midnight as V, ink4 as K, ink5 as X
from ink3 import W, H, C, clamp, mix
SKY = X.Sky(sun_az=-1.2, sun_el=-.12, cloud=.3, seed=27, snowy=False)                    # a NEW sky: night, sun below the horizon
NIGHT = np.array([.42, .22, .12], np.float32)                                              # BGR: deep night blue
def window_sky(c, x, y, w, h):
    k = 2; img = SKY.view(int(w * k), int(h * k), yaw=.6, pitch=.35, fov=.9).astype(np.float32)
    g = np.linspace(.55, 1.0, img.shape[0])[:, None, None]; img = np.clip(img * NIGHT * 1.15 * g + np.array([28, 8, 0], np.float32), 0, 255).astype(np.uint8)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, img.shape[1], img.shape[0]); buf = np.ndarray((img.shape[0], s.get_stride() // 4, 4), np.uint8, s.get_data()); buf[:, :img.shape[1], :3] = img; s.mark_dirty()
    c.save(); c.translate(x, y); c.scale(1 / k, 1 / k); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
V.window_sky = window_sky
def world():
    f = 'out/world_midnight5.npy'
    if not os.path.exists(f) or os.path.getmtime(f) < max(os.path.getmtime(__file__), os.path.getmtime(V.__file__)) and not os.environ.get('CHUNK'):
        A = V.paint_world().astype(np.float32); h, w = A.shape[:2]; yy = np.arange(h) / V.SC + V.TOP - 60
        n = X.fbm(w, h, 90, 5, 3) - .5; fine = X.fbm(w, h, 7, 2, 8) - .5; wall = (yy < V.SEAM)[:, None]
        A *= (1 + (.045 * n + .03 * fine) * wall + (.05 * n) * (~wall))[..., None]; np.save(f, np.clip(A, 0, 255).astype(np.uint8))
    return np.load(f, mmap_mode='r')
_world4 = V.world; V.world = world
X.install(SKY, amount=.55)
DUST = X.Particles(160, (V.X0, -1500, V.X1, 0), 5, 'dust')
def render5(f, subs=True, mb=True):
    t = f / V.FPS / V.SLOWF; fast = any(a <= t < b for a, b in V.FASTS); st = 1 if fast else 2; q = (f // st) * st / V.FPS / V.SLOWF; tc = K.warp(q, V.STOPS); fz = K.frozen(t, V.STOPS)
    dt = 1 / V.FPS / V.SLOWF
    A = X.motion_blur(lambda u: V.render_t(t + (u - tc), u), tc, dt, 3 if (fast and mb and not fz) else 1, .5)
    if fz: A = cv2.warpAffine(A.astype(np.float32), np.float32([[1, 0, 7 * fz * (1 if f % 2 else -1)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    A = A.astype(np.float32); cam = V.camera(t)
    sx, sy = cam.px(-1000, -1000); fw = .5 * clamp((t - V.BLAST) / .2) * math.exp(-max(0, t - V.BLAST) * 1.5)
    beam = X.god_rays(A, (sx, sy), tint=(.7, .85, 1.0), strength=.45 + fw, thr=215)
    DUST.draw(A, cam, t, beam=np.clip(beam * 3 + .04, 0, 1)); DUST.draw(A, cam, t, beam=np.clip(beam * 3 + .02, 0, 1), near=True)
    build = clamp((t - V.COUNT) / 4) * (t < V.BLAST + .3); dead = clamp((t - V.YAWN) / .8)
    G = X.grade5(A, f, warm=build - .5 * dead, sat=1.1 + .08 * build - .06 * dead)
    k0 = int(math.ceil(V.BONK * V.FPS * V.SLOWF)); hit = 0 <= f - k0 < 2
    if hit: g = cv2.GaussianBlur(G.mean(2), (0, 0), 1.5); G = np.where((g < np.percentile(g, 13))[..., None], np.array(C['ink'][::-1]) * 255, np.array(mix('yellow', 'paper', .35)[::-1]) * 255).astype(np.uint8)
    out = np.dstack([G, np.full((H, W, 1), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if hit:
        px, py = V.camera(t).px(*V.dhead(V.BONK)); c.set_source_rgb(*C['ink'])
        for k in range(28): a = k / 28 * 2 * math.pi + .1 * (k % 3); V.poly(c, [(px + 430 * math.cos(a), py + 430 * math.sin(a)), (px + 1400 * math.cos(a + .018), py + 1400 * math.sin(a + .018)), (px + 1400 * math.cos(a - .018), py + 1400 * math.sin(a - .018))]); c.fill()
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
        cv2.imwrite('out/mn5_sheet.jpg', np.vstack([np.hstack(L[i:i + n]) for i in range(0, len(L), n)]))
    elif m == 'big':
        cv2.imwrite('out/ink5_big.jpg', render5(FR(sys.argv[2]))[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {V.FPS} -i - -c:v libx264 -preset veryfast -crf 17 -tune animation -pix_fmt yuv420p {sys.argv[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(render5(f).tobytes()) for f in range(int(sys.argv[3]), int(sys.argv[4]))]; p.stdin.close(); p.wait()
    else:
        a, b, dst = (0, V.N, sys.argv[2]); world(); n = 8; st = -(-(b - a) // n); run = []; env = dict(os.environ, CHUNK='1', OMP_NUM_THREADS='1')
        for i in range(n):
            while sum(q.poll() is None for q in run) >= (os.cpu_count() or 2): __import__('time').sleep(.5)
            run.append(subprocess.Popen([sys.executable, __file__, 'chunk', f'out/_m{i}.mp4', str(a + i * st), str(min(b, a + (i + 1) * st))], env=env))
        assert all(q.wait() == 0 for q in run); open('out/_m.txt', 'w').writelines(f"file '_m{i}.mp4'\n" for i in range(n))
        subprocess.run(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/_m.txt -i out/MIDNIGHT_audio.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {dst}'.split(), check=True); print('done')
