# 03 · Arquitectura técnica

> Página: https://www.unfpa.org/data/world-population-dashboard · Fecha: 2026-11-27
> Método: REA `inspect_web_page` + escenarios con registro de red y cuerpos de respuesta.
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar

## 1. Stack

| Capa | Tecnología | Evidencia |
|---|---|---|
| CMS | **Drupal** (jQuery 4 de `core/assets/vendor`, JS agregados en `sites/default/files/js/`) **[O]** | Scripts. |
| Mapa | **Raphaël 2.1.0** (SVG) **[O]**: el SVG declara "Created with Raphaël 2.1.0", una librería de 2012. | Árbol de accesibilidad. |
| Gráficos de ficha | **Google Charts** **[I]** (formato `cols/rows` con `role: "tooltip"` en `sowp-charts-data`). | Respuesta JSON. |
| Imágenes | `lazysizes` (carga diferida) **[O]** | Scripts. |
| Consentimiento | **Usercentrics** **[O]** | Red. |
| Analítica y marketing | GA4 (3 propiedades: `G-6NJ9F45Q61`, `G-8VRYE1MJGX`, `G-QCW55F38ZT` vía `mcb-tagging.unfpa.org`), GTM, Microsoft Clarity, VWO, Fundraise Up, Google Ads/DoubleClick, Amazon Ads, The Trade Desk, Reddit, Bing, LinkedIn, Facebook, Rubicon, AppNexus, Casale Media **[O]** | Red del escenario U1: **44 orígenes de terceros**. |

## 2. Datos

| Petición | Contenido |
|---|---|
| `POST /data/sowp-map-data` | Por indicador: `country_arr[{cat_id}][ISO2] = {name, description: "…: 76", color, url}`, más listas de países, regiones, `scale_color`. ~60 kB. **El color viene calculado del servidor.** |
| `POST /data/sowp-charts-data` | Valores de perfil (World/región) y datos de gráficos en formato Google Charts. ~6,5 kB. |
| `GET /api/visitor-geo` | Geolocalización del visitante **[O]**. |
| `SWOP-Data-2025.xlsx` | Descarga global. |

**[O]** El valor de cada país viaja como texto dentro de `description` ("Child marriage by age 18, percent, 2006-2024: 76"), no como número. **[I]** Esto dificulta reutilizar los datos y explica la leyenda sin cifras.

Cobertura de matrimonio infantil (18 años) **[O]**: 192 entidades en el mapa, **137 con valor**, 54 en gris ("Data not available").

## 3. Estado y URL

- **[O]** La pestaña y el indicador no se reflejan en la URL.
- **[O]** Fichas de país: `/data/world-population/{ISO2}`.
- **[O]** Versiones por idioma: `/es/`, `/fr/`, `/ar/`, `/tr/`.

## 4. Privacidad (detalle)

| Momento | Observación **[O]** |
|---|---|
| Carga inicial (antes de cualquier clic) | `GET …usercentrics…/cmp/en/US/…?isOutsideRegion=true`; GA4 con `gcs=G111`; `api/visitor-geo`. |
| Tras pulsar "OK" | Google Ads/Floodlight, Amazon `PageView`, Reddit `PageVisit`, The Trade Desk `realtimeconversion`, Microsoft Clarity `collect` (continuo), Bing, LinkedIn. |

**[?]** Desde una IP europea la configuración de Usercentrics podría mostrar opciones de rechazo y no conceder por defecto. Se recomienda repetir la prueba con VPN UE.

## 5. Defectos técnicos

- URL de imagen mal formada `https://sites/default/files/...` (6 peticiones fallidas por carga) **[O]**.
- Primera carga observada sin CSS **[O]** (no reproducido después).

## 6. Limitaciones

- No se analizó el JS agregado de Drupal (583 kB).
- No se abrió el XLSX descargable.
