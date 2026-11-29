import sys, os, json, re, shutil, copy
sys.path.insert(0,'/workspace/capcot_main/scripts')
import metadata as MD, spec
REPO='/workspace/capcot_main'
tama=json.load(open(REPO+'/proyectos/2026-11-23_animal-tama/storyboard.json'))
def nombre(f): return re.sub(r'\.(jpe?g|tiff?|png|JPE?G|JPG)$','',f.replace('File:','')).strip()
def build(p):
    slug=p['slug']; pid=f"{p['fecha']}_animal-{slug}"; d=f"{REPO}/proyectos/{pid}"
    os.makedirs(d+'/frames',exist_ok=True)
    cred=json.load(open(f'build/{slug}/creditos.json'))
    sc=[]; used=[]
    for i,s in enumerate(p['scenes'],1):
        k=f'scene_{i:03d}'; c=cred[k]
        shutil.copy(f'build/{slug}/frames/{k}.jpg', f'{d}/frames/{k}.jpg')
        art=c['artist'] or 'autor no indicado'
        sc.append(dict(id=k,arc=s['arc'],duration_seconds=10,narration=s['n'],on_screen_text="",asset_filename=f'frames/{k}.jpg',
            sfx=p['sfx'],source_ids=s['src'],image_credit=f"{nombre(c['file'])}. {art}, {c['lic']}. Wikimedia Commons: {c['page'].replace('%3A',':')}"))
        if s.get('capa'): sc[-1]['capa']=s['capa']
        for x in s['src']:
            if x not in used: used.append(x)
    srcs=[dict(id=x['id'],cita_corta=x['cita_corta'],url=x['url']) for x in p['sources'] if x['id'] in used]
    assert 1<=len(srcs)<=4,(slug,len(srcs))
    aud=copy.deepcopy(tama['audio']); aud['music_asset']='sintetico:'+p['cama']; aud['cama_musical']=p['cama']
    aviso=tama['cortinilla_fuentes']['aviso']
    if p.get('aviso_extra'): aviso=aviso+' '+p['aviso_extra']
    cort=dict(tama['cortinilla_fuentes']); cort['aviso']=aviso
    sb=dict(project_id=pid,serie="Animales (tanda 28-nov)",title=p['titulo'],titulo=p['portada'],language="es-MX",aspect_ratio="9:16",
        target_duration_seconds=88,estilo_id="foto_commons",estilo_visual=tama['estilo_visual'],proveedor_imagenes=tama['proveedor_imagenes'],
        parece_real=True,keywords=p['keywords'],titulo_estilo=tama['titulo_estilo'],voice=tama['voice'],audio=aud,canal=tama['canal'],
        sources=srcs,scenes=sc,cortinilla_fuentes=cort,export=tama['export'],estructura=p['estructura'],hook_type="animal_dato_del_dia")
    json.dump(sb,open(d+'/storyboard.json','w'),ensure_ascii=False,indent=1)
    # creditos_imagenes.json
    out={}
    for k,c in cred.items():
        out[k]=dict(file=c['file'],thumb=c['url'],w=c['w'],h=c['h'],artist=c['artist'],lic=c['lic'],page=c['page'].replace('%3A',':'),biblioteca="Wikimedia Commons")
    json.dump(out,open(d+'/creditos_imagenes.json','w'),ensure_ascii=False,indent=1)
    # guion.md
    g=[f"# {p['titulo']}\n",f"**Portada:** {p['portada']}  \n**Programada:** {p['fecha']} {p['hora']} (CDMX)  \n**Estructura/cama:** {p['estructura']} / {p['cama']}  \n**Gancho ({p['gancho_nivel']}):** {p['gancho']}\n"]
    for i,s in enumerate(p['scenes'],1): g.append(f"## Escena {i}\n{s['n']}\n\n_Imagen:_ {cred[f'scene_{i:03d}']['file']}\n")
    g.append("## Fuentes\n"+"\n".join(f"- {x['cita_corta']} {x['url']}" for x in srcs))
    open(d+'/guion.md','w',encoding='utf-8').write("\n".join(g))
    # metadata
    md=MD.construir(sb)
    md['hashtags']=p['hashtags']+['#sabiasque','#Shorts']; md['tags']=[h.lstrip('#') for h in md['hashtags']]
    md['tiktok_hashtags']=p['tt_tags']
    gancho=re.split(r'(?<=[.?!])\s',p['scenes'][0]['n'])[0]
    uniq=[]; 
    for k,c in cred.items():
        if c['file'] not in [u['file'] for u in uniq]: uniq.append(c)
    imgs="\n".join(f"• {nombre(c['file'])} — {c['artist'] or 'autor no indicado'}, {c['lic']} — Wikimedia Commons: {c['page'].replace('%3A',':')}" for c in uniq)
    fuentes="\n".join(f"• {s['cita_corta']} {s['url']}" for s in srcs)
    extra=("\n"+p['aviso_extra']) if p.get('aviso_extra') else ""
    desc=(f"{gancho}\n\n{p['titulo']}. Una cápsula de Datos y ociosidades: datos verificados contados como historia.\n\nFuentes:\n{fuentes}\n\n"
          f"Imágenes (dominio público o licencia libre):\n{imgs}{extra}\n\nGuion y producción: Marco Juárez.\nVoz sintética generada con IA · audio sintetizado.\n"
          f"Suscríbete: @datosyociosidades\n{MD.tiktok_linea()}\n\n{' '.join(md['hashtags'])}")
    md['descripcion']=desc
    md['titulo']=p['titulo']
    md['tiktok_caption']=gancho+' '+p['titulo']+'. '+' '.join(p['tt_tags'])
    md['publishAt']=pub_utc(p)
    md=MD.sanitizar_yt(md)
    err=MD.validar_yt(md); print(slug,'validar_yt',err,'|',md['titulo'],'|',md['publishAt'],'| sintetico',md['contenido_sintetico'])
    json.dump(md,open(d+'/metadata.json','w'),ensure_ascii=False,indent=1)
    return d
def pub_utc(p):
    import datetime
    y,m,dd=map(int,p['fecha'].split('-')); h,mi=map(int,p['hora'].split(':'))
    t=datetime.datetime(y,m,dd,h,mi)+datetime.timedelta(hours=6)
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')
if __name__=='__main__':
    only=sys.argv[1:]
    for p in spec.P:
        if only and p['slug'] not in only: continue
        print(build(p))
