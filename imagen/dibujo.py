from PIL import Image, ImageDraw, ImageFont
im = Image.new('RGB', (900, 500), 'white')
d = ImageDraw.Draw(im); d.fontmode = '1'
d.text((60, 90), 'HOLA', 'red', ImageFont.load_default(300))
im.save('hola.png')
im.save('hola.jpg', quality=40)
