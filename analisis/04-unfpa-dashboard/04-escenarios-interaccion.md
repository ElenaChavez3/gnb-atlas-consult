# 04 · Escenarios de interacción ejecutados con REA

> REA 6.10.1 `capture-browser-scenario` (Playwright + Chrome con ventana, perfil limpio).
> Definiciones: [`evidencia/escenarios/`](evidencia/escenarios/) · IDs: [`evidence-ids.txt`](evidencia/escenarios/evidence-ids.txt)

## Resumen

| Escenario | Objetivo | Resultado | Evidencia |
|---|---|---|---|
| **Pasivo** | Árbol de accesibilidad, recursos | ✅ (página sin CSS en ese momento) | `ev_1c04a7d4…` |
| **U1** | OK → Harmful Practices → Child marriage → región → selector de países → Niger | ⚠️ 11/13 (clic en "Niger" agotó el tiempo) | `ev_6e485b7a…` |
| **U2** | Móvil: OK → Harmful Practices | ✅ (queda "Please wait…") | `ev_0e527e07…` |
| **U3** | Ficha de Niger por URL (escritorio) | ✅ | `ev_39408a62…` |
| **U4** | Ficha de Niger por URL (móvil) | ✅ | `ev_f95788ff…` |

## U1 · Escritorio

| Paso | Observación | Captura |
|---|---|---|
| Carga | Banner de privacidad con solo "OK" | [02](capturas/02-banner-privacidad.png) |
| OK | Dashboard con pestaña Population activa | [03](capturas/03-dashboard-tras-ok.png) |
| Harmful Practices → Child marriage | POST `sowp-map-data`; mapa azul "2006-2024" | [04](capturas/04-mapa-matrimonio-infantil.png) |
| Least Developed Regions | Leyenda Higher/Lower, descargo, pestañas de agregados | [05](capturas/05-mapa-leyenda-regiones.png) |
| Select region, country or territory | Panel a pantalla completa con ~230 países | [06](capturas/06-selector-paises.png) |
| Clic en "Niger" | ❌ 4 coincidencias del nombre en la página; con `nth-match` la acción no terminó | — |

## U2 / U4 · Móvil

[07 Please wait](capturas/07-movil-please-wait.png) · [09 ficha Niger](capturas/09-movil-ficha-niger.png)

## U3 · Ficha de país

[08 ficha Niger](capturas/08-ficha-niger.png): población total, tarjetas por tema, matrimonio infantil 76 (2006-2024), enlaces a otros dashboards.

## Incidencias

- La primera inspección pasiva capturó la página sin estilos; los escenarios posteriores la cargaron bien.
- Los nombres de país se repiten en el DOM (menú, selector, mapa), lo que complica la selección automatizada.

## No cubierto

Hover sobre el mapa, Save to PDF, descarga XLSX, compartir, versión ES, lector de pantalla real.
