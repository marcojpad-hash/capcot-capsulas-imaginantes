#!/usr/bin/env python3
"""Serie Tiempo cíclico: storyboards de montaje (ES/EN) + render EN (Kokoro am_adam) + paquete de entrega.
Uso: montaje_tc.py sb | es <n> | en <n> | pack <n> es|en     (n = 1..5)"""
import json, os, re, sys, subprocess, shutil, tempfile, copy
R = '/workspace/capcot_main'; P = R + '/proyectos'
PROJ = {1: '2026-12-07_pagano-aldeano', 2: '2026-12-09_eliade-ano-nuevo-crea-mundo', 3: '2026-12-10_baldr-muerdago-frazer', 4: '2026-12-12_lang-mitos-sol', 5: '2026-12-08_orfismo-rueda-nacimientos'}
SLUG = {1: 'cap1_paganus', 2: 'cap2_eliade', 3: 'cap3_frazer_baldr', 4: 'cap4_lang', 5: 'cap5_bernabe_orfismo'}
FECHA = {1: '2026-12-09', 2: '2026-12-10', 3: '2026-12-11', 4: '2026-12-13', 5: '2026-12-14'}
ESTILO = {'size': 96, 'caja_rgb': [205, 25, 25], 'texto_rgb': [255, 222, 0], 'subrayado_rgb': [255, 222, 0]}
MES = {'ene': 'Jan', 'feb': 'Feb', 'mar': 'Mar', 'abr': 'Apr', 'may': 'May', 'jun': 'Jun', 'jul': 'Jul', 'ago': 'Aug', 'sep': 'Sep', 'oct': 'Oct', 'nov': 'Nov', 'dic': 'Dec'}
def cita_en(t):
    for k, v in MES.items(): t = re.sub(r'-%s-' % k, '-%s-' % v, t)
    t = re.sub(r'(\d+)-(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)-(\d{4})', r'\2 \1, \3', t)
    for a, b in [('en línea', 'online'), ('cap. ', 'ch. '), ('París', 'Paris'), ('Londres', 'London'), ('Berlín', 'Berlin'), ('trad. inglesa', 'English transl.'), ('reed.', 'repr.'), ('Prefacio a la edición Torchbook y', 'Torchbook preface and'), ('eds.', 'eds.'),
                 ('(1.ª ed. 1890; 3.ª ed. 1906-1915; ed. abreviada 1922)', '(1st ed. 1890; 3rd ed. 1906-1915; abridged ed. 1922)'), ('Plinio el Viejo', 'Pliny the Elder'), ('Edda en prosa', 'Prose Edda'), ('Edda poética', 'Poetic Edda'), ('estrofas', 'stanzas'),
                 ('manuscrito Codex Regius, siglo XIII', 'Codex Regius manuscript, 13th c.'), ('(índice y capítulos I-V en Wikisource)', '(index and chapters I-V on Wikisource)'), ('Resumen del debate:', 'Summary of the debate:'), ('y Britannica', 'and Britannica'),
                 ('reimpresa como apéndice de', 'reprinted as an appendix to'), ('Explicación en', 'Explained at'), ('diciembre 2026', 'December 2026'), ('martes', 'Tuesday'), ('texto de la tablilla A1 de Turios; edición Bernabé 2004-2007', 'text of tablet A1 from Thurii; Bernabé edition 2004-2007'),
                 ('reseña de', 'review of'), ('Bernabé y Jiménez', 'Bernabé and Jiménez'), ('Alberto Bernabé y Ana', 'Alberto Bernabé and Ana'), ('Instrucciones para el más allá: las laminillas órficas de oro', 'Instrucciones para el más allá: las laminillas órficas de oro'), ('ed. inglesa', 'English ed.'),
                 ('texto griego', 'Greek text'), ('muy libre', 'very free'), ('a. C.', 'BC'), ('Entrevista a', 'Interview with'), ('Olímpica', 'Olympian'), ('y fr. 230', 'and fr. 230'), ('fr. 229 (Proclo', 'fr. 229 (Proclus'), ('Simplicio', 'Simplicius'), ('Píndaro', 'Pindar'), ('Harvard Divinity School, Multifaith Calendar', 'Harvard Divinity School, Multifaith Calendar')]:
        t = t.replace(a, b)
    return t
