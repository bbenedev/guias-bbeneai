import os
for f in ('hola.png', 'hola.jpg'):
    print(f, os.path.getsize(f) // 1000, 'KB')
