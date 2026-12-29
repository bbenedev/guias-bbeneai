# DESVIO — redirección 301 y 302, con código

Necesitas Node.js y curl. Guarda cada archivo en la misma carpeta.

## 1. `servidor.js`
```js
const http = require('http');
const rutas = { '/vieja': [301, '/nueva'], '/oferta': [302, '/navidad'] };
http.createServer((q, r) => {
  const [codigo, destino] = rutas[q.url] || [200];
  r.writeHead(codigo, destino ? { Location: destino } : {});
  r.end(codigo === 200 ? 'pagina ' + q.url + '\n' : '');
}).listen(8068);
```

## 2. `prender.sh`
```bash
#!/bin/bash
(node servidor.js >/dev/null 2>&1 & echo $! > pid.txt); sleep 1; echo listo
```

## 3. `apagar.sh`
```bash
#!/bin/bash
kill $(cat pid.txt); echo apagado
```

Dales permiso: `chmod +x prender.sh apagar.sh`

## Córrelos
```bash
./prender.sh
curl -sI localhost:8068/vieja | head -2
curl -sI localhost:8068/oferta | head -2
curl -sL localhost:8068/vieja
curl -sL localhost:8068/oferta
sed -n 2p servidor.js | cut -c17-41
./apagar.sh
```

## Qué vas a ver
- `/vieja` responde 301 y manda a `/nueva`. `/oferta` responde 302 y manda a `/navidad`.
- Con `-L`, curl sigue la dirección y muestra la página final.
- El 301 se puede guardar: el navegador puede recordar el destino y no volver a preguntar.

## ¿Cuál elijo?
- Cambiaste el nombre de una página o del sitio: 301.
- Una oferta, un mantenimiento, una prueba: 302.
- ¿Dudas del destino? Prueba primero con 302 y pasa a 301 cuando esté bien.
- Para formularios que envían datos, mira también 307 y 308: conservan el método.

## Si un 301 quedó mal
Corrige el servidor y borra los datos guardados del sitio en el navegador. A otras personas les puede seguir pasando hasta que se les venza lo guardado.

Fuente: RFC 9110 (HTTP).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
