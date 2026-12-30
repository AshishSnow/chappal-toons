"""How the 30 Dec 2026 voices were made (synthetic only). Needs in the working folder: kokoro.onnx + voices.bin from github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0), `pip install kokoro-onnx`,
and speech_encoder.onnx + speech_encoder.onnx_data from the chatterbox-turbo-ONNX repo in /home/claude/ink/models/cbturbo. Run it in an empty folder, then copy the .cbcond.npz to voices/."""
import sys,os,numpy as np,soundfile as sf
os.environ['STUDIO']='/home/claude/ink'; sys.path.insert(0,'/home/claude/ink/lib')
from kokoro_onnx import Kokoro
k=Kokoro('kokoro.onnx','voices.bin'); print(k.get_voices())
g=k.get_voice_style
V=dict(usa_nellie=(.5*g('af_heart')+.5*g('af_bella'),1.02,"Wait, you've never heard this story? Okay. This is wild! I told them I could do it, and they laughed. So guess what? I packed my bag, and I left the very next morning!"),
 usa_liz=(.6*g('af_sarah')+.4*g('af_aoede'),.98,"Oh, no, no, no. You can't be serious! I have guests coming for dinner tonight. And I have nothing to wear! Well, all right. I suppose I'd better go and pack, then."),
 verne=(.7*g('bm_george')+.3*g('bm_fable'),.95,"Ah, my dear friend, welcome, welcome! Come in, sit down by the fire. You must tell me everything about your wonderful journey! I promise you, I will be very, very impressed."),
 sailor=(.6*g('am_fenrir')+.4*g('am_echo'),1.0,"Listen to me, captain! I've been on this ocean for thirty years, and I have never seen a storm like this one. Something on this boat is bad luck, and I know exactly what it is!"))
for n,(s,sp,x) in V.items():
    a,sr=k.create(x,voice=s,speed=sp,lang='en-us'); sf.write(n+'.wav',a,sr); print(n,len(a)/sr)
del k
import cb_turbo
T=None
L=dict(usa_nellie=["Fine. Send the man. I'll start the same day, for some other paper. And I'll beat him.","I can leave this minute!"],usa_liz=["But, I have dinner guests!"],verne=["Do it in seventy-nine days, and I will applaud, with both hands!"],sailor=["It's the monkey!"])
for n in V:
    if T is None: T=cb_turbo.Turbo(n+'.wav')
    else:
        import onnxruntime as ort; from scipy import signal
        a,sr=sf.read(n+'.wav'); c=ort.InferenceSession('/home/claude/ink/models/cbturbo/speech_encoder.onnx').run(None,{'audio_values':a.astype(np.float32)[None]}); np.savez_compressed(n+'.cbcond.npz',cond_emb=c[0],prompt_token=c[1],spk=c[2],feat=c[3]); z=np.load(n+'.cbcond.npz'); T.cond=[z[q] for q in('cond_emb','prompt_token','spk','feat')]
    for i,x in enumerate(L[n]): sf.write(f't_{n}{i}.wav',T.say(x),24000)
from faster_whisper import WhisperModel
