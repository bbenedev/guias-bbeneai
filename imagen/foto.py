import os
from PIL import Image
im = Image.open('foto-original.jpg').convert('RGB')
im.save('foto.png'); im.save('foto.jpg', quality=80)
for f in ('foto.png', 'foto.jpg'):
    print(f, os.path.getsize(f) // 1000, 'KB')
