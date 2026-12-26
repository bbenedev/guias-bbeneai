# 🔓 FILTRADO — revisa si tu correo y tu contraseña se filtraron

Datos verificados el 01/12/2026: Have I Been Pwned registra 1.056 sitios filtrados y 17.863.453.388 cuentas.

**1. Tu correo:** entra a haveibeenpwned.com, escribe tu correo y toca "Check". Te dice en qué filtraciones apareció.

**2. Tu contraseña, sin mandarla nunca (Linux/Mac):**
```
printf 'Contraseña (no se muestra): '; read -rs P; echo
H=$(printf '%s' "$P" | openssl dgst -sha1 | awk '{print toupper($NF)}'); unset P
curl -s "https://api.pwnedpasswords.com/range/${H:0:5}" | grep -i "${H:5}" || echo "No aparece"
```
- Solo viajan los primeros 5 caracteres del hash; la comparación se hace en tu computadora (k-anonimato).
- Si imprime una línea, esa contraseña apareció en filtraciones (el número del final es cuántas veces).
- Corre primero la línea de `read`, sola, y escribe la contraseña cuando la pida. Así no queda en el historial. Si no hay internet, también dice «No aparece»: comprueba antes con `messi10`.

**3. Si aparece:** cámbiala en todos lados donde la usaste y activa la verificación en 2 pasos con una app (o passkeys).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
