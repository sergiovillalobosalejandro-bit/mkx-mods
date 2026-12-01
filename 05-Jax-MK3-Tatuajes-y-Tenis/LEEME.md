# Jax (traje MK3) — Mortal Kombat X (PC, Steam)

Cambia el traje **MK3** de Jax (el de torso desnudo, pantalón negro y morado y brazos biónicos). Un solo instalador con **dos versiones**. Probadas en el juego por el autor.

## Lo que tienen en común

- **Brazos humanos:** los brazos biónicos pasan a verse como piel, con el mismo tono del pecho y sin brillo metálico. La forma del brazo ya era humana. Se cierran los huecos y cicatrices de la unión de los hombros.
- **Tatuajes** dibujados a mano, inspirados en una foto de referencia: rosas, reloj, cruz con rayos, "Briggs" en letra gótica, estrellas y humo en los brazos, y "Special Forces" en un costado del torso.
- **Gorro blanco** pintado en la cabeza, franja blanca de ropa interior sobre el cinturón y **vaqueros azules** con costuras naranjas.
- **Cinturón negro** con raya verde y roja y hebilla redonda negra.
- **Reloj** y **pulsera dorada** en las muñecas, **cadena** plateada con dos placas con una cruz grabada.
- La cara de Jax no se cambia.

## Versiones

### 1) Sin bolsillos y con tenis (recomendada)
- Quita los **bolsillos tácticos del cinturón** y el **lazo de cordones** que colgaba de las botas. La hebilla queda a la vista.
- Cambia las botas por **tenis altos blancos y celestes** (logo lateral, emblema alado en el tobillo, cordones, media suela blanca y suela celeste). Del tobillo hacia arriba se pinta como vaquero con dobladillo, así que el pantalón cae sobre el tenis.
- Es el único cambio que **oculta piezas del modelo** (960 triángulos de bolsillos y 206 del lazo), anulándolas sin mover el resto.

![Sin bolsillos y con tenis](imagenes/sin-bolsillos-con-tenis.jpg)

### 2) Con bolsillos y botas
Todo lo anterior, pero conserva los bolsillos del cinturón y las botas originales. La hebilla queda tapada por el bolsillo central.

![Con bolsillos y botas](imagenes/con-bolsillos-y-botas.jpg)

Las imágenes son vistas previas aproximadas en 3D, sin la luz del juego.

## Límites conocidos

- **Los dos brazos comparten un solo dibujo:** tatuajes, reloj y pulsera salen iguales en ambos. Las dos placas de la cadena también comparten dibujo.
- Los vaqueros siguen ajustados (no anchos) y el gorro no tiene cola.
- Arriba en la espalda se nota todavía el relieve de las piezas biónicas, ahora con color de piel.
- No incluye micrófonos ni piezas 3D nuevas.
- No revisado: el segundo color del traje (puede teñir vaqueros, bolsillos o tenis), fatalities y rayos X, donde podría seguir viéndose metal.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Jax MK3.exe`.
3. Escribe `1` (sin bolsillos y con tenis) o `2` (con bolsillos y botas) y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

Puedes cambiar de versión cuando quieras: vuelve a abrir el instalador y elige la otra.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `3` y pulsa Enter. La opción `4` muestra si el archivo está `original` o `CON MOD (versión)`.

## Archivo que modifica (1, en `MK10\Asset`)

```
CHAR_Jax_Y.xxx    traje MK3 de Jax
```

Dentro de ese archivo cambian 3 texturas (color, relieve y máscara de materiales), la asignación de material de la sección de los brazos (ahora usa el material de piel) y, en la versión 1, las piezas ocultas.

## Protecciones

El instalador comprueba el archivo (SHA-256) antes de cambiarlo, guarda el original en `MK10\_Respaldo_mod_Jax\original` (no la borres) y verifica el resultado. Más detalle en el [README general](../README.md).

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online sin el mod, quítalo antes.
