# FIESTA — que una respuesta fallida no borre a las demás

Necesitas Node y bash. Guarda los tres archivos en la misma carpeta. Los invitados son inventados.

## 1. `invitados.js`
```js
const responde = (nombre, ms) => new Promise(ok =>
  setTimeout(() => ok(nombre + ' viene'), ms));

const noContesta = nombre => new Promise((ok, falla) => {
  const e = Error(nombre + ' no contestó');
  setTimeout(falla, 900, e);
});

module.exports = () => [
  responde('Ana', 200),
  responde('Luis', 300),
  noContesta('Sofía'),
  responde('Mateo', 400),
  responde('Vale', 500),
];
```

## 2. `all.js`
```js
const pedir = require('./invitados');

Promise.all(pedir())
  .then(r => console.log(r))
  .catch(e => {
    console.log(e.message);
  });
```

## 3. `settled.js`
```js
const pedir = require('./invitados');
const ver = r => console.log(r.value ?? r.reason.message);

Promise.allSettled(pedir())
  .then(r => r.forEach(ver));
```

Corre, en orden:
```bash
tail -5 all.js
node all.js
tail -2 settled.js
node settled.js
tail -7 invitados.js
grep 900 invitados.js
```

## Qué vas a ver
- Con `Promise.all`, solo el error de Sofía.
- Con `Promise.allSettled`, las cinco respuestas: cuatro vienen y una no contestó.

## Cómo leer cada respuesta
- Salió bien: `status` es `fulfilled` y el dato está en `value`.
- Falló: `status` es `rejected` y el motivo está en `reason`.

## Límites
- Las dos esperan. Si una respuesta nunca termina, `allSettled` tampoco termina. Por eso `invitados.js` da por perdida a Sofía a los 900 milisegundos.
- `Promise.all` no cancela los otros pedidos: siguen, pero no te llegan sus resultados.

## ¿Cuál uso?
- Necesitas todas para seguir: `Promise.all`.
- Cada respuesta te sirve por separado: `Promise.allSettled`.

Fuente: developer.mozilla.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
