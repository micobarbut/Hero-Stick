# Ok Hero! · normas para cualquier chat que toque este repositorio

Hay varios chats trabajando a la vez. Antes de editar y antes de subir:

1. `git fetch origin` y parte de lo último de `main` y de tu rama. No copies encima un `index.html` o `next/index.html` guardado de antes: borrarías cambios de otro chat.
2. Si `main` ha avanzado, mézclalo en tu rama (`git merge origin/main`). Nunca `push --force`.
3. El número de compilación es único para todo el repositorio: usa el siguiente al mayor que haya en `index.html` y `next/index.html`. Último usado: **185**.
4. `index.html` es la versión pública: solo se publica con el visto bueno de Xavi. `next/index.html` es la de prueba.
   `sw.js` no toca nada de `/next/`: antes, con la red lenta, abría allí la copia de la pública. No quitar esa línea.
   Al subir a `/next/`, poner el mismo número en `next/version.json`: así avisa a quien tenga abierta una versión de prueba antigua.
5. Al publicar, el número va en `VER`, `VN` y la etiqueta `PRUEBA` de `index.html`, en `version.json` y en `sw.js` (`CACHE`, `FIS` y `listo-`). Si uno no coincide, el juego sin conexión deja de estar «listo». Además hay que cambiar las seis rutas `'next/cab/` por `'cab/` y añadir `k<id>e` y `k<id>t` de cada club a `CAB` en `sw.js` y a `cab/`. El CP Tordera (100) es público desde la 161, con el aviso de Xavi del 30 dic 2026. Cualquier otro club necesita su permiso y su visto bueno antes de salir en la pública.
   También: quitar `<base href="../">` y `noindex`, poner el manifiesto. La 154 salió con `<base>` y se publicó sin caras, logo, letra ni icono. **La candidata se prueba siempre servida en `/Hero-Stick/`, nunca en la raíz del servidor**, y sin un solo 404.

## Memoria: no quitar `liberaMemoria()`

Desde la 0.3.11 (131) y la 0.4.0-v7 (132). Los jugadores en `memo` y `fiTx` no se soltaban nunca: unos 520 MB en el sexto contraataque de la racha y más de 1 GB en el decimotercero. El móvil cerraba la página y el jugador lo veía como «el juego se reinicia». Ahora se mantiene en unos 340 MB.

- `buildFigures()` llama a `liberaMemoria()` al montar cada jugada y al volver al menú. Suelta lo que no está en la escena.
- Si guardas con `once()` mallas o texturas nuevas **por jugador, edad o equipación**, su clave tiene que empezar por uno de los prefijos de `SUELTA`. Lo común a todos (pista, sticks, efectos) no debe estar ahí.
- Una malla derivada de otra debe apuntar a la original con `espDe`, como hace `espejo()`; si no, se libera la original y se recalcula cada vez.
- Las texturas de caras vacían su lienzo al subir a la tarjeta gráfica: se borran de `fiTx` y de `memo` a la vez, nunca solo con `dispose()`.
- Las luces, sombras, escenas o texturas de render que crees por jugada también hay que soltarlas con `dispose()`.
- Las caras no guardan su dibujo: si el móvil pierde la tarjeta gráfica hay que repintarlas (`webglcontextrestored`, al final de `index.html`). Una textura nueva que vacíe su lienzo necesita `pinta()` y estar en `fiTx` o `cabMats`.
- Prueba antes de subir: racha de 0 a 12 mirando `renderer.info.memory`. Las texturas deben quedarse por debajo de unas 90 y no crecer jugada tras jugada. Mirar también los MB reales, no solo el número: hasta la 177 subía a 278 por copias de 4×4 píxeles de las caras antiguas, que nadie ve y casi no ocupan; desde la 178 `preparaCaras()` no las prepara si la cabeza es fiel (`f.fiel`). De referencia, racha de 0 a 18: entre 51 y 99 texturas y un tope de unos 310 MB con más jugadores en pista.
- `liberaMemoria()` también vacía `fieles` de los jugadores que se montaron y se cambiaron antes de dibujarse, y `inkCache` y `bolasS` son `WeakMap`: si guardas mallas en una lista o un `Map`, retienes al jugador entero.

## Finales: un protagonista por plano

