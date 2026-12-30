# APUNTES — agregar a un archivo sin borrar lo que tenía

Necesitas bash, en Linux o Mac. Hazlo en una carpeta de prueba.

## Archivos
`apuntes.txt`
```text
Marzo: celulas
Abril: atomos
Mayo: energia
Junio: fuerzas
Julio: ondas
```

Haz una copia: `cp apuntes.txt copia.txt`

`seguro.sh`
```bash
set -o noclobber
echo 'Agosto: luz' > apuntes.txt
```

Corre, en orden:
```bash
cat apuntes.txt
echo 'Agosto: luz' > apuntes.txt
cat apuntes.txt
cp copia.txt apuntes.txt
echo 'Agosto: luz' >> apuntes.txt
cat apuntes.txt
cat seguro.sh
cp copia.txt apuntes.txt
bash seguro.sh 2>&1 | cut -d: -f3- | fold -sw 20
wc -l < apuntes.txt
```

## Qué vas a ver
- Con `>` queda solo «Agosto: luz».
- Con `>>` siguen los cinco meses, y agosto al final.
- Con `set -o noclobber`, `>` da error si el archivo ya existe. Siguen las 5 líneas.

## Deja el freno puesto
Agrega esta línea a tu `~/.bashrc` o `~/.zshrc` y abre otra terminal:
```bash
set -o noclobber
```
Si un día sí quieres reemplazar el archivo, usa `>|`.

## Límites
- El freno no recupera lo que ya se borró. Para eso necesitas una copia.
- Solo cuida de `>`. Comandos como `cp`, `mv` o `rm` pueden pisar o borrar igual.

## ¿Cuál uso?
- Empezar el archivo de nuevo: `>`.
- Agregar al final: `>>`.

Fuente: norma POSIX, pubs.opengroup.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
