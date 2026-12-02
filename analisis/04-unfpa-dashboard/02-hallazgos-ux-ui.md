# 02 · Hallazgos UX/UI

> Página: UNFPA — *World Population Dashboard* · Fecha: 2026-11-27
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar
> Severidad: 🔴 Alta · 🟠 Media · 🟡 Baja

## Fortalezas

| # | Fortaleza | Evidencia |
|---|---|---|
| F1 | **Contexto amplio**: el matrimonio infantil aparece junto a fecundidad adolescente, educación, decisión sobre la propia salud, mutilación genital. | **[O]** Pestañas y ficha. |
| F2 | **Fichas de país con URL propia** (`/data/world-population/NE`) y enlaces a otros dashboards del país. | **[O]** Captura 08. |
| F3 | **Niger sí aparece** con 76 % (rango 2006–2024): no se oculta el caso más grave, a diferencia de OWID y el Banco Mundial. | **[O]** Datos `sowp-map-data`. |
| F4 | **Multilingüe**: EN, ES, FR, AR. | **[O]** Cabecera. |
| F5 | **Descarga global** en XLSX, notas técnicas y descargo sobre fronteras. | **[O]** |
| F6 | **Perfiles agregados** por nivel de desarrollo para comparar. | **[O]** Captura 05. |

## Hallazgos

### 🟠 UN-01 · La leyenda del mapa no tiene cifras

**Qué pasa** **[O]**: la escala solo dice "Higher" y "Lower" (captura 04). No hay forma de saber, sin hover, qué valor representa cada tono (8 tonos de azul en los datos).

**Recomendación:** leyenda con cortes numéricos (0–10, 10–20 %…).

---

### 🟠 UN-02 · El periodo "2006–2024" esconde el año real de cada dato

**Qué pasa** **[O]**: título y ficha dicen "Child marriage by age 18, percent, **2006-2024**: 76" para Niger; su dato es de 2012 (según OWID/WDI). El rango de 18 años no informa de la vigencia de cada país.

**Recomendación:** año específico por país ("76 % (2012)"), como hace la vista de barras del Banco Mundial.

---

### 🟠 UN-03 · El estado no se puede compartir

**Qué pasa** **[O]**: elegir "Harmful Practices → Child marriage" no cambia la URL. Para mostrar este mapa a otra persona hay que darle instrucciones.

**Recomendación:** parámetros en la URL (`?indicator=child-marriage`) o URLs por indicador.

---

### 🟠 UN-04 · Cada cambio de indicador es una espera del servidor

**Qué pasa** **[O]**: cada pestaña o radio lanza un POST a `sowp-map-data` (~60 kB) y `sowp-charts-data`; en móvil aparece una capa bloqueante "Please wait…" (captura 07) que seguía visible 2 s después del toque.

**Recomendación:** precargar o cachear los datos del indicador (son pequeños) y cambiar el mapa en cliente.

---

### 🟠 UN-05 · Banner de privacidad sin opción de rechazar, y consentimiento concedido por defecto

**Qué pasa** **[O]**: el banner ofrece solo **"OK"** (captura 02). En la red, Google Consent Mode aparece como **`gcs=G111`** (todo concedido) ya en la carga inicial, antes de pulsar OK, y después se cargan píxeles de **Amazon, DoubleClick, The Trade Desk, Reddit, Bing, LinkedIn, Facebook**, más **Microsoft Clarity** (grabación de sesiones) y VWO. La herramienta de consentimiento (Usercentrics) se configuró como **fuera de región (`isOutsideRegion=true`, US)** para la ubicación de la prueba.

**[?]** Desde la UE el comportamiento puede ser distinto (con opción de rechazar). **Para una página sobre derechos de niñas y mujeres**, la carga publicitaria es un riesgo reputacional que conviene revisar.

**Recomendación:** botón "Rechazar" equivalente a "OK" en todas las regiones; no cargar píxeles publicitarios en páginas de datos.

---

### 🟡 UN-06 · Página sin estilos en la primera carga observada

**Qué pasa** **[O]**: en la primera captura (≈12 s tras abrir), la página se veía **sin CSS** (HTML plano, logo gigante, listas con viñetas; captura 01). En las ejecuciones siguientes cargó bien. **[?]** Causa (fallo transitorio de una hoja de estilos agregada o carga diferida).

---

### 🟡 UN-07 · Gráficos circulares para un solo porcentaje

**Qué pasa** **[O]**: en la ficha, "Births attended by skilled health personnel" se muestra como un *pie* 44/56 (captura 08). Un número grande o una barra de progreso comunica mejor un solo porcentaje.

---

### 🟡 UN-08 · Iconos laterales sin texto y título de ficha redundante

- La barra lateral izquierda tiene 4–9 iconos sin etiqueta visible **[O]**.
- El H1 de la ficha es "Niger Population 2025 - United Nations Population Fund" (repite el nombre de la organización, que es propio del `<title>`) **[O]**.

---

### 🟡 UN-09 · Imagen con URL rota

**[O]** Se solicita `https://sites/default/files/unfpa_global_sowp_portal/images/man-woman-revised-icon.jpg` (falta el dominio): la imagen no carga. Se repite 6 veces por carga.

## Matriz de priorización

| ID | Hallazgo | Severidad | Esfuerzo | Prioridad |
|---|---|---|---|---|
| UN-05 | Privacidad: solo "OK", G111 y píxeles publicitarios | 🟠 [?] | Medio | 1 |
| UN-01 | Leyenda sin cifras | 🟠 | Muy bajo | 1 |
| UN-02 | Periodo en lugar de año | 🟠 | Bajo | 1 |
| A-UN-01 | Mapa sin alternativa textual (ver 05) | 🟠 | Medio | 2 |
| UN-03 | Estado no compartible | 🟠 | Medio | 2 |
| UN-04 | Esperas del servidor | 🟠 | Medio | 2 |
| UN-09 | Imagen rota | 🟡 | Muy bajo | 3 |
| UN-07 | Pie para un solo valor | 🟡 | Bajo | 3 |
| UN-08 | Iconos sin texto, H1 redundante | 🟡 | Bajo | 3 |
| UN-06 | Carga sin estilos | 🟡 [?] | — | Verificar |
