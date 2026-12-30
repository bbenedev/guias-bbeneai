# VIAJE — sigue una copia que se cortó

Necesitas `rsync`. En Linux suele venir o se instala con `sudo apt install rsync` (Debian, Ubuntu) o `sudo dnf install rsync` (Fedora). Mac trae una versión propia con opciones parecidas. En Windows, úsalo dentro de WSL.

## Con tus fotos
1. Conecta el disco y mira su ruta. Cambia las dos rutas del ejemplo por las tuyas.
2. Primero ensaya. La `n` hace que solo muestre lo que copiaría:
```bash
rsync -avn /ruta/de/fotos/ /ruta/del/disco/fotos/
```
3. Si la lista está bien, copia:
```bash
rsync -av /ruta/de/fotos/ /ruta/del/disco/fotos/
```
4. Si se corta, corre lo mismo otra vez. Sigue con lo que falta.
5. Para comparar también el contenido, que tarda más:
```bash
rsync -avnc /ruta/de/fotos/ /ruta/del/disco/fotos/
```
Si no aparece ninguna foto en la lista, el contenido es igual.
6. Expulsa el disco, conéctalo de nuevo y abre algunas fotos. No borres las originales hasta tener otra copia en un segundo lugar, como otro disco o la nube.

La barra final de `fotos/` importa: con ella copia lo que hay adentro; sin ella copia la carpeta.

# Repite la prueba del video
Guarda los cuatro archivos en una carpeta nueva. `preparar.sh` borra y vuelve a crear `fotos` y `disco` en esa carpeta: no lo corras donde tengas las tuyas.

## 1. `preparar.sh`
```bash
# Crea 200 fotos de prueba y una copia que se cortó en la 120
rm -rf fotos disco; mkdir fotos disco
for i in $(seq -w 200); do head -c 50000 /dev/urandom > fotos/foto-$i.jpg; done
for i in $(seq -w 120); do cp -p fotos/foto-$i.jpg disco/; done
head -c 20000 fotos/foto-121.jpg > disco/foto-121.jpg
```

## 2. `contar.sh`
```bash
# Cuántas fotos del disco son iguales a las originales
n=0
for f in fotos/*; do
  cmp -s "$f" "disco/${f##*/}" && n=$((n+1))
done
echo "Completas: $n de 200"
```

## 3. `todo.sh`
```bash
# cp vuelve a copiar todo, también lo que ya estaba
cp -rv fotos/. disco/ | grep -c jpg
```

## 4. `sigue.sh`
```bash
# rsync copia solo lo que falta
rsync -av fotos/ disco/ | grep -c jpg
```

```bash
bash preparar.sh
bash contar.sh
stat -c %s fotos/foto-121.jpg disco/foto-121.jpg
bash todo.sh
bash preparar.sh
bash sigue.sh
stat -c %s fotos/foto-121.jpg disco/foto-121.jpg
bash contar.sh
```
En Mac, `stat -c %s` se escribe `stat -f %z`.

El texto del manual que se ve en pantalla sale con:
```bash
man rsync | col -bx | sed -n '/finds files/,/modified/p' | tr -s ' ' | fold -sw 30
```

## Qué vas a ver
- Copia cortada: 120 de 200 completas, y la 121 con 20000 de 50000 bytes.
- `cp` vuelve a pasar las 200. `rsync` pasa 80: las 79 que no estaban y la cortada.
- Al final, 200 de 200 iguales.

## Límites
- `rsync` decide por tamaño y fecha. Un archivo dañado con el mismo tamaño y la misma fecha no lo nota: para eso está `-c`.
- La primera copia tiene que guardar la fecha (`cp -p` o `rsync -a`). Si no, vuelve a pasar las que ya estaban.
- No uses `--delete` si no sabes qué hace: borra del destino lo que no está en el origen.
- Una sola copia no es un respaldo.

Fuentes: manual de rsync y github.com/RsyncProject/rsync. Las fotos de la prueba son archivos inventados.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
