import re
lista = open("lista.txt").read()

lista = re.sub(r"\bAna\b", "Eva", lista)

print(lista)
