# 04 · Escenarios de interacción ejecutados con REA

> REA 6.10.1 `capture-browser-scenario` (Playwright + Chrome con ventana, perfil limpio).
> Definiciones: [`evidencia/escenarios/`](evidencia/escenarios/) · IDs: [`evidence-ids.txt`](evidencia/escenarios/evidence-ids.txt)

## Resumen

| Escenario | Objetivo | Resultado | Evidencia |
|---|---|---|---|
| **Pasivo** | Home: árbol de accesibilidad, scripts | ✅ | `ev_f0fc5af4…` |
| **C1** | Home: Scroll → Next slide ×2 | ✅ 7/7 | `ev_26a9492e…` |
| **C2** | Country profiles (globo) + datos | ✅ | `ev_ae4609e6…` |
| **C3** | Perfil de Niger + datos + árbol de accesibilidad | ✅ | `ev_ef36bc3a…` |
| **C4** | Global trends | ✅ | `ev_4ffd23b2…` |
| **C5** | Perfil de Niger en móvil | ✅ | `ev_6c06db40…` |

Todos los escenarios funcionaron a la primera (los nombres accesibles coincidían con los textos visibles).

## Capturas

| # | Qué muestra |
|---|---|
| [01](capturas/01-viewport-inicial.png) | Hero de la home, cifra gigante de fondo |
| [02](capturas/02-home-carrusel-sdg.png) | "The global race…": puntos antes/ahora y línea de tiempo a 2030 |
| [03](capturas/03-home-carrusel-3de7.png) | Carrusel 3/7: países frágiles 35 % frente a mundo 19 % |
| [04](capturas/04-country-profiles-globo.png) | Globo 3D, buscador, contador |
| [05](capturas/05-perfil-niger.png) | Perfil de Niger: 2,6 M / 28 %, 5,5 M / 76 % |
| [06](capturas/06-global-trends.png) | Global trends; contador como caja vacía |
| [07](capturas/07-movil-perfil-niger.png) | Perfil de Niger en móvil |

Árboles de accesibilidad de las páginas interiores: [`a11y_country-profiles.txt`](evidencia/a11y_country-profiles.txt), [`a11y_perfil-niger.txt`](evidencia/a11y_perfil-niger.txt).

## No cubierto

Arrastrar el globo, elegir país desde el globo o el combobox, interactuar con Global Trends, abrir "Show data table"/"About the data"/"Options", Data centre, blog, lector de pantalla real.
