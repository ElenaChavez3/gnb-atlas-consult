# 02 · Hallazgos UX/UI

> Página: Girls Not Brides — Child Marriage Atlas · Fecha: 2026-11-27
> Leyenda de evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar
> Severidad: 🔴 Alta (bloquea o desinforma) · 🟠 Media (fricción importante) · 🟡 Baja (mejora)

Los hallazgos de accesibilidad están en [`05-accesibilidad.md`](05-accesibilidad.md) y los de contenido/datos en [`06-contenido-y-datos.md`](06-contenido-y-datos.md).

---

## Fortalezas (conservar)

| # | Fortaleza | Evidencia |
|---|---|---|
| F1 | **Cada país tiene URL propia** (`/atlas/mexico/`), de modo que se puede compartir y enlazar desde campañas o informes. | **[O]** `history.pushState` en el código; escenarios B y D. |
| F2 | **El buscador filtra mientras se escribe** y muestra banderas; Enter abre la ficha. Es rápido para quien sabe qué país busca. | **[O]** Captura 10. |
| F3 | **La leyenda es dinámica** y cambia de escala o de tipo según la capa (0–76, 0–28, categórica). | **[O]** Capturas 06, 08, 09. |
| F4 | **Se citan las fuentes** (UNICEF, MICS/DHS) en los tooltips, el ranking y la ficha, y hay "Last updated". | **[O]** API y capturas. |
| F5 | **La ficha de país combina datos y relato**: donas + tabla + 7 preguntas guía con un lenguaje claro ("What drives child marriage in this country?"). | **[O]** Capturas 13–14. |
| F6 | **Todo el texto viene del CMS**, lo que facilita corregirlo y traducirlo. | **[O]** Endpoint `get-global-data`. |
| F7 | **Hay una versión móvil específica**, con paneles a pantalla completa y no un escritorio encogido. | **[O]** Capturas 17–19. |

---

## Hallazgos

### 🔴 UX-01 · El splash bloquea cada visita, sale incompleto y le falta el mensaje principal

**Qué pasa**
1. Aparece un modal en **cada carga**, también cuando alguien abre el enlace directo a un país (`/atlas/niger/`) **[O]** (capturas 02, 03, 12).
2. Durante ~1–3 s se ve **una caja blanca sin texto y un botón sin etiqueta** **[O]** (captura 02).
3. Cuando carga, **falta el titular** "*Every year, 12 million girls marry before the age of 18…*" **[O]** (captura 03). Causa **[O]** en el código: el componente lee `splash.title`, pero la API envía `splash.heading`. El mismo texto sí aparece en el panel de info móvil (captura 19).
4. No se recuerda que el splash ya se vio (no hay cookie ni localStorage) **[O]**.

**Por qué importa:** es la primera impresión, el mensaje más potente (12 millones) se pierde, y quien llega desde un enlace compartido a un país tiene que superar una barrera antes de ver lo que vino a buscar.

**Recomendación**
- Corregir el campo (`title` → `heading`), una corrección de una línea.
- No mostrar el splash en rutas de país; mostrarlo solo en la primera visita (localStorage).
- Renderizar el splash solo cuando el contenido esté listo, o con un *skeleton*.
- Otra opción: sustituir el modal por un banner o tarjeta no bloqueante sobre el mapa.

---

### 🟠 UX-02 · Las capas parecen interruptores independientes, pero son excluyentes

**Qué pasa:** cada capa tiene un *switch*, el control que en la convención de UI significa "activar/desactivar esta opción de forma independiente". Al activar una capa, la anterior se apaga sola **[O]** (capturas 06→08→09). No hay ningún texto que lo explique.

**Por qué importa:** el modelo mental de "puedo combinar capas" (p. ej., prevalencia + estrategia nacional) se rompe. Además, apagar la capa activa no tiene un efecto claro **[?]**.

**Recomendación:** usar **botones de opción (radio) o una lista de selección única** con estado "seleccionado" visible, o bien permitir combinar capas de verdad (coropleta + patrón o símbolo para las categóricas). Agrupar con la etiqueta "Ver en el mapa:".

---

### 🟠 UX-03 · El ranking "Burden" y el mapa muestran cosas distintas a la vez

**Qué pasa:** al cambiar a *Under 18 Burden* (números absolutos: India 222,4 M) el mapa **sigue pintando prevalencia en %** y la leyenda sigue diciendo "Girls married by 18 years (%)" **[O]** (captura 05). El ranking y el mapa no están vinculados.

**Por qué importa:** la persona usuaria puede leer el color del mapa como si fuera el dato del ranking. Prevalencia (%) y carga (n.º absoluto) cuentan historias muy distintas (Niger es 1.º en % pero 16.º en absoluto).

**Recomendación:** que la pestaña del ranking cambie también la capa del mapa (o muestre círculos proporcionales para *burden*), o rotular el panel con claridad: "Este ranking no cambia el mapa".

---

### 🟠 UX-04 · El modo "Regional Data" apenas se distingue y su leyenda no corresponde

**Qué pasa:** con *Regional Data* + 15 años, el mapa queda casi gris, con tonos verdes muy tenues **[O]** (captura 07). La leyenda sigue mostrando la escala nacional 0–28, mientras que el máximo regional en los datos es 10 (`data_rcm15%` máx. = 10) **[O]** (API). **[I]** La escala no se reajusta al modo regional, por eso el contraste es tan bajo. Tampoco aparecen etiquetas ni contornos de región.

