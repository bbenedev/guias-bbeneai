# Checklist: revisar código hecho con IA antes de publicarlo

Por qué existe: Veracode (primavera 2026, más de 150 modelos) encontró que el código generado por IA compila el 95% de las veces, pero solo es seguro el 55%. En inyección de scripts (XSS) pasó la prueba solo el 15% de las veces.

## 1. Antes de pedir el código
- [ ] Agrega al prompt: "Trata toda entrada del usuario como no confiable. Valida en el servidor y escapa al mostrar."
- [ ] Pide que nombre los riesgos: "Lista las vulnerabilidades posibles de este código y cómo las evitaste."

## 2. Entrada del usuario
- [ ] Todo lo que viene de formularios, URL, cabeceras o archivos se valida en el **servidor**, no solo en el navegador.
- [ ] Hay listas de valores permitidos, largos máximos y tipos.

## 3. Mostrar datos en la página (XSS)
- [ ] Busca `innerHTML`, `outerHTML`, `document.write`, `insertAdjacentHTML`, `dangerouslySetInnerHTML`, `v-html`, `{{{ }}}` y `|safe`. Si el dato viene de un usuario, cámbialo por `textContent` o usa el escapado del framework.
- [ ] Si de verdad necesitas HTML del usuario, pásalo por un sanitizador mantenido (DOMPurify en el navegador, bleach o nh3 en Python).
- [ ] Configura una Content-Security-Policy: `script-src 'self'`, sin `unsafe-inline`.
- [ ] Las cookies de sesión tienen `HttpOnly`, `Secure` y `SameSite=Lax` o `Strict`. Así, aunque haya XSS, un script no puede leer la sesión.

## 4. Base de datos (inyección SQL)
- [ ] Ninguna consulta se arma concatenando texto. Solo consultas parametrizadas o el ORM.

## 5. Logs (inyección en logs)
- [ ] Antes de escribir datos del usuario en logs, quita los saltos de línea (`\r` y `\n`). Veracode midió que este es el error que la IA deja abierto más seguido: solo el 13% pasó.

## 6. Criptografía y secretos
- [ ] Nada de MD5 ni SHA-1 para contraseñas. Usa argon2id o bcrypt.
- [ ] No hay claves ni tokens en el código. Van en variables de entorno o un gestor de secretos.

## 7. Dependencias
- [ ] Cada paquete que sugirió la IA existe de verdad, es el oficial y está mantenido. La IA a veces inventa nombres, y los atacantes registran esos nombres falsos.
- [ ] Ejecuta `npm audit`, `pip-audit` u `osv-scanner`.

## 8. Antes de publicar
- [ ] Pasa un análisis estático: Semgrep (gratis, `semgrep --config auto`) o CodeQL en GitHub.
- [ ] Que lo revise otra persona, o al menos otra sesión de IA con este prompt: "Actúa como auditor de seguridad y busca XSS, SQLi, inyección en logs y secretos expuestos."

Fuente: Veracode, "Spring 2026 GenAI Code Security Update" (24/03/2026).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
