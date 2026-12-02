# 01 · Inventario de la interfaz y arquitectura de información

> Página: World Bank Gender Data Portal — *Women who were first married by age 15 or 18 (% of women ages 20-24)*
> URL: https://genderdata.worldbank.org/en/indicator/sp-2024-fe-zs
> Capturas en [`capturas/`](capturas/) · Fecha: 2026-11-27

## 1. Qué es

Página de indicador del **Gender Data Portal** del Banco Mundial. Agrupa dos indicadores de WDI (matrimonio antes de los **15** y antes de los **18**) en una sola ficha, con cuatro vistas (Map, Trend, Bar, Scatterplot), filtros, tabla de datos, indicadores y contenidos relacionados. Fuente: UNICEF (vía WDI), licencia CC BY 4.0.

## 2. Estructura de pantalla (escritorio, 1440×900)

![Mapa, edad 18](capturas/06-mapa-edad18.png)

| Zona | Contenido |
|---|---|
| **Cabecera** | Breadcrumb "Open Data", logo WBG + "Gender Data Portal", buscador ("Examples: South Asia, time use, GBV, etc."), menú de 8 secciones. |
| **Encabezado del indicador** | Título (H1), subtítulo "Please see details tab for indicator definitions…", a la derecha: **Access data: CSV · API · Databank**, **Download image as: PDF · PNG**, Share, **Tour this page**. |
| **Jump to** | Economy Comparison · Data Table · Related Indicators · Related Content. |
| **Visualización** (~60 %) | Mapa Leaflet con zoom +/−, leyenda (0 %–máx.), descargo de responsabilidad sobre fronteras. |
| **Panel derecho** (~40 %) | Pestañas Map/Trend/Bar/Scatterplot · **Filter**: Age (radios 15/18), Year ("Most recent year available"), "Data missing for N economies", Source, "View details and methodology", Reset filters. |
| **Debajo** | Tabla de datos (Economy · Year · valor) con "Download selected input", Related Indicators (5), Related Content (4 historias), pie. |
| **Flotantes** | "Back To Top" y "FEEDBACK SURVEY" fijos abajo a la derecha. |

## 3. Arquitectura de información

```
Página de indicador (/en/indicator/sp-2024-fe-zs)
├─ Tour guiado (primera visita, escritorio): 6 pasos con Next/Back/Done y ×
├─ Acceso a datos: CSV · API · Databank · PDF · PNG · Share
├─ Vistas (?view=)
│  ├─ map          → mapa por país, filtros Age y Year
│  ├─ trend        → líneas; por defecto solo "World"; filtro "View and Add Economy By"
│  ├─ bar          → barras ordenadas con año entre paréntesis "61% (2019)"
│  └─ correlation  → dispersión frente a otro indicador (por defecto log PIB) + "Flip Axes"
├─ Filtros (?age=By+age+18, ?year=, ?geos=WLD…)
├─ Data Table → "Download selected input"
├─ Related Indicators: edad media al casarse, fertilidad adolescente, necesidad insatisfecha de anticoncepción, prevalencia anticonceptiva, mortalidad materna
└─ Related Content: 4 historias de datos / blogs
```

**Estado en la URL [O]**: `?age=By+age+18`, `?view=trend&geos=WLD`, `?view=bar`, `?view=correlation`.

## 4. Vistas

| Vista | Observación | Captura |
|---|---|---|
| **Map** | **Por defecto muestra la edad 15** (0–26 %), no la de 18. Paleta dorado → marrón, gris para "Data not available". Bajo el filtro: "Data missing for 99 economies" (96 con edad 18). | 01, 05, 06 |
| **Trend** | Por defecto solo **World**, que tiene **un único dato** (2022: 19,5 %): el gráfico aparece prácticamente vacío. | 07 |
| **Bar** | Barras horizontales con **valor y año** ("61 % (2019)"); nombres largos truncados ("Mozambi…", "Banglade…"). | 08 |
| **Scatterplot** | Frente a "GDP (current US$) as log"; aviso "The World Bank does not endorse any of the correlations…". Colores por región. | 09 |
| **Tabla** | Economy · Year · valor; columnas ordenables; **países sin dato aparecen con año "2025" y "N/A"**. | 03 |

## 5. Tour guiado

| Paso | Contenido (extraído de `indicator-tour-xf.model.json`) |
|---|---|
| 1 | Las cuatro vistas; "hover over the visualization to see the values". |
| 2 | Filtros y "View details and methodology" (resalta el panel). |
| 3 | Elegir economías ("Choose Economies"…). |
| 4 | Tabla de datos y "Download the Selected Input". |
| 5–6 | Descarga (CSV/PNG/PDF), indicadores relacionados, buscador. |

- **[O]** Se puede cerrar con × en cualquier momento; tiene Back/Next/Done e indicador de progreso.
- **[O]** El modelo tiene 8 pasos de contenido y el indicador visual muestra 6 puntos.
- **[O]** No aparece en móvil.

## 6. Móvil (390×844)

- **[O]** Título, enlaces de acceso a datos y "Jump to" ocupan toda la primera pantalla; **la visualización empieza debajo del pliegue** (capturas 10–11).
- **[O]** "Back To Top" y "FEEDBACK SURVEY" flotan sobre el contenido y tapan parte del gráfico.
- **[O]** Menú hamburguesa; un botón flotante con icono de lista (filtros **[I]**).

## 7. No verificado

- Tooltips al pasar el ratón (el tour indica que es la forma principal de ver valores).
- Cambio de año en el desplegable "Year".
- Contenido de "View details and methodology".
