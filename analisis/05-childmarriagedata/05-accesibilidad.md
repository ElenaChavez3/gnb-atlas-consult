# 05 · Accesibilidad

> Página: https://childmarriagedata.org/ · Fecha: 2026-11-27
> Fuentes: árboles de accesibilidad REA de la home ([`a11y_tree.txt`](evidencia/a11y_tree.txt)), Country profiles ([`a11y_country-profiles.txt`](evidencia/a11y_country-profiles.txt)) y perfil de Niger ([`a11y_perfil-niger.txt`](evidencia/a11y_perfil-niger.txt)).
> Referencia: WCAG 2.2 AA. **No es una auditoría completa.**

## Lo que está bien (el mejor nivel de las cinco páginas)

| Aspecto | Evidencia **[O]** |
|---|---|
| Estructura | "Skip to main content" → `#main`, `banner`, `navigation "Primary"`, `main`, `contentinfo`, `navigation "Footer Navigation"`, `article` para historias. |
| **Descripciones textuales de cada gráfico** | "The line chart shows the prevalence of child marriage (before age 18) in Niger and Western Africa from 1987 to 2025. In Niger, 85% of girls in 1987… 76% in 2012, which is the latest available value." |
| **Tablas de datos opcionales** | "Show data table", "Show Residence/Wealth/Education data table". |
| Gráficos con nombre | `img "Bar chart: Percentage of adolescent girls aged 15 to 17 years who are in school, by child marriage status"`. |
| Pestañas semánticas | `tablist` / `tab [selected]` / `tabpanel` en "The lives of child brides". |
| Búsqueda de país | `combobox "Country"`. |
| Alternativa al globo | 22 enlaces de subregión con nombre. |
| Carrusel | Botones "Previous slide"/"Next slide" (con `disabled` en el extremo) y contador "1/7" en `status` con `aria-live=polite`. |

## Hallazgos

### 🟡 A-CM-01 · El globo no es operable con teclado

"Drag to rotate the map" **[O]**: la rotación depende del arrastre. Hay alternativas (combobox y lista de regiones), así que no bloquea, pero el globo en sí no ofrece controles de teclado visibles **[?]**. WCAG 2.1.1 (cubierto por alternativa), 2.5.7 (movimientos de arrastre, AA en WCAG 2.2).

**Arreglo:** botones de rotación/zoom o flechas de teclado.

### 🟡 A-CM-02 · Texto de los titulares en mayúsculas

Los encabezados se exponen en mayúsculas en el árbol ("THE CHILD MARRIAGE DATA PORTAL", "WHERE DOES CHILD MARRIAGE OCCUR…") **[O]** en la home; algunos lectores los deletrean. En las páginas interiores ya aparecen en minúsculas con `text-transform` **[O]**. **Arreglo:** usar `text-transform: uppercase` también en la home.

### 🟡 A-CM-03 · Imágenes decorativas sin marcar

Varios `img` sin nombre (logo, iconos de flecha, mini-globo) **[O]**. Si son decorativas, conviene `alt=""`/`aria-hidden`; el logo debería tener nombre.

### 🟡 A-CM-04 · El contador en tiempo real

**[?]** Si el número que se incrementa genera anuncios repetitivos en lectores de pantalla (no se observó `aria-live` en el contador). WCAG 2.2.2 si se mueve o actualiza sin control.

### 🟡 A-CM-05 · Contraste de la marca de agua y del texto sobre fondo coral

"SELECT A COUNTRY" en gris claro gigante y el texto del hero sobre degradado coral **[I]** (inspección visual). WCAG 1.4.3 (la marca de agua es decorativa).

## Resumen

| ID | Problema | WCAG | Severidad |
|---|---|---|---|
| A-CM-01 | Globo solo con arrastre (hay alternativas) | 2.5.7 | 🟡 |
| A-CM-02 | Mayúsculas reales en encabezados de la home | 1.3.1 | 🟡 |
| A-CM-03 | Imágenes sin nombre o sin marcar como decorativas | 1.1.1 | 🟡 |
| A-CM-04 | Contador dinámico | 2.2.2 | 🟡 [?] |
| A-CM-05 | Contraste en hero y marca de agua | 1.4.3 | 🟡 |

**Comparado con las otras cuatro:** es la referencia en accesibilidad de visualizaciones de datos (descripción textual + tabla + metodología por gráfico).
