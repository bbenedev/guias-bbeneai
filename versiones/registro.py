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
