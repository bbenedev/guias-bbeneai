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
