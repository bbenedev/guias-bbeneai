# APAGAR — Prueba kill y kill -9 con un programa que guarda

En Linux o macOS, con Python 3. Hazlo en una carpeta nueva y vacía.

## 1. Los archivos
`editor.py`:
```python
import signal, sys, time

notas = 'mis notas'          # todavía está solo en memoria

def al_cerrar(senal, marco):
    with open('notas.txt', 'w') as f:
        f.write(notas + '\n')
    sys.exit(0)

signal.signal(signal.SIGTERM, al_cerrar)

while True:
    time.sleep(1)
```
`terco.py`:
```python
import signal, time

# ignora el aviso
signal.signal(signal.SIGTERM, signal.SIG_IGN)

while True:
    time.sleep(1)
```
`atrapar.py`:
```python
import signal

try:
    signal.signal(signal.SIGKILL, print)
except OSError as e:
    print('no se puede:', e.strerror)
```
`abrir.sh`:
```bash
#!/bin/bash
# Abre un programa de fondo y anota su número en pid.txt
rm -f notas.txt
python3 "$1" > /dev/null 2>&1 < /dev/null &
echo $! > pid.txt
sleep 0.5
echo "$1 abierto"
```
`sigue.sh`:
```bash
#!/bin/bash
# Dice si el programa de pid.txt sigue abierto
sleep 0.5
if kill -0 "$(cat pid.txt)" 2> /dev/null; then echo 'sigue abierto'; else echo 'cerrado'; fi
```
Dales permiso:
```bash
chmod +x abrir.sh sigue.sh
```

## 2. Con aviso
```bash
./abrir.sh editor.py
kill $(cat pid.txt); ./sigue.sh
cat notas.txt
```
El programa escuchó el aviso y guardó.

## 3. Sin aviso
```bash
./abrir.sh editor.py
kill -9 $(cat pid.txt); ./sigue.sh
cat notas.txt 2>&1 || true
```
El archivo no existe: no tuvo tiempo de guardar.

## 4. Qué señal manda cada uno
```bash
kill -l 15
kill -l 9
grep SIGTERM editor.py
grep -A 3 'def al_cerrar' editor.py
```

## 5. La señal 9 no se puede atrapar
```bash
head -5 atrapar.py
python3 atrapar.py
```

## 6. El programa que ignora el aviso
```bash
cat terco.py
./abrir.sh terco.py
kill $(cat pid.txt); ./sigue.sh
kill -9 $(cat pid.txt); ./sigue.sh
```

## ¿Cuál elijo?
1. Primero `kill NÚMERO`.
2. Espera unos segundos.
3. Solo si no responde, `kill -9 NÚMERO`. Lo que no estaba guardado se pierde.

Para encontrar el número de un programa: `pgrep -a nombre`. Mira bien cuál es antes de cerrarlo.

Fuentes: man7.org (kill(1), signal(7)).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
