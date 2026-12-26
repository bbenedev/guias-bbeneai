import json
from urllib.request import urlopen

URL = 'https://store.steampowered.com/api/storesearch/?term=grand+theft+auto+vi&cc=us&l=english'
juegos = [j['name'] for j in json.load(urlopen(URL, timeout=15))['items']]
hay = any(n.lower().endswith(('auto vi', 'auto 6')) for n in juegos)
print('GTA 6 en Steam:', 'sí' if hay else 'no')
