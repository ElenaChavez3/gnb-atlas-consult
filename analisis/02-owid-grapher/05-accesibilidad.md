# 05 · Accesibilidad

> Página: https://ourworldindata.org/grapher/women-married-by-age-18 · Fecha: 2026-11-27
> Fuente: árbol de accesibilidad REA ([`evidencia/a11y_tree.txt`](evidencia/a11y_tree.txt)) + escenario de teclado G3.
> Referencia: WCAG 2.2 AA. **No es una auditoría completa** (sin lector de pantalla real ni medición de contraste).

## Lo que está bien

| Aspecto | Evidencia **[O]** |
|---|---|
| **Pestañas semánticas** | `tablist` con `tab` Table/Map/Line y `selected=true` en la activa. |
| **Deslizadores accesibles** | `slider` con nombre ("Start time: 2025"), valores mín./máx. y descripción: *"Use arrow keys to adjust by one step, Page Up/Down for larger steps, Home/End…"*. **Probado con teclado**: PageUp y End funcionan (G3). |
| **Foco visible** | Recuadro azul alrededor del control activo del deslizador (captura 10). |
| **Casillas con nombre** | 208 `checkbox` etiquetadas con el país, con estado real (`checked=false`). |
| **Botones con nombre** | "Play time-lapse", "Jump to 1985", "Download", "Share", "Enter full-screen", "Show more chart types" (`hasPopup=menu`). |
| **Alternativa al mapa** | La vista Tabla ofrece todos los valores, ordenables. |
| **Estructura** | `banner`, `main`, `figure`, `contentinfo`; `h1` con el título del gráfico; documentación con `h2`–`h4`. |
| **Buscador del sitio** | Patrón `combobox` con `hasPopup=listbox`. |

## Hallazgos

### 🟠 OA-01 · Las formas del mapa no tienen nombre

Los 202 países del mapa son `graphics-symbol` **sin nombre accesible** **[O]**. Un lector de pantalla recorre 202 elementos vacíos. Hay alternativa (Tabla), pero no se ofrece desde el mapa.

**Arreglo:** `aria-label="Chad: 60,6 % (2019)"` en cada forma, o `aria-hidden` en el SVG con un enlace "Ver como tabla" junto al mapa.

### 🟡 OA-02 · Nombres de botones duplicados o confusos

- El buscador del sitio aparece como `combobox "Submit"` y `searchbox "Submit"`: el nombre debería ser "Buscar" **[O]**.
- "Sort by: Women who were first married by age 18 (% of women ages 20-24), 2025 Sort by": el nombre accesible repite "Sort by" **[O]**.
- Un botón sin nombre junto a "Sort by" (el de invertir el orden) **[O]**.

### 🟡 OA-03 · Enlaces de redes sociales sin nombre

8 enlaces en "Follow us" sin texto accesible **[O]**.

### 🟡 OA-04 · Datos de otro año marcados solo con un icono

Los iconos ⓘ de la tabla que indican "valor de otro año" no tienen nombre visible en el árbol **[?]** (no se inspeccionó la celda en detalle).

### 🟡 OA-05 · Paleta secuencial: tramos claros poco distinguibles

Los tramos 0–10 % y 10–20 % (amarillos muy claros) son difíciles de distinguir entre sí y del fondo **[I]** (inspección visual de la captura 02). WCAG 1.4.11.

## Resumen

| ID | Problema | WCAG | Severidad |
|---|---|---|---|
| OA-01 | Formas del mapa sin nombre | 1.1.1 | 🟠 |
| OA-02 | Nombres "Submit", "Sort by" duplicado, botón sin nombre | 4.1.2 · 2.4.6 | 🟡 |
| OA-03 | Enlaces sociales sin nombre | 2.4.4 | 🟡 |
| OA-04 | Iconos ⓘ de vigencia sin texto | 1.1.1 | 🟡 |
| OA-05 | Contraste de los tramos claros | 1.4.11 | 🟡 |

**Comparado con el atlas GNB:** OWID no presenta los bloqueos de teclado de GNB (A-01, A-03); sus problemas son de pulido.
