import soundfile as sf, numpy as np, json
from pocketsphinx import Decoder
T="rome the year is forty one a man walks down to the harbor and he is not coming back they took his money they took his power and now they take his home his crime nobody can really say his sentence eight years on a barren rock called corsica so let me ask you something what does a man do when there is nothing left to take he picks up a pen and he writes to the one person who is hurting more than he is his mother he tells her that two things will go with him wherever he goes not the house not the title two things that no emperor has ever managed to exile"
x,sr=sf.read('n16.wav',dtype='int16'); d=Decoder(samprate=16000,loglevel='FATAL')
for w,p in (('corsica','K AO R S IH K AH'),):
    if d.lookup_word(w) is None: d.add_word(w,p,True)
miss=[w for w in set(T.split()) if d.lookup_word(w) is None]; print('faltam',miss)
d.set_align_text(T); d.start_utt(); d.process_raw(x.tobytes(),full_utt=True); d.end_utt()
out=[]
for s in d.seg():
    if s.word.startswith('<') or s.word.startswith('['): continue
    out.append((s.word.split('(')[0],round(s.start_frame/100,2),round(s.end_frame/100,2)))
json.dump(out,open('words.json','w')); print(len(out),len(T.split()))
print(' '.join(f"{w}@{a:.2f}-{b:.2f}" for w,a,b in out))
# pausas medidas no audio
y=x.astype(float)/32768; H=160; e=np.array([20*np.log10(np.sqrt((y[i:i+H]**2).mean())+1e-6) for i in range(0,len(y)-H,H)]); thr=np.percentile(e,90)-30; st=None; P=[]
for i,v in enumerate(e):
    if v<thr: st=i if st is None else st
    elif st is not None:
        if i-st>=22: P.append((st/100,i/100,round((i-st)/100,2)))
        st=None
print('pausas',P,'fim',len(y)/16000)
