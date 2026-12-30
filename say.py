"""python3 say.py <story> [keys..] : expressive free voices -> vo.wav, vo.json, words.json"""
import sys,os,json,numpy as np,soundfile as sf,importlib.util,subprocess,scipy.signal as S
os.environ['STUDIO']='/home/claude/ink'; sys.path.insert(0,'/home/claude/ink/lib'); import cb_turbo
D=sys.argv[1]; sp=importlib.util.spec_from_file_location('sc',f'{D}/script.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); os.makedirs(f'{D}/vo',exist_ok=True); sr=24000; K=None; cur=None; only=sys.argv[2:]
pit=lambda v:(lambda q:'' if q==1 else f'asetrate={int(24000*q)},aresample=24000,atempo={1/q:.4f},')(getattr(m,'PITCH',{}).get(v,1))
for v in dict.fromkeys(l[1] for l in m.L):
    for k,w,x,p in m.L:
        f=f'{D}/vo/{k}.wav'
        if w!=v or (os.path.exists(f) and k not in only): continue
        if K is None: K=cb_turbo.Turbo(f'voices/{m.VO[v]}.cbcond.npz'); cur=v
        if cur!=v: z=np.load(f'voices/{m.VO[v]}.cbcond.npz'); K.cond=[z[q] for q in('cond_emb','prompt_token','spk','feat')]; cur=v
        for a,b in m.SAY: x=x.replace(a,b)
        a=K.say(x); sf.write('/tmp/_a.wav',a,sr); subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/_a.wav','-af',f"{pit(v)}atempo={m.TEMPO.get(v,1)},highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=2,deesser=i=.25",f],check=True)
out=[np.zeros(int(.15*sr))]; t=.15; T=[]
for k,w,x,p in m.L:
    a,_=sf.read(f'{D}/vo/{k}.wav'); e=np.convolve(np.abs(a),np.ones(480)/480,'same')<.008; keep=np.ones(len(a),bool); i=0; M=int(.38*sr)
    while i<len(a):
        if e[i]:
            j=i
            while j<len(a) and e[j]: j+=1
            if j-i>M: keep[i+M//2:j-M//2]=False
            i=j
        else: i+=1
    a=a[keep]; a=a*(.085/np.sqrt((a[np.abs(a)>.01]**2).mean())); T.append((k,round(t,3),round(t+len(a)/sr,3),x)); out+=[a,np.zeros(int(p*sr))]; t+=len(a)/sr+p
o=np.concatenate(out+[np.zeros(int(1.0*sr))]); o=np.tanh(o*1.1)/1.1; sf.write(f'{D}/vo.wav',o,sr); json.dump(T,open(f'{D}/vo.json','w'))
from faster_whisper import WhisperModel
M=WhisperModel('base.en',compute_type='int8'); W=[]
for k,a,b,x in T:
    q=S.resample_poly(o[int(a*sr):int(b*sr)],2,3).astype(np.float32); sg,_=M.transcribe(np.r_[np.zeros(1600,np.float32),q,np.zeros(4000,np.float32)],word_timestamps=True,condition_on_previous_text=False,no_repeat_ngram_size=3); ws=[(w.word.strip(),round(a+max(0,w.start-.1),3),round(a+w.end-.1,3),k) for s in sg for w in s.words]; W+=ws; print(k,round(b-a,1),round(len(x.split())/(b-a)*60),'wpm |',' '.join(w[0] for w in ws))
json.dump(W,open(f'{D}/words.json','w')); print('TOTAL',round(t,1),'s')
