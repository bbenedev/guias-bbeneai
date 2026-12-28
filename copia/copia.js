const notas = [['Ana', 10], ['Leo', 9]];
const suelta = [...notas];
const total = structuredClone(notas);
suelta[0][1] = 1;
console.log('[...notas]:     ', suelta[0][1]);
console.log('original:       ', notas[0][1]);
console.log('structuredClone:', total[0][1]);
