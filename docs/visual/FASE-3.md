# Fase 3 · Iluminación y sombras

Versión 0.4.0-v3 (127), rama `feature/visual-engine-upgrade`.

## Coste de la fase 2 en el iPhone de Xavi
La escena se dibuja 12 veces por fotograma, el tope de la prueba, cerca de 60 FPS (53 en el peor caso). No es comparable al 7 de la fase 1: aquel se midió en carrera y estos en una jugada.

## Qué cambia
- **Sombra de contacto** (`contacto`, `huellas`): huellas suaves bajo patines, guardas del portero, bola y postes, y bajo cadera, espalda y cabeza en las caídas. Todas en una sola llamada de dibujo. Se apagan al levantar o inclinar el pie. También oscurece la pista junto a la valla.
- **Sombra difusa** (`pistaS`): nítida donde el objeto toca la pista y más suave cuanto más lejos. Solo en la pista. Las piezas finas pegadas al suelo, como el stick, conservan su sombra nítida.
- **Focos en la pista:** brillos de los focos del techo que se mueven con la cámara. Son dibujados, no un reflejo real de la escena.
- **Luz del momento** (`momento`): en el uno contra uno y en el gol, el foco se cierra sobre la jugada y bajan de luz la grada, las paredes, la valla y el resto de la pista. En los tutoriales no actúa.

## Visual Lab
Cuatro efectos nuevos con interruptor y fuerza. "Antes" los apaga: comparado con la 0.3.10 publicada, no hay ninguna zona de color distinta, solo bordes.

## Pruebas
900 partidas automáticas sin errores. Vistas con la cámara del juego: carrera, uno contra uno, detrás de la portería, gol, caída, menú y equipación. Sin medir en un móvil.

## Archivos
`next/index.html` (material de la pista, `contacto`, `huellas`, `momento`, materiales de la grada) y `next/lab/visual.js`. Dependencias añadidas: ninguna.

## Limitaciones
- La sombra difusa hace 14 lecturas de búsqueda y 20 de filtro por punto de pista en sombra: es lo más caro de la fase. En móviles justos habrá que apagarla en LOW (fase 9).
- Los jugadores no se reflejan en el parqué: fase 5.
- La cara no recibe sombras, para respetar la lámina.

## Nota para las pruebas
No congelar `Math.random` en un valor fijo: todos los identificadores de Three.js salen iguales y `espejo()` da a los zurdos la malla de otra pieza (cuerpos que faltan). Usar una semilla que varíe.
