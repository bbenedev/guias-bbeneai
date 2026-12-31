# CONTACTOS — ordena una lista sin vaciarla

Con `sort lista.txt > lista.txt`, la terminal vacía el archivo antes de que `sort` lo lea. Con `sort -o`, primero lee todo y después escribe.

## Los pasos

```bash
cp lista.txt copia.txt
sort -o lista.txt lista.txt
wc -l lista.txt copia.txt
```

Los dos números tienen que ser iguales.

Los contactos de la prueba son inventados.

## `preparar.sh`

```bash
nombres=(Vega Soto Paz Ruiz Luna Gil Mora Rey Díaz Cruz)
for i in $(seq 200); do
  printf '%s-%03d 555-0%03d\n' "${nombres[i % 10]}" "$i" "$i"
done > lista.txt
```

## `mal.sh`

```bash
sort lista.txt > lista.txt
```

## `bien.sh`

```bash
sort -o lista.txt lista.txt
```

## Repite la prueba

Hazlo en una carpeta nueva: `preparar.sh` reemplaza `lista.txt`.

```bash
bash preparar.sh
head -4 lista.txt
wc -l < lista.txt
bash mal.sh
wc -l < lista.txt
bash preparar.sh
bash bien.sh
head -3 lista.txt
wc -l < lista.txt
```

Con `mal.sh` quedan 0 líneas. Con `bien.sh` quedan las 200, en orden.

## Límites

- Si ya se vació, `sort` no puede recuperarla. Busca una copia de seguridad.
- Con `grep`, `cut` o `sed` y `>` hacia el mismo archivo pasa lo mismo. Escribe en otro archivo y después cambia el nombre: `grep algo lista.txt > nueva.txt && mv nueva.txt lista.txt`.
- `set -o noclobber` hace que bash se niegue a pisar un archivo con `>`.

Fuentes: estándar POSIX de `sort` (pubs.opengroup.org) y manual de bash.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
