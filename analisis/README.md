# Análisis UX/UI: atlas de matrimonio infantil

Análisis de páginas web con mapas interactivos sobre la prevalencia del matrimonio infantil, las acciones gubernamentales y los compromisos internacionales, regionales y nacionales.

## Benchmark

**[Benchmark comparativo y recomendaciones para el atlas GNB →](00-benchmark/00-resumen.md)**

## Páginas analizadas

| # | Página | Carpeta | Fecha |
|---|---|---|---|
| 01 | Girls Not Brides — Child Marriage Atlas | [`01-gnb-atlas/`](01-gnb-atlas/00-resumen.md) | 2026-11-27 |
| 02 | Our World in Data — Share of women married by age 18 | [`02-owid-grapher/`](02-owid-grapher/00-resumen.md) | 2026-11-27 |
| 03 | World Bank Gender Data Portal — Women first married by age 15 or 18 | [`03-wb-genderdata/`](03-wb-genderdata/00-resumen.md) | 2026-11-27 |
| 04 | UNFPA — World Population Dashboard | [`04-unfpa-dashboard/`](04-unfpa-dashboard/00-resumen.md) | 2026-11-27 |
| 05 | UNICEF — The Child Marriage Data Portal | [`05-childmarriagedata/`](05-childmarriagedata/00-resumen.md) | 2026-11-27 |

La comparación de datos de las cinco fuentes está en [`05-childmarriagedata/06-contenido-y-datos.md`](05-childmarriagedata/06-contenido-y-datos.md).

## Estructura de cada carpeta

```
NN-nombre/
├── 00-resumen.md                 Resumen ejecutivo e índice
├── 01-inventario-interfaz.md     Estructura, navegación, componentes
├── 02-hallazgos-ux-ui.md         Fortalezas, hallazgos, priorización
├── 03-arquitectura-tecnica.md    Stack, datos, rendimiento
├── 04-escenarios-interaccion.md  Flujos ejecutados y resultados
├── 05-accesibilidad.md           Hallazgos WCAG
├── 06-contenido-y-datos.md       Textos y calidad de datos
├── capturas/                     PNG numerados
└── evidencia/                    Salidas de REA y datos crudos
```

## Metodología

Herramienta: **REA (Reverse Engineer Anything) 6.10.1** conectado a Claude Code.

1. **Inspección pasiva** (`inspect_web_page`): DOM, árbol de accesibilidad, scripts, recursos y almacenamiento, sin tocar la página.
2. **Análisis del bundle** (`analyze_web_bundle`, `export_web_scripts`): framework, endpoints de datos y componentes.
3. **Escenarios automatizados** (`capture_browser_scenario`): flujos reales con capturas por paso y registro de red, en escritorio (1440×900) y móvil (390×844).
4. **Captura de datos** de la API para contrastar el contenido.

Convención de evidencia: **[O]** observado · **[I]** inferido · **[?]** sin verificar.
Severidad: 🔴 alta · 🟠 media · 🟡 baja.
