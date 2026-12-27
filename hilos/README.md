# HILOS — Proceso e hilo, probados en tu computadora

Necesitas Python 3 en Linux.

## 1. ¿Quién comparte el número? · `ids.py`
```python
"""Los hilos viven dentro del mismo proceso; un proceso nuevo tiene su propio número (PID)."""
import multiprocessing, os, threading
def quien(n): print(f"  {n}: PID {os.getpid()}", flush=True)
if __name__ == "__main__":
    multiprocessing.set_start_method("fork"); quien("principal")
    for n, tipo in (("hilo", threading.Thread), ("proceso", multiprocessing.Process)): t = tipo(target=quien, args=(n,)); t.start(); t.join()
```
```bash
python3 ids.py
```
Tus números serán otros. Lo que importa: el del hilo es igual al principal y el del proceso, no.

## 2. ¿Quién comparte la memoria? · `memoria.py`
```python
"""Un hilo y un proceso suman 1 a la misma variable. ¿Quién la cambia de verdad?"""
import multiprocessing, threading
contador = 0
def sumar():
    global contador
    contador += 1
    print("  adentro vale", contador, flush=True)
if __name__ == "__main__":
    multiprocessing.set_start_method("fork")
    for nombre, tipo in (("HILO", threading.Thread), ("PROCESO", multiprocessing.Process)):
        contador = 0; print(nombre, flush=True); t = tipo(target=sumar); t.start(); t.join(); print("  afuera vale", contador, flush=True)
```
```bash
python3 memoria.py
```
Con el hilo, afuera vale 1. Con el proceso, afuera sigue en 0.

## 3. ¿Quién sobrevive a una caída? · `caida.py`
```python
"""Se cae una parte del programa. ¿Sobrevive el resto?  Uso: caida.py proceso | hilo"""
import multiprocessing, os, resource, sys, threading
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))   # sin volcado de memoria
def se_cae(): os.abort()   # caída grave, como la de una librería en C con un error de memoria
if __name__ == "__main__":
    multiprocessing.set_start_method("fork"); tipo = threading.Thread if sys.argv[1] == "hilo" else multiprocessing.Process
    print("empiezo", flush=True); t = tipo(target=se_cae); t.start(); t.join(); print("sigo vivo", flush=True)
```
```bash
python3 caida.py proceso    # imprime «sigo vivo»
python3 caida.py hilo       # se corta antes de imprimirlo
```
En el video, la caída del hilo se escribe así, para guardar el error aparte y avisar en pantalla:
```bash
{ python3 caida.py hilo; } 2> error.txt || echo 'programa caído'
```
Es una caída grave a propósito. Una excepción común de Python en un hilo no tira todo el programa.

## ¿Cuál elijo?
| | Hilo | Proceso |
|---|---|---|
| Memoria | compartida | propia |
| Si sufre una caída grave | cae todo | el resto sigue |
| En Python conviene para | esperar red o disco | cálculo pesado |

Fuentes: docs.python.org (threading, multiprocessing) y man7.org (pthreads).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
