# Leatherface "The Void" con modelo 3D — Mortal Kombat X (PC, Steam)

Los tres trajes de Leatherface reemplazados por un modelo nuevo de The Void, en un tono oscuro con un reflejo suave, con motosierra y martillo negros.

![Forma del modelo](imagenes/forma-del-modelo.jpg)

*Vista previa de la forma, en gris para que se vea el detalle. No es una captura del juego: en el juego el modelo es oscuro.*

## Qué cambia

- Variaciones **Killer**, **Butcher** y **Pretty Lady**: modelo 3D nuevo (pelo partido, cara negra sin rasgos, cuello alto, abrigo largo, cinturón), adaptado al esqueleto de Leatherface.
- Motosierra y martillo en negro mate, incluida la sierra de la variación Pretty Lady.

## Qué conviene saber

- En negro, el detalle se ve poco y depende de la luz del escenario.
- El abrigo no tiene física de tela y se deforma alrededor de la pierna en las patadas.
- De cerca, algunos bordes del abrigo y de las solapas se ven irregulares.
- El color alternativo no se probó; no cuentes con que se conserve.

## Qué NO cambia

- Piezas de desmembramiento, retratos, pantallas de carga y efectos.
- Daño, movimientos y combos.

## Actualización: armas en la pantalla de selección

La pantalla de selección usa su propia copia de la motosierra y el martillo, que antes seguía con sus colores originales. Ahora también queda en negro. Si ya tenías el mod, descarga el instalador nuevo, cierra el juego y elige otra vez la opción `1`.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Leatherface The Void 3D.exe`.
3. Escribe `1` y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Si ya tienes el mod 02 (negro mate)

Los dos usan los mismos archivos, así que solo puede haber uno. Este instalador te pregunta antes de reemplazarlo (contesta `s`). Las armas son iguales en los dos.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. Espera `LISTO: originales restaurados`. La opción `3` muestra el estado de cada archivo.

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

El instalador comprueba cada archivo (SHA-256) antes de cambiarlo, guarda los originales en `MK10\_Respaldo_mod_Leatherface\original` (no la borres) y verifica el resultado. Más detalle en el [README general](../README.md).

## Si el juego se queja

Si muestra "verifica la integridad de la caché" o se cuelga al cargar a Leatherface, quita el mod (opción 2) o usa Steam > Verificar integridad. No intentes saltarte el aviso.

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online, quítalo antes con la opción 2.

## Créditos y aviso

Mod de aficionado. El modelo se preparó a partir de mallas 3D generadas para este proyecto, no sacadas de otro juego. The Void es un personaje de Marvel: este mod no está afiliado ni respaldado por Marvel.
