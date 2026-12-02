"""Genera la maqueta (HTML) del atlas GNB con las recomendaciones del benchmark aplicadas.

Datos:
- Prevalencias, capas: API de GNB capturada (01-gnb-atlas/evidencia/datos-api/get-countries-data.json).
- Año de encuesta: portal de UNICEF (05-childmarriagedata/evidencia/datos-api/data-countries),
  usado solo para ilustrar R3, porque la API de GNB no trae el año.
- Geometría: carto-countries del portal de UNICEF.

Uso: python3 -I generar_maqueta.py   (desde esta carpeta)
"""
import json
import math
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))

gnb = json.load(open(os.path.join(BASE, "01-gnb-atlas/evidencia/datos-api/get-countries-data.json")))["countries"]
cmdp = json.load(open(os.path.join(BASE, "05-childmarriagedata/evidencia/datos-api/data-countries")))
geo = json.load(open(os.path.join(BASE, "05-childmarriagedata/evidencia/datos-api/carto-countries")))

ALIAS = {
    "bolivia": "bolivia (plurinational state of)", "brunei": "brunei darussalam",
    "cape verde": "cabo verde", "czech republic": "czechia", "iran": "iran (islamic republic of)",
    "laos": "lao people's democratic republic", "macedonia": "north macedonia",
    "micronesia": "micronesia (federated states of)", "moldova": "republic of moldova",
    "north korea": "democratic people's republic of korea", "palestine": "state of palestine",
    "russia": "russian federation", "south korea": "republic of korea", "syria": "syrian arab republic",
    "tanzania": "united republic of tanzania", "turkey": "türkiye", "united kingdom":
    "united kingdom of great britain and northern ireland", "united states": "united states of america",
    "venezuela": "venezuela (bolivarian republic of)", "vietnam": "viet nam",
}
ES = {
    "Niger": "Níger", "Central African Republic": "República Centroafricana", "Chad": "Chad",
    "Mali": "Malí", "Guinea": "Guinea", "South Sudan": "Sudán del Sur", "Bangladesh": "Bangladés",
    "Burkina Faso": "Burkina Faso", "Mozambique": "Mozambique", "Somalia": "Somalia", "Ethiopia": "Etiopía", "Malawi": "Malaui", "Madagascar": "Madagascar",
}

cmdp_by_name = {c["country"].lower(): c for c in cmdp}


def ultimo_dato(c):
    """Último valor U18 no proyectado y no de serie de tendencia."""
    pts = [p for p in c["prevalence"] if p["age"] == "U18" and p["period"] in ("notDefined", "past", "present") and not p["_TND"]]
    if not pts:
        return None
    p = max(pts, key=lambda p: int(p["year"]))
    return int(p["year"])


def tendencia(c):
    pts = [p for p in c["prevalence"] if p["age"] == "U18" and p["_TND"]]
    return sorted((int(p["year"]), float(p["value"])) for p in pts)


paises = {}  # iso3 -> dict
for v in gnb.values():
    nombre = v["title"].lower()
    c = cmdp_by_name.get(ALIAS.get(nombre, nombre))
    if not c:
        continue
    val = v.get("data_cm18")
    paises[c["iso3"]] = {
        "nombre": v["title"], "valor": val if isinstance(val, (int, float)) and val >= 0 else None,
        "anio": ultimo_dato(c), "tendencia": tendencia(c), "ns": v.get("data_ns_label"),
        "am": v.get("data_am"), "miembros": v.get("data_members"),
    }

# --- Proyección Equal Earth ---------------------------------------------------
A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = math.sqrt(3) / 2


def ee(lon, lat):
    lam, phi = math.radians(lon), math.radians(max(min(lat, 89.9), -89.9))
    t = math.asin(M * math.sin(phi))
    t2, t6 = t * t, t ** 6
    x = 2 * math.sqrt(3) * lam * math.cos(t) / (3 * (9 * A4 * t6 * t2 + 7 * A3 * t6 + 3 * A2 * t2 + A1))
    y = t * (A4 * t6 * t2 + A3 * t6 + A2 * t2 + A1)
    return x, y


