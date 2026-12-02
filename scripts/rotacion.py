#!/usr/bin/env python3
"""Rotación anti 'contenido en serie' (YouTube: support.google.com/youtube/answer/1311392 y /2801973).
- estructura narrativa: nunca la misma dos veces seguidas
- cama musical: nunca la misma dos veces seguidas (y evita las 2 últimas)
- duración objetivo: variable por tema, 60-95 s, nunca <60
- límite DURO: 5 cápsulas por día (máx. 2 propias; externas hasta 5), autorizado por Mj el 2026-10-31; cada externa debe diferir en tema, estructura, estilo y música de las cápsulas propias del día
- hora de publicación variable por ventanas (America/Mexico_City)
Registro: data/rotacion.json (lista de {fecha, project_id, estructura, cama, duracion})."""
import datetime, hashlib, json, os, re, sys, zoneinfo
import registro_editorial
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LOG = os.path.join(R, "data", "rotacion.json")
ESTRUCTURAS = {
    "mito_vs_dato": "Abre con una creencia común (el mito) y la desmonta con el dato verificado; cierra con por qué importa.",
    "pregunta": "Abre con una pregunta concreta que el público se haría; responde paso a paso y cierra con la respuesta en una frase.",
    "historia": "Cuenta un caso o personaje histórico real con fecha y lugar; el dato científico aparece como giro de la historia.",
    "comparacion": "Compara dos cosas (antes/después, aquí/allá, A vs B) con cifras; cierra con la diferencia clave.",
    "sabias_que": "Encadena 3 datos sorprendentes y verificados sobre el tema, de menor a mayor impacto.",
}
CAMAS = ["pulso", "marimba", "pizzicato", "arpegio", "tambor", "circuito_neural"]
def log(): return json.load(open(LOG)) if os.path.exists(LOG) else []
def historial():
    rows = registro_editorial.registros()
    status = registro_editorial.estado_historial_principal()
    if status.get("estado") != "CARGADO":
        detail = "; ".join(status.get("errores") or []) or "fuentes principales no verificadas"
        raise RuntimeError(
            "Historial editorial principal incompleto; no se selecciona estructura, cama ni duración: "
            + detail
        )
    return rows
def _h(s): return int(hashlib.md5(s.encode()).hexdigest(), 16)
def elegir_estructura(tema="", evitar=()):
    u = [x.get("estructura") for x in historial() if x.get("estructura")]; ops = [e for e in ESTRUCTURAS if (not u or e != u[-1]) and e not in evitar]
    ops.sort(key=lambda e: (u[-4:].count(e), _h(tema + e) % 97)); return ops[0]
def elegir_cama(tema="", evitar=()):
    u = [x.get("cama") for x in historial() if x.get("cama")]; ops = [c for c in CAMAS if c not in u[-2:] and c not in evitar] or [c for c in CAMAS if (not u or c != u[-1]) and c not in evitar] or [c for c in CAMAS if c not in u[-2:]]
    return sorted(ops, key=lambda c: _h(tema + c) % 97)[0]
def duracion_objetivo(tema="", n_fuentes=2):
    """60-95 s según tema: más fuentes/complejidad -> más largo; varía respecto de la anterior."""
    base = 62 + min(n_fuentes, 4) * 6 + _h(tema) % 10; prev = [x.get("duracion") for x in historial() if x.get("duracion")][-1:] or [None]
    if prev[0] and abs(base - prev[0]) < 5: base += 7 if base < 85 else -7
    return max(62, min(95, base))
MAX_POR_DIA = 5  # total diario; autorizado por Mj 2026-10-31 (parrilla 5 slots/día)
MAX_ORIGEN = {"propia": 2, "externa": 5}  # externas = paquetes ChatGPT vía cola/; pueden llenar el día
TEMAS = os.path.join(R, "data", "temas_del_dia.json")
def temas_del_dia(fecha=None):
    f = fecha or registro_editorial.fecha_local_hoy()
    return registro_editorial.temas_dia(f)
def registrar_tema(fecha, tema, origen, project_id):
    """data/temas_del_dia.json: TODA fuente (propia o externa) lo consulta y escribe para no repetir tema el mismo día."""
    d = json.load(open(TEMAS)) if os.path.exists(TEMAS) else {}
    l = d.setdefault(fecha, [])
    if not any(x["project_id"] == project_id for x in l): l.append({"tema": (tema or "").lower(), "origen": origen, "project_id": project_id})
    json.dump(d, open(TEMAS, "w"), ensure_ascii=False, indent=1)
def tema_ocupado(fecha, tema, project_id=None):
    t = (tema or "").lower().strip()
    return any((x.get("tema") or "").lower() == t and x.get("project_id") != project_id for x in temas_del_dia(fecha)) or any((x.get("tema") or "").lower() == t and x.get("project_id") != project_id for x in hecha_hoy(fecha))
