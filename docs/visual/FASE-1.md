# Fase 1 · Auditoría y medición

Rama `feature/visual-engine-upgrade`, partiendo de la 0.3.10 (124). No cambia nada de la beta pública ni de la prueba.

## Qué motor lleva
| Parte | Hoy |
|---|---|
| Motor | Three.js r128 sobre WebGL 2, una sola página, sin empaquetador ni dependencias npm |
| Física | JoltPhysics.js 1.1.2 (versión fija) y motor propio de reserva; nunca los dos a la vez |
| Modelos | Todo se genera por código. No hay archivos glTF/GLB |
| Caras | Dibujos de las láminas (WebP) compuestos en lienzo, en mallas con relieve |
| Materiales | Toon propio de tres tonos (tela, pelo, protecciones, piel), con luz de borde y brillo; 12 sombreadores propios |
| Contornos | Casco invertido, con grosor según la distancia |
| Luz | 1 ambiental y 1 direccional, con sombra PCF suave de 2048 |
| Antialias | MSAA del navegador. Sin posprocesado |
| Densidad | Hasta 2x, fija. Sin perfiles ni ajuste automático |
| Público | Ya va por instancias (2 llamadas de dibujo) |

## Lo medido (840x1040, WebGL 2)
| Escena | Llamadas | Triángulos | De ellos, sombra | Texturas en escena |
|---|---|---|---|---|
| Menú | 91 | 227.000 | 48.000 | 79 MB |
| Carrera, 7 años | 163 | 327.000 | 82.000 | 89 MB |
| Carrera, adulto con compañeros | 241 | 555.000 | 248.000 | 163 MB |
| Uno contra uno | 222 | 498.000 | 207.000 | 145 MB |
| Detrás de la portería | 272 | 626.000 | 207.000 | 134 MB |
| Gol y celebración | 299 | 693.000 | 207.000 | 129 MB |

- Texturas: estimación sin comprimir, con mipmaps, suponiendo que siguen en memoria. Datos completos en `base_0310.json`.
- Lógica y posturas: 1,4 ms de mediana y 4 ms en el peor 5 %, en el ordenador de pruebas (no es un móvil).
- Descarga: página de 1,5 MB (0,6 comprimida), imágenes 11,1 MB, motor 0,6 MB, física 2,7 MB.
- **Los FPS no se han medido**: aquí no hay tarjeta gráfica. Los mide el Visual Lab en el móvil.

## Hallazgos
1. **Cabezas ocultas.** De los 77.700 triángulos de un jugador, 40.750 (52 %) son la cabeza antigua, que ya no se ve: queda solo para dar sombra y su contorno se dibuja para nada. Sustituida por una forma simple: 693.000 → 401.000 triángulos en la escena de prueba (−42 %), con 24 píxeles distintos de 218.400.
2. **Fuga de memoria pequeña.** Cuatro texturas por jugada en la escena medida: son las de los esqueletos de los jugadores de campo, que no se liberan al montar la siguiente. Comprobado: al liberarlas, el contador vuelve a su sitio.
3. **3,7 MB de imágenes que nadie pide** en `cab/` (las `h1*`, `t1*` y anteriores).

## Lo pedido frente a lo que ya hay
| Pedido | Estado | Propuesta |
|---|---|---|
| Toon, 2-3 tonos, borde, brillos, materiales distintos | Existe | Afinar en la fase 2, sin rehacer |
| Contorno de grosor variable | Existe por distancia | Añadir variación por zona |
| IK de dos huesos, límites por articulación, patinaje con ruedas, validador de posturas, mirada, movimiento secundario | Existe | Revisar casos concretos en la fase 4 |
| Público por instancias, cámara de gol, cámara lenta, estela, aura, confeti | Existe | Ampliar |
| Perfiles gráficos y calidad automática | No | Base hecha en el Visual Lab |
| Sombra de contacto, oclusión, bloom, corrección de color, desenfoque | No | Fases 3 y 6, solo en momentos de cámara |
| Líneas de velocidad, fotogramas de impacto, estirados | No | Fase 7 |
| Presentación y entrada a pista, repetición completa | No | Fase 8 |

## Qué no conviene hacer
- **WebGPU y TSL:** obligan a cambiar de versión de Three.js y a reescribir los 12 sombreadores propios. Riesgo alto, sin mejora visible.
- **glTF, Draco y Meshopt:** comprimen modelos en archivo, y aquí no hay ninguno.
- **KTX2:** las caras se componen al vuelo en un lienzo y no se pueden comprimir así. Solo serviría para el público y las paredes.
- **ACES durante el partido:** desatura y cambiaría los colores de las láminas y las equipaciones. Mejor una corrección de color propia, y ACES solo a prueba en el laboratorio.
- **PBR en la pista:** choca con el dibujo anime. Mejor reflejos y brillo de parqué dibujados.
- **Oclusión ambiental de pantalla completa:** cara en móvil. Mejor sombra de contacto dibujada bajo cada figura.

## Visual Lab
`next/lab/visual.js`, unas 90 líneas, sin dependencias. Botón en el menú y en la pausa. Solo se carga en `/next/`.
- Antes, ahora y pantalla partida con corte móvil. "Antes" es idéntico píxel a píxel al juego actual (0 píxeles distintos).
- Perfiles LOW (1x, sombra 512), MEDIUM (1,5x, 1024), HIGH (2x, 2048: el de hoy) y ULTRA (3x, 4096), y modo automático que baja la resolución.
- Interruptores de sombras, contornos, público y cabezas ocultas; luz del foco y del ambiente.
- "Grabar 30 s jugando": FPS, peor 5 % y tirones por parte del juego. "Medir margen": cuántas veces se puede dibujar la escena antes de perder fotogramas, es decir, cuánto efecto nuevo cabe. Los dos dan un resultado para copiar.
- Los efectos de las fases siguientes se añaden con `lab.efecto({...})` y entran solos en la comparación.

## Pruebas
900 partidas automáticas sin errores. Montando sin la rama, la 0.3.10 sale idéntica (mismo md5).

## Archivos
- Nuevos: `next/lab/visual.js`, `docs/visual/FASE-1.md`, `docs/visual/base_0310.json`.
- Modificado: `next/index.html` (tres enganches: variable, bucle de dibujo y carga del laboratorio).
- Dependencias añadidas: ninguna.

## Limitaciones
- GitHub Pages solo sirve `main`: para abrir el laboratorio en un móvil hay que llevarlo a `/next/`.
- Sin medir en ningún móvil real.
- La pantalla partida dibuja dos veces: sus FPS no valen como medida.
