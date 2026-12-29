#!/bin/bash
# uso: ./probar.sh PUERTO  (entra por la IP de la red, como lo haría el celular)
IP=$(hostname -I | cut -d' ' -f1)
curl -s http://$IP:$1 || echo rechazada
