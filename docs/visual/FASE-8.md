# Fase 8 · Cámaras

Versión 0.8.0 (146), rama `feature/visual-engine-upgrade`.

## Regla
El director de cámara (`DIR`) solo actúa antes de empezar la jugada y después del final. Mientras se juega no toca la cámara: 0 fotogramas en 300 partidas.

## Qué hace
- **Entrada a pista** (3,5 s): primer plano del portero, tu jugador de los patines a la cara y vuelo hasta la cámara de juego. Solo la primera vez que se juega cada nivel en la sesión, y solo mientras el juego espera el primer toque. Al tocar, la jugada empieza en el acto y la cámara llega en tres décimas. No sale en faltas, penaltis, tutoriales ni en la racha.
- **Repetición de golazos**: cámara lenta con las posturas reales grabadas, desde tres sitios al azar (de lado, detrás de la portería, detrás de la bola). Un toque la salta. Golazo es: tiro muy fuerte, a la escuadra, de primera o de volea. En las pruebas, 4 de 55 goles.
- **Acercamiento lento** en celebraciones y derrotas.
- Con «reducir movimiento» en el móvil no hay entrada ni acercamiento.

Ya existían y se conservan: cámara de seguimiento, cámara de la red en el gol, cámara lenta del uno contra uno y planos de los finales.

## Arreglo de la red
En los tiros a la escuadra la bola no llegaba a la profundidad que disparaba la onda, y la red exterior no se movía (0.7.2). Ahora depende del fondo que hay en cada punto.

## Coste
Grabar cuesta 0,006 ms por fotograma en el ordenador de pruebas y unos 4 MB como mucho. Los cuadros se reutilizan y no se guarda ningún jugador entre jugadas.

## Pruebas
300 partidas sin errores, memoria de 0 a 12 estable, textos en los cuatro idiomas y las 21 celebraciones que salen tras la repetición, de cara igual que sin ella (`visual/de_cara.py`). Sin medir en un móvil.

## Archivos
`next/index.html`, `next/lab/visual.js`. Dependencias añadidas: ninguna.

## 0.9.0 (148) · aprobada con un cambio
La entrada enseña al jugador de cuerpo entero, con stick y bola, en cualquier edad y forma de pantalla. Elige el lado en el que no lo tape nadie.
