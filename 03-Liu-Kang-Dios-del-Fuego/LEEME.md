# Liu Kang "Dios del Fuego" — Mortal Kombat X (PC, Steam)

Cambia el **traje clásico** de Liu Kang para que tenga el aspecto de Liu Kang Dios del Fuego de Mortal Kombat 11, con **ojos azules**, **fuego azul con rayos** y **rayos eléctricos pintados** en el cuerpo. Solo cambia el traje clásico; las demás variaciones no se tocan.

Probado en el juego por el autor: el traje con el aspecto de Dios del Fuego. Las partes añadidas después (ojos azules, fuego azul y rayos) **todavía no tienen una confirmación detallada de cómo se ven en el juego**.

## Qué cambia

- Ropa azul con escamas y cinta dorada con laurel.
- Pelo claro.
- Tatuajes de dragón y nubes en líneas celestes, en los brazos, los hombros y el pecho.
- **Ojos azules** de un azul saturado, con la misma proporción de color que el brillo de los ojos de Raiden (nada de rojo, la mitad de verde que de azul). Antes eran de un azul casi blanco.
- **Fuego azul propio del traje clásico:** la bola de fuego base, los impactos y otras llamas de ese traje pasan de naranja a azul, y llevan **arcos eléctricos** dibujados dentro de la llama: nacen en ella, tienen su tamaño y se apagan con ella. No se tocan la sangre ni los efectos de rayos X.
- **Rayos pintados sobre el cuerpo:** unos 70 arcos eléctricos blancos y azules sobre el pecho, los hombros y los brazos, sobre los tatuajes. No hay rayos en la cara ni en el cuello. Quedan fijos y sin brillo propio.

![Dios del Fuego (vista de las texturas, no del modelo 3D)](imagenes/dios-del-fuego.jpg)

La imagen muestra las texturas del traje, no el modelo 3D. En el juego se ve distinto, sobre todo la iluminación.

![Fuego del traje clásico y color de los ojos](imagenes/fuego-azul.jpg)

Arriba, tres texturas de fuego antes (naranja) y después (azul). Abajo, una muestra del tono de los ojos: el azul casi blanco de antes, el de ahora y el de Raiden. Es solo una muestra de color; en el juego los ojos brillan.

![Dios del Fuego con rayos](imagenes/rayos.jpg)

Vista previa aproximada en 3D, hecha desde el archivo construido y sin la luz del juego ni el pelo.

## Qué NO cambia

- Las otras variaciones de Liu Kang, retratos, pantallas de carga y fatalities.
- **Los proyectiles de las tres variaciones** (Flame Fist, Dragon's Fire y Dualist): sus archivos los usan todos los trajes y este mod no los toca. Para tenerlos en azul y con rayos instala [Liu Kang Azul](../07-Liu-Kang-Traje-Azul-y-Proyectiles); los dos mods se pueden usar juntos.
- **Un aura de rayos animada sobre el cuerpo, como la de Raiden y Displacer.** No se puede añadir: en Raiden es un efecto de partículas activado por sus scripts, Liu Kang no tiene uno equivalente y un mod como este no puede crear efectos nuevos. Los rayos de este mod son dibujos fijos y arcos dentro de las llamas.
- Los ojos **no tienen luz propia** como los de Raiden: el material de ojos de Liu Kang no tiene ese parámetro. Brillan porque el color del iris es un valor alto, así que pueden verse algo distintos.

## Otro mod sobre el mismo traje

Este mod y [Liu Kang Tatuajes](../04-Liu-Kang-Tatuajes) son **mods distintos que modifican el mismo traje** (`CHAR_LiuKang_T.xxx`). Solo puede estar activo uno a la vez.

Si el otro está instalado, este instalador lo detecta y te pregunta si quieres reemplazarlo (`s` para reemplazar, `n` para cancelar). Nunca lo reemplaza sin preguntar. Quitar este mod no quita el otro: cada uno se quita con su propio instalador.

El fuego azul (`Char_LiuKang_T_ScriptAssets.xxx`) es solo de este mod. Si luego instalas Tatuajes sobre este mod, ese archivo se queda en azul; para devolverlo al original, quita este mod con su instalador.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Liu Kang Dios del Fuego.exe`.
3. Escribe `1` y pulsa Enter (si hay otro mod de Liu Kang instalado en ese traje, contesta `s` a la pregunta).
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. La opción `3` muestra cada archivo como `original`, `CON MOD` u `OTRO MOD (...)`.

Desde una consola: `"Instalar Liu Kang Dios del Fuego.exe" --accion instalar --reemplazar` (sin `--reemplazar` se niega si hay otro mod).

## Archivos que modifica (2, en `MK10\Asset`)

```
CHAR_LiuKang_T.xxx                  traje clásico de Liu Kang
Char_LiuKang_T_ScriptAssets.xxx     fuego propio del traje clásico
```

## Protecciones

El instalador comprueba cada archivo (SHA-256) antes de cambiarlo, guarda los originales en `MK10\_Respaldo_mod_LiuKang\original` (no la borres; la comparten los dos mods del traje clásico) y verifica el resultado. Más detalle en el [README general](../README.md).

## Aviso sobre las imágenes de Mortal Kombat 11

Las texturas de Dios del Fuego, los tatuajes y las nubes se tomaron de una copia propia de Mortal Kombat 11 y se adaptaron a este traje. Por eso este mod contiene datos derivados de ese juego: úsalo solo con tu propia copia legítima. Si eres titular de derechos y quieres que se retire, abre un *issue*.

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online sin el mod, quítalo antes.
