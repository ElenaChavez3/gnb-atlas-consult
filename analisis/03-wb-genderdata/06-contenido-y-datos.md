# 06 · Contenido, datos y comparación entre las tres fuentes

> Fuente: JSON capturados con REA → [`evidencia/datos-api/`](evidencia/datos-api/) · Fecha: 2026-11-27

## 1. El indicador

| Campo | Valor **[O]** |
|---|---|
| Código | `SP.M18.2024.FE.ZS` (18) y `SP.M15.2024.FE.ZS` (15), agrupados en `sp-2024-fe-zs` |
| Dataset | WB_WDI · Fuente original UNICEF |
| Registros (18 años) | 459 · 169 entidades · 1985–2025 |
| Licencia | CC BY 4.0 |
| Limitaciones (en metadatos) | Medida retrospectiva sobre mujeres de 20–24; medir el estado civil actual de niñas menores de 18 subestimaría el fenómeno. |

## 2. Vigencia del último dato (18 años)

| Último dato | Países/entidades |
|---|---|
| 2025 | 3 |
| 2015–2024 | 144 |
| Anterior a 2015 | 22 |

## 3. Comparación de las tres páginas analizadas

| País | Dato real (UNICEF/DHS) | **GNB Atlas** | **OWID** (mapa 2025) | **World Bank** (most recent) |
|---|---|---|---|---|
| Niger | 76,3 % (2012) | 76 %, 1.º, **sin año** | **"No data"** | **"2025 · N/A"** en la tabla (vista edad 15 observada) |
| Rep. Centroafricana | 61 % (2019) | 61 % | 61 % | 61 % (2019) |
| Chad | 60,6 % (2019) | 61 % | 60,6 % | 61 % (2019) |
| México | 18,2 % (2023) | 18 % | 18,2 % | 18,2 % (2023) **[I]** |
| World | 19,5 % (2022) | — | — | Un solo punto en Trend |

**Conclusiones:**
1. **Las tres usan los mismos datos de origen** y coinciden en los valores.
2. **Ninguna resuelve bien el caso de datos antiguos**: GNB muestra el valor sin fecha; OWID y el Banco Mundial lo ocultan.
3. **La mejor pieza de vigencia es la vista de barras del Banco Mundial**: valor + año entre paréntesis. Es un patrón directamente aplicable al Top 20 del atlas GNB.
4. **Solo GNB añade capas de acción y marco legal** (estrategias nacionales, alianzas, edad legal y fichas narrativas). Las otras dos son solo prevalencia; el Banco Mundial lo compensa en parte con indicadores relacionados (fertilidad adolescente, anticoncepción, mortalidad materna).

## 4. Microcopy

| Texto | Problema |
|---|---|
| "Please see details tab for indicator definitions…" | No hay pestaña "details". |
| Tour: "Choose Economies" | La interfaz dice "Economy" / "+ Add Economy or Aggregate…". |
| Tour: "hover over the visualization" | No aplica a táctil ni teclado. |
| "Data missing for 99 economies" | Bien: informa del alcance del vacío. Podría enlazar a la lista. |
