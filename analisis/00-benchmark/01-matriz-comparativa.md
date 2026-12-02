# 01 · Matriz comparativa

> Benchmark del Child Marriage Atlas de Girls Not Brides frente a cuatro referentes · Fecha: 2026-11-30
> Base: los análisis REA de cada página (carpetas `01`–`05`). Cada puntuación remite a hallazgos documentados.

## Páginas comparadas

| Código | Página | Tipo | Análisis |
|---|---|---|---|
| **GNB** | Girls Not Brides — Child Marriage Atlas | **Objetivo** | [01-gnb-atlas](../01-gnb-atlas/00-resumen.md) |
| **OWID** | Our World in Data — Share of women married by 18 | Referente (herramienta de datos) | [02-owid-grapher](../02-owid-grapher/00-resumen.md) |
| **WB** | World Bank Gender Data Portal — indicador 15/18 | Referente (portal estadístico) | [03-wb-genderdata](../03-wb-genderdata/00-resumen.md) |
| **UNFPA** | UNFPA — World Population Dashboard | Referente (dashboard institucional) | [04-unfpa-dashboard](../04-unfpa-dashboard/00-resumen.md) |
| **CMDP** | UNICEF — The Child Marriage Data Portal | Referente (portal temático) | [05-childmarriagedata](../05-childmarriagedata/00-resumen.md) |

## Escala

| Puntos | Significado |
|---|---|
| 5 | Referente: buena práctica a imitar |
| 4 | Bueno, con detalles menores |
| 3 | Aceptable, con fricciones claras |
| 2 | Deficiente: problemas que afectan a la tarea |
| 1 | Bloqueante o ausente |
| — | No aplica a la página analizada |

> Las puntuaciones son **juicio experto basado en evidencia observada** (capturas, árbol de accesibilidad, red, código), no una medición con usuarias. Todos los criterios pesan lo mismo.

## Matriz

| # | Criterio | GNB | OWID | WB | UNFPA | CMDP |
|---|---|:-:|:-:|:-:|:-:|:-:|
| 1 | Primera impresión y entrada | **1** | 4 | 3 | 2 | 4 |
| 2 | Navegación y arquitectura de información | 3 | **5** | 3 | 2 | 4 |
| 3 | Legibilidad del mapa (leyenda, encuadre, comparación) | 3 | **4** | 3 | 2 | 2 |
| 4 | Vigencia y transparencia del dato | **1** | 3 | 3 | 2 | **5** |
| 5 | Ficha de país (profundidad y contexto) | 4 | — | — | 3 | **5** |
| 6 | Interacción y controles | 2 | **5** | 2 | 2 | 4 |
| 7 | Vistas alternativas (tabla, tendencia, barras) | **1** | **5** | 4 | 2 | 4 |
| 8 | Compartir y reutilizar (URL, descarga, embed, API) | 2 | **5** | 4 | 3 | 3 |
| 9 | Experiencia móvil | 3 | 3 | 2 | 2 | **4** |
| 10 | Accesibilidad | **1** | 4 | 2 | 3 | **5** |
| 11 | Rendimiento percibido | 2 | 3 | 3 | 2 | 3 |
| 12 | Privacidad (observada desde EE. UU.) | **4** | 3 | 2 | 1 | 3 |
| 13 | Cobertura temática (prevalencia, acción, compromisos, leyes) | **5** | 1 | 2 | 3 | 4 |
| 14 | Calidad y precisión del contenido | 2 | 4 | 3 | 3 | 4 |
| | **Media** | **2,43** | **3,77** | **2,77** | **2,29** | **3,86** |
| | **Posición** | 4.ª | 2.ª | 3.ª | 5.ª | 1.ª |

## Justificación por criterio

### 1 · Primera impresión y entrada
| | Puntos | Por qué |
|---|:-:|---|
| GNB | 1 | Splash bloqueante en cada visita, también en enlaces directos; vacío 1–3 s; falta el titular (bug `title`/`heading`). |
| OWID | 4 | El gráfico aparece directamente; solo el banner de cookies (con opción de rechazar) tapa la leyenda. |
| WB | 3 | Tour de 6 pasos al llegar, pero omitible y con progreso. |
| UNFPA | 2 | Banner con un solo botón "OK"; una carga observada sin CSS. |
| CMDP | 4 | Hero potente y no bloqueante ("Every 3 seconds…"); el número de fondo no se explica. |

