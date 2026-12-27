# Fase 2 · Sombreado y materiales de personajes

Versión 0.4.0-v2 (126), rama `feature/visual-engine-upgrade`.

## Medido por Xavi en su iPhone (perfil HIGH, 880x1592)
| Parte | FPS | Peor 5 % | Triángulos |
|---|---|---|---|
| Presentación | 49 | 32 | 934.000 |
| Salida | 60 | 44 | 934.000 |
| Carrera | 59 | 53 | 934.000 |
| Final | 59 | 53 | 934.000 |

Margen: la misma escena se dibuja 7 veces por fotograma sin perder ritmo; a la octava baja a 18 FPS. Quitar las cabezas ocultas no sube los FPS del iPhone, que ya iba al tope de 60; el ahorro cuenta en móviles más justos. Los tirones de la presentación salen al crear los jugadores, no al dibujar: fase 9.

## Qué cambia
- **Piel:** sombra cálida en lugar de gris, a juego con la sombra dibujada de la cara, y un filo más cálido donde acaba la luz.
- **Ropa:** sombra fría, un medio tono suave y luz de borde.
- **Protecciones y patines:** siguen negros. Reflejo del foco y una banda de luz que dan la forma. Sin tinte azul.
- **Luz del parqué:** los bordes en sombra recogen un poco de luz del suelo.
- **Contorno variable:** más fino donde da la luz, más grueso debajo y en sombra.
- **Pelo, caras y casco:** sin tocar, porque son el dibujo de la lámina.
- **Cabezas ocultas:** su contorno ya no se dibuja, y la que da sombra es una forma simple.
- **Memoria:** se liberan las texturas de los esqueletos. El contador ya no sube de jugada en jugada.

## Triángulos por escena
| Escena | Antes | Ahora | |
|---|---|---|---|
| Menú | 227.000 | 159.000 | −30 % |
| Carrera, 7 años | 327.000 | 226.000 | −31 % |
| Carrera, adulto con compañeros | 555.000 | 370.000 | −33 % |
| Uno contra uno | 498.000 | 334.000 | −33 % |
| Detrás de la portería | 626.000 | 379.000 | −39 % |
| Gol y celebración | 693.000 | 401.000 | −42 % |

## Visual Lab
Dos efectos nuevos con interruptor y fuerza: "Sombreado por material" y "Contorno variable". "Antes" apaga todo lo de la fase 2. Frente a la 0.3.10 publicada, los colores son los mismos y solo difieren los bordes, por menos de un píxel de diferencia en la cámara de la prueba.

## Pruebas
900 partidas automáticas sin errores. Sin medir todavía el coste del sombreado nuevo en un móvil.

## Archivos
`next/index.html` (sombreador `SOMBRA`, contornos `INK` e `INKS`, `fielPon`, `buildFigures`), `next/lab/visual.js`. Dependencias añadidas: ninguna.

## Limitaciones
- La sombra de la cabeza en el suelo es algo más redonda: pierde las puntas del pelo.
- La cara no recibe sombras del cuerpo ni de otros jugadores, para respetar la lámina.
