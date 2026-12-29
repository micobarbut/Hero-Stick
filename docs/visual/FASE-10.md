# Fase 10 · Repaso del juego entero

Versión 0.9.2 (150), rama `feature/visual-engine-upgrade`. Probado en el ordenador con un navegador simulado; no en móviles.

| Prueba | Resultado |
|---|---|
| 8 categorías × (12 niveles + racha), 312 partidas | 104 casillas terminan, 0 errores, 0 posturas rotas |
| 17 tutoriales | todos se completan |
| Pantallas: 17 pasos × 4 idiomas × 5 tamaños, con toques | 0 errores, nada cortado |
| Traducciones | ninguna falta |
| Partida de la 0.4.0 abierta con esta versión | 122 estrellas, jugador, dorsal, equipación, idioma y tutoriales iguales; también al volver atrás |
| Candidata a pública sin conexión, instalada sobre la 0.4.0 | se actualiza, arranca y se juega |
| Pérdida de la tarjeta gráfica | pausa, recupera y sigue; si no vuelve, recarga dos veces como mucho |

## Fallos encontrados y corregidos
1. Al perder y recuperar la tarjeta gráfica, los jugadores salían con la cara negra y la jugada seguía corriendo. También está en la pública (0.4.0).
2. Tutorial «El rechace»: quien chutaba sin dibujar antes el camino podía repetirlo sin fin. Ahora, tras tres fallos, el cuarto intento pasa. También está en la pública.
3. Para publicar: cinco rutas apuntaban a la carpeta de prueba y el público no salía.

## Sin probar
Ranking, nombres y buzón contra el servidor (la red estaba cortada a propósito, para no escribir en los datos reales); sonido y vibración de oído; Android; un iPhone distinto del de Xavi.

# 0.9.3 (151) · lo que encontró Xavi en móviles reales

- **iPhone, al cambiar de app el juego seguía solo.** Dependía de un único aviso del navegador. Reproducido quitando ese aviso; ahora se para con cualquiera de los cinco o, sin ninguno, por el hueco entre fotogramas. 12 de 12 casos simulados.
- **iPhone, sin sonido hasta recargar.** El audio interrumpido se intentaba despertar; ahora se rehace con el primer toque. Falta confirmarlo en el iPhone.
- **Android, vibración débil.** Todas las vibraciones son más largas y los toques cortos ya no cortan la de un gol.
- **Motorola Edge (Mali-G615 MC2), 0.9.2, en carrera:** HIGH 14,91 ms · MEDIUM 10,56 · LOW 8,28 · procesador 6 ms. El ajuste lo dejó en MEDIUM por su cuenta: correcto. Los valores a partir de «reflejo en cada fotograma» no valen: la pantalla ponía el tope. El medidor dibuja ahora más veces por fotograma.
- Ranking, nombres y racha larga: bien, según Xavi.
