import signal, time

# ignora el aviso
signal.signal(signal.SIGTERM, signal.SIG_IGN)

while True:
    time.sleep(1)
