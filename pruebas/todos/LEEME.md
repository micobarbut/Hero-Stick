---
name: okhero-personajes
description: Crear o rehacer personajes de Ok Hero! (repo micobarbut/Hero-Stick) a partir de láminas, con la cabeza idéntica a la lámina en el juego. Usar al subir láminas de un jugador nuevo o si una cara no se parece.
---

# Personajes de Ok Hero! fieles a su lámina

Método aprobado por Xavi el 27-12-2026 con el dorsal 26 y aplicado después a los otros diez jugadores.

## Idea
No se modela la cara: se usa el dibujo de la lámina. Las cuatro vistas (F frente, Q tres cuartos, S perfil, B espalda) se recortan con su tinta, se pasan a milímetros y se pegan en una malla con relieve que siempre mira a la cámara. Entre dos vistas la malla se deforma y el dibujo cambia de golpe a medio camino. Forzar el dibujo sobre un cráneo genérico (método antiguo) da caras amorfas: no volver a él.

## Reglas de Xavi
- La cara ha de ser igual a la lámina: cabeza, mandíbula, barbilla, orejas, pelo y barba. No enseñar nada a medias.
- El personaje lleva la equipación elegida por el usuario, nunca la de la lámina. Protecciones y patines, siempre negros.
- Los escudos de clubes reales de las láminas no se usan sin permiso.
- El 11 lleva el pelo castaño para no confundirse con el 7 (`castano()` en constr.py).
- Primero en la prueba (`/next/`). La beta pública solo cambia si él lo dice.
- No dar por superada una prueba que no se ha ejecutado.

## Qué se necesita
- Una lámina por edad, 1254x1254: frente, perfil y espalda de cuerpo entero y retrato grande en tres cuartos. Edades: n 7 años, m 12, j 16-17, a 25 (15j, opcional, para Juvenil).
- Las fuentes completas están en la rama `feature/jolt-physics` del repo, carpeta `pruebas/`. Los scripts de aquí usan rutas `/home/claude/t/...`: ajustarlas si cambian.

## Pasos
1. **Medir** cada lámina en píxeles y añadirla a `base.py` (mismo formato que `m12.py`): ojos, nariz, boca, barbilla y orejas en F, Q y S; centro y nuca en B; polígono del cuello `cF cQ cS cB`; escala `k` = 93 mm entre ojos y barbilla. `rej.py` dibuja una rejilla en mm para leer coordenadas.
2. **Recortar**: `python3 corta.py 26n,26m`. Mirar el resultado (/tmp/co.png) a tamaño grande. Lo verde queda fuera. Vigilar: líneas del hombro pegadas al pelo, lóbulos de la oreja, piel bajo la nuca, mechones por debajo de la barbilla, brillos grises tomados por fondo. Si falla una sola lámina, corregir con `AJ` (polígonos dentro/fuera).
3. **Lo que cuelga** (coleta, trenza): va en su propia capa para que se balancee. Trazar la separación a mano con la rejilla en `CAB` o `TRE` de `cola.py`. Un moño alto no lo necesita.
4. **Construir**: `python3 constr.py 26n,...`. Genera h (dibujos), g (cara sin gesto), t (coleta) y el json. En /tmp/ras.png comprobar ojos (elipse), cejas (trazo rojo) y boca.
5. **Integrar**: añadir el id a `FIEL_IDS` en `fiel.js`, al bucle de `integra.py`, y a los datos de cuerpo y plantilla del juego (LOOKS, ROSTER, RASGOS, CAB3). Hacer la foto de selección con `foto26.py`. Subir el número de versión y el `?v=` de las imágenes.
6. **Comprobar**, mirando las imágenes:
   - `cmp.py ids -` lámina y juego en los cuatro ángulos.
   - `cmp.py ids -.35,-1.1,-2,-2.45,2.45,1.9,1,.3` giro por los dos lados.
   - `gestos_.py` los ocho gestos, de frente, tres cuartos y perfil.
   - `rg_.py` caídas, `fiesta_.py` celebraciones y derrotas, `juego_.py` partida, zurdos, y 900 partidas automáticas.
7. **Publicar en la prueba**, enviar la comparación lámina/juego (`final.py`) y preguntar cómo está.

## Errores ya resueltos
- Fundir dos dibujos crea un fantasma: cambio seco con margen para que no parpadee.
- El cuello atravesaba la cara: el sesgo de profundidad en el shader lo evita.
- La vista de espalda entra a los 148 grados; antes se ve el cuello.
- Los mechones se retuercen en el lado reflejado: por encima del flequillo solo se desplaza y escala.
- Piel sin contorno tras recortar: se repone la línea de tinta en la mandíbula.
- Con frente ceñuda, las cejas se buscan como el trazo oscuro que mejor encaja sobre el ojo; al sonreír se borran y se redibujan.
- Los datos de todas las cabezas van en `cab/fiel.json`, no dentro de index.html.
- Al publicar para todos: añadir a la lista CAB de sw.js los h, g, t, f y fiel.json, y quitar los q y p que ya no se usan.
