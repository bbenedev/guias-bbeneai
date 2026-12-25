# ESCANEA — lee un QR antes de abrirlo

Un QR suele guardar una dirección. Puedes leerla sin entrar.

## Con el celular

1. Apunta con la cámara y **no toques** el aviso todavía.
2. Lee el dominio. Si aparece cortado, mantén el dedo sobre el enlace para verlo completo.
3. Si no es el del negocio, cierra.

## En la computadora, con una foto

Guarda esto como `leer_qr.py`:

```python
"""Muestra el texto de un QR sin abrirlo."""
import sys
import cv2

if len(sys.argv) != 2:
    sys.exit("Uso: python3 leer_qr.py foto.png")
imagen = cv2.imread(sys.argv[1])
if imagen is None:
    sys.exit("No pude abrir la imagen")
texto, _, _ = cv2.QRCodeDetector().detectAndDecode(imagen)
print(texto or "No encontré un QR legible")
```

```bash
python3 -m venv .venv
.venv/bin/pip install opencv-python-headless
.venv/bin/python leer_qr.py foto.png
```

En Windows usa `.venv\Scripts\pip` y `.venv\Scripts\python`.

## Señales de un QR trampa

- Está pegado encima de otro o el papel no coincide con el cartel.
- El dominio no tiene relación con el lugar.
- Apenas abre te pide una clave, un pago o instalar una app.

Si dudas, pide el menú en papel o el dato al personal, y avisa que hay una pegatina.

## Límite

Leer la dirección no dice si el sitio es seguro: solo te deja decidir antes de entrar.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
