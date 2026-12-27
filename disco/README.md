# Borraste un archivo grande y el disco sigue lleno

**Por qué pasa:** `rm` quita el nombre del archivo. Linux libera el espacio cuando ya no queda ningún nombre y ningún programa lo tiene abierto.

## 1. Confirma el problema
```bash
df -h .        # lo que usa el disco
du -sh .       # lo que se ve en la carpeta
```
Si `df` muestra mucho más de lo que suman las carpetas, puede ser esto.

## 2. Encuentra el archivo
```bash
lsof +L1
```
Usa `sudo lsof +L1` para ver también los programas de otros usuarios. Anota el **PID** y el número de **FD** (si dice `3w`, es el 3).

## 3. Si lo necesitas, rescátalo antes de cerrar la app
```bash
cp /proc/PID/fd/FD rescatado.log
ls -lh rescatado.log
```
Si el disco está lleno, copia a otro disco. Si la app sigue escribiendo, la copia puede quedar incompleta.

## 4. Libera el espacio
Lo normal es reiniciar la app. Si no puedes:
```bash
: > /proc/PID/fd/FD
```
Esto borra el contenido para siempre. Hazlo solo con registros, nunca con una base de datos.

## 5. La próxima vez
```bash
truncate -s 0 registro.log
```
Vacía el archivo sin quitarle el nombre. Funciona bien si la app abre el registro para agregar al final, que es lo habitual. Para que no crezca sin límite, configura `logrotate`.

## Pruébalo tú, sin riesgo
Necesitas 1 GB libre. En una carpeta vacía, crea `app.py`:
```python
import time
registro = open("registro.log", "a")
while True: time.sleep(60)
```
```bash
fallocate -l 1G registro.log
ls -lh registro.log
python3 app.py &
rm registro.log
lsof +L1
```
Para terminar: `kill %1`. El espacio vuelve solo.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
