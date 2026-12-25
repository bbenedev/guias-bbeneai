# Muestra los primeros libros y sus precios
tr -d '"' < viajes.csv | awk -F, 'NR>1{print substr($1,1,17), $NF}' | head -6
