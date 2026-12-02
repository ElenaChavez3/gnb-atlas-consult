# Benchmark UX/UI: atlas de matrimonio infantil de Girls Not Brides

**Fecha:** 30 de noviembre de 2026
**Página objetivo:** [Girls Not Brides — Child Marriage Atlas](https://www.girlsnotbrides.org/en/learning-resources/child-marriage-atlas/atlas/)
**Referentes:** Our World in Data, World Bank Gender Data Portal, UNFPA World Population Dashboard, UNICEF Child Marriage Data Portal.
**Base de evidencia:** análisis con REA de las cinco páginas (inspección pasiva, 28 escenarios automatizados, captura de datos de las API, árboles de accesibilidad). Ver [`../README.md`](../README.md).

## Resultado

| Posición | Página | Media (1–5) | En qué destaca |
|:-:|---|:-:|---|
| 1 | UNICEF Child Marriage Data Portal | 3,86 | Vigencia del dato, accesibilidad, ficha de país |
| 2 | Our World in Data | 3,77 | Herramientas analíticas, reutilización, estado en URL |
| 3 | World Bank Gender Data Portal | 2,77 | Año en las barras, acceso a datos |
| **4** | **Girls Not Brides Atlas** | **2,43** | **Cobertura temática (única con políticas y leyes), privacidad** |
| 5 | UNFPA World Population Dashboard | 2,29 | Contexto de salud y derechos |

Detalle en la [matriz comparativa](01-matriz-comparativa.md) (14 criterios, justificados uno a uno).

## Conclusión en tres frases

1. **GNB tiene el contenido más valioso para la incidencia política**: es la única fuente con estrategias nacionales, alianzas, edad legal y fichas sobre compromisos y acción del gobierno.
2. **Su experiencia de uso es la que más lo frena**: entrada bloqueante, ningún año en los datos, solo mapa y ranking, y controles no accesibles. Ahí están sus mayores brechas (−3 a −4 puntos frente al mejor referente).
3. **Con las fases 1 y 2 de recomendaciones**, la mayoría de bajo o medio esfuerzo, podría situarse **al nivel de los mejores (~3,9)** sin perder su diferencial.

## Las 6 recomendaciones más importantes

| # | Recomendación | Referente | Esfuerzo |
|---|---|---|---|
| R1 | Corregir el tooltip de "18 años" (dice "15") y las erratas del CMS | — | Muy bajo |
| R2 | Splash: arreglar el titular y no mostrarlo en enlaces directos ni en visitas repetidas | OWID, CMDP | Bajo |
| R4 | Capas como grupo de radios accesible, con nombre, estado real y teclado | OWID | Bajo |
| R3 | **Año de cada dato**: "76 % (2012, último dato disponible)" (requiere añadir el año a los datos) | CMDP, WB | Medio |
| R9 | Vista "Tabla" y descripción textual del mapa | OWID, CMDP | Medio |
| R8 | Estado de la vista en la URL para compartir | OWID | Medio |

Lista completa con hoja de ruta en [recomendaciones](04-recomendaciones.md).

## El caso que lo resume todo: Niger

El mismo dato (76,3 %, encuesta de 2012) se presenta de cinco formas distintas. **Solo el portal de UNICEF lo cuenta bien**: "76 % in 2012, which is the latest available value". GNB lo muestra sin año; OWID y el Banco Mundial lo ocultan; UNFPA da un rango de 18 años. Ver [posicionamiento](02-posicionamiento-gnb.md#4-el-caso-testigo-niger).

## Índice

| Documento | Contenido |
|---|---|
| [01 · Matriz comparativa](01-matriz-comparativa.md) | 14 criterios × 5 páginas, con justificación |
| [02 · Posicionamiento de GNB](02-posicionamiento-gnb.md) | Mapa de posicionamiento, diferenciales, brechas, caso Niger |
| [03 · Mejores prácticas](03-mejores-practicas.md) | Qué hace mejor cada referente, con capturas, y cómo aplicarlo |
| [04 · Recomendaciones](04-recomendaciones.md) | 17 recomendaciones en 3 fases, impacto y esfuerzo, proyección |
| [05 · Anti-patrones](05-anti-patrones.md) | 16 prácticas a evitar |
| [Maqueta · mapa](maqueta/maqueta-atlas-gnb.png) | Cómo se vería el mapa con las recomendaciones aplicadas (escritorio y móvil) |
| [Maqueta · tabla](maqueta/maqueta-tabla.png) | Vista Tabla con filtros que cruzan datos y políticas |
| [Maqueta · ficha de país](maqueta/maqueta-ficha-niger.png) | Ficha continua de Níger: año del dato, tendencia, compromisos en línea de tiempo |

## Alcance y limitaciones

- **Análisis experto basado en evidencia**, no en pruebas con usuarias. Las puntuaciones son juicios argumentados; conviene validarlas con usuarias reales (periodistas, organizaciones miembro, responsables de políticas).
- Todos los criterios pesan lo mismo; con otras prioridades (p. ej. incidencia política frente a análisis estadístico) el orden podría cambiar.
- No se probaron: hover sobre mapas, lectores de pantalla reales ni otros idiomas.
- La privacidad se observó desde una ubicación de EE. UU.; desde la UE puede diferir.
- Los esfuerzos son orientativos y deben validarse con el equipo de desarrollo de GNB.
