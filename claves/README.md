# 🔐 Guía CLAVES — cómo no filtrar tus contraseñas y claves de API

**1. Si ya la subiste: cámbiala YA**
Borrarla del código no alcanza: queda en el historial de Git y cualquiera puede verla. Primero revoca o cambia la clave/contraseña en el servicio (OpenAI, Google, tu banco, etc.).

**2. Guarda las claves en un archivo `.env`**
```
API_KEY=tu_clave_aqui
DB_PASSWORD=tu_contraseña
```
Y en tu código léelas desde ahí (por ejemplo con `dotenv`), nunca escritas a mano.

**3. Agrega `.env` al `.gitignore`**
En el archivo `.gitignore` escribe una línea: `.env`. Hazlo antes del primer commit. Si Git ya lo seguía, córtalo con `git rm --cached .env` (no borra tu archivo) y haz un commit. Lo que ya se subió queda en el historial: cambia esa clave.

**4. Activa la protección de GitHub**
GitHub tiene "Push protection" y "Secret scanning": te avisan o te frenan si intentas subir una clave. Repositorio → Settings → Advanced Security → Secret Protection y Push protection.

**5. Usa un gestor de contraseñas**
Bitwarden (gratis) o el de tu navegador. Una contraseña distinta para cada sitio y verificación en dos pasos en todo lo importante.

Dato: en 2023 se detectaron 12,8 millones de claves filtradas en commits públicos de GitHub (GitGuardian, State of Secrets Sprawl 2024).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
