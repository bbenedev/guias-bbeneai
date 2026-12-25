# WIFI — mira la clave de una red que ya guardaste

Funciona con redes a las que tu computadora ya se conectó. Úsalo con las tuyas.

## Linux (NetworkManager)

```bash
nmcli connection show
nmcli -s -g 802-11-wireless-security.psk connection show "NombreDeLaRed"
```

## Windows

```powershell
netsh wlan show profiles
netsh wlan show profile name="NombreDeLaRed" key=clear
```

Busca la línea «Contenido de la clave».

## Mac

```bash
security find-generic-password -wa "NombreDeLaRed"
```

## Celular

- **iPhone:** Configuración → Wi-Fi → la «i» junto a la red → Contraseña.
- **Android:** Ajustes → Wi-Fi → tu red → Compartir. Muestra un QR y, en muchos modelos, la clave.

## Antes de vender o prestar la computadora

Quien use tu sesión puede ver todas esas claves. Borra las redes guardadas:

- **Linux:** `nmcli connection delete "NombreDeLaRed"`
- **Windows:** `netsh wlan delete profile name="NombreDeLaRed"`
- **Mac:** Configuración del Sistema → Wi-Fi → Avanzado → quita la red.

Si vas a venderla, lo correcto es restablecerla de fábrica.

## Si muchos tienen tu clave

Cámbiala en el router y crea una red de invitados para las visitas.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