- Orden fijo: primero el jugador, después el portero; si le roban la bola, después el defensa que se la quita. `fase()` dice el plano (0 aún en juego, 1 jugador, 2 el otro, 3 la onda). **Nadie desaparece de la pista:** en cada corte, `coloca()` deja a los demás detrás del protagonista o fuera de campo.
- Las animaciones salen con `alAzar()`: azar puro, sin repetir la misma dos veces seguidas. No volver a la baraja.
- Hay 22 celebraciones y 13 derrotas de jugador, 8 y 8 de portero. No quitar ninguna sin permiso de Xavi: si una falla con los cuerpos nuevos, se arregla.
- Las que se desplazan tienen su hueco en `SITIO`; si se añade otra, darle el suyo.
- El stick que se suelta (`f.suelta`) queda anclado a la pista con `f.sM` (`suelto()`): el jugador gira y el stick no. Comprobarlo con `visual/stick_suelo.py`: 0 cm por fotograma.
- Al fondo, el equipo que **gana** hace un único gesto y a la vez (`S.anim.eq`). En el que **pierde**, cada jugador hace uno distinto (regla de Xavi, 2 ene 2027): los reparte `repartePena()` sin repetir el del protagonista ni uno parecido al del portero, y empiezan con una décima de diferencia (`pierde()`). Los gestos de fondo están en `PENL`; los nuevos, en `PENF`: se hacen en el sitio y sin objetos.

## Portero: la pala tapa entre las piernas

- En las posturas de espera (`cuclillas`, `media`, `rodilla`) la pala va plana en el suelo, delante del hueco. Si se cambia una postura, pasar `visual/entrepiernas.py`: raso al centro, flojo o medio, 0 % de gol.
- Coge el stick por el mango (`MANGO`, en `gkFinal()`): la pala no se mueve de su sitio y el tronco se inclina para que el guante siga bajo. Si se toca, pasar también rasos a los dos lados: con la mano alta entraba el 66 % por el lado del stick en los pequeños.
- Un raso muy fuerte (`SALTA`, relativo a cada categoría) bota en la pala y pasa por encima (`saltaStick()`); entra algo menos de la mitad de las veces en Sénior.

## Escenario y reflejo de la pista

- `scene.onBeforeRender` tiene un único dueño: llama a `sigueSol()`, `fielMira()` y `REF.pinta()`. No reasignarlo, o se pierden las sombras o el reflejo.
- Lo transparente o caro que se añada a la escena y no deba reflejarse va en `REF.oculta`.
- Las juntas de las losas las dibuja el material de la pista, no la textura.

## Calidad gráfica: `GRAF` manda

- Resolución, tamaño de sombras, sombra difusa, reflejo y haces se deciden solo en `GRAF` (perfiles HIGH, MEDIUM, LOW y MIN, con ajuste automático). No llamar a `setPixelRatio` ni cambiar `sun.shadow.mapSize` o `renderer.shadowMap.autoUpdate` en otro sitio.
- Las sombras leen 5 puntos del mapa y solo leen los demás junto a un borde; el reflejo se pinta uno de cada dos fotogramas (`refc`). No quitarlo: HIGH va justo en un iPhone 17 Pro Max.
- En HIGH y MEDIUM los bordes los suaviza `POST`, no el lienzo (`POST.nat`). Si algo se dibuja directamente en el lienzo, saldrá con dientes.
- Todo efecto nuevo que cueste rendimiento lleva su interruptor en `GRAF.P`, apagado en LOW y MIN.
- Si se toca `GRAF.mide`, pasar `visual/graf_sim.js`: 21 móviles simulados, todos bien (`node visual/graf_sim.js <html>`). Un congelón suelto al montar jugadores no cuenta como lentitud. No comparar nunca tiempos del menú con tiempos de una jugada.

## Posprocesado: `POST`

- El juego se dibuja con `POST.pinta()`, no con `renderer.render(scene,camera)`: él decide si hay posprocesado según `GRAF`.
- El canal alfa de la imagen es la máscara del resplandor. Un material opaco tiene que escribir alfa 1; si algo nuevo emite luz, pásalo por `LUCE()`.

## Efectos: `VFX`

