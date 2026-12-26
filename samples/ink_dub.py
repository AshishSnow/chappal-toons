"""15 / 16: our own V4 ink cast, voiced (Hindi / English)"""
import sys, os; sid = sys.argv[1]; sys.path.insert(0, '/home/claude/samples'); os.chdir('/home/claude/samples'); import lib as L
import json; du = json.load(open('vo/dur.json')); E = '/home/claude/chappal-toons/engine'; os.chdir(E); sys.path.insert(0, E); args = sys.argv; sys.argv = ['x', 'n']
import ink_v4_demo as D; V = D.V; F = V.SLOWF
import numpy as np, soundfile as sf, subprocess, cv2
S0, S1 = 8.4, 16.2; st = [9.15, V.NOFP, V.MOPD]; os.chdir('/home/claude/samples'); vo = L.Voice(sid, [(t - S0) * F + .05 for t in st]); os.chdir(E)
tx = dict(zip('01', ())) or {'15': ['ARE, RUK JA!!', 'Koi nishaan nahin.', 'POCHHA lagaya tha!'], '16': ["DON'T!!", 'No footprints.', 'I just MOPPED.']}[sid]; who = ['MOM', 'KID', 'MOM']
V.BUBBLES = [(w, a, a + max(1.5, du[f'{sid}_{i}'] / F + .35), tx[i], int(i == 0)) for i, (w, a) in enumerate(zip(who, st))]
V.talk = lambda w, t: max([vo.env(i, (t - S0) * F + .02) for i in range(3) if who[i] == w] or [0]) * 1.1
f0, f1 = int(S0 * F * 30), int(S1 * F * 30); a = sf.read('out/v4.wav')[0].mean(1); a = a[int(S0 * F * 48000):int(S1 * F * 48000)]
y = np.zeros(len(a)); 
for q, t in vo.L: i = int(t * 48000); q = q[:len(y) - i]; y[i:i + len(q)] += q
d = L.lp((abs(y) > .001).astype(float), 5, 1); y = np.tanh(y * 1.3 + a * .55 * (1 - .5 * np.clip(d, 0, 1))); n = 3000; y[-n:] *= np.linspace(1, 0, n); O = f'/home/claude/samples/out/'; sf.write(O + f'{sid}.wav', y, 48000)
name = 'INK CAST + HINDI VOICE' if sid == '15' else 'INK CAST + ENGLISH VOICE'
if len(args) > 2: cv2.imwrite(O + f't{sid}.jpg', np.hstack([cv2.resize(L.tagit(D.render(int(t * F * 30))[..., :3].astype(np.float32), sid, name) if hasattr(L, 'tagit') else L.text(D.render(int(t * F * 30))[..., :3].astype(np.float32), f'{sid}  {name}', 540, 104, 46, (1, 1, 1), 'Anton', box=(.08, .07, .1)), (324, 576)) for t in (8.5, 9.5, 10.6, 12.9, 14.0, 15.3)])); sys.exit()
p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i {O}{sid}.wav -c:v libx264 -preset veryfast -crf 21 -tune animation -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {O}s{sid}.mp4'.split(), stdin=subprocess.PIPE)
for f in range(f0, f1): p.stdin.write(np.clip(L.text(D.render(f)[..., :3].astype(np.float32), f'{int(sid)}  {name}', 540, 104, 46, (1, 1, 1), 'Anton', box=(.08, .07, .1)), 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(sid)
