# 05 · Accesibilidad

> Página: https://www.unfpa.org/data/world-population-dashboard · Fecha: 2026-11-27
> Fuente: árbol de accesibilidad REA ([`evidencia/a11y_tree.txt`](evidencia/a11y_tree.txt)) y escenarios.
> Referencia: WCAG 2.2 AA. **No es una auditoría completa.**

## Lo que está bien

| Aspecto | Evidencia **[O]** |
|---|---|
| Enlace "Skip to main content" | Primer elemento de la página. |
| Indicadores como radios con nombre | `radio "Total population in millions, 2025" {checked=true}`, etc. |
| Pestañas temáticas como botones con nombre | `button "Harmful Practices"`. |
| Selector de países | `button "Select region, country or territory"`. |
| Botones de compartir con nombre | "Share on Facebook", "Share on X". |
| Encabezados | H1 del dashboard, H2 por sección, H3 por región y tema. |

## Hallazgos

### 🟠 A-UN-01 · El mapa no tiene alternativa textual

El SVG solo se describe como "Created with Raphaël 2.1.0" y sus formas no tienen nombre **[O]**. No hay tabla de datos en la página; la alternativa es la descarga XLSX global o abrir país por país. WCAG 1.1.1.

### 🟠 A-UN-02 · Leyenda solo por color, sin valores

"Higher" ↔ "Lower" con 8 tonos de azul **[O]**. Los tonos claros (`#d7ebf4`, `#c3e1ef`, `#aed7ea`) son muy próximos entre sí **[I]**. WCAG 1.4.1, 1.4.11.

### 🟠 A-UN-03 · Sin landmark `main` en el dashboard

El árbol de la página del dashboard no contiene `main` **[O]**, aunque el enlace de salto apunta a `#main-content`. Las fichas de país sí lo tienen **[O]**. WCAG 1.3.1, 2.4.1.

### 🟡 A-UN-04 · Estructura de "tabla de maquetación"

Las pestañas temáticas están dentro de `LayoutTable` **[O]**: se usan tablas HTML para maquetar. Un lector puede anunciarlas como tablas. WCAG 1.3.1.

### 🟡 A-UN-05 · Pestañas que no son pestañas

Los temas se exponen como `button` dentro de una lista, sin `tablist` ni `aria-selected`/`aria-expanded` **[O]**: no se anuncia cuál está activo.

### 🟡 A-UN-06 · Capa "Please wait…" bloqueante

En móvil, la capa de carga cubre la página **[O]**. **[?]** Si se anuncia (`aria-live`/`aria-busy`).

### 🟡 A-UN-07 · Banner de privacidad

Es `complementary` con H2 y botones con nombre **[O]**, pero no es un `dialog` modal **[O]**; el foco no se movió al banner al aparecer **[?]**.

## Resumen

| ID | Problema | WCAG | Severidad |
|---|---|---|---|
| A-UN-01 | Mapa sin alternativa | 1.1.1 | 🟠 |
| A-UN-02 | Leyenda solo color y sin cifras | 1.4.1 · 1.4.11 | 🟠 |
| A-UN-03 | Sin `main` en el dashboard | 1.3.1 · 2.4.1 | 🟠 |
| A-UN-04 | Tablas de maquetación | 1.3.1 | 🟡 |
| A-UN-05 | Pestañas sin semántica de estado | 4.1.2 | 🟡 |
| A-UN-06 | Capa de carga sin anuncio | 4.1.3 | 🟡 [?] |
| A-UN-07 | Banner no modal | 4.1.2 | 🟡 |

**Comparado con las otras páginas:** mejor que GNB y el Banco Mundial en los controles (radios y botones con nombre, sin bloqueos de teclado evidentes en el árbol de accesibilidad; no se probó con teclado), pero sin la tabla accesible de OWID y el Banco Mundial.