- Impactos, humo, anillos, trazos y confeti salen con `VFX.echa()`, en una sola malla. No crear mallas ni sprites sueltos para partículas.
- Son solo dibujo: nunca escriben en `S.ball`, los jugadores ni el tiempo del juego.
- El fallo no lleva tono frío: a Xavi no le gustó.
- A Xavi no le gustan ni las líneas de velocidad ni el temblor de cámara: no volver a ponerlos.
- En el gol no hay estallido ni destello: la red frena la bola. Se hincha, ondea y luego sale el confeti.
- El reflejo de la pista va a 0,50 (`GRAF.P`).
- La red exterior solo se mueve con una bola muy fuerte (`RED.f`). Si se tocan sus muelles, pasar `visual/red_ext.py`: a fuerza 0,70 no se mueve y nunca pasa de unos 25 cm.

## Cámaras: `DIR`

- Solo antes de la jugada (`mode==='ready'`) y después del final. Nunca mientras se juega: lo aceptó así Xavi.
- La repetición sobrescribe las posturas y las devuelve al acabar con `rotation` (tres ángulos), no con `quaternion`: si no, el jugador celebra de espaldas. Comprobarlo con `visual/de_cara.py`.
- En la entrada a pista el jugador sale siempre de cuerpo entero, con stick y bola: la distancia sale de `DIR.caja()`, no de un número fijo.
- `DIR.suelta()` vacía lo grabado en `limpia()`: no guardar figuras entre jugadas.

## Capa: tela simulada

- `ponCapa()` es una tela con peso, aire y choque con el cuerpo. El «Ok!» sale del logotipo oficial, sobre círculo verde, y va solo por fuera; el forro es liso para que nunca se lea en espejo.
- La capa siempre tira hacia los pies, en cualquier postura: no quitar ese tope, o tapa la cabeza y el logo se lee del revés.
- Los zurdos tienen `root.scale.x<0`: si se tocan los puntos de los hombros, comprobar también un zurdo.

## Salir de la app, sonido y vibración

- Al salir se llama a `sale()`: pausa y corta el sonido. Escucha varios avisos (`visibilitychange`, `pagehide`, `blur`, `freeze` y el audio interrumpido) porque en iPhone no siempre llega el mismo; si no llega ninguno, `loop()` lo detecta por un hueco de más de 1,2 s. No volver a depender de uno solo. Comprobarlo con `visual/salir_app.py`.
- El trabajo pesado entre fotogramas tiene que poner `cargaT=performance.now()` al acabar, o parecerá que se ha salido de la app.
- Después de salir, el audio no se despierta: se cierra y se abre otro con el primer toque (`SND.viejo`).
- La vibración pasa por `fuerte()`: mínimo 32 ms. El móvil no deja elegir la fuerza.

## Idiomas: seis

- `es`, `ca`, `en`, `pt`, `gl` y `eu`. Cada entrada de `TXT` lleva **cinco** traducciones, en el orden `ca, en, pt, gl, eu`; las de gallego y euskera están en el bloque `GE`, justo antes de `_()`.
- Un texto nuevo va también en `GE` o en su propio bloque con las cinco. Además de `TXT` hay textos en las frases de carga, `sin3D()`, `FRASES` (pancartas) y `NOV` (novedades y ayuda).
- En euskera, no pegar terminaciones a `{0}` ni al nombre del jugador: cambian con cada palabra. Usar la forma «Igo: {0}».
- Comprobarlo con `visual/pantallas.py` (seis idiomas, cinco tamaños): en 320 px es donde rebosa.

## Vídeos promocionales

- Si un vídeo dice «gameplay», todas las tomas de juego usan las cámaras del propio juego (`updCam` y `DIR`): se puede ampliar el encuadre, pero no poner otra cámara. Lo pidió Xavi el 29 dic 2026.
- Al grabar sin tarjeta gráfica, `GRAF` baja solo a MIN y desaparecen el reflejo, los haces y la sombra difusa: hay que forzar HIGH (`GRAF.i=0; GRAF.aplica()`), no usar `GRAF.lab`, que no los enciende.

## Portada de un evento (184)

- `EVENTO` y `eventoPon()`: pantalla que sale al irse la de carga, una vez cada vez que se abre el juego, y que deja de salir sola en `EVENTO.fin`. La pidió Xavi el 2 ene 2027 para el 3x3 OkSamba All Stars (2 y 3 de enero). Las novedades esperan a que se cierre.
- En `/next/`, `?evento` la enseña aunque haya terminado. Para otro evento se cambian `EVENTO` y los dibujos `oxsv` (vertical) y `oxsh` (apaisado), sacados del propio juego.
- Los dibujos van en `CAB` de `sw.js` con el mismo `?v=` que pide `eventoPon()`.

