# BODA — dos comillas para no borrar la carpeta equivocada

Si el nombre tiene un espacio y no usas comillas, la terminal lee dos nombres. `rm -r $carpeta` intenta borrar `fotos` y `viejas`, en vez de `fotos viejas`.

Prueba solo dentro de una carpeta nueva y vacía. `preparar.sh` borra y vuelve a crear la carpeta `prueba`.

## `preparar.sh`

```bash
rm -rf prueba
mkdir -p prueba/fotos "prueba/fotos viejas"
touch prueba/fotos/boda-{1..9}.jpg
touch "prueba/fotos viejas"/borrosa-{1..3}.jpg
```

## `mal.sh`

```bash
cd prueba || exit 1
carpeta="fotos viejas"
rm -r $carpeta
```

## `bien.sh`

```bash
cd prueba || exit 1
carpeta="fotos viejas"
rm -r "$carpeta"
```

## `nombres.sh`

```bash
carpeta="fotos viejas"
printf '[%s]\n' $carpeta
echo ---
printf '[%s]\n' "$carpeta"
```

## Pruébalo

```bash
bash preparar.sh
bash nombres.sh
bash mal.sh
ls -1 prueba
bash preparar.sh
bash bien.sh
ls -1 prueba
```

Con `mal.sh` queda `fotos viejas` y desaparece `fotos`. También vas a ver un error, porque `viejas` no existe. Con `bien.sh` queda `fotos`, con sus nueve archivos.

## Antes de borrar

1. Muestra el nombre: `printf '[%s]\n' "$carpeta"`
2. Usa `rm -ri "$carpeta"`: pregunta antes de cada archivo.
3. Revisa tus programas con ShellCheck: avisa cuando faltan comillas (SC2086).

## Límites

- `rm` no usa la papelera. Las comillas evitan este error, no reemplazan una copia de seguridad.
- Esto pasa en Bash. Zsh, la terminal de Mac, no parte las variables por defecto, pero un programa que empieza con `#!/bin/bash` sí lo hace.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
