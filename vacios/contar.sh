#!/bin/bash
echo "filas: $(python3 consulta.py $1 | wc -l)"
