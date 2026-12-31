from unicodedata import normalize, combining

def simple(texto):
    letras = normalize("NFD", texto.lower())
    return "".join(c for c in letras if not combining(c))
