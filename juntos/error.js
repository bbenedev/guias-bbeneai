const { pedir, falla } = require('./lib');
const lista = () => [pedir('perfil'), falla()];
const aviso = (e) => console.log('all:', e.message);
(async () => {
  await Promise.all(lista()).catch(aviso);
  const r = await Promise.allSettled(lista());
  console.log('allSettled:', r[0].value);
})();
