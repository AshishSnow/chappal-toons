"""wet_floor, full Short in V4 + English cast voices (Ashish's pick: sample 16). python3 ink_mop_voiced.py test <s...> | audio | render"""
import sys, os, json, subprocess, math; args = sys.argv; sys.argv = ['x', 'n']
import numpy as np, cv2, soundfile as sf
from scipy.signal import butter, sosfilt
import ink_v4_demo as D; V = D.V; F = V.SLOWF; SR = 48000; FPS = 30
TEXT = {5: 'I just MOPPED.'}; V.BUBBLES = [(w, a, b, TEXT.get(i, s), sh) for i, (w, a, b, s, sh) in enumerate(V.BUBBLES)]
VO = [(w, max(.06, a * F + .10), sf.read(f'vo/wet_floor/{i}.wav')[0]) for i, (w, a, *_) in enumerate(V.BUBBLES)]      # video seconds
def talk(who, t):
    m = 0
    for w, t0, a in VO:
        i = int((t * F - t0 + .02) * SR)
        if w == who and 0 <= i < len(a): m = max(m, min(1.1, (float(np.sqrt((a[max(0, i - 900):i + 900] ** 2).mean())) / .17) ** .8 * 1.1))
    return m
V.talk = talk
def audio():
    a = sf.read('out/v4.wav')[0]; y = np.zeros(len(a)); d = np.zeros(len(a))
    for w, t0, q in VO: i = int(t0 * SR); y[i:i + len(q)] += q; d[i:i + len(q)] = 1
    d = np.clip(sosfilt(butter(1, 5, 'low', fs=SR, output='sos'), d), 0, 1); x = np.tanh(y[:, None] * 1.25 + a * .6 * (1 - .5 * d)[:, None]); sf.write('out/mopv_raw.wav', x, SR)
    I = float(subprocess.run('ffmpeg -nostdin -i out/mopv_raw.wav -af loudnorm=print_format=json -f null -'.split(), capture_output=True, text=True).stderr.split('"input_i" : "')[1].split('"')[0]); subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', 'out/mopv_raw.wav', '-af', f'volume={-18 - I}dB,alimiter=limit=0.89:level=false', 'out/MOPV_audio.wav'], check=True); print('gain', -18 - I)
if __name__ == '__main__':
    m = args[1]
    if m == 'test': L = [cv2.resize(D.render(int(round(float(x) * FPS * F)))[..., :3], (324, 576), interpolation=cv2.INTER_AREA) for x in args[2:]]; L += [L[0] * 0] * (-len(L) % 6); cv2.imwrite('out/mopv_sheet.jpg', np.vstack([np.hstack(L[i:i + 6]) for i in range(0, len(L), 6)]))
    elif m == 'audio': audio()
    elif m == 'chunk':
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -tune animation -pix_fmt yuv420p {args[2]}'.split(), stdin=subprocess.PIPE); [p.stdin.write(D.render(f).tobytes()) for f in range(int(args[3]), int(args[4]))]; p.stdin.close(); p.wait()
    else:
        audio(); V.world(); h = V.N // 2; e = dict(os.environ, OMP_NUM_THREADS='1'); P = [subprocess.Popen([sys.executable, __file__, 'chunk', f'out/mv{i}.mp4', str(a), str(b)], env=e) for i, (a, b) in enumerate(((0, h), (h, V.N)))]; assert all(q.wait() == 0 for q in P)
        open('out/mv.txt', 'w').write("file 'mv0.mp4'\nfile 'mv1.mp4'\n"); subprocess.run('ffmpeg -nostdin -v error -y -f concat -safe 0 -i out/mv.txt -i out/MOPV_audio.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -tune animation -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/wet_floor_voiced.mp4'.split(), check=True); print('done')
