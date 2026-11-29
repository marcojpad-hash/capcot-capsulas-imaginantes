import sys, json, re, difflib
from faster_whisper import WhisperModel
m = WhisperModel('base', device='cpu', compute_type='int8')
sys.path.insert(0,'/workspace/serie_tc_work'); import montaje_tc as t
for n in range(1,6):
    f=f'/workspace/entregas/tiempo_ciclico/{t.SLUG[n]}_en/{t.SLUG[n]}_en.mp4'
    import subprocess, numpy as np
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']); au=np.frombuffer(raw,np.float32)
    segs,_=m.transcribe(au,language='en'); heard=' '.join(s.text for s in segs)
    d=t.load(n); g=' '.join(s['narration_en'] for s in d['scenes'])
    nw=lambda x:re.sub(r"[^a-z0-9 ]"," ",x.lower().replace('’',"'")).split()
    a,b=nw(g),nw(heard); r=difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
    print(n,'ratio',round(r,3),len(a),len(b)); print('  ...',heard[-120:])
