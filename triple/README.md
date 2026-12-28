# TRIPLE — `==` y `===` en JavaScript, con código

Necesitas Node. Guarda cada archivo en la misma carpeta.

## 1. `stock.js`
```javascript
const stock = 0;
if (stock == '') console.log('==  falta');
if (stock === '') console.log('=== falta');
else console.log('=== quedan', stock);
```

## 2. `iguales.js`
```javascript
console.log(0 == '');
console.log(0 === '');
```

## 3. `raro.js`
```javascript
console.log("'0' == 0  ", '0' == 0);
console.log("0 == ''   ", 0 == '');
console.log("'0' == '' ", '0' == '');
```

## 4. `convertir.js`
```javascript
const texto = '0';
console.log(texto === 0);
console.log(Number(texto) === 0);
```

## 5. `nulo.js`
```javascript
let valor;
console.log(valor == null);
console.log(valor === null);
```

## Córrelos
```bash
cat stock.js
node stock.js
cat iguales.js
node iguales.js
node raro.js
cat convertir.js
node convertir.js
cat nulo.js
node nulo.js
```

## Qué vas a ver
- Con `==`, el texto vacío se convierte en 0. Por eso un stock de 0 parece un dato que falta.
- Con `===` no hay conversión: si el tipo es distinto, da `false`.
- `==` se contradice: `'0' == 0` y `0 == ''` dan `true`, pero `'0' == ''` da `false`.

## ¿Cuál elijo?
- Casi siempre, `===`.
- Si necesitas convertir, hazlo a la vista: `Number(texto) === 0`.
- El caso útil de `==`: `valor == null` es verdadero si el valor es `null` o `undefined`, y con nada más.

Fuentes: developer.mozilla.org (Equality y Strict equality).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