TARJETA = {  # texto compacto para la tarjeta final (la cita completa sigue en storyboard.json, descripción y metadata)
 2: {'SRC-001': ("Mircea Eliade, Le mythe de l'éternel retour, Gallimard, 1949 (trad. inglesa: The Myth of the Eternal Return, 1954), cap. 2.", "Mircea Eliade, Le mythe de l'éternel retour, Gallimard, 1949 (English: The Myth of the Eternal Return, 1954), ch. 2."),
     'SRC-002': ("Livius.org, «Akitu Festival».", "Livius.org, «Akitu Festival»."),
     'SRC-003': ("Haubold, Helle, Jiménez y Wisnom (eds.), Enuma Elish: The Babylonian Epic of Creation, Oxford (ORA).", "Haubold, Helle, Jiménez and Wisnom (eds.), Enuma Elish: The Babylonian Epic of Creation, Oxford (ORA)."),
     'SRC-004': ("USCCB, «What is Advent?» (2026).", "USCCB, «What is Advent?» (2026).")},
 3: {'SRC-001': ("Snorri Sturluson, Edda en prosa, Gylfaginning 49 (trad. inglesa Brodeur, 1916).", "Snorri Sturluson, Prose Edda, Gylfaginning 49 (English transl. Brodeur, 1916)."),
     'SRC-002': ("Plinio el Viejo, Naturalis historia 16.95 (16.249).", "Pliny the Elder, Naturalis historia 16.95 (16.249)."),
     'SRC-003': ("James G. Frazer, The Golden Bough (1890; 3.ª ed. 1906-1915), cap. 65 «Balder and the Mistletoe».", "James G. Frazer, The Golden Bough (1890; 3rd ed. 1906-1915), ch. 65 «Balder and the Mistletoe»."),
     'SRC-004': ("Edda poética, Völuspá, estrofas 59-62 (trad. Bellows, 1923); Codex Regius, siglo XIII.", "Poetic Edda, Völuspá, stanzas 59-62 (transl. Bellows, 1923); Codex Regius, 13th c.")},
 4: {'SRC-001': ("NASA Science, «Geminids Meteor Shower» (2026); International Meteor Organization, calendario 2026/2027.", "NASA Science, «Geminids Meteor Shower» (2026); International Meteor Organization, 2026/2027 calendar."),
     'SRC-002': ("Andrew Lang, Myth, Ritual and Religion, 2 vols., Longmans, Green, Londres, 1887.", "Andrew Lang, Myth, Ritual and Religion, 2 vols., Longmans, Green, London, 1887."),
     'SRC-003': ("Cambridge Core (European Journal of Sociology), «Some third thoughts on Max Müller and solar mythology»; Britannica, «Andrew Lang».", "Cambridge Core (European Journal of Sociology), «Some third thoughts on Max Müller and solar mythology»; Britannica, «Andrew Lang»."),
     'SRC-004': ("R. F. Littledale, «The Oxford Solar Myth», Kottabos (1870).", "R. F. Littledale, «The Oxford Solar Myth», Kottabos (1870).")},
 5: {'SRC-001': ("Harvard Divinity School, Multifaith Calendar (dic. 2026): Bodhi Day, martes 8-dic-2026.", "Harvard Divinity School, Multifaith Calendar (Dec 2026): Bodhi Day, Tuesday, Dec 8, 2026."),
     'SRC-002': ("Radcliffe G. Edmonds III (ed.), The «Orphic» Gold Tablets and Greek Religion, Cambridge University Press, 2011, cap. 1.", "Radcliffe G. Edmonds III (ed.), The «Orphic» Gold Tablets and Greek Religion, Cambridge University Press, 2011, ch. 1."),
     'SRC-003': ("R. G. Edmonds III, reseña de Bernabé y Jiménez San Cristóbal, Bryn Mawr Classical Review, 2008.", "R. G. Edmonds III, review of Bernabé and Jiménez San Cristóbal, Bryn Mawr Classical Review, 2008."),
     'SRC-004': ("Bernabé y Jiménez San Cristóbal, Instrucciones para el más allá, Ediciones Clásicas, 2001 (ed. inglesa: Brill, 2008).", "Bernabé and Jiménez San Cristóbal, Instrucciones para el más allá, Ediciones Clásicas, 2001 (English ed.: Brill, 2008).")},
}
def load(n): return json.load(open(f'{P}/{PROJ[n]}/storyboard.json', encoding='utf-8'))
def sb_montaje(n, en):
    d = load(n); d = copy.deepcopy(d)
    vis = d['cortinilla_fuentes'].get('source_ids_visibles') or [s['id'] for s in d['sources']]
    d['sources_all'] = d['sources']; d['sources'] = [s for s in d['sources'] if s['id'] in vis]
    for x in d['sources']:
        if n in TARJETA and x['id'] in TARJETA[n]: x['cita_corta'] = TARJETA[n][x['id']][1 if en else 0]
    d['titulo_estilo'] = ESTILO
    d['titulo'] = d['portada_texto_en'] if en else d['portada_texto']
    for sc in d['scenes']:
        sc['sfx'] = ['silencio']   # solo cama musical (pulso); sin ambiente
        if en:
            sc['narration'] = sc['narration_en']; sc['on_screen_text'] = sc.get('on_screen_text_en', sc['on_screen_text'])
    d['scenes'][-1].setdefault('arc', 'reflexion_o_pregunta')
    c = d['cortinilla_fuentes']; c['duration_seconds'] = 6
    if en:
        d['project_id'] += '_en'; d['title'] = d['title_en']; d['language'] = 'en-US'
        for s in d['sources']:
            if not (n in TARJETA and s['id'] in TARJETA[n]): s['cita_corta'] = cita_en(s['cita_corta'])
        c.update({'titulo': 'Sources', 'aviso': 'Public-domain or freely licensed images (Wikimedia Commons). Synthetic voice (AI / IA). Synthesized audio.', 'firma': 'Datos y ociosidades · @datosyociosidadesEN'})
        d['voice'] = {'engine': 'kokoro-onnx', 'voice_id': 'am_adam', 'lang': 'en-us', 'speed': None, 'pad_seconds': 0.35, 'modo_pausas': 'continuo'}
        d['export']['filename'] = 'capsula_en.mp4'
    else:
        c['aviso'] = 'Imágenes de dominio público o con licencia libre (Wikimedia Commons). Voz sintética (IA). Audio sintetizado.'
    return d
