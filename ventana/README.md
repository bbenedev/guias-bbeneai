# VENTANA — que tu tarea siga cuando cierras la ventana

## La forma corta
```bash
nohup ./copia.sh &
```
Lo que el programa escribe en pantalla queda en `nohup.out`.

## Pruébalo
Necesitas Linux, bash y Python 3. Guarda cada archivo en la misma carpeta. La copia es simulada: escribe una línea por foto. `ventana.py` abre una terminal, escribe la orden y la cierra, para que no tengas que hacerlo a mano.

## 1. `copia.sh`
```bash
#!/bin/bash
for i in 1 2 3 4 5 6; do
  echo "foto $i" >> avance.txt
  sleep 0.5
done
echo "TERMINADO" >> avance.txt
```

## 2. `mal.sh`
```bash
./copia.sh &
```

## 3. `bien.sh`
```bash
nohup ./copia.sh &
```

## 4. `ventana.py`
```python
# Abre una terminal, escribe la orden y cierra la ventana.
import os, pty, sys, time
pid, ventana = pty.fork()
if pid == 0:
    os.execvp("bash", ["bash", "--norc", "-i"])
time.sleep(0.5)
os.write(ventana, (sys.argv[1] + "\n").encode())
time.sleep(1.2)
os.close(ventana)
os.waitpid(pid, 0)
print("ventana cerrada")
```

Dale permiso con `chmod +x copia.sh` y corre, en orden:
```bash
cat copia.sh
cat mal.sh
cat bien.sh
python3 ventana.py './copia.sh &'
sleep 4; cat avance.txt
rm avance.txt
python3 ventana.py 'nohup ./copia.sh &'
sleep 4; cat avance.txt
```

## Qué vas a ver
- Con `&`, la copia se corta al cerrar la ventana.
- Con `nohup`, llega a la foto 6 y escribe TERMINADO.

## Límites
- Si apagas o suspendes la computadora, la tarea se detiene igual.
- Si cierras la sesión, algunos sistemas también detienen tus programas.
- ¿Quieres volver a ver la tarea en pantalla? Mira `tmux`.

## ¿Cuál uso?
- Algo rápido, con la ventana abierta: `&`.
- Algo largo: `nohup … &`.

Fuentes: manual de nohup (manpages.debian.org) y manual de bash, sección SIGNALS.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
