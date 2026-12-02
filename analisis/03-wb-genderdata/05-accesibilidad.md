# 05 · Accesibilidad

> Página: https://genderdata.worldbank.org/en/indicator/sp-2024-fe-zs · Fecha: 2026-11-27
> Fuentes: árbol de accesibilidad REA ([`evidencia/a11y_tree.txt`](evidencia/a11y_tree.txt)), código del bundle, intentos de automatización con teclado.
> Referencia: WCAG 2.2 AA. **No es una auditoría completa.**

## Lo que está bien

| Aspecto | Evidencia **[O]** |
|---|---|
| "Skip to Main Content" | Enlace de salto al inicio. |
| Landmarks | `banner`, `navigation` (Breadcrumb), `main`, `contentinfo`. |
| Tabla de datos | `table` con `columnheader` y `cell`: alternativa real al mapa. |
| Zoom del mapa | Botones "Zoom in" / "Zoom out" con nombre y estado `disabled`. |
| Enlaces externos | Avisan "opens in a new tab". |
| Imágenes | Logos e imágenes de historias con descripción. |
| Tour | `Next` recibe el foco al abrirse. |

## Hallazgos

### 🔴 A-WB-01 · Las pestañas de vista no se pueden usar con teclado

```jsx
<li role="tab" tabIndex="-1" onClick={…}>Trend</li>
```
**[O]** Las cuatro pestañas tienen `tabIndex="-1"` (ninguna tiene `0`) y solo manejan `onClick`. La prueba automatizada con flechas y Enter no consiguió cambiar de vista (W4). WCAG 2.1.1.

**Arreglo:** patrón *tabs* de ARIA APG: `tabIndex=0` en la pestaña activa, flechas izquierda/derecha para moverse entre pestañas, Enter/Espacio para activar.

### 🔴 A-WB-02 · Los filtros no están expuestos a las tecnologías de apoyo

**[O]** Los radios "By age 15 / By age 18", el desplegable "Year" y el mensaje "Data missing for N economies" **no aparecen en el árbol de accesibilidad** capturado, aunque son visibles. La automatización tampoco pudo localizar el radio por su rol y nombre (W2). **[?]** Causa (posible `aria-hidden` en un contenedor o radios personalizados sin semántica). WCAG 4.1.2, 1.3.1.

### 🟠 A-WB-03 · Lectura de valores basada en hover

El tour indica "hover over the visualization to see the values" **[O]**. Las formas del mapa son `SvgRoot` sin nombres **[O]**. Sin ratón, los valores solo se obtienen de la tabla (que sí es accesible). WCAG 1.1.1, 2.1.1.

### 🟠 A-WB-04 · El diálogo del tour no es modal y su cierre se llama "×"

**[O]** `dialog {modal=False}`, encabezado H1 vacío, botón de cierre con nombre "×", y la lista de progreso (`tablist`) tiene un botón sin nombre. WCAG 4.1.2, 2.4.6.

**Arreglo:** `aria-modal="true"`, `aria-label="Cerrar tour"`, encabezado con el título del paso.

### 🟡 A-WB-05 · Botón de búsqueda sin nombre

El botón de búsqueda del encabezado no tiene nombre (solo `desc="Search"`) y está `disabled` hasta que se escribe **[O]**.

### 🟡 A-WB-06 · Paleta del mapa

Dorados claros frente al gris de "Data not available" y tonos marrones muy oscuros en el extremo alto **[I]** (inspección visual). WCAG 1.4.11.

## Resumen

| ID | Problema | WCAG | Severidad |
|---|---|---|---|
| A-WB-01 | Pestañas sin teclado (`tabIndex=-1`) | 2.1.1 | 🔴 |
| A-WB-02 | Filtros ausentes del árbol de accesibilidad | 4.1.2 · 1.3.1 | 🔴 |
| A-WB-03 | Valores solo con hover (excepto la tabla) | 1.1.1 · 2.1.1 | 🟠 |
| A-WB-04 | Diálogo del tour no modal, "×" como nombre | 4.1.2 | 🟠 |
| A-WB-05 | Botón de búsqueda sin nombre | 4.1.2 | 🟡 |
| A-WB-06 | Contraste de la paleta | 1.4.11 | 🟡 |