XMAX, YMAX = 2.7066, 1.3173
LAT_MIN = -58  # sin Antártida


def caja_proyectada():
    _, ytop = ee(0, 84)
    _, ybot = ee(0, LAT_MIN)
    return -XMAX, XMAX, ybot, ytop


def mapa_svg(ancho, alto, ruido_id):
    x0, x1, y0, y1 = caja_proyectada()
    esc = min(ancho / (x1 - x0), alto / (y1 - y0))
    ox = (ancho - (x1 - x0) * esc) / 2
    oy = (alto - (y1 - y0) * esc) / 2

    def pt(lon, lat):
        x, y = ee(lon, lat)
        return ox + (x - x0) * esc, oy + (y1 - y) * esc

    def anillo(r):
        pts = [pt(lon, lat) for lon, lat in r if lat >= LAT_MIN - 2]
        if len(pts) < 3:
            return ""
        return "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"

    capas_relleno, capas_trama, contorno_niger = [], [], ""
    centro_niger = None
    for f in geo["features"]:
        iso = f["properties"].get("iso3")
        g = f["geometry"]
        if not g or not iso or iso == "ATA":
            continue
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = "".join(anillo(r) for p in polys for r in p)
        if not d:
            continue
        p = paises.get(iso)
        color = color_de(p["valor"] if p else None)
        titulo = ""
        if p and p["valor"] is not None:
            titulo = f'{p["nombre"]}: {p["valor"]:.0f} %' + (f' ({p["anio"]})' if p["anio"] else "")
        capas_relleno.append(f'<path d="{d}" fill="{color}"><title>{titulo}</title></path>')
        if p and p["valor"] is not None and p["anio"] and p["anio"] <= 2014:
            capas_trama.append(f'<path d="{d}" fill="url(#{ruido_id})"/>')
        if iso == "NER":
            contorno_niger = f'<path d="{d}" fill="none" stroke="#111" stroke-width="2.2"/>'
            centro_niger = pt(8.1, 17.6)
    svg = (
        f'<svg viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" role="img" '
        f'aria-label="Mapa mundial de prevalencia del matrimonio infantil antes de los 18 años">'
        f'<defs><pattern id="{ruido_id}" width="6" height="6" patternUnits="userSpaceOnUse" '
        f'patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#fff" '
        f'stroke-width="1.6" stroke-opacity=".85"/></pattern></defs>'
        f'<g stroke="#fff" stroke-width=".5" stroke-linejoin="round">{"".join(capas_relleno)}</g>'
        f'<g>{"".join(capas_trama)}</g>{contorno_niger}</svg>'
    )
    return svg, centro_niger


# --- Escala de color -------------------------------------------------------------
CORTES = [10, 20, 30, 40, 50]
PALETA = ["#f2f0f7", "#dadaeb", "#bcbddc", "#9e9ac8", "#756bb1", "#4a1486"]
SIN_DATOS = "#e4e4e4"


def color_de(v):
    if v is None:
        return SIN_DATOS
    for i, c in enumerate(CORTES):
        if v < c:
            return PALETA[i]
    return PALETA[-1]


# --- Textos derivados de los datos -------------------------------------------
con_valor = [p for p in paises.values() if p["valor"] is not None]
top = sorted(con_valor, key=lambda p: -p["valor"])[:3]
n30 = sum(1 for p in con_valor if p["valor"] >= 30)
anios = [p["anio"] for p in con_valor if p["anio"]]
n_antiguos = sum(1 for p in con_valor if p["anio"] and p["anio"] <= 2014)


def nom(p):
    return ES.get(p["nombre"], p["nombre"])


resumen = (
    f'La prevalencia más alta está en {nom(top[0])} ({top[0]["valor"]:.0f} %, {top[0]["anio"]}), '
    f'{nom(top[1])} ({top[1]["valor"]:.0f} %, {top[1]["anio"]}) y {nom(top[2])} '
    f'({top[2]["valor"]:.0f} %, {top[2]["anio"]}). {n30} países superan el 30 %. '
    f'En {n_antiguos} países el último dato tiene más de 10 años.'
)

