# BACKUP — Tu lista del 1 de enero: segundo factor, copia probada y actualizaciones

Quince minutos el primer día del año.

## 1. Segundo factor en el correo y las redes
- **El correo primero:** con él se recuperan casi todas las demás cuentas. Activa una app de códigos (Google Authenticator, Microsoft Authenticator o Bitwarden) o una llave de seguridad.
- Después: redes sociales, banco y nube.
- Guarda los códigos de recuperación en tu gestor de contraseñas, no en una foto del celular.
- Si un servicio solo ofrece SMS, actívalo igual: es mejor que nada.

## 2. Una copia que probaste
Copiar no alcanza: hay que comprobar que se abre. En Linux, con una carpeta llamada `documentos`:

```bash
tar czf backup-2027.tar.gz documentos
tar tzf backup-2027.tar.gz
sha256sum backup-2027.tar.gz
```

- La primera línea arma la copia.
- La segunda muestra lo que tiene adentro. Si falta algo o da error, la copia no sirve.
- La tercera da una huella del archivo. Guárdala: si algún día cambia, el archivo ya no es el mismo.

Para probarla de verdad, recupérala en otra carpeta y abre un par de archivos:

```bash
mkdir prueba
tar xzf backup-2027.tar.gz -C prueba
ls prueba/documentos
```

**Regla 3-2-1:** tres copias, en dos soportes distintos, y una fuera de tu casa (la nube o un disco en otro lugar).

## 3. Actualizaciones al día
- Activa las actualizaciones automáticas del sistema y reinicia cuando te lo pida.
- En Fedora puedes ver lo último que se instaló:

```bash
rpm -qa --last | head -3
```

- En el celular, actualiza todo desde la tienda oficial y borra las apps que ya no usas.

## El orden
Segundo factor, copia probada y actualizaciones.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
