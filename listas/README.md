# LISTAS — forEach y map, con código

Necesitas Node.js. Guarda cada archivo en la misma carpeta.

## 1. `foreach.js`
```js
const precios = [10, 20, 30];
const nuevos = precios.forEach((p) => p * 2);
console.log(nuevos);
```

## 2. `map.js`
```js
const precios = [10, 20, 30];
const nuevos = precios.map((p) => p * 2);
console.log(nuevos);
console.log(precios);
```

## 3. `mostrar.js`
```js
const precios = [10, 20, 30];
precios.forEach((p) => console.log('$' + p));
```

## Córrelos
```bash
sed -n 1,2p foreach.js
node foreach.js
sed -n 1,2p map.js
node map.js
sed -n 2p mostrar.js
node mostrar.js
```

## Qué vas a ver
- `forEach` devuelve `undefined`: las cuentas se hicieron, pero nadie las guardó.
- `map` devuelve una lista nueva con los resultados. La original queda igual.

## ¿Cuál elijo?
- Mostrar, guardar o avisar por cada dato: `forEach`.
- Armar una lista nueva a partir de otra: `map`.
- Si usas `map` y no guardas lo que devuelve, cámbialo por `forEach`.

Fuente: developer.mozilla.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
