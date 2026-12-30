#!/bin/bash
# Arma una página de prueba con cien cambios. Uno la rompe.
rm -rf pagina; git init -q -b main pagina; cd pagina
git config gc.auto 0; git config maintenance.auto false
git config user.name Demo; git config user.email demo@example.com
for i in $(seq 1 100); do
  export GIT_AUTHOR_DATE="2027-01-04T12:00:00" GIT_COMMITTER_DATE="2027-01-04T12:00:00"
  echo "Seccion $i" >> texto.txt
  if [ $i -eq 1 ]; then echo 'precio = 8000' > pagina.py; echo 'print("Total: $", precio)' >> pagina.py; fi
  if [ $i -eq 68 ]; then sed -i 's/^precio = /preco = /' pagina.py; fi
  git add .; git commit -q -m "Cambio $i"
done
