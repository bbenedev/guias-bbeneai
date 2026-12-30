const pedir = require('./invitados');
const ver = r => console.log(r.value ?? r.reason.message);

Promise.allSettled(pedir())
  .then(r => r.forEach(ver));