## Progreso y ranking

- El gol se apunta en `finish()` con `apunta()`, no en la pantalla de resultado: si se cierra el juego durante la celebración, la racha y las estrellas ya están guardadas y enviadas.
- `rpc()` corta a los 12 s. El ranking no espera al envío más de 2,5 s y se vuelve a pedir cuando el envío termina: si no, enseñaba para siempre la última lista guardada.

## Cabezas: saltan, no se deforman (160)

- **Decisión de Xavi (30 dic 2026): «No deformes caras al girar, prefiero un salto a ver que se deforman».** Cada dibujo de la lámina (frente, tres cuartos, perfil, espalda) es rígido y va en su sitio exacto: su centro (x = 0) es el eje del cuello. No volver a estirar, estrechar, inclinar, mezclar, envolver en un cilindro **ni deslizar para casar los rasgos entre vistas** (la 160 y la 161 lo hacían y la cabeza quedaba unos 4 cm detrás del cuello).
- **Nada de vistas calculadas a partir de otras.** La 168 y la 169 sacaban ocho intermedias estirando los cuatro dibujos y Xavi las rechazó (30 dic 2026): «has deformado caras». Vuelven las cuatro de la lámina (`FI_V`: 0, 40, 90 y 180°) hasta que haya vistas **dibujadas**. Al llegar, cada una será un dibujo entero, sin `fielV()` moviendo puntos.
- En el sombreador, leer siempre la textura y descartar después: con un `return` delante, el iPhone pintaba una raya fina en el borde del recuadro del dibujo. El relieve `dab` solo decide qué tapa a qué (`gl_Position.z`): si mueve el dibujo, lo abomba y rompe la unión con la melena.
- `1/Math.cos(e)` compensa la inclinación del plano: desde arriba o desde abajo la cara tampoco se achata.
- Portero: su cara tampoco se estrecha (`casCara`) ni se funde (`fc`): antes se veían dos caras a la vez.
- Coleta y trenza: de frente y en tres cuartos van detrás del cuerpo; de espaldas, por encima (`U.bz`). La melena, en «Cuello y mandíbula».
- El 26 de Iniciación (`26n`) ríe en su dibujo de tres cuartos: quieto y al parpadear se le dibuja la boca cerrada en `fielGesto`; al celebrar conserva la abierta.
- **Mirar también el menú** (`docs/giro/menu.py`): cuerpo casi recto que gira despacio. Ahí se ven los fallos de colocación que no se notan jugando.
- **Mirar siempre en grande y con cuerpo** (`docs/giro/busto.py`, ángulos e inclinación) y la entrada con `docs/giro/entrada.py`. En miniatura no se ven estos fallos.

## Giro dibujado (172): el método bueno

- Piloto: la 26 de 12 años (`126m`, Alevín e Infantil). En la 172 se puso por error en la de 15; lo corrigió Xavi. Láminas de ChatGPT que dio Xavi el 30 dic 2026: una hoja de giro (0, 45, 90, 135 y 180°) y tres hojas de 12 gestos (frente, tres cuartos y perfil). Cada vista es un dibujo entero y rígido: `FI_D`, `fielPonD()`, `fielW()`. Ningún punto se mueve.
- Archivos por cabeza: `d<id>` (cabeza), `e<id>` (melena; `Fb` y `Qb` van detrás del cuello) e `y<id>` (gestos). Se hacen con `docs/giro/dibujado.py`; los ejes, los polígonos de los mechones y las cejas se trazan a mano en cada lámina. Los datos van en `dib`, dentro de `fiel.json`.
- El gesto se cambia con `o.ex`, sin tocar el material. `gestoD()` los varía para que la cara no quede fija, y parpadea pasando por `medio`.
- El interior de la cara sale de la hoja de gestos; el contorno, siempre de la de giro.
- Al publicar: añadir `d`, `e` e `y` de cada id a `CAB` en `sw.js` y a `cab/`, y subir también `cab/fiel.json`. El `?v=` de cada archivo en `sw.js` tiene que ser el mismo que pide `index.html` (también `fiel.json`, `h10` y los clubs): si no, sin conexión no lo encuentra.
- **Proceso para las demás cabezas (174, probado con el 26 de 12 años, `26m`):** `docs/giro/plantillas.py` saca cuatro plantillas por cabeza con los dibujos del juego (giro con el hueco de 135° y tres rejillas de 12 copias); Xavi las pasa por ChatGPT con dos prompts fijos («edita, no crees»); `docs/giro/montar.py <id> <giro> <frente> <trescuartos> <perfil>` las casa y recorta solo, y `docs/giro/meter.py <build> <VN> <id>...` las pone en `/next/`. Pelo corto: sin `e` (`FI_DP` son las que llevan melena suelta). Las de coleta, trenza o melena (3, 8 y 26 chica) aún necesitan su capa `e`.
- **Generación automática (rama `laminas`, 31 dic 2026):** Xavi pidió no pasar más hojas a mano. `laminas/pedido.txt` (tope en dólares y un id por línea) arranca en GitHub Actions `laminas/generar.py`: hace las plantillas, llama a la API de OpenAI con el secreto `OPENAI_API_KEY`, compara cada hoja con su plantilla, repite solo las malas (máximo 3) y guarda en `laminas/hechas/`. `laminas/informe.txt` dice qué ha salido y cuánto ha costado. Cada pedido gasta dinero de Xavi: no lanzar ninguno sin su visto bueno a esas cabezas y a ese tope. La clave nunca va en el chat ni en un archivo.
- El parche de cada gesto se calcula por diferencia entre las 12 caras: con flequillo, buscar la piel dejaba restos de la ceja anterior.
- Falta: la foto del selector (`f126m`) sigue siendo la antigua. La sénior del juego (`126a`) no sale de la lámina sénior de Xavi: hay que rehacerla con sus hojas.

