# 01 · Inventario de la interfaz y arquitectura de información

> Página: Our World in Data — *Share of women who were married by age 18*
> URL: https://ourworldindata.org/grapher/women-married-by-age-18
> Capturas en [`capturas/`](capturas/) · Fecha: 2026-11-27

## 1. Qué es

Una página de un único indicador dentro de la plataforma **Grapher** de OWID. Muestra el porcentaje de mujeres de 20–24 años casadas o en unión antes de los 18 años, para 1985–2025, con fuente **UNICEF y DHS Program vía Banco Mundial (WDI)**. No es un atlas temático: es un gráfico de datos con varias vistas intercambiables, más documentación del indicador y herramientas de reutilización.

## 2. Estructura de pantalla (escritorio, 1440×900)

![Mapa](capturas/02-mapa-escritorio.png)

| Zona | Contenido |
|---|---|
| **Cabecera global del sitio** | Logo, Browse by topic, Data, Latest, Resources, About, buscador, Subscribe, Donate. |
| **Tarjeta del gráfico** (~70 % del ancho) | Título + año ("2025") + subtítulo con la definición, pestañas **Table / Map / Line / +4**, visualización, línea de tiempo con ▶, pie con fuente, nota metodológica, licencia CC BY, botones Download / Share / Full-screen. |
| **Selector de entidades** (~30 %) | "Select countries and regions": buscador, ordenar por, filtrar por tipo (All 208 / países / regiones), lista con casillas y valor + barra de fondo proporcional. |
| **Debajo del pliegue** | "What you should know about this indicator", "Sources and processing", "Reuse this work", citas, descarga y API de datos, pie del sitio. |

## 3. Arquitectura de información

```
Página del indicador
├─ Tarjeta del gráfico
│  ├─ Pestañas de vista: Table | Map (por defecto) | Line | +4 (Bar, Dumbbell, Slope, Marimekko)
│  ├─ Línea de tiempo: ▶ Play · deslizadores inicio/fin (1985–2025) · Jump to 1985/2025
│  │   └─ Rango (inicio ≠ fin) → mapas lado a lado "1989 vs. 2025"
│  ├─ Herramientas: Download (Visualization PNG/SVG | Data) · Share (Embed, Share via…, Copy image, Copy link) · Full-screen
│  ├─ Contextuales: "Zoom to…/World" (región del mapa), "Reset view", "Edit countries" (móvil, línea)
│  └─ Nota: "Where data for 2025 is unavailable, the value from the closest year between 2015 and 2024 is shown instead."
├─ Selector de entidades (cambia según la vista)
│  ├─ Mapa: "Select countries and regions" → ordenar, filtrar, casillas
│  ├─ Línea: "Add/remove countries and regions" + "Selection (4)" + Clear
│  └─ Tabla: filtro "Countries (244)" + buscador
└─ Documentación
   ├─ What you should know about this indicator (desplegables)
   ├─ Sources and processing (UNICEF/DHS vía WDI; pipeline de OWID)
   ├─ Reuse this work (CC BY), citas con botón copiar
   └─ Download / Data API (URL CSV, metadatos JSON, ejemplos de código)
```

**Estado en la URL [O]**: `?tab=table&time=latest`, `?tab=line`, `?time=1985`, `?time=1989..latest`, `?time=1989..2025`. Cualquier vista se puede compartir tal cual.

## 4. Vistas

| Vista | Comportamiento observado | Captura |
|---|---|---|
| **Mapa** (por defecto) | Coropleta SVG en 8 tramos (0–70 %+, paleta amarillo→marrón), "No data" con trama rayada. **Niger aparece como "No data" en 2025.** | 01, 02 |
| **Tabla** | 244 países y regiones: valor 2025, **minigráfico de tendencia** por fila, región OWID, columnas ordenables, iconos ⓘ junto a los valores que vienen de otro año. | 03 |
| **Línea** | Abre con **Bangladesh, Nepal, India y Pakistán preseleccionados** (Asia del Sur). Etiquetas directas al final de cada línea (sin leyenda aparte). | 04 |
| **+4** | Menú con Bar, Dumbbell, Slope, Marimekko. | 05 |
| **Rango temporal** | Dos mapas pequeños comparados (1989 vs. 2025) con una sola leyenda. | 10 |
| **Time-lapse** | ▶ anima el mapa año a año; la URL se actualiza durante la animación. | 11 |

## 5. Móvil (390×844)

| Estado | Observación | Captura |
|---|---|---|
| Inicial | El banner de cookies ocupa ~25 % inferior y tapa los botones de descarga. | 12 |
| Mapa | El mapa ocupa ~1/4 de la pantalla; pestañas solo con icono; selector "Zoom to…" en lugar de la lista lateral. | 13 |
| Tabla | Desplazamiento horizontal; la cabecera de la columna se trunca ("Women who were first mar…"). | 14 |
| Línea | Botón "Edit countries" sustituye al panel lateral. | 15 |

## 6. No verificado

- Tooltip al pasar el ratón sobre el mapa o la línea (REA no tiene acción "hover"). **[?]**
- Búsqueda en el selector en la vista de línea: el campo no se pudo localizar de forma estable en la automatización. **[?]**
- Contenido de los desplegables de documentación (no se abrieron). **[?]**
