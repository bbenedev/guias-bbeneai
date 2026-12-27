# Bomba zip: cómo reconocerla y frenarla

Un archivo muy repetitivo se comprime muchísimo: en la prueba, 1 GB de ceros quedó en 1018 KB.

## Mira antes de abrir
```bash
unzip -l archivo.zip
```
La columna Length dice cuánto ocupará. Ese número lo escribió quien armó el zip y puede ser falso.

## Pon un tope real
```bash
( ulimit -f 102400; unzip archivo.zip -d salida )
```
Corta cualquier archivo que pase de 100 MB. Los paréntesis hacen que el límite no quede puesto en tu terminal.

## En Python: cuenta mientras escribes
```python
import zipfile
MAX_BYTES, MAX_ARCHIVOS = 100 * 1024**2, 1000
def revisar(ruta):
    total = 0
    with zipfile.ZipFile(ruta) as z:
        if len(z.infolist()) > MAX_ARCHIVOS:
            raise ValueError("demasiados archivos")
        for info in z.infolist():
            if info.filename.lower().endswith(".zip"):
                raise ValueError("zip anidado")
            with z.open(info) as f:
                while bloque := f.read(65536):
                    total += len(bloque)
                    if total > MAX_BYTES:
                        raise ValueError("demasiado grande")
    return total
```

## Haz la prueba en tu compu
Necesitas 1 GB libre.
```bash
truncate -s 1G ceros.bin
zip bomba.zip ceros.bin
ls -lh
```
Úsalo solo contra tus propias apps.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
