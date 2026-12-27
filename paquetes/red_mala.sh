#!/bin/bash
# Red aislada de prueba (no toca la red de la PC): pierde 20 de cada 100 paquetes al azar.
exec unshare -rn bash -c 'ip link set lo up; tc qdisc add dev lo root netem loss 20% seed 7; python3 prueba.py'
