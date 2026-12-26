# Jolt Physics en OkHero! (experimental, solo en /next/)

Punto de restauración: commit `cc06b70` (beta 0.2.6). Rama: `feature/jolt-physics`.

## Archivos
- `jolt-physics-1.1.2.wasm-compat.js`: JoltPhysics.js oficial, un solo hilo, WASM incluido en el archivo. Tomado de la web publicada por el proyecto (rama gh-pages, commit 02fe302, compilada desde 9ff0665: código de la 1.1.2 con el pegamento en -O3). SHA-256 `200b8de0d301459ec466efd90f91808f10ebf584c7a59b690582f9752e7a3ac2`. Licencia MIT.
- `motor.js`: adaptador. Bola dinámica con detección continua, pista, vallas, esquinas, palos, larguero, red de fuera y red del público.
- `laboratorio.js`: panel de desarrollo.
- `../index.html`: enganches en `predict()`, `update()`, `kick()`, `sync()` y `loop()`. Con `FIS` a null corre el motor original sin cambios.

## Decisiones
- Paso fijo (120 Hz, o 60) con interpolación al dibujar. La cámara lenta reduce el tiempo que entra, no el paso.
- El rebote se calcula en cada contacto según la velocidad del golpe (`rest()` y `rebound()` del motor original).
- En posesión manda `placeBall()`; al chutar o quedar suelta, manda Jolt. Nunca a la vez.
- Regla de gol: la misma del motor original.
- Interior de la red: se mantienen las fuerzas originales, porque la red dibujada depende de ellas.
- Portero: 15 cuerpos cinemáticos, uno por pieza de `gkParts()`, movidos con `MoveKinematic` en cada paso fijo entre las dos últimas posturas. La IA, las posturas y los tiempos de reacción no cambian. El rebote usa la velocidad relativa y el material de la pieza. Si una pieza salta más de 35 cm de golpe se recoloca sin velocidad.
- `holg` (6, 10 y 12 mm según perfil) adelgaza las piezas. El motor original deja colarse alguna bola entre piezas que se solapan y Jolt no; sin este margen el portero paraba un 6-9 % más.
- `empuje`: cuánto de la velocidad del portero pasa a la bola (Arcade 0, Equilibrado 0,7, Simulación 1).
- Sticks de los jugadores (0.2.9): caña y pala como cuerpos cinemáticos, leídas de la figura dibujada (`palosJ()`). Solo chocan con la bola suelta en un rechace o al perderla; no tapan tiros directos. Un stick no se activa hasta que la bola se ha separado de él. Tope de 6 m/s de impulso (`VSTICK`).
- Control de la bola (`amansa()`): entra al stick con la velocidad que trae, con un muelle amortiguado, y si viene alta cae. Con el motor original sigue el ajuste de siempre.
- Pases (0.2.10): mientras la bola va de un compañero a otro la lleva la lógica (`tickPase()`), con trayectoria calculada y corte por cercanía de un defensa. Al chutar, de primera o en el aire, pasa a Jolt.
- Dibujos del laboratorio: con profundidad, solo en pista y apagados en cada arranque.
- Punto de partida en /next/ desde la 0.2.8: Jolt con Simulación.
- La predicción guarda el estado de Jolt, simula y lo restaura.
- Si Jolt no carga o falla, el juego sigue con el motor original.

## Pendiente
Contacto entre jugadores (fase 8). Probado en un iPhone 17 Pro Max; faltan Android y móviles antiguos.

Pruebas (en la rama): `pruebas/portero.py` dispara a cada pieza del portero, `pruebas/sticks.py` a un stick y `pruebas/partidas.py` juega partidas enteras.
Banco: `node pruebas/banco.mjs 120` (en la rama).
