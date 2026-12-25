#!/usr/bin/env node
// Mismo programa que mismo_programa.py: contar primos hasta N.
//
// Uso: node mismo_programa.js [N]   (N por defecto: 200000)
// Imprime solo el conteo, para comparar salida y tiempo entre lenguajes.
"use strict";

const limit = process.argv[2] !== undefined ? parseInt(process.argv[2], 10) : 200000;

let count = 0;
for (let n = 2; n <= limit; n++) {
  let prime = true;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      prime = false;
      break;
    }
  }
  if (prime) count++;
}

console.log(count);
