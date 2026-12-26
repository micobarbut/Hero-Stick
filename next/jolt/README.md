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
- Portero: fase 6. De momento usa `gkHit()`, con un barrido cada 4 cm para que la bola no lo atraviese.
- La predicción guarda el estado de Jolt, simula y lo restaura.
- Si Jolt no carga o falla, el juego sigue con el motor original.

## Pendiente
Portero como cuerpos cinemáticos, stick, patinaje, y prueba en móviles reales.

Banco: `node pruebas/banco.mjs 120` (en la rama).