niger = paises["NER"]
tend = niger["tendencia"]


def sparkline(serie, w=150, h=34):
    xs = [a for a, _ in serie]
    ys = [v for _, v in serie]
    lo, hi = 60, 90
    pts = [((a - xs[0]) / (xs[-1] - xs[0]) * (w - 8) + 4, h - 4 - (v - lo) / (hi - lo) * (h - 8)) for a, v in serie]
    d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    ux, uy = pts[-1]
    return (f'<svg width="{w}" height="{h}" aria-hidden="true"><path d="{d}" fill="none" stroke="#4a1486" '
            f'stroke-width="2"/><circle cx="{ux:.1f}" cy="{uy:.1f}" r="3" fill="#4a1486"/></svg>')


# --- HTML -----------------------------------------------------------------------
MAPA_W, MAPA_H = 1060, 560
svg_escritorio, (nx, ny) = mapa_svg(MAPA_W, MAPA_H, "trama-e")
svg_movil, (mx, my) = mapa_svg(390, 220, "trama-m")

leyenda = "".join(
    f'<span class="sw" style="background:{c}"></span><span class="lb">{t}</span>'
    for c, t in zip(PALETA, ["<10", "10–19", "20–29", "30–39", "40–49", "≥50"])
)

CAPAS = [
    ("Prevalencia antes de los 18 años", True), ("Prevalencia antes de los 15 años", False),
    ("Número de niñas casadas (carga)", False), ("Edad legal mínima para casarse", False),
    ("Estrategia o plan nacional", False), ("Alianza o coalición nacional", False),
    ("Organizaciones miembro de GNB", False),
]
capas_html = "".join(
    f'<label class="radio{" on" if on else ""}"><span class="dot"></span>{t}'
    f'<button class="info" aria-label="Qué significa: {t}">i</button></label>'
    for t, on in CAPAS
)

NOTAS = [
    ("1", "R2", "Sin splash bloqueante", "Banner que se puede cerrar, y tour opcional. No aparece en enlaces directos ni en visitas repetidas."),
    ("2", "R8", "La vista va en la URL", "Capa, vista y país en la URL: se puede compartir y citar una vista concreta."),
    ("3", "R9", "Mapa · Tabla · Ranking", "Vistas alternativas. La tabla incluye país, valor, año y categoría."),
    ("4", "R4", "Capas como radios accesibles", "Selección única, con nombre visible, foco, teclado y ayuda (i) etiquetada."),
    ("5", "R9", "Resumen textual del mapa", "Lectura sin depender del color ni del hover; también sirve para lectores de pantalla."),
    ("6", "R3", "Año de cada dato", "“76 % (2012), último dato disponible”, y trama para los datos de más de 10 años."),
    ("7", "R15", "Tendencia en el tooltip", "Serie histórica del país (1987–2012) y acceso directo a la ficha."),
    ("8", "R5", "El mapa manda", "Ranking plegado por defecto y encuadre que tiene en cuenta los paneles."),
    ("9", "R13", "Compartir y descargar", "PNG/SVG del mapa, CSV de la capa y código para insertar."),
    ("10", "R1", "Fuente y definición visibles", "Indicador, fuente y año al pie, con el texto corregido (18, no 15)."),
]
notas_html = "".join(
    f'<li><span class="badge">{n}</span><div><b>{t}</b> <span class="rcode">{r}</span><p>{d}</p></div></li>'
    for n, r, t, d in NOTAS
)


def badge(n, x, y):
    return f'<span class="badge abs" style="left:{x}px;top:{y}px">{n}</span>'


# posición del tooltip relativa al contenedor del mapa
TIP_L, TIP_T = 765, 62  # sobre Rusia/Asia central, para no tapar África

