nombres=(Vega Soto Paz Ruiz Luna Gil Mora Rey Díaz Cruz)
for i in $(seq 200); do
  printf '%s-%03d 555-0%03d\n' "${nombres[i % 10]}" "$i" "$i"
done > lista.txt
