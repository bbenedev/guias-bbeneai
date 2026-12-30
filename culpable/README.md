# CULPABLE — encuentra el cambio que rompió todo

Necesitas Git, Python 3 y bash. En Mac, cambia `sed -i` por `sed -i ''` en `preparar.sh`. El repositorio es de prueba: tiene 100 cambios y uno está mal.

Guarda los tres archivos en la misma carpeta y dale permiso al primero con `chmod +x preparar.sh`. Hazlo en una carpeta nueva: `preparar.sh` borra y vuelve a crear la carpeta `pagina`.

## 1. `preparar.sh`
```bash
#!/bin/bash
# Arma una página de prueba con cien cambios. Uno la rompe.
rm -rf pagina; git init -q -b main pagina; cd pagina
git config gc.auto 0; git config maintenance.auto false
git config user.name Demo; git config user.email demo@example.com
for i in $(seq 1 100); do
  export GIT_AUTHOR_DATE="2027-01-04T12:00:00" GIT_COMMITTER_DATE="2027-01-04T12:00:00"
  echo "Seccion $i" >> texto.txt
  if [ $i -eq 1 ]; then echo 'precio = 8000' > pagina.py; echo 'print("Total: $", precio)' >> pagina.py; fi
  if [ $i -eq 68 ]; then sed -i 's/^precio = /preco = /' pagina.py; fi
  git add .; git commit -q -m "Cambio $i"
done
```

## 2. `abrir.sh`
```bash
cd pagina
python3 pagina.py 2>&1 | grep Error | sed 's/\. Did.*//' | fold -sw 20
true
```

## 3. `buscar.sh`
```bash
cd pagina
exec 3>&1 > ../pasos.txt 2>&1
git bisect start HEAD HEAD~99
git bisect run python3 pagina.py
git show -s --format='Culpable: %s' refs/bisect/bad >&3
```

Corre, en orden:
```bash
./preparar.sh
bash abrir.sh
git -C pagina log --oneline | wc -l
git -C pagina log -7 --format='%h %s'
grep "^git bisect" buscar.sh
bash buscar.sh
grep -c 'Bisecting' pasos.txt
git -C pagina log -1 -p -S'preco' --format=%s -- pagina.py | grep -E '^(Cambio|[-+]pre)'
```

## Qué vas a ver
- La página falla: `precio` no está definido.
- Git encuentra el cambio 68 después de 6 pruebas.
- En ese cambio alguien escribió `preco`.

Si tu Git está en español, en `pasos.txt` dice «Biseccionando» y el último comando da 0. Busca esa palabra.

## En tu proyecto
1. Guarda o confirma lo que tengas a medias.
2. Busca un cambio que sepas que andaba bien.
3. Corre `git bisect start MALO BUENO`. El malo suele ser `HEAD`.
4. Si tienes una prueba: `git bisect run TU_COMANDO`. Tiene que dar error cuando falla.
5. Si no, prueba a mano y contesta `git bisect good` o `git bisect bad`.
6. Al terminar, vuelve a donde estabas con `git bisect reset`.

## Límites
- Si la prueba falla por otro motivo, el resultado puede ser otro cambio.
- Si un cambio no se puede probar, sáltalo con `git bisect skip`.

Fuente: git-scm.com/docs/git-bisect.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
