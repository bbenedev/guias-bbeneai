# TILDES — que los nombres se vean bien al abrir tu lista

Necesitas Python 3 en Linux o Mac. La lista es inventada.

Guarda los tres archivos en la misma carpeta.

## 1. `mal.py`
```python
txt = 'José,Bogotá\nSofía,Perú\n'
f = open('notas.csv', 'w',
         encoding='utf-8')
f.write(txt)
f.close()
```

## 2. `bien.py`
```python
txt = 'José,Bogotá\nSofía,Perú\n'
f = open('notas.csv', 'w',
         encoding='utf-8-sig')
f.write(txt)
f.close()
```

## 3. `abrir.py`
```python
# Imita a un programa que, sin aviso, usa la codificación antigua.
datos = open('notas.csv', 'rb').read()
aviso = datos.startswith(b'\xef\xbb\xbf')
print(datos.decode('utf-8-sig' if aviso else 'cp1252'))
```

Corre, en orden:
```bash
python3 mal.py
python3 abrir.py
cat mal.py
cat bien.py
python3 mal.py; head -c 3 notas.csv | od -An -tx1
python3 bien.py; head -c 3 notas.csv | od -An -tx1
python3 bien.py
```

## Qué vas a ver
- Con `utf-8`: `JosÃ©,BogotÃ¡`. `abrir.py` imita a un programa que usa la codificación vieja si no encuentra el aviso. No es Excel.
- Con `utf-8-sig`: `José,Bogotá`.
- El aviso son tres bytes al principio del archivo: `ef bb bf`.

## Si no usas Python
- Al guardar desde Excel, elige **CSV UTF-8 (delimitado por comas)**.
- Si te mandaron un CSV y se ve mal, en Excel ve a **Datos → Desde el texto/CSV** y elige UTF-8.

## Límites
- Excel puede variar según la versión. Abre el archivo antes de entregarlo.
- Otros programas no esperan el aviso y pueden mostrarlo como símbolos raros. Para ellos usa `utf-8`.
- Si los nombres ya se guardaron rotos, esto no los repara. Vuelve al archivo original.

Fuentes: support.microsoft.com, docs.python.org y w3.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
