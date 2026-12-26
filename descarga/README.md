# DESCARGA — «GTA 6 para PC»: qué hay de verdad y cómo mirar un archivo antes de abrirlo

## Lo que se sabe al 26/12/2026

- GTA 6 salió el 19/11/2026 para PlayStation 5 y Xbox Series X|S.
- Rockstar no anunció una versión para PC ni una fecha. Hay rumores sobre 2027, sin confirmar.
- Hubo un port de aficionados hecho con archivos filtrados de Xbox. Take-Two pidió quitarlo y GitHub lo bajó, junto con unas 3.000 copias.
- La empresa de seguridad Huntress analizó descargas falsas en GitHub. Encontró programas que roban contraseñas y sesiones, y uno que deja una puerta abierta en la computadora.

Si tienes la consola, puedes verlo en tu PC con el juego remoto oficial de PlayStation o Xbox. El juego corre en la consola.

## Señales de una descarga falsa

1. El archivo tiene clave, y la clave viene en el texto o en el nombre de la carpeta. Así el antivirus no puede mirar adentro.
2. Te pide apagar el antivirus, agregar una excepción o pegar un comando en PowerShell.
3. Pide permisos de administrador una y otra vez.
4. Pesa muy poco para un juego así, o es enorme y está lleno de relleno.
5. Tiene muchas estrellas en GitHub. No demuestra nada: se pueden inflar.

## Mira un .zip sin extraerlo

Guarda esto como `mirar.py`. Lee la lista de archivos y no ejecuta nada.

```python
import sys
from zipfile import ZipFile

with ZipFile(sys.argv[1]) as z:
    lista = z.infolist()
clave = any(a.flag_bits & 1 for a in lista)
print('Tiene clave:', 'sí' if clave else 'no')
for a in lista:
    print(a.filename)
```

Úsalo así:

```
python3 mirar.py archivo.zip
```

En Windows puede ser `py mirar.py archivo.zip`. Solo sirve con archivos .zip.

**Que no tenga clave no significa que sea seguro.** Ante la duda, no lo abras.

## Comprueba si está en Steam

Guarda esto como `steam.py`. Le pregunta al buscador de la tienda.

```python
import json
from urllib.request import urlopen

URL = 'https://store.steampowered.com/api/storesearch/?term=grand+theft+auto+vi&cc=us&l=english'
juegos = [j['name'] for j in json.load(urlopen(URL, timeout=15))['items']]
hay = any(n.lower().endswith(('auto vi', 'auto 6')) for n in juegos)
print('GTA 6 en Steam:', 'sí' if hay else 'no')
```

El 26/12/2026 respondió «no». Que no esté en Steam no prueba por sí solo que no exista: mira siempre la página oficial de Rockstar.

## Si ya lo abriste

1. Desconecta esa computadora de internet.
2. Desde otro equipo limpio, cambia tus contraseñas. Empieza por el correo.
3. Cierra todas las sesiones abiertas en correo, Discord, Steam y banco.
4. Activa la verificación en dos pasos.
5. Reinstala el sistema en la computadora afectada antes de volver a usarla.

Un mensaje de error no significa que no pasó nada. En uno de los casos analizados, el error era falso y el robo seguía por detrás.

Fuentes, leídas el 26/12/2026: Huntress (huntress.com/blog/gta-vi-malware), MakeUseOf, SixShore y el archivo público de avisos de GitHub (github.com/github/dmca). El archivo del video es una prueba propia e inofensiva.
