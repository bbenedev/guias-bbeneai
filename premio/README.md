# PREMIO — ordena números en JavaScript

Necesitas Node.js. También puedes pegar cada archivo en la consola del navegador.

## 1. `mal.js`
```js
const puntos = [100, 95, 9]
puntos.sort().reverse()
console.log('Gana:', puntos[0])
```

## 2. `orden.js`
```js
const puntos = [100, 95, 9]
console.log(puntos.sort())
```

## 3. `letras.js`
```js
console.log('100' < '9')
console.log(100 < 9)
```

## 4. `bien.js`
```js
const puntos = [100, 95, 9]
puntos.sort((a, b) => b - a)
console.log('Gana:', puntos[0])
```

```bash
node mal.js
node orden.js
node letras.js
node bien.js
```

## Qué vas a ver
- `mal.js`: Gana: 95.
- `orden.js`: 100, 9, 95.
- `letras.js`: `true` con comillas (texto) y `false` sin comillas (números).
- `bien.js`: Gana: 100.

## Para usarlo
- De mayor a menor: `puntos.sort((a, b) => b - a)`
- De menor a mayor: `puntos.sort((a, b) => a - b)`
- Con personas: `jugadores.sort((a, b) => b.puntos - a.puntos)`
- Si solo quieres el mayor: `Math.max(...puntos)`

## Límites
- `sort` cambia la lista original. Si la necesitas igual, usa `toSorted`, en versiones nuevas (Node 20 o más).
- Si los puntos llegan como texto, conviértelos antes con `Number`.
- Decide qué pasa si hay empate.
- Prueba con números de distinto largo: 9, 95 y 100.

Fuente: developer.mozilla.org, Array.prototype.sort. El juego y los puntos son inventados.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
