# AGREGAR — Un símbolo o dos: `>` y `>>`, con pruebas

Necesitas una terminal con Bash (Linux, macOS o WSL en Windows). Hazlo en una carpeta vacía: así no pisas nada tuyo.

## 1. Prepara dos archivos
```bash
printf 'pagar luz\nllamar a Leo\nsacar turno\n' > tareas.txt
printf 'pera\nuva\nmango\n' > frutas.txt
```

## 2. Mira la lista y prueba el seguro
```bash
cat tareas.txt
(set -C; echo hola > tareas.txt || true) 2>&1 | cut -d: -f4
wc -l tareas.txt
```
`set -C` activa `noclobber`: Bash se niega a pisar un archivo que ya existe. Los paréntesis hacen que valga solo para esa línea.

## 3. Dos símbolos: agrega al final
```bash
echo 'comprar pan' >> tareas.txt
cat tareas.txt
```

## 4. Un símbolo: vacía y escribe
```bash
wc -l tareas.txt
echo 'ir al banco' > tareas.txt
cat tareas.txt
```

## 5. La trampa: guardar un archivo sobre sí mismo
```bash
cat frutas.txt
sort frutas.txt > frutas.txt; wc -c frutas.txt
```
Bash vacía el archivo antes de que `sort` lo lea. La forma correcta:
```bash
printf 'pera\nuva\nmango\n' > frutas.txt
sort -o frutas.txt frutas.txt
cat frutas.txt
```

## ¿Cuál elijo?
- Algo que crece con el tiempo, como un registro: `>>`.
- Un archivo que quieres hacer de nuevo cada vez, como un reporte diario: `>`.
- Si te da miedo pisar algo: `set -C`. Para volver a lo normal: `set +C`.

Lo que se pierde con `>` no va a la papelera.

Fuentes: manual de Bash (Redirecting Output, noclobber) y manual de sort (opción -o).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
