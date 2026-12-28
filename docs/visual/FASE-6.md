# Fase 6 · Posprocesado

Versión 0.6.0 (142), rama `feature/visual-engine-upgrade`. Incluye la 0.5.3 (141).

## Qué hace (`POST`)
La escena se pinta en una textura con antialias (MSAA x4) y pasa una sola vez por el acabado.
- **Resplandor selectivo.** Solo brilla lo que emite luz: focos, estrellas, destellos de móvil, energía, onda, relámpago y rayo del ovni. `LUCE()` hace que esos materiales rebajen el alfa de la imagen; de ahí sale la máscara. La pista crema, la valla o una camiseta blanca no brillan nunca.
- **Color según el momento** (`animo`): casi neutro jugando, más contraste en el uno contra uno, cálido en el gol. El tono frío del fallo se quitó en la 0.7.0 a petición de Xavi. Incluye la exposición, que se mueve un 3,5 % como mucho.
- **Viñeta** muy ligera jugando; algo más en el uno contra uno y en los finales.

## Lo que pedía el encargo y se ha hecho de otra forma
- ACES: cambia los colores de las láminas. En su lugar, una curva suave de contraste con las luces altas contenidas.
- Oclusión ambiental de pantalla: ensucia el sombreado anime. Siguen las sombras de contacto de la fase 3.
- Desenfoque de movimiento y de profundidad: no se incluyen; cuestan y dificultan seguir la bola.

## Rendimiento
Encendido en HIGH y MEDIUM; apagado en LOW, MIN y navegadores sin WebGL2. En el ordenador de pruebas la diferencia no sale del ruido. En un iPhone 17 Pro Max reserva unos 50 MB más en HIGH (cálculo, no medida). Objetivo: menos de 2 ms; **sin medir en un móvil**. «Medir a fondo» incluye «sin posprocesado».

## Pruebas
300 partidas, cambios de perfil en marcha, 18 móviles simulados, memoria de 0 a 12 (6 texturas más, fijas) y ocho vistas con y sin.

## Archivos
`next/index.html`, `next/lab/visual.js`. Dependencias añadidas: ninguna.

## Medida en el iPhone de Xavi (0.6.0, en carrera)
Todo 3,20 ms · sin posprocesado 3,41 · MEDIUM 2,05 · LOW 1,29 · ULTRA 7,58. El posprocesado no se distingue del ruido. Los tiempos absolutos son unas cuatro veces menores que en la 0.5.1 sin una causa clara: solo sirven para comparar dentro de la misma medida. Fase aprobada.
