"""voice lines -> vo/<sample>_<n>.wav (48 kHz mono). kid voices: spoken slower, then pitched up"""
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
K = Kokoro('kokoro.onnx', 'voices.bin')
V = dict(maa=('hf_alpha', 1.05), papa=('hm_omega', .97), beta=('hf_beta', 1.33), kathak=('hm_psi', 1.0), rani=('hf_alpha', 1.0), bis1=('hm_psi', 1.25), bis2=('hm_omega', 1.18),
         mom=('af_bella', 1.0), dad=('am_michael', .96), kid=('af_sky', 1.3), kidn=('am_puck', 1.25), gran=('bf_emma', .93), bear=('af_kore', .97), cub=('af_nicole', 1.0))
S = {
 '01': [('papa', 'लाइट किसने खुली छोड़ी? बिजली मुफ़्त है क्या?', 1.05), ('papa', 'आह! लाइट किसने बंद की?', 1.1)],
 '02': [('maa', 'बेटा, उठा क्या?', 1.0), ('beta', 'पाँच मिनट!', 1.0), ('maa', 'अब उठा?', 1.0), ('papa', 'बस, दो मिनट।', .85)],
 '03': [('mom', 'Why is it so quiet?', 1.0), ('kid', 'Nothing happened!', 1.05), ('mom', "I didn't ask what happened.", .95), ('kid', "Okay. Don't look at the wall.", .95)],
 '05': [('papa', 'प्लंबर क्यों? मैं हूँ ना!', 1.05), ('maa', 'अब बुलाऊँ?', .95), ('papa', 'हाँ। पूछ लेना, तैरना आता है?', 1.0)],
 '06': [('mom', 'Who ate the last cookie?', 1.05), ('kid', 'A thief!', 1.0), ('mom', 'What did he look like?', 1.0), ('kid', 'Very handsome. About my height.', .95)],
 '07': [('kathak', 'एक राजा था। शेर से नहीं डरता था।', 1.0), ('kathak', 'भूत से भी नहीं डरता था।', 1.0), ('rani', 'सुनिए!', .85), ('kathak', 'बस, रानी से।', .9)],
 '08': [('kidn', 'My mom said, bye, two minutes.', 1.0), ('kidn', 'That was this morning.', .95), ('kidn', 'Dad lives here now.', .9)],
 '09': [('maa', 'होमवर्क हो गया?', 1.05), ('beta', 'हो गया!', 1.0), ('maa', 'दिखाओ।', .95), ('beta', 'मतलब, टीचर का देना हो गया। मेरा करना बाकी है।', 1.05)],
 '12': [('kid', 'Dad, can I change the channel?', 1.05), ('dad', "No! I'm watching that.", 1.0), ('kid', 'Dad. The TV is off.', .95), ('dad', 'Great movie. Very quiet.', .9)],
 '13': [('bis1', 'मैं अंदर जा रहा हूँ!', 1.1), ('bis2', 'पाँच सेकंड, बस!', 1.05), ('bis1', 'आहा! मज़ा आ गया!', 1.0), ('bis2', 'भाई? आधे भाई?', .85)],
 '14': [('dad', 'Where are my glasses?', 1.0), ('kid', 'On your head!', 1.0), ('dad', 'Then whose are these?', .95), ('gran', 'Who moved the wall?', .95)],
 '15': [('maa', 'अरे, रुक जा!', 1.15), ('beta', 'कोई निशान नहीं।', 1.0), ('maa', 'अभी, पोंछा लगाया था।', .88)],
 '16': [('mom', "Don't!", 1.0), ('kid', 'No footprints.', 1.0), ('mom', 'I just mopped.', .85)]}
D = {}
for s, L in S.items():
    for n, (w, x, sp) in enumerate(L):
        v, p = V[w]; a, sr = K.create(x, voice=v, speed=sp / p, lang='hi' if v[0] == 'h' else ('en-gb' if v[0] == 'b' else 'en-us'))
        u = np.where(np.abs(a) > .012)[0]; a = a[max(0, u[0] - 400):u[-1] + 1200]; a = resample_poly(a, 2 * 100, int(100 * p)); a = a / np.sqrt((a[np.abs(a) > .02] ** 2).mean()) * .13; a = np.tanh(a * 1.3) / 1.3
        sf.write(f'vo/{s}_{n}.wav', a.astype(np.float32), 48000); D[f'{s}_{n}'] = round(len(a) / 48000, 2)
json.dump(D, open('vo/dur.json', 'w')); print(D)
