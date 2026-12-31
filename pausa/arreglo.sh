cd tienda || exit 1
git stash -u -q
sed -i 's/100/10/' precio.py
git commit -qam "Arreglo del precio"
