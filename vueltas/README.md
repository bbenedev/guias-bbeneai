# VUELTAS — var, let y const en JavaScript, con código

Necesitas Node. Guarda cada archivo en la misma carpeta.

## 1. `var.js`
```javascript
for (var i = 1; i <= 3; i++) {
  setTimeout(() => console.log('aviso', i));
}
```

## 2. `let.js`
```javascript
for (let i = 1; i <= 3; i++) {
  setTimeout(() => console.log('aviso', i));
}
```

## 3. `fuera.js`
```javascript
if (true) { var a = 'sigo'; let b = 'yo no'; }
console.log('var:', a);
console.log('let:', typeof b);
```

## 4. `const.js`
```javascript
const precio = 10;
try { precio = 20; }
catch (e) { console.log(e.name); }
```

## Córrelos
```bash
cat var.js
node var.js
cat let.js
node let.js
head -1 fuera.js
node fuera.js
cat const.js
node const.js
```

## Qué vas a ver
- Con `var`, los tres avisos comparten la misma `i`. Cuando salen, el `for` ya terminó y vale 4.
- Con `let`, cada vuelta tiene su propia `i`: 1, 2 y 3.
- `var` sigue existiendo fuera de las llaves de un `if`. `let` no.
- `const` no deja asignar otro valor: da `TypeError`.

## ¿Cuál elijo?
- Algo que cambia, como un contador: `let`.
- Algo que no se vuelve a asignar: `const`.
- `var`: la vas a ver en código viejo. En código nuevo, evítala.

Con `const`, un objeto o una lista sí se pueden modificar por dentro: lo que no cambia es a qué apunta el nombre.

Fuentes: developer.mozilla.org (let y const).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
