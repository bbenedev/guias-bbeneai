# Cuántas fotos del disco son iguales a las originales
n=0
for f in fotos/*; do
  cmp -s "$f" "disco/${f##*/}" && n=$((n+1))
done
echo "Completas: $n de 200"
