# 02 · Posicionamiento del atlas GNB

## 1. Mapa de posicionamiento

Dos ejes calculados a partir de la matriz:
- **Horizontal**: cobertura temática (criterio 13, de 1 a 5).
- **Vertical**: experiencia y herramientas (media de los criterios 1–4 y 6–11, de 1 a 5).

| Página | Cobertura (x) | Experiencia (y) |
|---|:-:|:-:|
| GNB | 5 | 1,9 |
| OWID | 1 | 4,1 |
| WB | 2 | 2,9 |
| UNFPA | 3 | 2,2 |
| CMDP | 4 | 3,8 |

```
 Experiencia
   5 │
     │
   4 │  ● OWID                        ● CMDP
     │                                         ↑ objetivo GNB
   3 │          ● WB                           │
     │                                         │
   2 │                   ● UNFPA               ● GNB
     │
   1 │
     └────────┬────────┬────────┬────────┬──── Cobertura temática
              1        2        3        4        5
```

**Lectura:** GNB ocupa un lugar que nadie más ocupa (máxima cobertura de políticas), pero es la página con **peor experiencia** de las cinco. CMDP demuestra que se puede combinar mucha cobertura con buena experiencia. **El objetivo es subir verticalmente sin perder la posición horizontal.**

## 2. Lo que solo tiene GNB

| Diferencial | Evidencia |
|---|---|
| **Capa de estrategias o planes nacionales** (tiene / en desarrollo) | Capa `data_ns`, captura [09](../01-gnb-atlas/capturas/09-capa-estrategia-nacional.png) |
| **Capa de alianzas y coaliciones nacionales** y **miembros** de la red | Capas `data_np`, `data_members` |
| **Edad legal mínima para casarse** (4 categorías) | Capa `data_am`, captura [08](../01-gnb-atlas/capturas/08-capa-edad-legal.png) |
| **Ficha narrativa por país** con compromisos internacionales, regionales y nacionales, acción del gobierno y marco legal | Captura [13](../01-gnb-atlas/capturas/13-ficha-niger.png) |
| **Ranking de carga absoluta** (Burden) además de prevalencia | Captura [05](../01-gnb-atlas/capturas/05-ranking-burden.png) |
| **Huella de terceros mínima** | Solo Cloudflare Analytics y Mapbox |

Ninguno de los cuatro referentes cubre las tres primeras. **Es exactamente lo que el proyecto quiere comunicar**: acciones gubernamentales y compromisos, no solo prevalencia.

## 3. Brechas frente al mejor referente

| Criterio | GNB | Mejor | Brecha | Referente a estudiar |
|---|:-:|:-:|:-:|---|
| Vigencia del dato | 1 | 5 | **−4** | CMDP (texto con año), WB (año en barras) |
| Vistas alternativas | 1 | 5 | **−4** | OWID (tabla/línea), WB |
| Accesibilidad | 1 | 5 | **−4** | CMDP, OWID |
| Primera impresión | 1 | 4 | **−3** | OWID, CMDP |
| Interacción y controles | 2 | 5 | **−3** | OWID |
| Compartir y reutilizar | 2 | 5 | **−3** | OWID |
| Navegación | 3 | 5 | −2 | OWID |
| Rendimiento | 2 | 3 | −1 | OWID (datos ligeros) |
| Ficha de país | 4 | 5 | −1 | CMDP |
| Calidad del contenido | 2 | 4 | −2 | OWID, CMDP |

## 4. El caso testigo: Niger

El mismo dato (76,3 %, encuesta de 2012) contado de cinco formas:

| Fuente | Qué ve la persona usuaria | Riesgo |
|---|---|---|
| GNB | "76 % Niger" (n.º 1) | Lo lee como dato actual |
| OWID | Rayado "No data" | Cree que no hay problema o no hay datos |
| WB | "2025 · N/A" | Cree que se midió en 2025 y no hay dato |
| UNFPA | "76 (2006-2024)" | No sabe de qué año es |
| **CMDP** | **"76 % in 2012, the latest available value"** | **Ninguno** |

**Implicación para GNB:** conservar la decisión de mostrar a Niger (es correcta para la incidencia política) y **añadir el año**. Requiere incorporar el año de encuesta al modelo de datos, porque la API actual (`get-countries-data`) no lo incluye.
