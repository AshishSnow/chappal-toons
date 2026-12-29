"""python3 vo.py <story dir>  -> vo.wav, vo.json, words.json  (free Kokoro voice, silences tightened)"""
import numpy as np,soundfile as sf,json,sys,importlib.util,scipy.signal as S
D=sys.argv[1]; sp=importlib.util.spec_from_file_location('sc',f'{D}/script.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
from kokoro_onnx import Kokoro
K=Kokoro('/home/claude/doc/kokoro-v1.0.onnx','/home/claude/doc/voices-v1.0.bin'); sr=24000; out=[np.zeros(int(.2*sr))]; t=.2; T=[]
for k,x,p in m.L:
    if k.startswith('#'): continue
    a,_=K.create(m.SAY(x),voice='am_michael',speed=m.SPD.get(k,1.06)*.965,lang='en-us'); w=np.where(np.abs(a)>.012)[0]; a=a[max(0,w[0]-600):w[-1]+1600]; e=np.convolve(np.abs(a),np.ones(480)/480,'same')<.006; keep=np.ones(len(a),bool); i=0; M=int(.32*sr)
    while i<len(a):
        if e[i]:
            j=i
            while j<len(a) and e[j]: j+=1
            if j-i>M: keep[i+M//2:j-M//2]=False
            i=j
        else: i+=1
    a=a[keep]; T.append((k,t,t+len(a)/sr,x)); out+=[a,np.zeros(int(p*sr))]; t+=len(a)/sr+p
o=np.concatenate(out+[np.zeros(int(1.2*sr))]); sf.write(f'{D}/vo.wav',o,sr); json.dump(T,open(f'{D}/vo.json','w'))
from faster_whisper import WhisperModel
sg,_=WhisperModel('base.en',compute_type='int8').transcribe(S.resample_poly(o,2,3).astype(np.float32),word_timestamps=True); W=[(w.word.strip(),float(w.start),float(w.end)) for s in sg for w in s.words]; json.dump(W,open(f'{D}/words.json','w')); print(round(t,1),'s',len(W),'words'); print(' '.join(w[0] for w in W))
