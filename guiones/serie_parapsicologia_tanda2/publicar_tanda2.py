#!/usr/bin/env python3
"""Sube a YouTube (privado + publishAt) las cápsulas ya montadas de la tanda 2. SOLO YouTube (no TikTok/Facebook).
Token: ~/.capcot/token.json (vía scripts/publicar.py). Uso: python3 publicar_tanda2.py <n> [<n> ...] [--dry]
Verifica antes de cada subida que el slot (misma hora CDMX) siga libre; si está ocupado NO sube y lo reporta.
Si se agota la cuota se detiene: las que falten quedan montadas en disco (/workspace/entregas/serie_parapsicologia_tanda2/)."""
import json, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts")); sys.path.insert(0, str(HERE))
from data_tanda2 import C, CALENDARIO
from publicar import yt_cliente, yt_set_thumbnail
ENT = Path("/workspace/entregas/serie_parapsicologia_tanda2"); REG = ROOT / "data" / "serie_parapsicologia_tanda2_publicaciones.json"
CANAL_ID = "UCU2ZI-6pBJEr9aSFsF6bxLw"; TZ = timezone(timedelta(hours=-6))

def ocupados(yt):
    up = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    vids, tok = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, **({"pageToken": tok} if tok else {})).execute()
        vids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
        if not tok: break
    occ = {}
    for i in range(0, len(vids), 50):
        for v in yt.videos().list(part="status,snippet", id=",".join(vids[i:i + 50])).execute()["items"]:
            pa = v["status"].get("publishAt")
            if pa: occ[datetime.fromisoformat(pa.replace("Z", "+00:00")).astimezone(TZ).strftime("%Y-%m-%d %H:%M")] = (v["id"], v["snippet"]["title"])
    return occ

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; dry = "--dry" in sys.argv
    from googleapiclient.http import MediaFileUpload
    from googleapiclient.errors import HttpError
    yt = yt_cliente()
    mine = [c["id"] for c in yt.channels().list(part="id", mine=True).execute().get("items", [])]
    if CANAL_ID not in mine: sys.exit(f"token no es del canal {CANAL_ID}: {mine}")
    reg = json.load(open(REG)) if REG.exists() else []
    hechos = {r["n"] for r in reg}
    for n in [int(a) for a in args]:
        c = C[n]; slug = c["slug"]; ent = ENT / slug
        if n in hechos: print(n, "ya registrada, salto"); continue
        md = json.load(open(ent / "metadata.json")); mont = json.load(open(ent / "montaje.json"))
        fecha, hora = CALENDARIO[n]; dt = datetime.fromisoformat(f"{fecha}T{hora}:00-06:00")
        pub = dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        assert len(md["titulo"]) <= 100 and len(md["descripcion"]) <= 5000 and len(",".join(md["tags"])) <= 450, "metadata fuera de límites"
        occ = ocupados(yt)
        choque = [(k, v) for k, v in occ.items() if k[:13] == dt.strftime("%Y-%m-%d %H")]
        if choque: print(n, slug, "SLOT OCUPADO", choque, "→ NO subo"); continue
        print(n, slug, dt.strftime("%Y-%m-%d %H:%M CDMX"), pub, f"{mont['duracion']}s", "(dry)" if dry else "")
        if dry: continue
        body = {"snippet": {"title": md["titulo"], "description": md["descripcion"], "tags": md["tags"], "categoryId": "27", "defaultLanguage": "es", "defaultAudioLanguage": "es"},
                "status": {"privacyStatus": "private", "publishAt": pub, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
        try:
            v = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(mont["mp4"], resumable=True)).execute()
        except HttpError as e:
            print(n, "ERROR insert", e.resp.status, e.content.decode(errors="replace")[:400])
            if "quota" in e.content.decode(errors="replace").lower() or e.resp.status == 403: print("CUOTA/permiso: me detengo; el resto queda en disco"); break
            continue
        vid = v["id"]; th = yt_set_thumbnail(yt, vid, str(ent / "portada.jpg")); time.sleep(5)
        chk = yt.videos().list(part="snippet,status", id=vid).execute()["items"][0]
        res = {"n": n, "slug": slug, "titulo": md["titulo"], "videoId": vid, "publishAt_utc": pub, "publishAt_cdmx": dt.strftime("%Y-%m-%d %H:%M"),
               "duracion_s": mont["duracion"], "mp4": mont["mp4"], "privacy": chk["status"]["privacyStatus"], "publishAt_api": chk["status"].get("publishAt"),
               "containsSyntheticMedia": chk["status"].get("containsSyntheticMedia"), "thumb_set": th.get("ok"), "thumb_keys": list(chk["snippet"]["thumbnails"].keys())}
        json.dump(res, open(ent / "resultado.json", "w"), ensure_ascii=False, indent=1)
        reg = [r for r in reg if r["n"] != n] + [res]; reg.sort(key=lambda r: r["n"])
        json.dump(reg, open(REG, "w"), ensure_ascii=False, indent=1)
        print("OK", vid, json.dumps(res, ensure_ascii=False)[:300])
main()
