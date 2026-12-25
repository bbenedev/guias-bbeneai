# CONECTA — qué programas de tu computadora están conectados ahora

## Linux

Programas con conexiones abiertas y a dónde van:

```bash
ss -tunp state established
```

Solo un programa:

```bash
ss -tnp | grep firefox
```

Programas que esperan conexiones de afuera:

```bash
ss -tlnp
```

Sin `sudo` ves el nombre de tus propios programas. Con `sudo` ves los de todos.

## Windows (PowerShell)

```powershell
Get-NetTCPConnection -State Established | Select-Object RemoteAddress, RemotePort, @{n='Programa';e={(Get-Process -Id $_.OwningProcess).ProcessName}}
```

## Mac

```bash
lsof -i -P | grep ESTABLISHED
```

## Cómo leerlo

- `users:(("programa",pid=123,fd=4))` es el programa dueño de esa conexión.
- `127.0.0.1` es tu propia computadora: no sale a internet.
- `0.0.0.0` en la lista de espera significa que acepta conexiones desde cualquier red.

## Si no reconoces un programa

1. Copia el número de `pid` y mira qué es: `ps -p 123 -o pid,comm,args`
2. Busca el nombre antes de cerrarlo. Muchos procesos del sistema tienen nombres raros y son normales.
3. Si sigue sin tener explicación, desconecta la red y revisa la computadora con un antivirus.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
