# Ok Hero! · normas para cualquier chat que toque este repositorio

Hay varios chats trabajando a la vez. Antes de editar y antes de subir:

1. `git fetch origin` y parte de lo último de `main` y de tu rama. No copies encima un `index.html` o `next/index.html` guardado de antes: borrarías cambios de otro chat.
2. Si `main` ha avanzado, mézclalo en tu rama (`git merge origin/main`). Nunca `push --force`.
3. El número de compilación es único para todo el repositorio: usa el siguiente al mayor que haya en `index.html` y `next/index.html`. Último usado: **134**.
4. `index.html` es la versión pública: solo se publica con el visto bueno de Xavi. `next/index.html` es la de prueba.
5. Al publicar, el número va en `VER`, `VN` y la etiqueta `PRUEBA` de `index.html`, en `version.json` y en `sw.js` (`CACHE`, `FIS` y `listo-`). Si uno no coincide, el juego sin conexión deja de estar «listo».

## Memoria: no quitar `liberaMemoria()`

Desde la 0.3.11 (131) y la 0.4.0-v7 (132). Los jugadores en `memo` y `fiTx` no se soltaban nunca: unos 520 MB en el sexto contraataque de la racha y más de 1 GB en el decimotercero. El móvil cerraba la página y el jugador lo veía como «el juego se reinicia». Ahora se mantiene en unos 340 MB.

- `buildFigures()` llama a `liberaMemoria()` al montar cada jugada y al volver al menú. Suelta lo que no está en la escena.
- Si guardas con `once()` mallas o texturas nuevas **por jugador, edad o equipación**, su clave tiene que empezar por uno de los prefijos de `SUELTA`. Lo común a todos (pista, sticks, efectos) no debe estar ahí.
- Una malla derivada de otra debe apuntar a la original con `espDe`, como hace `espejo()`; si no, se libera la original y se recalcula cada vez.
- Las texturas de caras vacían su lienzo al subir a la tarjeta gráfica: se borran de `fiTx` y de `memo` a la vez, nunca solo con `dispose()`.
- Las luces, sombras, escenas o texturas de render que crees por jugada también hay que soltarlas con `dispose()`.
- Prueba antes de subir: racha de 0 a 12 mirando `renderer.info.memory`. Las texturas deben quedarse por debajo de unas 90 y no crecer jugada tras jugada.
- `liberaMemoria()` también vacía `fieles` de los jugadores que se montaron y se cambiaron antes de dibujarse, y `inkCache` y `bolasS` son `WeakMap`: si guardas mallas en una lista o un `Map`, retienes al jugador entero.
