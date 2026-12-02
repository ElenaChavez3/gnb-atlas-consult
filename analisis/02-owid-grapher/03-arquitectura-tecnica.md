# 03 · Arquitectura técnica

> Página: https://ourworldindata.org/grapher/women-married-by-age-18 · Fecha: 2026-11-27
> Método: REA `inspect_web_page` + escenarios `capture_browser_scenario` con registro de red.
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar

## 1. Stack

| Capa | Tecnología | Evidencia |
|---|---|---|
| Aplicación | **Grapher**, la herramienta de visualización de código abierto de OWID, servida como un módulo ES único `assets/owid.mjs` (**3,6 MB**) **[O]**. **[I]** React + MobX (repositorio público `owid/owid-grapher`; no se analizó el bundle). | Inventario de scripts. |
| Render | **SVG** (no canvas ni teselas): el mapa son 202 `graphics-symbol` en el árbol de accesibilidad **[O]**. | Árbol de accesibilidad. |
| Datos | API propia `api.ourworldindata.org/v1/indicators/{id}.data.json` + `.metadata.json` **[O]**. | Red. |
| Fuentes tipográficas | Autoalojadas en `ourworldindata.org` (8) **[O]**. | Recursos. |
| Analítica | **Google Tag Manager + GA4** (`G-RSY8NMC3MT`), **Cloudflare Web Analytics**, **Sentry** (monitorización de errores) **[O]**. | Red. |
| Geolocalización | `/api/detect-country` **[O]**. **[I]** Para personalizar (p. ej. resaltar el país de quien visita). | Red. |
| Almacenamiento local | Vacío en la primera visita **[O]**. | `storage`. |

## 2. Flujo de datos

| Petición | Tamaño / tiempo | Contenido |
|---|---|---|
| `GET /grapher/women-married-by-age-18` | 233 ms | HTML con la configuración del gráfico embebida **[I]**. |
| `owid.mjs` | 712 ms | Aplicación. |
| `indicators/1294865.data.json` | 7 kB · 230 ms | 438 observaciones `{entities[], years[], values[]}` en columnas, 153 entidades, 1985–2025. |
| `indicators/1294865.metadata.json` | 14 kB | Nombre, unidad, origen (WDI), periodicidad (180 días), entidades. |
| `indicators/900801.*` | 6 kB | "World region according to OWID" (para la columna de región de la tabla). |
| `dods.json`, `topicTagGraph.json` | 337 kB / 28 kB | Glosario de "details on demand" y grafo de temas del sitio **[I]**. |

**Formato columnar eficiente** **[O]**: todos los datos del indicador pesan 7 kB, frente a 139–161 kB del JSON de países del atlas GNB.

## 3. Estado y URL

**[O]** Cada interacción actualiza los parámetros de la URL sin recargar:

| Acción | URL resultante |
|---|---|
| Pestaña tabla | `?tab=table&time=latest` |
| Pestaña línea | `?tab=line` |
| Jump to 1985 | `?time=1985` |
| PageUp en el deslizador | `?time=1989` |
| End en el deslizador final | `?time=1989..latest` |
| Play | `?time=1989..1996` → `…2025` (se actualiza durante la animación) |

## 4. Analítica y consentimiento

- **[O]** Tras pulsar "Reject optional cookies", siguen saliendo peticiones a `google-analytics.com/g/collect`, con los parámetros de **Google Consent Mode** (`gcs`, `gcd`, `npa`, `dma`).
- **[?]** REA redacta los valores de los parámetros, así que no se puede confirmar si se envían en modo "denegado" (pings sin cookies, comportamiento esperado del Consent Mode avanzado) o no. **Se recomienda verificarlo manualmente** en DevTools (valor de `gcs`, p. ej. `G100` = denegado).
- **[O]** Se registran eventos de interacción (`ep.event_action`, `ep.event_target`, `ep.grapher_path`, `epn.percent_scrolled`).

## 5. Limitaciones

- No se ejecutó `analyze_web_bundle` sobre `owid.mjs` (3,6 MB); con el bundle de 2 MB de GNB ya se alcanzó el límite interno de REA, y para este análisis no aportaba información de UX adicional.
- La observación pasiva (`inspect_web_page`) excluyó 42 metadatos y 3 recursos de otros orígenes; los escenarios con red sí los registraron.
