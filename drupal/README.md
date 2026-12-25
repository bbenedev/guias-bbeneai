# DRUPAL — revisa si tu sitio tiene la falla CVE-2026-132165

Con esta falla, alguien puede usar el instalador de Drupal para tomar el control del sitio. Es crítica y ya se usó en ataques reales desde el 19 de noviembre de 2026. Aviso oficial: `https://www.drupal.org/sa-core-2026-017`

## 1. Mira tu versión

```bash
drush status --field=drupal-version
```

O entra a `/admin/reports/status` con tu usuario administrador.

| Usas | Versión corregida |
|---|---|
| 11.4.x | 11.4.13 o posterior |
| 11.3.x | 11.3.22 o posterior |
| 10.6.x | 10.6.22 o posterior |
| 11.2, 10.5 o anteriores | Ya no reciben correcciones: pasa a una versión con soporte |

## 2. Actualiza

Haz primero una copia de los archivos y de la base de datos:

```bash
drush sql:dump --result-file=../respaldo.sql
composer update "drupal/core-*" --with-all-dependencies
drush updatedb
drush cache:rebuild
```

## 3. Cierra el instalador

Bloquea `/core/install.php` en tu servidor web, aunque ya hayas actualizado. El aviso oficial enlaza las instrucciones. Luego comprueba que no abra:

```bash
curl -I https://tu-sitio.com/core/install.php
```

## 4. Busca señales de que alguien entró

- Pedidos a `install.php` en los registros del servidor desde el 19 de noviembre.
- Usuarios administradores que no reconoces.
- Archivos nuevos o cambios en `settings.php`.

Si encuentras algo, actualizar no alcanza. Saca el sitio de línea, guarda los registros, restaura una copia anterior al ataque, actualízala y cambia las claves de la base de datos y de los administradores.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
