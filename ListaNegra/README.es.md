# Merlin’s Player Blacklist (Lista Negra)

> Edición no oficial con traducción al chino simplificado, **1.1.0-zhCN.1**, basada en Player Blacklist 1.1.0 de AndresNG97. [Repositorio de esta edición](https://github.com/boostmerlin/player-blacklist).

Add-on para **World of Warcraft: Forever** que guarda listas negras de jugadores y te avisa cuando te los cruzas.

*[Read in English](README.md)*

- **Mundo abierto (PvP):** quien te campea, te gankea o te ataca mientras haces misiones. Al verlo cerca, le pone una calavera encima y te avisa en pantalla con los motivos y cuántas veces te ha matado.
- **Mazmorras / Bandas:** ninjas, gente tóxica, los que abandonan... Te avisa si invitas a uno, si uno te invita y si te unes a un grupo donde está.

## Funciones

- Dos listas con **motivos predeterminados** (Ninja, Needea todo, Abandona el grupo, Campea tu cadáver, Mata a niveles bajos...) y una nota libre.
- **Avisos configurables por lista:** cuándo avisar (al verlo cerca; en Mazmorras / Bandas también si está en tu grupo y en las invitaciones, tuyas o suyas), cómo (aviso en pantalla, chat, icono sobre la placa), icono, sonido, color, duración y cada cuánto se repite.
- **Aviso en pantalla** que puedes mover y cambiar de tamaño.
- **Al morir**, te propone añadir al jugador enemigo que parece haberte matado y cuenta las muertes.
- **Historial** con dos listas separadas: quién te ha matado y con quién has ido en grupo, esté en una lista o no. Haz clic en alguien para añadirlo a una lista.
- **Clic derecho** en retratos y nombres del chat para añadir, editar o quitar.
- **Tooltip** con la lista y los motivos al pasar el ratón por encima de alguien listado.
- **Icono en el minimapa** (clic: listas · clic derecho: avisos · arrastrar: mover).
- **En español, inglés y chino simplificado.** El idioma sigue al de tu cliente del juego.

## Instalación

**Desde CurseForge:** instálalo con la aplicación de CurseForge, o descarga el archivo y sigue el paso 3.

**Desde GitHub:**

1. Descarga el repositorio (**Code → Download ZIP**) y descomprímelo.
2. Abre la carpeta descargada y usa la **subcarpeta `ListaNegra`**. El ZIP de instalación de Releases ya contiene esa carpeta. Conserva el nombre `ListaNegra` para que coincida con `ListaNegra.toc`.
3. Muévela a `World of Warcraft\_forever_\Interface\AddOns\`.
4. Cierra y vuelve a abrir el juego, y activa **Merlin’s Player Blacklist** en la lista de AddOns de la pantalla de personajes.

## Comandos

Valen `/ln`, `/listanegra` y `/blacklist`.

| Comando | Qué hace |
|---|---|
| `/ln` | Abre o cierra la ventana |
| `/ln avisos` | Ajustes de los avisos |
| `/ln historial` | Quién te ha matado y con quién has ido en grupo |
| `/ln pvp` · `/ln grupo` | Añade a tu objetivo a esa lista |
| `/ln grupo Nombre ninja toxico nota libre` | Añade por nombre con motivos y nota |
| `/ln grupo * ninja` | Igual, con tu objetivo |
| `/ln motivos` | Palabras de los motivos |
| `/ln quitar [pvp o grupo] Nombre` | Quita de una lista (o de las dos) |
| `/ln buscar Nombre` | Dice si alguien está en tus listas |
| `/ln comprobar` | Dice quién de tu grupo está en tus listas |
| `/ln placas` | Activa las placas de enemigos (siempre visibles) para detectar a los que tienes cerca |
| `/ln minimapa` | Muestra u oculta el icono del minimapa |
| `/ln prueba [pvp o grupo]` | Enseña un aviso de ejemplo |
| `/ln reset` | Vuelve a centrar las ventanas y el aviso |
| `/ln ayuda` | Lista todos los comandos |

Los comandos en inglés (`alerts`, `reasons`, `remove`, `search`, `minimap`, `test`, `help`) también funcionan.

También aparece en **Opciones → AddOns → Lista Negra**, con accesos a las listas y a los ajustes.

## Limitaciones de WoW: Forever

WoW: Forever usa el motor de Midnight, con restricciones para los add-ons:

- **El registro de combate no está disponible.** "Quién te ha matado" se deduce del jugador enemigo que te tenía en el objetivo en los últimos segundos, por eso pregunta antes de añadirlo.
- **En instancias, campos de batalla y arenas** el juego puede ocultar la identidad de los jugadores; ahí no se les reconoce.
- **La detección cercana usa las placas de nombre (unos 40 metros):** WoW Forever no deja a los add-ons leer el registro de combate, así que activa las placas de enemigos y **Mostrar siempre las placas**, o escribe `/ln placas`. Sin ellas solo se detecta al seleccionar a alguien, ponerlo de foco o pasarle el ratón por encima.
- **Sin marcas de banda:** el juego ya no deja a los add-ons ponerlas (sale el aviso de "acción bloqueada"), así que solo se dibuja el icono propio sobre la placa.

## Traducción

Todos los textos pasan por `L["..."]` y la clave es el texto en inglés. La traducción al español está en `Locales/esES.lua`.

## Licencia

[MIT](LICENSE)
