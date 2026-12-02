# 05 · Anti-patrones: lo que no conviene copiar

Prácticas observadas en las cinco páginas (incluido el propio GNB) que perjudican la experiencia, la precisión o la confianza.

| # | Anti-patrón | Dónde se vio | Por qué evitarlo | Alternativa |
|---|---|---|---|---|
| AP-1 | **Modal bloqueante en cada visita y en enlaces directos** | GNB (splash) | Quien llega desde un enlace compartido tiene que superar una barrera antes de ver lo que buscaba. | Banner no bloqueante o tour opcional solo en la primera visita (WB). |
| AP-2 | **Ocultar países con datos antiguos** | OWID ("No data"), WB ("2025 · N/A") | Borra del mapa a los países más afectados (Niger). | Mostrar el último valor con su año y un estilo diferenciado. |
| AP-3 | **Mostrar datos antiguos como si fueran actuales** | GNB (sin año), UNFPA (rango de 18 años) | Lleva a citar mal el dato. | Año por país (CMDP, barras de WB). |
| AP-4 | **Título con un año que no corresponde a los datos** | OWID ("2025") | Solo 3 países tienen dato de 2025. | "Último dato disponible (2015–2025)". |
| AP-5 | **Leyenda sin cifras** | UNFPA ("Higher/Lower") | Impide leer el mapa sin hover. | Cortes numéricos. |
| AP-6 | **Controles que parecen lo que no son** | GNB (switches que actúan como radios) | Rompe el modelo mental. | El control que corresponde a la lógica (radio para selección única). |
| AP-7 | **Paneles desacoplados** | GNB (ranking Burden frente a mapa de %) | Dos datos distintos en pantalla, uno puede leerse como el otro. | Vincular o rotular. |
| AP-8 | **Globo 3D como vista principal** | CMDP | Solo se ve media Tierra; impide comparar; depende del arrastre. | Mapa plano por defecto; globo como opción decorativa. |
| AP-9 | **Contadores en tiempo real sin explicar** | CMDP ("2,401 so far today") | Parece un dato observado y es una estimación; generó un estado vacío. | Indicar "estimación basada en 12 millones al año". |
| AP-10 | **Valores por defecto vacíos o secundarios** | WB (Trend con "World" de un solo punto; edad 15 por defecto) | La primera vista no enseña nada. | Abrir con el indicador principal y series con datos. |
| AP-11 | **Pestañas o controles sin teclado** | WB (`tabIndex=-1`), GNB (div con onClick) | Excluye a usuarias de teclado y lector de pantalla. | Patrones ARIA APG. |
| AP-12 | **Recargar del servidor en cada cambio** | UNFPA ("Please wait…") | Fricción y bloqueo en móvil. | Datos ligeros en cliente (OWID: 7 kB por indicador). |
| AP-13 | **Estado fuera de la URL** | UNFPA, GNB (capas) | No se puede compartir ni citar una vista. | Parámetros en la URL (OWID). |
| AP-14 | **Píxeles publicitarios y grabación de sesiones en páginas sobre la infancia** | UNFPA (44 terceros), WB, CMDP (Hotjar) | Riesgo reputacional y de privacidad en un tema sensible. | Analítica mínima, sin publicidad (como hace hoy GNB). |
| AP-15 | **Contenido clave en carrusel** | CMDP (7 diapositivas) | Las diapositivas posteriores se ven poco. | Scroll o cuadrícula. |
| AP-16 | **Microcopy que remite a elementos inexistentes** | WB ("details tab") | Confunde y resta confianza. | Revisar textos frente a la interfaz real. |