PUB = os.path.join(R, "data", "publicaciones.json")
# La política y la parrilla se consultan en main en modo solo lectura.
# 23:30 es slot fijo; ventanas de prueba y retiradas nunca se asignan aquí.
LEGACY_VENTANAS = {0: "manana", 1: "mediodia", 2: "tarde"}


def _ventanas_activas(fecha):
    policy = registro_editorial.politica_horaria(fecha)
    if policy.get("estado") != "CARGADA":
        return []
    ventanas = []
    for item in policy.get("ventanas_activas", []):
        start, end = item.get("inicio"), item.get("fin")
        try:
            h0, m0 = (int(part) for part in start.split(":"))
            h1, m1 = (int(part) for part in end.split(":"))
        except (AttributeError, TypeError, ValueError):
            continue
        if (h0, m0) >= (h1, m1):
            continue
        ventanas.append((item.get("id"), (h0, m0), (h1, m1)))
    return ventanas
def publicaciones(): return json.load(open(PUB)) if os.path.exists(PUB) else []

def _ventana_por_hora(hora, minuto, ventanas=None, fecha=None):
    """Devuelve el ID de una ventana activa publicada en main."""
    ventanas = ventanas if ventanas is not None else _ventanas_activas(
        fecha or registro_editorial.fecha_local_hoy()
    )
    minutos = hora * 60 + minuto
    for ventana_id, (h0, m0), (h1, m1) in ventanas:
        if h0 * 60 + m0 <= minutos < h1 * 60 + m1:
            return ventana_id
    return None

def _hora_de_registro(registro):
    """Extrae una hora CDMX de los campos locales o convierte publishAt UTC."""
    for campo in ("slot", "hora_local", "hora_cdmx", "hora"):
        valor = registro.get(campo)
        if isinstance(valor, str):
            m = re.search(r"(?<!\d)(\d{1,2}):([0-5]\d)(?!\d)", valor)
            if m:
                return int(m.group(1)), int(m.group(2))
    publicado = registro.get("publishAt_utc") or registro.get("publishAt")
    if isinstance(publicado, str):
        try:
            dt = datetime.datetime.fromisoformat(publicado.replace("Z", "+00:00"))
            dt = dt.astimezone(zoneinfo.ZoneInfo("America/Mexico_City"))
            return dt.hour, dt.minute
        except ValueError:
            pass
    return None

def _ventanas_usadas(fecha, ventanas=None, calendario=None):
    """Reconcilia publicaciones locales y slots de YouTube ya reservados en main."""
    ventanas = ventanas if ventanas is not None else _ventanas_activas(fecha)
    ids = {item[0] for item in ventanas}
    usadas = set()
    for registro in publicaciones():
        if registro.get("fecha") != fecha:
            continue
        raw = registro.get("ventana")
        ventana_id = None
        if isinstance(raw, int):
            ventana_id = LEGACY_VENTANAS.get(raw)
        elif isinstance(raw, str):
            valor = raw.strip().lower().replace("í", "i")
            if valor.isdigit():
                ventana_id = LEGACY_VENTANAS.get(int(valor))
            elif valor in ids:
                ventana_id = valor
        if ventana_id in ids:
            usadas.add(ventana_id)
            continue
        hm = _hora_de_registro(registro)
        if hm:
            ventana_id = _ventana_por_hora(*hm, ventanas=ventanas)
            if ventana_id:
                usadas.add(ventana_id)

    calendario = calendario if isinstance(calendario, dict) else registro_editorial.calendario_principal(fecha)
    if calendario.get("estado") == "CARGADO":
        for item in calendario.get("ocupaciones", []):
            hm = _hora_de_registro({"slot": item.get("slot_local")})
            if hm:
                ventana_id = _ventana_por_hora(*hm, ventanas=ventanas)
                if ventana_id:
                    usadas.add(ventana_id)
    return usadas
def hecha_hoy(fecha=None, calendario=None):
    """Vista reconciliada: memoria editorial local y parrilla YouTube de main."""
    f = fecha or registro_editorial.fecha_local_hoy()
    return registro_editorial.registros_dia(f, calendario=calendario)
def exigir_cupo(fecha=None, origen="propia", project_id=None):
    f = fecha or registro_editorial.fecha_local_hoy()
    calendario = registro_editorial.calendario_principal(f)
    if calendario.get("estado") != "CARGADO":
        raise SystemExit(
            "CALENDARIO_MAIN_NO_VERIFICADO: "
            + str(calendario.get("error") or calendario.get("estado"))
        )
    # Los borradores bloqueados siguen contando para anti-duplicación/rotación,
    # pero no consumen un slot editorial ni el cupo diario de cápsulas.
    h = [
        x for x in hecha_hoy(f, calendario=calendario)
        if x.get("project_id") != project_id and x.get("_source") != "bloqueado"
    ]
    if os.environ.get("CAPCOT_FORZAR_CUPO") == "1":
        print("AVISO: cupo diario forzado por orden explícita de Mj")
        return h
    desconocidos = sum(
        1 for x in h
        if x.get("_source") == "main_plan"
        or x.get("origen") not in {"propia", "externa"}
    )
    conocidos = sum(1 for x in h if x.get("origen") == origen)
    n = conocidos + desconocidos
    if len(h) >= MAX_POR_DIA:
        raise SystemExit(
            f"LÍMITE DURO: ya hay {len(h)} cápsulas el {f} "
            f"({', '.join(x['project_id'] for x in h)}). Máximo {MAX_POR_DIA} por día."
        )
    if n >= MAX_ORIGEN[origen]:
        raise SystemExit(
            f"LÍMITE DURO: ya hay {n} cápsulas '{origen}' el {f}. "
            f"Máximo {MAX_ORIGEN[origen]} {origen}(s) por día "
            f"(cupo: máx. 2 propias / 5 externas, {MAX_POR_DIA} total)."
        )
    return h
