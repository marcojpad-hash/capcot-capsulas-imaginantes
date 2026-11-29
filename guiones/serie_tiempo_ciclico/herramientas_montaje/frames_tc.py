#!/usr/bin/env python3
"""Descarga (Commons, con throttling) y prepara frames 1080x1920 (2160x3840) para la serie Tiempo cíclico."""
import json, os, sys, time, re, urllib.parse, urllib.request
from PIL import Image, ImageOps, ImageFilter, ImageEnhance
Image.MAX_IMAGE_PIXELS = None
R = '/workspace/capcot_main/proyectos'; RAW = '/workspace/serie_tc_work/raw'
UA = {'User-Agent': 'CAPCOT/1.0 (Datos y ociosidades; educational research; local production)'}
PROJ = ['2026-12-07_pagano-aldeano','2026-12-09_eliade-ano-nuevo-crea-mundo','2026-12-10_baldr-muerdago-frazer','2026-12-12_lang-mitos-sol','2026-12-08_orfismo-rueda-nacimientos']
W, H = 2160, 3840
FOCUS = {}
def get(url):
    for i in range(6):
        try:
            time.sleep(1.5 if i == 0 else 8 * i)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        except Exception as e:
            print('  retry', i, e, url[:90])
    raise SystemExit('fallo ' + url)
def info(title):
    p = {'action': 'query', 'format': 'json', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|size|mime', 'iiurlwidth': 2400}
    r = json.loads(get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)))
    ii = list(r['query']['pages'].values())[0]['imageinfo'][0]
    return ii.get('thumburl') or ii['url'], ii['width'], ii['height']
def fetch(title):
    fn = os.path.join(RAW, re.sub(r'[^A-Za-z0-9._-]+', '_', title[5:])[:120] + '.jpg')
    if os.path.exists(fn) and os.path.getsize(fn) > 8000: return fn
    url, w, h = info(title)
    open(fn + '.part', 'wb').write(get(url)); os.replace(fn + '.part', fn)
    print('descargado', title, w, h); return fn
def prep(src, dst, fx=.5, fy=.5):
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB'); w, h = im.size; ar = w / h
    if ar <= 0.85 and min(w, h * W / H) >= 600:   # vertical o casi: recorte 9:16 con punto de interés
        t = W / H
        if ar > t: nw = int(h * t); l = int(max(0, min(w - nw, fx * w - nw / 2))); im = im.crop((l, 0, l + nw, h))
        else: nh = int(w / t); tp = int(max(0, min(h - nh, fy * h - nh / 2))); im = im.crop((0, tp, w, tp + nh))
        im.resize((W, H), Image.LANCZOS).save(dst, quality=90)
    else:            # horizontal: obra completa sobre fondo desenfocado (no se pierde nada de la imagen)
        bg = im.copy(); r = max(W / bg.width, H / bg.height); bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1))
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(80))
        bg = ImageEnhance.Brightness(bg).enhance(0.5)
        r = min(W / im.width, 3.0); fg = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        if fg.height > 2900: r = 2900 / fg.height; fg = im.resize((int(im.width * r), 2900), Image.LANCZOS)
        y = int(H * 0.52 - fg.height / 2); bg.paste(fg, ((W - fg.width) // 2, y)); bg.save(dst, quality=90)
if __name__ == '__main__':
    only = sys.argv[1:] or PROJ
    for p in only:
        d = json.load(open(f'{R}/{p}/storyboard.json')); os.makedirs(f'{R}/{p}/frames', exist_ok=True)
        for sc in d['scenes']:
            t = sc['visual_description'].strip()
            raw = fetch(t); prep(raw, f"{R}/{p}/{sc['asset_filename']}", *FOCUS.get(t, (.5, .5)))
