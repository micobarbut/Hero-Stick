# Fase 4 · Anatomía y animación

Versión 0.4.0-v4 (128), rama `feature/visual-engine-upgrade`.

## Qué cambia
- **Dos manos en el stick** (`agarre`): en el regate y la finta ninguna mano se suelta. El cuerpo se dobla lo necesario para que lleguen las dos.
- **Stick fuera de la pierna** (`aparta`): si el stick va a atravesar muslo, rodilla o espinilla, se aparta hacia delante lo justo.
- **Frenada** (`frena`): cadera atrás y patines cruzados a la marcha. A los 7 años, en cuña. Solo es la postura: la distancia de parada y el control no cambian.
- **Bola que se escapa** (`zancadaBola`): el stick va cerca del cuerpo mientras la bola está lejos y, al llegar, se adelanta la pierna de ese lado.
- **Giro anticipado** (`adonde`): el cuerpo se orienta hacia donde irá en un cuarto de segundo, según el recorrido marcado.

## Medidas, antes y ahora
Tres series de 11 movimientos en 5 edades, 25.725 posturas cada una:

| | antes | ahora |
|---|---|---|
| stick dentro de la pierna | 383 | 5 (dos o tres seguidos, unos 4 cm) |
| codo por encima de 150° | 169 | 115 (máximo de 162° a 156°) |
| tirones de codo en juego | 926 | 734 |
| tirones de rodilla en juego | 2106 | 1888 |

Esas tres series son de la compilación anterior al último ajuste del stick; la final se midió después con una serie: 3 posturas con roce frente a 115.

- Celebraciones y derrotas, 7 y 16-17 años: de 1588 posturas con el stick dentro de la pierna a 6; con el último ajuste, las 11 derrotas en 12, 16-17 y 25 años quedan en 0.
- Patines a más de 30° de la marcha, en zigzag: 14/12/10/15/21 % a 9/5/9/14/11 % (de menor a mayor edad). Detrás de la portería: 2/8/4/12/3 % a 1/3/3/5/1 %.
- Con los cinco efectos apagados, las medidas son idénticas a las de la 0.4.0-v3.

## Visual Lab
Cinco interruptores nuevos. Se comparan con las vistas "Antes" y "Ahora"; en la pantalla partida las dos mitades llevan el mismo movimiento.

## Pruebas
900 partidas automáticas sin errores. Sin medir en un móvil. En el ordenador de pruebas el cálculo de posturas sube hasta unos 0,8 ms por fotograma en zigzag y no cambia en los finales.

## Archivos
`next/index.html` y `next/lab/visual.js`. Dependencias añadidas: ninguna.

## Limitaciones
- En un cambio de sentido de 180° los patines aún resbalan unos fotogramas: el recorrido lo marca el dedo y cambia de golpe.
- En algunas caídas de adultos un pie se hunde 4 cm un instante, igual que antes.

# Revisión tras probarla en el iPhone · 0.4.0-v5 (129)

Lo que falló: patinaba sin impulso y con el cuerpo rígido, la bola se movía sin tocar la pala y las manos no agarraban como en hockey patines.

- **Patinaje** (`patinaje`, `cadencia`, `PASO2`): empuje hacia fuera y atrás, traslado de peso, giro de tronco y hombros, brazos que acompañan. El ritmo va casi a tiempo real aunque la jugada vaya a cámara lenta, y al arrancar la primera pierna ya empuja. Los de 7 años dan pasos más cortos y rápidos. También en compañeros.
- **Bola en la pala** (`pegada`, `acercaBola`): la pala se coloca tocando la bola con su forma real; al cambiar de lado, la bola rueda por la punta. Si faltan centímetros, se mueve el dibujo de la bola (hasta 17 cm), nunca la física.
- **Agarre** (`manos`): patinando, la mano de abajo al 40 % del stick y la de arriba en la punta, con el stick más vertical. En la finta el stick se abre y las manos se juntan al 14 %.
- **Visual Lab:** tres interruptores más: «Patinaje con impulso», «Bola en la pala» y «Agarre».

900 partidas automáticas sin errores. Sin medir en un móvil. Limitación: al armar el chut la pala se separa de la bola a propósito unos fotogramas.

# Segunda revisión tras probarla en el iPhone · 0.4.0-v6 (130)

Lo que falló: jugadores bloqueados sin celebrar, saltos en la portada y movimientos poco fluidos y acelerados.

- **Jugadores bloqueados.** Error de la v4: la persecución de la bola y la expresión de la cara usaban la misma propiedad (`f.gx`). Una guardaba un número y la otra un texto; el cálculo del cuerpo se rompía y el validador repetía la última postura buena hasta el final. No dependía de quién estuviera cerca. Ahora son propiedades distintas y, si una postura sale rota, `limpiaF` borra la memoria del jugador. Posturas rotas: 4302 en 70 partidas antes, 0 en 900 ahora. La beta pública 0.3.10 no tiene este error.
- **Gestos que se acababan antes que la escena.** El puño, los dos saltos, la pesca, la caída en tabla, la rodilla y «la culpa es del stick» siguen vivos hasta el final. Compañeros y rivales respiran también al celebrar o lamentarse.
- **Portada.** El agarre abierto de la v5 no se alcanzaba y el cuerpo se corregía en cada fotograma. En la portada las manos se separan lo que da el brazo. Fotograma a fotograma, menos de 0,4 cm en las 8 categorías (antes, 2 a 4 cm). También corregido un salto antiguo de la mano izquierda.
- **Fluidez.** El cuerpo, el codo y el agarre se mueven con inercia; el codo no duda entre dos posturas; el pie no salta al pasar bajo la cadera ni al llegar al límite de apertura.
- **Ritmo.** Cadencia de patinada alrededor de un 30 % más baja y arranque menos acelerado. La velocidad de juego no cambia.

