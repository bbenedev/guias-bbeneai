# PUERTA — 127.0.0.1 y 0.0.0.0, con comandos

Necesitas Linux con Python 3 y curl. Hazlo en una carpeta nueva y en una red de confianza.

## 1. Prepara la página
```bash
mkdir -p sitio
echo 'Hola desde mi página' > sitio/index.html
```

## 2. `probar.sh`
```bash
#!/bin/bash
# uso: ./probar.sh PUERTO  (entra por la IP de la red, como lo haría el celular)
IP=$(hostname -I | cut -d' ' -f1)
curl -s http://$IP:$1 || echo rechazada
```

## 3. Dos servidores, dos direcciones
```bash
chmod +x probar.sh
python3 -m http.server 8011 --bind 127.0.0.1 --directory sitio >/dev/null 2>&1 &
A=$!
python3 -m http.server 8012 --bind 0.0.0.0 --directory sitio >/dev/null 2>&1 &
B=$!
sleep 1
```

## 4. Pruébalos
```bash
curl -s http://127.0.0.1:8011
./probar.sh 8011
curl -s http://127.0.0.1:8012
./probar.sh 8012
tail -2 probar.sh
ss -ltnH 'sport = :8011' | awk '{print $4}'
ss -ltnH 'sport = :8012' | awk '{print $4}'
```

## 5. Apágalos (en la misma terminal)
```bash
kill $A $B
```

## Desde el celular
Con el segundo servidor encendido y el celular en el mismo wifi, abre `http://LA-IP-DE-TU-EQUIPO:8012`. La IP te la da `hostname -I`. Si no abre, puede ser el firewall de tu equipo o que el wifi separe los dispositivos.

## ¿Cuál elijo?
- Algo que solo usas tú, como una base de datos de prueba: `127.0.0.1`.
- Una página que quieres ver en el celular: `0.0.0.0`, y la apagas al terminar.
- En un wifi público, no uses `0.0.0.0`: cualquiera conectado puede intentar entrar.

Fuentes: docs.python.org (http.server) y manual ip(7) de Linux.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
