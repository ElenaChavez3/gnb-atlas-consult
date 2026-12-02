# 04 · Escenarios de interacción ejecutados con REA

> REA 6.10.1 `capture-browser-scenario` (Playwright + Google Chrome con ventana, perfil temporal limpio).
> Definiciones: [`evidencia/escenarios/`](evidencia/escenarios/) · IDs: [`evidence-ids.txt`](evidencia/escenarios/evidence-ids.txt)

## Resumen

| Escenario | Objetivo | Resultado | Evidencia |
|---|---|---|---|
| **Pasivo** | Árbol de accesibilidad, recursos, scripts | ✅ | `ev_cca81d4a…` |
| **G1** | Rechazar cookies → Tabla → Línea → seleccionar países | ⚠️ 7/20 (falló al marcar "Mexico") | `ev_857277d3…` |
| **G1b** | Buscar "Mexico" en la vista Línea | ❌ El campo no se localizó en 30 s | `ev_4b91f3ff…` |
| **G1c** | +4 tipos → Download → Share | ✅ 11/11 | `ev_8ebf338c…` |
| **G2** | Móvil: cookies → Tabla → Línea | ✅ 7/7 | `ev_6108859c…` |
| **G3** | Línea de tiempo con teclado y reproducción | ✅ 11/11 | `ev_de8f47f4…` |

## G1 / G1c · Escritorio

| Paso | Observación | Captura |
|---|---|---|
| Carga | Banner de cookies amarillo sobre la parte inferior | [01](capturas/01-viewport-inicial.png) |
| Reject optional cookies | Mapa 2025 completo con nota de vigencia | [02](capturas/02-mapa-escritorio.png) |
| Pestaña Table | URL `?tab=table&time=latest`; tabla con tendencias | [03](capturas/03-vista-tabla.png) |
| Pestaña Line | URL `?tab=line`; 4 países de Asia del Sur preseleccionados | [04](capturas/04-vista-linea.png) |
| +4 | Bar, Dumbbell, Slope, Marimekko | [05](capturas/05-mas-tipos-grafico.png) |
| Download | Modal con pestañas Visualization/Data; PNG, SVG, consejo de embed | [06](capturas/06-modal-descarga.png) |
| Share | Embed, Share via…, Copy image, Copy link | [07](capturas/07-menu-compartir.png) |

## G3 · Línea de tiempo (incluye teclado real)

| Paso | Acción | URL | Captura |
|---|---|---|---|
| 1 | Clic "Jump to 1985" | `?time=1985` | [08](capturas/08-mapa-1985.png) |
| 2 | **PageUp** sobre el deslizador | `?time=1989` | [09](capturas/09-teclado-pageup-1989.png) |
| 3 | **End** sobre el deslizador final | `?time=1989..latest` → comparación lado a lado | [10](capturas/10-rango-1989-vs-2025.png) |
| 4 | Play | `?time=1989..2025` (animado) | [11](capturas/11-reproduccion-timelapse.png) |

Los deslizadores responden a PageUp y End tal como anuncian sus instrucciones accesibles, y se observa un indicador de foco visible (recuadro azul) en el control activo.

## G2 · Móvil (390×844)

[12 inicial](capturas/12-movil-inicial-cookies.png) · [13 mapa](capturas/13-movil-mapa.png) · [14 tabla](capturas/14-movil-tabla.png) · [15 línea](capturas/15-movil-linea.png)

## Incidencias

- Marcar "Mexico" por rol y nombre agotó el tiempo: hay casillas duplicadas (lista de selección + lista general) y la lista podría estar virtualizada **[I]**.
- El buscador del selector en la vista Línea no se encontró por su placeholder **[?]**.
- El nombre accesible del deslizador incluye el año ("End time: 2025"), así que cambia tras cada movimiento; los scripts de prueba deben tenerlo en cuenta.

## No cubierto

- Tooltips al pasar el ratón (sin acción "hover" en REA).
- Contenido de los desplegables de documentación.
- Lectores de pantalla reales.
