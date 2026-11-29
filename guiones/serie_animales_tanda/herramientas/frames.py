import sys, os, json, re, urllib.request, urllib.parse, time
from PIL import Image, ImageFilter, ImageOps
from cs import api, UA
W,H=1080,1920
def meta(title):
    r=api(action='query',titles=title,prop='imageinfo',iiprop='extmetadata|size|url|mime',iiextmetadatafilter='LicenseShortName|Artist|Credit|LicenseUrl|ImageDescription|DateTimeOriginal',iiurlwidth=2000)
    p=list(r['query']['pages'].values())[0]
    if 'imageinfo' not in p: raise SystemExit('MISSING '+title)
    ii=p['imageinfo'][0]; m=ii['extmetadata']
    g=lambda k: re.sub(r'\s+',' ',re.sub('<[^>]+>','',m.get(k,{}).get('value',''))).strip()
    url=ii.get('thumburl') or ii['url']
    if ii['width']<=2000: url=ii['url']
    return dict(file=title,w=ii['width'],h=ii['height'],url=url,page='https://commons.wikimedia.org/wiki/'+urllib.parse.quote(title.replace(' ','_')),
                lic=g('LicenseShortName'),artist=g('Artist'),licurl=g('LicenseUrl'),mime=ii['mime'])
def fetch(url,dst):
    if os.path.exists(dst) and os.path.getsize(dst)>1000: return
    for k in range(5):
        try:
            req=urllib.request.Request(url,headers=UA)
            open(dst,'wb').write(urllib.request.urlopen(req,timeout=60).read()); return
        except Exception as e:
            print('retry',k,e); time.sleep(3*(k+1))
    raise SystemExit('fetch failed '+url)
def compose(src,dst):
    im=Image.open(src); im=ImageOps.exif_transpose(im).convert('RGB')
    w,h=im.size
    # fondo desenfocado
    bg=ImageOps.fit(im,(W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
    bg=Image.eval(bg,lambda v:int(v*0.55))
    sc=W/w; nh=int(h*sc)
    if nh>=1500:   # casi vertical: cubrir
        out=ImageOps.fit(im,(W,H),Image.LANCZOS,centering=(0.5,0.4))
    else:
        fg=im.resize((W,nh),Image.LANCZOS)
        out=bg.copy(); out.paste(fg,(0,(H-nh)//2))
    out.save(dst,quality=92)
if __name__=='__main__':
    import spec
    os.makedirs('raw',exist_ok=True)
    for p in spec.P:
        d=f'build/{p["slug"]}'; os.makedirs(d+'/raw',exist_ok=True); os.makedirs(d+'/frames',exist_ok=True)
        cred={}
        for i,s in enumerate(p['scenes'],1):
            mt=meta(s['img']); ext='.png' if 'png' in mt['mime'] else '.jpg'
            raw=f'{d}/raw/scene_{i:03d}{ext}'; fetch(mt['url'],raw)
            compose(raw,f'{d}/frames/scene_{i:03d}.jpg'); mt['raw']=raw; cred[f'scene_{i:03d}']=mt
            print(p['slug'],i,mt['file'],mt['w'],mt['h'],mt['lic'],'|',mt['artist'][:40], flush=True)
        json.dump(cred,open(d+'/creditos.json','w'),ensure_ascii=False,indent=1)
