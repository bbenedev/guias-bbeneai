# 📦 PAQUETE — checklist antes de instalar lo que te sugirió la IA

Las IAs a veces inventan librerías. Los atacantes registran esos nombres (slopsquatting).

1. **¿Existe y es popular?** Búscalo en pypi.org / npmjs.com: descargas semanales, no unas pocas decenas.
2. **¿Desde cuándo?** Un paquete creado hace días con un nombre "obvio" es sospechoso.
3. **¿Repositorio real?** Enlace a GitHub con código, issues y contribuidores. Sin repo = no.

Extra: copia el nombre exacto desde la documentación oficial de la librería, no desde el chat, y usa archivo de dependencias con versiones fijas.

**Los 2 comandos para revisarlo en segundos:**
- Python: `pip index versions NOMBRE` → si dice que no lo encuentra, no existe. Fecha y autor en pypi.org/project/NOMBRE.
- JavaScript: `npm view NOMBRE time.created` → si da error 404, no existe; si se creó hace días, desconfía. Descargas en npmjs.com/package/NOMBRE.

Dato: un estudio de USENIX Security 2025 (Spracklen et al.) analizó 576.000 códigos generados por 16 modelos: el 19,7% de los paquetes recomendados no existía (205.474 nombres inventados distintos; 21,7% en modelos abiertos y 5,2% en comerciales).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