## Cuello y mandíbula (161)

- La garganta (`Fr`, en `cuerpoG()`) nace detrás de la barbilla, bajo la mitad de la mandíbula. Si se adelanta, la cabeza parece colgada detrás del cuello: lo vio Xavi en la 160.
- La sombra de la mandíbula va ceñida (1,2 %): si es más ancha, tapa la línea negra del cuello.
- La tinta del cuello usa una copia encogida en la base (`CUT`): así no asoma por el escote. La base del cuello no puede ser más estrecha que el escote, o se ve una media luna negra.
- La línea de la mandíbula de los dibujos se rehizo entera con `docs/giro/mandibula.py`, y el pelo tras el cuello de la 26 y la barba del 26, con `docs/giro/nuca.py`. Parten siempre de los dibujos anteriores a la 161: no pasarlos dos veces sobre el mismo archivo.
- Melena de la 26: de frente, en tres cuartos y de perfil el pelo cae por delante del hombro; la franja de la nuca (`FI_NU`, en mm, medida en cada dibujo) va detrás. La cara la recorta siempre (`mapH`, `ho`): el pelo no se pinta donde está dibujada la cabeza.
- Si entra un personaje nuevo, recortar el cuello de la lámina sin dejar restos ni escalones y mirarlo con `docs/giro/cuello.py` (0, 25, 45, 62, 80 y 110°, **a los dos lados**, a la altura y desde arriba).

## Protecciones OkSamba (157)

- Emblema `OXS` y rótulo `ROT` son geometría (`logoG`), cosidos a la superficie. Van en `BLAN`, que no lleva tinta. En los guantes, el logo va con `E()` y sin escala, para que en los zurdos no salga al revés.
- El rótulo OkSamba va en las cuatro caras del puño del guante, para que se lea desde cualquier lado. El de la trasera del pantalón va también con equipación de club.
- El portero lleva el peto debajo de la camiseta (`petoBajo`) y hombreras en cúpula. Es solo dibujo: los choques usan `gkFinal()`.

## Finales: el plano sigue al cuerpo

- `cuerpoP()` centra la cámara entre la cabeza y los pies. No compensar a mano en `PLANO` a quien se cae o se desplaza. Mirarlos todos con `docs/giro/verfin.py` en Iniciación y en Júnior.

## Cómo se coge el stick (163 a 167)

