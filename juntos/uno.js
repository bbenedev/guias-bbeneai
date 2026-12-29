const { pedir } = require('./lib');
(async () => {
  console.time('de a uno');
  await pedir('perfil');
  await pedir('fotos');
  await pedir('mensajes');
  console.timeEnd('de a uno');
})();
