# VOLUMEN — || y ?? en JavaScript, con código

Necesitas Node.js. Guarda cada archivo en la misma carpeta.

## 1. `barras.js`
```js
const volumen = 0;
console.log(volumen || 50);
```

## 2. `preguntas.js`
```js
const volumen = 0;
console.log(volumen ?? 50);
```

## 3. `falta.js`
```js
let volumen;
console.log(volumen ?? 50);
```

## 4. `otros.js`
```js
console.log('' || 'Anonimo');
console.log(false || true);
```

## Córrelos
```bash
cat barras.js
node barras.js
cat preguntas.js
node preguntas.js
cat falta.js
node falta.js
cat otros.js
node otros.js
```

## Qué vas a ver
- `0 || 50` da 50: el cero cuenta como falso.
- `0 ?? 50` da 0: el dato existe, así que se queda.
- Sin ningún valor, `??` sí usa la reserva: 50.
- Con `||` también se reemplazan el texto vacío y `false`.

## ¿Cuál elijo?
- El 0, el texto vacío o `false` son respuestas válidas: `??`.
- Quieres reemplazar cualquier valor vacío o falso: `||`.
- `??` usa la reserva solo con `null` y `undefined`.
- Si los mezclas en la misma línea, pon paréntesis: sin ellos da error.

Fuente: developer.mozilla.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
