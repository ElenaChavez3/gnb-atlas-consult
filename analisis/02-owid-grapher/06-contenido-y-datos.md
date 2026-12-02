# 06 · Contenido, datos y comparación con el atlas GNB

> Fuente: JSON de la API capturado con REA → [`evidencia/datos-api/`](evidencia/datos-api/) · Fecha: 2026-11-27

## 1. El indicador

| Campo | Valor **[O]** |
|---|---|
| Nombre | Women who were first married by age 18 (% of women ages 20-24) |
| Definición visible | "Women aged 20-24, who were married or in a union before they reached the age of 18." |
| Fuente | UNICEF y The DHS Program (ICF), vía Banco Mundial – World Development Indicators (2026) |
| Cobertura | 1985–2025 · 153 entidades con al menos un dato · 438 observaciones |
| Actualización | Cada 180 días (`updatePeriodDays`) |
| Licencia | CC BY |

## 2. Vigencia del dato más reciente por país

| Último dato | N.º de entidades | Cómo se ve en el mapa "2025" |
|---|---|---|
| 2025 | 3 (Bangladesh, Libia, Singapur) | Valor |
| 2015–2024 | 129 | Valor (con nota general) |
| Anterior a 2015 | 21 | **"No data"** (rayado) |

## 3. Comparación con el atlas de Girls Not Brides (misma fuente de origen: UNICEF)

| País | OWID (último dato) | GNB atlas | Observación |
|---|---|---|---|
| **Niger** | **76,3 % (2012)** → "No data" en el mapa 2025 | **76 %**, 1.º del Top 20, sin año visible | Mismo dato. **GNB lo muestra sin decir que tiene 14 años; OWID lo oculta.** Ninguno de los dos comunica bien la situación. |
| Chad | 60,6 % (2019) | 61 % | Coinciden (redondeo). |
| Rep. Centroafricana | 61 % (2019) | 61 % | Coinciden. |
| México | 18,2 % (2023) | 18 % | Coinciden. |

**Conclusión para el proyecto:**
- **OWID** es transparente con el año, pero su regla de 10 años **borra del mapa el caso más grave**.
- **GNB** mantiene a Niger visible, pero **no informa del año de la encuesta** en el mapa, el ranking ni las donas de la ficha; el pie del ranking solo cita "UNICEF global databases 2025" (la sección "Sources" de la ficha no se revisó **[?]**). Se recomienda añadir este punto al análisis de GNB (ver D-05 en [`../01-gnb-atlas/06-contenido-y-datos.md`](../01-gnb-atlas/06-contenido-y-datos.md)).
- **Buena práctica combinada:** mostrar siempre el último valor disponible **con su año** y diferenciar visualmente los datos antiguos (trama o transparencia).

## 4. Contenido y redacción

- **[O]** El título incluye el año ("2025") que en la práctica significa "último disponible" (ver OW-01).
- **[O]** Definición en lenguaje claro bajo el título; documentación extensa debajo del gráfico.
- **[O]** OWID solo cubre **prevalencia**. No incluye acción gubernamental, compromisos ni marco legal, que son el diferencial del atlas GNB.
