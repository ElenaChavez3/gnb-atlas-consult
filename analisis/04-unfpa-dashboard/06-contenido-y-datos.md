# 06 · Contenido, datos y comparación entre las cuatro fuentes

> Fuente: respuestas de `sowp-map-data` y `sowp-charts-data` capturadas con REA → [`evidencia/datos-api/`](evidencia/datos-api/) · Fecha: 2026-11-27

## 1. El indicador

| Campo | Valor **[O]** |
|---|---|
| Nombre | Child marriage by age 18, percent, 2006-2024 |
| Ubicación | Tema "Harmful Practices", junto a mutilación genital femenina |
| Cobertura en el mapa | 192 entidades · 137 con valor · 54 "Data not available" |
| Formato del valor | Texto dentro de `description`, redondeado a entero |
| Periodo | Rango 2006–2024 (sin año por país) |

## 2. Comparación de las cuatro páginas analizadas

| País | Dato real (UNICEF/DHS) | **GNB** | **OWID** (2025) | **World Bank** | **UNFPA** |
|---|---|---|---|---|---|
| Niger | 76,3 % (2012) | 76 %, sin año | "No data" | "2025 · N/A" (vista 15) | **76 (2006-2024)** |
| Chad | 60,6 % (2019) | 61 % | 60,6 % | 61 % (2019) | 61 |
| Rep. Centroafricana | 61 % (2019) | 61 % | 61 % | 61 % (2019) | 61 |
| México | 18,2 % (2023) | 18 % | 18,2 % | 18,2 % (2023) | 18 |
| India | 22,3 % (2021) | — | 22,3 % | — | 23 |

**Conclusiones:**
1. **Las cuatro coinciden en los valores**, con una excepción: India, 22,3 % en OWID frente a 23 en UNFPA. Por redondeo debería salir 22; la diferencia puede deberse a otra estimación o edición **[?]**.
2. **Vigencia del dato**: solo el **Banco Mundial (vista de barras)** muestra el año por país. GNB y UNFPA muestran Niger sin año (UNFPA da un rango de 18 años); OWID y el Banco Mundial (mapa/tabla) lo ocultan.
3. **Profundidad temática**: GNB es la única con acción gubernamental, compromisos y marco legal; UNFPA da el contexto más amplio de salud y derechos; OWID y el Banco Mundial ofrecen las mejores herramientas analíticas (series temporales, descarga, API).

## 3. Microcopy

| Texto | Observación |
|---|---|
| "Click on a country or territory or select from drop down list" | Instrucción útil, pero en letra muy pequeña junto al enlace. |
| "Higher" / "Lower" | Leyenda sin valores (UN-01). |
| "Niger Population 2025 - United Nations Population Fund" (H1) | Repite el nombre de la organización. |
| Superíndices en nombres de país ("France¹⁸", "United States of America²⁷") | Notas sobre territorios; el número aparece también en los datos (`<sup>27</sup>` dentro de `name`). |
