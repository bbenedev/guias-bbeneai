exports.pedir = (n) => new Promise((ok) => setTimeout(() => ok(n), 1000));
exports.falla = () => Promise.reject(new Error('sin conexión'));
