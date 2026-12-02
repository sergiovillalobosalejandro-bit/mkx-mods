# Liu Kang "Tatuajes" — Mortal Kombat X (PC, Steam)

Cambia el **traje clásico** de Liu Kang por una versión con **ropa roja y negra al estilo de Mortal Kombat 1** y **tatuajes de color**. Solo cambia texturas del traje clásico; las demás variaciones no se tocan.

## Qué cambia

- Ropa roja y negra: faja y cinta roja, pantalón oscuro con franjas rojas y vendas negras con cruces rojas en las piernas.
- Tatuajes a color: dragones en los brazos, nubes en los hombros y llamas con el carácter 龍 (dragón) en el pecho.

![Tatuajes](imagenes/tatuajes.jpg)

La imagen es una vista previa aproximada en 3D, sin la luz del juego, sin el pelo y en pose en A. En el juego se ve distinto, sobre todo la iluminación. Del juego, el autor no tiene un informe detallado de cómo se ve este mod (el de Dios del Fuego sí lo probó).

## Qué NO cambia

Las otras variaciones de Liu Kang, retratos, pantallas de carga, fatalities y efectos de fuego. Solo se editan texturas, no movimientos ni daño.

## Otro mod sobre el mismo traje

Este mod y [Liu Kang Dios del Fuego](../03-Liu-Kang-Dios-del-Fuego) son **mods distintos que modifican el mismo traje** (el mismo archivo). Solo puede estar activo uno a la vez.

Si el otro está instalado, este instalador lo detecta y te pregunta si quieres reemplazarlo (`s` para reemplazar, `n` para cancelar). Nunca lo reemplaza sin preguntar. Quitar este mod no quita el otro: cada uno se quita con su propio instalador.

Dios del Fuego lleva además un archivo de fuego azul (`Char_LiuKang_T_ScriptAssets.xxx`) que este mod no toca: si pasas de Dios del Fuego a este mod, ese fuego se queda en azul hasta que quites Dios del Fuego con su instalador.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Liu Kang Tatuajes.exe`.
3. Escribe `1` y pulsa Enter (si hay otro mod de Liu Kang instalado, contesta `s` a la pregunta).
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. La opción `3` muestra si el archivo está `original`, `CON MOD` u `OTRO MOD (...)`.

Desde una consola: `"Instalar Liu Kang Tatuajes.exe" --accion instalar --reemplazar` (sin `--reemplazar` se niega si hay otro mod).

## Archivo que modifica (1, en `MK10\Asset`)

```
CHAR_LiuKang_T.xxx    traje clásico de Liu Kang
```

## Protecciones

El instalador comprueba el archivo (SHA-256) antes de cambiarlo, guarda el original en `MK10\_Respaldo_mod_LiuKang\original` (no la borres; la comparten los dos mods de Liu Kang) y verifica el resultado. Más detalle en el [README general](../README.md).

## Aviso sobre las imágenes de Mortal Kombat 11

Los dragones, las nubes y las llamas de los tatuajes se tomaron de una copia propia de Mortal Kombat 11 y se adaptaron a este traje. Por eso este mod contiene datos derivados de ese juego: úsalo solo con tu propia copia legítima. Si eres titular de derechos y quieres que se retire, abre un *issue*.

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online sin el mod, quítalo antes.
