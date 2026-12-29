#!/bin/bash
(node servidor.js >/dev/null 2>&1 & echo $! > pid.txt); sleep 1; echo listo
