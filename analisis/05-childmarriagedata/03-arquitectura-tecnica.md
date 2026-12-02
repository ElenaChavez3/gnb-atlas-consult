# 03 · Arquitectura técnica

> Página: https://childmarriagedata.org/ · Fecha: 2026-11-27
> Método: REA `inspect_web_page` + 5 escenarios con registro de red.
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar

## 1. Stack

| Capa | Tecnología | Evidencia |
|---|---|---|
| Framework | **Astro** (islas) con componentes **Vue 3** **[O]** | Rutas `/_astro/…`, `runtime-dom.esm-bundler`, `runtime-core.esm-bundler`, `client.*.js`. |
| Visualización | **D3** (módulos `projection`, `linear`, `band`; componentes `VizLineChart`, `VizPrevalenceWrapper`, `TimelineControl`, `CountryCard`) **[O]** | Nombres de los scripts. |
| CMS / API | `cms.childmarriagedata.org/api/…` **[O]**; recursos en Azure Blob (`sadapmcmmm.blob.core.windows.net`) **[O]** | Red. |
| Tipografía | Tusker Grotesk (autoalojada, subset) **[O]** | Recursos. |
| Analítica | GA4 (`G-E70YKWNRRJ`) vía GTM, **Hotjar** (sitio 1430910, grabación de sesiones muestreada) **[O]** | Red. |
| Accesibilidad | Módulo `keyboard.*.js` **[O]** (gestión de teclado para componentes). | Scripts. |

**[O]** El HTML es estático (Astro) y solo se hidratan los componentes interactivos: la home carga 41 scripts pequeños en lugar de un bundle monolítico.

## 2. Datos

| Petición | Tamaño | Contenido |
|---|---|---|
| `GET cms…/api/data-countries` | ~507 kB | 248 entidades; por país, series de `prevalence` con `{info, value, unit, period, year, age}`, incluidas tendencias de UNICEF y **proyecciones a 2030** (`period: "future"`). |
| `GET cms…/api/carto-countries` | ~308 kB | Geometrías para el globo. |

Ejemplo para Niger **[O]**: serie "UNICEF analysis, trend": 84,6 % (1987) → 80,4 (1992) → 76,5 (1997) → 78,4 (2002) → 75,6 (2007) → **76,3 (2012)**, más la proyección.

**[O]** En la página de Niger, `data-countries` se pidió **dos veces**.

## 3. URLs

- `/country-profiles/{país}/`, `/country-profiles/{subregión}` **[O]**.
- Anclas internas (`#compare`, `#home-data-intro`) **[O]**.
- **[?]** Si las selecciones de los gráficos (países comparados) se reflejan en la URL.

## 4. Privacidad

- **[O]** GA4 y Hotjar cargan en la primera visita; no se vio banner de consentimiento en ninguna captura.
- **[?]** Comportamiento desde la UE.

## 5. Limitaciones

- No se analizó el contenido de los bundles; el stack se deduce de los nombres de módulos y rutas.
- No se probó la interacción del globo ni de Global Trends.
