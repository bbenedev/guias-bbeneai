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
