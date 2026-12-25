# Guía: pasar tus cuentas de códigos por SMS a app o passkey (en 10 minutos)

Por qué: con el SIM swapping, el atacante logra que tu operadora pase tu número a un chip suyo, y desde ese momento tus códigos por SMS le llegan a él. Solo en 2021, el FBI recibió 1.611 denuncias por este fraude, con más de 68 millones de dólares en pérdidas (IC3, aviso PSA220208).

## Qué usar (del mejor al peor)
1. **Passkey o llave física (FIDO2).** Solo responde al sitio real, así que te protege incluso si caes en una página falsa.
2. **App de autenticación** (Google Authenticator, Microsoft Authenticator, Aegis, 2FAS, Ente Auth). Guarda una clave secreta en tu teléfono y genera un código cada 30 segundos. Cambiar el chip no la mueve.
3. **SMS.** Solo si no hay otra opción. Es mejor que nada, pero es lo más débil.

## Orden recomendado
1. **Tu correo principal**, porque con él se recuperan todas las demás cuentas.
2. El gestor de contraseñas.
3. Bancos y billeteras virtuales.
4. Redes sociales y WhatsApp (activa el PIN de verificación en dos pasos).
5. Lo demás.

## Paso a paso (sirve para casi todos los servicios)
1. Entra en **Seguridad → Verificación en dos pasos** (o "2FA" o "Inicio de sesión").
2. Agrega una **passkey** si la ofrece. Si no, elige **App de autenticación** y escanea el código QR.
3. Escribe el código de 6 dígitos que muestra la app para confirmar.
4. **Guarda los códigos de respaldo** en papel o en tu gestor de contraseñas.
5. **Quita el SMS** como método, si el servicio lo permite. Si lo dejas como respaldo, el atacante va a usar ese camino.

## En tu operadora
- Pide una **clave o PIN para cualquier cambio de chip o portabilidad**. Muchas operadoras lo ofrecen; pregunta en atención al cliente o en la sucursal.
- No publiques tu número, tu documento ni tu fecha de nacimiento. Con esos datos se hacen pasar por ti.

## Señal de alarma
Si tu teléfono queda de golpe **sin servicio** sin motivo, llama enseguida a la operadora desde otro teléfono y cambia la contraseña de tu correo.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
