# 04 · Escenarios de interacción ejecutados con REA

> Herramienta: REA 6.10.1 `capture-browser-scenario` (Playwright + Google Chrome con ventana, perfil temporal limpio).
> Configuración común: viewport 1440×900 (escritorio) o 390×844 (móvil), locale en-US, sin service workers.
> Definiciones de los escenarios: [`evidencia/escenarios/`](evidencia/escenarios/) · IDs de evidencia: [`evidence-ids.txt`](evidencia/escenarios/evidence-ids.txt)

## Resumen

| Escenario | Objetivo | Resultado | Evidencia |
|---|---|---|---|
| **Pasivo** | Estructura, árbol de accesibilidad, recursos y scripts de la vista inicial | ✅ | `ev_c306e16d…` |
| **A** · Línea de tiempo | Qué ve la persona usuaria a los 1, 3, 6, 10 y 15 s | ✅ | `ev_e023ab2e…` |
| **B** · Flujo principal escritorio | Get started → Burden → capa 15 años → Regional → Edad legal → Estrategia nacional → buscar "Mex" → Enter | ✅ 17/17 pasos | `ev_b36b57b2…` |
| **C** · Móvil | Splash → mapa → ranking → cerrar → info | ✅ | `ev_0427a8f9…` |
| **D** · Enlace directo a país | Abrir `/atlas/niger/` → índice sección 2 → desplegable de países | ✅ | `ev_37dde14c…` |
| **E** · Teclado | 12 × Tab | ⚠️ No concluyente (ver nota) | `ev_0d1fe7ea…` |
| **F** · Datos | Capturar el JSON completo de la API | ✅ | `ev_4cc50c84…` |

## A · Línea de tiempo de carga

| t | Qué se ve | Captura |
|---|---|---|
| ~1 s | Modal blanco **sin texto**, botón turquesa **sin etiqueta** | [02](capturas/02-splash-vacio-1s.png) |
| ~3 s | Logo + introducción + "Get started". **Falta el titular.** | [03](capturas/03-splash-sin-titular-3s.png) |
| 6–15 s | El mapa ya cargó detrás, pero el splash sigue bloqueando | — |

Red: `get-global-data` ≈ 0,2 s; `get-countries-data` ≈ 3,5 s.

## B · Flujo principal (escritorio)

| Paso | Acción | Observación | Captura |
|---|---|---|---|
| 1 | Clic en "Get started" | Se cierra el splash; mapa con 18 años + ranking de prevalencia | [04](capturas/04-vista-inicial-escritorio.png) |
| 2 | Pestaña *Under 18 Burden* | Cambia el ranking (India 222,4 M); **el mapa y la leyenda no cambian** | [05](capturas/05-ranking-burden.png) |
| 3 | Switch "15 years" | Se apaga el de 18 automáticamente; la leyenda pasa a 0–28 | [06](capturas/06-capa-cm15.png) |
| 4 | Pestaña *Regional Data* | El mapa queda casi gris; la leyenda sigue en 0–28 | [07](capturas/07-regional-data-cm15.png) |
| 5 | Switch "Legal age" | Se apagan las capas de prevalencia; mapa naranja con 4 categorías | [08](capturas/08-capa-edad-legal.png) |
| 6 | Switch "National strategy" | Mapa morado/turquesa; leyenda de 2 categorías | [09](capturas/09-capa-estrategia-nacional.png) |
| 7 | Escribir "Mex" | Lista filtrada: "Mexico" con bandera | [10](capturas/10-busqueda-mex.png) |
| 8 | Enter | URL → `/atlas/mexico/`; ficha con donas 4 % / 18 % | [11](capturas/11-ficha-mexico.png) |

## C · Móvil (390×844)

[16 splash](capturas/16-movil-splash.png) · [17 mapa](capturas/17-movil-mapa.png) · [18 ranking](capturas/18-movil-ranking.png) · [19 info](capturas/19-movil-info.png)

El panel "info" (?) sí muestra el titular "Every year, 12 million girls…", que falta en el splash.

## D · Enlace directo a país

| Paso | Observación | Captura |
|---|---|---|
| Abrir `/atlas/niger/` | **El splash aparece igual** sobre la ficha | [12](capturas/12-splash-en-enlace-directo.png) |
| Get started | Ficha de Niger; el mapa hace zoom hasta llenar el panel | [13](capturas/13-ficha-niger.png) |
| Índice → sección 2 | El contenido se **sustituye**; la URL no cambia | [14](capturas/14-ficha-niger-seccion-2.png) |
| Desplegable de país | Lista A–Z con banderas, sin búsqueda | [15](capturas/15-desplegable-paises.png) |

## Incidencias durante la ejecución (útiles para el equipo de desarrollo)

- `locator('#burden')` **resolvió a 2 elementos** → hay IDs duplicados en el DOM (confirma A-01).
- El nombre accesible del enlace del ranking no coincidió con "01 76% Niger", el texto que muestra el árbol de accesibilidad; se usaron selectores CSS.
- En modo *headless* el primer escenario no avanzó (posiblemente por el *challenge* de Cloudflare **[?]**); por eso todos los escenarios se ejecutaron con ventana visible.

## Nota sobre el escenario E

La acción `press` de REA enfoca el elemento objetivo (`body`) antes de cada tecla, así que cada Tab empieza desde el principio. No mide el orden de tabulación real. Se recomienda una prueba manual.

## Lo que no se pudo cubrir

- **Hover sobre países** (popup de Mapbox): el motor de escenarios no tiene acción "hover".
- **Lectores de pantalla** reales.
- **Otros idiomas.**
