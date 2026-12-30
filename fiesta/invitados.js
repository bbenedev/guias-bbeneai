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
