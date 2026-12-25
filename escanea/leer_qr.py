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
