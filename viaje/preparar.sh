# Crea 200 fotos de prueba y una copia que se cortó en la 120
rm -rf fotos disco; mkdir fotos disco
for i in $(seq -w 200); do head -c 50000 /dev/urandom > fotos/foto-$i.jpg; done
for i in $(seq -w 120); do cp -p fotos/foto-$i.jpg disco/; done
head -c 20000 fotos/foto-121.jpg > disco/foto-121.jpg
