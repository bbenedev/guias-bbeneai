# Números que se ven y se dicen en el video (toma grabada el 28/12/2026)
- Ataques: mala 9 de 9, buena 0 de 9. En esa toma la mala vendió 20 entradas con 1 disponible.
- `medir.py`: 16.309 ms sin índice, 0.020 ms con índice (799 veces menos); 201 consultas 201.2 ms, 1 consulta 1.1 ms; scrypt 218 ms.
- `crecer.py`: 180.88 ms la primera vez, 0.0045 ms guardado; la caché decía 478 y la verdad era 499; correo 300.1 ms, anotarlo 0.7 ms; freno con dos copias 10 de 15, en la base 5 de 15; reparto [5, 5].
- `archivos.py`: mala 3 de 3, buena 0 de 3.
- `rastro.py`: 200 pedidos, 409 renglones, código a9476b29, `ZeroDivisionError`, la clave aparece 0 veces.
- `pruebas`: 7 pruebas, OK.

# Otra corrida, anterior (los tiempos cambian cada vez)
```
TIENDA MALA
  PASÓ     Ver el pedido de otra persona        Calle Falsa 123
  PASÓ     Pagar un centavo                     1
  PASÓ     Registrarse como administrador       1 administradores
  PASÓ     Comprar 20 veces la última entrada   18 vendidas, había 1
  PASÓ     Doble clic en pagar                  2 pedidos
  PASÓ     Entrar sin clave (inyección SQL)     lucia@tienda.example
  PASÓ     Probar claves comunes                entró en el intento 8
  PASÓ     Leer errores internos                se ve el código
  PASÓ     Leer claves si roban la base         gato123
  9 de 9 ataques pasaron

TIENDA BUENA
  FRENADO  Ver el pedido de otra persona        Ese pedido no existe
  FRENADO  Pagar un centavo                     Campos esperados: producto, direccion, llave
  FRENADO  Registrarse como administrador       0 administradores
  FRENADO  Comprar 20 veces la última entrada   1 vendidas, había 1
  FRENADO  Doble clic en pagar                  1 pedidos
  FRENADO  Entrar sin clave (inyección SQL)     Correo o clave incorrectos
  FRENADO  Probar claves comunes                frenado en el intento 6
  FRENADO  Leer errores internos                Campos esperados: correo, clave
  FRENADO  Leer claves si roban la base         babc26302c7c8a5d2f7d1887
  0 de 9 ataques pasaron

----------------------------------------------------------------------
Ran 4 tests in 8.350s

OK
1,000,000 pedidos. Buscar los de una persona (57):
  sin índice   15.629 ms
  con índice    0.021 ms   756 veces menos

Lista de 200 pedidos con su comprador:
  de a uno: 201 consultas ->  201.2 ms con 1 ms de viaje
  juntas:     1 consulta  ->    1.1 ms

Guardar una clave con scrypt: 216 ms
```
## crecer.py
```
CACHÉ  los 3 más vendidos sobre 1.000.000 de ventas
  primera vez   241.72 ms
  guardado      0.0069 ms
  después de 5.000 ventas del 499: la caché dice 478, la verdad es 499

COLA  mandar un correo tarda 300 ms (supuesto)
  el cliente espera el correo   300.1 ms
  se anota y sigue               23.7 ms
  el trabajador hizo 2 y se apagó: quedan 3 anotados
  volvió a prenderse:              quedan 0

DOS COPIAS  detrás de un balanceador
  freno en la memoria de cada copia    dejó probar 10 claves de 15
  freno en la base                     dejó probar 5 claves de 15
  misma sesión, 10 pedidos: 10 reconocidos, reparto [5, 5]
```
