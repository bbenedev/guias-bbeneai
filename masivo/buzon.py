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
