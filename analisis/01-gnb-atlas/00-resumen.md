# Girls Not Brides · Child Marriage Atlas: resumen ejecutivo

**URL:** https://www.girlsnotbrides.org/en/learning-resources/child-marriage-atlas/atlas/
**Fecha del análisis:** 27 de noviembre de 2026
**Método:** ingeniería inversa con REA (inspección pasiva de la página, análisis del bundle JavaScript, 7 escenarios de interacción automatizados en escritorio y móvil, captura de la API de datos).

![Vista inicial](capturas/01-viewport-inicial.png)

## Qué es

Un mapa interactivo (React + Mapbox GL) que muestra, para 200 países:
- **Prevalencia** del matrimonio infantil (antes de los 15 y de los 18 años; datos UNICEF), por país o por región.
- **Acción**: presencia de miembros de Girls Not Brides, estrategias o planes nacionales, alianzas o coaliciones nacionales.
- **Marco legal**: edad mínima para contraer matrimonio.
- **Ficha por país** con donas, tabla resumen y 7 secciones narrativas (impulsores, compromisos internacionales/regionales/nacionales, acción del gobierno, marco legal, alianzas, fuentes).

## Valoración general

El atlas tiene **un contenido de gran valor y una base técnica sólida** (URL por país, textos editables desde el CMS, versión móvil propia, fuentes citadas). Su **experiencia de uso se resiente** por una entrada bloqueante, controles que no se comportan como parecen y la desconexión entre algunos paneles. Además, hay **errores de contenido en el indicador principal** y **barreras graves de accesibilidad**.

## Los 6 hallazgos más importantes

| # | Hallazgo | Tipo | Severidad |
|---|---|---|---|
| 1 | **El splash bloquea cada visita**, también los enlaces directos a un país; aparece vacío 1–3 s y **no muestra el titular "12 million girls…"** por un error de campo (`title` frente a `heading`). | UX / bug | 🔴 |
| 2 | **El tooltip de "Girls married by 18 years" dice "before they were 15"**, de modo que la definición del indicador principal es incorrecta. | Contenido | 🔴 |
| 3 | **Los interruptores de capa no se pueden usar con teclado**, no tienen nombre accesible y anuncian a lectores de pantalla que **todas las capas están activas**. | Accesibilidad | 🔴 |
| 4 | **El ranking "Burden" (cifras absolutas) no cambia el mapa**, que sigue mostrando %. Se presta a lecturas erróneas. | UX | 🟠 |
| 5 | **Las capas parecen combinables (switches) pero son excluyentes**; en modo **Regional** el mapa casi no se ve porque la escala no se ajusta. | UX | 🟠 |
| 6 | **Hay datos legales que conviene validar** (p. ej. México figura con "sin edad mínima legal" pese a la reforma de 2019) y el criterio de cada categoría no se explica. | Datos | 🟠 |

## Ganancias rápidas (bajo esfuerzo, alto impacto)

1. Corregir el tooltip de 18 años, la errata "Colalition" y el año de la fuente (CMS).
2. Corregir `splash.title` → `splash.heading`, mostrar el splash solo en la primera visita y nunca en rutas de país.
3. Convertir los switches en `button role="switch"` o radios con nombre, estado real y foco.
4. Añadir `aria-label` a los 6 botones (?).
5. Abrir el atlas con el ranking plegado y el mapa encuadrado en el área visible.

## Índice de documentos

| Documento | Contenido |
|---|---|
| [01 · Inventario de interfaz](01-inventario-interfaz.md) | Estructura, árbol de navegación, componentes, versión móvil |
| [02 · Hallazgos UX/UI](02-hallazgos-ux-ui.md) | Fortalezas, 11 hallazgos con evidencia y recomendación, matriz de priorización |
| [03 · Arquitectura técnica](03-arquitectura-tecnica.md) | Stack, endpoints, flujo de datos, capas, rendimiento |
| [04 · Escenarios de interacción](04-escenarios-interaccion.md) | Pasos ejecutados con REA, resultados y capturas |
| [05 · Accesibilidad](05-accesibilidad.md) | 8 hallazgos referenciados a WCAG 2.2 |
| [06 · Contenido y datos](06-contenido-y-datos.md) | Errores de texto, preguntas sobre datos, UX writing |
| [`capturas/`](capturas/) | 19 capturas numeradas |
| [`evidencia/`](evidencia/) | Árbol de accesibilidad, JSON de la API, definiciones de escenarios, IDs de evidencia REA |

## Alcance y limitaciones

- Análisis **observacional y de código**; **no** incluye pruebas con usuarias ni con lectores de pantalla reales.
- No se pudo probar el **hover** sobre países (el motor de escenarios no tiene esa acción) ni el **orden real de tabulación**.
- Cada afirmación está marcada como **[O] observada**, **[I] inferida** o **[?] sin verificar**.