Pruebas: 900 partidas automáticas sin errores, con recuento de posturas rotas incorporado a la prueba. Sin medir en un móvil.

Ajustes finales de la v6:

- **Recepción y cambio de lado.** La mano de arriba acelera y frena (`MANOW`), la pala se anticipa a la bola y sale hacia ella progresivamente, y ninguna mano se pega a su hombro. Tirones de codo en juego: 409 (v5), 167 ahora; de mano, 115 y 43. El tirón máximo de codo en el rechace baja de 22 a menos de 13 cm.
- **Agarre.** Vuelve a la separación de la v5 (mediana 0,38-0,40 del stick), sin su temblor. Solo se juntan más si la pala se despegaría de la pista.
- La medición espera ahora al motor de físicas: antes daba dos resultados distintos según si había cargado.

Limitación: si la bola llega muy lejos, unos 90 cm, la pala tarda unos fotogramas en alcanzarla.

Publicada en `/next/` como **0.4.1 (134)**, fusionada sobre la 0.4.0 (133) con la liberación de memoria. En la misma versión, `fieles`, `inkCache` y `bolasS` dejan de retener jugadores retirados. 900 partidas automáticas en tres tandas, sin errores ni posturas rotas.

# Finales · 0.4.2 (135)

- **Planos separados.** Jugador solo y después portero solo (o el defensa que roba la bola). También en los fallos, donde antes salía primero el portero. En la caída y en el instante de la parada se ve la acción; luego se corta.
- **Azar.** Cada figura saca la suya al azar. Antes, compañeros y defensas la heredaban de un mismo número.
- **Rescatadas 12** que se quitaron el 24-12 (0.1, pruebas v58 y v60) al rehacer los cuerpos: selfie, caballito, cantante, helicóptero, robot, derrite y hoyo (jugador); siesta, gallina, tortuga, bandera y derrite (portero). Adaptadas a los brazos y cuellos actuales.
- Los defensas eligen entre 16 celebraciones y 7 derrotas (antes 8 y 5). En el plano individual ya no tropiezan con la valla.

Pruebas: 900 partidas en tres tandas, sin errores, un único protagonista visible en cada plano y las 51 animaciones vistas. Racha de 0 a 12 en tres categorías: 71 texturas como máximo. Sin medir en un móvil.

# Finales · 0.4.3 (136)

- **Nadie desaparece.** Los planos siguen separados, pero en cada corte `coloca()` reparte a los demás detrás del protagonista, a unos 3 m o más, o fuera de campo, y siguen con su gesto. Si el jugador marca pegado al portero o detrás de la portería, lo celebra en pista abierta.
- **Bandera blanca** cosida al stick: se coloca y gira con el palo, también en zurdos.
- **Rescatadas, rehechas:** caballito (la mano no agarraba el stick: lo apartaba `aparta`; excepción `f.monta`), cantante, selfie, helicóptero, robot, derrite y hoyo; siesta, gallina, tortuga y derrite del portero.
- **Hoyo:** al bajar de la pista, `sueloDe` devolvía los patines a la superficie y las piernas giraban sin control. Con `f.pozo` el suelo baja con el cuerpo.

Pruebas: 900 partidas en tres tandas y 300 más con el último ajuste, sin errores, con todos visibles y nadie tapando al protagonista. `visual/agarre_fin.py` mide la palma sobre el stick en todos los finales. Sin medir en un móvil.

# Portero y gestos del fondo · 0.4.4 (137)

- **Entre las piernas.** La pala estaba 25 cm a un lado del hueco y con el talón levantado: en Sénior, el raso al centro era gol el 100 % de las veces con cualquier fuerza. Ahora: flojo y medio 0 %, muy fuerte 44 % (27 tiros por fuerza). El motor de choques no cambia.
- **Efecto en la dificultad.** En Sénior, parado y sin fintar, casi solo se marca así o ajustando al palo. Con finta, los rasos al centro y al primer lado entran entre el 31 y el 63 % (16 tiros por punto).
- **Fondo.** Cada equipo hace un mismo gesto a la vez; en un robo, el jugador se une al de los suyos cuando pasa al fondo.
- **Reacción en Sénior.** Con el hueco cerrado, la media de gol en Sénior bajaba del 23 al 17 %. El portero reacciona 0,08 más tarde (`react`, solo en jugada; penaltis y faltas igual que antes) y vuelve al 22 %; la categoría anterior está en el 29 %. 336 tiros sin finta y 336 con finta.
- **Corona del portero.** El aro rodea el casco también por delante; con porteros zurdos salía boca abajo.

Pruebas: 900 partidas en tres tandas, sin errores. Sin medir en un móvil. Tras el cambio de la corona, 300 partidas más, limpias.
