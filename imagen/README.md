# IMAGEN — PNG o JPG, con código

Necesitas Python 3 y Pillow (`pip install pillow`). Guarda cada archivo en la misma carpeta y agrega una foto tuya con el nombre `foto-original.jpg`.

## 1. `dibujo.py`
```python
from PIL import Image, ImageDraw, ImageFont
im = Image.new('RGB', (900, 500), 'white')
d = ImageDraw.Draw(im); d.fontmode = '1'
d.text((60, 90), 'HOLA', 'red', ImageFont.load_default(300))
im.save('hola.png')
im.save('hola.jpg', quality=40)
```

## 2. `colores.py`
```python
from PIL import Image
for f in ('hola.png', 'hola.jpg'):
    im = Image.open(f).convert('RGB')
    print(f, len(im.getcolors(10**6)))
```

## 3. `pesos.py`
```python
import os
for f in ('hola.png', 'hola.jpg'):
    print(f, os.path.getsize(f) // 1000, 'KB')
```

## 4. `foto.py`
```python
import os
from PIL import Image
im = Image.open('foto-original.jpg').convert('RGB')
im.save('foto.png'); im.save('foto.jpg', quality=80)
for f in ('foto.png', 'foto.jpg'):
    print(f, os.path.getsize(f) // 1000, 'KB')
```

## 5. `volver.py`
```python
from PIL import Image
Image.open('hola.jpg').save('vuelta.png')
im = Image.open('vuelta.png').convert('RGB')
print('vuelta.png', len(im.getcolors(10**6)))
```

## Córrelos
```bash
python3 dibujo.py
python3 colores.py
sed -n 4,6p dibujo.py
python3 pesos.py
sed -n 4p foto.py
python3 foto.py
sed -n 2p volver.py
python3 volver.py
```

## Qué vas a ver
- El PNG guarda los 2 colores del dibujo. El JPG inventa miles alrededor de las letras.
- En ese dibujo, el JPG además pesa más.
- Con una foto es al revés: el JPG pesa mucho menos. Tus números van a cambiar según la foto.
- Pasar el JPG a PNG no recupera nada: las manchas siguen ahí.

## ¿Cuál elijo?
- Captura de pantalla, logo, dibujo o texto: PNG.
- Foto: JPG.
- ¿Vas a editar varias veces? Guarda el original y exporta el JPG al final.

Fuentes: developer.mozilla.org, w3.org y jpeg.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
