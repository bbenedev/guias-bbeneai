const pedir = require('./invitados');

Promise.all(pedir())
  .then(r => console.log(r))
  .catch(e => {
    console.log(e.message);
  });
