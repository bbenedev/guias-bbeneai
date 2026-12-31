# PAUSA — guarda lo que está a medias y arregla lo urgente

`git stash -u` aparta tus cambios sin terminar, incluidos los archivos nuevos. Arreglas, guardas solo el arreglo y después recuperas lo tuyo.

## Los pasos

```bash
git stash -u
# corrige el archivo y guarda el arreglo
git commit -am "Arreglo del precio"
git stash pop
```

Sin `-u`, los archivos que Git todavía no conoce quedan afuera.

## `preparar.sh`

```bash
rm -rf tienda && git init -q -b main tienda && cd tienda || exit 1
git config user.name Demo; git config user.email demo@example.com
echo "precio = 100" > precio.py; echo "menu = 1" > menu.py
git add . && git commit -qm "Tienda lista"
echo "menu = a medias" > menu.py; echo "ideas" > nuevo.py
```

## `arreglo.sh`

```bash
cd tienda || exit 1
git stash -u -q
sed -i 's/100/10/' precio.py
git commit -qam "Arreglo del precio"
```

## Repite la prueba

En una carpeta nueva: `preparar.sh` borra y vuelve a crear la carpeta `tienda`.

```bash
bash preparar.sh
git -C tienda status -s
bash arreglo.sh
git -C tienda show --name-only --format=%s
git -C tienda stash pop
git -C tienda status -s
```

En Mac, cambia `sed -i` por `sed -i ''`.

## Límites

- Si el arreglo tocó las mismas líneas, `pop` puede dar conflicto. Lo guardado no se pierde: resuelve el conflicto y después borra la entrada con `git stash drop`.
- Mira lo que tienes apartado con `git stash list`. No lo uses como copia de seguridad.
- Para algo de varios días, crea una rama.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
