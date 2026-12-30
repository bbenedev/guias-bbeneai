#!/bin/bash
# Arma una carpeta de prueba con una semana de trabajo.
git init -q -b main tesis; cd tesis
git config user.name Demo; git config user.email demo@example.com
for d in inicio lunes martes miercoles jueves viernes; do
  echo "avance del $d" >> tesis.txt
  git add tesis.txt; git commit -q -m "$d"
done
