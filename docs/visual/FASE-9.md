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
