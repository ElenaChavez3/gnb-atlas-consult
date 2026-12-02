# World Bank Gender Data Portal · *Women first married by age 15 or 18*: resumen ejecutivo

**URL:** https://genderdata.worldbank.org/en/indicator/sp-2024-fe-zs
**Fecha del análisis:** 27 de noviembre de 2026
**Método:** REA (inspección pasiva, exportación y lectura del bundle React, 7 escenarios automatizados en escritorio y móvil, captura de los JSON de datos).

![Mapa, edad 18](capturas/06-mapa-edad18.png)

## Qué es

Página de indicador del portal de género del Banco Mundial (AEM + React + Leaflet). Combina matrimonio antes de los **15** y de los **18** años con datos de UNICEF vía WDI. Ofrece cuatro vistas (Map, Trend, Bar, Scatterplot), filtros, tabla de datos, descarga (CSV, API, Databank, PDF, PNG), tour guiado, indicadores relacionados (fertilidad adolescente, anticoncepción, mortalidad materna) e historias de datos.

## Valoración general

Es una página **rica en datos y contexto**, con buenas piezas (año visible en las barras, tabla semántica, acceso a datos destacado, tour omitible), pero con **valores por defecto poco acertados** (edad 15, gráfico de tendencia vacío), **un filtro "most recent" que oculta datos existentes** y **barreras de accesibilidad importantes en sus controles principales**.

## Hallazgos clave

| # | Hallazgo | Tipo | Severidad |
|---|---|---|---|
| 1 | **"Most recent year available" muestra Niger como "2025 · N/A"**, y fecha en 2025 las 198 filas sin dato. El archivo de datos tiene 76,3 % (2012) para la edad 18. | Datos / UX | 🔴 |
| 2 | **Las pestañas de vista no son accesibles con teclado** (`tabIndex=-1` en todas) y **los filtros no aparecen en el árbol de accesibilidad**. | Accesibilidad | 🔴 |
| 3 | **Abre con la edad 15** en lugar de 18 (el indicador ODS de referencia). | UX | 🟠 |
| 4 | **La vista Trend abre casi vacía** ("World" tiene un único dato). | UX | 🟠 |
| 5 | **El tour enseña a leer datos con hover**, algo imposible en móvil y con teclado (y en móvil no hay tour). | UX / accesibilidad | 🟠 |
| 6 | **Microcopy que remite a una "details tab" inexistente.** | Contenido | 🟡 |
| 7 | **12 orígenes de terceros** (Adobe, Facebook, Everest…) y **no se vio banner de cookies**. | Privacidad | [?] verificar |

## Qué puede aprender el atlas GNB

1. **Valor + año en cada barra** ("61 % (2019)"): resuelve directamente su problema D-05 (Niger sin año).
2. **Tabla de datos siempre visible** bajo la visualización, con año y descarga de la selección.
3. **Tour omitible y con progreso**, en vez de un splash bloqueante; y **nunca** en enlaces directos.
4. **Indicadores relacionados** para dar contexto (fertilidad adolescente, educación).
5. Lo que **no** conviene copiar: defaults vacíos, depender del hover, pestañas sin teclado.

## Índice

| Documento | Contenido |
|---|---|
| [01 · Inventario](01-inventario-interfaz.md) | Estructura, vistas, tour, móvil |
| [02 · Hallazgos UX/UI](02-hallazgos-ux-ui.md) | 7 fortalezas, 8 hallazgos, priorización |
| [03 · Arquitectura técnica](03-arquitectura-tecnica.md) | AEM, React, datos, URL, terceros |
| [04 · Escenarios](04-escenarios-interaccion.md) | 7 escenarios REA e incidencias |
| [05 · Accesibilidad](05-accesibilidad.md) | Lo que está bien y 6 hallazgos |
| [06 · Contenido y datos](06-contenido-y-datos.md) | **Comparación de las tres fuentes** |
| [`capturas/`](capturas/) · [`evidencia/`](evidencia/) | 11 capturas; árbol de accesibilidad, JSON de datos y tour, escenarios |

## Limitaciones

Las pestañas no se pudieron activar por clic ni teclado en la automatización (las vistas se abrieron por URL); sin hover, sin cambio de año, sin lector de pantalla real; la ausencia de banner de cookies puede depender de la ubicación.