### 2 · Navegación y arquitectura de información
| | | |
|---|:-:|---|
| GNB | 3 | Tres zonas claras y URL por país; pero las capas parecen combinables y no lo son, y el ranking tapa el mapa. |
| OWID | 5 | Pestañas de vista, estado completo en la URL, documentación debajo. |
| WB | 3 | "Jump to" útil; pestañas no operables por teclado y valores por defecto poco acertados. |
| UNFPA | 2 | Pestañas temáticas que recargan datos; el indicador no se refleja en la URL. |
| CMDP | 4 | Secciones claras, URLs por país y región; mensajes clave escondidos en un carrusel. |

### 3 · Legibilidad del mapa
| | | |
|---|:-:|---|
| GNB | 3 | Leyenda con escala 0–máx.; pero los paneles tapan América Latina y en modo Regional el mapa casi no se ve. |
| OWID | 4 | 8 tramos numéricos, trama para "No data", comparación lado a lado; tramos claros poco distinguibles. |
| WB | 3 | Leyenda numérica; paleta dorada con grises cercanos. |
| UNFPA | 2 | Leyenda "Higher ↔ Lower" sin cifras. |
| CMDP | 2 | Globo 3D: media Tierra a la vez, se maneja arrastrando, sin leyenda visible. |

### 4 · Vigencia del dato (caso testigo: Niger, último dato de 2012)
| | | |
|---|:-:|---|
| GNB | 1 | "76 %", primera del Top 20, **sin año** en ninguna parte; la API ni siquiera tiene campo de año. |
| OWID | 3 | Nota explícita y año por celda en la tabla, pero **oculta a Niger** ("No data") en el mapa actual. |
| WB | 3 | Año en la tabla y en las barras ("61 % (2019)"), pero tabla con "2025 · N/A" para Niger. |
| UNFPA | 2 | Rango "2006–2024" en lugar del año de cada país. |
| CMDP | 5 | "76 % in 2012, which is the latest available value". |

### 5 · Ficha de país
| | | |
|---|:-:|---|
| GNB | 4 | Donas + tabla + 7 preguntas narrativas (impulsores, compromisos, gobierno, marco legal, alianzas); contenido en pestañas y zoom excesivo. |
| OWID / WB | — | La página analizada es de indicador, no de país. |
| UNFPA | 3 | Panorama amplio de salud y derechos; gráficos circulares para valores únicos. |
| CMDP | 5 | Tendencia, desigualdades, mapa subnacional, consecuencias en la vida de las niñas, comparación. |

### 6 · Interacción y controles
| | | |
|---|:-:|---|
| GNB | 2 | Switches que actúan como radios; la pestaña Burden no cambia el mapa. |
| OWID | 5 | Línea de tiempo, time-lapse, rangos, selección de países, todo coherente. |
| WB | 2 | Pestañas no operables por teclado; Trend abre casi vacío. |
| UNFPA | 2 | Esperas del servidor en cada cambio. |
| CMDP | 4 | Controles claros; el globo por arrastre como vista principal. |

### 7 · Vistas alternativas
| | | |
|---|:-:|---|
| GNB | 1 | Solo mapa + Top 20; sin tabla, tendencia ni descarga. |
| OWID | 5 | Mapa, tabla, línea, barras, dumbbell, slope, marimekko. |
| WB | 4 | Mapa, tendencia, barras, dispersión + tabla. |
| UNFPA | 2 | Mapa y fichas; tabla solo en XLSX. |
| CMDP | 4 | Tabla y texto por gráfico; tendencias y desigualdades. |

### 8 · Compartir y reutilizar
| | | |
|---|:-:|---|
| GNB | 2 | URL por país; sin estado de capa en la URL, sin descarga. |
| OWID | 5 | URL con estado completo, PNG/SVG, CSV, API, embed, citas. |
| WB | 4 | CSV, API, Databank, PDF, PNG, URL con estado. |
| UNFPA | 3 | XLSX global, PDF, URL por país; estado no compartible. |
| CMDP | 3 | URLs por país y región, Data centre; "Options" no verificado. |

