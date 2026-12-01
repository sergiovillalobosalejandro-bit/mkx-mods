# Raiden "Rayos Rojos" — Mortal Kombat X (PC, Steam)

Cambia a rojo los rayos y efectos eléctricos de Raiden, pensado para el traje **Raiden Oscuro** (el de los ojos rojo-anaranjados).

## Qué cambia

- Colores de los rayos y chispas de las variaciones, y luces de las partículas, de azul a rojo.
- Texturas de rayos (por ejemplo los arcos de electricidad) recoloreadas.
- Las variaciones (Dios del Trueno, Displacer, Master of Storms) comparten estos efectos, así que deberían verse en rojo también con otros trajes de Raiden.

Archivos de `MK10\Asset` que se modifican (4):

```
Char_Raiden_C_ScriptAssets.xxx    efectos de Raiden Oscuro
TRAIT_Raiden1_ScriptAssets.xxx    efectos de las variaciones (1)
TRAIT_Raiden2_ScriptAssets.xxx    efectos de las variaciones (2)
TRAIT_Raiden3_ScriptAssets.xxx    efectos de las variaciones (3)
```

## Qué NO cambia (sigue azul o celeste)

- El efecto que recibe el rival al conectar ciertos golpes (esqueleto de rayos X y destello del cuerpo), por ejemplo df2/db2 y df4/db4 de Master of Storms.
- La silueta del teletransporte de Displacer y algunos destellos sobre el propio Raiden.
- Fatalities, luces cinemáticas, retratos y pantallas de carga.

Esos efectos se intentaron cambiar de otras formas (material del cuerpo, filtro de pantalla, `Startup.xxx`) y **no se incluyen**: no funcionaron o el juego rechazó el archivo. En particular, **no modifiques `Startup.xxx`**: el juego muestra "verifica la integridad de la caché".

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Raiden Rayos Rojos.exe`.
3. Escribe `1` y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. La opción `3` muestra cada archivo como `original` o `CON MOD`.

## Protecciones

El instalador comprueba cada archivo (SHA-256) antes de cambiarlo, guarda los originales en `MK10\_Respaldo_mod_Raiden\original` (no la borres) y verifica el resultado. Más detalle en el [README general](../README.md).

## Online

No se ha comprobado que sea seguro. En una prueba, el autor jugó online sin problemas, pero no se sabe con qué combinación exacta de archivos, y eso no descarta un rechazo o sanción posteriores. Antes de jugar online, quita el mod.
