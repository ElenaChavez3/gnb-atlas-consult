# 06 · Contenido y calidad de datos

> Página: Girls Not Brides — Child Marriage Atlas · Fecha: 2026-11-27
> Fuente: respuestas JSON capturadas con REA de `get-global-data/` y `get-countries-data/` → [`evidencia/datos-api/`](evidencia/datos-api/)

## Errores de contenido (confirmados en la API)

| ID | Dónde | Texto actual | Problema | Corrección |
|---|---|---|---|---|
| 🔴 **C-01** | Tooltip de la capa **"Girls married by 18 years (%)"** | "…women 20-24 years old who were first married or in union before they were **15** years old…" | Se copió el texto de la capa de 15 años. **Define mal el indicador principal del atlas.** | "…before they were **18** years old…" |
| 🟠 **C-02** | Año de la fuente | Tooltips: "**UNICEF 2026**" · Pie del Top 20: "UNICEF global databases **2025**" | Fechas incoherentes para el mismo conjunto de datos. | Unificar con el año correcto. |
| 🟡 **C-03** | Leyenda de la capa de alianzas | "Has a Girls Not Brides National **Colalition**" | Errata. | "Coalition". |
| 🟡 **C-04** | Pie del ranking *Burden* | "Number of women 20-24 years old who were first married…" | A diferencia del de *Prevalence*, no cita la fuente. | Añadir "Source: UNICEF…". |
| 🟡 **C-05** | Splash | `heading` no se muestra (ver UX-01) | El mensaje "12 million girls" no llega al usuario en escritorio. | Corregir el campo en el front-end. |

## Preguntas sobre los datos (validar con el equipo de contenido)

Estas observaciones son **[O]** en los datos que sirve la API. **No afirmamos que sean errores**: pueden responder a criterios metodológicos que conviene hacer explícitos en la interfaz.

| ID | Observación | Por qué preguntar |
|---|---|---|
| D-01 | **México** = `no-minimum-legal-age` ("No minimum legal age of marriage (all exceptions taken into account)"). | México fijó en 2019 la edad mínima federal en 18 años sin excepciones. Si la categoría responde a otro criterio (p. ej. uniones informales o legislación estatal), **no se explica** en la interfaz. También aparecen en esa categoría Argentina, Francia, Rusia y Estados Unidos. |
| D-02 | **48 de 200** países no tienen `region_id` (p. ej. Niger: `""`), aunque sí `region_name`. | Puede afectar al modo Regional Data o a futuros filtros. |
| D-03 | **65 países** sin dato `cm18` (p. ej. EE. UU., España, Francia, Alemania). Se pintan en gris "No data". | Es correcto si UNICEF no publica el dato, pero en el mapa parece que el problema "no existe" en el Norte global. Una nota explicativa ayudaría. |
| D-05 | **No se muestra el año de la encuesta.** Niger figura con 76 % (1.º del Top 20), pero según los datos de UNICEF/DHS publicados por Our World in Data **su último dato es de 2012** (76,3 %). *Añadido tras analizar la página 02.* | Quien consulta el atlas asume que el dato es actual. Mostrar el año junto al valor (ranking, donas de la ficha, tooltip) es la práctica recomendada. Ver [`../02-owid-grapher/06-contenido-y-datos.md`](../02-owid-grapher/06-contenido-y-datos.md). |
| D-04 | La categoría de edad legal mezcla conceptos ("without consent", "all exceptions taken into account", "taking into account any exceptions"). | Las 4 etiquetas son largas y difíciles de distinguir; una definición en lenguaje claro en la leyenda ayudaría. |
| D-06 | **Incoherencias en la capa de carga (Burden).** Afganistán: `data_cmb15` = 4.100.000 > `data_cmb18` = 1.400.000, lo que es imposible porque las casadas antes de los 15 están incluidas en las de antes de los 18. Chad, Guinea y Madagascar tienen `data_cmb18` = −1 (sin dato) pero sí un valor antes de los 15. *Añadido el 01-12-2026, al preparar la maqueta de tabla.* | Revisar la carga de datos. En una tabla ordenable, el error salta a la vista. |
| D-07 | **El año de encuesta existe, pero solo dentro de un enlace.** En la ficha de Niger, el "76%" enlaza al informe DHS FR277 (encuesta de 2012), pero `get-country-data` no tiene un campo de año y `last_updated` es `null`. Las 42 fuentes se consultaron entre 2020 y 2024. Evidencia: [`evidencia/datos-api/get-country-data-niger.json`](evidencia/datos-api/get-country-data-niger.json). | R3 puede alimentarse de las fuentes que el equipo ya cita. Conviene mostrar la fecha de revisión de cada ficha. |

## Observaciones de redacción (UX writing)

- **Títulos de capa en forma de pregunta y de afirmación mezclados**: "Are there Girls Not Brides members?" frente a "Countries with a national strategy or plan". Recomendación: un solo patrón.
- **La etiqueta de edad legal es muy larga** ("Age of marriage without consent or exceptions taken into account") y ambigua. Propuesta: "Edad legal mínima para casarse".
- **"Burden" es un término técnico** poco claro para público general. Propuesta: "Número de niñas casadas" o "En cifras absolutas".
- **Las preguntas de la ficha de país funcionan bien** como guía narrativa; conservarlas.
