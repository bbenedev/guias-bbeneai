#!/bin/bash
for i in 1 2 3 4 5 6; do
  echo "foto $i" >> avance.txt
  sleep 0.5
done
echo "TERMINADO" >> avance.txt
