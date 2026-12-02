# 04 · Escenarios de interacción ejecutados con REA

> REA 6.10.1 `capture-browser-scenario` (Playwright + Chrome con ventana, perfil limpio).
> Definiciones: [`evidencia/escenarios/`](evidencia/escenarios/) · IDs: [`evidence-ids.txt`](evidencia/escenarios/evidence-ids.txt)

## Resumen

| Escenario | Objetivo | Resultado | Evidencia |
|---|---|---|---|
| **Pasivo** | Árbol de accesibilidad, scripts, recursos | ✅ | `ev_ec2c1934…` |
| **W1** | Recorrer el tour completo (5 × Next) | ✅ 11/11 | `ev_4359e785…` |
| **W2** | Cerrar tour → edad 18 → pestañas | ⚠️ Edad 18 ✅; clic en "Trend" ❌ (tiempo agotado) | `ev_8b402e6f…` |
| **W3** | Móvil: cerrar tour → Trend | ❌ No hay tour en móvil; pestaña no alcanzable | `ev_057031ea…` |
| **W4** | Pestañas con teclado (flechas/Enter) | ❌ La pestaña no responde (`tabIndex=-1`) | `ev_70a7a204…` |
| **W5** | Vistas por URL: trend → bar → correlation | ✅ 8/8 | `ev_2ba93781…` |
| **W6** | Móvil, vista trend por URL | ✅ | `ev_114a34ac…` |
| **W7** | Captura de los JSON de datos | ✅ | `ev_5fb06de8…` |

## W1 · Tour guiado

| Paso | Qué resalta | Captura |
|---|---|---|
| 1 | Modal central: las 4 vistas, "hover to see values" | [01](capturas/01-viewport-inicial.png) |
| 2 | Panel de filtros (Age, Year, Source) | [02](capturas/02-tour-paso2-filtros.png) |
| 4 | Desplaza la página hasta la tabla de datos | [03](capturas/03-tour-paso4-tabla.png) |
| 6 | Buscador del sitio, botón "Done" | [04](capturas/04-tour-ultimo-paso.png) |

## W2 / W5 · Filtros y vistas

| Acción | URL | Captura |
|---|---|---|
| Cerrar tour (×) | — | [05](capturas/05-mapa-edad15.png) |
| Clic en "By age 18" (por CSS: no se encontró por rol) | `?age=By+age+18` | [06](capturas/06-mapa-edad18.png) |
| Abrir Trend por URL | `?age=By+age+18&view=trend&geos=WLD` | [07](capturas/07-trend-world.png) |
| Abrir Bar por URL | `…&view=bar` | [08](capturas/08-bar.png) |
| Abrir Scatterplot por URL | `…&view=correlation` | [09](capturas/09-scatterplot.png) |

## Móvil

[10 inicial](capturas/10-movil-inicial.png) · [11 trend](capturas/11-movil-trend.png)

## Incidencias (útiles como evidencia de accesibilidad)

1. `getByRole('radio', {name: 'By age 18'})` **no encontró el control**. Concuerda con su ausencia en el árbol de accesibilidad.
2. `getByRole('tab', {name: 'Trend'})`: la acción no terminó ni con clic ni con teclado. El código muestra `tabIndex="-1"` en todas las pestañas.
3. Se necesitó subir los límites de eventos de REA para capturar los JSON de datos.

## No cubierto

Tooltips (hover), cambio de año en el desplegable, "Flip Axes", "View and Add Economy By", lector de pantalla real.
