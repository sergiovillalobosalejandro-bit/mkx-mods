# Leatherface "The Void" — Mortal Kombat X (PC, Steam)

Leatherface completamente en negro mate, con motosierra y martillo.

## Qué cambia

- Variación **Killer**: ropa, máscara, piel y pelo en negro mate.
- Variación **Butcher**: ropa, máscara, piel y pelo en negro mate.
- Variación **Pretty Lady**: ropa, máscara, piel y pelo en negro mate.
- Motosierra y martillo en negro mate, incluida la sierra de la variación Pretty Lady.
- Color de ojos y dientes oscurecido donde el traje lo permite.

## Qué NO cambia

- Piezas de desmembramiento, retratos, pantallas de carga y efectos de sangre, fuego o estelas (incluido el halo de la sierra).
- Daño, movimientos y combos: solo se editan texturas y ajustes de materiales.
- No tiene los puntos blancos en los ojos de la imagen de referencia.

El escenario ilumina a los personajes, así que puede verse algo de detalle o de brillo: no siempre se verá como una silueta completamente plana.

## Hay otra versión con modelo 3D

El [mod 10](../10-Leatherface-The-Void-3D) usa los mismos archivos con un modelo nuevo. Solo puede haber uno instalado: al instalar uno sobre el otro, el instalador te pregunta antes de reemplazarlo.

## Actualización: armas en la pantalla de selección

La pantalla de selección usa su propia copia de la motosierra y el martillo, que antes seguía con sus colores originales. Ahora también queda en negro. Si ya tenías el mod, descarga el instalador nuevo, cierra el juego y elige otra vez la opción `1`.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Leatherface The Void.exe`.
3. Escribe `1` y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. Espera `LISTO: originales restaurados`. La opción `3` muestra cada archivo como `original`, `CON MOD` o `distinto`.

## Archivos que modifica (8, todos en `MK10\Asset`)

```
CHAR_LeatherFace_A.xxx                  traje Killer
CHAR_LeatherFace_C.xxx                  traje Butcher
Char_LeatherFace_A_ScriptAssets.xxx     armas Killer
Char_LeatherFace_C_ScriptAssets.xxx     armas Butcher
CHAR_LeatherFace_B.xxx                  traje Pretty Lady
Char_LeatherFace_B_ScriptAssets.xxx     armas Pretty Lady
TRAIT_LeatherFace3_ScriptAssets.xxx     sierra de su variación
UI_PS_LEATHERFACE_SCRIPTASSETS.xxx      armas en la pantalla de selección
```

## Protecciones

El instalador comprueba cada archivo (SHA-256) antes de cambiarlo (si uno es distinto, no instala nada), guarda los originales en `MK10\_Respaldo_mod_Leatherface\original` (no la borres) y verifica el resultado. Más detalle en el [README general](../README.md).

## Si Steam actualiza o verifica el juego

"Verificar integridad" puede devolver los originales y quitar el mod; puedes volver a instalarlo. Si una actualización cambia esos archivos, el instalador se negará a instalar. Si el juego muestra "verifica la integridad de la caché", quita el mod (opción 2) o usa Steam > Verificar integridad.

## Online

No se ha comprobado que este mod sea seguro online. Que no cambie el combate no garantiza que no haya rechazo, desincronización o sanción. Para jugar online sin el mod, quítalo antes con la opción 2.
