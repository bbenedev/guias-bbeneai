# Un emoji puede medir 7

El emoji de familia son cuatro personas unidas con tres caracteres invisibles (U+200D).

## Míralo en Python
```python
import unicodedata
s = "👨‍👩‍👧‍👦"
print(len(s), len(s.encode()))   # 7 25
for c in s: print(hex(ord(c)), unicodedata.name(c))
print(s[:1])                     # 👨
print("🇦🇷"[::-1])                # se invierten la A y la R
```

## En JavaScript
```js
const s = "👨‍👩‍👧‍👦"
s.length                         // 11
const seg = new Intl.Segmenter("es", {granularity: "grapheme"})
;[...seg.segment(s)].length      // 1
```

## Cortar sin romper
```js
const cortar = (t, n) => [...seg.segment(t)].slice(0, n).map(x => x.segment).join("")
```

## Comparar textos con tildes
```python
a, b = "\u00e9", "e\u0301"
print(a == b)                                  # False
print(unicodedata.normalize("NFC", b) == a)    # True
```

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
