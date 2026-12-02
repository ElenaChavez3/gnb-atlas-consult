# 01 · Inventario de la interfaz y arquitectura de información

> Página: UNFPA — *World Population Dashboard*
> URL: https://www.unfpa.org/data/world-population-dashboard
> Capturas en [`capturas/`](capturas/) · Fecha: 2026-11-27

## 1. Qué es

Tablero de datos del informe anual *State of World Population* (SWOP) del UNFPA. Cubre ~30 indicadores en 6 temas (Población, Salud sexual y reproductiva, Planificación familiar, Educación, Género/derechos/capital humano, **Prácticas nocivas**), con mapa mundial, perfiles regionales y **una ficha por país**. El matrimonio infantil es uno de los dos indicadores del tema "Harmful Practices" (el otro es la mutilación genital femenina). Disponible en EN, ES, FR y AR.

## 2. Estructura de pantalla (escritorio, 1440×900)

![Mapa](capturas/04-mapa-matrimonio-infantil.png)

| Zona | Contenido |
|---|---|
| **Cabecera del sitio** | Idiomas, logo, menú principal (6 secciones con megamenús), buscador, Donate. |
| **Barra lateral fija izquierda** | 4 iconos sin texto (accesos a otros dashboards **[I]**). |
| **Hero** | Título "World Population Dashboard", foto, texto introductorio. |
| **Browse by country** | Enlace "Select region, country or territory" que abre un panel con regiones UNFPA y ~230 países en 4 columnas, con notas al pie en superíndice. |
| **View country indicators** | **6 pestañas temáticas**; cada una abre una lista de indicadores con botones de opción (radio). |
| **Mapa** | Título del indicador con periodo ("Child marriage by age 18, percent, 2006-2024"), coropleta en azules, leyenda "Higher ↔ Lower" **sin cifras**, descargo sobre fronteras. |
| **Perfiles agregados** | Pestañas World / More Developed / Less Developed / Least Developed Regions con indicadores clave por tema. |
| **Acciones** | Save to PDF, **Download global data** (XLSX), Technical notes and sources, compartir en Facebook/X. |

## 3. Arquitectura de información

```
World Population Dashboard
├─ Browse by country → panel de regiones + países → ficha de país (/data/world-population/{ISO2})
├─ View country indicators (pestañas → radios)
│  ├─ Population (5)
│  ├─ Sexual and Reproductive Health
│  ├─ Family Planning
│  ├─ Education
│  ├─ Gender, Rights, and Human Capital
│  └─ Harmful Practices
│     ├─ Child marriage by age 18, percent, 2006-2024
│     └─ Female genital mutilation prevalence (15-49), percent, 2004-2023
├─ Mapa del indicador elegido (clic en país → ficha)
├─ Perfiles: World | More / Less / Least Developed Regions
└─ Save to PDF · Download global data (SWOP-Data-2025.xlsx) · Technical notes · Share

Ficha de país (/data/world-population/NE)
├─ "Niger Population 2025 – United Nations Population Fund"
├─ Total Population (2025): 27,900,000
├─ Overview: tarjetas por tema con gráficos circulares, barras y cifras
├─ Harmful Practices: "Child marriage by age 18, percent, 2006-2024: 76"
└─ "Dashboards available for Niger": Transparency Portal, Midwifery Dashboard…
```

**[O]** El indicador y la pestaña elegidos **no se reflejan en la URL** (siempre `/data/world-population-dashboard`). Las fichas de país sí tienen URL propia.

## 4. Componentes

| Componente | Comportamiento observado | Captura |
|---|---|---|
| Banner de privacidad | Modal de Usercentrics con **un solo botón "OK"** y "More Information" (sin "Rechazar"). | 01, 02 |
| Pestañas temáticas | Cada clic **recarga los datos del servidor** (POST `sowp-map-data`). En móvil muestra "Please wait…". | 03, 07 |
| Mapa | Raphaël 2.1.0 (SVG), azules en 8 tonos, gris "Data not available". Leyenda sin números. | 04, 05 |
| Selector de países | Panel oscuro a pantalla completa, 4 columnas, superíndices con notas (p. ej. "France¹⁸"). | 06 |
| Ficha de país | Tarjetas con gráficos circulares (incluso para un solo porcentaje), barras y cifras grandes. | 08 |

## 5. Móvil (390×844)

- **[O]** Las pestañas se apilan como botones a todo el ancho; al tocar uno aparece una capa "Please wait…" que bloquea la página (captura 07).
- **[O]** Ficha de país: menús desplegables "Data Menu" y "Country Menu", título largo en 4 líneas (captura 09).

## 6. No verificado

- Tooltip al pasar por el mapa (los datos traen `description` por país, que **[I]** se muestra al hacer hover).
- Contenido de "Technical notes and sources" y del XLSX descargable.
- Versión en español.
