"""English cast voices (Ashish picked sample 16, 26 Dec 2026). Kokoro TTS (Apache 2.0): pip install kokoro-onnx soundfile; model files kokoro.onnx + voices.bin from
github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0). python3 make_vo.py <dir with the model> <out dir> lines.json   lines: [[who, text, speed], ...]"""
import sys, json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
CAST = dict(MOM=('af_bella', 1.0), KID=('af_sky', 1.3), DAD=('am_michael', .96))         # voice, pitch: never change these, so the family always sounds the same
K = Kokoro(sys.argv[1] + '/kokoro.onnx', sys.argv[1] + '/voices.bin')
for i, (w, x, sp) in enumerate(json.load(open(sys.argv[3]))):
    v, p = CAST[w]; a, sr = K.create(x, voice=v, speed=sp / p, lang='en-us'); u = np.where(np.abs(a) > .012)[0]; a = resample_poly(a[max(0, u[0] - 400):u[-1] + 1200], 200, int(100 * p)); a = np.tanh(a / np.sqrt((a[np.abs(a) > .02] ** 2).mean()) * .13 * 1.3) / 1.3
    sf.write(f'{sys.argv[2]}/{i}.wav', a.astype(np.float32), 48000); print(i, w, x, round(len(a) / 48000, 2))
