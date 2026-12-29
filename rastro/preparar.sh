#!/bin/bash
# repo de práctica con un archivo secreto ya guardado en un commit
git init -q -b main . && git config user.name Ana && git config user.email ana@example.com
echo 'CLAVE=de-mentira' > .env; echo "print('hola')" > app.py
git add . && git commit -qm 'primer commit'