### 9 · Móvil
| | | |
|---|:-:|---|
| GNB | 3 | Interfaz móvil propia; iconos sin etiqueta; sin enlace al sitio. |
| OWID | 3 | Funciona; mapa pequeño, banner de cookies grande. |
| WB | 2 | La visualización empieza debajo del pliegue; botones flotantes la tapan. |
| UNFPA | 2 | Capa "Please wait…" bloqueante. |
| CMDP | 4 | Perfil bien adaptado. |

### 10 · Accesibilidad
| | | |
|---|:-:|---|
| GNB | 1 | Switches sin teclado, sin nombre y con estado falso; botones (?) sin nombre; sin alternativa al mapa. |
| OWID | 4 | Pestañas, deslizadores y casillas correctos; formas del mapa sin nombre. |
| WB | 2 | Pestañas con `tabIndex=-1`; filtros ausentes del árbol de accesibilidad. |
| UNFPA | 3 | Radios y botones con nombre; sin `main`, sin alternativa al mapa. |
| CMDP | 5 | Texto + tabla + metodología por gráfico; landmarks, combobox, pestañas semánticas. |

### 11 · Rendimiento percibido
| | | |
|---|:-:|---|
| GNB | 2 | Bundle de 2 MB, 201 banderas al inicio, datos en ~3,5 s; el splash vacío lo hace visible. |
| OWID | 3 | Bundle de 3,6 MB, pero datos de 7 kB. |
| WB | 3 | Bundle React de 1,9 MB + dos jQuery; datos estáticos de 22 kB. |
| UNFPA | 2 | Viaje al servidor en cada cambio de indicador. |
| CMDP | 3 | Islas Astro ligeras, pero 507 kB de datos pedidos dos veces. |

### 12 · Privacidad (desde una ubicación de EE. UU.)
| | | |
|---|:-:|---|
| GNB | 4 | Solo Cloudflare Web Analytics y telemetría de Mapbox. |
| OWID | 3 | Banner con rechazo; GA sigue con parámetros de Consent Mode (valores no verificables); Sentry. |
| WB | 2 | 12 terceros (Adobe, Facebook, Everest…), sin banner visible. |
| UNFPA | 1 | Solo "OK", consentimiento `G111` por defecto, 44 terceros con píxeles publicitarios y grabación de sesiones. |
| CMDP | 3 | GA4 + Hotjar sin banner visible. |

### 13 · Cobertura temática
| | | |
|---|:-:|---|
| GNB | 5 | **Única** con estrategias nacionales, alianzas, edad legal y fichas sobre compromisos y acción del gobierno. |
| OWID | 1 | Un solo indicador de prevalencia. |
| WB | 2 | Prevalencia 15/18 + indicadores relacionados. |
| UNFPA | 3 | Contexto amplio de salud y derechos; matrimonio infantil como un indicador más. |
| CMDP | 4 | Prevalencia, tendencias, desigualdades, consecuencias y progreso hacia el ODS; sin dimensión de políticas. |

### 14 · Calidad del contenido
| | | |
|---|:-:|---|
| GNB | 2 | Tooltip de 18 años que define el de 15, errata "Colalition", años de fuente incoherentes, dato legal de México por validar. |
| OWID | 4 | Riguroso; título "2025" engañoso. |
| WB | 3 | Remite a una "details tab" inexistente; texto del tour desalineado. |
| UNFPA | 3 | Correcto pero impreciso (periodos, leyenda). |
| CMDP | 4 | Mensajes claros y con datos; contador sin explicación. |

## Lectura de la matriz

- **GNB queda 4.º de 5 en la media**, pero es **el primero en cobertura temática** (13) y en privacidad (12). Su contenido es el más valioso para incidencia política; su experiencia de uso es la que más lo frena.
- **Las mayores brechas de GNB** (diferencia con el mejor referente): entrada (−3), vigencia (−4), vistas alternativas (−4), accesibilidad (−4), interacción (−3), compartir (−3).
- **No hay un referente único**: OWID lidera en herramientas analíticas y reutilización; CMDP en vigencia, accesibilidad y ficha de país.
