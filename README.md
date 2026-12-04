# Mods visuales para Mortal Kombat X (PC, Steam)

Trece mods **solo visuales** para Mortal Kombat X en PC. Cada carpeta trae su propio instalador (`.exe`) y su `LEEME.md` con las instrucciones.

| Carpeta | Qué hace | Instalador |
|---|---|---|
| [`01-Raiden-Rayos-Rojos`](01-Raiden-Rayos-Rojos) | Rayos y efectos eléctricos de Raiden en rojo (pensado para Raiden Oscuro) | `Instalar Raiden Rayos Rojos.exe` |
| [`02-Leatherface-The-Void`](02-Leatherface-The-Void) | Leatherface (Killer, Butcher y Pretty Lady) todo en negro mate, con motosierra y martillo | `Instalar Leatherface The Void.exe` |
| [`03-Liu-Kang-Dios-del-Fuego`](03-Liu-Kang-Dios-del-Fuego) | Traje clásico de Liu Kang con el aspecto de Dios del Fuego (de MK11), ojos azules, fuego azul con rayos y rayos pintados en el cuerpo | `Instalar Liu Kang Dios del Fuego.exe` |
| [`04-Liu-Kang-Tatuajes`](04-Liu-Kang-Tatuajes) | Traje clásico de Liu Kang con ropa roja y negra y tatuajes de color | `Instalar Liu Kang Tatuajes.exe` |
| [`05-Jax-MK3-Tatuajes-y-Tenis`](05-Jax-MK3-Tatuajes-y-Tenis) | Traje MK3 de Jax con brazos humanos y tatuajes, gorro, vaqueros, reloj y cadena; con o sin tenis | `Instalar Jax MK3.exe` |
| [`06-Liu-Kang-The-Void`](06-Liu-Kang-The-Void) | Los trajes Emperador Oscuro y Retornado de Liu Kang en negro mate | `Instalar Liu Kang The Void.exe` |
| [`07-Liu-Kang-Traje-Azul-y-Proyectiles`](07-Liu-Kang-Traje-Azul-y-Proyectiles) | Traje por defecto nuevo de Liu Kang (playera negra, pantalón gris) y proyectiles y fuego azules, con rayos, en sus 3 variaciones | `Instalar Liu Kang Azul.exe` |
| [`08-Shinnok-Corrupto`](08-Shinnok-Corrupto) | El cuerpo del jefe Shinnok corrupto, jugable, en lugar del traje por defecto de Shinnok; con brillo o con rojos pintados | `Instalar Shinnok Corrupto.exe` |
| [`09-Reptile-Poderes-Rojos`](09-Reptile-Poderes-Rojos) | Ácido y escupitajo de Reptile en rojo-naranja brillante, pantalla de Basilisk roja y baba roja en intro y victoria | `Instalar Reptile Poderes Rojos.exe` |
| [`10-Leatherface-The-Void-3D`](10-Leatherface-The-Void-3D) | Los tres trajes de Leatherface con un modelo nuevo de The Void (abrigo largo, cara negra), con motosierra y martillo negros | `Instalar Leatherface The Void 3D.exe` |
| [`11-Kung-Lao-Repintado`](11-Kung-Lao-Repintado) | El traje Retornado de Kung Lao repintado en azul oscuro, oro y turquesa, inspirado en «Justo a tiempo» de MK11 y pintado desde cero | `Instalar Kung Lao Repintado.exe` |
| [`12-Mileena-Vendas`](12-Mileena-Vendas) | El traje clásico de Mileena convertido en un traje de vendas como el de MK9, sin máscara y descalza; muy revelador, sin desnudo | `Instalar Mileena Vendas.exe` |
| [`13-Scorpion-Calavera`](13-Scorpion-Calavera) | Traje de torneo de Scorpion con una calavera de hueso claro y brillo en los ojos, sin fuego | `Instalar Scorpion Calavera.exe` |