**Recomendación:** escala propia para el modo regional, nombres de región en el mapa o en una lista lateral con valores, y contornos regionales en lugar de colorear país por país con el mismo tono.

---

### 🟠 UX-05 · Los paneles abiertos por defecto le quitan protagonismo al mapa

**Qué pasa:** el panel izquierdo y el ranking ocupan ~690 px de 1440 **[O]**. En la vista inicial el mapa solo muestra de Europa a Oceanía; **América Latina queda tapada** detrás del ranking (captura 04).

**Por qué importa:** para un atlas cuyo propósito es "explorar el mapa", el primer encuadre esconde regiones enteras. A la vez, el ranking da una respuesta rápida ("¿dónde es peor?"), lo cual tiene valor.

**Recomendación:** ranking cerrado por defecto (o plegado como pestaña lateral) y encuadre inicial ajustado al área visible (`fitBounds` con *padding* igual al ancho de los paneles).

---

### 🟠 UX-06 · Rendimiento: el contenido tarda en aparecer

**Qué pasa** **[O]**: un bundle JS único de **1,99 MB**, **201 banderas SVG** descargadas al inicio (solo se usan en los desplegables) y `get-countries-data` tarda **~3,5 s**. El resultado visible es el splash vacío de UX-01.

**Recomendación:** dividir el código (cargar Mapbox aparte), cargar las banderas de forma diferida (`loading="lazy"` o un sprite), cachear los JSON de datos con un CDN (Cloudflare ya está delante) y mostrar *skeletons*.

---

### 🟡 UX-07 · La ficha de país hace demasiado zoom y se pierde el contexto

**Qué pasa:** al abrir Niger o México, el país llena todo el mapa y no se ven los vecinos ni la región **[O]** (capturas 11, 13). El mapa visible solo muestra un color plano.

**Recomendación:** limitar el `maxZoom` del `fitBounds` y añadir *padding* para que se vean los países vecinos; opcionalmente, resaltar el país y atenuar el resto.

---

### 🟡 UX-08 · El contenido de la ficha está fragmentado en pestañas

**Qué pasa:** las 7 secciones se muestran **de una en una**; cada clic en el índice reemplaza el texto **[O]** (capturas 13→14). No se puede leer la ficha completa, desplazarse, imprimirla, ni enlazar a una sección concreta (la URL no cambia) **[O]**.

**Recomendación:** página continua con índice *sticky* que marque la sección visible (scroll-spy) y anclas (`#commitments`) para poder compartir secciones. Un botón "Descargar ficha (PDF)" sería valioso para el público de incidencia política.

---

### 🟡 UX-09 · Iconos sin etiqueta en móvil y sin salida al sitio principal

**Qué pasa:** la cabecera móvil tiene 4 iconos (?, barras, capas, lupa) sin texto **[O]** (captura 17). "Back to our website" no aparece en móvil **[O]**.

**Recomendación:** etiquetas cortas debajo de los iconos ("Info", "Top 20", "Capas", "Buscar") o una barra inferior de navegación con texto; incluir un enlace de vuelta al sitio.

---

### 🟡 UX-10 · Barras del ranking "Burden" ilegibles

**Qué pasa:** con escala lineal, India (222,4 M) ocupa la barra completa y desde el 11.º puesto (8 M) las barras miden unos pocos píxeles **[O]** (captura 05). El título "DR Congo" se parte en dos líneas.

**Recomendación:** escala logarítmica rotulada o barras recortadas con marca de corte para India; o mostrar solo números sin barras en esta pestaña.

---

### 🟡 UX-11 · El estado no se conserva y no se mide el uso

**Qué pasa** **[O]**: la capa elegida, el modo Country/Regional y la pestaña del ranking no van en la URL ni se guardan. La única analítica es Cloudflare Web Analytics (páginas vistas). No hay eventos sobre interacciones del mapa **[I]**.

**Recomendación:** codificar el estado en la URL (`?layer=data_am&mode=regional`) para compartir vistas concretas, e instrumentar eventos (capa activada, país abierto, búsqueda sin resultados) para decidir futuras mejoras con datos.

---

## Matriz de priorización

| ID | Hallazgo | Severidad | Esfuerzo est. | Prioridad |
|---|---|---|---|---|
| UX-01 | Splash bloqueante e incompleto | 🔴 | Bajo (campo) / Medio (lógica) | **1** |
| C-01 | Tooltip de 18 años dice "15 años" (ver 06) | 🔴 | Muy bajo | **1** |
| A-01 | Interruptores no accesibles por teclado (ver 05) | 🔴 | Bajo | **1** |
| UX-03 | Ranking Burden desvinculado del mapa | 🟠 | Medio | 2 |
| UX-02 | Switches con comportamiento de radio | 🟠 | Bajo | 2 |
| UX-04 | Regional Data con escala incorrecta | 🟠 | Medio | 2 |
| UX-05 | Paneles tapan el mapa | 🟠 | Bajo | 2 |
| UX-06 | Rendimiento de carga | 🟠 | Medio | 3 |
| UX-08 | Ficha en pestañas | 🟡 | Medio | 3 |
| UX-07 | Zoom excesivo en ficha | 🟡 | Muy bajo | 3 |
| UX-09 | Iconos móviles sin etiqueta | 🟡 | Bajo | 3 |
| UX-10 | Barras de Burden | 🟡 | Bajo | 4 |
| UX-11 | Estado en la URL y analítica | 🟡 | Medio | 4 |
