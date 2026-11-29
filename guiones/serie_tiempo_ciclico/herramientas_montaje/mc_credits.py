#!/usr/bin/env python3
"""Envoltorio de scripts/montar_capsula.py (sin modificarlo): añade en el ASS una línea de crédito de imagen por escena
(zona 1390-1470 px, bajo el subtítulo y fuera del 20 % inferior). Uso: mc_credits.py storyboard.json -o out.mp4"""
import sys, os, json, re
sys.path.insert(0, '/workspace/capcot_main/scripts')
import montar_capsula as mc
sb = json.load(open(sys.argv[1], encoding='utf-8')); EN = sb.get('language', '').startswith('en')
durs = []
_esc = mc.escena_video
def esc(png, seconds, *a, **k):
    durs.append(seconds); return _esc(png, seconds, *a, **k)
mc.escena_video = esc
def credit(sc):
    c = re.sub(r'\s*https?://\S+', '', sc['image_credit']).strip()
    return ('Image: ' if EN else 'Imagen: ') + c
def ass_ok(txt):  # escapes ASS
    return txt.replace('\\', '').replace('{', '(').replace('}', ')')
_ass = mc.ass_from_srt
def ass(srt_txt, out_ass):
    _ass(srt_txt, out_ass); s = open(out_ass, encoding='utf-8').read()
    s = s.replace('\n\n[Events]', "\nStyle: Cred,DejaVu Sans,30,&H00E0E0E0,&H00E0E0E0,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,3,1,2,70,150,450,1\n\n[Events]")
    t = 0.0; ev = []
    f = lambda x: f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
    for sc, d in zip(sb['scenes'], durs):
        ev.append(f"Dialogue: 0,{f(t+0.4)},{f(t+d-0.2)},Cred,,0,0,0,,{ass_ok(credit(sc))}"); t += d
    open(out_ass, 'w', encoding='utf-8').write(s.rstrip('\n') + '\n' + '\n'.join(ev) + '\n')
mc.ass_from_srt = ass
def cortinilla_fit(sbx, out_png):
    """Misma tarjeta que mc.cortinilla pero reduce la tipografía hasta que todo quede sobre el 80 % de la altura (zona segura inferior)."""
    from PIL import Image, ImageDraw, ImageFont
    c = sbx['cortinilla_fuentes']; W, H = mc.W, mc.H
    for k in (1.0, .92, .85, .78, .72, .66):
        img = Image.new('RGB', (W, H), tuple(c.get('bg_rgb', [18, 16, 14]))); d = ImageDraw.Draw(img)
        ft, fs, fn, fg = ImageFont.truetype(mc.FONT, int(64 * k)), ImageFont.truetype(mc.FONT_R, int(40 * k)), ImageFont.truetype(mc.FONT_R, int(34 * k)), ImageFont.truetype(mc.FONT, int(46 * k))
        x0, maxw, y = int(W * .08), int(W * .77), int(H * .12)
        d.text((x0, y), c.get('titulo', 'Fuentes'), font=ft, fill=(240, 200, 120)); y += int(120 * k)
        for so in sbx['sources']:
            for ln in mc.wrap(d, so['cita_corta'], fs, maxw): d.text((x0, y), ln, font=fs, fill=(235, 235, 235)); y += int(52 * k)
            ref = so.get('ref_display') or so.get('url', '')
            for ln in mc.wrap(d, ref, fn, maxw): d.text((x0, y), ln, font=fn, fill=(160, 190, 230)); y += int(46 * k)
            y += int(40 * k)
        for ln in mc.wrap(d, c.get('aviso', ''), fn, maxw): d.text((x0, y + 20), ln, font=fn, fill=(170, 170, 170)); y += int(46 * k)
        f = c.get('firma') or f"{sbx['canal']['nombre']} · {sbx['canal']['handle']}"; y += int(70 * k)
        for ln in f.split(' · '): d.text((x0, y), ln, font=fg, fill=(240, 200, 120)); y += int(62 * k)
        if y <= H * .80: break
    print(f'cortinilla: escala tipografía {k}, y final {y} (límite {int(H*.80)})', file=sys.stderr)
    img.save(out_png)
mc.cortinilla = cortinilla_fit
if __name__ == '__main__': mc.main()
