# CANDADO — por qué el candado no significa que el sitio sea confiable

El candado (o el icono de ajustes que lo reemplaza en Chrome) solo dice que la conexión con ese servidor va cifrada. No dice quién está detrás. Una página falsa puede tener su certificado en minutos y gratis.

## Compruébalo

1. Abre `https://crt.sh` y busca un dominio.
2. Vas a ver los certificados emitidos y sus fechas.
3. Los gratuitos, como los de Let's Encrypt, verifican que quien los pide controla el dominio. No revisan si el negocio es real.

## Qué mirar entonces

Lee el dominio completo, de derecha a izquierda, desde la primera barra `/`:

| Dirección | Dueño real |
|---|---|
| `https://www.banco.com/ingresar` | `banco.com` |
| `https://banco.com.ejemplo.net/ingresar` | `ejemplo.net` |
| `https://banco-seguro.com/ingresar` | `banco-seguro.com`, otro dominio |

En dominios como `.com.ar` o `.com.mx`, cuenta una parte más: `banco.com.ar`.

## Regla

- Si el enlace llegó por mensaje, no lo uses. Escribe tú la dirección o abre la app oficial.
- Un gestor de contraseñas ayuda: si no te ofrece completar la clave, puede que no estés en el sitio de siempre.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
