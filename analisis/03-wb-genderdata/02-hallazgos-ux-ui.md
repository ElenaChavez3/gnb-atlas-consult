# 02 · Hallazgos UX/UI

> Página: World Bank Gender Data Portal — indicador de matrimonio antes de los 15/18 · Fecha: 2026-11-27
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar
> Severidad: 🔴 Alta · 🟠 Media · 🟡 Baja

## Fortalezas

| # | Fortaleza | Evidencia |
|---|---|---|
| F1 | **El gráfico de barras muestra el año de cada dato** ("61 % (2019)"): la mejor práctica de vigencia de las tres páginas analizadas. | **[O]** Captura 08. |
| F2 | **Tabla de datos semántica** (`table`, `columnheader`, `cell`) con columna de año, siempre visible bajo el gráfico. | **[O]** Árbol de accesibilidad. |
| F3 | **Acceso a datos en primer plano**: CSV, API, Databank, PDF, PNG y "Download selected input". | **[O]** Captura 01. |
| F4 | **Tour guiado** que se puede omitir, con progreso, Back/Next y contenido editable desde el CMS. | **[O]** Capturas 01–04. |
| F5 | **Estado en la URL** (`view`, `age`, `geos`). | **[O]** Escenarios. |
| F6 | **Contexto temático**: indicadores relacionados (fertilidad adolescente, anticoncepción, mortalidad materna) e historias de datos. | **[O]** |
| F7 | **Rigor**: aviso sobre correlaciones, descargo sobre fronteras, metadatos completos (limitaciones, relevancia, licencia). | **[O]** Captura 09; metadatos. |

## Hallazgos

### 🔴 WB-01 · "Most recent year available" oculta datos existentes y etiqueta los vacíos como 2025

**Qué pasa** **[O]**: con el filtro "Most recent year available", la tabla (vista por defecto, edad 15) muestra **"Niger · 2025 · N/A"**, y lo mismo ocurre con 198 filas "N/A", todas fechadas en 2025. Para la edad 18, el archivo de datos que carga la propia página tiene para Niger **76,3 % (2012)**; **[?]** no se verificó la tabla con edad 18, pero la regla parece la misma. **[I]** Hay una ventana máxima de antigüedad, igual que en OWID.

**Por qué importa:** "most recent year available" promete el último dato disponible, y en su lugar se esconde el caso más grave del mundo. Además, fechar un vacío con "2025" sugiere que se buscó y no hay dato en 2025, lo que confunde.

**Recomendación:** que "most recent" devuelva el último dato real con su año (como ya hace la vista de barras), y dejar vacía la celda de año cuando no hay dato.

---

### 🟠 WB-02 · La vista inicial muestra la edad 15, no la 18

**Qué pasa** **[O]**: el radio "By age 15" está marcado por defecto (escala 0–26 %). El indicador de referencia internacional (ODS 5.3.1) y el de las otras dos fuentes es "antes de los 18".

**Recomendación:** abrir con "By age 18", o mostrar ambos (p. ej. dos pequeños mapas o un conmutador visible en el título).

---

### 🟠 WB-03 · Trend abre con un gráfico casi vacío

**Qué pasa** **[O]**: la vista Trend selecciona por defecto "World", que tiene **un solo dato** (2022: 19,5 %). Se ve un eje 0–20 % y un punto aislado (captura 07).

**Recomendación:** abrir con un conjunto con series largas (p. ej. regiones o los 5 países de mayor prevalencia) o mostrar un mensaje: "World solo tiene un punto de datos; añade economías para ver tendencias".

---

### 🟠 WB-04 · El tour enseña a "pasar el ratón" como forma principal de leer datos

**Qué pasa** **[O]**: el paso 1 dice "*hover over the visualization to see the values*". El hover no existe en pantallas táctiles ni con teclado, y el tour no se muestra en móvil.

**Recomendación:** que los valores también aparezcan al tocar o enfocar, y mencionar la tabla de datos como alternativa.

---

### 🟡 WB-05 · Microcopy que remite a elementos inexistentes

- "*Please see details tab for indicator definitions…*": **no existe una pestaña "details"**; hay un enlace "View details and methodology" en el panel **[O]**.
- El tour habla de "Choose Economies"; la interfaz dice "Economy" / "+ Add Economy or Aggregate…" **[O]**.

**Recomendación:** alinear los textos con las etiquetas reales.

---

### 🟡 WB-06 · Móvil: la visualización queda fuera de la primera pantalla y los botones flotantes la tapan

**Qué pasa** **[O]**: en 390×844, la primera pantalla es solo título, enlaces y "Jump to"; el gráfico empieza abajo, parcialmente tapado por "Back To Top" y "FEEDBACK SURVEY" (capturas 10–11).

**Recomendación:** compactar el encabezado en móvil (acciones en un menú "⋯"), y ocultar "Back To Top" cerca del inicio.

---

### 🟡 WB-07 · Nombres truncados en el gráfico de barras

"Mozambi…", "Banglade…" **[O]** (captura 08). **Recomendación:** más ancho para las etiquetas o nombres en dos líneas.

---

### 🟡 WB-08 · Mucha carga de terceros

**[O]** Adobe Analytics/Target/Audience Manager (`omtrdc`, `demdex`), Everest (`everesttech`), **Facebook** (`connect.facebook.net`), Microsoft Application Insights, Scene7, `rum.hlx.page`. **[O]** No se observó banner de consentimiento durante las pruebas; **[?]** puede depender de la ubicación del visitante. Ver [`03-arquitectura-tecnica.md`](03-arquitectura-tecnica.md).

## Matriz de priorización

| ID | Hallazgo | Severidad | Esfuerzo | Prioridad |
|---|---|---|---|---|
| WB-01 | "Most recent" oculta datos y fecha vacíos en 2025 | 🔴 | Medio | 1 |
| A-WB-01 | Pestañas y filtros no accesibles (ver 05) | 🔴 | Medio | 1 |
| WB-02 | Edad 15 por defecto | 🟠 | Muy bajo | 1 |
| WB-03 | Trend vacío por defecto | 🟠 | Bajo | 2 |
| WB-04 | Dependencia del hover | 🟠 | Medio | 2 |
| WB-05 | Microcopy inconsistente | 🟡 | Muy bajo | 2 |
| WB-06 | Móvil: gráfico bajo el pliegue | 🟡 | Bajo | 3 |
| WB-07 | Etiquetas truncadas | 🟡 | Muy bajo | 3 |
| WB-08 | Terceros y consentimiento | 🟡 [?] | — | Verificar |
