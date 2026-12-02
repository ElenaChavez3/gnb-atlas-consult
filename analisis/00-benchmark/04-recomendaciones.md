# 04 · Recomendaciones priorizadas para el atlas GNB

> Cada recomendación remite al hallazgo del análisis GNB ([`01-gnb-atlas`](../01-gnb-atlas/02-hallazgos-ux-ui.md)) y al referente que la respalda.
> **Impacto**: alto / medio / bajo para la persona usuaria y para el objetivo de incidencia. **Esfuerzo**: estimación orientativa, a validar con el equipo de desarrollo.

## Matriz impacto–esfuerzo

```
 Impacto
   alto │  R1 R2 R4 R5        │  R3 R7 R8 R9
        │  (ganancias rápidas)│  (proyectos clave)
        │─────────────────────┼─────────────────────
  medio │  R6 R12             │  R10 R11 R13 R15 R16
        │  (rellenos)         │  (planificar)
        └─────────────────────┴───────────────────── Esfuerzo
                 bajo                    medio / alto
```

## Fase 1 · Ganancias rápidas (1–2 semanas)

| ID | Recomendación | Hallazgo | Referente | Impacto | Esfuerzo |
|---|---|---|---|---|---|
| **R1** | **Corregir el contenido del CMS**: tooltip de "18 años" (dice "15"), errata "Colalition", unificar el año de la fuente (2025/2026), añadir fuente al pie de Burden. | C-01…C-04 | — | Alto | Muy bajo (CMS) |
| **R2** | **Arreglar el splash**: usar `heading` en lugar de `title`; no mostrarlo en `/atlas/{país}/`; mostrarlo solo en la primera visita (localStorage); no pintarlo hasta tener contenido. | UX-01 | OWID, CMDP | Alto | Bajo |
| **R4** | **Interruptores de capa accesibles**: grupo de radios (`input type="radio"` + `label`) o `button role="switch"` con `aria-checked` real, foco y teclado; `aria-label` en los 6 botones (?); IDs únicos. | A-01, A-02, UX-02 | OWID | Alto | Bajo |
| **R5** | **Dar protagonismo al mapa**: ranking plegado por defecto; `fitBounds` con *padding* igual al ancho de los paneles; limitar el `maxZoom` en la ficha de país. | UX-05, UX-07 | OWID | Alto | Bajo |
| **R6** | **Escala propia para Regional Data** (máximo regional, no nacional) y leyenda acorde. | UX-04 | — | Medio | Bajo |
| **R12** | **Móvil**: etiquetas bajo los 4 iconos y enlace de vuelta al sitio. | UX-09 | CMDP | Medio | Bajo |

## Fase 2 · Proyectos clave (1–2 meses)

| ID | Recomendación | Hallazgo | Referente | Impacto | Esfuerzo |
|---|---|---|---|---|---|
| **R3** | **Mostrar el año de cada dato**: añadir `survey_year` al modelo de datos y mostrarlo en el Top 20 ("76 % (2012)"), en las donas y en el tooltip, con la frase "último dato disponible". | D-05 | CMDP, WB | **Alto** | Medio (requiere datos) |
| **R7** | **Vincular el ranking Burden al mapa**: al elegir "Burden", mostrar círculos proporcionales o cambiar la capa; si no, rotular "este ranking no cambia el mapa". | UX-03 | OWID | Alto | Medio |
| **R8** | **Estado en la URL**: `?layer=…&mode=…&tab=…`, para compartir vistas exactas (p. ej. "países con estrategia nacional"). | UX-11 | OWID, WB | Alto | Medio |
| **R9** | **Vista "Tabla" + descripción textual del mapa**: tabla ordenable de la capa activa (país, valor, año, categoría) y un resumen en texto ("La prevalencia más alta está en…"). | A-04 | OWID, CMDP | Alto | Medio |
| **R10** | **Ficha de país continua**: las 7 secciones en scroll con índice *sticky* y anclas compartibles (`#commitments`); botón "Descargar ficha (PDF)". | UX-08 | CMDP | Medio | Medio |
| **R11** | **Rendimiento**: banderas en carga diferida o sprite; dividir el bundle (Mapbox aparte); cachear los JSON en el CDN. | UX-06 | OWID (datos ligeros) | Medio | Medio |

## Fase 3 · Evolución (trimestre)

| ID | Recomendación | Referente | Impacto | Esfuerzo |
|---|---|---|---|---|
| **R13** | **Descarga y embed**: PNG/SVG del mapa, CSV de la capa, código de inserción para organizaciones miembro. | OWID | Medio | Medio |
| **R14** | **Validar los datos de edad legal** con el equipo de contenido (p. ej. México como "sin edad mínima") y publicar la definición de cada categoría en "Sobre los datos". | — | Alto (credibilidad) | Medio (contenido) |
| **R15** | **Dimensión temporal**: series de prevalencia por país (tendencia en la ficha) y, a futuro, evolución de leyes y estrategias. **Ningún referente cubre la evolución de políticas: sería un diferencial nuevo.** | OWID, CMDP | Medio | Alto |
| **R16** | **Progreso hacia el ODS 5.3** en la ficha (antes / ahora / 2030) y enlace a desigualdades e impacto (datos de UNICEF/CMDP). | CMDP | Medio | Alto |
| **R17** | **Medición respetuosa**: eventos anónimos de uso (capa activada, país abierto, búsqueda sin resultados) sin terceros publicitarios, manteniendo la ventaja de privacidad. | OWID (eventos) | Medio | Bajo |

## Hoja de ruta sugerida

| Fase | Plazo | Recomendaciones | Resultado esperado en la matriz |
|---|---|---|---|
| 1 | 1–2 semanas | R1, R2, R4, R5, R6, R12 | Entrada 1→4, Accesibilidad 1→2, Contenido 2→3, Mapa 3→4 |
| 2 | 1–2 meses | R3, R7, R8, R9, R10, R11 | Vigencia 1→5, Vistas 1→3, Compartir 2→4, Interacción 2→4, Accesibilidad →4 |
| 3 | Trimestre | R13–R17 | Compartir →5, Contenido →4, Ficha 4→5 |

**Proyección [I]**: si se completan las fases 1 y 2, la media de GNB pasaría de **2,43 a ~3,9**, al nivel de CMDP y OWID, **manteniendo el 5 en cobertura temática**, que ninguno de ellos tiene.
