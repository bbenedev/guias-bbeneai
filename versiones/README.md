# VERSIONES — que funcione igual en la otra computadora

## La forma corta
1. Sube `package-lock.json` con tu código. Ahí está anotada la versión exacta de cada librería.
2. En la otra computadora, corre `npm ci` en vez de `npm install`.

## Pruébalo
Necesitas Node, npm, bash y Python 3. No descarga nada de internet: `registro.py` hace de tienda de librerías en tu computadora, con una librería inventada (`precios`) en dos versiones.

Crea dos carpetas, `tu-pc` y `cliente`. Deja `registro.py` afuera y pon estos tres archivos en las dos:

## 1. `cliente/package.json`
```json
{
  "name": "tienda",
  "dependencies": {
    "precios": "^1.0.0"
  }
}
```

## 2. `cliente/pagina.js`
```js
const { formato } = require('precios');
console.log('Total:', formato(1200));
```

## 3. `cliente/.npmrc`
```ini
registry=http://127.0.0.1:4873
cache=/tmp/cache-tienda
audit=false
fund=false
update-notifier=false
```

`registro.py`
```python
"""Registro de paquetes de prueba, solo en tu computadora. Uso: python3 registro.py 4873"""
import base64, hashlib, io, json, sys, tarfile
from http.server import BaseHTTPRequestHandler, HTTPServer
P = int(sys.argv[1]); U = f'http://127.0.0.1:{P}'
COD = {'1.0.0': "exports.formato = n => '$' + n;\n", '1.1.0': "exports.mostrar = n => '$' + n;\n"}
def paquete(v):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w:gz') as t:
        for n, c in (('package.json', json.dumps({'name': 'precios', 'version': v, 'main': 'index.js'})), ('index.js', COD[v])):
            i = tarfile.TarInfo('package/' + n); i.size = len(c); t.addfile(i, io.BytesIO(c.encode()))
    return b.getvalue()
T = {v: paquete(v) for v in COD}
sri = lambda b: 'sha512-' + base64.b64encode(hashlib.sha512(b).digest()).decode()
class R(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == '/precios':
            c = json.dumps({'name': 'precios', 'dist-tags': {'latest': '1.1.0'}, 'versions': {v: {'name': 'precios', 'version': v, 'dist': {'tarball': f'{U}/{v}.tgz', 'integrity': sri(T[v])}} for v in T}}).encode()
        elif self.path[1:-4] in T: c = T[self.path[1:-4]]
        else: self.send_response(404); self.end_headers(); return
        self.send_response(200); self.send_header('Content-Length', str(len(c))); self.end_headers(); self.wfile.write(c)
HTTPServer(('127.0.0.1', P), R).serve_forever()
```

Prende el registro en otra terminal: `python3 registro.py 4873`

Prepara tu carpeta, como si la hubieras instalado hace un mes:
```bash
cd tu-pc
npm install precios@1.0.0
```
Mira lo que tienes, dentro de `tu-pc`:
```bash
node pagina.js
cat package.json
npm ls | grep precios
ls
grep -A1 '/precios"' package-lock.json
```
Ahora, dentro de `cliente`:
```bash
npm install
npm ls | grep precios
node pagina.js 2>&1 | grep Error | fold -sw 22
rm package-lock.json; ls
npm ci 2>&1 | sed -n 3p | fold -s -w 30
cp ../tu-pc/package-lock.json .
npm ci
node pagina.js
```

## Qué vas a ver
- `^1.0.0` acepta la 1.0.0 y también la 1.1.0.
- Sin el archivo, `npm install` trae la 1.1.0 y la página se rompe.
- Con el archivo, `npm ci` trae la 1.0.0 y funciona.

## Límites
- `npm ci` borra `node_modules` y lo instala de nuevo.
- Si `package.json` y `package-lock.json` no coinciden, da error y no cambia nada.
- `npm install` también respeta el archivo si está y coincide. La diferencia es que `npm ci` nunca lo modifica.
- La versión de Node también puede cambiar el resultado. Anótala en tu README.

## ¿Cuál uso?
- Agregar o actualizar una librería: `npm install`.
- Instalar el proyecto igual en otra computadora: `npm ci`.

Fuente: docs.npmjs.com.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
