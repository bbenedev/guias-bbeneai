"""Los hilos viven dentro del mismo proceso; un proceso nuevo tiene su propio número (PID)."""
import multiprocessing, os, threading
def quien(n): print(f"  {n}: PID {os.getpid()}", flush=True)
if __name__ == "__main__":
    multiprocessing.set_start_method("fork"); quien("principal")
    for n, tipo in (("hilo", threading.Thread), ("proceso", multiprocessing.Process)): t = tipo(target=quien, args=(n,)); t.start(); t.join()
