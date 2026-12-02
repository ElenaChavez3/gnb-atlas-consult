# 06 · Contenido, datos y comparación entre las cinco fuentes

> Fuente: `cms.childmarriagedata.org/api/data-countries` capturado con REA → [`evidencia/datos-api/`](evidencia/datos-api/) · Fecha: 2026-11-27

## 1. Datos

| Campo | Valor **[O]** |
|---|---|
| Entidades | 248 |
| Series por país | Prevalencia antes de 15 y 18; tendencia "UNICEF analysis"; **proyecciones 2030** |
| Atributos por dato | `info` (definición), `value`, `unit`, `period` (pasado/futuro), `year`, `age` |
| Licencia | CC BY-NC 3.0 IGO |

## 2. Comparación final de las cinco páginas

| País | Dato real | **GNB** | **OWID** | **World Bank** | **UNFPA** | **CM Data Portal** |
|---|---|---|---|---|---|---|
| Niger | 76,3 % (2012) | 76 %, sin año | "No data" | "2025 · N/A" (vista 15) | 76 (2006-2024) | **76 %, "2012, the latest available value"** |
| Niger (absoluto) | 5,5 M | 5,5 M (ranking Burden) | — | — | — | 5,5 M |

**Serie histórica de Niger:** OWID/WDI empieza en 83,5 % (1992); el portal usa una serie "UNICEF analysis, trend" que empieza en 84,6 % (1987) y redondea a 85 % **[O]**. Son series distintas del mismo productor.

## 3. Cómo trata cada fuente la vigencia del dato

| Fuente | Estrategia | Resultado para Niger |
|---|---|---|
| GNB Atlas | Último valor, sin año | Visible, pero parece actual |
| OWID | Año seleccionado ± tolerancia de 10 años | Oculto ("No data") |
| World Bank | "Most recent" con ventana; año en barras | Oculto en tabla; año visible en barras |
| UNFPA | Último valor con rango de periodo (2006–2024) | Visible, año impreciso |
| **CM Data Portal** | **Último valor + texto que dice el año y que es el último disponible** | **Visible y correctamente contextualizado** ✅ |

## 4. Contenido editorial

- **[O]** Mensajes fuertes y con base en datos: "In the past 25 years, 68 million marriages have been averted", "India alone accounts for one third of the world's child brides", "In fragile countries, child marriage is nearly 2 times more common".
- **[O]** Perfil de país con el **impacto en la vida de las niñas** (educación, maternidad, empleo, autonomía, violencia): un enfoque complementario al de GNB (acción gubernamental, compromisos y marco legal).
- **[O]** Ejemplo de dato contundente: "In Niger, 0.6% of married girls aged 15-17 are in school, compared with 38% of girls who have never been married."
- **[I]** El portal **no cubre** acción gubernamental, estrategias nacionales, compromisos ni marco legal: siguen siendo el diferencial del atlas GNB.
