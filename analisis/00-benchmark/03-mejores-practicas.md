# 03 · Mejores prácticas por criterio

Qué hace mejor cada referente y cómo se traduciría al atlas GNB. Las capturas enlazan a las carpetas de cada análisis.

## Vigencia del dato

| Práctica | Dónde | Captura / evidencia | Para GNB |
|---|---|---|---|
| Frase con año y "último dato disponible" | CMDP | [perfil Niger](../05-childmarriagedata/capturas/05-perfil-niger.png) · [árbol](../05-childmarriagedata/evidencia/a11y_perfil-niger.txt) | En la ficha: "76 % (2012, último dato disponible)". |
| Año entre paréntesis en cada barra | WB | [barras](../03-wb-genderdata/capturas/08-bar.png) | En el Top 20: "76 % Niger (2012)". |
| Icono ⓘ en celdas con dato de otro año + nota | OWID | [tabla](../02-owid-grapher/capturas/03-vista-tabla.png) | En el tooltip del mapa y en la futura tabla. |

## Vistas alternativas y reutilización

| Práctica | Dónde | Captura | Para GNB |
|---|---|---|---|
| Pestañas Mapa / Tabla / Línea | OWID | [tabla](../02-owid-grapher/capturas/03-vista-tabla.png), [línea](../02-owid-grapher/capturas/04-vista-linea.png) | Añadir "Tabla" como mínimo; "Tendencia" si hay series. |
| Todo el estado en la URL | OWID | URLs `?tab=…&time=…` | `?layer=data_am&mode=regional`. |
| Modal de descarga PNG/SVG/CSV + embed | OWID | [descarga](../02-owid-grapher/capturas/06-modal-descarga.png), [compartir](../02-owid-grapher/capturas/07-menu-compartir.png) | Descarga del mapa y de los datos de la capa activa; embed para organizaciones aliadas. |
| Acceso a datos en la cabecera | WB | [inicial](../03-wb-genderdata/capturas/01-viewport-inicial.png) | Enlace "Descargar datos" visible. |

## Comparación temporal

| Práctica | Dónde | Captura | Para GNB |
|---|---|---|---|
| Mapas lado a lado para un rango | OWID | [1989 vs 2025](../02-owid-grapher/capturas/10-rango-1989-vs-2025.png) | Fase 2: comparar prevalencia o leyes entre dos años. |
| Antes / ahora / meta 2030 | CMDP | [carrusel ODS](../05-childmarriagedata/capturas/02-home-carrusel-sdg.png) | Indicador de progreso hacia el ODS 5.3 en la ficha. |

## Ficha de país

| Práctica | Dónde | Evidencia | Para GNB |
|---|---|---|---|
| Desigualdades (rural/urbano, riqueza, educación) | CMDP | [árbol Niger](../05-childmarriagedata/evidencia/a11y_perfil-niger.txt) | Bloque "¿Quiénes están más expuestas?". |
| Mapa subnacional con año | CMDP | ídem | Complementa "Child marriage is most prevalent in Maradi (89 %)…" que GNB ya tiene en texto. |
| "Lives of child brides" (educación, maternidad, empleo, autonomía, violencia) | CMDP | ídem | Enlazar o incorporar datos de impacto. |
| Enlaces a otros recursos del país | UNFPA | [ficha Niger](../04-unfpa-dashboard/capturas/08-ficha-niger.png) | "Más sobre Niger": miembros, informes, noticias de GNB. |

## Accesibilidad

| Práctica | Dónde | Evidencia | Para GNB |
|---|---|---|---|
| Descripción textual + "Show data table" + "About the data" por gráfico | CMDP | [árbol Niger](../05-childmarriagedata/evidencia/a11y_perfil-niger.txt) | Aplicar al mapa, al Top 20 y a las donas. |
| Pestañas, deslizadores y casillas semánticas con instrucciones de teclado | OWID | [árbol](../02-owid-grapher/evidencia/a11y_tree.txt) | Rehacer los switches de capa como grupo de radios. |
| Combobox de búsqueda + lista de regiones como alternativa al mapa | CMDP | [árbol country profiles](../05-childmarriagedata/evidencia/a11y_country-profiles.txt) | Patrón combobox para "Select country". |

## Entrada y onboarding

| Práctica | Dónde | Captura | Para GNB |
|---|---|---|---|
| Sin modal: el dato es la portada | OWID | [mapa](../02-owid-grapher/capturas/02-mapa-escritorio.png) | El mensaje del splash como banner sobre el mapa. |
| Tour omitible con progreso, desde el CMS | WB | [tour](../03-wb-genderdata/capturas/02-tour-paso2-filtros.png) | Si se quiere guiar: tour opcional ("¿Cómo usar el atlas?"), nunca en enlaces directos. |
| Hero con un mensaje contundente | CMDP | [hero](../05-childmarriagedata/capturas/01-viewport-inicial.png) | "12 millones de niñas cada año" visible desde el primer segundo. |

## Transparencia

| Práctica | Dónde | Para GNB |
|---|---|---|
| Definición del indicador bajo el título | OWID | "Mujeres de 20–24 años casadas o en unión antes de los 18" visible sin tooltip. |
| Aviso de límites metodológicos | WB (metadatos), CMDP ("About the data") | "Sobre los datos" en cada capa, sobre todo en edad legal. |
| Descargo sobre fronteras | WB, UNFPA, CMDP | Añadir (GNB usa `worldview: US` sin aviso). |
