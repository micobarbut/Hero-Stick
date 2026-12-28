# Fase 5 · Pista y pabellón

Versión 0.5.0 (138), rama `feature/visual-engine-upgrade`.

## Qué cambia
- **Reflejo en la pista** (`REF`): la escena se pinta una vez más desde debajo del suelo, al 42 % de resolución, sin contornos, redes, haces ni sombras nuevas. En el reflejo el techo y las paredes van en claro: con su verde oscuro ensuciaban el crema y tapaban las botas negras.
- **Losas**: las juntas las dibuja el material, nítidas a cualquier distancia, con canto iluminado, tono propio por losa y marcas de rueda que además reflejan menos. Hacen de mapa de relieve y de rugosidad.
- **Valla**: paneles de 4 m con tornillos, zócalo, junta bajo el pasamanos, destellos que se mueven con la cámara y esquinas en verde con franja naranja (antes, una tabla marrón lisa). Los logos no cambian.
- **Pabellón**: haces de luz de 12 focos, más marcados en el uno contra uno y en el gol.
- **Grada**: borde de luz, filas altas en penumbra, barrido de luz y destellos de móvil en el gol.
- **Portería**: brillo de metal pintado. La red principal no se toca.
- **Arreglo**: `scene.onBeforeRender` se asignaba dos veces y la segunda anulaba `sigueSol()`; la zona de sombras no seguía a la cámara.

## Lo que pedía el encargo y se ha hecho de otra forma
- PBR y Environment Maps: se sustituyen por materiales dibujados y el reflejo real; el PBR choca con el trazo anime.
- Light Probes: no se usan. Teñirían las caras, que deben respetar la lámina.

## Coste
| Escena | Llamadas antes | Ahora |
|---|---|---|
| Menú | 92 | 168 |
| Carrera, 7 años | 161 | 259 |
| Carrera adulta con compañeros | 242 | 372 |
| Uno contra uno | 220 | 340 |
| Detrás de la portería | 266 | 419 |

Texturas en memoria: unas 4 más, fijas; en la racha de 0 a 12 no crecen. Si el juego baja de unos 42 FPS de media durante la jugada, el reflejo se apaga solo hasta recargar (`REF.lento`). Sin medir en un móvil.

## Visual Lab
Seis interruptores nuevos: reflejo, losas, valla, haces, grada y portería. "Antes" los apaga todos.

## Pruebas
900 partidas automáticas en tres tandas, memoria en racha de 0 a 12 y prueba del laboratorio. Las partidas comprueban las reglas, no el dibujo; el dibujo se ha visto en ocho vistas.

## Archivos
`next/index.html`, `next/lab/visual.js`. Dependencias añadidas: ninguna.

# 0.5.1 (139)

- **Stick en el suelo.** Se colocaba respecto al jugador y giraba con él: hasta 145 cm de un fotograma a otro, en 9 finales. Ahora queda fijo en la pista.
- **Visual Lab.** «Medir margen» dejaba el resultado fuera de la pantalla. Lo sustituye «Medir a fondo»: siempre en HIGH, apaga los efectos de uno en uno y da los milisegundos de cada uno, arriba del panel.
- **Reflejo.** 5 lecturas en vez de 9. Si se apaga por ir lento, vuelve a probar al cambiar de resolución.
- **iPhone de Xavi en ULTRA (1320x2388, 0.5.0):** 39 FPS en el uno contra uno, 41 en jugada, 49 en el final. En HIGH, sin medir.

Pruebas: 300 partidas automáticas sin errores.
