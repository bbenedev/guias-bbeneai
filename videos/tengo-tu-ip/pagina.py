"""Una página que te muestra lo que recibió de ti. Solo escucha en tu computadora."""

import json
from datetime import datetime, timezone
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from uuid import uuid4

REGISTRO = Path(__file__).parent / "registros" / "accesos.jsonl"

HTML = """<!doctype html><html lang="es"><meta charset="utf-8">
<title>Lo que sé de ti</title>
<style>body{font:26px/1.6 sans-serif;max-width:900px;margin:60px auto}
b{display:inline-block;width:260px}</style>
<h1>Lo que me llegó con tu visita</h1>%s
<h2>Lo que además puede leer el navegador</h2><div id="js"></div>
<script>
const d = {
  "Zona horaria": Intl.DateTimeFormat().resolvedOptions().timeZone,
  "Pantalla": screen.width + " x " + screen.height,
  "Idiomas": navigator.languages.join(", ")
};
for (const k in d) {
  const p = document.createElement("p");
  p.innerHTML = "<b></b><span></span>";
  p.children[0].textContent = k;
  p.children[1].textContent = d[k];
  document.getElementById("js").append(p);
}
</script></html>"""


def guardar(dato):
    REGISTRO.parent.mkdir(exist_ok=True)
    with REGISTRO.open("a", encoding="utf-8") as f:
        f.write(json.dumps(dato, ensure_ascii=False) + "\n")


class Pagina(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/favicon.ico":  # el icono lo pide solo el navegador
            self.send_error(404)
            return
        galleta = self.headers.get("Cookie", "").removeprefix("visitante=")
        dato = {
            "hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "ip": self.client_address[0],
            "puerto": self.client_address[1],
            "pagina": self.path,
            "navegador": self.headers.get("User-Agent", ""),
            "idioma": self.headers.get("Accept-Language", ""),
            "visitante": galleta or uuid4().hex[:8],
            "reenviado_por": self.headers.get("X-Forwarded-For", ""),
        }
        guardar(dato)
        filas = "".join(
            f"<p><b>{escape(k)}</b>{escape(str(v)) or '(nada)'}</p>"
            for k, v in dato.items()
        )
        cuerpo = (HTML % filas).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Set-Cookie", f"visitante={dato['visitante']}; HttpOnly")
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, *args):
        pass  # ya guardamos nuestro propio registro


def servidor(puerto=8000):
    # 127.0.0.1 = solo esta computadora. Nadie de tu red puede entrar.
    return ThreadingHTTPServer(("127.0.0.1", puerto), Pagina)


if __name__ == "__main__":
    print("Abre http://127.0.0.1:8000  (Ctrl+C para cerrar)")
    try:
        servidor().serve_forever()
    except KeyboardInterrupt:
        print("\nCerrado")
