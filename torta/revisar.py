import re, pathlib
html = open("index.html").read()
for foto in re.findall(r'src="(.+?)"', html):
    nombres = [str(p) for p in pathlib.Path(foto).parent.iterdir()]
    print("BIEN" if foto in nombres else "FALTA", foto)
