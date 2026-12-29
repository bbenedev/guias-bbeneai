const http = require('http');
const rutas = { '/vieja': [301, '/nueva'], '/oferta': [302, '/navidad'] };
http.createServer((q, r) => {
  const [codigo, destino] = rutas[q.url] || [200];
  r.writeHead(codigo, destino ? { Location: destino } : {});
  r.end(codigo === 200 ? 'pagina ' + q.url + '\n' : '');
}).listen(8068);
