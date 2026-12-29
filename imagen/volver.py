from PIL import Image
Image.open('hola.jpg').save('vuelta.png')
im = Image.open('vuelta.png').convert('RGB')
print('vuelta.png', len(im.getcolors(10**6)))
