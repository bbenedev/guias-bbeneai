# LINK — el enlace que parece PayPal y no lo es

Hay letras de otros alfabetos que se ven iguales a las nuestras. Con una «а» del alfabeto cirílico se puede armar un dominio que a simple vista dice PayPal. Su forma real es `xn--pypal-4ve.com`.

## Compruébalo

Guarda esto como `letras.py`:

```python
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
```

```bash
python3 letras.py xn--pypal-4ve.com
python3 letras.py paypal.com
```

## Qué hacer con un enlace dudoso

1. Copia la dirección sin abrirla y pégala en un editor de texto.
2. Si empieza con `xn--` y esperabas una marca conocida, no entres.
3. Escribe tú la dirección o abre la app oficial.

## Límites

- Hay dominios `xn--` legítimos: son los que llevan ñ, acentos u otros alfabetos.
- Los navegadores suelen mostrar la forma `xn--` cuando se mezclan alfabetos, pero en un correo o un chat el enlace puede verse normal.
- La mayoría de los engaños usa letras comunes: `paypa1.com` o `paypal-seguro.com`. Lee el dominio completo.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
