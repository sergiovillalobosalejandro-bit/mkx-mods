# Liu Kang "Azul" — Mortal Kombat X (PC, Steam)

Dos cosas en un solo mod:

1. Un **traje nuevo** en lugar del traje por defecto de Liu Kang: playera negra, pantalón gris claro, ojos azules.
2. **Proyectiles y fuego en azul, con arcos eléctricos,** para sus tres variaciones: Dragon's Fire, Dualist (en ambas formas) y Flame Fist (proyectil y buff de los puños).

Probado en el juego por el autor: **los proyectiles azules gustaron mucho**; el traje, en cambio, no convenció del todo (se hizo otra versión con pantalón holgado y no la prefirió, así que este mod lleva la primera).

![Antes y después](imagenes/vista-previa.jpg)

![Llamas azules con arcos eléctricos](imagenes/llamas-con-rayos.jpg)

La segunda imagen muestra hojas de llama de las variaciones en azul (izquierda de cada pareja) y con los arcos eléctricos (derecha), vistas en un fondo oscuro.

La imagen es una vista previa aproximada en 3D, sin la luz del juego: arriba el traje por defecto original, en medio el traje nuevo y abajo tres texturas de fuego antes (naranja) y después (azul). El pantalón se ve casi blanco por el visor; en el juego es gris claro. El pelo y los ojos de la imagen son aproximados.

## ⚠️ Los proyectiles azules afectan a TODOS los trajes de Liu Kang

Los archivos de las variaciones (`TRAIT_LiuKang1`, `2` y `3`) los usan todos los trajes. Al instalar este mod, el fuego y los proyectiles de Flame Fist, Dragon's Fire y Dualist se ven azules y con rayos con cualquier traje de Liu Kang (clásico, Dios del Fuego, Tatuajes, Emperador Oscuro, Retornado, etc.), no solo con el nuevo. Si solo quieres el traje, ver abajo.

## Qué cambia

**Traje por defecto** (el de la cinta roja y el chaleco con dragón):
- Chaleco, mangas, faja y zapatos en negro; el pecho también, para que parezca una playera cerrada.
- Pantalón y vendas de las piernas en gris claro.
- Ojos azules y pelo con un tinte plateado azulado.
- **Se ocultan** la cinta roja con sus colas, los tachones de metal y la cola de pelo.
- Los **brazales** no se pueden quitar, porque son la propia forma del antebrazo: se convirtieron en piel y se ven como antebrazos descubiertos, con las placas apenas marcadas.

**Proyectiles y fuego:** el naranja pasa a azul (el blanco sigue blanco) en partículas, texturas de llamas, brasas y tintes de material. Incluye el centro del proyectil de Dragon's Fire y el buff de los puños de Flame Fist. Como las texturas son compartidas, también se ve azul el fuego de los impactos y el de quien se está quemando. No se tocan la sangre, los huesos de rayos X ni la distorsión de calor.

**Rayos en las llamas de las tres variaciones:** dentro de las hojas de animación de las llamas azules se dibujaron arcos eléctricos blancos. Nacen dentro de la llama, tienen su tamaño, se apagan con ella y no se salen de su cuadro. Son pequeños y solo se ven mientras hay fuego. En las hojas de 1024 píxeles o más no se tocó el nivel más grande, así que un efecto muy grande en pantalla podría no mostrarlos.

El fuego propio del traje por defecto (`Char_LiuKang_A_ScriptAssets`) es azul **sin** arcos. No es un aura de rayos animada sobre el cuerpo: eso no se puede hacer.

## Límites del traje

- El pantalón es el original de la forma ajustada (no es holgado como el del dibujo de referencia).
- El pelo es largo hasta los hombros, sin picos, y la faja no tiene las puntas colgando.
- Las piernas por debajo de la rodilla conservan la forma de las vendas, ahora en gris.

## Qué NO cambia

Los demás trajes (salvo el fuego, ver arriba), retratos, pantallas de carga, piezas de desmembramiento, movimientos y daño. Solo se editan texturas, materiales y la forma de algunas piezas del traje por defecto.

## Cómo instalar

1. Cierra Mortal Kombat X por completo.
2. Haz doble clic en `Instalar Liu Kang Azul.exe`.
3. Escribe `1` y pulsa Enter.
4. Espera `LISTO: mod instalado y verificado`. Escribe `0` para salir.

## Cómo quitarlo

Cierra el juego, abre el instalador, escribe `2` y pulsa Enter. Quita las dos partes a la vez (traje y proyectiles). La opción `3` muestra cada archivo como `original` o `CON MOD`.

El instalador no separa el traje de los proyectiles azules: se instalan y se quitan juntos. Si solo quieres uno de los dos, abre un *issue* y se puede preparar por separado.

## Archivos que modifica (5, en `MK10\Asset`)

```
CHAR_LiuKang_A.xxx                  traje por defecto
Char_LiuKang_A_ScriptAssets.xxx     fuego propio del traje por defecto
TRAIT_LiuKang1_ScriptAssets.xxx     Flame Fist       (afecta a todos los trajes)
TRAIT_LiuKang2_ScriptAssets.xxx     Dragon's Fire    (afecta a todos los trajes)
TRAIT_LiuKang3_ScriptAssets.xxx     Dualist          (afecta a todos los trajes)
```

## Compatibilidad con los otros mods de Liu Kang

Puede estar instalado a la vez que [Dios del Fuego](../03-Liu-Kang-Dios-del-Fuego), [Tatuajes](../04-Liu-Kang-Tatuajes) y [The Void](../06-Liu-Kang-The-Void): usan otros archivos de traje. Con ellos, el fuego de las tres variaciones se ve azul.

## Protecciones

El instalador comprueba cada archivo (SHA-256) antes de cambiarlo, guarda los originales en `MK10\_Respaldo_mod_LiuKang_Azul\original` (no la borres) y verifica el resultado. Más detalle en el [README general](../README.md).

## Online

No se ha comprobado que este mod sea seguro online. Para jugar online sin el mod, quítalo antes.