> **Dios del Fuego y Tatuajes (Liu Kang) usan el mismo traje.** Son mods distintos, pero solo puede haber uno instalado a la vez. Si instalas uno con el otro puesto, el instalador te pregunta antes de reemplazarlo, y quitar uno no quita el otro. Liu Kang The Void usa otros trajes y puede estar instalado a la vez que cualquiera de los dos.
>
> **Los mods 02 y 10 (Leatherface) usan los mismos archivos.** Solo puede haber uno a la vez, con las mismas reglas.
>
> **Liu Kang Azul** pone en azul, y con arcos eléctricos, el fuego y los proyectiles de las 3 variaciones de Liu Kang, y eso se ve con **todos** sus trajes, no solo con el que trae el mod.

## ¿Y el Kung Lao «Justo a tiempo» original?

No está aquí a propósito. Esa versión llevaba el modelo y las texturas extraídos de Mortal Kombat 11, que pertenecen a sus dueños: es material de otro juego que también se vende y no hay permiso para repartirlo. El mod 11 es una versión **inspirada** en ese aspecto, pintada desde cero sobre el Kung Lao de MKX, sin archivos, modelos ni texturas de MK11. Se parece menos (no tiene el abrigo largo ni la forma del original).

## Cómo se instala (igual para todos)

1. Cierra Mortal Kombat X por completo.
2. Descarga la carpeta del mod y haz doble clic en su `.exe`.
3. Elige una opción del menú escribiendo el número y pulsando Enter:
   instalar (en el mod de Jax, que tiene dos versiones, hay una opción por versión), quitar el mod o ver el estado.
4. Espera el mensaje `LISTO`.

El instalador busca el juego de Steam solo. Si no lo encuentra, te pide la ruta de la carpeta `MK10` (la que contiene `Asset` y `Binaries`). Si dice que no tiene permiso: clic derecho > Ejecutar como administrador.

También se puede usar sin menú, desde una consola:

```
"Instalar Jax MK3.exe" --accion instalar --variante 1
"Instalar Jax MK3.exe" --accion quitar
"Instalar Jax MK3.exe" --accion estado
```

Si hay otro mod sobre el mismo traje (Dios del Fuego y Tatuajes, o los dos de Leatherface), `--accion instalar` se niega salvo que añadas `--reemplazar`.

(`--juego "<ruta de MK10>"` indica la carpeta del juego si no es la de Steam por defecto.)

## Qué hace el instalador para proteger tu juego

- **No trae archivos completos del juego.** Lleva solo las diferencias (parches) y las aplica sobre *tus* archivos.
- **Comprueba que cada archivo sea exactamente el esperado** (SHA-256) antes de tocar nada. Si uno es distinto (otra versión del juego u otro mod), no instala nada.
- **Guarda los originales** en `MK10\_Respaldo_mod_<nombre>\original`. No borres esa carpeta: es lo que permite quitar el mod.
- **Verifica el resultado** después de escribir. Si algo falla a medias, deja los originales.
- **Al quitar un mod no pisa archivos que no sean los del mod** (por ejemplo, tras una actualización).
- Cambia solo archivos de `MK10\Asset`, salvo el mod de Reptile, que además cambia un color en `MK10\MKScript\TRAIT_Reptile2.mko` (un guion de combate). No toca `Startup.xxx` ni ejecutables.

## Compatibilidad

Los parches se hicieron contra los archivos de la versión de Steam con fecha **30 de septiembre de 2025**. Si una actualización del juego cambia esos archivos, el instalador se negará a instalar y no cambiará nada. No copies archivos antiguos a mano.

## Avisos importantes

