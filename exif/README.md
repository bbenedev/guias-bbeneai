# EXIF — quita la ubicación de tus fotos antes de compartirlas

Las fotos del celular pueden guardar las coordenadas de donde las sacaste. Si envías el archivo original, quien lo recibe puede leerlas.

## Míralo

- **iPhone:** abre la foto y desliza hacia arriba. Si hay un mapa, tiene ubicación.
- **Android:** abre la foto en Google Fotos y desliza hacia arriba.
- **Windows:** clic derecho → Propiedades → Detalles → GPS.
- **Con exiftool:** `exiftool -gps:all foto.jpg`

## Quítala

- **iPhone:** al compartir, toca Opciones y apaga Ubicación.
- **Windows:** clic derecho → Propiedades → Detalles → «Quitar propiedades e información personal».
- **Con exiftool:** borra solo la ubicación y guarda el original con el sufijo `_original`:

```bash
exiftool -gps:all= foto.jpg
```

Una captura de pantalla de la foto tampoco lleva la ubicación original.

## Que no se guarde más

- **iPhone:** Configuración → Privacidad y seguridad → Localización → Cámara → Nunca.
- **Android:** ajustes de la app Cámara → apaga la etiqueta de ubicación.

## Al enviarla

Muchas aplicaciones quitan estos datos cuando envías la imagen como foto. Si la envías como archivo o documento, viaja intacta. Compruébalo antes con una foto de prueba.

Y recuerda que la imagen misma también puede mostrar el lugar: un cartel, una fachada o la vista de la ventana.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
