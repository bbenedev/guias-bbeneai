import signal

try:
    signal.signal(signal.SIGKILL, print)
except OSError as e:
    print('no se puede:', e.strerror)