def diferencias_con_hoy(sb, fecha):
    """Errores si la cápsula repite tema/estructura/estilo/música de otra del mismo día."""
    e = []; tema = (sb.get("trend_source", {}).get("termino") or sb.get("title", "")).lower()
    for x in hecha_hoy(fecha):
        if x.get("project_id") == sb.get("project_id"): e.append("mismo project_id que otra del día"); continue
        if x.get("tema") and x["tema"].lower() == tema: e.append(f"tema repetido ({tema})")
        if x.get("estructura") == sb.get("estructura"): e.append(f"estructura repetida ({x['estructura']})")
        if x.get("estilo") and x["estilo"] == sb.get("estilo_id"): e.append(f"estilo repetido ({x['estilo']})")
        if x.get("cama") and x["cama"] == sb.get("audio", {}).get("cama_musical"): e.append(f"música repetida ({x['cama']})")
    if any((x.get("tema") or "").lower() == tema and x.get("project_id") != sb.get("project_id") for x in temas_del_dia(fecha)) and not any("tema repetido" in y for y in e): e.append(f"tema repetido en temas_del_dia ({tema})")
    return e
def evitar_hoy(fecha, project_id=None):
    h = [x for x in hecha_hoy(fecha) if x.get("project_id") != project_id]; ev = {k: {x.get(k) for x in h} - {None} for k in ("tema", "estructura", "estilo", "cama")}
    ev["tema"] |= {x.get("tema") for x in temas_del_dia(fecha) if x.get("tema")}; return ev
def hora_publicacion(fecha, ahora=None, semilla=None):
    """Asigna solo ventanas activas de main y respeta los slots ya reservados."""
    import random
    calendario = registro_editorial.calendario_principal(fecha)
    if calendario.get("estado") != "CARGADO":
        return None, None, None
    ventanas = _ventanas_activas(fecha)
    if not ventanas:
        return None, None, None

    tz = zoneinfo.ZoneInfo("America/Mexico_City")
    ahora = ahora or datetime.datetime.now(tz)
    if ahora.tzinfo is None:
        ahora = ahora.replace(tzinfo=tz)
    else:
        ahora = ahora.astimezone(tz)
    usadas = _ventanas_usadas(fecha, ventanas=ventanas, calendario=calendario)
    rnd = random.Random(semilla)
    d = datetime.date.fromisoformat(fecha)
    for ventana_id, (h0, m0), (h1, m1) in ventanas:
        if ventana_id in usadas:
            continue
        ini = datetime.datetime(d.year, d.month, d.day, h0, m0, tzinfo=tz)
        fin = datetime.datetime(d.year, d.month, d.day, h1, m1, tzinfo=tz)
        minimo = ahora + datetime.timedelta(minutes=20)
        if minimo > ini:
            ini = minimo
        if ini.second or ini.microsecond:
            ini = ini.replace(second=0, microsecond=0) + datetime.timedelta(minutes=1)
        if ini >= fin:
            continue
        max_minutos = int((fin - ini).total_seconds() // 60) - 1
        if max_minutos < 0:
            continue
        t = ini + datetime.timedelta(minutes=rnd.randint(0, max_minutos))
        return (
            t.isoformat(),
            t.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            ventana_id,
        )
    return None, None, None

def registrar_publicacion(rec):
    os.makedirs(os.path.dirname(PUB), exist_ok=True); l = publicaciones(); l.append(rec)
    json.dump(l, open(PUB, "w"), ensure_ascii=False, indent=1)
def marcar(fecha, project_id, estructura, cama, duracion, tema=None, estilo=None, origen="propia"):
    os.makedirs(os.path.dirname(LOG), exist_ok=True); l = log()
    l.append({"fecha": fecha, "project_id": project_id, "estructura": estructura, "cama": cama, "duracion": duracion, "tema": tema, "estilo": estilo, "origen": origen})
    json.dump(l, open(LOG, "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    print(json.dumps({"log": log()[-5:], "siguiente": {"estructura": elegir_estructura(), "cama": elegir_cama(), "duracion": duracion_objetivo()}}, ensure_ascii=False, indent=1))