html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Maqueta · Atlas GNB con recomendaciones</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;color:#1d1d1f;background:#eceef1;width:1880px;padding:28px}}
h1.t{{font-size:22px;margin-bottom:4px}} p.sub{{color:#555;font-size:14px;margin-bottom:18px}}
.wrap{{display:flex;gap:28px;align-items:flex-start}}
.browser{{width:1440px;background:#fff;border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.15);overflow:hidden;position:relative}}
.chrome{{height:40px;background:#f1f1f3;display:flex;align-items:center;gap:8px;padding:0 14px;border-bottom:1px solid #ddd}}
.chrome i{{width:12px;height:12px;border-radius:50%;background:#ff5f57;display:inline-block}}
.chrome i:nth-child(2){{background:#febc2e}} .chrome i:nth-child(3){{background:#28c840}}
.url{{margin-left:14px;flex:1;background:#fff;border:1px solid #d8d8dc;border-radius:7px;height:26px;font-size:13px;color:#444;display:flex;align-items:center;padding:0 10px}}
.url b{{color:#4a1486;font-weight:600}}
header{{height:56px;display:flex;align-items:center;padding:0 24px;border-bottom:1px solid #e5e5e5;gap:18px}}
.logo{{font-weight:800;font-size:18px;letter-spacing:-.2px}} .logo span{{color:#4a1486}}
header nav{{margin-left:auto;display:flex;gap:22px;font-size:14px;color:#333}}
.banner{{background:#f5f2fb;border-bottom:1px solid #e3dcf3;padding:10px 24px;font-size:14px;display:flex;align-items:center;gap:14px}}
.banner .btn{{margin-left:auto}}
.btn{{border:1px solid #c9c9cf;background:#fff;border-radius:8px;padding:7px 12px;font-size:13px;font-weight:600;color:#222;display:inline-flex;gap:6px;align-items:center}}
.btn.prim{{background:#4a1486;border-color:#4a1486;color:#fff}}
.x{{font-size:18px;color:#666;margin-left:6px}}
.toolbar{{display:flex;align-items:center;gap:14px;padding:12px 24px;border-bottom:1px solid #eee}}
.search{{width:300px;height:36px;border:1px solid #c9c9cf;border-radius:8px;padding:0 12px;font-size:14px;color:#777;display:flex;align-items:center;gap:8px}}
.tabs{{display:flex;border:1px solid #c9c9cf;border-radius:9px;overflow:hidden}}
.tabs span{{padding:8px 18px;font-size:14px;font-weight:600;color:#444;border-right:1px solid #c9c9cf}}
.tabs span:last-child{{border-right:0}} .tabs .on{{background:#4a1486;color:#fff}}
.toolbar .right{{margin-left:auto;display:flex;gap:10px}}
.main{{display:flex;height:690px}}
aside{{width:320px;border-right:1px solid #eee;padding:18px 20px;overflow:hidden}}
fieldset{{border:0}} legend{{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#666;font-weight:700;margin-bottom:8px}}
.radio{{display:flex;align-items:center;gap:10px;font-size:14px;padding:8px 10px;border-radius:8px;margin-bottom:2px}}
.radio.on{{background:#f5f2fb;font-weight:600;outline:2px solid #4a1486;outline-offset:-2px}}
.dot{{width:16px;height:16px;border-radius:50%;border:2px solid #777;flex:none;position:relative}}
.on .dot{{border-color:#4a1486}} .on .dot::after{{content:"";position:absolute;inset:3px;border-radius:50%;background:#4a1486}}
.info{{margin-left:auto;width:20px;height:20px;border-radius:50%;border:1px solid #aaa;background:#fff;font-size:11px;font-weight:700;color:#555;font-style:italic}}
.resumen{{margin-top:18px;background:#fafafa;border:1px solid #eee;border-radius:10px;padding:14px;font-size:13.5px;line-height:1.5}}
.resumen h3{{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#666;margin-bottom:6px}}
.resumen a{{color:#4a1486;font-weight:600;text-decoration:none;display:block;margin-top:8px}}
.mapa{{flex:1;position:relative;background:#fbfcfe}}
.mapa .titulo{{position:absolute;left:22px;top:14px}}
.titulo h2{{font-size:18px}} .titulo p{{font-size:13px;color:#555;margin-top:3px}}
.mapa > svg{{position:absolute;left:30px;top:80px}} .mapa > svg.guia{{left:0;top:0;pointer-events:none;z-index:3}}
.zoom{{position:absolute;right:18px;bottom:60px;display:flex;flex-direction:column;gap:6px}}
.zoom span{{width:34px;height:34px;border:1px solid #c9c9cf;background:#fff;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:18px}}
.ranking{{position:absolute;right:18px;top:14px}}
.leyenda{{position:absolute;left:22px;bottom:46px;background:#fff;border:1px solid #e2e2e2;border-radius:10px;padding:10px 14px;font-size:12.5px}}
.leyenda .fila{{display:flex;align-items:center;gap:4px;margin-top:6px}}
.sw{{width:34px;height:12px;display:inline-block;border:1px solid #ddd}} .lb{{margin-right:8px}}
.sw.nd{{background:{SIN_DATOS}}}
.sw.tr{{background:repeating-linear-gradient(45deg,#756bb1 0 3px,#fff 3px 5px)}}
.fuente{{position:absolute;left:22px;right:22px;bottom:12px;font-size:12px;color:#555;display:flex;justify-content:space-between}}
.tip{{position:absolute;z-index:4;width:290px;background:#fff;border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.22);padding:14px 16px;font-size:13px;line-height:1.45}}
.tip h4{{font-size:16px}} .tip .big{{font-size:28px;font-weight:800;color:#4a1486}} .tip .big small{{font-size:13px;color:#333;font-weight:600}}
.tip .anio{{display:inline-block;background:#fff4d6;border:1px solid #f0d58a;border-radius:6px;padding:1px 7px;font-size:12px;font-weight:600;margin:4px 0}}
.tip dl{{display:grid;grid-template-columns:auto 1fr;gap:2px 10px;margin:8px 0;font-size:12.5px}} .tip dt{{color:#666}}
.tip .sp{{display:flex;align-items:center;gap:8px;font-size:11.5px;color:#666}}
.badge{{width:26px;height:26px;border-radius:50%;background:#e0245e;color:#fff;font-size:13px;font-weight:800;display:inline-flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 0 3px #fff}}
.badge.abs{{position:absolute;z-index:5}}
.notas{{width:384px}}
.notas h2{{font-size:17px;margin-bottom:12px}}
.notas ul{{list-style:none;display:flex;flex-direction:column;gap:12px}}
.notas li{{display:flex;gap:12px;background:#fff;border-radius:10px;padding:12px 14px;box-shadow:0 1px 4px rgba(0,0,0,.08)}}
.notas b{{font-size:14px}} .notas p{{font-size:13px;color:#444;margin-top:3px;line-height:1.4}}
.rcode{{font-size:11px;font-weight:700;color:#4a1486;background:#f0ebfa;border-radius:4px;padding:1px 5px}}
.nl{{font-size:14px;line-height:1.55;padding-left:18px;display:flex;flex-direction:column;gap:10px;max-width:900px}} code{{background:#f0ebfa;padding:0 4px;border-radius:4px;font-size:12.5px}}
.movil{{background:#fff;border-radius:10px;padding:14px;box-shadow:0 1px 4px rgba(0,0,0,.08)}}
.movil h3{{font-size:14px;margin-bottom:10px}}
.phone{{width:390px;height:650px;border:10px solid #1d1d1f;border-radius:44px;overflow:hidden;position:relative;background:#fff;}}
.phone .bar{{height:34px}}
.phone header{{height:46px;padding:0 14px}} .phone .logo{{font-size:15px}}
.phone .sel{{margin:10px 14px;height:40px;border:1px solid #c9c9cf;border-radius:9px;display:flex;align-items:center;padding:0 12px;font-size:14px;font-weight:600}}
.phone .sel span{{margin-left:auto}}
.phone svg{{display:block;margin-top:4px}}
.phone .ley{{display:flex;padding:6px 14px;gap:2px;font-size:10px;align-items:center}} .phone .ley .sw{{width:22px;height:9px}}
.sheet{{position:absolute;left:0;right:0;bottom:64px;background:#fff;border-radius:18px 18px 0 0;box-shadow:0 -6px 20px rgba(0,0,0,.15);padding:10px 18px 16px;font-size:13px;line-height:1.45}}
.sheet .grab{{width:40px;height:5px;background:#ccc;border-radius:3px;margin:0 auto 10px}}
.sheet h4{{font-size:16px}}
.bnav{{position:absolute;left:0;right:0;bottom:0;height:64px;border-top:1px solid #e5e5e5;display:flex;background:#fff}}
.bnav div{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:11px;gap:3px;color:#555}}
.bnav div.on{{color:#4a1486;font-weight:700}} .bnav i{{font-style:normal;font-size:18px}}
</style></head><body>
<h1 class="t">Maqueta: atlas de GNB con las recomendaciones del benchmark aplicadas</h1>
<p class="sub">Propuesta ilustrativa, no diseño final. Prevalencias reales de GNB (API capturada el 27-11-2026). Los años de encuesta vienen del portal de UNICEF, porque la API de GNB no los incluye (ver R3).</p>
<div class="wrap">
<div class="browser">
  <div class="chrome"><i></i><i></i><i></i><div class="url">girlsnotbrides.org/es/learning-resources/child-marriage-atlas/atlas/<b>?capa=prevalencia-18&amp;vista=mapa&amp;pais=niger</b></div></div>
  {badge(2, 1340, 7)}
  <header><div class="logo">Girls Not Brides <span>· Atlas del matrimonio infantil</span></div>
    <nav><span>Sobre los datos</span><span>Metodología</span><span>ES ▾</span></nav></header>
  <div class="banner">Explora la prevalencia, las leyes y las estrategias nacionales de {len(gnb)} países y territorios.
    <span class="btn">▶ Ver tour (30 s)</span><span class="x" aria-label="Cerrar">×</span></div>
  {badge(1, 1195, 110)}
  <div class="toolbar">
    <div class="search">🔍 Buscar un país…</div>
    <div class="tabs" role="tablist"><span class="on">Mapa</span><span>Tabla</span><span>Ranking</span></div>
    <div class="right"><span class="btn">🔗 Copiar enlace</span><span class="btn">⤓ Descargar ▾</span><span class="btn">&lt;/&gt; Insertar</span></div>
  </div>
  {badge(3, 560, 150)}{badge(9, 995, 168)}
  <div class="main">
    <aside>
      <fieldset><legend>Capa del mapa</legend>{capas_html}</fieldset>
      <div class="resumen"><h3>Lo que muestra el mapa</h3>{resumen}<a>Ver como tabla →</a></div>
    </aside>
    {badge(4, 300, 214)}{badge(5, 300, 560)}
    <div class="mapa">
      <div class="titulo"><h2>Mujeres de 20 a 24 años casadas o en unión antes de los 18</h2>
        <p>Último dato disponible por país (encuestas {min(anios)}–{max(anios)}) · %</p></div>
      <div class="ranking"><span class="btn">▸ Ver Top 20 de esta capa</span></div>
      {svg_escritorio}
      <div class="zoom"><span>+</span><span>−</span><span title="Restablecer">⟲</span></div>
      <svg class="guia" width="1120" height="690"><line x1="{nx + 30 + 6:.0f}" y1="{ny + 80 - 4:.0f}" x2="{TIP_L}" y2="{TIP_T + 120}" stroke="#111" stroke-width="1.5"/><circle cx="{nx + 30:.0f}" cy="{ny + 80:.0f}" r="4" fill="#111"/></svg>
      <div class="tip" style="left:{TIP_L}px;top:{TIP_T}px">{badge(6, 276, 62)}{badge(7, 276, 222)}
        <h4>Níger</h4>
        <div class="big">{niger["valor"]:.0f} % <small>antes de los 18</small></div>
        <span class="anio">Encuesta {niger["anio"]} · último dato disponible</span>
        <dl><dt>Antes de los 15</dt><dd>{gnb["NE"]["data_cm15"]:.0f} %</dd>
            <dt>Estrategia nacional</dt><dd>Sí</dd>
            <dt>Edad legal mínima</dt><dd>Sin edad mínima (con excepciones)</dd>
            <dt>Miembros GNB</dt><dd>{gnb["NE"]["data_members"]}</dd></dl>
        <div class="sp">{sparkline(tend)}<span>Tendencia {tend[0][0]}–{tend[-1][0]}<br>{tend[0][1]:.0f} % → {tend[-1][1]:.0f} %</span></div>
        <span class="btn prim" style="margin-top:10px">Ver ficha del país →</span>
      </div>
      <div class="leyenda"><b>% antes de los 18</b>
        <div class="fila">{leyenda}</div>
        <div class="fila"><span class="sw nd"></span><span class="lb">Sin datos</span>
          <span class="sw tr"></span><span class="lb">Último dato de hace más de 10 años</span></div></div>
      <div class="fuente"><span>{badge(10, -2, -6).replace("badge abs", "badge")} Fuente: UNICEF, base de datos global sobre matrimonio infantil (2025). Indicador ODS 5.3.1.</span><span>Pasa el cursor o toca un país para ver el detalle</span></div>
    </div>
  </div>
  {badge(8, 1150, 220)}
</div>
<div class="notas"><h2>Qué cambia y por qué</h2><ul>{notas_html}</ul></div>
</div>
<div class="wrap" style="margin-top:28px">
  <div class="movil"><h3>En móvil (R12): etiquetas bajo los iconos y ficha en panel inferior</h3>
    <div class="phone"><div class="bar"></div>
      <header><div class="logo">GNB <span>· Atlas</span></div><nav><span>☰</span></nav></header>
      <div class="sel">Capa: Prevalencia &lt;18 años<span>▾</span></div>
      {svg_movil}
      <div class="ley">{leyenda.replace('class="lb"', 'class="lb" style="margin-right:2px"')}</div>
      <div class="sheet"><div class="grab"></div><h4>Níger · {niger["valor"]:.0f} %</h4>
        <span class="anio" style="display:inline-block;background:#fff4d6;border:1px solid #f0d58a;border-radius:6px;padding:1px 7px;font-size:12px;font-weight:600;margin:4px 0">Encuesta {niger["anio"]} · último dato disponible</span>
        <p>Estrategia nacional: Sí · Sin edad legal mínima</p>
        <span class="btn prim" style="margin-top:8px">Ver ficha →</span></div>
      <div class="bnav"><div class="on"><i>🗺</i>Mapa</div><div><i>☰</i>Capas</div><div><i>↕</i>Ranking</div><div><i>ⓘ</i>Datos</div></div>
    </div></div>
  <div class="movil" style="flex:1">
    <h3>Notas para el equipo de GNB</h3>
    <ul class="nl">
      <li><b>Datos reales.</b> Los colores salen de la prevalencia antes de los 18 años que devuelve hoy la API del atlas (<code>get-countries-data</code>).</li>
      <li><b>Año de encuesta.</b> El año (p. ej. Níger 2012) y la tendencia salen del portal de UNICEF, porque la API de GNB no los trae. Implementar R3 exige añadir <code>survey_year</code> al modelo de datos.</li>
      <li><b>Trama diagonal.</b> Marca los países cuyo último dato tiene más de 10 años (encuesta de 2014 o anterior). El dato se sigue mostrando: no se oculta, como hacen OWID y el Banco Mundial.</li>
      <li><b>Paleta.</b> Escala de un solo tono, de claro a oscuro, con cortes numéricos en la leyenda; se lee sin depender del matiz. La identidad visual final debe aplicarla el equipo de diseño de GNB.</li>
      <li><b>Fuera de esta maqueta.</b> Las vistas Tabla y Ranking, la ficha de país continua (R10) y la vista de cada capa de políticas.</li>
    </ul>
  </div>
</div>
</body></html>"""

with open(os.path.join(AQUI, "maqueta-atlas-gnb.html"), "w") as fh:
    fh.write(html)
print("ok", len(paises), "países enlazados;", resumen)