Referencia de Xavi: el vídeo de Gaby Cairo (https://youtu.be/xpS1suN_ei8) y su corrección del 30 dic 2026. Cada mano tiene su propia malla de guante (`G.ga` arriba, `G.gb` abajo) y su propio agarre:

- **Arriba (empuñadura):** envuelve el mango con la mano entera, palma hacia abajo de partida, y el mango la cruza casi recto (`DIAG` .12). El pulgar cierra sobre los dedos.
- **El codo de arriba va SIEMPRE hacia fuera, nunca hacia dentro.** Regla de Xavi (30 dic 2026): la 165 y la 166 lo metían hasta 24 cm para forzar la palma hacia abajo. Manda `afuera()`; con el brazo cruzado por delante, «fuera» es separarse del pecho. Primero se coloca el codo y **después** la mano gira sobre el eje del mango (`JUEGO`, `empuna()`) y se inclina unos grados (`OBLI[1]`) para que la muñeca vaya cómoda.
- El brazo de arriba va más estirado (`cerca`, .84 de su largo): con la mano pegada al hombro no hay postura natural posible.
- **Abajo:** palma hacia delante y hacia dentro, dedos por detrás, pulgar tendido hacia la pala y mango en diagonal (`DIAG` .60, `OBLI[-1]`).
- **El puño (`r.pu`) gira con la mano** cuando se gira la muñeca; solo cede un tercio hacia el antebrazo para que este entre recto.
- Manda `palmaD()` (hacia dónde mira cada palma); `empuna()` gira la mano alrededor del mango y `codo()` coloca el codo de arriba.
- El giro va limitado por fotograma (`r.zp`, `r.qa`), también con la mano suelta: sin ese tope, en las celebraciones la mano da la vuelta de golpe.
- Si se toca, mirar de cerca las dos manos en menú, carrera, chut, pase y las 35 celebraciones y derrotas, con un diestro y un zurdo.

## Escudo y números en la equipación (168)

- El escudo del pecho va en el sitio y al tamaño de la camiseta real, medidos en una foto que dio Xavi (169): en el lado izquierdo del jugador, en vertical bajo el borde del cuello (`ESC_X`), con una altura del 22,6 % del ancho del pecho. La marca del fabricante, en el otro lado, no se pone.
- Pantalón, con cualquier equipación: **número en la pierna izquierda del jugador y escudo en la derecha**, con su borde inferior a 4 cm del borde del pantalón (`PB4`). Regla de Xavi (30 dic 2026), también para los clubs que se añadan.

## Cuerpo, brazos y chut (175; en la pública desde la 177, con el visto bueno de Xavi del 2 ene 2027)

- **Ninguna parte del cuerpo atraviesa otra.** Regla de Xavi (1 ene 2027). `TB` es la silueta del tronco medida en la malla; `enTronco()` y `sacaPunto()` la usan, y `prueba()` penaliza el choque al colocar los brazos. Si cambia la forma del tronco (`G.torso`), hay que volver a medir `TB`.
- **Topes de las articulaciones:** codo 146°, muñeca 52°, rotación interna del hombro frenada desde unos 90° (`TB.ri`). El hombro avanza con el omóplato cuando el brazo cruza (`escapula()`, `f.es`).
- La mano de arriba gira el stick; la de abajo se desliza y gira sobre él. En el lado no dominante se juega con la parte exterior de la pala. Al acabar el chut, la pala gira hacia atrás y la mano de abajo se relaja.
- El jugador se coloca al lado de la bola al apuntar (`f.ofv`): es solo dibujo, los choques del juego no cambian. La bola sale cuando la pala llega (`golpePend`, `kickYa`).
- El cuerpo manda sobre la bola: si no caben los dos, la pala cede unos centímetros.
- Medidas al subir: en el chut, brazo de arriba dentro del tronco 1-2 % de los fotogramas (antes 69 %). Falta: roce con el muslo en el duelo (hasta 5 %), giro del antebrazo en jugada y duelo (6-10 %), «remo» y «guitarra», y probarlo en móviles reales: cada fotograma cuesta algo más que en la 174.

## Largo del brazo y hombros (179; en la pública desde la 180, con el visto bueno de Xavi del 2 ene 2027)

- Lo pidió Xavi el 2 ene 2027: el brazo de hombro a codo era irreal de largo y los hombros estaban caídos. Ahora el brazo mide 1,28 veces el antebrazo (antes 1,83); el alcance total es el mismo. Manda `ARM` (hombro a codo, codo a agarre) y `FB` (codo a muñeca): no volver a escribir `.15*B.arm` para el antebrazo.
- La altura del hombro es `hoy(B)` (algo más baja en los pequeños de cabeza grande, para que no parezcan encogidos) y su medio ancho, `HOX`. No escribir `.45` ni `.18` a mano.
- El hombro puede subir detrás de la mano, nunca bajar (`escapula()`).
- La mano de arriba va 6 cm más lejos de la barriga (`sacaPunto`, fuera de los finales): con el brazo corto rozaba.
- La camiseta del portero conserva su hombro anterior (`CAMGK`): con el nuevo, el cuello asomaba a trozos.

## Luz sobre los cuerpos (182; en la pública desde la 183, con el visto bueno de Xavi del 2 ene 2027)

- La tela lleva dos tonos limpios, luz y sombra, sin bandas intermedias. Lo pidió Xavi el 2 ene 2027: las sombras de los cuerpos «no las veo normales».
- En la camiseta la luz la manda el tronco (`nW`, `N0`): si la normal gira con el brazo, salen manchas rotas bajo la axila. Calcular la normal exacta de la tela doblada tampoco sirve: saca más manchas.
- Solo la piel del escote se libra de la sombra (`ESCOTE`). Antes era un rectángulo y se veía un babero claro en el pecho.
- No pintar pliegues que nazcan en la axila: con el brazo en alto se estiran.

## Nadie se hunde en la pista (182; en la pública desde la 183, con el visto bueno de Xavi del 2 ene 2027)

- `sobrePista()` va al final de `applyHero()`, también con las caídas de Jolt: sube el cuerpo lo que le falte y recoloca botas y guantes. `baja4()` mide la bota entera (`PIEH`), no solo las ruedas. El portero, al acabar la jugada, con `gkSobre()`.
- Comprobarlo con `docs/suelo/finales.js` y `caidas.js` (resumen con `resumen.py`): todo a menos de 1,5 cm, salvo «hoyo», que es un agujero, y unos 4 cm de rodilla un instante al levantarse de una caída.
- Quien se ha caído empieza el gesto de celebrar desde el principio al levantarse: si entra a mitad, puede aparecer de golpe en el aire.

## Portero al acabar: sin saltos (182; en la pública desde la 183, con el visto bueno de Xavi del 2 ene 2027)

- En `ended`, la subida de la cadera (`S.gk.su`) y el hueco libre del brazo (`r.so`, en `gkBrazo()`) van con muelle (`amorti()`): antes cambiaban de un fotograma a otro. Solo al acabar; durante la jugada no cambia nada.

## Sombras de los jugadores (181; en la pública desde la 183, con el visto bueno de Xavi del 2 ene 2027)

- Las piezas del cuerpo son tubos abiertos: `Toon` y `ToonP` llevan `shadowSide:THREE.DoubleSide`. Sin eso, la sombra sale con agujeros en rodillas, brazos y pantalón.
- La cabeza da la sombra del contorno de su dibujo, con el pelo (`SOMC`, `somGeo()`, `somMira()`): frente, perfil o espalda, mirando siempre al foco. Una cabeza nueva o rehecha necesita su contorno: sin él proyecta una bola lisa. Se sacan con `docs/giro/contornos.js`.
- En los bancos de prueba no fijar `Math.random` a una semilla que se repite entre jugadas: three.js saca de ahí los nombres de las mallas, se cruzan y salen brazos negros que en el juego no existen.

## La bola y la red (181; en la pública desde la 183, con el visto bueno de Xavi del 2 ene 2027)

- Ya dentro, la bola no pasa de `anchoB()` hacia los lados: la red interior es más estrecha que la portería. Con el ancho entero (`anchoP`), junto al palo se salía por su borde y se cruzaba con la red de fuera, en directo y en la repetición. El motor de físicas recibe `anchoB` con el nombre `anchoP`.
- En la repetición la red se interpola igual que la bola: si va un cuadro por detrás, la bola la atraviesa.

## Brazos del portero (176)

- Nada atraviesa nada tampoco en el portero: `gkBrazo()` gira el codo hasta un hueco libre y, si no cabe, aparta el guante. Las siluetas salen de las propias mallas (`gkSil`); la guarda es una caja (`caja`, en `gkCuerpos`): si cambia su tamaño, cambiarla ahí.
- `gkRol()` limita cuánto gira cada pieza sobre su eje por fotograma: sin él, guantes y muslos daban la vuelta de golpe.
- Si se toca, comprobar que la dificultad no cambia: con 330 tiros iguales entran 44,8 % antes y 44,8 % después.
- Al medir finales, poner `S.espera=0`: si no, el juego espera el primer toque y se mide un cuerpo parado.
