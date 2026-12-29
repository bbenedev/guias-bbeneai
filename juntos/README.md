# JUNTOS — await y Promise.all, con código

Necesitas Node.js. Guarda cada archivo en la misma carpeta.

## 1. `lib.js`
```js
exports.pedir = (n) => new Promise((ok) => setTimeout(() => ok(n), 1000));
exports.falla = () => Promise.reject(new Error('sin conexión'));
```

## 2. `uno.js`
```js
const { pedir } = require('./lib');
(async () => {
  console.time('de a uno');
  await pedir('perfil');
  await pedir('fotos');
  await pedir('mensajes');
  console.timeEnd('de a uno');
})();
```

## 3. `juntos.js`
```js
const { pedir } = require('./lib');
(async () => {
  console.time('juntos');
  await Promise.all([
    pedir('perfil'),
    pedir('fotos'),
    pedir('mensajes'),
  ]);
  console.timeEnd('juntos');
})();
```

## 4. `error.js`
```js
const { pedir, falla } = require('./lib');
const lista = () => [pedir('perfil'), falla()];
const aviso = (e) => console.log('all:', e.message);
(async () => {
  await Promise.all(lista()).catch(aviso);
  const r = await Promise.allSettled(lista());
  console.log('allSettled:', r[0].value);
})();
```

`lib.js` imita un pedido a internet que tarda un segundo.

## Córrelos
```bash
sed -n 4,6p uno.js
node uno.js
sed -n 4,8p juntos.js
node juntos.js
sed -n 5,6p error.js
node error.js
```

## Qué vas a ver
- De a uno: unos 3 segundos. Juntos: alrededor de 1.
- Si un pedido falla, `Promise.all` falla entero.
- `Promise.allSettled` te da el resultado de cada uno, con los que llegaron y los que no.

## ¿Cuál elijo?
- Un pedido necesita la respuesta de otro: `await`, de a uno.
- No dependen entre sí y los necesitas todos: `Promise.all`.
- No dependen entre sí y te sirven los que lleguen: `Promise.allSettled`.

Fuente: developer.mozilla.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
