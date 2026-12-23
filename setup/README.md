# Jugador único (Supabase)
Tabla `hs_players` y funciones `hs_claim_name`, `hs_my_code`, `hs_restore_player`, `hs_sync_player` y `hs_ranking`, en el mismo proyecto de Supabase que Obrador (migraciones `stick_hero_players` y `stick_hero_ranking`).
No comparte jugadores ni datos con Obrador; solo reutiliza su función `gen_code()`.

- Un nombre = un jugador (sin distinguir mayúsculas, máximo 24 letras).
- Código de 6 letras para usar el mismo jugador en otros móviles.
- Se juega con la copia de cada móvil; al sincronizar se guarda lo mejor de cada nivel y la mejor racha.

## Comentarios (migración `stick_hero_feedback`)
Tabla `hs_feedback` y funciones `hs_submit_feedback` (máximo 5 al día por jugador), `hs_list_feedback` y `hs_done_feedback`.
Solo lee el buzón el jugador con `staff = true` en `hs_players`.

## Equipación (migración `stick_hero_kit`)
Columnas `kit` y `kit_at` en `hs_players` y función `hs_sync_kit`. Guarda camiseta, pantalón, medias, dorsal y jugador elegido.
Manda el último cambio, sea del móvil que sea. `kit_at` son milisegundos; una fecha futura se recorta a la del servidor.

## Filtro de nombres (migración `stick_hero_filtro_nombres`)
La función `hs_nombre_ok` revisa cada nombre en el servidor; si no pasa, `hs_claim_name` devuelve `bad`. Bloquea insultos en castellano, catalán, inglés y portugués, teléfonos, correos y enlaces.
Los nombres ya creados no se revisan. Para añadir palabras: `trozos` (en cualquier parte del nombre) o `palabras` (solo si van enteras).
