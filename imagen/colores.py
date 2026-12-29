from PIL import Image
for f in ('hola.png', 'hola.jpg'):
    im = Image.open(f).convert('RGB')
    print(f, len(im.getcolors(10**6)))
