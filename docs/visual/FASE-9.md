# Fase 9 (adelanto) · Perfiles gráficos y ajuste automático

Versión 0.5.2 (140), rama `feature/visual-engine-upgrade`. Se adelanta a la fase 6 porque en el iPhone 17 Pro Max de Xavi HIGH ya gasta 12,3–12,9 ms de los 16,7 disponibles.

## Medida en su iPhone (0.5.1, uno contra uno, dos pasadas)
Todo 12,94 y 12,27 ms · sin reflejo 11,06 y 10,69 · sin sombra difusa 11,07 y 11,09 · sin la fase 5 10,01 y 9,95 · como en la 0.3.10 8,42 y 9,55 · ULTRA 21,47 y 22,18. Losas, haces, valla y grada quedan dentro del ruido de la medida. El «12 o más» de la fase 2 era demasiado optimista.

## Perfiles (`GRAF.P`)
| | HIGH | MEDIUM | LOW |
|---|---|---|---|
| Densidad máxima | 2 | 1,5 | 1,15 |
| Mapa de sombras | 2048 | 1024 | 512 |
| Sombra difusa | sí | no | no |
| Reflejo | sí | sí, a menos resolución | no |
| Haces de luz | sí | sí | no |
| Coste en el ordenador de pruebas | 100 % | 65 % | 32 % |

ULTRA (densidad 3, sombras de 4096) solo se elige en el Visual Lab. Ningún perfil toca físicas, reglas ni animaciones.

## Ajuste automático (`GRAF.mide`)
- Mide el tiempo entre fotogramas, sin contar los tirones sueltos. Por debajo de unos 51 FPS baja un escalón, en un corte o en el menú; en plena jugada solo si va muy lento.
- Si al llegar a LOW no ha mejorado, el tope no es gráfico (ahorro de batería, procesador) y vuelve al perfil de partida.
- Guarda el perfil en el móvil (`stickhero-calidad`). Si va sobrado, sube un escalón como mucho una vez por sesión, y no lo repite en esa versión si no llega.

## Pruebas
15 móviles simulados con el código del juego, tres pasadas, todas correctas. Cambios de perfil en marcha sin el Visual Lab, 300 partidas y memoria de 0 a 12. **Sin probar en un Android real.**

# 0.5.3 (141) · tras medir en un Android real

**Vivo V50 Lite de Xavi (Android 16, Firefox 132), 0.5.2, en carrera:** HIGH 100,8 ms · MEDIUM 52,5 · LOW 25,8 · como en la 0.3.10 39,6 · procesador 27 ms con 386 llamadas.

- **Fallo corregido.** El ajuste comparó un tiempo del menú con uno de jugada, creyó que bajar no servía y volvió a HIGH (10 FPS). Además descartaba los fotogramas de más de 100 ms. Ahora no mezcla menú y jugada, puede bajar varios escalones de golpe y no vuelve arriba en la sesión. El ahorro de batería se reconoce por sus fotogramas idénticos de 33,3 ms.
- **Perfil MIN.** Densidad 1, sin sombras proyectadas (solo las de contacto, más fuertes) y sin contorno a más de 6,5 m.
- **LOW** rehace las sombras en fotogramas alternos.
- **Valla:** 27 piezas soldadas en 2, en todos los perfiles.

| | LOW en 0.5.2 | MIN |
|---|---|---|
| Piezas, carrera adulta | 308 | 162 |
| Piezas, uno contra uno | 222 | 111 |

Coste gráfico en el ordenador de pruebas: HIGH 100 %, LOW 33 %, MIN 25 %. Pruebas: 18 móviles simulados, 300 partidas en MIN, memoria de 0 a 12 y finales vistos en MIN. MIN, sin medir en el Vivo.

# 0.9.0 (148) · tirones y perfil

**iPhone de Xavi, 0.8.1, en un final:** HIGH 2,55 ms · MEDIUM 1,40 · LOW 1,28 · ULTRA 5,83 · procesador 0,54 ms. No es comparable con los 12–13 ms de la 0.5.1, que eran en un uno contra uno.

- **Fallo corregido.** El juego estaba en MEDIUM en ese iPhone sin necesidad. Al elegir nivel se congela para montar jugadores, y dos o tres congelones seguidos parecían lentitud. Ahora cada fotograma pesa como mucho 2,2 veces el normal de su grupo.
- Para volver a subir bastan unos 12 s fluidos (antes 27) y tiene dos intentos por versión (antes uno).
- **Montaje de jugadores:** el pantalón base se pinta una vez por equipación y talla y solo se añade el dorsal, idéntico punto por punto. La cadera se calcula con Newton, 2,4 veces más rápido y con 0,001 mm de diferencia. Mediana en 30 niveles, en el ordenador de pruebas: de 138 a unos 95 ms. El primer nivel de la sesión sigue en unos 500 ms.

Pruebas: 21 móviles simulados, 300 partidas, memoria de 0 a 12 y chuts rasos. Sin medir en un móvil.

# 0.9.1 (149) · abaratar HIGH

**iPhone de Xavi, 0.9.0, en carrera:** HIGH 15,66 ms · MEDIUM 8,90 · LOW 5,56 · ULTRA 24,18 · 442 llamadas. HIGH no cabe con margen en 16,6 ms. El ajuste subió a HIGH, vio 19,7 ms y volvió a MEDIUM: correcto. La lectura anterior («HIGH va sobrado») era errónea, porque salía de un final.

Cambios, sin diferencia visible:
1. Sombras: 5 lecturas del mapa; las otras 16 solo junto a un borde.
2. Sombra difusa de la pista: primero el anillo exterior; el resto, solo donde hay sombra.
3. Reflejo: uno de cada dos fotogramas, con su propia matriz. Al cortar de plano, siempre.
4. Bordes suavizados una sola vez (antes, en la imagen intermedia y en el lienzo) y sin guardar la profundidad.

En el ordenador de pruebas, sin tarjeta gráfica: HIGH entre un 10 y un 14 % menos; llamadas, de 361 a 304 con compañeros. Con la misma semilla, la imagen difiere menos que dos pasadas de la misma versión. Falta la medida en el iPhone: «Medir a fondo» incluye ahora resolución, tamaño de sombras, reflejo y bordes por separado.

**Resultado en el iPhone, 0.9.1, en carrera:** HIGH 12,76 ms (la segunda pasada, 12,76) · MEDIUM 7,41 · LOW 6,33 · 361 llamadas. El juego se mantiene en HIGH. Fase cerrada. La medida en uno contra uno (2,13 ms con 18 repeticiones) no es comparable: probablemente la tarjeta gráfica acelera con tanta carga.
