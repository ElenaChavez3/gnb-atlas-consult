# 03 · Arquitectura técnica

> Página: https://genderdata.worldbank.org/en/indicator/sp-2024-fe-zs · Fecha: 2026-11-27
> Método: REA `inspect_web_page`, `export_web_scripts` + lectura estática del bundle, escenarios con registro de red.
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar

## 1. Stack

| Capa | Tecnología | Evidencia |
|---|---|---|
| CMS | **Adobe Experience Manager (AEM)** **[O]** | Rutas `/etc.clientlibs/…`, `/content/dam/…`, `/wbg/aem/service/…`. |
| Componente de indicador | **React** SPA embebida (`clientlib-react-gender-indicator-detail.js`, 1,9 MB) con React Router y axios **[O]** | Bundle exportado (`main.a8e0c26e.js`). |
| Mapa | **Leaflet** **[I]** (llamadas `setStyle({weight, color})` sobre capas) | Bundle. |
| Resto del sitio | jQuery (2 copias: 296 kB + 96 kB), Bootstrap, Popper, Swiper **[O]** | Scripts. |
| Tour | **Intro.js** **[I]** (`intro.min.js.map` dentro de `clientlib-base.js`), contenido desde AEM (`indicator-tour-xf.model.json`) **[O]** | Scripts y red. |
| Analítica y marketing | Adobe Analytics, Adobe Target, Adobe Audience Manager, Everest, Facebook, Microsoft Application Insights, AEM RUM **[O]** | Red de los escenarios. |

## 2. Datos

| Petición | Contenido |
|---|---|
| `/content/dam/sites/data/gender-data/data/data-gen/json/indicator.json` | Catálogo de indicadores. |
| `…/json/indicator-group.json` | Agrupaciones (p. ej. 15 + 18 en una ficha). |
| `…/data-gen/indicator/SP-M18-2024-FE-ZS.json` | **459 registros** `{countryId, date, value}`, 169 entidades, 1985–2025 (22 kB). |
| `…/SP-M18-2024-FE-ZS-meta.json` | Metadatos WDI: definición larga, relevancia, limitaciones, licencia CC BY 4.0. |
| `/wbg/aem/service/indicator-tour-xf.model.json` | Textos del tour (8 pasos). |
| `/content/dam/sites/data/gender-data/data/search/search-keywords.json` | Sugerencias del buscador. |

**[O]** Los datos son JSON estáticos servidos por el CMS (no hay API dinámica en la página). Los enlaces "API" y "Databank" llevan a los servicios de WDI.

## 3. Estado en la URL

| Parámetro | Valores observados |
|---|---|
| `view` | `map`, `trend`, `bar`, `correlation` |
| `age` | `By+age+18` |
| `geos` | `WLD` |
| Otros en el código | `year`, `year-range`, `groups`, `correlation`, `flip-axis`, `country`, `indicator` **[O]** |

## 4. Implementación de pestañas y filtros (relevante para accesibilidad)

```jsx
<li role="tab" id={"id_"+view} tabIndex="-1" aria-selected={active}
    aria-controls={view+"_tabpanel"} onClick={() => setView(view)}>
```
**[O]** Todas las pestañas tienen `tabIndex="-1"` y solo `onClick`. La única forma de cambiar de vista sin ratón es la URL. Los controles de filtro (radios Age, desplegable Year) **no aparecen en el árbol de accesibilidad** capturado **[O]** y no se pudieron localizar por rol en la automatización **[O]**; causa exacta **[?]**.

## 5. Terceros y privacidad

- **[O]** 12 orígenes de terceros en una carga, entre ellos `connect.facebook.net`, `dpm.demdex.net`, `cm.everesttech.net` (sincronización de identificadores publicitarios), `worldbank.tt.omtrdc.net` (Adobe Target, personalización/A-B).
- **[O]** No se vio banner de cookies en ninguna captura (escritorio ni móvil).
- **[?]** El banner o la carga de terceros pueden depender de la geolocalización; conviene verificarlo desde la UE.

## 6. Limitaciones

- No se ejecutó `analyze_web_bundle` (bundles de 1,9 MB; el análisis completo superó los límites de REA en la página 01).
- Las acciones de clic sobre las pestañas fallaron por tiempo de espera; las vistas se abrieron por URL.
