# UNFPA · World Population Dashboard: resumen ejecutivo

**URL:** https://www.unfpa.org/data/world-population-dashboard
**Fecha del análisis:** 27 de noviembre de 2026
**Método:** REA (inspección pasiva, 4 escenarios automatizados en escritorio y móvil con registro de red, captura de las respuestas de datos).

![Mapa de matrimonio infantil](capturas/04-mapa-matrimonio-infantil.png)

## Qué es

Tablero de datos del informe *State of World Population* del UNFPA (Drupal + Raphaël 2.1.0 + Google Charts). Cubre unos 30 indicadores en 6 temas; el matrimonio infantil está en "Harmful Practices" junto a la mutilación genital femenina. Tiene mapa mundial, perfiles por nivel de desarrollo, **ficha por país con URL propia**, descarga XLSX global y versión en 4 idiomas (incluido español).

## Valoración general

Aporta **el contexto temático más amplio** de las cuatro fuentes (salud sexual y reproductiva, educación, derechos) y **no oculta a Niger**. Sin embargo, su interfaz es **antigua y poco precisa**: leyenda sin cifras, periodo en lugar de año, estado no compartible, recargas del servidor en cada cambio. Además tiene la **carga publicitaria y de seguimiento más intensa** de todas las páginas analizadas.

## Hallazgos clave

| # | Hallazgo | Tipo | Severidad |
|---|---|---|---|
| 1 | **Banner de privacidad solo con "OK"**, consentimiento `G111` (todo concedido) desde la carga inicial, y **44 orígenes de terceros**, incluidos píxeles publicitarios (Amazon, DoubleClick, Trade Desk, Reddit, Facebook, LinkedIn) y grabación de sesiones (Clarity). | Privacidad | 🟠 [?] según región |
| 2 | **La leyenda del mapa no tiene cifras** ("Higher ↔ Lower"). | UX / accesibilidad | 🟠 |
| 3 | **"2006–2024" en lugar del año de cada país** (Niger: dato de 2012). | Contenido | 🟠 |
| 4 | **El indicador elegido no queda en la URL**: no se puede compartir el mapa de matrimonio infantil. | UX | 🟠 |
| 5 | **Cada cambio de indicador recarga datos del servidor**; en móvil aparece una capa bloqueante "Please wait…". | Rendimiento | 🟠 |
| 6 | **El mapa no tiene alternativa en tabla** y el dashboard **no tiene landmark `main`**. | Accesibilidad | 🟠 |
| 7 | Imagen con URL rota (`https://sites/…`) y una carga observada sin CSS. | Técnico | 🟡 |

## Qué puede aprender el atlas GNB

1. **Contexto temático**: enlazar el matrimonio infantil con indicadores relacionados (fecundidad adolescente, educación, decisión sobre la propia salud).
2. **Fichas de país con URL y enlaces cruzados** a otros recursos del país (GNB ya tiene URL por país; puede sumar los enlaces).
3. **Mantener visibles los países con datos antiguos**, como hacen GNB y UNFPA, pero **con su año**.
4. Lo que **no** conviene copiar: leyenda sin números, estado fuera de la URL, píxeles publicitarios en páginas de datos sensibles.

## Índice

| Documento | Contenido |
|---|---|
| [01 · Inventario](01-inventario-interfaz.md) | Estructura, temas, ficha de país, móvil |
| [02 · Hallazgos UX/UI](02-hallazgos-ux-ui.md) | 6 fortalezas, 9 hallazgos, priorización |
| [03 · Arquitectura técnica](03-arquitectura-tecnica.md) | Drupal, Raphaël, datos, privacidad |
| [04 · Escenarios](04-escenarios-interaccion.md) | 4 escenarios REA |
| [05 · Accesibilidad](05-accesibilidad.md) | Lo que está bien y 7 hallazgos |
| [06 · Contenido y datos](06-contenido-y-datos.md) | **Comparación de las cuatro fuentes** |
| [`capturas/`](capturas/) · [`evidencia/`](evidencia/) | 9 capturas; árbol de accesibilidad, JSON de datos, escenarios |

## Limitaciones

Sin hover, sin abrir el XLSX ni la versión en español, sin lector de pantalla real. El comportamiento de privacidad se observó con la herramienta de consentimiento en modo "fuera de región" (EE. UU.); desde la UE puede diferir. Seleccionar Niger en el panel de países no se pudo automatizar (su ficha se abrió por URL).
