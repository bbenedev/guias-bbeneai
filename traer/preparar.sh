#!/bin/bash
# dos copias del mismo proyecto: la tuya y la de Ana
git init -q --bare -b main central.git
git clone -q central.git ana 2>/dev/null; cd ana
git config user.name Ana; git config user.email ana@example.com
echo 'precio = 10' > app.py; git add .; git commit -qm 'precio'; git push -q
cd ..; git clone -q central.git mio
cd ana; echo 'precio = 99' > app.py; git commit -qam 'sube el precio'; git push -q
