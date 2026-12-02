# 05 · Accesibilidad

> Página: Girls Not Brides — Child Marriage Atlas · Fecha: 2026-11-27
> Fuentes: árbol de accesibilidad capturado con REA (`inspect_web_page`, 511 nodos → [`evidencia/a11y_tree.txt`](evidencia/a11y_tree.txt)) + lectura del código React exportado.
> Referencia: WCAG 2.2 nivel AA. **Esto no es una auditoría completa**: no se probó con lectores de pantalla reales ni se midió el contraste píxel a píxel.

## Hallazgos

### 🔴 A-01 · Los interruptores de capa no funcionan con teclado y anuncian un estado falso

Código **[O]**:
```jsx
<div id="data_cm18" className="toggle checked" role="checkbox" aria-checked="true" onClick={…}>
  <div id="data_cm18" className="toggle__handle" />
</div>
```
- `aria-checked="true"` **está fijo**: el árbol de accesibilidad informa **las 6 capas como activadas** aunque visualmente solo una lo está **[O]**.
- Es un `<div>` **sin `tabindex`** ni manejador de teclado → no se puede llegar con Tab ni activar con Espacio/Enter **[O]**/**[I]**.
- **Sin nombre accesible**: el árbol muestra `[checkbox]` vacío; la etiqueta visible no está asociada **[O]**.
- **ID duplicado**: el contenedor y el "handle" comparten `id` **[O]** (el escenario automatizado falló por esto).

WCAG: 2.1.1 Teclado, 4.1.2 Nombre, función, valor, 1.3.1 Información y relaciones.

**Arreglo:** `<button role="switch" aria-checked={activo} aria-labelledby=…>` o, mejor, botones de opción `<input type="radio">` con `<label>` (ver UX-02), además de IDs únicos.

### 🔴 A-02 · Botones de ayuda (?) sin nombre

Los 6 botones `info-tooltip__icon` contienen solo un SVG, sin `aria-label` ni `<title>` **[O]** (árbol: `[button] {expanded=False}` sin nombre). Un lector de pantalla anuncia "botón" a secas. WCAG 4.1.2, 1.1.1.

**Arreglo:** `aria-label="Más información sobre: Girls married by 18 years"`.

### 🟠 A-03 · La lista de países del desplegable y el buscador no son operables por teclado

- Los elementos de `country-dropdown__list` son `<div onClick>` **[O]** → no son enfocables ni se anuncian como opciones.
- El buscador es un `<input>` sin `role="combobox"`, sin `aria-expanded` ni `aria-controls`, y la lista no tiene `role="listbox"` **[O]**. Solo Enter dispara la búsqueda; no se observó navegación con flechas **[?]**.

WCAG 2.1.1, 4.1.2. **Arreglo:** patrón *combobox* de ARIA APG.

### 🟠 A-04 · El mapa no tiene alternativa textual

El mapa se expone como `[region] Map` sin descripción **[O]**. Los datos solo son accesibles por color. El ranking Top 20 y las fichas compensan en parte, pero **no existe una tabla con los 200 países** para cada capa. WCAG 1.1.1, 1.4.1 (uso del color).

**Arreglo:** botón "Ver como tabla" para la capa activa (país, valor, categoría), ordenable.

### 🟠 A-05 · Información codificada solo por color en capas categóricas

La capa de edad legal usa **tres tonos de naranja** + gris (captura 08); la de estrategia nacional usa morado / turquesa (captura 09) **[O]**. Distinguir los naranjas claro y medio es difícil, incluso sin daltonismo **[I]**. WCAG 1.4.1, 1.4.11.

**Arreglo:** paleta categórica con más contraste de luminosidad, o patrones/tramas; mostrar el valor al pasar el ratón o al enfocar.

### 🟡 A-06 · Jerarquía de encabezados irregular

Los encabezados del panel son `h5` ("Child marriage prevalence rates", "Selected Data Layers") y el del ranking es `h3`; **no hay `h1`** en la vista inicial del mapa **[O]** (la ficha de país no se auditó a este nivel **[?]**). WCAG 1.3.1, 2.4.6.

### 🟡 A-07 · Imágenes y enlaces sin texto

- 2 enlaces al final del ranking sin nombre accesible (solo imagen) **[O]**.
- Las banderas del desplegable de la ficha se crean como `<img>` sin atributo `alt` **[O]** (código); como el nombre del país va al lado, debería ser `alt=""` explícito para que el lector las ignore.
- El modal del splash no se expone como `dialog`, ni se observó gestión de foco **[I]**.

### 🟡 A-08 · Movimiento

Hay referencias a `prefers-reduced-motion` en el bundle (de Mapbox) **[O]**; el `flyTo` propio de los botones de zoom y de la selección de país no comprueba esa preferencia **[I]**.

## Prueba de teclado: limitación

Se intentó un recorrido de 12 pulsaciones de Tab con REA (escenario E). La acción `press` vuelve a enfocar `<body>` antes de cada tecla, así que **la prueba no mide el orden de tabulación real** y se considera **no concluyente**. Los problemas de teclado de A-01 y A-03 se apoyan en el código, no en esa prueba. Se recomienda una revisión manual con teclado y VoiceOver.

## Resumen

| ID | Problema | WCAG | Severidad |
|---|---|---|---|
| A-01 | Switches: sin teclado, estado falso, sin nombre, IDs duplicados | 2.1.1 · 4.1.2 · 1.3.1 | 🔴 |
| A-02 | Botones (?) sin nombre | 4.1.2 · 1.1.1 | 🔴 |
| A-03 | Buscador y desplegable sin patrón combobox | 2.1.1 · 4.1.2 | 🟠 |
| A-04 | Mapa sin alternativa en tabla | 1.1.1 · 1.4.1 | 🟠 |
| A-05 | Categorías solo por color, naranjas poco distinguibles | 1.4.1 · 1.4.11 | 🟠 |
| A-06 | Sin `h1`, niveles irregulares | 1.3.1 · 2.4.6 | 🟡 |
| A-07 | Enlaces o imágenes sin texto, modal sin rol | 1.1.1 · 4.1.2 | 🟡 |
| A-08 | Animaciones de zoom ignoran reduced-motion | 2.3.3 (AAA) | 🟡 |
