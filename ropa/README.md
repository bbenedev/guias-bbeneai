# ROPA — fotos que no se deforman en tu página

Guarda una foto tuya como `ropa.png` en la misma carpeta que estos archivos. Ábrelos en el navegador.

## 1. `mal.html`
```html
<style>
img {
  width: 100%;
  height: 480px;
}
</style>
<img src="ropa.png">
```

## 2. `cover.html`
```html
<style>
img {
  width: 100%;
  height: 480px;
  object-fit: cover;
}
</style>
<img src="ropa.png">
```

## 3. `contain.html`
```html
<style>
img {
  width: 100%;
  height: 480px;
  object-fit: contain;
}
</style>
<img src="ropa.png">
```

## Mira los archivos
```bash
cat mal.html
cat cover.html
cat contain.html
```

## Qué vas a ver
- `mal.html`: con ancho y alto fijos, la foto se estira.
- `cover.html`: llena el espacio sin deformarse, y recorta lo que sobra.
- `contain.html`: se ve entera, con espacio libre alrededor.

## ¿Cuál elijo?
- Vitrina con todas las fotos del mismo tamaño: `object-fit: cover`.
- La prenda tiene que verse completa: `object-fit: contain`.
- ¿`cover` te corta el cuello? Elige qué parte se ve: `object-position: top`.

Fuente: developer.mozilla.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
