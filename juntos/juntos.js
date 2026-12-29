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
