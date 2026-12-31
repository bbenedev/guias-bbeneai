# CENA — que el 5 de marzo no se vuelva 3 de mayo

JavaScript, en Node y en Chrome, lee `05/03/2027` como mes, día y año. Si tú escribiste día, mes y año, separa las partes.

Necesitas Node.js. La reserva es inventada.

## `mal.js`

```js
const texto = "05/03/2027";

const cena = new Date(texto);

console.log(cena.toLocaleDateString("es",
  { day: "numeric", month: "long" }));
```

## `bien.js`

```js
const texto = "05/03/2027";

const [dia, mes, anio] = texto.split("/");
const cena = new Date(anio, mes - 1, dia);

console.log(cena.toLocaleDateString("es",
  { day: "numeric", month: "long" }));
```

## `veinticinco.js`

```js
console.log(String(new Date("25/03/2027")));
```

## `guardar.js`

```js
const [dia, mes, anio] = "05/03/2027".split("/");

console.log(`${anio}-${mes}-${dia}`);
```

## Repite la prueba

```bash
node mal.js
node bien.js
node veinticinco.js
node guardar.js
```

Vas a ver: 3 de mayo, 5 de marzo, `Invalid Date` y `2027-03-05`.

## Límites

- Los meses van de 0 a 11: por eso `mes - 1`.
- El estándar no define cómo leer `05/03/2027`: cada navegador puede hacer otra cosa.
- Para guardar una fecha, usa `2027-03-05`. Pero no la pases sola a `new Date("2027-03-05")` para mostrarla: la toma en hora universal y en América puede salir el día anterior. Separa las partes también ahí.
- `bien.js` no comprueba que la fecha exista: el 31 de febrero pasa a marzo.
- En un formulario, `<input type="date">` evita la duda.

Fuente: developer.mozilla.org, `Date` y `Date.parse()`.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
