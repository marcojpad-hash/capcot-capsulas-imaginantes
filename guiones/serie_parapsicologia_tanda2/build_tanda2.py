#!/usr/bin/env python3
"""Tanda 2 «Parapsicología»: arma proyecto (storyboard, frames 9:16, metadata) y monta con scripts/montar_capsula.py (sin modificarlo).
Uso: python3 build_tanda2.py <n|all> [--montar]"""
import json, os, sys, re, subprocess, shutil
from pathlib import Path
from PIL import Image, ImageOps
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from data_tanda2 import C, GUIONES, CALENDARIO
from split import sentences, group
ENTREGAS = Path("/workspace/entregas/serie_parapsicologia_tanda2")
CRED = json.load(open(HERE / "assets_origen" / "creditos.json", encoding="utf-8"))
W, H = 1080, 1920
VOICE = {"engine": "edge-tts", "voice_id": "es-MX-JorgeNeural", "rate": "+7%", "pitch": "-2Hz", "pad_seconds": 0.35, "modo_pausas": "continuo"}
CANAL = {"nombre": "Datos y ociosidades", "handle": "@datosyociosidades"}
AVISO = "Imágenes de dominio público o con licencia libre (Wikimedia Commons). Voz sintética. Audio sintetizado. Crédito: Marco Juárez."
TITULO_ESTILO = {"caja_rgb": [255, 214, 10], "texto_rgb": [20, 18, 16], "subrayado_rgb": [214, 31, 31], "size": 84}

def crop_916(src, dest, fx, fy):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB"); w, h = im.size; t = W / H
    if w / h > t:
        nw = int(h * t); left = int(max(0, min(w - nw, fx * w - nw / 2))); im = im.crop((left, 0, left + nw, h))
    else:
        nh = int(w / t); top = int(max(0, min(h - nh, fy * h - nh / 2))); im = im.crop((0, top, w, top + nh))
    im = im.resize((2160, 3840), Image.Resampling.LANCZOS); dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "JPEG", quality=90, optimize=True)

def parse_img(spec):
    if "@" in spec:
        k, p = spec.split("@"); fx, fy = [float(x) for x in p.split(",")]; return k, fx, fy
    return spec, None, None

def yt_hashtags(c):
    return c["tags"][:5] + ["#sabiasque", "#Shorts"]

def yt_title(t):
    t = re.sub(r"\s+#Shorts?\s*$", "", t.strip(), flags=re.I)
    return (t + " #Shorts") if len(t) + 8 <= 100 else t

