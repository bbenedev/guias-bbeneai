# MASIVO — escribir a muchos sin mostrar sus correos

## En Gmail, desde la computadora
1. Toca **Redactar**.
2. En **Para**, pon tu propio correo.
3. Toca **Cco**, a la derecha, y pega ahí la lista de clientes.
4. Antes de enviar, revisa que **Para** y **Cc** no tengan a nadie más.

En inglés, el campo se llama **Bcc**.

## Si ya lo mandaste en CC
- Avisa a tus clientes lo que pasó.
- Pídeles que no usen esa lista ni respondan a todos.
- Según tu país, puede haber obligaciones por mostrar datos personales. Consulta las tuyas.

## Pruébalo en tu computadora
Necesitas Python 3 y bash. No sale ningún correo a internet: `buzon.py` recibe los mensajes y guarda lo que le llega a cada persona. Las direcciones son de ejemplo.

## 1. `buzon.py`
```python
"""Servidor de correo de prueba: guarda en recibido/ lo que le llega a cada persona. Uso: python3 buzon.py 2525"""
import os, socketserver, sys
class S(socketserver.StreamRequestHandler):
    def di(self, t): self.wfile.write(t.encode() + b'\r\n')
    def handle(self):
        para = []; self.di('220 prueba')
        while l := self.rfile.readline().decode().strip():
            c = l.upper()
            if c.startswith('RCPT'): para.append(l.split('<')[1].split('@')[0]); self.di('250 ok')
            elif c == 'DATA':
                self.di('354 dale'); m = []
                while (x := self.rfile.readline().decode().rstrip('\r\n')) != '.': m.append(x)
                os.makedirs('recibido', exist_ok=True)
                for p in para: open(f'recibido/{p}.txt', 'w').write('\n'.join(m) + '\n')
                self.di('250 ok')
            elif c == 'QUIT': self.di('221 adios'); return
            else: self.di('250 ok')
socketserver.TCPServer.allow_reuse_address = True
socketserver.TCPServer(('127.0.0.1', int(sys.argv[1])), S).serve_forever()
```

## 2. `cc.py`
```python
import smtplib
from email.message import EmailMessage

tienda = 'tienda@example.com'
clientes = 'ana@example.com, luis@example.com, sofia@example.com'

m = EmailMessage()
m['From'] = tienda
m['To'] = tienda
m['Cc'] = clientes
m['Subject'] = 'Promo'
m.set_content('Hoy 20 % de descuento')

with smtplib.SMTP('127.0.0.1', 2525) as s:
    s.send_message(m)
print('Enviado')
```

## 3. `cco.py`
```python
import smtplib
from email.message import EmailMessage

tienda = 'tienda@example.com'
clientes = 'ana@example.com, luis@example.com, sofia@example.com'

m = EmailMessage()
m['From'] = tienda
m['To'] = tienda
m['Bcc'] = clientes
m['Subject'] = 'Promo'
m.set_content('Hoy 20 % de descuento')

with smtplib.SMTP('127.0.0.1', 2525) as s:
    s.send_message(m)
print('Enviado')
```

Prende el buzón en otra terminal: `python3 buzon.py 2525`

Después corre, en orden:
```bash
grep 'm\[' cc.py
grep 'm\[' cco.py
python3 cc.py
head -4 recibido/ana.txt | fold -s -w 26
python3 cco.py
head -3 recibido/ana.txt
python3 cco.py
ls recibido
```

## Límites
- Los servicios de correo ponen un tope de personas por mensaje. Para listas grandes, usa una herramienta de envíos con opción de darse de baja.
- Quien está en CCO sí ve lo que pusiste en Para y en CC.

## ¿Cuál uso?
- Todos se conocen y tienen que verse: CC.
- Una lista de clientes: CCO.

Fuentes: Ayuda de Gmail y soporte de Outlook.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
