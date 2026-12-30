#!/bin/bash
# Arma una tienda de prueba con tres personas y tres cambios.
git init -q -b main tienda; cd tienda
guardar() { # quién, fecha, mensaje
  export GIT_AUTHOR_DATE="$2T12:00:00" GIT_COMMITTER_DATE="$2T12:00:00"
  git add .
  git -c user.name="$1" -c user.email=demo@example.com commit -q -m "$3"
}
printf 'envio = 500\ndescuento = 10\niva = 21\n' > precios.py
guardar Ana 2027-01-04 'Primeros precios'
sed -i 's/500/600/' precios.py
guardar Sofia 2027-01-05 'Sube el envio'
sed -i 's/descuento = 10/descuento = 100/' precios.py
guardar Luis 2027-01-07 'Arreglos varios'
