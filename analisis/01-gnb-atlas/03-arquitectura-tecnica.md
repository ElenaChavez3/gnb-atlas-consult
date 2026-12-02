# 03 · Arquitectura técnica (lo que hay detrás de la interfaz)

> Página: https://www.girlsnotbrides.org/en/learning-resources/child-marriage-atlas/atlas/
> Método: REA `inspect_web_page`, `analyze_web_bundle`, `export_web_scripts` + lectura estática del bundle exportado.
> Fecha de captura: 2026-11-27

Leyenda: **[O]** observado directamente · **[I]** inferido de la evidencia · **[?]** desconocido / no verificado.

## 1. Stack

| Capa | Tecnología | Evidencia |
|---|---|---|
| Framework de UI | **React 18** (usa `createRoot`, JSX compilado) **[O]** | Bundle `atlas.5eeda7e81c93.js` (1,99 MB, módulo ES). Huellas `react-dom`, `createRoot`, `reactjs.org/docs/error-decoder`. |
| Mapa | **Mapbox GL JS** **[O]** | Hoja `mapbox-gl.a294c11551d7.css`, atribución "© Mapbox / © OpenStreetMap / Improve this map" en el árbol de accesibilidad, 19 referencias a `mapbox-gl` en el bundle. |
| Estilo de mapa | Estilo personalizado `mapbox://styles/katiebamford/…` **[O]** | Constante en el bundle. |
| Geometrías | Tileset vectorial `mapbox://mapbox.country-boundaries-v1`, unido por código ISO‑3166‑1 **[O]** | `addSource("countries",{type:"vector",url:"mapbox://mapbox.country-boundaries-v1"})`; capa `countries-join` con expresión `["match",["get","iso_3166_1"], …]`. |
| Postura geopolítica | `worldview = "US"`, se excluyen territorios en disputa **[O]** | Filtro `UE` en el bundle (`disputed == false`, `worldview in ["US"]`). |
| Estilos propios | `atlas.b25e6cf52d93.css` (29,6 kB) con nomenclatura BEM (`map-sidebar__…`, `country-stats__…`) **[O]** | Inventario de recursos. |
| Banderas | 201 SVG locales `/assets/img/svg/flags/4x3/{iso}.svg` **[O]** | 201 de 205 recursos son imágenes; todas se cargan al inicio. |
| CDN / protección | Cloudflare (RUM beacon `/cdn-cgi/rum`, challenge‑platform `jsd/main.js`) **[O]** | Scripts y petición de red observados. |
| Analítica de terceros | Solo **Cloudflare Web Analytics** (`static.cloudflareinsights.com`) **[O]**. No se detectaron GA/GTM/Hotjar/Matomo/Plausible en el bundle **[O]**. Sin eventos de analítica sobre interacciones del mapa **[I]** → hoy no se puede medir qué capas o países se usan. | Orígenes de red del escenario B; búsqueda de huellas en el bundle. |
| Tipografía | **Adobe Fonts (Typekit)**, kit cargado desde `use.typekit.net` (7 peticiones) **[O]** | Red del escenario B. |
| Terceros en total | `api.mapbox.com` (13), `events.mapbox.com` (2, telemetría de Mapbox), `use.typekit.net`/`p.typekit.net` (8), `static.cloudflareinsights.com` (1) **[O]** | Escenario B (`ev_b36b57b2…`). |

## 2. Flujo de datos

La interfaz es una SPA que consume tres endpoints JSON del mismo dominio **[O]** (rutas relativas a la URL base del atlas):

| Endpoint | Cuándo | Qué alimenta |
|---|---|---|
| `get-global-data/` | Al cargar | Textos de interfaz (microcopy), idioma (`language_code`), contenido del splash, títulos de ranking, tooltips. |
| `get-countries-data/` | Al cargar | Diccionario `countries` por ISO, lista `regions`, `max_values` (`data_cm15%`, `data_cm18%`, `data_members%`) y `am_legend_keys` (leyenda de edad legal). |
| `get-country-data/?slug={pais}` | Al seleccionar un país | Ficha del país (estadísticas, textos por sección, fuentes, "Last updated"). |

