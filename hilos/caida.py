"""Se cae una parte del programa. ¿Sobrevive el resto?  Uso: caida.py proceso | hilo"""
import multiprocessing, os, resource, sys, threading
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))   # sin volcado de memoria
def se_cae(): os.abort()   # caída grave, como la de una librería en C con un error de memoria
if __name__ == "__main__":
    multiprocessing.set_start_method("fork"); tipo = threading.Thread if sys.argv[1] == "hilo" else multiprocessing.Process
    print("empiezo", flush=True); t = tipo(target=se_cae); t.start(); t.join(); print("sigo vivo", flush=True)
