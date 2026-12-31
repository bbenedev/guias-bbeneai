rm -rf tienda && git init -q -b main tienda && cd tienda || exit 1
git config user.name Demo; git config user.email demo@example.com
echo "precio = 100" > precio.py; echo "menu = 1" > menu.py
git add . && git commit -qm "Tienda lista"
echo "menu = a medias" > menu.py; echo "ideas" > nuevo.py
