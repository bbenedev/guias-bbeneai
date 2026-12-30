txt = 'José,Bogotá\nSofía,Perú\n'
f = open('notas.csv', 'w',
         encoding='utf-8-sig')
f.write(txt)
f.close()
