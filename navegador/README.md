# NAVEGADOR — Cookie, localStorage y sessionStorage: la prueba

## La diferencia
| | ¿Viaja al servidor? | ¿Cuánto dura? | ¿Pestaña nueva? |
|---|---|---|---|
| Cookie | Sí, sola en cada petición que corresponde | Hasta `Expires` o `Max-Age` | Sí |
| localStorage | No | Sin vencimiento | Sí, en el mismo sitio |
| sessionStorage | No | Mientras viva la pestaña | No: empieza vacío |

## Pruébalo
1. Guarda la página de abajo como `index.html` en una carpeta vacía.
2. En esa carpeta corre:
```bash
python3 -m http.server 8765 --bind 127.0.0.1
```
3. Abre `http://127.0.0.1:8765/` y guarda un valor en los tres.
4. Recarga: siguen los tres. Abre la misma dirección en una pestaña nueva: sessionStorage está vacío.
5. Míralos con F12: en Chrome, pestaña **Application**; en Firefox, **Storage**.

```html
<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Corto 34 — Cookies vs localStorage vs sessionStorage</title>
<style>
  body { font-family: system-ui, sans-serif; margin: 2rem; max-width: 720px; line-height: 1.45; }
  code, output { background: #f3f3f3; padding: .1rem .35rem; border-radius: 4px; word-break: break-all; }
  table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
  th, td { border: 1px solid #999; padding: .5rem; text-align: left; vertical-align: top; }
  button { margin-right: .5rem; padding: .5rem 1rem; }
  input { padding: .5rem; width: 60%; }
</style>
</head>
<body>
<h1>Cookies vs localStorage vs sessionStorage</h1>
<p>Mismo valor, clave <code>demo34</code>, guardado en los tres. Después míralo en las herramientas de desarrollo.</p>

<label for="valor">Valor a guardar:</label>
<input id="valor" value="hola-demo-34">
<p>
  <button id="guardar" type="button">Guardar en los tres</button>
  <button id="limpiar" type="button">Limpiar los tres</button>
</p>

<table>
  <thead>
    <tr><th>Mecanismo</th><th>Valor actual</th><th>Cómo se lee en consola</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>Cookie</td>
      <td><output id="salida-cookie">(vacío)</output></td>
      <td><code>document.cookie</code></td>
    </tr>
    <tr>
      <td>localStorage</td>
      <td><output id="salida-local">(vacío)</output></td>
      <td><code>localStorage.getItem('demo34')</code></td>
    </tr>
    <tr>
      <td>sessionStorage</td>
      <td><output id="salida-sesion">(vacío)</output></td>
      <td><code>sessionStorage.getItem('demo34')</code></td>
    </tr>
  </tbody>
</table>

<p>Recarga la página en esta pestaña: el valor sigue. Abre una pestaña nueva (sin duplicar) y carga esta misma dirección: <code>sessionStorage</code> vuelve vacío; la cookie y localStorage siguen (la cookie vence a la hora en esta demo). Si el navegador restaura una pestaña cerrada, la sesión puede volver.</p>

<script>
const CLAVE = 'demo34';

function leerCookie() {
  const partes = document.cookie ? document.cookie.split('; ') : [];
  for (const parte of partes) {
    const i = parte.indexOf('=');
    if (i > 0 && parte.slice(0, i) === CLAVE) {
      return decodeURIComponent(parte.slice(i + 1));
    }
  }
  return null;
}

function mostrar() {
  document.getElementById('salida-cookie').textContent =
    leerCookie() ?? '(vacío)';
  document.getElementById('salida-local').textContent =
    localStorage.getItem(CLAVE) ?? '(vacío)';
  document.getElementById('salida-sesion').textContent =
    sessionStorage.getItem(CLAVE) ?? '(vacío)';
}

document.getElementById('guardar').addEventListener('click', () => {
  const valor = document.getElementById('valor').value;
  localStorage.setItem(CLAVE, valor);
  sessionStorage.setItem(CLAVE, valor);
  // Sin Secure: esta demo corre por http://127.0.0.1. En producción va con Secure + HttpOnly desde el servidor.
  document.cookie = CLAVE + '=' + encodeURIComponent(valor) +
    '; max-age=3600; path=/; SameSite=Lax';
  mostrar();
});

document.getElementById('limpiar').addEventListener('click', () => {
  localStorage.removeItem(CLAVE);
  sessionStorage.removeItem(CLAVE);
  document.cookie = CLAVE + '=; max-age=0; path=/; SameSite=Lax';
  mostrar();
});

mostrar();
</script>
</body>
</html>
```

## La cookie que viaja sola · `servidor_cookie.py`
La página de arriba crea su cookie con JavaScript. En el video hay otra prueba, donde la cookie la crea el servidor. Guarda este archivo y déjalo corriendo con `python3 servidor_cookie.py`:
```python
"""Servidor mínimo: la primera vez manda una cookie; después muestra la que el cliente devolvió. Solo biblioteca estándar."""
from http.server import BaseHTTPRequestHandler, HTTPServer
class S(BaseHTTPRequestHandler):
    def do_GET(self):
        c = self.headers.get("Cookie")
        cuerpo = f"el servidor recibió: {c or 'nada'}\n".encode()
        self.send_response(200)
        if not c: self.send_header("Set-Cookie", "sesion=abc123; Max-Age=3600; HttpOnly")
        self.send_header("Content-Length", str(len(cuerpo))); self.end_headers(); self.wfile.write(cuerpo)
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 8034), S).serve_forever()
```
En otra terminal:
```bash
curl -si http://127.0.0.1:8034/ | grep -i set-cookie
curl -s -c galletas.txt http://127.0.0.1:8034/
curl -s -b galletas.txt http://127.0.0.1:8034/
```
La primera visita responde «nada» y deja la cookie en `galletas.txt`. En la segunda, el servidor recibe `sesion=abc123`.

En el video también se buscan dos partes de `index.html`: dónde se guarda el texto y cuánto dura la cookie, en segundos.
```bash
grep -o '[a-z]*Storage.setItem([A-Z]*, [a-z]*)' index.html
grep -o 'max-age=3600' index.html
```

## ¿Cuál uso?
- **Cookie**: cuando el servidor debe reconocerte, como en una sesión. Créala desde el servidor con `HttpOnly`, `Secure` y `SameSite`.
- **localStorage**: preferencias, como el tema.
- **sessionStorage**: un borrador temporal de esa pestaña.
- Ni contraseñas ni claves en localStorage o sessionStorage: cualquier script de la página puede leerlos.

Fuentes: developer.mozilla.org (Cookies, Web Storage API).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
