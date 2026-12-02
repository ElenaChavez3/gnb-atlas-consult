# The Child Marriage Data Portal (UNICEF): resumen ejecutivo

**URL:** https://childmarriagedata.org/
**Fecha del análisis:** 27 de noviembre de 2026
**Método:** REA (inspección pasiva, 5 escenarios automatizados en escritorio y móvil con registro de red, captura de la API de datos y de los árboles de accesibilidad de 3 páginas).

![Perfil de Niger](capturas/05-perfil-niger.png)

## Qué es

Portal temático de UNICEF dedicado solo al matrimonio infantil (Astro + Vue + D3). Narrativa editorial, progreso hacia el ODS 5.3 con proyecciones a 2030, globo 3D para elegir país, **perfiles de país muy completos** (prevalencia, tendencia, desigualdades, mapa subnacional, consecuencias en la vida de las niñas, comparación) y centro de datos.

## Valoración general

Es **la mejor referencia de las cinco** en tres aspectos críticos para el proyecto:
1. **Comunica la vigencia del dato**: "76% in 2012, which is the latest available value".
2. **Hace accesibles los gráficos**: descripción en texto, tabla de datos y metodología en cada gráfico.
3. **Ofrece perfiles de país con profundidad humana**: impacto en educación, maternidad, empleo, autonomía y violencia.

Sus puntos débiles son de **efectismo** (globo 3D que impide comparar, contador en tiempo real sin explicación) y de detalles técnicos menores.

## Hallazgos clave

| # | Hallazgo | Tipo | Severidad |
|---|---|---|---|
| 1 | **El globo 3D muestra media Tierra a la vez**, no tiene vista plana ni leyenda visible y se maneja arrastrando (con alternativas: buscador y 22 subregiones). | UX | 🟠 |
| 2 | **El contador "Every 3 seconds… 2,401 so far today"** no explica que es una estimación; en Global Trends apareció como caja vacía. | Contenido / UX | 🟠 |
| 3 | Mensajes clave de la home **escondidos en un carrusel** de 7 diapositivas. | UX | 🟡 |
| 4 | **Sin selector de idioma visible.** | Alcance | 🟡 |
| 5 | Datos de países (~507 kB) **descargados dos veces** en el perfil. | Rendimiento | 🟡 |
| 6 | GA4 y **Hotjar** (grabación de sesiones) **sin banner visible**. | Privacidad | [?] verificar |

## Qué debería adoptar el atlas GNB

1. **Frase de vigencia** junto a cada valor: "76 % (2012, último dato disponible)".
2. **Descripción textual + "Ver tabla" + "Sobre los datos"** en cada visualización y en el mapa.
3. **Desigualdades y consecuencias** en la ficha de país (rural/urbano, riqueza, educación; escolarización de niñas casadas).
4. **Progreso hacia 2030** (antes/ahora/meta) como capa o sección.
5. **URLs por región** además de por país.
6. Lo que **no** conviene copiar: globo 3D como vista principal y contadores sin explicación.

## Índice

| Documento | Contenido |
|---|---|
| [01 · Inventario](01-inventario-interfaz.md) | Páginas, perfil de país, patrones |
| [02 · Hallazgos UX/UI](02-hallazgos-ux-ui.md) | 8 fortalezas, 7 hallazgos, priorización |
| [03 · Arquitectura técnica](03-arquitectura-tecnica.md) | Astro/Vue/D3, API, privacidad |
| [04 · Escenarios](04-escenarios-interaccion.md) | 5 escenarios REA |
| [05 · Accesibilidad](05-accesibilidad.md) | La mejor de las cinco; 5 hallazgos menores |
| [06 · Contenido y datos](06-contenido-y-datos.md) | **Comparación final de las cinco fuentes** |
| [`capturas/`](capturas/) · [`evidencia/`](evidencia/) | 7 capturas; 3 árboles de accesibilidad, JSON de datos, escenarios |

## Limitaciones

No se probó la interacción con el globo ni con el gráfico de Global Trends, ni se abrieron "Show data table", "About the data", Data centre o blog. Sin lector de pantalla real.
