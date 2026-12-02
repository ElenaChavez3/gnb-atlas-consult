# 02 · Hallazgos UX/UI

> Página: Our World in Data — *Share of women who were married by age 18* · Fecha: 2026-11-27
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar
> Severidad: 🔴 Alta · 🟠 Media · 🟡 Baja

## Fortalezas (referentes de buenas prácticas)

| # | Fortaleza | Evidencia |
|---|---|---|
| F1 | **Todo el estado vive en la URL** (vista, año, rango): cualquier vista se comparte o se cita exacta. | **[O]** URLs de los escenarios G1–G3. |
| F2 | **Múltiples vistas del mismo dato** (mapa, tabla, línea + 4 tipos) con un clic; la tabla es la alternativa accesible al mapa. | **[O]** Capturas 03–05. |
| F3 | **Comparación temporal nativa**: línea de tiempo, time-lapse y **mapas lado a lado** para un rango. | **[O]** Capturas 08–11. |
| F4 | **Transparencia sobre la vigencia del dato**: nota explícita sobre qué año se muestra, iconos ⓘ en la tabla junto a los valores de otro año y "No data" diferenciado con trama. | **[O]** Capturas 02, 03. |
| F5 | **Reutilización de primer nivel**: PNG, SVG (con opción optimizada para Wikipedia), CSV, API, embed, citas con botón copiar, licencia CC BY. | **[O]** Capturas 06–07; árbol de accesibilidad. |
| F6 | **Definición visible bajo el título** ("Women aged 20-24, who were married or in a union before…"), sin necesidad de abrir tooltips. | **[O]** Captura 02. |
| F7 | **Etiquetado directo** en el gráfico de líneas (nombre al final de cada serie, sin leyenda que descifrar). | **[O]** Captura 04. |
| F8 | **Accesibilidad sólida en los controles** (pestañas reales, deslizadores con instrucciones de teclado, casillas con nombre). Ver [`05-accesibilidad.md`](05-accesibilidad.md). | **[O]** |
| F9 | **Mide el uso**: eventos de interacción (`event_action`, `event_target`) en la analítica. | **[O]** Red. |

## Hallazgos

### 🟠 OW-01 · El título dice "2025", pero casi ningún país tiene datos de 2025

**Qué pasa** **[O]**: el título del mapa es "Share of women… **2025**". En los datos, solo **3 de 153** entidades tienen valor de 2025 (Bangladesh, Libia, Singapur); **129** muestran un valor de 2015–2024 y **21** quedan como "No data" porque su último dato es anterior a 2015. La nota que lo explica está en letra pequeña bajo el gráfico.

**Por qué importa:** un periodista o un responsable de políticas puede citar "en 2025, el 61 % en República Centroafricana" cuando el dato es de 2019.

**Recomendación:** título "Último dato disponible (2015–2025)" o similar, y mostrar el año del dato en el tooltip o la etiqueta de cada país (la tabla ya lo hace con ⓘ).

---

### 🟠 OW-02 · Países con alta prevalencia desaparecen del mapa actual

**Qué pasa** **[O]**: **Niger**, con el valor histórico más alto (83,5 % en 1992; 76,3 % en 2012), aparece rayado como **"No data"** en el mapa de 2025 (captura 02), porque su último dato tiene más de 10 años. El ranking lateral del mapa empieza en República Centroafricana (61 %).

**Por qué importa:** la regla técnica (tolerancia de 10 años) es defendible, pero el resultado visual sugiere que en Niger "no hay problema" o "no se sabe", cuando es probablemente el país más afectado. Es exactamente el caso opuesto al atlas de GNB (ver comparación en [`06-contenido-y-datos.md`](06-contenido-y-datos.md)).

**Recomendación:** para países sin dato reciente, mostrar el último valor con una trama o transparencia ("dato de 2012") en lugar de vaciarlo, o al menos un tooltip que diga "último dato: 76,3 % (2012)".

---

### 🟡 OW-03 · El mapa ocupa poco espacio, sobre todo en móvil

**Qué pasa** **[O]**: en escritorio el mapa comparte la tarjeta con el selector lateral (~30 %); en móvil ocupa ~1/4 de la pantalla (captura 13), y los países pequeños de África occidental (la región más afectada) son difíciles de distinguir y tocar.

**Recomendación:** en móvil, ofrecer "Zoom to → Africa" de forma más visible, o abrir directamente en la región con más datos; permitir pellizcar para hacer zoom **[?]** (no verificado).

---

### 🟡 OW-04 · Selección por defecto en la vista de líneas sin explicación

**Qué pasa** **[O]**: la vista Line abre con Bangladesh, Nepal, India y Pakistán. No se indica por qué esos países (Asia del Sur, descenso pronunciado).

**Recomendación:** un subtítulo breve ("Ejemplo: Asia del Sur, donde la prevalencia cayó más rápido") o abrir con los 5 países de mayor prevalencia del mapa, para mantener la coherencia entre vistas.

---

### 🟡 OW-05 · Pestañas y controles solo con icono en móvil

**Qué pasa** **[O]**: en móvil las pestañas pasan a ser iconos (tabla, globo, línea) sin texto (capturas 13–15). Sí tienen nombre accesible ("Table", "Map", "Line").

**Recomendación:** mantener etiquetas cortas visibles si cabe, o una etiqueta bajo el icono activo.

---

### 🟡 OW-06 · El banner de cookies tapa las acciones en móvil

**Qué pasa** **[O]**: el banner ocupa ~25 % de la pantalla móvil y cubre Download/Share hasta que se responde (captura 12). En escritorio cubre la leyenda del mapa (captura 01).

**Recomendación:** banner más compacto en móvil (dos botones en línea, texto de una frase).

---

### 🟡 OW-07 · Cabecera de la tabla truncada en móvil

**Qué pasa** **[O]**: el nombre de la columna se corta ("Women who were first mar…") y obliga a desplazarse en horizontal (captura 14).

**Recomendación:** nombre corto de columna ("% casadas antes de 18") con la definición completa en un ⓘ.

---

### 🟡 OW-08 · Página pesada

**Qué pasa** **[O]**: un único módulo JS `owid.mjs` de **3,6 MB**, más GTM/GA, Sentry y Cloudflare Insights. Los datos en sí son ligeros (≈7 kB por indicador vía `api.ourworldindata.org`).

**Recomendación:** dividir el código por vista (cargar Marimekko o Slope solo bajo demanda).

## Matriz de priorización

| ID | Hallazgo | Severidad | Esfuerzo | Prioridad |
|---|---|---|---|---|
| OW-01 | Título "2025" con datos de 2015–2024 | 🟠 | Bajo | 1 |
| OW-02 | Países con dato antiguo desaparecen | 🟠 | Medio | 1 |
| OW-03 | Mapa pequeño en móvil | 🟡 | Medio | 2 |
| OW-04 | Selección por defecto sin explicar | 🟡 | Muy bajo | 2 |
| OW-06 | Banner de cookies en móvil | 🟡 | Bajo | 3 |
| OW-05 | Pestañas solo icono en móvil | 🟡 | Bajo | 3 |
| OW-07 | Cabecera de tabla truncada | 🟡 | Muy bajo | 3 |
| OW-08 | Peso del JS | 🟡 | Alto | 4 |
