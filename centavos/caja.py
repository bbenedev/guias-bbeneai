from decimal import Decimal
con_float = 0.0
con_decimal = Decimal('0')
for _ in range(1000000):
    con_float += 0.10
    con_decimal += Decimal('0.10')
print('float:  ', con_float)
print('Decimal:', con_decimal)
