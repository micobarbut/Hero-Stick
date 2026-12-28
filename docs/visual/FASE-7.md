# Fase 7 · Efectos anime

Versión 0.7.0 (143), rama `feature/visual-engine-upgrade`.

## El sistema (`VFX`)
Hasta 260 efectos en una sola malla: una llamada de dibujo para todos, con cuadros reutilizados. Solo dibujan: no escriben en la bola, los jugadores ni las reglas.

| Momento | Qué se ve |
|---|---|
| Chut | Rayas y humo; si es fuerte, estallido, anillo en la pista, trazos y barrido de la pala |
| Bola | Estela con núcleo claro y filo naranja, más viva cuanto más rápida |
| Palo | Estallido amarillo, anillo, temblor y fotograma de impacto |
| Parada y valla | Estallido o rayas según la fuerza |
| Gol | Fotograma de impacto, estallido en la red y dos cañones de confeti |
| Frenada y arrancada | Humo a los pies y trazos bajos |
| Choque y caída | Anillo, rayas y humo |
| Uno contra uno, chut fuerte y celebración | Líneas de velocidad en los bordes, redibujadas a 12 por segundo |

- **Fotograma de impacto:** una décima de segundo a tintas, solo en el gol y el palo fuerte, y como mucho uno cada 1,4 s.
- **Temblor de cámara:** se calla mientras el dedo apunta.
- Con «reducir movimiento» activado en el móvil no hay temblor, líneas animadas ni fotogramas de impacto.
- El confeti y el polvo antiguos (una pieza por papelito) pasan a este sistema.
- El aura de energía ya no acaba en un corte recto: se funde con la pista.

## Perfiles
Impactos, humo y confeti, en todos. Líneas animadas y fotograma de impacto, solo en HIGH y MEDIUM; en LOW y MIN siguen las líneas fijas de siempre.

## Pruebas
600 partidas sin errores (máximo de 117 efectos a la vez), 48 chuts con y sin efectos con los mismos goles (17), memoria de 0 a 12 sin crecer y cambios de perfil. Sin medir en un móvil.

## Archivos
`next/index.html`, `next/lab/visual.js`. Dependencias añadidas: ninguna.

# 0.7.1 (144) · tras probarlo Xavi

- **Gol:** fuera el estallido, el destello y el fotograma de impacto; la red frena la bola, no hay choque. Ahora la red se hincha un 45 % más y ondea, la estela se apaga al entrar, se desprende pelusilla y el confeti sale 0,28 s después.
- **Líneas de velocidad:** quitadas, también las fijas que ya había en el uno contra uno.
- **Temblor de cámara:** quitado, también el que ya había en choques y celebraciones.
- **Reflejo en la pista:** 0,50 en HIGH y MEDIUM.
- El fotograma de impacto queda solo para el palo fuerte.

Pruebas: 300 partidas sin errores y memoria de 0 a 12 estable.

# 0.7.2 (145) · las dos redes

- Una bola muy fuerte mueve también la red exterior (`redFuerte`, `mueveExt`): la interior la empuja, se comba hacia fuera y vuelve ondeando. Sigue sujeta a los palos, el larguero, el aro y la base.
- «Muy fuerte» se mide sobre el tope de cada categoría. Fuerza 0,70: no se mueve. 0,85: unos 10 cm. 1: entre 19 y 25 cm.
- Solo es dibujo: la bola y el gol no cambian. Se comprueba con `visual/red_ext.py`.

Pruebas: 300 partidas de la 0.7.1 y 300 de la 0.7.2 sin errores. La primera tanda de la 0.7.1 se cortó porque el ordenador de pruebas se quedó sin memoria; repetida, el navegador se mantuvo estable en unos 2 GB.
