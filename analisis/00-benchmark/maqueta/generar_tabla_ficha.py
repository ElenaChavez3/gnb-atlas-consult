"""Genera las maquetas de la vista Tabla y de la ficha de país (Níger) del atlas GNB.

Reutiliza los datos, la proyección y los estilos de generar_maqueta.py.
Contenido de la ficha: API de GNB get-country-data?slug=niger (01-gnb-atlas/evidencia/datos-api/
get-country-data-niger.json), traducido y resumido. Años y tendencia: portal de UNICEF (ver R3).

Uso: python3 -I generar_tabla_ficha.py   (desde esta carpeta)
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import generar_maqueta as gm  # noqa: E402  (regenera también la maqueta del mapa)

BASE = gm.BASE
CSS_BASE = gm.html.split("<style>")[1].split("</style>")[0]
ficha_api = json.load(open(os.path.join(BASE, "01-gnb-atlas/evidencia/datos-api/get-country-data-niger.json")))
n_fuentes = len(re.findall(r"accessed", ficha_api["content_sources"]))

ISO2_A_ISO3 = {}
for iso3, p in gm.paises.items():
    for k, v in gm.gnb.items():
        if v["title"] == p["nombre"]:
            ISO2_A_ISO3[k] = iso3

EDAD = {
    "no-minimum-legal-age": "Sin edad mínima*", "below-18": "Menos de 18",
    "18-no-exceptions": "18, sin excepciones", "no-data": "Sin datos",
}
NP = {"yes": ("Sí", "si"), "no": ("No", "no")}
NS = {"yes": ("Sí", "si"), "no": ("No", "no"), "developing": ("En desarrollo", "dev")}
REGION_ES = {
    "West and Central Africa": "África Occidental y Central", "Eastern and Southern Africa": "África Oriental y Austral",
    "South Asia": "Asia Meridional", "Middle East and North Africa": "Oriente Medio y Norte de África",
    "Latin America and the Caribbean": "América Latina y el Caribe", "East Asia and Pacific": "Asia Oriental y Pacífico",
    "Eastern Europe and Central Asia": "Europa del Este y Asia Central",
}


def fmt_num(n):
    if not isinstance(n, (int, float)) or n < 0:
        return '<span class="nd">Sin dato</span>'
    return f"{n / 1e6:.1f} M".replace(".", ",") if n >= 1e6 else f"{n / 1e3:.0f} mil"


def chrome(url_base, url_param):
    return (f'<div class="chrome"><i></i><i></i><i></i><div class="url">{url_base}<b>{url_param}</b></div></div>'
            '<header><div class="logo">Girls Not Brides <span>· Atlas del matrimonio infantil</span></div>'
            '<nav><span>Sobre los datos</span><span>Metodología</span><span>ES ▾</span></nav></header>')


def b(n):
    return f'<span class="badge">{n}</span>'


def notas(lista):
    return "".join(
        f'<li><span class="badge">{n}</span><div><b>{t}</b> <span class="rcode">{r}</span><p>{d}</p></div></li>'
        for n, r, t, d in lista)


CSS_EXTRA = """
body{height:auto}
.tabla-wrap{padding:16px 24px 20px}
.filtros{display:flex;gap:10px;align-items:center;margin-bottom:14px;flex-wrap:wrap}
.chip{border:1px solid #c9c9cf;border-radius:999px;padding:6px 12px;font-size:13px;background:#fff;font-weight:600}
.chip.on{background:#f5f2fb;border-color:#4a1486;color:#4a1486}
.pregunta{background:#fff8e6;border:1px solid #f0d58a;border-radius:10px;padding:10px 14px;font-size:13.5px;margin-bottom:14px;display:flex;gap:10px;align-items:center}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th{text-align:left;font-size:12px;color:#555;font-weight:700;padding:9px 10px;border-bottom:2px solid #ddd;white-space:nowrap;background:#fafafa}
th.sorted{color:#4a1486} td{padding:8px 10px;border-bottom:1px solid #eee;vertical-align:middle}
tr.sel td{background:#f5f2fb} td.num{text-align:right;font-variant-numeric:tabular-nums}
.pais b{display:block} .pais small{color:#666;font-size:12px}
.barra{display:flex;align-items:center;gap:8px}
.barra .bg{width:120px;height:10px;background:#f0f0f3;border-radius:3px;overflow:hidden}
.barra .fg{height:100%}
.anio{display:inline-block;font-size:11.5px;font-weight:600;border-radius:5px;padding:0 6px;background:#f0f0f3;color:#444}
.anio.old{background:#fff4d6;border:1px solid #f0d58a}
.tag{display:inline-block;font-size:12px;font-weight:600;border-radius:5px;padding:1px 8px}
.tag.si{background:#e3f4ea;color:#1b6b3a} .tag.no{background:#f6e3e3;color:#9b1c1c} .tag.dev{background:#fff1d6;color:#8a5a00}
.nd{color:#999;font-style:italic;font-size:12.5px} .warn{color:#b45309;font-weight:700}
.pie{display:flex;justify-content:space-between;align-items:center;font-size:13px;color:#555;margin-top:12px}
.ficha{display:flex}
.ficha nav.idx{width:280px;padding:22px 18px;border-right:1px solid #eee}
.idx .sticky{position:sticky;top:0}
.idx a{display:block;font-size:13.5px;padding:8px 12px;border-left:3px solid transparent;color:#333;text-decoration:none;line-height:1.35}
.idx a.on{border-left-color:#4a1486;background:#f5f2fb;font-weight:700;color:#4a1486}
.idx h4{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#666;margin:0 0 8px 12px}
.contenido{flex:1;padding:22px 30px 30px}
.migas{font-size:13px;color:#555;display:flex;gap:8px;align-items:center;margin-bottom:10px}
.migas a{color:#4a1486;font-weight:600;text-decoration:none}
.hero{display:flex;gap:24px;align-items:flex-start;margin-bottom:18px}
.hero h1{font-size:34px;letter-spacing:-.5px} .hero .reg{color:#555;font-size:14px;margin-top:2px}
.hero .acciones{display:flex;gap:8px;margin-top:12px}
.hero .loc{margin-left:auto;border:1px solid #eee;border-radius:10px;padding:6px;background:#fbfcfe}
.hero .loc p{font-size:11px;color:#666;text-align:center}
.kpis{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:26px}
.kpi{border:1px solid #e6e6ea;border-radius:12px;padding:12px 14px;background:#fff}
.kpi .v{font-size:26px;font-weight:800;color:#4a1486;line-height:1.1}
.kpi .v.t{font-size:17px;color:#1d1d1f}
.kpi .l{font-size:12.5px;color:#333;margin-top:4px;line-height:1.3}
.kpi .f{font-size:11px;color:#666;margin-top:6px}
section{border-top:1px solid #eee;padding:20px 0}
section h2{font-size:19px;display:flex;align-items:center;gap:10px;margin-bottom:10px}
section h2 .ancla{font-size:13px;color:#999;font-weight:500}
section p{font-size:14px;line-height:1.55;max-width:880px;color:#2b2b2b}
.dos{display:grid;grid-template-columns:1.25fr 1fr;gap:24px;margin-top:12px}
.caja{border:1px solid #eee;border-radius:12px;padding:14px 16px;background:#fcfcfd}
.caja h3{font-size:13px;margin-bottom:8px}
.subn{display:grid;grid-template-columns:70px 1fr 40px;gap:6px 10px;align-items:center;font-size:13px}
.subn .bg{height:12px;background:#f0f0f3;border-radius:3px;overflow:hidden} .subn .fg{height:100%;background:#4a1486}
.linea{position:relative;padding-left:20px;margin-top:8px}
.linea::before{content:"";position:absolute;left:88px;top:4px;bottom:4px;width:2px;background:#e3dcf3}
.hito{display:grid;grid-template-columns:52px 16px 1fr;gap:0 10px;align-items:start;margin-bottom:10px;font-size:13.5px}
.hito .a{font-weight:800;color:#4a1486;text-align:right}
.hito .p{width:12px;height:12px;border-radius:50%;background:#4a1486;margin-top:3px;box-shadow:0 0 0 3px #fff;position:relative;z-index:1}
.hito .p.reg{background:#0e7c86} .hito .p.nac{background:#c2410c}
.est{display:inline-block;font-size:11px;font-weight:700;border-radius:4px;padding:0 6px;margin-left:6px}
.est.ok{background:#e3f4ea;color:#1b6b3a} .est.pend{background:#fff1d6;color:#8a5a00} .est.res{background:#f6e3e3;color:#9b1c1c}
.ley{display:flex;gap:14px;font-size:12px;color:#444;margin:6px 0 4px}
.ley i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:5px;vertical-align:-1px}
.cols3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:10px}
.aviso{background:#fff8e6;border:1px solid #f0d58a;border-radius:10px;padding:10px 14px;font-size:13px;margin-top:10px}
.mas{color:#4a1486;font-weight:600;font-size:13.5px;margin-top:8px;display:inline-block}
.legal{display:flex;gap:12px;margin-top:10px}
.legal .caja{flex:1}
.legal .big{font-size:30px;font-weight:800;color:#4a1486}
.miembros{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.miembros span{font-size:12px;border:1px solid #e2e2e2;border-radius:6px;padding:2px 8px;background:#fff}
"""


def pagina(titulo, subtitulo, cuerpo, notas_html, ancho=1880):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title>
<style>{CSS_BASE}{CSS_EXTRA}</style></head><body style="width:{ancho}px">
<h1 class="t">{titulo}</h1><p class="sub">{subtitulo}</p>
<div class="wrap"><div class="browser">{cuerpo}</div>
<div class="notas"><h2>Qué cambia y por qué</h2><ul>{notas_html}</ul></div></div></body></html>"""


# =============================== TABLA =========================================
filas = []
for iso2, v in gm.gnb.items():
    iso3 = ISO2_A_ISO3.get(iso2)
    p = gm.paises.get(iso3, {})
    if not isinstance(v.get("data_cm18"), (int, float)) or v["data_cm18"] < 0:
        continue
    filas.append((v, p.get("anio")))
filas.sort(key=lambda t: -t[0]["data_cm18"])

alto_sin = [v for v, _ in filas if v["data_cm18"] >= 30 and v["data_ns"] != "yes"]
alto_total = [v for v, _ in filas if v["data_cm18"] >= 30]

trs = []
for i, (v, anio) in enumerate(filas[:15], 1):
    pct = v["data_cm18"]
    old = anio and anio <= 2014
    ns_t, ns_c = NS.get(v["data_ns"], ("—", ""))
    cm15 = v.get("data_cm15")
    carga = fmt_num(v.get("data_cmb18"))
    if v["title"] == "Afghanistan":
        carga += ' <span class="warn" title="Carga <15 mayor que carga <18">⚠</span>'
    trs.append(
        f'<tr class="{"sel" if v["code"] == "NE" else ""}"><td class="num">{i}</td>'
        f'<td class="pais"><b>{gm.ES.get(v["title"], v["title"])}</b><small>{REGION_ES.get(v["region_name"], v["region_name"])}</small></td>'
        f'<td><div class="barra"><div class="bg"><div class="fg" style="width:{pct}%;background:{gm.color_de(pct)}"></div></div>'
        f'<b>{pct:.0f} %</b> <span class="anio{" old" if old else ""}">{anio or "s. a."}</span></div></td>'
        f'<td class="num">{cm15:.0f} %</td><td class="num">{carga}</td>'
        f'<td><span class="tag {ns_c}">{ns_t}</span></td>'
        f'<td><span class="tag {NP[v["data_np"]][1]}">{NP[v["data_np"]][0]}</span></td><td>{EDAD.get(v["data_am"], "—")}</td>'
        f'<td class="num">{v.get("data_members", 0)}</td></tr>')

tabla_cuerpo = chrome("girlsnotbrides.org/es/learning-resources/child-marriage-atlas/atlas/",
                      "?vista=tabla&amp;capa=prevalencia-18&amp;orden=-prevalencia-18") + f"""
<div class="toolbar">
  <div class="search">🔍 Buscar un país…</div>
  <div class="tabs" role="tablist"><span>Mapa</span><span class="on">Tabla</span><span>Ranking</span></div>
  {b(1)}
  <div class="right"><span class="btn">🔗 Copiar enlace</span><span class="btn prim">⤓ Descargar CSV (esta selección)</span>{b(6)}</div>
</div>
<div class="tabla-wrap">
  <div class="filtros">{b(3)}
    <span class="chip">Región: todas ▾</span><span class="chip">Estrategia nacional: cualquiera ▾</span>
    <span class="chip">Alianza o coalición GNB: cualquiera ▾</span><span class="chip">Edad legal: cualquiera ▾</span><span class="chip">Prevalencia ≥ … ▾</span>
    <span class="chip on">✓ Mostrar año de la encuesta</span>
    <span style="margin-left:auto;font-size:13px;color:#555">Columnas ▾</span>
  </div>
  <div class="pregunta">{b(4)}<div><b>Pregunta que la tabla permite responder:</b> de los {len(alto_total)} países con prevalencia de 30 % o más,
   <b>{len(alto_sin)} no tienen una estrategia nacional adoptada</b> (“No” o “En desarrollo”). Basta con combinar dos filtros, y el resultado se puede compartir con un enlace.</div></div>
  <table role="grid" aria-label="Países ordenados por prevalencia del matrimonio infantil antes de los 18 años">
    <thead><tr><th>#</th><th>País ↕</th>
      <th class="sorted" aria-sort="descending">Antes de los 18 · año ▼ {b(2)}</th>
      <th>&lt;15 ↕</th><th>Carga &lt;18 (n.º) ↕ {b(5)}</th><th>Estrategia nacional ↕</th><th>Alianza o coalición GNB ↕ {b(8)}</th>
      <th>Edad legal ↕</th><th>Miembros GNB ↕</th></tr></thead>
    <tbody>{"".join(trs)}</tbody>
  </table>
  <div class="pie"><span>Mostrando 1–15 de {len(filas)} países con dato · <span class="anio old">2012</span> = último dato de hace más de 10 años ·
   * Sin edad mínima teniendo en cuenta todas las excepciones</span><span>{b(7)} Clic en una fila → ficha del país · <b>Siguiente →</b></span></div>
</div>"""

notas_tabla = notas([
    ("1", "R9", "Pestaña Tabla", "Es la misma vista que el mapa, con la misma capa y los mismos filtros, en formato accesible y fácil de copiar."),
    ("2", "R3", "Ordenar por valor, con su año", "Columnas ordenables (<code>aria-sort</code>). El año está al lado del valor; los datos de más de 10 años se marcan en ámbar."),
    ("3", "R8", "Filtros combinables en la URL", "Región, estrategia, edad legal y umbral. La URL guarda la selección, de modo que se puede enviar a una ministra o periodista."),
    ("4", "—", "Pregunta de incidencia", "El valor de GNB es cruzar datos y políticas, cosa que ninguno de los referentes permite."),
    ("5", "D-06", "Datos faltantes claros", "“Sin dato” en lugar de −1. Las incoherencias (Afganistán, ⚠) se ven y se pueden corregir."),
    ("6", "R13", "CSV de lo que se ve", "La descarga respeta los filtros y el orden, e incluye fuente y año."),
    ("7", "R10", "De la fila a la ficha", "Cada fila enlaza a la ficha de país."),
    ("8", "—", "Alianza o coalición nacional de GNB", "Equivale a “Is there a GNB National Partnership or coalition?” (capa <code>data_np</code>). También se puede filtrar: es otra dimensión de acción de la sociedad civil."),
])
html_tabla = pagina(
    "Maqueta: vista Tabla del atlas GNB",
    f"Propuesta ilustrativa. Valores reales de la API de GNB (27-11-2026); años de encuesta del portal de UNICEF (R3). "
    f"Se muestran los 15 primeros de {len(filas)} países con dato.",
    tabla_cuerpo, notas_tabla)

# =============================== FICHA =========================================
niger = gm.paises["NER"]
tend = niger["tendencia"]
svg_loc, _ = gm.mapa_svg(250, 125, "trama-f")


def grafico_tendencia(w=560, h=230):
    x0, x1 = 1985, 2041
    def X(a): return 46 + (a - x0) / (x1 - x0) * (w - 60)
    def Y(v): return 16 + (100 - v) / 100 * (h - 46)
    g = []
    for v in (0, 25, 50, 75, 100):
        g.append(f'<line x1="46" x2="{w-14}" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="#eee"/>'
                 f'<text x="38" y="{Y(v)+4:.0f}" font-size="11" text-anchor="end" fill="#666">{v} %</text>')
    for a in (1990, 2000, 2010, 2020, 2030):
        g.append(f'<text x="{X(a):.0f}" y="{h-10}" font-size="11" text-anchor="middle" fill="#666">{a}</text>')
    d = "M" + "L".join(f"{X(a):.1f},{Y(v):.1f}" for a, v in tend)
    ua, uv = tend[-1]
    g.append(f'<path d="{d}" fill="none" stroke="#4a1486" stroke-width="2.5"/>')
    g += [f'<circle cx="{X(a):.1f}" cy="{Y(v):.1f}" r="3.5" fill="#4a1486"/>' for a, v in tend]
    g.append(f'<text x="{X(ua)-6:.0f}" y="{Y(uv)-10:.0f}" font-size="12" font-weight="700" fill="#4a1486" text-anchor="end">{uv:.0f} % ({ua})</text>')
    # proyecciones UNICEF 2030 (ritmo actual 72,6; acelerado 69,1) y meta ODS 5.3 (eliminar)
    g.append(f'<path d="M{X(ua):.1f},{Y(uv):.1f}L{X(2030):.1f},{Y(72.6):.1f}" stroke="#4a1486" stroke-dasharray="4 4" stroke-width="2" fill="none"/>')
    g.append(f'<text x="{X(2030)+4:.0f}" y="{Y(72.6)-6:.0f}" font-size="11" fill="#4a1486">73 % ritmo actual</text>')
    g.append(f'<path d="M{X(ua):.1f},{Y(uv):.1f}L{X(2030):.1f},{Y(69.1):.1f}" stroke="#0e7c86" stroke-dasharray="4 4" stroke-width="2" fill="none"/>')
    g.append(f'<text x="{X(2030)+4:.0f}" y="{Y(69.1)+14:.0f}" font-size="11" fill="#0e7c86">69 % acelerado</text>')
    g.append(f'<rect x="{X(2030)-5:.1f}" y="{Y(0)-5:.1f}" width="10" height="10" fill="#c2410c" transform="rotate(45 {X(2030):.1f} {Y(0):.1f})"/>'
             f'<text x="{X(2030)+10:.0f}" y="{Y(0)+4:.0f}" font-size="11" fill="#c2410c" font-weight="700">Meta ODS: 0 %</text>')
    g.append(f'<rect x="{X(2012):.1f}" y="16" width="{X(2026)-X(2012):.1f}" height="{h-46}" fill="#fff4d6" opacity=".55"/>'
             f'<text x="{(X(2012)+X(2026))/2:.0f}" y="{Y(97):.0f}" font-size="11" text-anchor="middle" fill="#8a5a00">14 años sin encuesta nueva</text>')
    return f'<svg width="{w}" height="{h}" role="img" aria-label="Tendencia de la prevalencia en Níger, 1987–2012, y proyección a 2030">{"".join(g)}</svg>'


def subnac():
    datos = [("Maradi", 89), ("Zinder", 87), ("Diffa", 82), ("Tahoua", 76)]
    return "".join(f'<span>{r}</span><div class="bg"><div class="fg" style="width:{v}%"></div></div><b>{v} %</b>' for r, v in datos)


HITOS = [
    ("1990", "int", "Convención sobre los Derechos del Niño", "ok", "Ratificada"),
    ("1999", "int", "CEDAW", "res", "Adhesión con reservas (arts. 2 y 16)"),
    ("1999", "reg", "Carta Africana de los Derechos y el Bienestar del Niño (art. 21)", "ok", "Ratificada"),
    ("2004", "reg", "Protocolo de Maputo (art. 6: edad mínima 18)", "pend", "Firmado, sin ratificar"),
    ("2014", "reg", "Lanza la Campaña de la Unión Africana para Acabar con el Matrimonio Infantil", "ok", "Hecho"),
    ("2015", "int", "Copatrocina la resolución de la ONU contra el matrimonio infantil", "ok", "Hecho"),
    ("2016", "nac", "Comité Nacional de Coordinación sobre matrimonio infantil", "ok", "Creado"),
    ("2018", "nac", "Plan de Acción Nacional costeado", "pend", "Implementación poco documentada desde 2020"),
    ("2019", "reg", "Hoja de ruta CEDEAO 2019–2030 y Declaración de Niamey", "ok", "Adoptadas"),
    ("2021", "int", "Foro Generación Igualdad: compromiso a 5 años", "ok", "Comprometido"),
    ("2030", "int", "Meta 5.3 de los ODS", "pend", "Proyección: 69–73 %"),
]
hitos_html = "".join(
    f'<div class="hito"><span class="a">{a}</span><span class="p {t}"></span><div>{txt}'
    f'<span class="est {e}">{et}</span></div></div>' for a, t, txt, e, et in HITOS)

MIEMBROS = ["ADI", "SWAA Niger", "Association des Femmes Juristes du Niger", "ANED", "ANBEF", "CERCLE-DEV",
            "CONIPRAT", "CONAFE Niger", "CONIDE Niger", "SongES Niger"]

ficha_cuerpo = chrome("girlsnotbrides.org/es/learning-resources/child-marriage-atlas/atlas/", "niger/#compromisos") + f"""
<div class="ficha">
  <nav class="idx"><div class="sticky"><h4>En esta ficha {b(2)}</h4>
    <a>1 · ¿Cuál es la prevalencia?</a><a>2 · ¿Qué lo impulsa?</a>
    <a class="on">3 · Compromisos internacionales, regionales y nacionales</a>
    <a>4 · ¿Qué hace el gobierno?</a><a>5 · Marco legal</a><a>6 · Alianzas, coaliciones y miembros</a>
    <a>7 · Fuentes ({n_fuentes})</a>
    <div class="aviso" style="margin-top:16px">{b(9)} <b>Revisión de la ficha:</b> sin fecha (<code>last_updated</code> vacío). Fuentes consultadas entre 2020 y 2024.</div>
  </div></nav>
  <div class="contenido">
    <div class="migas"><a>← Volver al mapa</a> · Atlas › África Occidental y Central › Níger</div>
    <div class="hero"><div><h1>Níger</h1><div class="reg">África Occidental y Central · ficha de país</div>
      <div class="acciones"><span class="btn">🔗 Copiar enlace a esta sección</span><span class="btn prim">⤓ Descargar ficha (PDF)</span><span class="btn">❝ Cómo citar</span>{b(3)}</div></div>
      <div class="loc">{svg_loc}<p>Ubicación en el mundo (sin zoom excesivo) {b(8)}</p></div></div>
    <div class="kpis">
      <div class="kpi"><div class="v">{niger["valor"]:.0f} %</div><div class="l">de mujeres de 20–24 casadas antes de los 18</div><div class="f">Encuesta DHS {niger["anio"]} · último dato {b(1)}</div></div>
      <div class="kpi"><div class="v">28 %</div><div class="l">casadas antes de los 15</div><div class="f">Encuesta DHS {niger["anio"]}</div></div>
      <div class="kpi"><div class="v">6 %</div><div class="l">de los hombres casados antes de los 18</div><div class="f">Según el texto de la ficha</div></div>
      <div class="kpi"><div class="v t">15 niñas · 18 niños</div><div class="l">Edad legal; puede ser menor con consentimiento parental o dispensa</div><div class="f">Código Civil, 1993</div></div>
      <div class="kpi"><div class="v t"><span class="tag si">Sí</span> Plan nacional</div><div class="l">Plan de Acción Nacional costeado</div><div class="f">2018 · implementación poco documentada</div></div>
      <div class="kpi"><div class="v t"><span class="tag si">Sí</span> Coalición</div><div class="l">{gm.gnb["NE"]["data_members"]} organizaciones miembro de GNB</div><div class="f">Plataforma nacional desde 2017</div></div>
    </div>
    <section><h2>1 · ¿Cuál es la prevalencia? <span class="ancla">#prevalencia</span></h2>
      <p>El 76 % de las niñas de Níger se casan o se unen antes de los 18 años y el 28 % antes de los 15. Es la prevalencia más alta del mundo entre los países con dato.</p>
      <div class="dos"><div class="caja"><h3>Tendencia y proyección a 2030 {b(4)}</h3>{grafico_tendencia()}
        <div class="ley"><span><i style="background:#4a1486"></i>Encuestas (tendencia UNICEF)</span><span><i style="background:#0e7c86"></i>Proyección acelerada</span><span><i style="background:#c2410c"></i>Meta ODS</span></div></div>
        <div class="caja"><h3>Dónde es más frecuente (regiones) {b(5)}</h3><div class="subn">{subnac()}</div>
          <p style="font-size:12.5px;color:#555;margin-top:10px">Mujeres de 20–24 años casadas antes de los 18, por región. Hoy estos datos solo aparecen dentro del texto.</p>
          <p style="font-size:12.5px;color:#555;margin-top:6px">Según un estudio del Banco Mundial y el ICRW (2017), acabar con el matrimonio infantil generaría más de 188 M USD en ganancias y productividad.</p></div></div>
    </section>
    <section><h2>2 · ¿Qué lo impulsa? <span class="ancla">#causas</span></h2>
      <div class="cols3"><div class="caja"><h3>Desigualdad de género</h3><p style="font-size:13px">La causa de fondo, según la ficha.</p></div>
        <div class="caja"><h3>Violencia, conflicto y crisis</h3><p style="font-size:13px">En Diffa (cuenca del lago Chad) llega al 89 %. La inestabilidad tras el golpe de 2023 agrava el riesgo.</p></div>
        <div class="caja"><h3>Pobreza</h3><p style="font-size:13px">Sequías y escasez de alimentos llevan a casar a las hijas como estrategia de supervivencia.</p></div></div>
      <span class="mas">Leer la sección completa ▾</span>
    </section>
    <section><h2>3 · Compromisos internacionales, regionales y nacionales <span class="ancla">#compromisos 🔗</span> {b(6)}</h2>
      <p>Níger se comprometió a eliminar el matrimonio infantil para 2030 (meta 5.3 de los ODS). La línea de tiempo resume los compromisos que hoy figuran en el texto de la ficha.</p>
      <div class="ley"><span><i style="background:#4a1486"></i>Internacional</span><span><i style="background:#0e7c86"></i>Regional</span><span><i style="background:#c2410c"></i>Nacional</span></div>
      <div class="linea">{hitos_html}</div>
    </section>
    <section><h2>4 · ¿Qué hace el gobierno? <span class="ancla">#gobierno</span> {b(7)}</h2>
      <div class="cols3">
        <div class="caja"><h3>Meta propia vencida</h3><p style="font-size:13px">La Estrategia Nacional de Prevención del Embarazo Adolescente se propuso bajar el matrimonio infantil del <b>76,3 % (2012) al 60 % (2020)</b>. No hay datos nuevos para saber si se cumplió.</p></div>
        <div class="caja"><h3>Programa Global UNICEF–UNFPA (2022)</h3><p style="font-size:13px"><b>19.603</b> adolescentes en formación de habilidades para la vida · <b>3.000</b> niñas apoyadas para seguir estudiando · <b>94.870</b> niñas y niños en diálogos sobre derechos.</p></div>
        <div class="caja"><h3>Compromiso político</h3><p style="font-size:13px">En 2017 el presidente declaró que no toleraría el matrimonio infantil, pero el proyecto de ley para elevar la edad mínima <b>sigue en debate</b>.</p></div>
      </div>
    </section>
    <section><h2>5 · Marco legal <span class="ancla">#marco-legal</span></h2>
      <div class="legal"><div class="caja"><h3>Edad mínima legal</h3><span class="big">15</span> niñas · <span class="big">18</span> niños</div>
        <div class="caja"><h3>Excepciones</h3><p style="font-size:13px">Consentimiento parental; dispensa del presidente “por motivos graves”.</p></div>
        <div class="caja"><h3>En la práctica</h3><p style="font-size:13px">La mayoría de las uniones se celebran bajo derecho consuetudinario. El Comité de los Derechos del Niño (2018) pidió elevar la edad a 18.</p></div></div>
    </section>
    <section><h2>6 · Alianzas, coaliciones y miembros <span class="ancla">#miembros</span></h2>
      <p>La plataforma para acabar con el matrimonio infantil en Níger se creó en 2017 como subcomité del comité nacional, coordinada por Save the Children y UNFPA Níger. Hay {gm.gnb["NE"]["data_members"]} organizaciones miembro de GNB:</p>
      <div class="miembros">{"".join(f"<span>{m}</span>" for m in MIEMBROS)}<span><b>+{gm.gnb["NE"]["data_members"] - len(MIEMBROS)} más</b></span></div>
    </section>
  </div>
</div>"""

notas_ficha = notas([
    ("1", "R3", "Año en cada cifra", "“Encuesta DHS 2012 · último dato”. El dato ya está en el enlace que usa hoy el texto (informe FR277)."),
    ("2", "R10", "Ficha continua con índice fijo", "Las 7 secciones se leen seguidas; el índice marca la sección visible."),
    ("3", "R10", "Compartir, PDF y cita", "Enlace a cada sección (<code>#compromisos</code>), PDF para reuniones de incidencia y forma de citar."),
    ("4", "R16", "Tendencia y meta ODS", "Muestra el progreso y la distancia a 2030. También hace visible que han pasado 14 años sin encuesta."),
    ("5", "—", "Datos subnacionales visibles", "Las cifras por región, hoy escondidas en el texto, pasan a ser un gráfico."),
    ("6", "—", "Compromisos en línea de tiempo", "Qué, cuándo, de qué ámbito y en qué estado (ratificado, con reservas, pendiente). Es el núcleo del proyecto."),
    ("7", "—", "Acción del gobierno en tarjetas", "Hechos clave y metas vencidas a la vista, antes del texto largo."),
    ("8", "R5", "Contexto sin perder el mapa", "Localizador pequeño en lugar del zoom extremo actual (UX-07)."),
    ("9", "D-07", "Fecha de revisión", "Mostrar cuándo se revisó la ficha. Hoy <code>last_updated</code> viene vacío."),
])
html_ficha = pagina(
    "Maqueta: ficha de país del atlas GNB (Níger)",
    "Propuesta ilustrativa. Textos traducidos y resumidos de la ficha actual (API get-country-data, consultada el 01-12-2026). "
    "Tendencia, año y proyecciones del portal de UNICEF.",
    ficha_cuerpo, notas_ficha)

for nombre, contenido in (("maqueta-tabla.html", html_tabla), ("maqueta-ficha-niger.html", html_ficha)):
    with open(os.path.join(AQUI, nombre), "w") as fh:
        fh.write(contenido)
print("ok", len(filas), "filas;", len(alto_sin), "de", len(alto_total), "países ≥30 % sin estrategia adoptada")