def write_sb(n):
    for en in (False, True):
        d = sb_montaje(n, en); fn = f"{P}/{PROJ[n]}/storyboard_montaje{'_en' if en else ''}.json"
        json.dump(d, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())
def render_es(n):
    out = f'{P}/{PROJ[n]}'; write_sb(n); mp4 = f'{out}/capsula.mp4'
    r = subprocess.run(['python3', '/workspace/serie_tc_work/mc_credits.py', f'{out}/storyboard_montaje.json', '-o', mp4], capture_output=True, text=True)
    open(f'{out}/render_es.log', 'w').write(r.stdout + r.stderr); print(r.stdout[-700:], r.stderr[-900:], flush=True)
    if r.returncode: sys.exit('render ES falló')
    return mp4
def pack(n, lang):
    en = lang == 'en'; src = f'{P}/{PROJ[n]}'; m = json.load(open(f'{src}/metadata.json', encoding='utf-8')); d = load(n)
    dst = f'/workspace/entregas/tiempo_ciclico/{SLUG[n]}_{lang}'; os.makedirs(dst, exist_ok=True)
    mp4s = f'{src}/capsula_en.mp4' if en else f'{src}/capsula.mp4'; mp4d = f'{dst}/{SLUG[n]}_{lang}.mp4'; shutil.copy(mp4s, mp4d)
    th = f'{dst}/{SLUG[n]}_{lang}_miniatura.jpg'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', mp4d, '-frames:v', '1', '-q:v', '2', '-vf', 'scale=1080:1920', th], check=True)
    for ext in ('srt', 'ass'):
        f = mp4s[:-4] + '.' + ext
        if os.path.exists(f): shutil.copy(f, f'{dst}/{SLUG[n]}_{lang}.{ext}')
    voz = {'motor': 'edge-tts', 'voz': 'es-MX-JorgeNeural', 'rate': '+7%', 'pitch': '-2Hz'}
    if en:
        vj = json.load(open(mp4s[:-4] + '_voz.json')); voz = {'motor': 'Kokoro (kokoro-onnx v1.0, local)', 'voz': 'am_adam', 'lang': 'en-us', 'speed': vj['speed']}
    sb = json.load(open(f"{src}/storyboard_montaje{'_en' if en else ''}.json", encoding='utf-8'))
    creditos = [re.sub(r'\s*https?://\S+$', '', sc['image_credit']).strip() + ' ' + (re.search(r'https?://\S+$', sc['image_credit']) or [''])[0] for sc in sb['scenes']]
    meta = {'serie': 'Tiempo cíclico' if not en else 'Cyclical Time', 'capitulo': n, 'idioma': lang,
            'canal': {'nombre': 'Datos y ociosidades' + (' (EN)' if en else ''), 'handle': '@datosyociosidadesEN' if en else '@datosyociosidades'},
            'titulo': m['titulo_en'] if en else m['titulo'], 'descripcion': m['descripcion_en'] if en else m['descripcion'],
            'hashtags_youtube': m['hashtags_en'] if en else m['hashtags'], 'hashtags_tiktok': m['tiktok_hashtags_en'] if en else m['tiktok_hashtags'],
            'tiktok_caption': m['tiktok_caption_en'] if en else m['tiktok_caption'], 'tags_youtube': m['tags_en'] if en else m['tags'],
            'publishAt': f'{FECHA[n]}T12:00:00-06:00', 'publishAt_utc': f'{FECHA[n]}T18:00:00Z', 'privacyStatus': 'private', 'estado': 'MONTADO — pendiente de revisión de Pecas; NO subido a YouTube/TikTok/Facebook',
            'contenido_sintetico': True, 'rotulo_ia': 'Voz sintética (IA); las imágenes NO son IA (Wikimedia Commons). Tarjeta final y descripción lo indican.' if not en else 'Synthetic voice (AI); images are NOT AI (Wikimedia Commons). Closing card and description say so.',
            'archivos': {'video': os.path.basename(mp4d), 'miniatura': os.path.basename(th)},
            'duracion_s': round(dur(mp4d), 2), 'voz': voz, 'cama_sonora': {'tipo': 'sintetico:pulso', 'bpm': 92, 'musica_lufs': -27, 'ambiente': 'silencio (solo cama musical)', 'origen': 'síntesis propia, scripts/cama_sonora.py'},
            'portada': {'texto': d['portada_texto_en'] if en else d['portada_texto'], 'estilo': 'mayúsculas, texto amarillo sobre caja roja, subrayado amarillo; primer fotograma = miniatura'},
            'creditos_imagenes': creditos}
    json.dump(meta, open(f'{dst}/metadata.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(f'{dst}/imagenes_creditos.md', 'w', encoding='utf-8').write('# Créditos de imágenes\n\n' + '\n'.join(f'{i+1}. {c}' for i, c in enumerate(creditos)) + '\n')
    return dst, meta['duracion_s'], os.path.getsize(th)
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'sb': [write_sb(n) for n in PROJ]
    elif c == 'pack': print(pack(int(sys.argv[2]), sys.argv[3]))
    elif c == 'es': render_es(int(sys.argv[2]))
    elif c == 'en':
        n = int(sys.argv[2]); out = f'{P}/{PROJ[n]}'; write_sb(n); mp4 = f'{out}/capsula_en.mp4'
        r = subprocess.run(['/workspace/serie_tc_work/venv/bin/python', '/workspace/serie_tc_work/montar_en.py', f'{out}/storyboard_montaje_en.json', '-o', mp4, '--target', sys.argv[3] if len(sys.argv) > 3 else '88'], capture_output=True, text=True)
        open(f'{out}/render_en.log', 'w').write(r.stdout + r.stderr); print(r.stdout[-900:], r.stderr[-900:], flush=True)
        if r.returncode: sys.exit('render EN falló')
