#!/usr/bin/env python3
"""Montaje EN: mismo pipeline (scripts/montar_capsula.py) con la voz Kokoro am_adam (en-us) sustituyendo a edge-tts.
Uso: montar_en.py storyboard_montaje_en.json -o out.mp4 [--target 88]   (calibra speed en [0.85,1.05] para el objetivo)"""
import sys, os, re, json, asyncio, tempfile, subprocess
sys.path.insert(0, '/workspace/serie_tc_work')
import numpy as np, soundfile as sf
import mc_credits                      # aplica los parches de créditos (lee sys.argv[1])
import montar_capsula as mc
from kokoro_onnx import Kokoro
M = '/workspace/serie_tc_work/kokoro_models'
K = Kokoro(f'{M}/kokoro-v1.0.onnx', f'{M}/voices-v1.0.bin'); SR = 24000
STATE = {'speed': 1.0}; CACHE = {}
def phrase(fr, speed):
    k = (fr, round(speed, 4))
    if k not in CACHE:
        x, sr = K.create(fr, voice='am_adam', speed=speed, lang='en-us'); assert sr == SR
        a = np.abs(x); idx = np.where(a > 0.012)[0]
        CACHE[k] = x[max(idx[0] - int(0.03 * SR), 0): min(idx[-1] + int(0.08 * SR), len(x))] if len(idx) else x
    return CACHE[k]
def scene_audio(text, speed):
    frs = mc._frases(text); parts, spans, t = [], [], 0.0
    for i, fr in enumerate(frs):
        x = phrase(fr, speed); d = len(x) / SR
        fin = '…' if fr.endswith('...') else fr[-1]; gap = mc.PAUSAS.get(fin, 0.15) if i < len(frs) - 1 else 0.0
        parts += [x, np.zeros(int(gap * SR), dtype=np.float32)]; spans.append((fr, t, t + d)); t += d + gap
    return np.concatenate(parts).astype(np.float32), spans
def words_for(text, spans):
    toks = text.split(); out = []; pos = 0
    for fr, s, e in spans:
        n = len(fr.split()); ws = toks[pos:pos + n]; pos += n
        wt = [len(re.sub(r'\W', '', w)) + 2 for w in ws]; tot = sum(wt); c = s
        for w, q in zip(ws, wt):
            d = (e - s) * q / tot; out.append((c, c + d, w)); c += d
    return out
async def tts_k(text, voice, out_mp3, rate="", pitch=""):
    x, _ = None, None
    x, spans = scene_audio(text, STATE['speed'])
    tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, x, SR)
    mc.run(['ffmpeg', '-y', '-i', tmp, '-c:a', 'libmp3lame', '-q:a', '2', out_mp3]); os.remove(tmp)
    return words_for(text, spans)
def total_at(sb, speed, pad=0.35):
    t = 0.0
    for sc in sb['scenes']:
        x, _ = scene_audio(sc['narration'], speed); t += len(x) / SR + 0.25 + pad
    return t + float(sb['cortinilla_fuentes'].get('duration_seconds', 6))
def calibrate(sb, target):
    lo, hi = 0.85, 1.05; s = 1.0; tt = total_at(sb, s)
    for _ in range(4):
        speech = tt - 6 - 0.6 * len(sb['scenes'])
        s = float(np.clip(s * speech / max(speech + (target - tt), 1), lo, hi)); tt = total_at(sb, s)
        if abs(tt - target) < 0.6: break
    return s, tt
mc.tts = tts_k
if __name__ == '__main__':
    sb = json.load(open(sys.argv[1], encoding='utf-8'))
    target = float(sys.argv[sys.argv.index('--target') + 1]) if '--target' in sys.argv else 88.0
    if '--target' in sys.argv: i = sys.argv.index('--target'); del sys.argv[i:i + 2]
    s, tt = calibrate(sb, target); STATE['speed'] = s
    print(f'KOKORO am_adam en-us speed={s:.3f} duración estimada {tt:.1f}s (objetivo {target})', flush=True)
    mc.main()
    json.dump({'voz': 'Kokoro am_adam (en-us)', 'speed': round(s, 3), 'estimado_s': round(tt, 1)}, open(os.path.splitext(sys.argv[sys.argv.index('-o') + 1])[0] + '_voz.json', 'w'))