def build(n):
    c = C[n]; fecha, hora = CALENDARIO[n]; slug = c["slug"]
    pid = f"{fecha}_tanda2-{slug}"; proj = ROOT / "proyectos" / pid; frames = proj / "frames"; frames.mkdir(parents=True, exist_ok=True)
    gs = group(sentences(GUIONES[n]))
    assert len(gs) == 7 and len(c["on"]) == 7 and len(c["img"]) == 7, (n, len(gs))
    scenes, lines = [], []
    for i, (txt, on, spec) in enumerate(zip(gs, c["on"], c["img"]), 1):
        k, fx, fy = parse_img(spec); cr = CRED[k]
        crop_916(cr["raw"], frames / f"scene_{i:03d}.jpg", fx if fx is not None else cr["fx"], fy if fy is not None else cr["fy"])
        if cr["linea"] not in lines: lines.append(cr["linea"])
        scenes.append({"id": f"scene_{i:03d}", "arc": "gancho" if i == 1 else ("cierre" if i == 7 else "desarrollo"), "duration_seconds": 11,
                       "narration": txt, "on_screen_text": on, "asset_filename": f"frames/scene_{i:03d}.jpg", "sfx": ["viento"],
                       "image_credit": cr["linea"], "visual_description": cr["title"]})
    srcs = [dict(id=f"SRC-{j:03d}", accessed="2026-11-28", supports=[], **s) for j, s in enumerate(c["src"], 1)]
    sb = {"project_id": pid, "serie": "Parapsicología (tanda 2)", "title": c["titulo"], "titulo": c["titulo"], "titulo_estilo": TITULO_ESTILO,
          "language": "es-MX", "aspect_ratio": "9:16", "target_duration_seconds": 88, "estilo_id": "commons_pd_cc",
          "estilo_visual": "imágenes de dominio público o licencia libre (Wikimedia Commons)", "proveedor_imagenes": "Wikimedia Commons",
          "parece_real": False, "voice": VOICE, "audio": {"music_asset": "sintetico:pulso", "cama_musical": "pulso", "music_bpm": 92, "music_lufs": -27, "ambiente_lufs": -30},
          "canal": CANAL, "sources": srcs, "scenes": scenes,
          "cortinilla_fuentes": {"duration_seconds": 6, "titulo": "Fuentes", "aviso": AVISO, "firma": "Datos y ociosidades · @datosyociosidades", "bg_rgb": [18, 16, 14]},
          "export": {"filename": "capsula.mp4", "resolution": "1080x1920", "fps": 30, "loudness_lufs": -14, "plano_seconds": 4.0},
          "estructura": "arco_narrativo", "hook_type": "afirmacion"}
    json.dump(sb, open(proj / "storyboard.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    (proj / "guion.md").write_text(f"# {c['titulo']}\n\n" + "\n\n".join(gs) + "\n", encoding="utf-8")
    # metadata YouTube
    hs = yt_hashtags(c); gancho = gs[0].split(". ")[0].rstrip(".") + "."
    fuentes = "\n".join(f"• {s['cita_corta']} {s['url']}" for s in c["src"])
    imgs = "\n".join(f"• {ln}" for ln in lines)
    desc = (f"{gancho}\n\n{c['titulo']}. Una cápsula de Datos y ociosidades (serie Parapsicología): datos verificados contados con fuentes.\n\n"
            f"Deslinde: {c['desl']}\n\nFuentes:\n{fuentes}\n\n"
            f"Imágenes (Wikimedia Commons, dominio público o licencia libre):\n{imgs}\n\n"
            f"Crédito: Marco Juárez · Voz sintética (es-MX-JorgeNeural) · audio sintetizado.\nSuscríbete: @datosyociosidades\n\n{' '.join(hs)}")
    md = {"titulo": yt_title(c["titulo"]).replace("<", "‹").replace(">", "›"), "descripcion": desc.replace("<", "‹").replace(">", "›"),
          "tags": [h.lstrip("#") for h in hs], "hashtags": hs, "contenido_sintetico": True, "privacyStatus": "private",
          "publish_cdmx": f"{fecha} {hora}", "canal": CANAL}
    json.dump(md, open(proj / "metadata.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ent = ENTREGAS / slug; ent.mkdir(parents=True, exist_ok=True)
    json.dump(md, open(ent / "metadata.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    (ent / "imagenes_creditos.md").write_text("\n".join(f"- {ln}" for ln in lines) + "\n", encoding="utf-8")
    return proj, ent, sum(len(g.split()) for g in gs)

def montar(n):
    proj, ent, pal = build(n); slug = C[n]["slug"]; out = ent / f"{slug}.mp4"
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "montar_capsula.py"), str(proj / "storyboard.json"), "-o", str(out)], capture_output=True, text=True, cwd=str(ROOT))
    (ent / "montaje.log").write_text(r.stdout + "\n" + r.stderr, encoding="utf-8")
    if r.returncode != 0 or not out.exists():
        print(n, slug, "ERROR montaje", r.returncode, r.stderr[-400:]); return None
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)]).decode())
    # portada = primer frame (skill entrega-de-cápsula-con-portada)
    cov = ent / "portada.jpg"
    subprocess.run(["ffmpeg", "-y", "-ss", "0.5", "-i", str(out), "-frames:v", "1", "-vf", "scale=1080:1920", "-q:v", "2", str(cov)], capture_output=True)
    for ext in ("srt", "ass"):
        p = out.with_suffix("." + ext)
    res = {"n": n, "slug": slug, "duracion": round(d, 2), "mp4": str(out), "palabras": pal, "portada": str(cov)}
    json.dump(res, open(ent / "montaje.json", "w"), ensure_ascii=False, indent=1)
    print(f"{n:2d} {slug}: {d:.1f}s", flush=True); return res

if __name__ == "__main__":
    sel = sorted(C) if sys.argv[1] == "all" else [int(sys.argv[1])]
    for n in sel:
        if "--montar" in sys.argv: montar(n)
        else: print(n, build(n)[2])