- **Online.** No se ha comprobado que ningún mod sea seguro online. Que no cambien el combate no garantiza que no haya rechazo, desincronización o sanción. Para jugar online sin ellos, quítalos antes con la opción "Quitar el mod".
- **Steam.** "Verificar integridad de archivos" devuelve los originales y quita los mods; puedes volver a instalarlos.
- **Aviso de integridad.** Si el juego muestra "verifica la integridad de la caché", quita el mod o usa Steam > Verificar integridad. No intentes saltarte el aviso.
- **Los `.exe` no están firmados.** Se compilaron con el compilador de C# que incluye Windows. Windows (SmartScreen) o un antivirus pueden mostrar una advertencia o incluso bloquear o eliminar el archivo. Durante las pruebas, un antivirus eliminó automáticamente un instalador mientras no tenía metadatos de programa; con ellos ya no ocurrió, pero puede pasar con otros antivirus. No desactives tu protección: revisa el código y las huellas, y si decides confiar, restaura el archivo desde la cuarentena o descárgalo de nuevo. Los hashes están en [`SHA256SUMS.txt`](SHA256SUMS.txt) y el código en [`src/Instalador.cs`](src/Instalador.cs) para que puedas revisarlo.
- **Los mods son independientes.** Cada uno usa su propia carpeta de respaldo (comparten la suya Dios del Fuego y Tatuajes, y también los dos de Leatherface, porque comparten archivos) y se puede quitar por separado.

## Qué no incluye

Fatalities, retratos, pantallas de carga y efectos globales no se tocaron salvo que el `LEEME` de cada mod diga lo contrario. Los mods cambian texturas y ajustes de materiales; el de Jax además oculta piezas del modelo (bolsillos del cinturón y un lazo de las botas) en su versión con tenis, el de Shinnok Corrupto reemplaza el modelo 3D del traje por el del jefe, el mod 10 reemplaza el de Leatherface por un modelo nuevo, el 12 cambia la forma del traje clásico de Mileena (quita máscara, ropa y botas y añade vendas), el 13 cambia la cabeza del traje de torneo de Scorpion por una calavera, y el de Reptile cambia los colores de efectos de partículas y de la pantalla de Basilisk.

## Aviso legal

Proyecto de aficionado para uso personal. No está afiliado, patrocinado ni respaldado por Warner Bros. Games ni por NetherRealm Studios. Mortal Kombat y sus personajes son marcas de sus propietarios. The Void es un personaje de Marvel; los mods con ese nombre son de aficionado y no están afiliados ni respaldados por Marvel.

Los instaladores no incluyen archivos completos del juego: solo diferencias que se aplican sobre tu propia copia, y no funcionan sin ella. Aun así, esas diferencias son datos derivados de los archivos del juego. El mod de Liu Kang usa además imágenes tomadas de una copia propia de Mortal Kombat 11, el de Shinnok Corrupto lleva el modelo y las texturas del jefe del propio juego, y el de Scorpion Calavera usa la calavera de las radiografías del propio juego. Úsalos solo con tu propia copia legítima del juego. Si eres titular de derechos y quieres que se retire algo, abre un *issue* y se retirará.

## Contenido del repositorio

```
01-Raiden-Rayos-Rojos/                  instalador + LEEME.md
02-Leatherface-The-Void/                instalador + LEEME.md
03-Liu-Kang-Dios-del-Fuego/             instalador + LEEME.md + imagenes/
04-Liu-Kang-Tatuajes/                   instalador + LEEME.md + imagenes/
05-Jax-MK3-Tatuajes-y-Tenis/            instalador + LEEME.md + imagenes/
06-Liu-Kang-The-Void/                  instalador + LEEME.md + imagenes/
07-Liu-Kang-Traje-Azul-y-Proyectiles/   instalador + LEEME.md + imagenes/
08-Shinnok-Corrupto/                    instalador + LEEME.md + imagenes/
09-Reptile-Poderes-Rojos/               instalador + LEEME.md
10-Leatherface-The-Void-3D/             instalador + LEEME.md + imagenes/
11-Kung-Lao-Repintado/                  instalador + LEEME.md + imagenes/
12-Mileena-Vendas/                      instalador + LEEME.md + imagenes/
13-Scorpion-Calavera/                   instalador + LEEME.md + imagenes/
src/Instalador.cs                       código del instalador (igual para todos)
src/construir.py                        script que genera los parches y compila (rutas de ejemplo)
src/probar_todos.py                     pruebas de los instaladores con carpetas de juego falsas
SHA256SUMS.txt                          huellas de los instaladores
```
