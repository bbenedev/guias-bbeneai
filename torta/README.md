# TORTA — la foto está, y tu página no la encuentra

Para Linux, `Torta.JPG` y `torta.jpg` son dos archivos distintos. Windows, de fábrica, los trata como el mismo.

Necesitas Linux y Python 3. La pastelería es inventada.

## Prepara la prueba

En una carpeta nueva, pon cualquier foto con el nombre `original.jpg` y guarda estos archivos:

## `preparar.sh`

```bash
rm -rf fotos
mkdir fotos
cp original.jpg fotos/Torta.JPG
```

## `index.html`

```html
<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Pastelería Luna</title>
<link rel="stylesheet" href="estilo.css">
<h1>Pastelería Luna</h1>
<img src="fotos/torta.jpg" alt="Torta de cereza">
<p>Torta de cereza</p>
<button>Encargar</button>
```

## `estilo.css`

```css
body { font-family: sans-serif; margin: 24px; background: #fffaf5; color: #3a2320; }
h1 { font-size: 52px; margin: 0 0 20px; }
img { width: 100%; min-height: 340px; background: #f1e4dc; border-radius: 16px; font-size: 30px; }
p { font-size: 40px; font-weight: 700; margin: 18px 0; }
button { font-size: 34px; padding: 14px 34px; border: 0; border-radius: 40px; background: #d62839; color: #fff; }
```

## `pedir.sh`

```bash
curl -s -o /dev/null -w '%{http_code}\n' "localhost:8097/fotos/$1"
```

## `revisar.py`

```python
import re, pathlib
html = open("index.html").read()
for foto in re.findall(r'src="(.+?)"', html):
    nombres = [str(p) for p in pathlib.Path(foto).parent.iterdir()]
    print("BIEN" if foto in nombres else "FALTA", foto)
```

## Repite la prueba

Deja el servidor abierto en otra terminal: `python3 -m http.server 8097 --bind 127.0.0.1`.

```bash
bash preparar.sh
ls fotos
grep -o "src=.*jpg.." index.html
bash pedir.sh torta.jpg
python3 revisar.py
mv fotos/Torta.JPG fotos/torta.jpg
ls fotos
bash pedir.sh torta.jpg
```

Primero responde 404. Después de cambiar el nombre, 200.

La terminación también cuenta:

```bash
bash preparar.sh
mv fotos/Torta.JPG fotos/torta.JPG
bash pedir.sh torta.jpg
```

Otra vez 404.

## Antes de publicar

- Usa siempre minúsculas, sin espacios ni tildes, en los nombres de archivo.
- Corre `python3 revisar.py`: escribe FALTA si el nombre no es idéntico. Solo mira los `src` de `index.html`.
- Si usas Git en Windows, cambia el nombre con `git mv Torta.JPG torta.jpg`: si no, Git puede no notar el cambio.

## Límites

Un 404 también puede ser una carpeta equivocada o un archivo que no se subió. En Mac, el disco de fábrica tampoco suele distinguir mayúsculas.

Fuente: learn.microsoft.com/es-es/windows/wsl/case-sensitivity.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
