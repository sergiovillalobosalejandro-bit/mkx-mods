# Liu Kang "The Void" — Mortal Kombat X (PC, Steam)

Deja en **negro mate** dos trajes de Liu Kang: **Emperador Oscuro** y **Retornado**. Es el mismo estilo que [Leatherface "The Void"](../02-Leatherface-The-Void). Probado en el juego por el autor: las dos skins se ven bien.

![Antes y después](imagenes/vista-previa.jpg)

La imagen es una vista previa aproximada en 3D, sin la luz del juego: de izquierda a derecha, Emperador Oscuro original, Emperador Oscuro The Void, Retornado original y Retornado The Void. El pelo se ve blanco solo por un límite del visor que usé para la imagen; en el mod su textura y sus colores están en negro.

## Qué cambia

- **Emperador Oscuro** (`CHAR_LiuKang_C.xxx`) y **Retornado** (`CHAR_LiuKang_E.xxx`): ropa, armadura, piel, pelo, ojos y dientes en negro mate.
- Sin brillo, sin metal y sin luz que se filtre por la piel o la tela.
- Se apaga el resplandor propio de los ojos y de la piel de esos trajes, para que no queden puntos de luz.

Los dos nombres se asignaron por el aspecto de cada traje (Emperador Oscuro es la armadura ornamentada; Retornado, la armadura negra con púas y hueso).

## Qué NO cambia

- **El fuego y los poderes.** Se intentó ponerlos en negro y **no funciona**: las llamas del juego se dibujan sumando luz y, al quitarles el color, se vuelven transparentes en vez de negras. Por eso el mod los deja como están.
- Las demás variaciones y trajes de Liu Kang, retratos, pantallas de carga, piezas de desmembramiento y efectos de sangre y rayos X.
- Movimientos, daño y combos: solo se editan texturas y ajustes de materiales.

El escenario ilumina a los personajes, así que puede verse algo de detalle o de brillo: no siempre se verá como una silueta completamente plana.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Liu Kang The Void.exe`.
3. Escribe `1` y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. La opción `3` muestra cada archivo como `original` o `CON MOD`.

## Archivos que modifica (2, en `MK10\Asset`)

```
CHAR_LiuKang_C.xxx    traje Emperador Oscuro
CHAR_LiuKang_E.xxx    traje Retornado
```

## Compatibilidad con los otros mods de Liu Kang

Es independiente de [Dios del Fuego](../03-Liu-Kang-Dios-del-Fuego) y de [Tatuajes](../04-Liu-Kang-Tatuajes): esos usan el traje clásico (`CHAR_LiuKang_T.xxx`) y este usa otros archivos, así que pueden estar instalados a la vez.

## Protecciones

El instalador comprueba cada archivo (SHA-256) antes de cambiarlo, guarda los originales en `MK10\_Respaldo_mod_LiuKang_Void\original` (no la borres) y verifica el resultado. Más detalle en el [README general](../README.md).

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online sin el mod, quítalo antes.
