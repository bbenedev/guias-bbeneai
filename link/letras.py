"""Muestra qué letras de un dominio no son del alfabeto latino básico."""
import sys, unicodedata

dominio = sys.argv[1] if len(sys.argv) > 1 else "xn--pypal-4ve.com"
if "xn--" in dominio:
    dominio = dominio.encode().decode("idna")
print("Se ve así:", dominio)
print("Forma real:", dominio.encode("idna").decode())
raras = [(c, unicodedata.name(c, "?")) for c in dominio if ord(c) > 127]
for letra, nombre in raras:
    print(f"  {letra}  U+{ord(letra):04X}  {nombre}")
if not raras:
    print("  Todas las letras son del alfabeto básico")
