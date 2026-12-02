# 01 · Inventario de la interfaz y arquitectura de información

> Página: Girls Not Brides — Child Marriage Atlas
> URL: https://www.girlsnotbrides.org/en/learning-resources/child-marriage-atlas/atlas/
> Capturas en [`capturas/`](capturas/) · Fecha: 2026-11-27

## 1. Propósito declarado

Texto del splash (vía API `get-global-data`):

> *"Every year, 12 million girls marry before the age of 18. Child marriage happens across countries, cultures and religions."*
> *"This interactive tool provides child marriage data for every country in the world. You can explore the tool to understand the prevalence of child marriage globally, and find out what is being done to address it."*

El atlas combina tres tipos de información: **prevalencia** (datos UNICEF), **acción de la sociedad civil y los gobiernos** (miembros, estrategias nacionales, alianzas) y **marco legal** (edad mínima para casarse), con una **ficha narrativa por país**.

## 2. Estructura de pantalla (escritorio, 1440×900)

![Vista inicial](capturas/04-vista-inicial-escritorio.png)

Diseño de **tres columnas fijas + mapa**:

| Zona | Ancho aprox. | Contenido |
|---|---|---|
| **Panel izquierdo** (`map-sidebar`) | ~330 px | "Back to our website", logo, buscador "Select country", acceso al Top 20, 3 grupos de capas con interruptores y tooltips (?), pie "Data supplied by UNICEF". |
| **Panel de ranking** (`ranking`) | ~360 px | Pestañas *Under 18 Prevalence* / *Under 18 Burden*, título, 20 barras horizontales con enlaces a los países, nota de fuente, "CLOSE PANEL". **Abierto por defecto.** |
| **Mapa** (Mapbox) | Resto (~750 px) | Coropleta por país, etiquetas, zoom +/– arriba a la derecha, leyenda "Selected Data Layers" abajo a la derecha, atribución Mapbox. |

**Observación:** con el ranking abierto, el mapa (el elemento protagonista) ocupa ~52 % del ancho y las Américas quedan tapadas por los paneles (en la vista inicial apenas se ve Brasil debajo del ranking).

## 3. Árbol de navegación / arquitectura de información

```
Splash (modal bloqueante)
└─ [Get started]
   └─ Vista mapa global  (/atlas/)
      ├─ Panel izquierdo
      │  ├─ Back to our website  → girlsnotbrides.org
      │  ├─ Buscador "Select country"  → lista filtrada con banderas → Ficha de país
      │  ├─ Top 20 Child Marriage prevalence and burden  (abre/cierra panel ranking)
      │  ├─ Child marriage prevalence rates
      │  │  ├─ Pestañas: Country Data | Regional Data
      │  │  ├─ Girls married by 18 years (%)   [toggle + ?]  ← activa por defecto
      │  │  └─ Girls married by 15 years (%)   [toggle + ?]
      │  ├─ Girls Not Brides Activity
      │  │  ├─ Are there Girls Not Brides members?            [toggle + ?]
      │  │  ├─ Countries with a national strategy or plan     [toggle + ?]
      │  │  └─ Is there a Girls Not Brides National Partnership or coalition? [toggle + ?]
      │  └─ Legal age of marriage
      │     └─ Age of marriage without consent or exceptions taken into account [toggle + ?]
      ├─ Panel ranking: Under 18 Prevalence | Under 18 Burden → clic en país → Ficha
      ├─ Mapa: clic en país → Ficha  ·  zoom +/–  ·  arrastre/rueda
      └─ Leyenda dinámica según la capa
         
Ficha de país  (/atlas/{slug}/ — URL propia, compartible)
├─ Selector de país (desplegable alfabético con banderas)
├─ Cerrar (×) → vuelve al mapa global
├─ Prevalence Rates: donas "by age 15" y "by age 18"
├─ Other Key Stats: miembros, estrategia nacional, alianza/coalición, edad legal
├─ Índice lateral (pestañas) con 7 secciones:
│  1. What's the prevalence rate?
│  2. What drives child marriage in this country?
│  3. What international, regional and national commitments has the country made?
│  4. What is the government doing to address child marriage?
│  5. What is the minimum legal framework around marriage?
│  6. National partnerships, coalitions and members
│  7. Sources
└─ "Last updated: …"
```

## 4. Componentes de UI

| Componente | Comportamiento observado | Captura |
|---|---|---|
| **Splash** | Modal oscuro a pantalla completa. Primero vacío (~1–3 s), luego logo + introducción + "Get started". **Aparece en cada visita y también en enlaces directos a un país.** | 02, 03, 12, 16 |
| **Buscador** | Al enfocar despliega la lista completa (A–Z, con banderas). Filtra mientras se escribe ("Mex" → Mexico). Enter abre la ficha. | 10 |
| **Interruptores de capa** | Visualmente son switches independientes; en la práctica **solo una capa a la vez** (activar una apaga la anterior). Color del switch = color de la capa (verde, morado, amarillo). | 06, 08, 09 |
| **Tooltips (?)** | `popover` nativo de HTML; se abre al pasar el ratón (retardo de 100 ms) o al hacer clic. | — |
| **Country / Regional Data** | Pestañas. Regional pinta cada país con el valor de su región. | 07 |
| **Ranking Top 20** | Barras proporcionales + número + país. En *Burden* la escala absoluta hace que India (222,4 M) domine y las otras 19 barras sean casi invisibles. | 01, 05 |
| **Leyenda** | Abajo a la derecha. Escala continua 0–máx (prevalencia) o viñetas categóricas (estrategia, edad legal). | 06, 08, 09 |
| **Ficha de país** | Ocupa ~55 % del ancho a la derecha; el mapa hace zoom al bbox del país. Donas + tabla + índice con pestañas que **sustituyen** el contenido (no hay desplazamiento continuo). | 11, 13, 14 |
| **Desplegable de países** | Lista A–Z con banderas, sin campo de búsqueda propio, ~200 elementos. | 15 |
| **Zoom +/–** | Botones circulares negros arriba a la derecha (`flyTo` ±1). | 01 |

## 5. Versión móvil (390×844)

| Estado | Descripción | Captura |
|---|---|---|
| Splash | Modal centrado, mismo contenido. | 16 |
| Mapa | Cabecera con logo + 4 iconos sin texto (?, ranking, capas, buscar). Mapa a pantalla completa centrado en África. Leyenda abajo. | 17 |
| Ranking | Ocupa toda la pantalla; pestañas tipo "píldora"; cerrar con ×. | 18 |
| Info (?) | Panel superior con **el titular "Every year, 12 million girls…"** (el que falta en el splash) + introducción, sobre el mapa. | 19 |

**[O]** No se ve "Back to our website" en la cabecera móvil.
**[I]** Los cuatro iconos dependen de que la persona usuaria reconozca su significado (no tienen etiqueta visible).

## 6. Estados no verificados

- Hover sobre países del mapa (popup de Mapbox sin botón de cierre según el código): REA no ofrece una acción de "hover" en los escenarios. **[?]**
- Comportamiento con lector de pantalla real (VoiceOver/NVDA). **[?]**
- Otros idiomas (la API devuelve `language_code`; no se exploraron rutas `/fr/`, `/es/`). **[?]**
