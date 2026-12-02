# 01 · Inventario de la interfaz y arquitectura de información

> Página: The Child Marriage Data Portal (UNICEF, Child Marriage Monitoring Mechanism)
> URL: https://childmarriagedata.org/
> Capturas en [`capturas/`](capturas/) · Fecha: 2026-11-27

## 1. Qué es

Portal temático dedicado **exclusivamente al matrimonio infantil**, del mecanismo de monitoreo de UNICEF. Combina narrativa editorial (titulares grandes, historias) con visualizaciones interactivas: progreso hacia el ODS 5.3, globo 3D para elegir país, perfiles de país muy completos, centro de datos descargables y blog. Licencia CC BY-NC 3.0 IGO.

## 2. Páginas y estructura

| Página | Contenido observado | Captura |
|---|---|---|
| **Home** (`/`) | Hero "Every 3 seconds a girl gets married somewhere in the world" con un número gigante de fondo (contador); "The global race to end child marriage" (gráfico de puntos *antes/ahora* con línea de tiempo 10 años atrás → presente → 2030); carrusel de **7 diapositivas** con datos clave (India = 1/3 de las niñas casadas, países frágiles ×2, embarazo precoz, escolarización, brecha de riqueza, policrisis), cada una con "About the data"; acceso a Country profiles e historias. | 01–03 |
| **Global trends & SDG progress** (`/global-trends/`) | "Are we on track to end child marriage by 2030?" con un gráfico interactivo de evolución y proyecciones (si continúa el ritmo frente a si se acelera). | 06 |
| **Country profiles** (`/country-profiles/`) | Encabezado "Where does child marriage occur?" y "SELECT A COUNTRY" como marca de agua gigante; **globo 3D que se gira arrastrando** ("Drag to rotate the map"); combobox "Search a country"; lista de **22 subregiones** como alternativa. | 04 |
| **Perfil de país** (`/country-profiles/niger/`) | Región, nombre en tipografía gigante, mini-globo de ubicación, número absoluto + prevalencia (15 y 18 años), tendencia país frente a región, desagregación (residencia, riqueza, educación), **mapa subnacional**, "The lives of child brides" (5 pestañas: educación, maternidad temprana, empleo, autonomía, violencia), comparación con otros países. | 05, 07 |
| **Data centre** (`/data-centre/`) | Descargas y recursos (no visitado). | — |
| **Stories** (`/blog/`) | Artículos (no visitado). | — |

**Contador persistente**: "Every 3 seconds a girl gets married: **2,401** so far today" en la esquina superior derecha de las páginas interiores.

## 3. Arquitectura de información

```
Home (narrativa)
├─ Global trends & SDG progress → visualización de progreso y proyecciones a 2030
├─ Country profiles
│  ├─ Globo 3D (arrastrar) · combobox de país · 22 subregiones
│  └─ /country-profiles/{país}/
│     ├─ Cifras clave: absoluto + % (15 y 18)
│     ├─ Tendencia país vs región (+ "Show data table", "About the data", "Options")
│     ├─ Desigualdades: residencia, riqueza, educación
│     ├─ Diferencias subnacionales (mapa por región, año del dato)
│     ├─ Vidas de las niñas casadas: educación · maternidad · empleo · autonomía · violencia
│     └─ Comparar con otros países (#compare)
├─ Data centre & resources (descargas)
└─ Stories (blog)
```

## 4. Patrones destacados en el perfil de país

**[O]** Cada gráfico se acompaña de:
1. **Una descripción en texto** que resume el dato y su vigencia, p. ej.: *"In Niger, 85% of girls in 1987 married before age 18, compared with 76% in 2012, **which is the latest available value**."*
2. **"Show data table"** (tabla desplegable).
3. **"About the data"** (metodología).
4. **"Options"** (descarga o compartir **[I]**).

## 5. Móvil (390×844)

**[O]** El perfil se adapta bien: botón "Back", contador en una tarjeta, nombre del país en grande, cifras apiladas (captura 07).

## 6. No verificado

- Interacción con el globo (arrastrar, clic en país) y con el gráfico de Global Trends.
- Contenido de "Options", "About the data", Data centre y blog.
- Si existen versiones en otros idiomas (no se vio selector de idioma).