Implicaciones UX:
- **[O]** Todo el contenido editorial (etiquetas, tooltips, splash) viene del CMS vía `get-global-data`; la interfaz es "agnóstica" de texto → facilita traducciones (existen rutas `/en/`, etc.).
- **[O]** Al seleccionar un país se hace `history.pushState` a `{base}/{slug}/` → **cada país tiene URL propia** (compartible / indexable). **[I]** Al entrar directo a esa URL, un `setTimeout` lee `window.location` para abrir el país.
- **[O]** El color del mapa se recalcula en cliente: `setPaintProperty("countries-join","fill-color", …)` con una escala lineal desde 0 hasta el valor máximo del indicador (p. ej. 76 % para "Girls married by 18").
- **[O]** En modo **Regional Data** todos los países de una región se pintan con el valor regional (`data_r{cm18|cm15}`), no el nacional.

## 3. Estados y vistas en el código

Componentes identificados por nombre de clase **[O]**:

- `atlas-splash` — pantalla de bienvenida con título, introducción y botón **"Get started"** (se oculta con `display:none`, sin persistencia observada **[I]**).
- `map-sidebar` — panel izquierdo: búsqueda, capas, leyenda de fuente ("Data supplied by UNICEF").
- `ranking` — panel "Top 20" con pestañas **Under 18 Prevalence / Under 18 Burden** y botón **CLOSE PANEL**.
- `legend` — "Selected Data Layers", escala 0–máx o viñetas categóricas (estrategia nacional, alianzas, edad legal).
- `country-content` — ficha de país: `country-stats__preview` (tarjetas), `country-stats__donuts` (donas % a 15 y 18 años), `country-stats__table`, índice `country-content__toc` con pestañas por sección, `country-dropdown` para cambiar de país, "Last updated".
- Variantes móviles: `map-sidebar__mobile-header`, botones `info-toggle-mobile` y `chart-toggle-mobile`, `country-content--mobile`, `country-header--mobile`.
- `map-controls` — zoom +/– propios (usan `flyTo` ±1 nivel).
- Popup de Mapbox sin botón de cierre (`closeButton:false`) para el hover sobre países **[I]**.

## 4. Capas (toggles) disponibles

| ID | Etiqueta visible | Grupo | Tipo de leyenda |
|---|---|---|---|
| `data_cm18` | Girls married by 18 years (%) — **activa por defecto** | Child marriage prevalence rates | Escala continua verde |
| `data_cm15` | Girls married by 15 years (%) | Child marriage prevalence rates | Escala continua verde |
| `data_members` | Are there *Girls Not Brides* members? | Girls Not Brides Activity | Escala (n.º de miembros) |
| `data_ns` | Countries with a national strategy or plan | Girls Not Brides Activity | Categórica (tiene / en desarrollo) |
| `data_np` | Is there a *Girls Not Brides* National Partnership or coalition? | Girls Not Brides Activity | Categórica (alianza / coalición) |
| `data_am` | Age of marriage without consent or exceptions taken into account | Legal age of marriage | Categórica (18 sin excepciones / <18 / sin edad mínima / sin datos) |

**[O]** Las capas son **mutuamente excluyentes** (una sola `toggleType` a la vez); visualmente parecen interruptores independientes. Ver hallazgo UX‑02 en `02-hallazgos-ux-ui.md`.

## 5. Peso y rendimiento (observado en la carga)

- JS principal: **1,99 MB** sin minificar por chunks (un único bundle, sin code‑splitting) **[O]**.
- 201 banderas SVG solicitadas en la carga inicial aunque solo se ven al abrir el desplegable de países **[O]** (recursos) / **[I]** (no son necesarias al inicio).
- CSS: 2 hojas (≈61 kB en total) **[O]**.
- No hay service worker ni almacenamiento local (localStorage/sessionStorage/IndexedDB vacíos) **[O]** → no se recuerda el estado entre visitas (capa elegida, splash visto).

## 6. Limitaciones de esta capa del análisis

- `analyze_web_bundle` no completó el análisis semántico del bundle de 2 MB (límite interno de estados de alias); las rutas y endpoints se obtuvieron por lectura estática del código exportado. **[O]**
- La observación pasiva empezó después de la carga; las peticiones iniciales se registraron después en los escenarios (ver `04-escenarios-interaccion.md`). Tiempos medidos: `get-global-data` ≈ 0,2 s; `get-countries-data` ≈ 3,5 s (respuesta de 139–161 kB, 200 países) **[O]**.
- En una de las ejecuciones el clic automatizado en "Get started" no terminó en 10 s **[O]**; la causa no se determinó (puede ser del sitio o de la herramienta) **[?]**.
- La clave pública de Mapbox está embebida en el bundle; es la práctica normal para tokens `pk.` y no se reproduce aquí.

Evidencia REA: `ev_c306e16d…` (inspect_web_page), `ev_bbacd4ee…` (analyze_web_bundle, parcial), `ev_0333f5fb…` (export_web_scripts).
