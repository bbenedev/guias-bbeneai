# CONSOLA — cómo un programa hecho para una consola puede andar en una PC

## La idea

1. **El procesador ya se entiende.** PlayStation 5, Xbox Series y casi todas las PC con Windows usan el mismo tipo de instrucciones: x86-64.
2. **Lo que falta es el sistema.** El juego le pide a la consola que dibuje, suene o guarde. En la PC nadie contesta esos pedidos.
3. **Se pone una pieza que conteste.** Recibe el pedido con el mismo nombre y lo resuelve con lo que tiene la PC. En inglés se llama *shim*.
4. **Los efectos gráficos se traducen.** Los pequeños programas de la placa de video (*shaders*) van aparte.

## Pruébalo con un programa propio

Necesitas Linux (o WSL en Windows) y `gcc`. No usa nada de ningún juego.

`juego.c`: solo pide. No sabe dibujar.

```c
void consola_dibujar(const char *que);
int main(void) {
    consola_dibujar("un auto");
    consola_dibujar("la ciudad");
}
```

`pieza.c`: contesta el pedido en tu PC.

```c
#include <stdio.h>
void consola_dibujar(const char *que) {
    printf("PC dibuja %s\n", que);
}
```

Prepara todo:

```
mkdir -p pc
gcc -shared -fPIC -o pc/libconsola.so pieza.c
gcc -o juego juego.c -Lpc -lconsola
```

Mira qué le falta al programa:

```
ldd juego | grep -o "libconsola.*"
```

Sale `libconsola.so => not found`. Si lo abres así, no arranca.

Ahora dile dónde está la pieza:

```
LD_LIBRARY_PATH=pc ./juego
```

Sale:

```
PC dibuja un auto
PC dibuja la ciudad
```

Es el mismo archivo `juego`. Lo único que cambió es quién contesta.

## Qué pasó con los ports de GTA 6 (al 26/12/2026)

- **Leonida** usaba esta idea con la versión de Xbox: ejecutar el código directamente y reemplazar las partes propias de la consola. También convirtió 26.503 shaders. El 24 de noviembre fue retirado, sin una versión jugable.
- **VODKA** llegó más lejos: hubo pruebas en PC con el juego andando. Take-Two pidió retirarlo en diciembre y GitHub lo quitó, junto con sus copias.
- **Leonida partía de la versión de Xbox**, no de la de PlayStation.
- Take-Two dice que se basan en archivos robados. Esta guía explica la técnica y no enlaza ninguna descarga.
- Hay copias falsas con programas que roban contraseñas. Rockstar no anunció una versión para PC.

## Límites

Un juego real es muchísimo más difícil que esta prueba: hay miles de pedidos, y también memoria, sonido, red y rendimiento. En PlayStation 5, además, el sistema es otro y hay que reemplazar otras partes.

Fuentes, leídas el 26/12/2026: PC Games Hardware, VGTimes, Huntress, el archivo de avisos de GitHub (github.com/github/dmca) y PlayStation Blog (especificaciones de PS5).
