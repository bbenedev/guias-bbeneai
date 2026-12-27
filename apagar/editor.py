import signal, sys, time

notas = 'mis notas'          # todavía está solo en memoria

def al_cerrar(senal, marco):
    with open('notas.txt', 'w') as f:
        f.write(notas + '\n')
    sys.exit(0)

signal.signal(signal.SIGTERM, al_cerrar)

while True:
    time.sleep(1)
