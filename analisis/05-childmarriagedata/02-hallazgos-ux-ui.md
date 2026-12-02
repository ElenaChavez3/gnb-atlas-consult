# 02 · Hallazgos UX/UI

> Página: The Child Marriage Data Portal (UNICEF) · Fecha: 2026-11-27
> Evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar
> Severidad: 🔴 Alta · 🟠 Media · 🟡 Baja

## Fortalezas (el mejor referente para el atlas GNB)

| # | Fortaleza | Evidencia |
|---|---|---|
| F1 | **Vigencia del dato explícita en lenguaje natural**: "76% in 2012, which is the latest available value"; el mapa subnacional indica "Data refer to 2012, the latest year with available data". **Es la única de las cinco páginas que resuelve bien el caso de Niger.** | **[O]** Árbol de accesibilidad del perfil. |
| F2 | **Cada gráfico tiene texto + tabla + metodología** ("Show data table", "About the data"). | **[O]** |
| F3 | **Perfil de país profundo y humano**: desigualdades (rural/urbano, riqueza, educación), mapa subnacional y consecuencias en la vida de las niñas (educación, maternidad, empleo, autonomía, violencia). | **[O]** Captura 05. |
| F4 | **Enfoque en el ODS 5.3**: antes/ahora/2030, con proyecciones según el ritmo de progreso. | **[O]** Capturas 02, 06. |
| F5 | **URLs limpias y legibles** por país y región (`/country-profiles/niger/`, `/country-profiles/western-africa`). | **[O]** |
| F6 | **Narrativa editorial potente**: titulares grandes, mensajes clave en el carrusel ("India alone accounts for one third…"). | **[O]** Capturas 01–03. |
| F7 | **Alternativas al globo**: combobox de búsqueda y lista de 22 subregiones. | **[O]** Captura 04. |
| F8 | **Versión móvil cuidada.** | **[O]** Captura 07. |

## Hallazgos

### 🟠 CM-01 · El globo 3D dificulta la comparación global

**Qué pasa** **[O]**: en Country profiles solo se ve **media Tierra a la vez** (centrada en África/Europa) y hay que arrastrar para ver el resto (captura 04). No hay vista plana ni leyenda de la escala de color visible en la captura.

**Por qué importa:** el globo es atractivo pero, a diferencia de un mapa plano, impide ver de un vistazo dónde se concentra el problema y comparar continentes.

**Recomendación:** botón para pasar a mapa plano, leyenda con cortes numéricos y, al menos, la vista inicial centrada donde está la mayor prevalencia (como ya hace).

---

### 🟠 CM-02 · El contador "Every 3 seconds… so far today" es efectista y no se explica

**Qué pasa** **[O]**: un número que crece en tiempo real ("2,401 so far today") en todas las páginas interiores; en la home aparece como cifra gigante de fondo sin etiqueta (captura 01). En Global Trends se mostró como **una caja naranja vacía** (captura 06). **[I]** Se calcula en el cliente a partir de la media anual (no es un dato observado en tiempo real).

**Recomendación:** aclarar que es una estimación ("estimación basada en 12 millones al año"), y corregir el estado vacío.

---

### 🟡 CM-03 · Contenido clave dentro de un carrusel

**Qué pasa** **[O]**: los 7 mensajes de datos de la home están en un carrusel ("1/7") que hay que avanzar manualmente. Los carruseles suelen tener baja interacción más allá de la primera diapositiva **[I]**.

**Recomendación:** convertirlo en una sección con scroll (scrollytelling) o en una cuadrícula de tarjetas.

---

### 🟡 CM-04 · Herramientas analíticas limitadas frente a OWID/Banco Mundial

**[O]** No se observó línea de tiempo para el mapa, selección múltiple de países en un mismo gráfico desde la home, ni estado de la vista en la URL (más allá de la página de país). La descarga se concentra en el Data centre.

---

### 🟡 CM-05 · Peso de la página de país

**[O]** 68 scripts (módulos Astro/Vue/D3), `data-countries` (~507 kB) **descargado dos veces** en la página de Niger, más `carto-countries` (~308 kB) de geometrías. **Recomendación:** pedir solo los datos del país visitado y evitar la petición duplicada.

---

### 🟡 CM-06 · Analítica con grabación de sesiones y sin banner visible

**[O]** Google Analytics 4 y **Hotjar** (grabación de sesiones, muestreo `s=0.25`) cargan sin que se viera un banner de consentimiento en las capturas. **[?]** Puede depender de la región.

---

### 🟡 CM-07 · Sin selector de idioma visible

**[O]** No se vio selector de idioma en las páginas visitadas. Para un portal global de UNICEF sobre un tema que afecta sobre todo a África occidental y central, Asia del Sur y América Latina, la ausencia de FR/ES/AR limita el alcance **[I]**.

## Matriz de priorización

| ID | Hallazgo | Severidad | Esfuerzo | Prioridad |
|---|---|---|---|---|
| CM-01 | Globo 3D sin vista plana ni leyenda | 🟠 | Medio | 1 |
| CM-02 | Contador sin explicar y caja vacía | 🟠 | Bajo | 1 |
| CM-07 | Sin idiomas | 🟡 | Alto | 2 |
| CM-03 | Carrusel en la home | 🟡 | Medio | 3 |
| CM-05 | Datos duplicados y peso | 🟡 | Bajo | 3 |
| CM-06 | Hotjar y GA sin banner | 🟡 [?] | — | Verificar |
| CM-04 | Herramientas analíticas | 🟡 | Alto | 4 |
