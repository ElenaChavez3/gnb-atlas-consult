# Our World in Data · *Share of women who were married by age 18*: resumen ejecutivo

**URL:** https://ourworldindata.org/grapher/women-married-by-age-18
**Fecha del análisis:** 27 de noviembre de 2026
**Método:** REA (inspección pasiva, 5 escenarios automatizados en escritorio y móvil con registro de red, captura de la API de datos).

![Mapa](capturas/02-mapa-escritorio.png)

## Qué es

Una página de **un solo indicador** en la plataforma Grapher de OWID: % de mujeres de 20–24 años casadas o en unión antes de los 18, de 1985 a 2025, con datos de UNICEF/DHS vía el Banco Mundial. Ofrece mapa, tabla, línea y 4 tipos de gráfico más, línea de tiempo animada, descarga (PNG, SVG, CSV, API), embed y citas. **No cubre** acción gubernamental, compromisos ni marco legal.

## Valoración general

Es un **referente de buenas prácticas** en visualización de datos: estado compartible en la URL, vistas alternativas (incluida una tabla accesible), comparación temporal, transparencia metodológica y reutilización. Los problemas son de **comunicación de la vigencia del dato** y de detalle en móvil, no de bloqueos.

## Hallazgos clave

| # | Hallazgo | Tipo | Severidad |
|---|---|---|---|
| 1 | **El título dice "2025", pero solo 3 países tienen datos de 2025**; 129 muestran valores de 2015–2024. | Contenido | 🟠 |
| 2 | **Niger (76 % en 2012, el valor más alto) aparece como "No data"** en el mapa actual por la regla de 10 años. | UX / datos | 🟠 |
| 3 | **Las formas del mapa no tienen nombre accesible** (202 elementos vacíos para un lector de pantalla). | Accesibilidad | 🟠 |
| 4 | Mapa pequeño, pestañas solo con icono y banner de cookies invasivo **en móvil**. | UX móvil | 🟡 |
| 5 | **Se registra GA tras rechazar las cookies opcionales** (con parámetros de Consent Mode; valores no verificables con REA). | Privacidad | [?] verificar |

## Qué puede aprender el atlas GNB de esta página

1. **Estado en la URL** (`?layer=…&time=…`) para compartir vistas exactas.
2. **Vista de tabla** como alternativa accesible y descargable al mapa.
3. **Mostrar la vigencia del dato** (año por país e iconos de "dato de otro año").
4. **Descarga y embed** del mapa (PNG/SVG/CSV) para periodistas y organizaciones aliadas.
5. **Etiquetado directo** y definición del indicador visible bajo el título.
6. **Controles accesibles** (pestañas, deslizadores, casillas con nombre y estado real).

Y lo que **no** conviene copiar: borrar del mapa los países con datos antiguos.

## Índice

| Documento | Contenido |
|---|---|
| [01 · Inventario de interfaz](01-inventario-interfaz.md) | Estructura, vistas, móvil |
| [02 · Hallazgos UX/UI](02-hallazgos-ux-ui.md) | 9 fortalezas, 8 hallazgos, priorización |
| [03 · Arquitectura técnica](03-arquitectura-tecnica.md) | Stack, API, URL, analítica |
| [04 · Escenarios](04-escenarios-interaccion.md) | Pasos ejecutados con REA |
| [05 · Accesibilidad](05-accesibilidad.md) | Lo que está bien y 5 hallazgos |
| [06 · Contenido y datos](06-contenido-y-datos.md) | Vigencia del dato y **comparación con GNB** |
| [`capturas/`](capturas/) · [`evidencia/`](evidencia/) | 15 capturas; árbol de accesibilidad, JSON de la API, escenarios |

## Limitaciones

Sin hover (no disponible en REA), sin lector de pantalla real, sin revisar los desplegables de documentación. La búsqueda en el selector de la vista Línea no se pudo automatizar.
