# Shinnok Corrupto jugable — Mortal Kombat X (PC, Steam)

El **cuerpo del jefe Shinnok corrupto** en lugar del traje por defecto de Shinnok, para jugar con él en peleas normales. Cambia solo el aspecto: los movimientos, el daño y los sonidos son los de Shinnok.

![Original y mod](imagenes/vista-previa.jpg)

Arriba el traje por defecto original y abajo el mod. Es una vista previa en 3D sin la luz del juego, hecha con los rojos pintados (opción 2); con la opción 1 los rojos brillan.

Probado en el juego por el autor, en peleas: las dos opciones cargan y se animan, y la versión con brillo es la que gustó.

## Opciones

| Opción | Qué se ve |
|---|---|
| **1** (recomendada) | Venas, ojos, boca y pecho **con brillo** y pulso, usando el material de brillo que el juego ya tiene para el jefe |
| **2** | Los mismos detalles **pintados** en rojo-naranja, sin brillo. Es un cambio menor del paquete: úsala si la 1 te da problemas |

## Límites

- **La tela no se simula.** Las colas del abrigo y las correas del traje original estaban ligadas a su modelo, así que se desactivaron: la falda se mueve de forma rígida con el cuerpo.
- El modelo del jefe se redujo para tener la altura de Shinnok y usa su esqueleto, así que puede haber pequeñas deformaciones en algunas poses.
- Las marcas de daño y las piezas de desmembramiento siguen preparadas para el traje original.
- **Sin comprobar:** fatalities, brutalities, rayos X, intros, victorias, las otras variaciones en todos sus movimientos y otros modos de juego.

## Qué NO cambia

Los demás trajes de Shinnok, el jefe del modo historia, retratos, pantallas de carga, movimientos y daño.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Shinnok Corrupto.exe`.
3. Escribe `1` (con brillo) o `2` (pintados) y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `3` y pulsa Enter. La opción `4` muestra si el archivo está `original` o `CON MOD`.

## Si el juego se queda cargando

Cierra el juego desde Steam, abre el instalador y quita el mod. Si pasa con la opción 1, prueba la 2.

## Archivo que modifica (1, en `MK10\Asset`)

```
CHAR_Shinnok_A.xxx      traje por defecto de Shinnok
```

## Sobre el contenido

El instalador es grande (unos 48 MB) porque el parche lleva el modelo y las texturas del jefe reacomodados para el traje por defecto. Son datos del propio juego: úsalo solo con tu copia legítima. Lee el aviso legal del [README general](../README.md).

## Protecciones

El instalador comprueba el archivo (SHA-256) antes de cambiarlo, guarda el original en `MK10\_Respaldo_mod_Shinnok_Corrupto\original` (no la borres) y verifica el resultado. No toca `Startup.xxx` ni ejecutables.

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online sin el mod, quítalo antes.
