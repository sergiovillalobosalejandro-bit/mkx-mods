# Reptile Poderes Rojos — Mortal Kombat X (PC, Steam)

El ácido de Reptile en **rojo-naranja brillante** en lugar de verde, y la pantalla de Basilisk en rojo. Cambia solo colores: los movimientos y el daño no se tocan.

## Qué se ve y con qué trajes

| Cambio | Cuándo se ve |
|---|---|
| Efectos de los poderes del traje **Kraken** (bolas de ácido, escupitajo) en rojo-naranja | Solo con el traje Kraken |
| Efectos propios de la variación **Nimble** en rojo-naranja | Variación Nimble, con cualquier traje |
| Pantalla teñida de **Basilisk** en rojo | Variación Nimble, con cualquier traje |
| **Baba** de la intro y de la victoria en rojo | Todos los trajes de Reptile |

Este mod **no** cambia el modelo ni la ropa de ningún traje.

## Probado y sin comprobar

- Probado en el juego por el autor, con el traje Kraken: los poderes en rojo-naranja y la pantalla de Basilisk en rojo funcionan.
- La **baba roja** de intro y victoria está instalada y verificada como archivo, pero el autor no la ha confirmado aparte en el juego.
- **Sin comprobar:** rayos X, fatalities y brutalities (sus efectos propios no se recolorearon) y otros modos de juego.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Reptile Poderes Rojos.exe`.
3. Escribe `1` y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. La opción `3` muestra si cada archivo está `original` o `CON MOD`.

## Archivos que modifica (5)

```
MK10\Asset\Char_Reptile_H_ScriptAssets.xxx    efectos del traje Kraken
MK10\Asset\TRAIT_Reptile2_ScriptAssets.xxx    efectos de la variación Nimble
MK10\MKScript\TRAIT_Reptile2.mko              color de la pantalla de Basilisk
MK10\Asset\Reptile_CharIntro_MapAssets.xxx    baba de la intro
MK10\Asset\Reptile_Victory_MapAssets.xxx      baba de la victoria
```

`TRAIT_Reptile2.mko` es un guion de combate. El mod cambia en él únicamente los tres números del color de la pantalla, pero, a diferencia de los demás mods, no es un archivo puramente de imagen: tenlo en cuenta antes de jugar online.

## Protecciones

El instalador comprueba los cinco archivos (SHA-256) antes de cambiar nada, guarda los originales en `MK10\_Respaldo_mod_Reptile_Rojo\original` (no borres esa carpeta) y verifica el resultado. No toca `Startup.xxx` ni ejecutables.

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online, quítalo antes.
